"""Vérifie les fichiers partagés de la spec withdrawal-decision v1 : schémas, vecteurs de
conformance, et accord du schéma des faits avec le domaine droit-consommation."""

import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator

SPEC_DIR = Path(__file__).resolve().parents[3] / "spec" / "withdrawal-decision" / "v1"


def _load(name: str) -> dict:
    return json.loads((SPEC_DIR / name).read_text(encoding="utf-8"))


def _vectors() -> list[dict]:
    lines = (SPEC_DIR / "conformance.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines]


def test_schemas_are_valid_draft_2020_12() -> None:
    Draft202012Validator.check_schema(_load("golden.schema.json"))
    Draft202012Validator.check_schema(_load("execution.schema.json"))


def test_golden_facts_schema_is_the_domain_schema() -> None:
    from consommation_withdrawal_facts import closed_facts_schema

    assert _load("golden.schema.json")["properties"]["facts"] == closed_facts_schema()


def test_execution_vectors_match_the_execution_schema() -> None:
    validator = Draft202012Validator(_load("execution.schema.json"))
    for vector in _vectors():
        if vector["kind"] == "execution":
            validator.validate(vector["execution"])


def test_vector_items_have_valid_facts() -> None:
    validator = Draft202012Validator(_load("golden.schema.json")["properties"]["facts"])
    for vector in _vectors():
        if vector["kind"] == "execution":
            validator.validate(vector["item"]["facts"])


def test_ids_are_unique_and_every_case_of_section_7_is_covered() -> None:
    vectors = _vectors()
    assert len({v["id"] for v in vectors}) == len(vectors)
    section = (SPEC_DIR / "SPEC.md").read_text(encoding="utf-8").split("## 7.")[1].split("## 8.")[0]
    listed = {m.rstrip(" ;.").replace("`", "") for m in re.findall(r"^  - (.+)$", section, re.M)}
    covered = {c for v in vectors for c in v["covers"]}
    assert len(listed) == 15  # 9 cas d'exécution, 6 de comparaison
    assert listed <= covered, sorted(listed - covered)
