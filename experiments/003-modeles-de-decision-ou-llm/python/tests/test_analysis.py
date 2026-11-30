import pytest

from exp003_decision.analysis import PAIRS, analyze_step1, per_item_mean


def item(i: int, split: str = "test") -> dict:
    return {
        "id": f"wd-{split}-W{i:04d}",
        "split": split,
        "facts": {},
        "expected": {"outcome": "yes"},
    }


def execution(item_id: str, variant: str, repeat: int, outcome: str, cost: float = 0.01) -> dict:
    return {
        "item_id": item_id,
        "variant": variant,
        "model": variant,
        "repeat": repeat,
        "facts": None,
        "outcome": outcome,
        "usage": None,
        "cost_usd": cost,
        "latency_s": 1.0,
        "error": None,
    }


def test_per_item_mean_averages_the_repeats() -> None:
    items = [item(0)]
    executions = [
        execution("wd-test-W0000", "jev-1.14", r, o) for r, o in enumerate(["yes", "no", "yes"])
    ]

    assert per_item_mean(items, executions, "jev-1.14", "correct") == {
        "wd-test-W0000": pytest.approx(2 / 3)
    }


def test_analysis_compares_the_four_pairs_with_holm_on_test_only() -> None:
    items = [item(i) for i in range(10)] + [item(i, "dev") for i in range(10, 13)]
    executions = []
    for it in items:
        for r in range(3):
            executions.append(
                execution(
                    it["id"], "mistral-small-2603", r, "yes" if int(it["id"][-1]) % 2 else "no"
                )
            )
            for v in ("mistral-large-4-0", "jev-1.14", "decider-v1.3-free"):
                executions.append(execution(it["id"], v, r, "yes"))

    result = analyze_step1(items, executions)

    names = [c["name"] for c in result["comparisons"]]
    assert names == [f"{dm} vs {llm}" for dm, llm in PAIRS]
    small = next(c for c in result["comparisons"] if c["name"] == "jev-1.14 vs mistral-small-2603")
    assert small["n"] == 10  # les items dev sont exclus
    assert small["delta"] == pytest.approx(0.5)
    large = next(c for c in result["comparisons"] if c["name"] == "jev-1.14 vs mistral-large-4-0")
    assert large["delta"] == 0.0 and large["verdict_holm"] == "inconclusive"
    assert {"p_holm", "verdict_holm", "verdict", "ci_low", "ci_high"} <= set(small)
    assert result["variants"]["jev-1.14"]["correct"] == 1.0
    assert result["variants"]["jev-1.14"]["cost_usd_per_decision"] == pytest.approx(0.01)
