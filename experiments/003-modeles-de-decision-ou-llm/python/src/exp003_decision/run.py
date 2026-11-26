"""Run de l'étape 1 de la 003 : chaque bras lit les cas, les règles en tirent l'issue.

Les exécutions suivent la forme canonique de la spec withdrawal-decision v1 (§ 3.2) ; le résumé
applique son scorer. Le coût d'un modèle de décision vient de `usage.cost` ; celui d'un LLM se
calcule après coup sur un barème daté, comme dans la 002 (`cost_usd` nul ici).

    uv run --env-file .env python -m exp003_decision.run \\
        --items domains/droit-consommation/golden/withdrawal-decision/v1/items.jsonl \\
        --split dev --arm llm:mistral:mistral-small-2603 --k 1
    ... --arm decision:typesafe/jev-1.14
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import time
from collections import defaultdict
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Protocol

from consommation_holidays import public_holidays
from consommation_withdrawal_facts import facts_from_json
from consommation_withdrawal_rules import CaseDates, decide

from ailab_evals.withdrawal_decision import score_execution
from exp003_decision.decisions_client import DecisionsClient, DecisionsRateLimited
from exp003_decision.questions import build_questions, facts_from_answers
from exp003_decision.reading import LlmReader, Reading, decision_state

HOLIDAYS = public_holidays(2025, 2028)
RUNS_DIR = Path(__file__).resolve().parents[3] / "runs"
FREE_MODEL_INTERVAL_S = 3.2  # 20 requêtes par minute pour un modèle :free (limites OpenRouter)
MAX_RATE_LIMIT_RETRIES = 5


class Reader(Protocol):
    async def read(self, case_text: str) -> Reading: ...


class DecisionReader:
    """Le bras modèle de décision : une requête, 25 questions, au rythme du quota."""

    def __init__(self, client: DecisionsClient, model: str, *, min_interval_s: float) -> None:
        self._client, self._model, self._interval = client, model, min_interval_s
        self._questions = build_questions()
        self._lock = asyncio.Lock()
        self._last_call = 0.0
        self.last_cost_usd: float | None = None

    async def read(self, case_text: str) -> Reading:
        start = time.monotonic()
        for _ in range(MAX_RATE_LIMIT_RETRIES + 1):
            async with self._lock:
                wait = self._last_call + self._interval - time.monotonic()
                if wait > 0:
                    await asyncio.sleep(wait)
                self._last_call = time.monotonic()
            try:
                result = await asyncio.to_thread(
                    self._client.decide, self._model, decision_state(case_text), self._questions
                )
            except DecisionsRateLimited as limited:
                await asyncio.sleep(
                    60.0 if limited.retry_after_s is None else limited.retry_after_s
                )
                continue
            except Exception as exc:  # noqa: BLE001 - une lecture ratée est notée, pas levée
                return Reading(None, {}, time.monotonic() - start, f"{type(exc).__name__}: {exc}")
            self.last_cost_usd = result.cost_usd
            return Reading(
                facts_from_answers(result.answers), result.usage, time.monotonic() - start, None
            )
        return Reading(None, {}, time.monotonic() - start, "quota dépassé après plusieurs essais")


def _dates(item: dict) -> CaseDates:
    d = item["dates"]
    parse = lambda value: None if value is None else date.fromisoformat(value)  # noqa: E731
    return CaseDates(
        conclusion_date=date.fromisoformat(d["conclusion_date"]),
        receipt_dates=tuple(date.fromisoformat(r) for r in d["receipt_dates"]),
        withdrawal_date=date.fromisoformat(d["withdrawal_date"]),
        withdrawal_info_late_date=parse(d["withdrawal_info_late_date"]),
        service_fully_performed_date=parse(d["service_fully_performed_date"]),
        performance_start_date=parse(d["performance_start_date"]),
    )


async def execute(
    item: dict, reader, variant: str, model: str, repeat: int, *, cost_usd: float | None
) -> dict:
    """Une exécution canonique (spec § 3.2) : faits lus, puis issue calculée par les règles."""
    reading = await reader.read(item["case_text"])
    outcome = None
    facts = reading.facts
    if facts is not None and reading.error is None and all(v is not None for v in facts.values()):
        outcome = decide(facts_from_json(facts), _dates(item), HOLIDAYS).outcome.value
    if isinstance(reader, DecisionReader):
        cost_usd = reader.last_cost_usd
    return {
        "item_id": item["id"],
        "variant": variant,
        "model": model,
        "repeat": repeat,
        "facts": facts,
        "outcome": outcome,
        "usage": reading.usage or None,
        "cost_usd": cost_usd,
        "latency_s": reading.latency_s,
        "error": reading.error,
    }


async def run_arm(
    items: list[dict], reader, variant: str, model: str, *, k: int, workers: int
) -> list[dict]:
    semaphore = asyncio.Semaphore(workers)

    async def one(item: dict, repeat: int) -> dict:
        async with semaphore:
            return await execute(item, reader, variant, model, repeat, cost_usd=None)

    jobs = [one(item, r) for r in range(k) for item in items]
    return list(await asyncio.gather(*jobs))


def summarize(items: list[dict], executions: list[dict]) -> dict:
    """Moyennes par variante, sur toutes les exécutions : un résumé d'itération, pas un verdict."""
    by_id = {item["id"]: item for item in items}
    groups: dict[str, list[dict]] = defaultdict(list)
    for execution in executions:
        groups[execution["variant"]].append(score_execution(by_id[execution["item_id"]], execution))
    summary = {}
    for variant, scores in groups.items():
        accuracies = [s["facts_accuracy"] for s in scores if s["facts_accuracy"] is not None]
        wrong: dict[str, int] = defaultdict(int)
        for s in scores:
            for name in s["wrong_facts"]:
                wrong[name] += 1
        summary[variant] = {
            "executions": len(scores),
            "correct": sum(s["correct"] for s in scores) / len(scores),
            # Règle de Ministral 14B (README, point 1) : part des sorties invalides.
            "invalid_rate": sum(not s["valid"] for s in scores) / len(scores),
            "facts_accuracy": sum(accuracies) / len(accuracies) if accuracies else None,
            "wrong_facts": dict(sorted(wrong.items(), key=lambda kv: -kv[1])),
        }
    return summary


def _reader(arm: str):
    kind, _, model = arm.partition(":")
    if kind == "llm":
        return LlmReader(model), model.split(":", 1)[-1]
    if kind == "decision":
        client = DecisionsClient(os.environ.get("OPENROUTER_API_KEY", ""))
        interval = FREE_MODEL_INTERVAL_S if model.endswith(":free") else 0.0
        return DecisionReader(client, model, min_interval_s=interval), model
    raise SystemExit(f"bras inconnu : {arm} (llm:<modèle pydantic-ai> ou decision:<slug>)")


def main(argv: list[str] | None = None) -> None:
    os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")  # la bannière pollue la sortie du run
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--items", type=Path, required=True)
    parser.add_argument("--split", choices=("dev", "test"), required=True)
    parser.add_argument("--arm", required=True)
    parser.add_argument("--variant", help="nom de la variante ; par défaut, le modèle")
    parser.add_argument("--k", type=int, default=1)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--run-id")
    args = parser.parse_args(argv)

    items = [json.loads(line) for line in args.items.read_text(encoding="utf-8").splitlines()]
    items = [i for i in items if i["split"] == args.split][: args.limit]
    reader, model = _reader(args.arm)
    variant = args.variant or model
    executions = asyncio.run(run_arm(items, reader, variant, model, k=args.k, workers=args.workers))

    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    run_dir = RUNS_DIR / (args.run_id or f"{stamp}-{args.split}-{variant.replace('/', '_')}")
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "executions.jsonl").write_text(
        "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in executions), encoding="utf-8"
    )
    summary = {
        "split": args.split,
        "arm": args.arm,
        "k": args.k,
        "items": len(items),
        "created_at": stamp,
        "variants": summarize(items, executions),
    }
    (run_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary["variants"], ensure_ascii=False, indent=2))
    print(f"Run écrit dans {run_dir}")


if __name__ == "__main__":
    main()
