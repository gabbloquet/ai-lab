import json
from datetime import date
from pathlib import Path

import pytest
from consommation_withdrawal_draft import (
    CASE_SCHEMA,
    SERVICE_DATE_GAP,
    export_requests,
    fact_statements,
    french_date,
    import_texts,
    render_request,
    session_draft,
)
from consommation_withdrawal_plan import plan_cases
from consommation_withdrawal_rules import ContractObject

PLANS = plan_cases(400, seed=7)


def first(family: str, **attrs: object):
    for p in PLANS:
        if p.family == family and all(getattr(p, k) == v for k, v in attrs.items()):
            return p
    raise LookupError(family)


def test_french_date() -> None:
    assert french_date(date(2026, 3, 1)) == "le 1er mars 2026"
    assert french_date(date(2026, 12, 25)) == "le 25 décembre 2026"


def test_statements_always_give_channel_item_information_and_request() -> None:
    p = first("plain")
    text = "\n".join(fact_statements(p))

    assert p.channel in text
    assert p.item in text
    assert "informations sur la possibilité de renoncer" in text
    assert french_date(p.dates.withdrawal_date) in text
    assert french_date(p.dates.conclusion_date) in text


def test_statements_state_missing_information_and_its_late_arrival() -> None:
    p = next(p for p in PLANS if p.dates.withdrawal_info_late_date is not None)
    text = "\n".join(fact_statements(p))

    assert "n'a remis aucune information" in text
    assert french_date(p.dates.withdrawal_info_late_date) in text


def test_statements_spell_out_negatives_of_near_exclusions() -> None:
    p = next(
        p
        for p in PLANS
        if p.family == "near_exclusion"
        and p.facts.contract_object == ContractObject.SERVICE
        and p.dates.service_fully_performed_date is not None
    )
    text = "\n".join(fact_statements(p))

    assert "n'a pas reconnu" in text
    assert "a demandé expressément" in text


def test_sealed_goods_say_whether_the_seal_was_broken() -> None:
    sealed = [p for p in PLANS if p.facts.hygiene_sealed or p.facts.sealed_media_or_software]
    for p in sealed:
        text = "\n".join(fact_statements(p))
        expected = "a ouvert" if p.facts.unsealed_by_consumer else "n'a pas été ouvert"
        assert expected in text, p.case_id


def test_request_carries_system_prompt_statements_and_schema() -> None:
    p = first("exclusion")
    system, user, schema = render_request(p, "Consignes.")

    assert system == "Consignes."
    for statement in fact_statements(p):
        assert statement in user
    assert schema == CASE_SCHEMA
    assert p.outcome.value not in user  # le rédacteur ne voit pas l'issue


def test_export_gives_one_request_per_case_without_the_outcome() -> None:
    rows = export_requests(PLANS[:5], "Consignes.")

    assert [r["case_id"] for r in rows] == [p.case_id for p in PLANS[:5]]
    for row, p in zip(rows, PLANS[:5], strict=True):
        assert row["request"] == render_request(p, "Consignes.")[1]


def test_session_draft_records_provenance() -> None:
    draft = session_draft(PLANS[0], "Texte.", "", "Consignes.")

    assert draft["case_id"] == PLANS[0].case_id
    assert draft["output"] == {"case_text": "Texte.", "doubt": ""}
    assert draft["model"] == "claude-opus-5-5"
    assert "session" in draft["harness"]
    assert len(draft["prompt_sha256"]) == 64


def test_import_never_rewrites_and_rejects_unknown_cases(tmp_path: Path) -> None:
    texts = tmp_path / "texts.jsonl"
    rows = [
        {"case_id": p.case_id, "case_text": f"Texte {p.case_id}.", "doubt": ""} for p in PLANS[:3]
    ]
    texts.write_text("".join(json.dumps(r) + "\n" for r in rows))
    drafts = tmp_path / "drafts"

    assert import_texts(PLANS, texts, drafts, "Consignes.") == [p.case_id for p in PLANS[:3]]
    assert import_texts(PLANS, texts, drafts, "Consignes.") == []
    texts.write_text(json.dumps({"case_id": "Z9999", "case_text": "x", "doubt": ""}) + "\n")
    with pytest.raises(ValueError):
        import_texts(PLANS, texts, drafts, "Consignes.")


def test_dated_service_gets_a_service_date_after_the_request() -> None:
    p = next(p for p in PLANS if p.facts.fixed_date_or_period)
    text = "\n".join(fact_statements(p))

    service_day = p.dates.withdrawal_date + SERVICE_DATE_GAP
    assert service_day > p.dates.withdrawal_date
    assert f"doit être fourni {french_date(service_day)}" in text


def test_sealed_goods_state_why_they_cannot_be_sent_back() -> None:
    hygiene = next(p for p in PLANS if p.facts.hygiene_sealed)
    media = next(p for p in PLANS if p.facts.sealed_media_or_software)

    assert "pour des raisons d'hygiène" in "\n".join(fact_statements(hygiene))
    assert "livré sous scellé" in "\n".join(fact_statements(media))


def test_system_prompt_asks_for_dates_in_digits() -> None:
    from consommation_withdrawal_draft import SYSTEM_PROMPT_PATH

    prompt = SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")
    assert "le jour et l'année en chiffres" in prompt
