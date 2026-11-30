import asyncio
import json
from pathlib import Path

import pytest
from consommation_withdrawal_facts import facts_to_json
from consommation_withdrawal_plan import plan_cases
from jsonschema import Draft202012Validator

from exp003_decision.decisions_client import DecisionResult, DecisionsRateLimited
from exp003_decision.reading import Reading
from exp003_decision.run import DecisionReader, execute, run_arm, summarize

SPEC = Path(__file__).resolve().parents[4] / "evals" / "spec" / "withdrawal-decision" / "v1"
VALIDATOR = Draft202012Validator(json.loads((SPEC / "execution.schema.json").read_text()))


def item_of(plan, split="dev") -> dict:
    d = plan.dates
    return {
        "id": f"wd-{split}-{plan.case_id}",
        "split": split,
        "case_text": f"Texte {plan.case_id}.",
        "facts": facts_to_json(plan.facts),
        "dates": {
            "conclusion_date": d.conclusion_date.isoformat(),
            "receipt_dates": [r.isoformat() for r in d.receipt_dates],
            "withdrawal_date": d.withdrawal_date.isoformat(),
            "withdrawal_info_late_date": None
            if d.withdrawal_info_late_date is None
            else d.withdrawal_info_late_date.isoformat(),
            "service_fully_performed_date": None
            if d.service_fully_performed_date is None
            else d.service_fully_performed_date.isoformat(),
            "performance_start_date": None
            if d.performance_start_date is None
            else d.performance_start_date.isoformat(),
        },
        "expected": {"outcome": plan.outcome.value, "deadline": None},
    }


PLANS = plan_cases(30, seed=4)
ITEMS = [item_of(p) for p in PLANS]


class EchoReader:
    """Rend les vrais faits, sauf un fait qu'on lui demande d'effacer."""

    def __init__(self, drop: str | None = None) -> None:
        self.drop = drop
        self.by_text = {item["case_text"]: item for item in ITEMS}

    async def read(self, case_text: str) -> Reading:
        facts = dict(self.by_text[case_text]["facts"])
        if self.drop:
            facts[self.drop] = None
        return Reading(facts, {"input_tokens": 10, "output_tokens": 5}, 0.1, None)


def test_execution_is_canonical_and_outcome_comes_from_the_rules() -> None:
    execution = asyncio.run(execute(ITEMS[0], EchoReader(), "llm", "m", 0, day="2026-11-26"))

    VALIDATOR.validate(execution)
    assert execution["outcome"] == ITEMS[0]["expected"]["outcome"]


def test_missing_fact_gives_no_outcome() -> None:
    execution = asyncio.run(
        execute(ITEMS[0], EchoReader("perishable"), "llm", "m", 0, day="2026-11-26")
    )

    VALIDATOR.validate(execution)
    assert execution["outcome"] is None


def test_run_arm_repeats_each_item_and_summary_scores_them() -> None:
    executions = asyncio.run(run_arm(ITEMS, EchoReader(), "llm", "m", k=2, workers=4))

    assert len(executions) == 2 * len(ITEMS)
    summary = summarize(ITEMS, executions)
    assert summary["llm"]["correct"] == 1.0
    assert summary["llm"]["invalid_rate"] == 0.0
    assert summary["llm"]["executions"] == 60


class FakeClient:
    def __init__(self, answers: dict, fail_first: int = 0) -> None:
        self.answers, self.fail_first, self.calls = answers, fail_first, 0

    def decide(self, model, state, questions) -> DecisionResult:
        self.calls += 1
        if self.calls <= self.fail_first:
            raise DecisionsRateLimited("quota", 0.0)
        return DecisionResult(model, self.answers, {"input_tokens": 100}, 0.0)


def test_decision_reader_retries_after_a_rate_limit_and_reads_answers() -> None:
    answers = {"perishable": {"type": "noul", "noul": 0.8}}
    reader = DecisionReader(
        FakeClient(answers, fail_first=1), "perplexity/x:free", min_interval_s=0.0
    )

    reading = asyncio.run(reader.read("Le cas."))

    assert reading.error is None
    assert reading.facts["perishable"] is True
    assert reading.facts["conclusion_mode"] is None
    assert reader.last_cost_usd == 0.0


def test_llm_cost_comes_from_the_dated_price_table() -> None:
    execution = asyncio.run(
        execute(ITEMS[0], EchoReader(), "llm", "mistral-small-2603", 0, day="2026-11-26")
    )

    assert execution["cost_usd"] == pytest.approx((10 * 0.15 + 5 * 0.60) / 1_000_000)


def test_flush_with_deadline_gives_up_on_a_stuck_flush() -> None:
    import threading

    from exp003_decision.run import flush_with_deadline

    release = threading.Event()
    assert flush_with_deadline(lambda: None, seconds=1.0) is True
    assert flush_with_deadline(lambda: release.wait(5), seconds=0.05) is False
    release.set()


def test_decision_reader_retries_server_errors_but_not_missing_credits() -> None:
    from exp003_decision.decisions_client import DecisionsError

    class Flaky(FakeClient):
        def decide(self, model, state, questions):
            self.calls += 1
            if self.calls == 1:
                raise DecisionsError(500, "Internal Server Error")
            return super().decide(model, state, questions)

    reader = DecisionReader(
        Flaky({"perishable": {"type": "noul", "noul": 0.8}}), "m", min_interval_s=0.0, backoff_s=0.0
    )
    assert asyncio.run(reader.read("Le cas.")).error is None

    class Broke(FakeClient):
        def decide(self, model, state, questions):
            self.calls += 1
            raise DecisionsError(402, "Insufficient credits")

    client = Broke({})
    reading = asyncio.run(DecisionReader(client, "m", min_interval_s=0.0, backoff_s=0.0).read("x"))
    assert "402" in reading.error and client.calls == 1
