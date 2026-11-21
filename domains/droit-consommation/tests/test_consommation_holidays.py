from datetime import date

from consommation_holidays import easter_sunday, public_holidays


def test_easter_sunday_matches_known_dates() -> None:
    # Dates vérifiées le 2026-11-21 avec dateutil.easter, indépendant de l'algorithme testé.
    assert easter_sunday(2025) == date(2025, 4, 20)
    assert easter_sunday(2026) == date(2026, 4, 5)
    assert easter_sunday(2027) == date(2027, 3, 28)
    assert easter_sunday(2028) == date(2028, 4, 16)


def test_public_holidays_are_the_eleven_of_l3133_1() -> None:
    assert public_holidays(2026) == {
        date(2026, 1, 1),  # 1er janvier
        date(2026, 4, 6),  # lundi de Pâques
        date(2026, 5, 1),  # 1er mai
        date(2026, 5, 8),  # 8 mai
        date(2026, 5, 14),  # Ascension
        date(2026, 5, 25),  # lundi de Pentecôte
        date(2026, 7, 14),  # 14 juillet
        date(2026, 8, 15),  # Assomption
        date(2026, 11, 1),  # Toussaint
        date(2026, 11, 11),  # 11 novembre
        date(2026, 12, 25),  # Noël
    }


def test_public_holidays_can_span_several_years() -> None:
    holidays = public_holidays(2025, 2027)

    assert len(holidays) == 33
    assert date(2025, 4, 21) in holidays  # lundi de Pâques 2025
    assert date(2027, 3, 29) in holidays  # lundi de Pâques 2027
