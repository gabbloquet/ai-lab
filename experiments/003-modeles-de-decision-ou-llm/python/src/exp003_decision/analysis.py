"""Analyse du run final de l'étape 1 (protocole figé au commit de gel, README de la 003).

Quatre comparaisons appariées « modèle de décision (B) contre LLM (A) » sur `correct`, en
`higher_better`, sur les items `test` seuls ; pᵢ est la moyenne des k répétitions. La famille de
Holm réunit les quatre comparaisons (α = 0,05) et son verdict corrigé porte le verdict de l'étape.
Les règles de calcul sont celles de la spec withdrawal-decision v1, § 5.
"""

from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

from ailab_evals.withdrawal_decision import (
    FamilyMember,
    PairedScore,
    holm_family,
    paired_comparison,
    score_execution,
)

LLMS = ("mistral-small-2603", "mistral-large-4-0")
DECISION_MODELS = ("jev-1.14", "decider-v1.3-free")
PAIRS = tuple((dm, llm) for dm in DECISION_MODELS for llm in LLMS)
SMALLEST_GAP = 0.05  # plus petit écart qui compte, étape 1
ALPHA = 0.05


def per_item_mean(items: list[dict], executions: list[dict], variant: str, metric: str) -> dict:
    """pᵢ : moyenne de la métrique sur les répétitions d'un item où elle n'est pas nulle."""
    by_id = {item["id"]: item for item in items}
    values: dict[str, list[float]] = defaultdict(list)
    for execution in executions:
        if execution["variant"] != variant or execution["item_id"] not in by_id:
            continue
        value = score_execution(by_id[execution["item_id"]], execution)[metric]
        if value is not None:
            values[execution["item_id"]].append(float(value))
    return {item_id: sum(v) / len(v) for item_id, v in values.items()}


def _pairs(items: list[dict], executions: list[dict], a: str, b: str, metric: str) -> list:
    pa, pb = (
        per_item_mean(items, executions, a, metric),
        per_item_mean(items, executions, b, metric),
    )
    return [
        PairedScore(item["id"], item["split"], pa[item["id"]], pb[item["id"]])
        for item in items
        if item["id"] in pa and item["id"] in pb
    ]


def _variant_summary(items: list[dict], executions: list[dict], variant: str) -> dict:
    test_ids = {item["id"] for item in items if item["split"] == "test"}
    mine = [e for e in executions if e["variant"] == variant and e["item_id"] in test_ids]
    by_id = {item["id"]: item for item in items}
    scores = [score_execution(by_id[e["item_id"]], e) for e in mine]
    accuracies = [s["facts_accuracy"] for s in scores if s["facts_accuracy"] is not None]
    costs = [e["cost_usd"] for e in mine if e["cost_usd"] is not None]
    latencies = [e["latency_s"] for e in mine if e["latency_s"] is not None]
    wrong: dict[str, int] = defaultdict(int)
    for s in scores:
        for name in s["wrong_facts"]:
            wrong[name] += 1
    return {
        "executions": len(mine),
        "errors": sum(1 for e in mine if e["error"]),
        "correct": sum(s["correct"] for s in scores) / len(scores) if scores else None,
        "valid": sum(s["valid"] for s in scores) / len(scores) if scores else None,
        "facts_accuracy": sum(accuracies) / len(accuracies) if accuracies else None,
        "cost_usd_per_decision": sum(costs) / len(costs) if costs else None,
        "cost_usd_total": sum(costs) if costs else None,
        "latency_s_median": statistics.median(latencies) if latencies else None,
        "wrong_facts": dict(sorted(wrong.items(), key=lambda kv: -kv[1])),
    }


def analyze_step1(items: list[dict], executions: list[dict]) -> dict:
    members = []
    comparisons = []
    for dm, llm in PAIRS:
        pairs = _pairs(items, executions, llm, dm, "correct")
        members.append(FamilyMember(f"{dm} vs {llm}", "higher_better", pairs))
        comparisons.append({"name": f"{dm} vs {llm}", **paired_comparison(pairs, "higher_better")})
    for comparison, holm in zip(comparisons, holm_family(members, alpha=ALPHA), strict=True):
        comparison |= {"p_holm": holm["p_holm"], "verdict_holm": holm["verdict_holm"]}
        low, high = comparison["ci_low"], comparison["ci_high"]
        if low is not None:
            comparison["excludes_loss_of_gap"] = low > -SMALLEST_GAP
            comparison["excludes_gain_of_gap"] = high < SMALLEST_GAP
    secondary = {}
    for dm, llm in PAIRS:
        pairs = _pairs(items, executions, llm, dm, "facts_accuracy")
        secondary[f"{dm} vs {llm}"] = {"facts_accuracy": paired_comparison(pairs, "higher_better")}
    variants = {v: _variant_summary(items, executions, v) for v in (*LLMS, *DECISION_MODELS)}
    return {"comparisons": comparisons, "secondary": secondary, "variants": variants}


def main(argv: list[str] | None = None) -> None:
    """analysis <items.jsonl> <run_dir>... : écrit l'analyse en JSON sur la sortie standard."""
    args = argv if argv is not None else sys.argv[1:]
    items = [json.loads(line) for line in Path(args[0]).read_text(encoding="utf-8").splitlines()]
    executions = []
    for run_dir in args[1:]:
        lines = (Path(run_dir) / "executions.jsonl").read_text(encoding="utf-8").splitlines()
        executions += [json.loads(line) for line in lines]
    print(json.dumps(analyze_step1(items, executions), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
