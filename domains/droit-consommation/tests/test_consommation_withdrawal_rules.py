from dataclasses import replace
from datetime import date

import pytest
from consommation_holidays import public_holidays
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
    decide,
)

HOLIDAYS = public_holidays(2025, 2028)

# Un achat en ligne d'un bien, reçu le lundi 2 février 2026, sans exclusion, informé.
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
BASE_DATES = CaseDates(
    conclusion_date=date(2026, 1, 28),
    receipt_dates=(date(2026, 2, 2),),
    withdrawal_date=date(2026, 2, 10),
)


def outcome(facts: ClosedFacts = BASE_FACTS, dates: CaseDates = BASE_DATES) -> Outcome:
    return decide(facts, dates, HOLIDAYS).outcome


# --- Bloc 1 : le champ (L221-18, al. 1 ; L221-1, I) ---


def test_remote_contract_is_in_scope() -> None:
    assert outcome() == Outcome.YES


def test_contract_signed_at_professional_premises_is_out_of_scope() -> None:
    facts = replace(
        BASE_FACTS,
        conclusion_mode=ConclusionMode.IN_PERSON,
        conclusion_place=ConclusionPlace.PROFESSIONAL_PREMISES,
    )

    assert outcome(facts) == Outcome.OUT_OF_SCOPE


@pytest.mark.parametrize(
    "overrides",
    [
        # L221-1, I, 2° a : conclu en présence des parties, hors des locaux du professionnel.
        {"conclusion_place": ConclusionPlace.ELSEWHERE},
        # 2° b : conclu en magasin juste après une sollicitation ailleurs.
        {
            "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
            "solicited_elsewhere_just_before": True,
        },
        # 2° c : conclu pendant une excursion organisée pour vendre.
        {
            "conclusion_place": ConclusionPlace.ELSEWHERE,
            "during_sales_excursion": True,
        },
        # L221-18, al. 1 : à la suite d'un démarchage téléphonique.
        {
            "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
            "after_phone_solicitation": True,
        },
    ],
)
def test_in_person_contracts_in_scope(overrides: dict[str, object]) -> None:
    facts = replace(BASE_FACTS, conclusion_mode=ConclusionMode.IN_PERSON, **overrides)

    assert outcome(facts) == Outcome.YES


def test_remote_contract_right_after_solicitation_elsewhere_is_off_premises() -> None:
    # L221-1, I, 2° b vise aussi le contrat conclu « au moyen d'une technique de communication
    # à distance » juste après la sollicitation : il est hors établissement, donc dans le champ,
    # et le consommateur peut se rétracter avant la réception (L221-18, 2°).
    facts = replace(BASE_FACTS, solicited_elsewhere_just_before=True)
    dates = replace(BASE_DATES, receipt_dates=(), withdrawal_date=date(2026, 1, 30))

    assert outcome(facts, dates) == Outcome.YES


# --- Bloc 2 : le point de départ et le calcul du délai (L221-18, L221-19) ---


def deadline(facts: ClosedFacts = BASE_FACTS, dates: CaseDates = BASE_DATES) -> date | None:
    return decide(facts, dates, HOLIDAYS).deadline


def test_goods_period_runs_from_receipt_and_lasts_fourteen_days() -> None:
    # Reçu le lundi 2 février : le jour de réception ne compte pas (L221-19, 1°).
    assert deadline() == date(2026, 2, 16)
    assert outcome(dates=replace(BASE_DATES, withdrawal_date=date(2026, 2, 16))) == Outcome.YES
    expired = replace(BASE_DATES, withdrawal_date=date(2026, 2, 17))
    assert outcome(dates=expired) == Outcome.EXPIRED


def test_deadline_on_a_saturday_moves_to_monday() -> None:
    # Reçu le samedi 7 février : le délai expirerait le samedi 21 (L221-19, 3°).
    dates = replace(BASE_DATES, receipt_dates=(date(2026, 2, 7),))

    assert deadline(dates=dates) == date(2026, 2, 23)


def test_deadline_on_a_public_holiday_moves_to_next_working_day() -> None:
    # Reçu le vendredi 17 avril : le délai expirerait le vendredi 1er mai, férié.
    dates = replace(
        BASE_DATES,
        conclusion_date=date(2026, 4, 10),
        receipt_dates=(date(2026, 4, 17),),
        withdrawal_date=date(2026, 5, 4),
    )

    assert deadline(dates=dates) == date(2026, 5, 4)
    assert outcome(dates=dates) == Outcome.YES


@pytest.mark.parametrize(
    "contract_object",
    [ContractObject.SERVICE, ContractObject.UTILITY, ContractObject.DIGITAL_CONTENT],
)
def test_service_utility_and_digital_content_run_from_conclusion(
    contract_object: ContractObject,
) -> None:
    # L221-18, 1° : conclu le mercredi 28 janvier.
    facts = replace(
        BASE_FACTS,
        contract_object=contract_object,
        delivery_pattern=DeliveryPattern.NOT_APPLICABLE,
    )
    dates = replace(BASE_DATES, receipt_dates=())

    assert deadline(facts, dates) == date(2026, 2, 11)


def test_goods_with_service_is_a_sale_and_runs_from_receipt() -> None:
    # L221-1, II : un bien avec un service associé est assimilé à une vente.
    facts = replace(BASE_FACTS, contract_object=ContractObject.GOODS_WITH_SERVICE)

    assert deadline(facts) == date(2026, 2, 16)


def test_multiple_separate_deliveries_run_from_last_receipt() -> None:
    facts = replace(BASE_FACTS, delivery_pattern=DeliveryPattern.MULTIPLE_SEPARATE)
    dates = replace(BASE_DATES, receipt_dates=(date(2026, 2, 2), date(2026, 2, 9)))

    assert deadline(facts, dates) == date(2026, 2, 23)


def test_regular_supply_runs_from_first_receipt() -> None:
    facts = replace(BASE_FACTS, delivery_pattern=DeliveryPattern.REGULAR_SUPPLY)
    dates = replace(BASE_DATES, receipt_dates=(date(2026, 2, 2), date(2026, 3, 2)))

    assert deadline(facts, dates) == date(2026, 2, 16)


def test_off_premises_goods_can_be_withdrawn_before_receipt() -> None:
    # L221-18, 2°, dernière phrase.
    facts = replace(
        BASE_FACTS,
        conclusion_mode=ConclusionMode.IN_PERSON,
        conclusion_place=ConclusionPlace.ELSEWHERE,
    )
    dates = replace(BASE_DATES, receipt_dates=(), withdrawal_date=date(2026, 1, 30))

    assert outcome(facts, dates) == Outcome.YES
    assert deadline(facts, dates) is None


def test_goods_not_yet_received_are_never_late() -> None:
    # Hors du golden set (le texte ne tranche pas) : la fonction reste totale, et le délai
    # n'ayant pas commencé, la demande n'est pas tardive.
    dates = replace(BASE_DATES, receipt_dates=(), withdrawal_date=date(2026, 6, 30))

    assert outcome(dates=dates) == Outcome.YES


# --- Bloc 3 : la prolongation (L221-20) ---

NOT_INFORMED = replace(BASE_FACTS, withdrawal_info_before_conclusion=False)


def test_missing_information_extends_the_period_by_twelve_months() -> None:
    # Délai initial : 16 février 2026, prolongé jusqu'au 16 février 2027.
    assert deadline(NOT_INFORMED) == date(2027, 2, 16)
    in_extension = replace(BASE_DATES, withdrawal_date=date(2026, 9, 1))
    assert outcome(NOT_INFORMED, in_extension) == Outcome.YES
    after = replace(BASE_DATES, withdrawal_date=date(2027, 3, 15))
    assert outcome(NOT_INFORMED, after) == Outcome.EXPIRED


def test_information_received_during_extension_restarts_fourteen_days() -> None:
    # Informé le lundi 1er juin 2026, pendant la prolongation : le délai finit le 15 juin.
    late = replace(BASE_DATES, withdrawal_info_late_date=date(2026, 6, 1))

    assert deadline(NOT_INFORMED, late) == date(2026, 6, 15)
    assert outcome(NOT_INFORMED, replace(late, withdrawal_date=date(2026, 7, 1))) == (
        Outcome.EXPIRED
    )


def test_late_information_date_is_ignored_when_informed_before_conclusion() -> None:
    # Faits incohérents, possibles en sortie d'un modèle : l'information à temps l'emporte.
    late = replace(BASE_DATES, withdrawal_info_late_date=date(2026, 6, 1))

    assert deadline(dates=late) == date(2026, 2, 16)


def test_information_received_within_initial_period_does_not_extend_it() -> None:
    # Hors du golden set (L221-20 ne vise que la prolongation) : convention, pas de prolongation.
    late = replace(BASE_DATES, withdrawal_info_late_date=date(2026, 2, 5))

    assert deadline(NOT_INFORMED, late) == date(2026, 2, 16)


# --- Bloc 4 : les exclusions (L221-28, sauf le 8°) ---

SERVICE = replace(
    BASE_FACTS,
    contract_object=ContractObject.SERVICE,
    delivery_pattern=DeliveryPattern.NOT_APPLICABLE,
    service_category=ServiceCategory.OTHER,
)
SERVICE_DATES = replace(BASE_DATES, receipt_dates=(), withdrawal_date=date(2026, 2, 6))
DIGITAL = replace(
    SERVICE,
    contract_object=ContractObject.DIGITAL_CONTENT,
    service_category=ServiceCategory.NOT_APPLICABLE,
)


def test_service_fully_performed_with_consent_and_acknowledgement_is_excluded() -> None:
    # 1° : exécuté le 3 février, avant D (6 février) et avant la fin du délai (11 février).
    facts = replace(SERVICE, prior_express_consent=True, loss_acknowledged=True)
    dates = replace(SERVICE_DATES, service_fully_performed_date=date(2026, 2, 3))

    assert outcome(facts, dates) == Outcome.EXCLUDED
    assert outcome(replace(facts, loss_acknowledged=False), dates) == Outcome.YES


def test_free_service_fully_performed_is_excluded_without_consent() -> None:
    facts = replace(SERVICE, payment_obligation=False)
    dates = replace(SERVICE_DATES, service_fully_performed_date=date(2026, 2, 3))

    assert outcome(facts, dates) == Outcome.EXCLUDED


def test_service_performed_after_withdrawal_date_is_not_excluded() -> None:
    facts = replace(SERVICE, prior_express_consent=True, loss_acknowledged=True)
    dates = replace(SERVICE_DATES, service_fully_performed_date=date(2026, 2, 9))

    assert outcome(facts, dates) == Outcome.YES


def test_digital_content_started_with_the_three_conditions_is_excluded() -> None:
    # 13° a, b et c.
    facts = replace(
        DIGITAL,
        prior_express_consent=True,
        loss_acknowledged=True,
        consent_confirmation_provided=True,
    )
    dates = replace(SERVICE_DATES, performance_start_date=date(2026, 1, 28))

    assert outcome(facts, dates) == Outcome.EXCLUDED
    assert outcome(replace(facts, consent_confirmation_provided=False), dates) == Outcome.YES
    assert (
        outcome(
            replace(facts, payment_obligation=False, consent_confirmation_provided=False), dates
        )
        == Outcome.EXCLUDED
    )


def test_digital_content_not_started_is_not_excluded() -> None:
    facts = replace(
        DIGITAL,
        prior_express_consent=True,
        loss_acknowledged=True,
        consent_confirmation_provided=True,
    )

    assert outcome(facts, SERVICE_DATES) == Outcome.YES


@pytest.mark.parametrize(
    "overrides",
    [
        {"price_fluctuation": PriceFluctuation.FINANCIAL_MARKET},  # 2°
        {"made_to_spec_or_personalized": True},  # 3°
        {"perishable": True},  # 4°
        {"hygiene_sealed": True, "unsealed_by_consumer": True},  # 5°
        {"inseparably_mixed": True},  # 6°
        {  # 7°
            "alcoholic_beverage": True,
            "delivery_deferred_over_30_days": True,
            "price_fluctuation": PriceFluctuation.OTHER_MARKET,
        },
        {"sealed_media_or_software": True, "unsealed_by_consumer": True},  # 9°
        {"press_publication": PressPublication.SINGLE_ISSUE},  # 10°
        {"public_auction": True},  # 11°
    ],
)
def test_goods_exclusions(overrides: dict[str, object]) -> None:
    assert outcome(replace(BASE_FACTS, **overrides)) == Outcome.EXCLUDED


@pytest.mark.parametrize(
    "overrides",
    [
        {"hygiene_sealed": True},  # 5° : scellé mais pas descellé
        {"sealed_media_or_software": True},  # 9° : idem
        {"alcoholic_beverage": True, "price_fluctuation": PriceFluctuation.OTHER_MARKET},  # 7°
        {"press_publication": PressPublication.SUBSCRIPTION},  # 10° : l'abonnement reste ouvert
        {"price_fluctuation": PriceFluctuation.OTHER_MARKET},  # 2° ne vise que la finance
    ],
)
def test_goods_near_exclusions_keep_the_right(overrides: dict[str, object]) -> None:
    assert outcome(replace(BASE_FACTS, **overrides)) == Outcome.YES


def test_goods_flags_are_ignored_for_a_service() -> None:
    # Principe 3 du schéma : un booléen n'est lu que sous sa condition.
    facts = replace(SERVICE, perishable=True, made_to_spec_or_personalized=True)

    assert outcome(facts, SERVICE_DATES) == Outcome.YES


@pytest.mark.parametrize(
    "category",
    [
        ServiceCategory.ACCOMMODATION,
        ServiceCategory.GOODS_TRANSPORT,
        ServiceCategory.CAR_RENTAL,
        ServiceCategory.CATERING,
        ServiceCategory.LEISURE,
    ],
)
def test_dated_services_of_12_are_excluded(category: ServiceCategory) -> None:
    facts = replace(SERVICE, service_category=category, fixed_date_or_period=True)

    assert outcome(facts, SERVICE_DATES) == Outcome.EXCLUDED
    assert outcome(replace(facts, fixed_date_or_period=False), SERVICE_DATES) == Outcome.YES


def test_other_dated_service_is_not_excluded() -> None:
    facts = replace(SERVICE, fixed_date_or_period=True)

    assert outcome(facts, SERVICE_DATES) == Outcome.YES


def test_service_with_financial_price_is_excluded() -> None:
    facts = replace(SERVICE, price_fluctuation=PriceFluctuation.FINANCIAL_MARKET)

    assert outcome(facts, SERVICE_DATES) == Outcome.EXCLUDED


# --- Ordre des « non » ---


def test_out_of_scope_wins_over_exclusion() -> None:
    facts = replace(
        BASE_FACTS,
        conclusion_mode=ConclusionMode.IN_PERSON,
        conclusion_place=ConclusionPlace.PROFESSIONAL_PREMISES,
        perishable=True,
    )

    assert outcome(facts) == Outcome.OUT_OF_SCOPE


def test_exclusion_wins_over_expired_period() -> None:
    facts = replace(BASE_FACTS, perishable=True)
    late = replace(BASE_DATES, withdrawal_date=date(2026, 3, 30))

    assert decide(facts, late, HOLIDAYS) == decide(facts, BASE_DATES, HOLIDAYS)
    assert outcome(facts, late) == Outcome.EXCLUDED
