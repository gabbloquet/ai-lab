import pytest
from consommation_holidays import public_holidays
from consommation_withdrawal_hand_cases import HAND_CASES, TABLE_PATH, HandCase, render_table
from consommation_withdrawal_rules import decide

HOLIDAYS = public_holidays(2025, 2028)


@pytest.mark.parametrize("case", HAND_CASES, ids=lambda c: c.case_id)
def test_rules_agree_with_the_hand_written_case(case: HandCase) -> None:
    assert decide(case.facts, case.dates, HOLIDAYS).outcome == case.expected


def test_case_ids_are_unique() -> None:
    ids = [c.case_id for c in HAND_CASES]

    assert len(ids) == len(set(ids))


def test_review_table_is_up_to_date() -> None:
    assert TABLE_PATH.read_text(encoding="utf-8") == render_table()
