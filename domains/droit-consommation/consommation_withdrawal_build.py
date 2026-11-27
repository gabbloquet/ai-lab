"""Assemble le golden set withdrawal-decision (003, étape 1) à partir du plan et des contrôles.

Un cas n'entre dans le golden set que s'il a un texte rédigé, un contrôle sans écart ni terme
interdit, et un verdict `ok` du relecteur. Sinon il bloque le build : aucun `items.jsonl` n'est
écrit tant qu'un cas bloque, pour ne jamais publier un split incomplet. Le rapport de build
liste les blocages ; un cas bloqué se réécrit, il n'est jamais retiré.

    uv run python domains/droit-consommation/consommation_withdrawal_build.py \\
        --split dev:150:2026
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime
from pathlib import Path

from consommation_holidays import public_holidays
from consommation_withdrawal_check import EXTRACTOR_MODEL, load_verdicts
from consommation_withdrawal_draft import GOLDEN_DIR, WRITER_HARNESS, WRITER_MODEL
from consommation_withdrawal_facts import facts_to_json
from consommation_withdrawal_plan import CasePlan, plan_cases
from consommation_withdrawal_rules import decide

HOLIDAYS = public_holidays(2025, 2028)
GENERATORS = (
    "domains/droit-consommation/consommation_holidays.py",
    "domains/droit-consommation/consommation_withdrawal_rules.py",
    "domains/droit-consommation/consommation_withdrawal_facts.py",
    "domains/droit-consommation/consommation_withdrawal_plan.py",
    "domains/droit-consommation/consommation_withdrawal_draft.py",
    "domains/droit-consommation/consommation_withdrawal_check.py",
    "domains/droit-consommation/consommation_withdrawal_build.py",
)
REVIEWER = "gemini-4-carbon, Agent Platform, multi-région eu (consommation_withdrawal_review.py)"


@dataclass(frozen=True)
class SplitConfig:
    split: str
    n: int
    seed: int


def _iso(day: date | None) -> str | None:
    return None if day is None else day.isoformat()


def _item(split: str, p: CasePlan, text: str) -> dict:
    d = p.dates
    decision = decide(p.facts, d, HOLIDAYS)
    if decision.outcome != p.outcome:  # garde : le plan et les règles doivent concorder
        raise AssertionError(f"{p.case_id} : plan {p.outcome}, règles {decision.outcome}")
    return {
        "id": f"wd-{split}-{p.case_id}",
        "split": split,
        "family": p.family,
        "exclusion": p.exclusion,
        "case_text": text,
        "facts": facts_to_json(p.facts),
        "dates": {
            "conclusion_date": _iso(d.conclusion_date),
            "receipt_dates": [_iso(r) for r in d.receipt_dates],
            "withdrawal_date": _iso(d.withdrawal_date),
            "withdrawal_info_late_date": _iso(d.withdrawal_info_late_date),
            "service_fully_performed_date": _iso(d.service_fully_performed_date),
            "performance_start_date": _iso(d.performance_start_date),
        },
        "expected": {"outcome": decision.outcome.value, "deadline": _iso(decision.deadline)},
    }


def _blockers_of(
    p: CasePlan, draft: dict | None, check: dict | None, verdict: dict | None
) -> list[str]:
    if not draft or not (draft.get("output") or {}).get("case_text"):
        return ["pas de texte rédigé"]
    if check is None:
        return ["pas de contrôle"]
    reasons = []
    if check.get("mismatches") is None:
        reasons.append("extraction illisible")
    elif check["mismatches"]:
        reasons.append("écarts à l'extraction : " + ", ".join(check["mismatches"]))
    if check.get("banned_terms"):
        reasons.append("termes interdits : " + ", ".join(check["banned_terms"]))
    if reasons:
        return reasons
    if verdict is None:
        return ["pas de verdict de relecture"]
    if verdict["verdict"] != "ok":
        return [f"relecture : {verdict['verdict']} ({verdict['reason']})"]
    return []


def build_items(
    split: str,
    plans: Sequence[CasePlan],
    drafts: Mapping[str, dict],
    checks: Mapping[str, dict],
    verdicts: Mapping[str, dict],
) -> tuple[list[dict], dict[str, list[str]]]:
    """Les items d'un split, ou aucun s'il y a des blocages (renvoyés par cas)."""
    blockers: dict[str, list[str]] = {}
    items = []
    for p in plans:
        reasons = _blockers_of(
            p, drafts.get(p.case_id), checks.get(p.case_id), verdicts.get(p.case_id)
        )
        if reasons:
            blockers[p.case_id] = reasons
        else:
            items.append(_item(split, p, drafts[p.case_id]["output"]["case_text"]))
    return ([] if blockers else items), blockers


def load_split_verdicts(review_dir: Path, split: str) -> dict[str, dict]:
    """Les verdicts de tous les fichiers `<split>-*-verdicts.jsonl` (ou `<split>-verdicts`)."""
    verdicts: dict[str, dict] = {}
    for path in sorted(review_dir.glob(f"{split}*-verdicts.jsonl")):
        verdicts.update(load_verdicts(path))
    return verdicts


def _read_dir(directory: Path) -> dict[str, dict]:
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in directory.glob("*.json")}


def build(golden_dir: Path, version: str, configs: Sequence[SplitConfig]) -> dict:
    """Construit la version : items, manifeste et rapport, ou le rapport seul s'il y a blocage."""
    out = golden_dir / version
    out.mkdir(parents=True, exist_ok=True)
    all_items: list[dict] = []
    blockers: dict[str, list[str]] = {}
    prompts: set[str] = set()
    for config in configs:
        plans = plan_cases(config.n, config.seed)
        drafts = _read_dir(golden_dir / "drafts" / version / config.split)
        checks = _read_dir(golden_dir / "checks" / version / config.split)
        verdicts = load_split_verdicts(golden_dir / "review" / version, config.split)
        items, split_blockers = build_items(config.split, plans, drafts, checks, verdicts)
        all_items += items
        blockers |= {f"{config.split}/{k}": v for k, v in split_blockers.items()}
        prompts |= {d["prompt_sha256"] for d in drafts.values() if "prompt_sha256" in d}

    report = {
        "version": version,
        "created_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "splits": {c.split: {"n": c.n, "seed": c.seed} for c in configs},
        "items": len(all_items),
        "blockers": blockers,
    }
    (out / "build_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    if blockers:
        return report

    counts: dict[str, dict[str, dict[str, int]]] = {"outcome": {}, "family": {}}
    for config in configs:
        split_items = [i for i in all_items if i["split"] == config.split]
        counts["outcome"][config.split] = dict(
            Counter(i["expected"]["outcome"] for i in split_items)
        )
        counts["family"][config.split] = dict(Counter(i["family"] for i in split_items))
    manifest = {
        "dataset": "droit-consommation/golden/withdrawal-decision",
        "version": version,
        "generators": list(GENERATORS),
        "data_version": "v1",
        "splits": report["splits"],
        "writer": {"model": WRITER_MODEL, "harness": WRITER_HARNESS},
        "checker": EXTRACTOR_MODEL,
        "reviewer": REVIEWER,
        "prompt_sha256": sorted(prompts),
        "holidays": "L3133-1 du Code du travail, métropole, 2025 à 2028",
        "counts": counts,
    }
    (out / "items.jsonl").write_text(
        "".join(json.dumps(i, ensure_ascii=False) + "\n" for i in all_items), encoding="utf-8"
    )
    (out / "MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report


def _split_config(value: str) -> SplitConfig:
    split, n, seed = value.split(":")
    return SplitConfig(split, int(n), int(seed))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="v1")
    parser.add_argument(
        "--split",
        action="append",
        type=_split_config,
        required=True,
        help="split:n:graine, par exemple dev:150:2026 ; répétable",
    )
    args = parser.parse_args(argv)

    report = build(GOLDEN_DIR, args.version, args.split)
    if report["blockers"]:
        print(f"{len(report['blockers'])} cas bloquent le build ; rien n'est publié.")
        for case, reasons in list(report["blockers"].items())[:20]:
            print(f"  {case} : {' ; '.join(reasons)}")
    else:
        print(f"{report['items']} items écrits dans {GOLDEN_DIR / args.version}")


if __name__ == "__main__":
    main()
