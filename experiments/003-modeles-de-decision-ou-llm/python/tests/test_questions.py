from consommation_withdrawal_facts import FACT_DESCRIPTIONS, closed_facts_schema

from exp003_decision.questions import NOUL_THRESHOLD, build_questions, facts_from_answers

SCHEMA = closed_facts_schema()["properties"]


def test_one_question_per_fact_with_its_description() -> None:
    questions = build_questions()

    assert list(questions) == list(SCHEMA)
    for name, question in questions.items():
        assert question["instructions"] == FACT_DESCRIPTIONS[name]
        if "enum" in SCHEMA[name]:
            assert question["type"] == "choice"
            assert list(question["criteria"]) == SCHEMA[name]["enum"]
        else:
            assert question["type"] == "noul"
        assert 1 <= len(name) <= 64 and name.replace("_", "").isalnum()


def test_noul_reads_true_from_threshold_and_choice_reads_its_key() -> None:
    answers = {
        "perishable": {"type": "noul", "noul": NOUL_THRESHOLD, "confidence": 0.5},
        "public_auction": {"type": "noul", "noul": 0.49, "confidence": 0.51},
        "conclusion_mode": {"type": "choice", "choice": "remote", "probabilities": {}},
    }

    facts = facts_from_answers(answers)

    assert facts["perishable"] is True
    assert facts["public_auction"] is False
    assert facts["conclusion_mode"] == "remote"


def test_refusal_missing_or_unexpected_answers_are_missing_facts() -> None:
    answers = {
        "perishable": {"type": "refusal"},
        "conclusion_mode": {"type": "choice", "choice": "teleportation"},
        "public_auction": {"type": "choice", "choice": "remote"},
        "alcoholic_beverage": {"type": "noul", "noul": "oui"},
    }

    facts = facts_from_answers(answers)

    assert list(facts) == list(SCHEMA)
    assert facts["perishable"] is None
    assert facts["conclusion_mode"] is None
    assert facts["public_auction"] is None  # type inattendu
    assert facts["alcoholic_beverage"] is None
    assert facts["fixed_date_or_period"] is None  # absent de la réponse
