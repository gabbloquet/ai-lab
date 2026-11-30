"""Run de l'étape 1 de la 003 : chaque bras lit les cas, les règles en tirent l'issue.

Les exécutions suivent la forme canonique de la spec withdrawal-decision v1 (§ 3.2) ; le résumé
applique son scorer. Le coût d'un modèle de décision vient de `usage.cost` ; celui d'un LLM vient
du barème daté de pricing.py, au jour du run. `--langfuse` trace le run dans le Langfuse local.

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
import threading
import time
from collections import defaultdict
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Protocol

from consommation_holidays import public_holidays
from consommation_withdrawal_facts import facts_from_json
from consommation_withdrawal_rules import CaseDates, decide

from ailab_evals.withdrawal_decision import score_execution
from exp003_decision.decisions_client import DecisionsClient, DecisionsError, DecisionsRateLimited
from exp003_decision.pricing import PRICE_SOURCES, cost_usd
from exp003_decision.questions import build_questions, facts_from_answers
from exp003_decision.reading import LlmReader, Reading, decision_state
from exp003_decision.tracing import LangfuseTracing, NoTracing

HOLIDAYS = public_holidays(2025, 2028)
RUNS_DIR = Path(__file__).resolve().parents[3] / "runs"
ROOT = Path(__file__).resolve().parents[5]
FREE_MODEL_INTERVAL_S = 3.2  # 20 requêtes par minute pour un modèle :free (limites OpenRouter)
MAX_RATE_LIMIT_RETRIES = 5
SERVER_ERROR_RETRIES = 4


class Reader(Protocol):
    async def read(self, case_text: str) -> Reading: ...


class DecisionReader:
    """Le bras modèle de décision : une requête, 25 questions, au rythme du quota."""

    def __init__(
        self, client: DecisionsClient, model: str, *, min_interval_s: float, backoff_s: float = 5.0
    ) -> None:
        self._client, self._model, self._interval = client, model, min_interval_s
        self._backoff_s = backoff_s
        self._questions = build_questions()
        self._lock = asyncio.Lock()
        self._last_call = 0.0
        self.last_cost_usd: float | None = None

    async def read(self, case_text: str) -> Reading:
        start = time.monotonic()
        server_errors = 0
        for _ in range(MAX_RATE_LIMIT_RETRIES + SERVER_ERROR_RETRIES + 1):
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
            except DecisionsError as error:
                # Une 5xx d'OpenRouter est une panne : on relance. Une 402 (crédits), non.
                if error.status >= 500 and server_errors < SERVER_ERROR_RETRIES:
                    await asyncio.sleep(self._backoff_s * 2**server_errors)
                    server_errors += 1
                    continue
                return Reading(None, {}, time.monotonic() - start, f"DecisionsError: {error}")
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


async def execute(item: dict, reader, variant: str, model: str, repeat: int, *, day: str) -> dict:
    """Une exécution canonique (spec § 3.2) : faits lus, puis issue calculée par les règles."""
    reading = await reader.read(item["case_text"])
    outcome = None
    facts = reading.facts
    if facts is not None and reading.error is None and all(v is not None for v in facts.values()):
        outcome = decide(facts_from_json(facts), _dates(item), HOLIDAYS).outcome.value
    if isinstance(reader, DecisionReader):
        cost = reader.last_cost_usd
    else:
        cost = cost_usd(model, reading.usage or {}, day=day)
    return {
        "item_id": item["id"],
        "variant": variant,
        "model": model,
        "repeat": repeat,
        "facts": facts,
        "outcome": outcome,
        "usage": reading.usage or None,
        "cost_usd": cost,
        "latency_s": reading.latency_s,
        "error": reading.error,
    }


async def run_arm(
    items: list[dict],
    reader,
    variant: str,
    model: str,
    *,
    k: int,
    workers: int,
    tracer=None,
    day: str | None = None,
) -> list[dict]:
    semaphore = asyncio.Semaphore(workers)
    tracer = tracer or NoTracing()
    day = day or datetime.now(UTC).date().isoformat()

    async def one(item: dict, repeat: int) -> dict:
        async with semaphore:
            with tracer.execution(item=item, variant=variant, repeat=repeat) as observe:
                execution = await execute(item, reader, variant, model, repeat, day=day)
                observe(execution, score_execution(item, execution))
                return execution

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


def _langfuse(run_id: str, split: str) -> LangfuseTracing:
    """Le traceur du Langfuse local, après avoir vérifié qu'il répond."""
    from langfuse import Langfuse

    from ailab_evals.langfuse_setup import check_reachable, credentials

    base_url, public_key, secret_key = credentials(ROOT / "infra/langfuse/.env")
    check_reachable(base_url)
    client = Langfuse(public_key=public_key, secret_key=secret_key, base_url=base_url)
    return LangfuseTracing(client, run_id=run_id, split=split)


def flush_with_deadline(flush, *, seconds: float) -> bool:
    """Lance `flush` et l'abandonne après `seconds` : un Langfuse qui ne répond plus ne doit pas
    bloquer la fin d'un run (incident de la 002). Vrai s'il a fini sans erreur à temps."""
    outcome: list[bool] = []

    def run() -> None:
        try:
            flush()
        except Exception:  # noqa: BLE001
            outcome.append(False)
        else:
            outcome.append(True)

    thread = threading.Thread(target=run, name="langfuse-flush", daemon=True)
    thread.start()
    thread.join(seconds)
    return bool(outcome and outcome[0])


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
    parser.add_argument("--langfuse", action="store_true", help="tracer le run dans Langfuse")
    args = parser.parse_args(argv)

    items = [json.loads(line) for line in args.items.read_text(encoding="utf-8").splitlines()]
    items = [i for i in items if i["split"] == args.split][: args.limit]
    reader, model = _reader(args.arm)
    variant = args.variant or model
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    run_id = args.run_id or f"{stamp}-{args.split}-{variant.replace('/', '_')}"
    tracer = _langfuse(run_id, args.split) if args.langfuse else NoTracing()
    executions = asyncio.run(
        run_arm(items, reader, variant, model, k=args.k, workers=args.workers, tracer=tracer)
    )
    flushed = flush_with_deadline(tracer.flush, seconds=30.0)

    run_dir = RUNS_DIR / run_id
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
        "langfuse": args.langfuse,
        "langfuse_flushed": flushed,
        "prices": PRICE_SOURCES,
        "variants": summarize(items, executions),
    }
    (run_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary["variants"], ensure_ascii=False, indent=2))
    print(f"Run écrit dans {run_dir}")


if __name__ == "__main__":
    main()
