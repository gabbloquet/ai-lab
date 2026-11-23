import json
from pathlib import Path

import pytest
from consommation_withdrawal_check import (
    ExtractorResult,
    banned_terms,
    check_case,
    load_verdicts,
    render_review,
    run_checks,
)
from consommation_withdrawal_facts import facts_to_json
from consommation_withdrawal_plan import plan_cases

PLANS = plan_cases(20, seed=5)


def draft_for(case_id: str, text: str = "Texte du cas.") -> dict:
    return {"case_id": case_id, "output": {"case_text": text, "doubt": ""}}


class EchoExtractor:
    """Rend les faits du plan, sauf ceux qu'on lui demande de fausser."""

    def __init__(self, flip: str | None = None) -> None:
        self.flip = flip
        self.calls = 0

    def extract(self, system: str, text: str, schema: dict) -> ExtractorResult:
        self.calls += 1
        plan = next(p for p in PLANS if p.case_id in text)
        data = facts_to_json(plan.facts)
        if self.flip:
            data[self.flip] = not data[self.flip]
        return ExtractorResult("fake-gemini", json.dumps(data), {})


def test_check_flags_facts_read_differently() -> None:
    p = PLANS[0]
    check = check_case(p, draft_for(p.case_id, f"Cas {p.case_id}."), EchoExtractor("perishable"))

    assert check["mismatches"] == ["perishable"]
    assert check["model"] == "fake-gemini"


def test_check_without_mismatch() -> None:
    p = PLANS[0]
    check = check_case(p, draft_for(p.case_id, f"Cas {p.case_id}."), EchoExtractor())

    assert check["mismatches"] == []


def test_unreadable_extraction_is_recorded_as_such() -> None:
    class Broken(EchoExtractor):
        def extract(self, system: str, text: str, schema: dict) -> ExtractorResult:
            return ExtractorResult("fake-gemini", "pas du json", {})

    check = check_case(PLANS[0], draft_for(PLANS[0].case_id), Broken())

    assert check["mismatches"] is None
    assert check["extracted"] is None


@pytest.mark.parametrize(
    ("text", "found"),
    [
        ("Il a signé un contrat hors établissement.", ["hors établissement"]),
        ("Son délai de rétractation est expiré.", ["délai de rétractation", "expiré"]),
        ("Selon l'article L221-28, rien.", ["L221-28"]),
        ("Marie achète une lampe en ligne le 3 mars 2026.", []),
    ],
)
def test_banned_terms(text: str, found: list[str]) -> None:
    assert banned_terms(text) == found


def test_run_checks_skips_done_cases_and_drafts_without_text(tmp_path: Path) -> None:
    drafts, checks = tmp_path / "drafts", tmp_path / "checks"
    drafts.mkdir()
    for p in PLANS[:3]:
        (drafts / f"{p.case_id}.json").write_text(
            json.dumps(draft_for(p.case_id, f"Cas {p.case_id}."))
        )
    (drafts / f"{PLANS[3].case_id}.json").write_text(
        json.dumps({"case_id": PLANS[3].case_id, "output": None})
    )
    extractor = EchoExtractor()

    assert run_checks(PLANS[:4], drafts, checks, extractor, workers=1) == [
        p.case_id for p in PLANS[:3]
    ]
    assert run_checks(PLANS[:4], drafts, checks, extractor, workers=1) == []
    assert extractor.calls == 3


def test_review_lists_each_case_with_its_facts_and_flags() -> None:
    p, q = PLANS[0], PLANS[1]
    drafts = {
        p.case_id: draft_for(p.case_id, "Texte A."),
        q.case_id: draft_for(q.case_id, "Texte B."),
    }
    checks = {p.case_id: {"mismatches": ["perishable"]}, q.case_id: {"mismatches": []}}
    review = render_review([p, q], drafts, checks)

    assert "Texte A." in review and "Texte B." in review
    assert "perishable" in review
    assert p.item in review
    assert '"verdict"' in review  # le format de réponse attendu
    assert p.outcome.value not in review.split("## Cas")[1]  # le relecteur ne voit pas l'issue


def test_load_verdicts(tmp_path: Path) -> None:
    path = tmp_path / "verdicts.jsonl"
    path.write_text(
        '{"case_id": "W0000", "verdict": "ok", "reason": ""}\n'
        '{"case_id": "W0001", "verdict": "rewrite", "reason": "Date manquante."}\n'
    )

    verdicts = load_verdicts(path)

    assert verdicts["W0001"] == {"verdict": "rewrite", "reason": "Date manquante."}
    with pytest.raises(ValueError):
        path.write_text('{"case_id": "W0000", "verdict": "peut-être", "reason": ""}\n')
        load_verdicts(path)


def test_review_chunks_split_plans_in_order() -> None:
    from consommation_withdrawal_check import review_chunks

    chunks = review_chunks(PLANS[:7], 3)

    assert [len(c) for c in chunks] == [3, 2, 2]
    assert [p for c in chunks for p in c] == PLANS[:7]
