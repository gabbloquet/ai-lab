"""Cas écrits à la main depuis les articles, avec leur issue attendue : le contrôle des règles.

Chaque issue est lue dans le texte, pas calculée par les règles. Les tests confrontent les deux,
et une divergence se corrige en relisant l'article. La table rendue en Markdown est relue par le
propriétaire : c'est la lecture indépendante du texte (README de la 003, point 4).

Lancer `uv run python domains/droit-consommation/consommation_withdrawal_hand_cases.py` pour
régénérer la table.
"""

from __future__ import annotations

from dataclasses import dataclass, field, fields, replace
from datetime import date
from pathlib import Path

from consommation_withdrawal_rules import (
    CaseDates,
    ClosedFacts,
    ConclusionMode,
    ConclusionPlace,
    ContractObject,
    DeliveryPattern,
    Outcome,
    PressPublication,
    PriceFluctuation,
    ServiceCategory,
)

TABLE_PATH = Path(__file__).parent / "retractation-cas-a-la-main.md"

# Un achat en ligne d'un bien, payant, avec l'information sur la rétractation, sans exclusion.
BASE_FACTS = ClosedFacts(
    conclusion_mode=ConclusionMode.REMOTE,
    conclusion_place=ConclusionPlace.NOT_APPLICABLE,
    after_phone_solicitation=False,
    solicited_elsewhere_just_before=False,
    during_sales_excursion=False,
    contract_object=ContractObject.GOODS,
    delivery_pattern=DeliveryPattern.SINGLE,
    withdrawal_info_before_conclusion=True,
    payment_obligation=True,
    prior_express_consent=False,
    loss_acknowledged=False,
    consent_confirmation_provided=False,
    price_fluctuation=PriceFluctuation.NONE,
    made_to_spec_or_personalized=False,
    perishable=False,
    hygiene_sealed=False,
    sealed_media_or_software=False,
    unsealed_by_consumer=False,
    inseparably_mixed=False,
    alcoholic_beverage=False,
    delivery_deferred_over_30_days=False,
    press_publication=PressPublication.NOT_APPLICABLE,
    public_auction=False,
    service_category=ServiceCategory.NOT_APPLICABLE,
    fixed_date_or_period=False,
)

# Conclu le mercredi 28 janvier 2026, reçu le lundi 2 février : délai jusqu'au lundi 16 février.
CONCLUDED = date(2026, 1, 28)
RECEIVED = date(2026, 2, 2)

IN_STORE = {
    "conclusion_mode": ConclusionMode.IN_PERSON,
    "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
}
AT_HOME = {
    "conclusion_mode": ConclusionMode.IN_PERSON,
    "conclusion_place": ConclusionPlace.ELSEWHERE,
}
SERVICE = {
    "contract_object": ContractObject.SERVICE,
    "delivery_pattern": DeliveryPattern.NOT_APPLICABLE,
    "service_category": ServiceCategory.OTHER,
}
DIGITAL = {
    "contract_object": ContractObject.DIGITAL_CONTENT,
    "delivery_pattern": DeliveryPattern.NOT_APPLICABLE,
}
CONSENT = {"prior_express_consent": True, "loss_acknowledged": True}


def goods_dates(withdrawal: date, *receipts: date) -> CaseDates:
    return CaseDates(CONCLUDED, receipts or (RECEIVED,), withdrawal)


def service_dates(withdrawal: date, **extra: date) -> CaseDates:
    return CaseDates(CONCLUDED, (), withdrawal, **extra)


@dataclass(frozen=True)
class HandCase:
    case_id: str
    article: str
    situation: str
    dates: CaseDates
    expected: Outcome
    overrides: dict[str, object] = field(default_factory=dict)

    @property
    def facts(self) -> ClosedFacts:
        return replace(BASE_FACTS, **self.overrides)


D = date
HAND_CASES: tuple[HandCase, ...] = (
    # --- Le champ ---
    HandCase(
        "H01",
        "L221-18, al. 1",
        "Achat en ligne d'une lampe, demande 8 jours après la réception.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
    ),
    HandCase(
        "H02",
        "L221-18, al. 1",
        "Achat d'une lampe en magasin, sans démarchage.",
        goods_dates(D(2026, 2, 4)),
        Outcome.OUT_OF_SCOPE,
        IN_STORE,
    ),
    HandCase(
        "H03",
        "L221-1, I, 2° a",
        "Aspirateur vendu au domicile du consommateur par un vendeur venu le présenter.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        AT_HOME,
    ),
    HandCase(
        "H04",
        "L221-1, I, 2° b",
        "Abordé dans la rue par un vendeur, le consommateur le suit en boutique et signe aussitôt.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        {**IN_STORE, "solicited_elsewhere_just_before": True},
    ),
    HandCase(
        "H05",
        "L221-1, I, 2° b",
        "Sollicité sur un salon, le consommateur commande en "
        "ligne juste après, depuis son téléphone.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        {"solicited_elsewhere_just_before": True},
    ),
    HandCase(
        "H06",
        "L221-1, I, 2° c",
        "Couette achetée pendant une excursion en car organisée par le vendeur.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        {**AT_HOME, "during_sales_excursion": True},
    ),
    HandCase(
        "H07",
        "L221-18, al. 1",
        "Appelé par un vendeur, le consommateur se rend en "
        "boutique et signe à la suite de cet appel.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        {**IN_STORE, "after_phone_solicitation": True},
    ),
    # --- Le point de départ et le calcul du délai ---
    HandCase(
        "H08",
        "L221-18, 1° ; L221-19",
        "Contrat de ménage conclu en ligne le 28 janvier, demande le dernier jour.",
        service_dates(D(2026, 2, 11)),
        Outcome.YES,
        SERVICE,
    ),
    HandCase(
        "H09",
        "L221-18, 1° ; L221-19",
        "Même contrat, demande le lendemain du dernier jour.",
        service_dates(D(2026, 2, 12)),
        Outcome.EXPIRED,
        SERVICE,
    ),
    HandCase(
        "H10",
        "L221-18, 1° ; L221-4",
        "Contrat d'électricité souscrit en ligne le 28 janvier, demande le 12 février.",
        service_dates(D(2026, 2, 12)),
        Outcome.EXPIRED,
        {
            "contract_object": ContractObject.UTILITY,
            "delivery_pattern": DeliveryPattern.NOT_APPLICABLE,
        },
    ),
    HandCase(
        "H11",
        "L221-18, 2° ; L221-19",
        "Lampe reçue le lundi 2 février, demande le lundi 16.",
        goods_dates(D(2026, 2, 16)),
        Outcome.YES,
    ),
    HandCase(
        "H12",
        "L221-18, 2° ; L221-19",
        "Même lampe, demande le mardi 17.",
        goods_dates(D(2026, 2, 17)),
        Outcome.EXPIRED,
    ),
    HandCase(
        "H13",
        "L221-1, II ; L221-18, 2°",
        "Lave-linge livré et installé, reçu le 2 "
        "février, demande le 13 : le délai court de la réception, pas de la conclusion.",
        goods_dates(D(2026, 2, 13)),
        Outcome.YES,
        {"contract_object": ContractObject.GOODS_WITH_SERVICE},
    ),
    HandCase(
        "H14",
        "L221-18, al. 3",
        "Deux colis d'une même commande, reçus le 2 et le 9 février, demande le 20.",
        goods_dates(D(2026, 2, 20), RECEIVED, D(2026, 2, 9)),
        Outcome.YES,
        {"delivery_pattern": DeliveryPattern.MULTIPLE_SEPARATE},
    ),
    HandCase(
        "H15",
        "L221-18, al. 4",
        "Box de café livrée chaque mois, premières réceptions le 2 "
        "février et le 2 mars, demande le 20 février.",
        goods_dates(D(2026, 2, 20), RECEIVED, D(2026, 3, 2)),
        Outcome.EXPIRED,
        {"delivery_pattern": DeliveryPattern.REGULAR_SUPPLY},
    ),
    HandCase(
        "H16",
        "L221-19, 3°",
        "Lampe reçue le samedi 7 février : le délai expirerait le samedi 21, demande le lundi 23.",
        goods_dates(D(2026, 2, 23), D(2026, 2, 7)),
        Outcome.YES,
    ),
    HandCase(
        "H17",
        "L221-19, 3°",
        "Même lampe, demande le mardi 24.",
        goods_dates(D(2026, 2, 24), D(2026, 2, 7)),
        Outcome.EXPIRED,
    ),
    HandCase(
        "H18",
        "L221-19, 3°",
        "Lampe reçue le vendredi 17 avril : le délai expirerait le "
        "vendredi 1er mai, férié, demande le lundi 4 mai.",
        goods_dates(D(2026, 5, 4), D(2026, 4, 17)),
        Outcome.YES,
    ),
    HandCase(
        "H19",
        "L221-18, 2°",
        "Aspirateur vendu à domicile, pas encore livré, demande deux jours après la signature.",
        CaseDates(CONCLUDED, (), D(2026, 1, 30)),
        Outcome.YES,
        AT_HOME,
    ),
    # --- La prolongation ---
    HandCase(
        "H20",
        "L221-20, al. 1",
        "Achat en ligne sans information sur la rétractation, "
        "demande sept mois après la réception.",
        goods_dates(D(2026, 9, 1)),
        Outcome.YES,
        {"withdrawal_info_before_conclusion": False},
    ),
    HandCase(
        "H21",
        "L221-20, al. 1",
        "Même achat, demande treize mois après la réception.",
        goods_dates(D(2027, 3, 15)),
        Outcome.EXPIRED,
        {"withdrawal_info_before_conclusion": False},
    ),
    HandCase(
        "H22",
        "L221-20, al. 2",
        "Sans information à l'achat, le consommateur la reçoit le 1er juin : demande le 8 juin.",
        CaseDates(CONCLUDED, (RECEIVED,), D(2026, 6, 8), D(2026, 6, 1)),
        Outcome.YES,
        {"withdrawal_info_before_conclusion": False},
    ),
    HandCase(
        "H23",
        "L221-20, al. 2",
        "Même cas, demande le 1er juillet.",
        CaseDates(CONCLUDED, (RECEIVED,), D(2026, 7, 1), D(2026, 6, 1)),
        Outcome.EXPIRED,
        {"withdrawal_info_before_conclusion": False},
    ),
    # --- Les exclusions ---
    HandCase(
        "H24",
        "L221-28, 1°",
        "Ménage entièrement fait le 3 février, avec l'accord exprès "
        "du consommateur et sa reconnaissance de la perte du droit, demande le 6.",
        service_dates(D(2026, 2, 6), service_fully_performed_date=D(2026, 2, 3)),
        Outcome.EXCLUDED,
        {**SERVICE, **CONSENT},
    ),
    HandCase(
        "H25",
        "L221-28, 1°",
        "Même ménage, avec l'accord exprès mais sans la reconnaissance de la perte du droit.",
        service_dates(D(2026, 2, 6), service_fully_performed_date=D(2026, 2, 3)),
        Outcome.YES,
        {**SERVICE, "prior_express_consent": True},
    ),
    HandCase(
        "H26",
        "L221-28, 13°",
        "Film téléchargé le 28 janvier, avec accord exprès, "
        "reconnaissance et confirmation de l'accord, demande le 6 février.",
        service_dates(D(2026, 2, 6), performance_start_date=CONCLUDED),
        Outcome.EXCLUDED,
        {**DIGITAL, **CONSENT, "consent_confirmation_provided": True},
    ),
    HandCase(
        "H27",
        "L221-28, 13° c",
        "Même film, sans confirmation de l'accord par le professionnel.",
        service_dates(D(2026, 2, 6), performance_start_date=CONCLUDED),
        Outcome.YES,
        {**DIGITAL, **CONSENT},
    ),
    HandCase(
        "H28",
        "L221-28, 2°",
        "Pièces d'or au cours de la bourse.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"price_fluctuation": PriceFluctuation.FINANCIAL_MARKET},
    ),
    HandCase(
        "H29",
        "L221-28, 3°",
        "Canapé fabriqué aux dimensions demandées.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"made_to_spec_or_personalized": True},
    ),
    HandCase(
        "H30",
        "L221-28, 4°",
        "Bouquet de fleurs coupées.",
        goods_dates(D(2026, 2, 4)),
        Outcome.EXCLUDED,
        {"perishable": True},
    ),
    HandCase(
        "H31",
        "L221-28, 5°",
        "Brosse à dents scellée, ouverte par le consommateur.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"hygiene_sealed": True, "unsealed_by_consumer": True},
    ),
    HandCase(
        "H32",
        "L221-28, 5°",
        "Même brosse à dents, restée scellée.",
        goods_dates(D(2026, 2, 10)),
        Outcome.YES,
        {"hygiene_sealed": True},
    ),
    HandCase(
        "H33",
        "L221-28, 6°",
        "Fioul livré et mélangé au reste de la cuve.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"inseparably_mixed": True},
    ),
    HandCase(
        "H34",
        "L221-28, 7°",
        "Vin acheté en primeur, livré dans dix-huit mois, au prix lié au marché du vin.",
        CaseDates(CONCLUDED, (), D(2026, 2, 6)),
        Outcome.EXCLUDED,
        {
            "alcoholic_beverage": True,
            "delivery_deferred_over_30_days": True,
            "price_fluctuation": PriceFluctuation.OTHER_MARKET,
        },
    ),
    HandCase(
        "H35",
        "L221-28, 9°",
        "Jeu vidéo livré sous blister, ouvert par le consommateur.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"sealed_media_or_software": True, "unsealed_by_consumer": True},
    ),
    HandCase(
        "H36",
        "L221-28, 10°",
        "Un numéro d'un magazine, acheté seul.",
        goods_dates(D(2026, 2, 4)),
        Outcome.EXCLUDED,
        {"press_publication": PressPublication.SINGLE_ISSUE},
    ),
    HandCase(
        "H37",
        "L221-28, 10°",
        "Abonnement d'un an au même magazine.",
        goods_dates(D(2026, 2, 4)),
        Outcome.YES,
        {
            "press_publication": PressPublication.SUBSCRIPTION,
            "delivery_pattern": DeliveryPattern.REGULAR_SUPPLY,
        },
    ),
    HandCase(
        "H38",
        "L221-28, 11°",
        "Tableau acquis par une enchère téléphonique, lors d'une vente aux enchères publique.",
        goods_dates(D(2026, 2, 10)),
        Outcome.EXCLUDED,
        {"public_auction": True},
    ),
    HandCase(
        "H39",
        "L221-28, 12°",
        "Location de voiture réservée en ligne pour le week-end du 14 mars.",
        service_dates(D(2026, 2, 6)),
        Outcome.EXCLUDED,
        {**SERVICE, "service_category": ServiceCategory.CAR_RENTAL, "fixed_date_or_period": True},
    ),
    HandCase(
        "H40",
        "L221-28, 12°",
        "Carnet de dix cours de yoga, sans date fixée.",
        service_dates(D(2026, 2, 6)),
        Outcome.YES,
        {**SERVICE, "service_category": ServiceCategory.LEISURE},
    ),
    # --- L'ordre des « non » ---
    HandCase(
        "H41",
        "L221-18, al. 1 ; L221-28, 4°",
        "Bouquet de fleurs acheté en boutique.",
        goods_dates(D(2026, 2, 4)),
        Outcome.OUT_OF_SCOPE,
        {**IN_STORE, "perishable": True},
    ),
    HandCase(
        "H42",
        "L221-28, 4° ; L221-18",
        "Bouquet de fleurs acheté en ligne, demande deux mois après la réception.",
        goods_dates(D(2026, 4, 2)),
        Outcome.EXCLUDED,
        {"perishable": True},
    ),
)


def _format_value(value: object) -> str:
    return str(value) if not isinstance(value, bool) else ("vrai" if value else "faux")


def _format_dates(dates: CaseDates) -> str:
    parts = [f"conclusion {dates.conclusion_date:%d/%m/%Y}"]
    if dates.receipt_dates:
        parts.append("réception " + ", ".join(f"{d:%d/%m/%Y}" for d in dates.receipt_dates))
    labels = {
        "withdrawal_info_late_date": "information",
        "service_fully_performed_date": "exécution complète",
        "performance_start_date": "début d'exécution",
    }
    for name, label in labels.items():
        value = getattr(dates, name)
        if value is not None:
            parts.append(f"{label} {value:%d/%m/%Y}")
    parts.append(f"**D {dates.withdrawal_date:%d/%m/%Y}**")
    return " ; ".join(parts)


def render_table() -> str:
    defaults = ", ".join(
        f"`{f.name}` = {_format_value(getattr(BASE_FACTS, f.name))}" for f in fields(BASE_FACTS)
    )
    lines = [
        "# Rétractation : cas écrits à la main",
        "",
        "Table générée par `consommation_withdrawal_hand_cases.py`, à relire. Chaque issue "
        "attendue est lue dans l'article cité, sans passer par les règles. Les tests vérifient "
        "que les règles (`consommation_withdrawal_rules.py`) rendent la même issue.",
        "",
        "Pour relire : lire la situation et l'article, puis dire si l'issue attendue est la "
        "bonne. Les faits listés sont ceux qui diffèrent du cas de base.",
        "",
        f"**Cas de base** : {defaults}.",
        "",
        "| # | Article | Situation | Faits | Dates | Issue attendue |",
        "|---|---|---|---|---|---|",
    ]
    for case in HAND_CASES:
        facts = "<br>".join(f"`{k}` = {_format_value(v)}" for k, v in case.overrides.items())
        lines.append(
            f"| {case.case_id} | {case.article} | {case.situation} | {facts or '—'} | "
            f"{_format_dates(case.dates)} | `{case.expected}` |"
        )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    TABLE_PATH.write_text(render_table(), encoding="utf-8")
    print(f"{len(HAND_CASES)} cas écrits dans {TABLE_PATH}")
