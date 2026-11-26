from contextlib import contextmanager

import pytest

from exp003_decision.pricing import PRICES, cost_usd
from exp003_decision.tracing import LangfuseTracing, NoTracing


def test_cost_uses_the_price_in_force_on_the_run_day() -> None:
    usage = {"input_tokens": 1_000_000, "output_tokens": 500_000}

    assert cost_usd("mistral-small-2603", usage, day="2026-11-26") == pytest.approx(0.15 + 0.30)
    assert cost_usd("mistral-large-4-0", usage, day="2026-11-26") == pytest.approx(0.70 + 1.05)
    assert cost_usd("ministral-14b-2512", usage, day="2026-11-26") == pytest.approx(0.20 + 0.10)


def test_cost_is_none_without_price_or_tokens() -> None:
    assert cost_usd("inconnu", {"input_tokens": 1, "output_tokens": 1}, day="2026-11-26") is None
    assert cost_usd("mistral-small-2603", {}, day="2026-11-26") is None
    assert (
        cost_usd("mistral-small-2603", {"input_tokens": 1, "output_tokens": 1}, day="2020-01-01")
        is None
    )


def test_every_llm_of_the_protocol_has_a_price() -> None:
    assert {"mistral-small-2603", "mistral-large-4-0", "ministral-14b-2512"} <= set(PRICES)


class FakeSpan:
    def __init__(self) -> None:
        self.output = None

    def update(self, output=None, **kwargs) -> None:
        self.output = output


class FakeClient:
    def __init__(self) -> None:
        self.scores: list[tuple[str, float, str]] = []
        self.spans: list[FakeSpan] = []
        self.flushed = False

    @contextmanager
    def start_as_current_observation(self, **kwargs):
        span = FakeSpan()
        self.spans.append(span)
        yield span

    def get_current_trace_id(self) -> str:
        return "trace-1"

    def create_score(self, *, name, value, trace_id, data_type) -> None:
        self.scores.append((name, value, data_type))

    def flush(self) -> None:
        self.flushed = True


@contextmanager
def no_propagation(**kwargs):
    yield


def test_langfuse_tracing_records_output_and_spec_scores() -> None:
    client = FakeClient()
    tracer = LangfuseTracing(
        client, run_id="r", split="dev", propagate=no_propagation, instrument=False
    )
    item = {"id": "wd-dev-W0000", "case_text": "Texte.", "family": "plain"}
    execution = {"facts": {"perishable": False}, "outcome": "yes", "error": None}
    score = {
        "correct": True,
        "valid": True,
        "missing_facts": 0,
        "facts_correct": 25,
        "facts_accuracy": 1.0,
        "wrong_facts": [],
    }

    with tracer.execution(item=item, variant="jev", repeat=0) as observe:
        observe(execution, score)

    assert client.spans[0].output == {
        "facts": {"perishable": False},
        "outcome": "yes",
        "error": None,
    }
    assert ("correct", 1.0, "BOOLEAN") in client.scores
    assert ("facts_accuracy", 1.0, "NUMERIC") in client.scores
    assert ("missing_facts", 0.0, "NUMERIC") in client.scores
    tracer.flush()
    assert client.flushed


def test_no_tracing_accepts_the_same_calls() -> None:
    with NoTracing().execution(item={"id": "x"}, variant="v", repeat=0) as observe:
        observe({}, {})
