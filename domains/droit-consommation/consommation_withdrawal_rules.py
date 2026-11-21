"""Règles du droit de rétractation (Code de la consommation, L221-1 à L221-28).

Implémentation de référence de l'expérience 003 : elle calcule l'issue attendue du golden set à
partir des vrais faits, et décide dans les deux bras à partir des faits lus par le modèle. Le
schéma des faits et les choix de périmètre sont décrits dans
experiments/003-modeles-de-decision-ou-llm/README.md.

La fonction est totale : elle rend une issue pour toute combinaison de faits, même incohérente,
puisque les faits lus par un modèle peuvent l'être.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from enum import StrEnum


class ConclusionMode(StrEnum):
    REMOTE = "remote"
    IN_PERSON = "in_person"


class ConclusionPlace(StrEnum):
    PROFESSIONAL_PREMISES = "professional_premises"
    ELSEWHERE = "elsewhere"
    NOT_APPLICABLE = "not_applicable"


class ContractObject(StrEnum):
    GOODS = "goods"
    SERVICE = "service"
    GOODS_WITH_SERVICE = "goods_with_service"
    UTILITY = "utility"
    DIGITAL_CONTENT = "digital_content"


class DeliveryPattern(StrEnum):
    SINGLE = "single"
    MULTIPLE_SEPARATE = "multiple_separate"
    REGULAR_SUPPLY = "regular_supply"
    NOT_APPLICABLE = "not_applicable"


class PriceFluctuation(StrEnum):
    NONE = "none"
    FINANCIAL_MARKET = "financial_market"
    OTHER_MARKET = "other_market"


class PressPublication(StrEnum):
    SINGLE_ISSUE = "single_issue"
    SUBSCRIPTION = "subscription"
    NOT_APPLICABLE = "not_applicable"


class ServiceCategory(StrEnum):
    ACCOMMODATION = "accommodation"
    GOODS_TRANSPORT = "goods_transport"
    CAR_RENTAL = "car_rental"
    CATERING = "catering"
    LEISURE = "leisure"
    OTHER = "other"
    NOT_APPLICABLE = "not_applicable"


@dataclass(frozen=True)
class ClosedFacts:
    """Les 25 faits fermés, lus par le LLM ou par le modèle de décision."""

    # Bloc 1 : le champ
    conclusion_mode: ConclusionMode
    conclusion_place: ConclusionPlace
    after_phone_solicitation: bool
    solicited_elsewhere_just_before: bool
    during_sales_excursion: bool
    contract_object: ContractObject
    # Bloc 2 : le point de départ
    delivery_pattern: DeliveryPattern
    # Bloc 3 : la prolongation
    withdrawal_info_before_conclusion: bool
    # Bloc 4 : les exclusions, exécution avant la fin du délai
    payment_obligation: bool
    prior_express_consent: bool
    loss_acknowledged: bool
    consent_confirmation_provided: bool
    # Bloc 4 : les exclusions, nature du bien ou du service
    price_fluctuation: PriceFluctuation
    made_to_spec_or_personalized: bool
    perishable: bool
    hygiene_sealed: bool
    sealed_media_or_software: bool
    unsealed_by_consumer: bool
    inseparably_mixed: bool
    alcoholic_beverage: bool
    delivery_deferred_over_30_days: bool
    press_publication: PressPublication
    public_auction: bool
    service_category: ServiceCategory
    fixed_date_or_period: bool


@dataclass(frozen=True)
class CaseDates:
    """Les 6 dates, fournies par l'oracle. receipt_dates : les réceptions survenues jusqu'à D."""

    conclusion_date: date
    receipt_dates: tuple[date, ...]
    withdrawal_date: date
    withdrawal_info_late_date: date | None = None
    service_fully_performed_date: date | None = None
    performance_start_date: date | None = None


class Outcome(StrEnum):
    YES = "yes"
    OUT_OF_SCOPE = "out_of_scope"
    EXCLUDED = "excluded"
    EXPIRED = "expired"


@dataclass(frozen=True)
class Decision:
    outcome: Outcome
    deadline: date | None


def is_off_premises(facts: ClosedFacts) -> bool:
    """Contrat hors établissement, L221-1, I, 2° a, b et c."""
    concluded_elsewhere = (
        facts.conclusion_mode == ConclusionMode.IN_PERSON
        and facts.conclusion_place == ConclusionPlace.ELSEWHERE
    )
    return (
        concluded_elsewhere or facts.solicited_elsewhere_just_before or facts.during_sales_excursion
    )


def is_in_scope(facts: ClosedFacts) -> bool:
    """L221-18, al. 1 : à distance, après un démarchage téléphonique, ou hors établissement."""
    return (
        facts.conclusion_mode == ConclusionMode.REMOTE
        or facts.after_phone_solicitation
        or is_off_premises(facts)
    )


WITHDRAWAL_PERIOD_DAYS = 14
GOODS_OBJECTS = frozenset({ContractObject.GOODS, ContractObject.GOODS_WITH_SERVICE})


def period_start(facts: ClosedFacts, dates: CaseDates) -> date | None:
    """Jour à partir duquel le délai court (L221-18). None : le bien n'est pas encore reçu."""
    if facts.contract_object not in GOODS_OBJECTS:
        return dates.conclusion_date  # L221-18, 1°
    if not dates.receipt_dates:
        return None
    if facts.delivery_pattern == DeliveryPattern.MULTIPLE_SEPARATE:
        return max(dates.receipt_dates)  # L221-18, al. 3 : la dernière réception
    return min(dates.receipt_dates)  # un seul envoi, ou le premier d'une livraison régulière


def next_working_day(day: date, holidays: frozenset[date]) -> date:
    """L221-19, 3° : un délai qui expire un samedi, un dimanche ou un jour férié est prorogé."""
    while day.weekday() >= 5 or day in holidays:
        day += timedelta(days=1)
    return day


def initial_deadline(start: date, holidays: frozenset[date]) -> date:
    """L221-19, 1° et 2° : le jour de départ ne compte pas ; le délai finit le 14e jour."""
    return next_working_day(start + timedelta(days=WITHDRAWAL_PERIOD_DAYS), holidays)


def add_twelve_months(day: date) -> date:
    """Même jour, un an plus tard ; un 29 février devient un 28 février."""
    try:
        return day.replace(year=day.year + 1)
    except ValueError:
        return day.replace(year=day.year + 1, day=28)


def applicable_deadline(
    facts: ClosedFacts, dates: CaseDates, initial: date, holidays: frozenset[date]
) -> date:
    """L221-20 : prolongation de douze mois si l'information sur la rétractation manquait.

    Conventions, sans effet sur le golden set, qui place D à au moins 7 jours de ces échéances :
    le report de L221-19, 3° s'applique aussi aux échéances prolongées, et le jour de réception
    de l'information tardive ne compte pas, comme le jour de départ de L221-19, 1°.
    """
    if facts.withdrawal_info_before_conclusion:
        return initial
    late = dates.withdrawal_info_late_date
    if late is not None and late <= initial:
        # Hors du golden set : L221-20 ne vise que l'information reçue pendant la prolongation.
        return initial
    if late is not None:
        return next_working_day(late + timedelta(days=WITHDRAWAL_PERIOD_DAYS), holidays)
    return next_working_day(add_twelve_months(initial), holidays)


DATED_SERVICE_CATEGORIES = frozenset(
    {
        ServiceCategory.ACCOMMODATION,
        ServiceCategory.GOODS_TRANSPORT,
        ServiceCategory.CAR_RENTAL,
        ServiceCategory.CATERING,
        ServiceCategory.LEISURE,
    }
)


def _performed_in_time(performed: date | None, dates: CaseDates, deadline: date | None) -> bool:
    """Exécuté au plus tard le jour D, et avant la fin du délai. Le golden set évite l'égalité."""
    if performed is None or deadline is None:
        return False
    return performed <= dates.withdrawal_date and performed <= deadline


def _excluded_by_performance(facts: ClosedFacts, dates: CaseDates, deadline: date | None) -> bool:
    """1° (service pleinement exécuté) et 13° (contenu numérique dont l'exécution a commencé)."""
    consented = facts.prior_express_consent and facts.loss_acknowledged
    if facts.contract_object == ContractObject.SERVICE:
        performed, conditions = dates.service_fully_performed_date, consented
    elif facts.contract_object == ContractObject.DIGITAL_CONTENT:
        performed = dates.performance_start_date
        conditions = consented and facts.consent_confirmation_provided
    else:
        return False
    return _performed_in_time(performed, dates, deadline) and (
        not facts.payment_obligation or conditions
    )


def _excluded_by_goods_nature(facts: ClosedFacts) -> bool:
    """3° à 7°, 9° et 10° : ne visent que les biens."""
    if facts.contract_object not in GOODS_OBJECTS:
        return False
    alcohol_7 = (
        facts.alcoholic_beverage
        and facts.delivery_deferred_over_30_days
        and facts.price_fluctuation != PriceFluctuation.NONE
    )
    return (
        facts.made_to_spec_or_personalized  # 3°
        or facts.perishable  # 4°
        or (facts.hygiene_sealed and facts.unsealed_by_consumer)  # 5°
        or facts.inseparably_mixed  # 6°
        or alcohol_7  # 7°
        or (facts.sealed_media_or_software and facts.unsealed_by_consumer)  # 9°
        or facts.press_publication == PressPublication.SINGLE_ISSUE  # 10°
    )


def _excluded_dated_service(facts: ClosedFacts) -> bool:
    """12° : hébergement, transport de biens, location de voitures, restauration, loisirs datés."""
    return (
        facts.contract_object == ContractObject.SERVICE
        and facts.service_category in DATED_SERVICE_CATEGORIES
        and facts.fixed_date_or_period
    )


def is_excluded(facts: ClosedFacts, dates: CaseDates, deadline: date | None) -> bool:
    """L221-28, sauf le 8°. Chaque booléen n'est lu que sous sa condition (principe 3)."""
    return (
        _excluded_by_performance(facts, dates, deadline)
        or facts.price_fluctuation == PriceFluctuation.FINANCIAL_MARKET  # 2°
        or facts.public_auction  # 11°
        or _excluded_by_goods_nature(facts)
        or _excluded_dated_service(facts)
    )


def decide(facts: ClosedFacts, dates: CaseDates, holidays: frozenset[date]) -> Decision:
    """L'issue à la date D. Ordre des « non » : hors champ, puis exclusion, puis délai expiré."""
    if not is_in_scope(facts):
        return Decision(Outcome.OUT_OF_SCOPE, None)
    start = period_start(facts, dates)
    deadline = (
        None
        if start is None
        else applicable_deadline(facts, dates, initial_deadline(start, holidays), holidays)
    )
    if is_excluded(facts, dates, deadline):
        return Decision(Outcome.EXCLUDED, None)
    if deadline is None:
        # Bien pas encore reçu : un contrat hors établissement peut être rétracté dès la
        # conclusion (L221-18, 2°). Pour les autres, le texte ne tranche pas et le golden set
        # n'en produit pas : le délai n'ayant pas commencé, la demande n'est pas tardive.
        return Decision(Outcome.YES, None)
    if dates.withdrawal_date > deadline:
        return Decision(Outcome.EXPIRED, deadline)
    return Decision(Outcome.YES, deadline)
