from collections import Counter
from datetime import date, timedelta

import pytest
from consommation_holidays import public_holidays
from consommation_withdrawal_plan import FAMILIES, CasePlan, plan_cases
from consommation_withdrawal_rules import (
    ConclusionMode,
    ConclusionPlace,
    ContractObject,
    DeliveryPattern,
    Outcome,
    ServiceCategory,
    decide,
    initial_deadline,
    is_off_premises,
    period_start,
)

HOLIDAYS = public_holidays(2025, 2028)
N = 400


@pytest.fixture(scope="module")
def plans() -> list[CasePlan]:
    return plan_cases(N, seed=7)


def test_same_seed_gives_same_plans(plans: list[CasePlan]) -> None:
    assert plan_cases(N, seed=7) == plans
    assert plan_cases(N, seed=8) != plans


def test_case_ids_are_unique_and_ordered(plans: list[CasePlan]) -> None:
    assert [p.case_id for p in plans] == [f"W{i:04d}" for i in range(N)]


def test_outcome_is_the_rules_outcome(plans: list[CasePlan]) -> None:
    for p in plans:
        assert decide(p.facts, p.dates, HOLIDAYS).outcome == p.outcome, p.case_id


def test_every_family_and_every_outcome_appear(plans: list[CasePlan]) -> None:
    assert {p.family for p in plans} == set(FAMILIES)
    assert {p.outcome for p in plans} == set(Outcome)


def test_every_exclusion_appears(plans: list[CasePlan]) -> None:
    articles = Counter(p.exclusion for p in plans if p.outcome == Outcome.EXCLUDED)

    assert set(articles) >= {f"{n}°" for n in (1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13)}


def test_a_share_of_requests_falls_within_three_days_of_the_deadline(
    plans: list[CasePlan],
) -> None:
    near = [p for p in plans if p.family == "deadline_near"]
    for p in near:
        d = decide(p.facts, p.dates, HOLIDAYS)
        assert d.deadline is not None
        assert abs((p.dates.withdrawal_date - d.deadline).days) <= 3
    assert len(near) >= N // 5


def test_sans_objet_facts_follow_principle_3(plans: list[CasePlan]) -> None:
    for p in plans:
        f = p.facts
        remote = f.conclusion_mode == ConclusionMode.REMOTE
        assert (f.conclusion_place == ConclusionPlace.NOT_APPLICABLE) == remote, p.case_id
        goods = f.contract_object in {ContractObject.GOODS, ContractObject.GOODS_WITH_SERVICE}
        assert (f.delivery_pattern == DeliveryPattern.NOT_APPLICABLE) == (not goods), p.case_id
        service = f.contract_object == ContractObject.SERVICE
        assert (f.service_category == ServiceCategory.NOT_APPLICABLE) == (not service), p.case_id
        if not goods:
            assert not (f.perishable or f.hygiene_sealed or f.inseparably_mixed), p.case_id
            assert not p.dates.receipt_dates, p.case_id


def test_no_case_the_text_does_not_settle(plans: list[CasePlan]) -> None:
    for p in plans:
        f, d = p.facts, p.dates
        start = period_start(f, d)
        goods = f.contract_object in {ContractObject.GOODS, ContractObject.GOODS_WITH_SERVICE}
        if goods and start is None and p.outcome != Outcome.EXCLUDED:
            # Demande avant la réception : seulement hors établissement (L221-18, 2°).
            assert is_off_premises(f), p.case_id
        if start is not None:
            assert d.withdrawal_date > start or is_off_premises(f), p.case_id
        if d.withdrawal_info_late_date is not None:
            assert not f.withdrawal_info_before_conclusion, p.case_id
            assert start is not None
            assert d.withdrawal_info_late_date > initial_deadline(start, HOLIDAYS), p.case_id
        for performed in (d.service_fully_performed_date, d.performance_start_date):
            if performed is not None:
                deadline = decide(f, d, HOLIDAYS).deadline
                assert performed != d.withdrawal_date, p.case_id
                assert deadline is None or performed != deadline, p.case_id


def test_requests_stay_far_from_extended_deadlines(plans: list[CasePlan]) -> None:
    for p in plans:
        if p.facts.withdrawal_info_before_conclusion or p.outcome in {
            Outcome.EXCLUDED,
            Outcome.OUT_OF_SCOPE,
        }:
            continue
        deadline = decide(p.facts, p.dates, HOLIDAYS).deadline
        assert deadline is not None
        assert abs((p.dates.withdrawal_date - deadline).days) >= 7, p.case_id


def test_dates_stay_within_the_calendar(plans: list[CasePlan]) -> None:
    low, high = date(2026, 1, 1), date(2028, 6, 30)
    for p in plans:
        d = p.dates
        all_dates = [d.conclusion_date, d.withdrawal_date, *d.receipt_dates]
        assert all(low <= x <= high for x in all_dates), p.case_id
        assert d.withdrawal_date >= d.conclusion_date + timedelta(days=1), p.case_id


def test_each_plan_names_what_is_sold_and_how(plans: list[CasePlan]) -> None:
    for p in plans:
        assert p.item and p.channel, p.case_id


def test_payment_obligation_is_true_for_every_paid_purchase(plans: list[CasePlan]) -> None:
    # Un achat de bien ou un contrat d'énergie est payant : le paiement n'est jamais sans objet.
    for p in plans:
        if p.facts.contract_object not in {ContractObject.SERVICE, ContractObject.DIGITAL_CONTENT}:
            assert p.facts.payment_obligation, p.case_id
