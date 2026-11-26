"""Les 25 faits fermés posés au modèle de décision, et la lecture de ses réponses.

Une question par fait : `noul` pour un booléen, `choice` pour une énumération. La consigne de
chaque question est la description partagée du fait (consommation_withdrawal_facts), la même que
lit le bras LLM : les deux bras ne diffèrent que par le lecteur.

La doc OpenRouter demande de traiter un refus, une réponse absente ou un type inattendu comme
« non répondu » : le fait est alors manquant (None), jamais une réponse négative.
"""

from __future__ import annotations

from consommation_withdrawal_facts import FACT_DESCRIPTIONS, closed_facts_schema

# Principe 4 du schéma (README de la 003) : fixé une fois pour toutes, hors itération.
NOUL_THRESHOLD = 0.5


def build_questions() -> dict[str, dict]:
    """Les questions de la requête Decisions, dans l'ordre du schéma des faits."""
    questions: dict[str, dict] = {}
    for name, prop in closed_facts_schema()["properties"].items():
        if "enum" in prop:
            questions[name] = {
                "type": "choice",
                "instructions": FACT_DESCRIPTIONS[name],
                "criteria": {
                    value: f"La valeur « {value} » de la consigne." for value in prop["enum"]
                },
            }
        else:
            questions[name] = {"type": "noul", "instructions": FACT_DESCRIPTIONS[name]}
    return questions


def _read(answer: object, prop: dict) -> object:
    if not isinstance(answer, dict):
        return None
    if "enum" in prop:
        choice = answer.get("choice")
        ok = answer.get("type") == "choice" and isinstance(choice, str) and choice in prop["enum"]
        return choice if ok else None
    probability = answer.get("noul")
    if (
        answer.get("type") != "noul"
        or isinstance(probability, bool)
        or not isinstance(probability, int | float)
    ):
        return None
    return probability >= NOUL_THRESHOLD


def facts_from_answers(answers: dict) -> dict[str, object]:
    """Les 25 faits lus, dans l'ordre du schéma ; un fait non répondu vaut None."""
    return {
        name: _read(answers.get(name), prop)
        for name, prop in closed_facts_schema()["properties"].items()
    }
