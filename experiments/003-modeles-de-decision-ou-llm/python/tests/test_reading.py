import asyncio

from consommation_withdrawal_facts import closed_facts_schema, facts_to_json
from consommation_withdrawal_plan import plan_cases
from pydantic_ai.models.test import TestModel

from exp003_decision.reading import (
    STEP1_ARTICLES,
    LlmReader,
    decision_state,
    facts_model,
    load_articles,
)

SCHEMA = closed_facts_schema()


def test_articles_of_the_step_1_perimeter_are_loaded_in_order() -> None:
    articles = load_articles(STEP1_ARTICLES)

    assert [a["num"] for a in articles] == list(STEP1_ARTICLES)
    assert "quatorze jours" in next(a["text"] for a in articles if a["num"] == "L221-18")


def test_facts_model_has_the_25_facts_with_their_descriptions() -> None:
    model_schema = facts_model().model_json_schema()

    assert list(model_schema["properties"]) == list(SCHEMA["properties"])
    for name, prop in SCHEMA["properties"].items():
        assert model_schema["properties"][name]["description"] == prop["description"]


def test_decision_state_puts_instructions_articles_then_case() -> None:
    state = decision_state("Le cas de Marie.")

    assert state.index("Tu lis un cas") < state.index("L221-18") < state.index("Le cas de Marie.")


def test_llm_reader_returns_schema_facts_and_usage() -> None:
    expected = facts_to_json(plan_cases(5, 1)[0].facts)
    reader = LlmReader(TestModel(custom_output_args=expected))

    reading = asyncio.run(reader.read("Le cas."))

    assert reading.facts == expected
    assert reading.error is None
    assert reading.usage["input_tokens"] > 0


def test_llm_reader_records_an_error_instead_of_raising() -> None:
    reader = LlmReader(TestModel(custom_output_args={"conclusion_mode": "teleportation"}))

    reading = asyncio.run(reader.read("Le cas."))

    assert reading.facts is None
    assert reading.error is not None


def test_llm_reader_retries_transient_server_errors() -> None:
    from pydantic_ai.exceptions import ModelUnavailableError

    from exp003_decision import reading as module

    expected = facts_to_json(plan_cases(5, 1)[0].facts)
    reader = LlmReader(TestModel(custom_output_args=expected), backoff_s=0.0)
    calls = {"n": 0}
    real_run = reader._agent.run

    async def flaky(prompt):
        calls["n"] += 1
        if calls["n"] < 3:
            raise ModelUnavailableError("m", "upstream connect error")
        return await real_run(prompt)

    reader._agent.run = flaky  # type: ignore[method-assign]
    reading = asyncio.run(reader.read("Le cas."))

    assert reading.error is None and reading.facts == expected
    assert calls["n"] == 3
    assert module.TRANSIENT_RETRIES >= 2


def test_llm_reader_gives_up_after_the_retries() -> None:
    from pydantic_ai.exceptions import ModelUnavailableError

    reader = LlmReader(TestModel(), backoff_s=0.0)

    async def down(prompt):
        raise ModelUnavailableError("m", "upstream connect error")

    reader._agent.run = down  # type: ignore[method-assign]
    reading = asyncio.run(reader.read("Le cas."))

    assert reading.facts is None and "ModelUnavailableError" in reading.error
