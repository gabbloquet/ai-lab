"""Jours fériés de métropole : les onze fêtes légales de l'article L3133-1 du Code du travail.

Texte vérifié sur Légifrance le 2026-11-21 (version en vigueur depuis le 10/08/2016). Sans les
jours propres à l'Alsace-Moselle ni à l'outre-mer. Calculé sans bibliothèque, pour que la liste
ne dépende d'aucune version externe.
"""

from __future__ import annotations

from datetime import date, timedelta


def easter_sunday(year: int) -> date:
    """Dimanche de Pâques du calendrier grégorien (algorithme de Meeus, Jones et Butcher)."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    ell = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * ell) // 451
    month, day = divmod(h + ell - 7 * m + 114, 31)
    return date(year, month, day + 1)


def _holidays_of(year: int) -> set[date]:
    easter = easter_sunday(year)
    return {
        date(year, 1, 1),
        easter + timedelta(days=1),  # lundi de Pâques
        date(year, 5, 1),
        date(year, 5, 8),
        easter + timedelta(days=39),  # Ascension
        easter + timedelta(days=50),  # lundi de Pentecôte
        date(year, 7, 14),
        date(year, 8, 15),
        date(year, 11, 1),
        date(year, 11, 11),
        date(year, 12, 25),
    }


def public_holidays(first_year: int, last_year: int | None = None) -> frozenset[date]:
    """Les fêtes légales des années first_year à last_year incluses."""
    last = first_year if last_year is None else last_year
    days: set[date] = set()
    for year in range(first_year, last + 1):
        days |= _holidays_of(year)
    return frozenset(days)
