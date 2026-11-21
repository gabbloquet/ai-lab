from dataclasses import asdict, fields

import jsonschema
import pytest
from consommation_withdrawal_facts import (
    FACT_DESCRIPTIONS,
    closed_facts_schema,
    facts_from_json,
    facts_to_json,
    mismatched_facts,
)
from consommation_withdrawal_plan import plan_cases
from consommation_withdrawal_rules import ClosedFacts

PLANS = plan_cases(100, seed=3)


def test_every_fact_has_a_french_description() -> None:
    assert set(FACT_DESCRIPTIONS) == {f.name for f in fields(ClosedFacts)}
    assert all(len(d) > 20 for d in FACT_DESCRIPTIONS.values())


def test_schema_accepts_every_planned_fact_set() -> None:
    schema = closed_facts_schema()
    for p in PLANS:
        jsonschema.validate(facts_to_json(p.facts), schema)


def test_schema_rejects_unknown_enum_value_and_missing_field() -> None:
    schema = closed_facts_schema()
    data = facts_to_json(PLANS[0].facts)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({**data, "contract_object": "house"}, schema)
    del data["perishable"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(data, schema)


def test_json_round_trip() -> None:
    for p in PLANS:
        assert facts_from_json(facts_to_json(p.facts)) == p.facts


def test_mismatched_facts_lists_differing_fields_in_schema_order() -> None:
    expected = PLANS[0].facts
    read = facts_to_json(expected) | {"perishable": not expected.perishable}
    read["conclusion_mode"] = "in_person" if expected.conclusion_mode == "remote" else "remote"

    assert mismatched_facts(expected, facts_from_json(read)) == ["conclusion_mode", "perishable"]
    assert mismatched_facts(expected, expected) == []
    assert list(asdict(expected)) == [f.name for f in fields(ClosedFacts)]
