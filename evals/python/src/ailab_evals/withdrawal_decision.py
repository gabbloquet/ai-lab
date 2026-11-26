"""Scorer Python de la spec withdrawal-decision v1 (evals/spec/withdrawal-decision/v1/SPEC.md).

Il note la lecture des 25 faits fermés d'un cas de rétractation, et l'issue que les règles du
domaine en tirent (§ 4). La comparaison de deux variantes et l'ajustement de Holm reprennent
ceux de rag-qa v2 (§ 5), dont ce module réexporte l'implémentation.
"""

from __future__ import annotations

from ailab_evals.rag_qa_v2 import FamilyMember, PairedScore, holm_family, paired_comparison

FACT_NAMES: tuple[str, ...] = (
    "conclusion_mode",
    "conclusion_place",
    "after_phone_solicitation",
    "solicited_elsewhere_just_before",
    "during_sales_excursion",
    "contract_object",
    "delivery_pattern",
    "withdrawal_info_before_conclusion",
    "payment_obligation",
    "prior_express_consent",
    "loss_acknowledged",
    "consent_confirmation_provided",
    "price_fluctuation",
    "made_to_spec_or_personalized",
    "perishable",
    "hygiene_sealed",
    "sealed_media_or_software",
    "unsealed_by_consumer",
    "inseparably_mixed",
    "alcoholic_beverage",
    "delivery_deferred_over_30_days",
    "press_publication",
    "public_auction",
    "service_category",
    "fixed_date_or_period",
)

__all__ = [
    "FACT_NAMES",
    "FamilyMember",
    "PairedScore",
    "holm_family",
    "paired_comparison",
    "score_execution",
]


def _same(read: object, expected: object) -> bool:
    """§ 4 : égalité stricte, même type et même valeur ; un fait manquant (None) est faux."""
    return read is not None and type(read) is type(expected) and read == expected


def score_execution(item: dict, execution: dict) -> dict:
    """Les métriques du § 4 pour une exécution observée (forme canonique du § 3.2)."""
    expected = item["facts"]
    read = execution["facts"]
    error = execution["error"]
    if read is None:
        wrong = list(FACT_NAMES)
        missing = len(FACT_NAMES)
    else:
        wrong = [name for name in FACT_NAMES if not _same(read.get(name), expected[name])]
        missing = sum(1 for name in FACT_NAMES if read.get(name) is None)
    facts_correct = len(FACT_NAMES) - len(wrong)
    return {
        "correct": error is None
        and execution["outcome"] == item["expected"]["outcome"]
        and execution["outcome"] is not None,
        "valid": error is None and read is not None and missing == 0,
        "missing_facts": missing,
        "facts_correct": facts_correct,
        "facts_accuracy": None
        if read is None or error is not None
        else facts_correct / len(FACT_NAMES),
        "wrong_facts": wrong,
    }
