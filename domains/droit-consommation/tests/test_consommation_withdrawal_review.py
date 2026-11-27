import json
from pathlib import Path

import pytest
from consommation_withdrawal_check import ExtractorResult, load_verdicts
from consommation_withdrawal_review import (
    VERDICTS_SCHEMA,
    case_ids_of,
    review_file,
    verdicts_from_response,
)

REVIEW = "# Relecture\n\nConsigne.\n\n## Cas W0000\n\nTexte A.\n\n## Cas W0001\n\nTexte B.\n"


def test_case_ids_are_read_from_the_review_file() -> None:
    assert case_ids_of(REVIEW) == ["W0000", "W0001"]


def test_verdicts_must_cover_each_case_exactly_once() -> None:
    ok = {
        "verdicts": [
            {"case_id": "W0000", "verdict": "ok", "reason": ""},
            {"case_id": "W0001", "verdict": "rewrite", "reason": "Date floue."},
        ]
    }

    assert verdicts_from_response(json.dumps(ok), ["W0000", "W0001"]) == ok["verdicts"]
    with pytest.raises(ValueError):
        verdicts_from_response(json.dumps({"verdicts": ok["verdicts"][:1]}), ["W0000", "W0001"])
    with pytest.raises(ValueError):
        twice = {"verdicts": ok["verdicts"] + ok["verdicts"][:1]}
        verdicts_from_response(json.dumps(twice), ["W0000", "W0001"])
    with pytest.raises(ValueError):
        verdicts_from_response("pas du json", ["W0000"])


class FakeReviewer:
    def __init__(self) -> None:
        self.prompts: list[str] = []

    def extract(self, system: str, text: str, schema: dict) -> ExtractorResult:
        self.prompts.append(text)
        verdicts = [{"case_id": c, "verdict": "ok", "reason": ""} for c in case_ids_of(text)]
        return ExtractorResult("fake-gemini", json.dumps({"verdicts": verdicts}), {})


def test_review_file_writes_jsonl_verdicts_next_to_it(tmp_path: Path) -> None:
    review = tmp_path / "dev-1.md"
    review.write_text(REVIEW, encoding="utf-8")
    reviewer = FakeReviewer()

    out = review_file(review, reviewer)

    assert out == tmp_path / "dev-1-verdicts.jsonl"
    assert load_verdicts(out) == {
        "W0000": {"verdict": "ok", "reason": ""},
        "W0001": {"verdict": "ok", "reason": ""},
    }
    assert reviewer.prompts == [REVIEW]
    assert review_file(review, reviewer) == out  # déjà relu : pas de nouvel appel
    assert len(reviewer.prompts) == 1


def test_schema_is_strict() -> None:
    item = VERDICTS_SCHEMA["properties"]["verdicts"]["items"]
    assert item["properties"]["verdict"]["enum"] == ["ok", "rewrite"]
    assert item["additionalProperties"] is False
