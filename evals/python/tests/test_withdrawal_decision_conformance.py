"""Rejoue les vecteurs de conformance de la spec withdrawal-decision v1 (SPEC.md § 7) : le scorer
Python est conforme s'il reproduit exactement les entiers, les booléens, les chaînes, les listes
et les `null`, et les nombres réels à 1e-9 près."""

import json
from pathlib import Path

import pytest

from ailab_evals import withdrawal_decision as scorer

SPEC_DIR = Path(__file__).resolve().parents[2] / "spec" / "withdrawal-decision" / "v1"
TOLERANCE = 1e-9


def _vectors(kind: str) -> list[dict]:
    lines = (SPEC_DIR / "conformance.jsonl").read_text(encoding="utf-8").splitlines()
    return [v for v in map(json.loads, lines) if v["kind"] == kind]


def _assert_conforms(actual, expected, where: str) -> None:
    if isinstance(expected, dict):
        assert isinstance(actual, dict) and set(actual) == set(expected), f"{where}: {actual!r}"
        for key, want in expected.items():
            _assert_conforms(actual[key], want, f"{where}.{key}")
    elif isinstance(expected, list):
        assert isinstance(actual, list) and len(actual) == len(expected), f"{where}: {actual!r}"
        for index, (got, want) in enumerate(zip(actual, expected, strict=True)):
            _assert_conforms(got, want, f"{where}[{index}]")
    elif isinstance(expected, float):
        assert isinstance(actual, float), f"{where}: {actual!r}"
        assert abs(actual - expected) <= TOLERANCE, f"{where}: {actual} au lieu de {expected}"
    else:
        assert actual == expected and type(actual) is type(expected), f"{where}: {actual!r}"


@pytest.mark.parametrize("vector", _vectors("execution"), ids=lambda v: v["id"])
def test_scores_each_execution_like_the_spec(vector: dict) -> None:
    _assert_conforms(
        scorer.score_execution(vector["item"], vector["execution"]),
        vector["expected"],
        vector["id"],
    )


@pytest.mark.parametrize("vector", _vectors("comparison"), ids=lambda v: v["id"])
def test_compares_each_paired_series_like_the_spec(vector: dict) -> None:
    pairs = [
        scorer.PairedScore(e["item_id"], e["split"], e["p_a"], e["p_b"]) for e in vector["items"]
    ]

    result = scorer.paired_comparison(pairs, vector["direction"])

    _assert_conforms(result, vector["expected"], vector["id"])


def test_fact_names_follow_the_execution_schema() -> None:
    schema = json.loads((SPEC_DIR / "execution.schema.json").read_text(encoding="utf-8"))
    facts = schema["properties"]["facts"]["oneOf"][1]

    assert list(facts["properties"]) == list(scorer.FACT_NAMES)
