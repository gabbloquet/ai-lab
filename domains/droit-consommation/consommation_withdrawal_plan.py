"""Plan seedé du golden set de rétractation (expérience 003, étape 1) : faits, dates et issue.

Chaque cas est tiré dans une famille de scénarios, puis son issue est calculée par les règles :
le plan ne décide jamais lui-même. Chaque famille annonce l'issue qu'elle vise, et le tirage
échoue si les règles en rendent une autre, pour attraper une erreur de famille.

Le plan respecte les choix du README de la 003 : faits sans objet selon le principe 3, aucune
configuration que le texte ne tranche pas, D à au moins 7 jours des échéances prolongées, et une
part des D à trois jours au plus de l'échéance initiale. La rédaction des cas vient après.
"""

from __future__ import annotations

import random
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date, timedelta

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
    applicable_deadline,
    decide,
    initial_deadline,
)

HOLIDAYS = public_holidays(2025, 2028)
FIRST_CONCLUSION = date(2026, 1, 5)
LAST_CONCLUSION = date(2026, 12, 15)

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

# --- Ce qui est vendu : libellés inventés, sans marque, pour le rédacteur ---

NEUTRAL_GOODS = (
    "une lampe de bureau",
    "un casque audio",
    "une chaise de jardin",
    "un aspirateur",
    "une poêle",
    "un sac à dos",
    "une couette",
    "un grille-pain",
    "une perceuse",
    "un tapis de salon",
)
GOODS_WITH_SERVICE = (
    "un lave-linge livré et installé",
    "une cuisinière livrée et raccordée",
    "un téléviseur livré et fixé au mur",
)
MULTIPLE_GOODS = (
    "deux meubles d'une même commande, livrés séparément",
    "un ordinateur et son écran, livrés en deux colis",
    "une bibliothèque livrée en plusieurs lots",
)
REGULAR_GOODS = (
    "une box de thé livrée chaque mois",
    "des capsules de café livrées chaque mois",
    "des croquettes pour chat livrées chaque mois",
)
OTHER_SERVICES = (
    "un contrat de ménage à domicile",
    "des cours particuliers de mathématiques",
    "un contrat d'entretien de jardin",
    "un bilan de compétences",
)
UTILITIES = (
    "un contrat d'électricité",
    "un contrat de gaz naturel",
    "un abonnement au chauffage urbain",
)
DIGITAL_CONTENT = (
    "un film en téléchargement",
    "un livre numérique",
    "un logiciel en téléchargement",
    "un jeu vidéo dématérialisé",
)
DATED_SERVICES = {
    ServiceCategory.ACCOMMODATION: ("une semaine dans un gîte", "deux nuits d'hôtel"),
    ServiceCategory.GOODS_TRANSPORT: ("un déménagement",),
    ServiceCategory.CAR_RENTAL: ("une location de voiture pour un week-end",),
    ServiceCategory.CATERING: ("un repas traiteur pour une réception",),
    ServiceCategory.LEISURE: ("deux places de concert", "un saut en parachute"),
}
UNDATED_LEISURE = ("un carnet de dix cours de yoga, sans date fixée",)

# Exclusions des biens : (article, libellés, faits).
GOODS_EXCLUSIONS: tuple[tuple[str, tuple[str, ...], dict[str, object]], ...] = (
    (
        "2°",
        ("des pièces d'or au cours de la bourse", "un lingot d'argent au cours du marché"),
        {"price_fluctuation": PriceFluctuation.FINANCIAL_MARKET},
    ),
    (
        "3°",
        (
            "un canapé fabriqué aux dimensions demandées",
            "un t-shirt imprimé avec la photo du client",
            "une bague gravée à son prénom",
        ),
        {"made_to_spec_or_personalized": True},
    ),
    (
        "4°",
        ("un bouquet de fleurs coupées", "un panier de fruits frais", "un gâteau d'anniversaire"),
        {"perishable": True},
    ),
    (
        "5°",
        ("une brosse à dents électrique scellée", "un maillot de bain sous emballage scellé"),
        {"hygiene_sealed": True, "unsealed_by_consumer": True},
    ),
    (
        "6°",
        ("du fioul livré dans la cuve", "des granulés de bois versés dans le silo"),
        {"inseparably_mixed": True},
    ),
    (
        "7°",
        ("du vin acheté en primeur", "du cognac acheté en vente anticipée"),
        {
            "alcoholic_beverage": True,
            "delivery_deferred_over_30_days": True,
            "price_fluctuation": PriceFluctuation.OTHER_MARKET,
        },
    ),
    (
        "9°",
        (
            "un jeu vidéo sous blister",
            "un coffret de films sous film plastique",
            "un logiciel en boîte scellée",
        ),
        {"sealed_media_or_software": True, "unsealed_by_consumer": True},
    ),
    (
        "10°",
        ("un numéro d'un magazine", "un quotidien acheté au numéro"),
        {"press_publication": PressPublication.SINGLE_ISSUE},
    ),
    (
        "11°",
        ("un tableau acquis par enchère téléphonique, lors d'une vente aux enchères publique",),
        {"public_auction": True},
    ),
)

# Quasi-exclusions des biens : un fait voisin, mais l'exclusion ne joue pas.
GOODS_NEAR_EXCLUSIONS: tuple[tuple[str, tuple[str, ...], dict[str, object]], ...] = (
    ("5°", ("une brosse à dents électrique scellée, restée fermée",), {"hygiene_sealed": True}),
    (
        "7°",
        ("du vin livré sous huit jours, au prix lié au marché du vin",),
        {"alcoholic_beverage": True, "price_fluctuation": PriceFluctuation.OTHER_MARKET},
    ),
    ("9°", ("un jeu vidéo sous blister, resté fermé",), {"sealed_media_or_software": True}),
    (
        "10°",
        ("un abonnement d'un an à un magazine",),
        {
            "press_publication": PressPublication.SUBSCRIPTION,
            "delivery_pattern": DeliveryPattern.REGULAR_SUPPLY,
        },
    ),
    (
        "2°",
        ("du café en grains au prix lié au marché du café",),
        {"price_fluctuation": PriceFluctuation.OTHER_MARKET},
    ),
)

# --- Canaux de conclusion ---

IN_SCOPE_CHANNELS: tuple[tuple[float, str, dict[str, object]], ...] = (
    (0.55, "commande en ligne", {}),
    (
        0.15,
        "vente au domicile du consommateur",
        {
            "conclusion_mode": ConclusionMode.IN_PERSON,
            "conclusion_place": ConclusionPlace.ELSEWHERE,
        },
    ),
    (
        0.08,
        "signé en boutique juste après une sollicitation dans la rue",
        {
            "conclusion_mode": ConclusionMode.IN_PERSON,
            "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
            "solicited_elsewhere_just_before": True,
        },
    ),
    (
        0.05,
        "commandé en ligne juste après une sollicitation sur un salon",
        {"solicited_elsewhere_just_before": True},
    ),
    (
        0.05,
        "acheté pendant une excursion organisée par le vendeur",
        {
            "conclusion_mode": ConclusionMode.IN_PERSON,
            "conclusion_place": ConclusionPlace.ELSEWHERE,
            "during_sales_excursion": True,
        },
    ),
    (
        0.07,
        "signé en boutique à la suite d'un appel du vendeur",
        {
            "conclusion_mode": ConclusionMode.IN_PERSON,
            "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
            "after_phone_solicitation": True,
        },
    ),
    (0.05, "conclu au téléphone, lors d'un appel du vendeur", {"after_phone_solicitation": True}),
)
IN_STORE = (
    "acheté en boutique, sans démarchage",
    {
        "conclusion_mode": ConclusionMode.IN_PERSON,
        "conclusion_place": ConclusionPlace.PROFESSIONAL_PREMISES,
    },
)
OFF_PREMISES_CHANNELS = tuple(
    c
    for c in IN_SCOPE_CHANNELS
    if c[1] != "commande en ligne" and "téléphone" not in c[1] and "appel" not in c[1]
)

SERVICE_FACTS = {
    "contract_object": ContractObject.SERVICE,
    "delivery_pattern": DeliveryPattern.NOT_APPLICABLE,
}
NON_GOODS_FACTS = {"delivery_pattern": DeliveryPattern.NOT_APPLICABLE}


@dataclass(frozen=True)
class CasePlan:
    case_id: str
    family: str
    item: str
    channel: str
    facts: ClosedFacts
    dates: CaseDates
    outcome: Outcome
    exclusion: str | None = None  # l'article de L221-28 visé ou frôlé


@dataclass(frozen=True)
class _Draw:
    item: str
    channel: str
    facts: ClosedFacts
    dates: CaseDates
    intended: Outcome
    exclusion: str | None = None


class _Sampler:
    def __init__(self, rng: random.Random) -> None:
        self.rng = rng

    def pick(self, options: tuple[str, ...]) -> str:
        return self.rng.choice(options)

    def conclusion(self) -> date:
        span = (LAST_CONCLUSION - FIRST_CONCLUSION).days
        return FIRST_CONCLUSION + timedelta(days=self.rng.randint(0, span))

    def channel(self) -> tuple[str, dict[str, object]]:
        weights = [c[0] for c in IN_SCOPE_CHANNELS]
        _, label, overrides = self.rng.choices(IN_SCOPE_CHANNELS, weights=weights)[0]
        return label, overrides

    def off_premises_channel(self) -> tuple[str, dict[str, object]]:
        _, label, overrides = self.rng.choice(OFF_PREMISES_CHANNELS)
        return label, overrides

    def days(self, low: int, high: int) -> timedelta:
        return timedelta(days=self.rng.randint(low, high))


def _facts(**overrides: object) -> ClosedFacts:
    return replace(BASE_FACTS, **overrides)


def _goods_dates(s: _Sampler, withdrawal_offset: Callable[[date, date], date]) -> CaseDates:
    """Un bien reçu 1 à 10 jours après la conclusion ; D placé par rapport à l'échéance."""
    concluded = s.conclusion()
    received = concluded + s.days(1, 10)
    deadline = initial_deadline(received, HOLIDAYS)
    return CaseDates(concluded, (received,), withdrawal_offset(received, deadline))


def _within(s: _Sampler) -> Callable[[date, date], date]:
    """D entre le lendemain du départ et l'échéance, loin de celle-ci."""
    return lambda start, deadline: start + s.days(1, max(1, (deadline - start).days - 4))


def _after(s: _Sampler) -> Callable[[date, date], date]:
    return lambda start, deadline: deadline + s.days(5, 60)


# --- Familles ---


def _scope_out(s: _Sampler) -> _Draw:
    label, overrides = IN_STORE
    dates = _goods_dates(s, _within(s))
    return _Draw(s.pick(NEUTRAL_GOODS), label, _facts(**overrides), dates, Outcome.OUT_OF_SCOPE)


def _deadline_near(s: _Sampler) -> _Draw:
    """D à trois jours au plus de l'échéance initiale, avec reports de L221-19, 3°."""
    label, overrides = s.channel()
    concluded = s.conclusion()
    received = concluded + s.days(1, 10)
    deadline = initial_deadline(received, HOLIDAYS)
    offset = s.rng.choice((-3, -2, -1, 0, 0, 1, 1, 2, 3))
    withdrawal = deadline + timedelta(days=offset)
    intended = Outcome.YES if offset <= 0 else Outcome.EXPIRED
    dates = CaseDates(concluded, (received,), withdrawal)
    return _Draw(s.pick(NEUTRAL_GOODS), label, _facts(**overrides), dates, intended)


def _start_variant(s: _Sampler) -> _Draw:
    """Les points de départ de L221-18 autres que la réception d'un bien unique."""
    label, overrides = s.channel()
    kind = s.rng.choice(("service", "utility", "digital", "with_service", "multiple", "regular"))
    expired = s.rng.random() < 0.4
    concluded = s.conclusion()
    if kind in {"service", "utility", "digital"}:
        obj = {
            "service": ContractObject.SERVICE,
            "utility": ContractObject.UTILITY,
            "digital": ContractObject.DIGITAL_CONTENT,
        }[kind]
        extra: dict[str, object] = {"contract_object": obj, **NON_GOODS_FACTS}
        if obj == ContractObject.SERVICE:
            extra["service_category"] = ServiceCategory.OTHER
        items = {"service": OTHER_SERVICES, "utility": UTILITIES, "digital": DIGITAL_CONTENT}[kind]
        deadline = initial_deadline(concluded, HOLIDAYS)
        withdrawal = (_after(s) if expired else _within(s))(concluded, deadline)
        dates = CaseDates(concluded, (), withdrawal)
        intended = Outcome.EXPIRED if expired else Outcome.YES
        return _Draw(s.pick(items), label, _facts(**overrides, **extra), dates, intended)
    first = concluded + s.days(1, 6)
    if kind == "with_service":
        receipts: tuple[date, ...] = (first,)
        extra = {"contract_object": ContractObject.GOODS_WITH_SERVICE}
        items = GOODS_WITH_SERVICE
        start = first
    elif kind == "multiple":
        receipts = (first, first + s.days(3, 10))
        extra = {"delivery_pattern": DeliveryPattern.MULTIPLE_SEPARATE}
        items = MULTIPLE_GOODS
        start = receipts[-1]
    else:
        receipts = (first, first + timedelta(days=30))
        extra = {"delivery_pattern": DeliveryPattern.REGULAR_SUPPLY}
        items = REGULAR_GOODS
        start = first
    deadline = initial_deadline(start, HOLIDAYS)
    withdrawal = (_after(s) if expired else _within(s))(start, deadline)
    # Une livraison régulière : seules les réceptions survenues jusqu'à D sont connues.
    receipts = tuple(r for r in receipts if r <= withdrawal) or receipts[:1]
    dates = CaseDates(concluded, receipts, withdrawal)
    intended = Outcome.EXPIRED if expired else Outcome.YES
    return _Draw(s.pick(items), label, _facts(**overrides, **extra), dates, intended)


def _before_receipt(s: _Sampler) -> _Draw:
    """Hors établissement, rétracté avant la réception du bien (L221-18, 2°)."""
    label, overrides = s.off_premises_channel()
    concluded = s.conclusion()
    dates = CaseDates(concluded, (), concluded + s.days(1, 5))
    return _Draw(s.pick(NEUTRAL_GOODS), label, _facts(**overrides), dates, Outcome.YES)


def _extension(s: _Sampler) -> _Draw:
    """L221-20 : sans information, prolongation de douze mois, ou quatorze jours après elle."""
    label, overrides = s.channel()
    facts = _facts(**overrides, withdrawal_info_before_conclusion=False)
    concluded = s.conclusion()
    received = concluded + s.days(1, 10)
    initial = initial_deadline(received, HOLIDAYS)
    expired = s.rng.random() < 0.4
    if s.rng.random() < 0.5:
        extended = applicable_deadline(
            facts, CaseDates(concluded, (received,), initial), initial, HOLIDAYS
        )
        withdrawal = (
            extended + s.days(7, 60)
            if expired
            else initial + s.days(7, (extended - initial).days - 7)
        )
        dates = CaseDates(concluded, (received,), withdrawal)
    else:
        late = initial + s.days(10, 200)
        probe = CaseDates(concluded, (received,), late, withdrawal_info_late_date=late)
        extended = applicable_deadline(facts, probe, initial, HOLIDAYS)
        withdrawal = (
            extended + s.days(7, 40) if expired else late + s.days(1, (extended - late).days - 7)
        )
        dates = replace(probe, withdrawal_date=withdrawal)
    intended = Outcome.EXPIRED if expired else Outcome.YES
    return _Draw(s.pick(NEUTRAL_GOODS), label, facts, dates, intended)


def _performance_exclusion(s: _Sampler, article: str, near: bool) -> _Draw:
    """1° et 13° : exécution avant D et avant la fin du délai, avec ou sans les conditions."""
    label, overrides = s.channel()
    concluded = s.conclusion()
    deadline = initial_deadline(concluded, HOLIDAYS)
    performed = concluded + s.days(0 if article == "13°" else 1, 5)
    withdrawal = performed + s.days(1, max(1, (deadline - performed).days - 1))
    paid = near or s.rng.random() < 0.8
    if article == "1°":
        base: dict[str, object] = {**SERVICE_FACTS, "service_category": ServiceCategory.OTHER}
        conditions = {"prior_express_consent": True, "loss_acknowledged": not near}
        dates = CaseDates(concluded, (), withdrawal, service_fully_performed_date=performed)
        items = OTHER_SERVICES
    else:
        base = {"contract_object": ContractObject.DIGITAL_CONTENT, **NON_GOODS_FACTS}
        conditions = {
            "prior_express_consent": True,
            "loss_acknowledged": True,
            "consent_confirmation_provided": not near,
        }
        dates = CaseDates(concluded, (), withdrawal, performance_start_date=performed)
        items = DIGITAL_CONTENT
    facts = _facts(**overrides, **base, payment_obligation=paid, **(conditions if paid else {}))
    intended = Outcome.YES if near else Outcome.EXCLUDED
    return _Draw(s.pick(items), label, facts, dates, intended, article)


def _dated_service(s: _Sampler, near: bool) -> _Draw:
    """12° : service daté d'une des cinq catégories ; quasi-cas sans date ou hors catégorie."""
    label, overrides = s.channel()
    concluded = s.conclusion()
    deadline = initial_deadline(concluded, HOLIDAYS)
    dates = CaseDates(concluded, (), _within(s)(concluded, deadline))
    if not near:
        category = s.rng.choice(tuple(DATED_SERVICES))
        extra = {"service_category": category, "fixed_date_or_period": True}
        item = s.pick(DATED_SERVICES[category])
    elif s.rng.random() < 0.5:
        extra = {"service_category": ServiceCategory.LEISURE}
        item = s.pick(UNDATED_LEISURE)
    else:
        extra = {"service_category": ServiceCategory.OTHER, "fixed_date_or_period": True}
        item = "une séance de bilan de compétences fixée à une date précise"
    facts = _facts(**overrides, **SERVICE_FACTS, **extra)
    intended = Outcome.YES if near else Outcome.EXCLUDED
    return _Draw(item, label, facts, dates, intended, "12°")


def _goods_exclusion(s: _Sampler, index: int) -> _Draw:
    article, items, extra = GOODS_EXCLUSIONS[index % len(GOODS_EXCLUSIONS)]
    if article == "11°":
        # Une enchère publique suivie à distance : seul canal qui garde le contrat dans le champ.
        label, overrides = "enchère portée par téléphone, à distance", {}
    else:
        label, overrides = s.channel()
    if article in {"7°"}:
        # Livraison différée de plus de trente jours : pas encore reçu à D.
        concluded = s.conclusion()
        dates = CaseDates(concluded, (), concluded + s.days(1, 10))
    else:
        dates = _goods_dates(s, _within(s))
    return _Draw(
        s.pick(items), label, _facts(**overrides, **extra), dates, Outcome.EXCLUDED, article
    )


def _near_exclusion(s: _Sampler, index: int) -> _Draw:
    kind = index % (len(GOODS_NEAR_EXCLUSIONS) + 3)
    if kind == len(GOODS_NEAR_EXCLUSIONS):
        return _performance_exclusion(s, "1°", near=True)
    if kind == len(GOODS_NEAR_EXCLUSIONS) + 1:
        return _performance_exclusion(s, "13°", near=True)
    if kind == len(GOODS_NEAR_EXCLUSIONS) + 2:
        return _dated_service(s, near=True)
    article, items, extra = GOODS_NEAR_EXCLUSIONS[kind]
    label, overrides = s.channel()
    dates = _goods_dates(s, _within(s))
    return _Draw(s.pick(items), label, _facts(**overrides, **extra), dates, Outcome.YES, article)


def _exclusion(s: _Sampler, index: int) -> _Draw:
    """Les 12 exclusions à tour de rôle : 9 sur les biens, puis 1°, 13° et 12°."""
    kind = index % (len(GOODS_EXCLUSIONS) + 3)
    if kind < len(GOODS_EXCLUSIONS):
        return _goods_exclusion(s, kind)
    if kind == len(GOODS_EXCLUSIONS):
        return _performance_exclusion(s, "1°", near=False)
    if kind == len(GOODS_EXCLUSIONS) + 1:
        return _performance_exclusion(s, "13°", near=False)
    return _dated_service(s, near=False)


def _order_conflict(s: _Sampler, index: int) -> _Draw:
    """Plusieurs « non » : hors champ et exclu, ou exclu et délai expiré."""
    article, items, extra = GOODS_EXCLUSIONS[s.rng.choice((2, 3, 4))]  # 3°, 4°, 5°
    if index % 2 == 0:
        label, overrides = IN_STORE
        dates = _goods_dates(s, _within(s))
        intended = Outcome.OUT_OF_SCOPE
    else:
        label, overrides = s.channel()
        dates = _goods_dates(s, _after(s))
        intended = Outcome.EXCLUDED
    return _Draw(s.pick(items), label, _facts(**overrides, **extra), dates, intended, article)


def _plain(s: _Sampler) -> _Draw:
    """Le cas courant : un bien reçu, D loin de l'échéance, avant ou après."""
    label, overrides = s.channel()
    expired = s.rng.random() < 0.35
    dates = _goods_dates(s, _after(s) if expired else _within(s))
    intended = Outcome.EXPIRED if expired else Outcome.YES
    return _Draw(s.pick(NEUTRAL_GOODS), label, _facts(**overrides), dates, intended)


# Part de chaque famille dans le plan. Les familles à tour de rôle reçoivent leur rang.
FAMILY_SHARES: dict[str, float] = {
    "plain": 0.10,
    "scope_out": 0.08,
    "deadline_near": 0.22,
    "start_variant": 0.14,
    "before_receipt": 0.03,
    "extension": 0.08,
    "exclusion": 0.22,
    "near_exclusion": 0.09,
    "order_conflict": 0.04,
}
FAMILIES = tuple(FAMILY_SHARES)
_SIMPLE: dict[str, Callable[[_Sampler], _Draw]] = {
    "plain": _plain,
    "scope_out": _scope_out,
    "deadline_near": _deadline_near,
    "start_variant": _start_variant,
    "before_receipt": _before_receipt,
    "extension": _extension,
}
_ROTATING: dict[str, Callable[[_Sampler, int], _Draw]] = {
    "exclusion": _exclusion,
    "near_exclusion": _near_exclusion,
    "order_conflict": _order_conflict,
}


def _family_sequence(n: int, rng: random.Random) -> list[str]:
    """n familles aux parts de FAMILY_SHARES (arrondi par plus grand reste), mélangées."""
    raw = {f: share * n for f, share in FAMILY_SHARES.items()}
    counts = {f: int(v) for f, v in raw.items()}
    for f in sorted(raw, key=lambda f: raw[f] - counts[f], reverse=True)[
        : n - sum(counts.values())
    ]:
        counts[f] += 1
    sequence = [f for f, c in counts.items() for _ in range(c)]
    rng.shuffle(sequence)
    return sequence


PAYMENT_OBJECTS = frozenset({ContractObject.SERVICE, ContractObject.DIGITAL_CONTENT})


def _without_sans_objet_payment(draw: _Draw) -> _Draw:
    """Principe 3 : le paiement n'est lu que pour un service ou un contenu numérique (1°, 13°) ;
    sans objet ailleurs, il vaut faux."""
    if draw.facts.contract_object in PAYMENT_OBJECTS:
        return draw
    return replace(draw, facts=replace(draw.facts, payment_obligation=False))


def plan_cases(n: int, seed: int) -> list[CasePlan]:
    rng = random.Random(seed)
    sampler = _Sampler(rng)
    rank: dict[str, int] = {}
    plans = []
    for i, family in enumerate(_family_sequence(n, rng)):
        if family in _ROTATING:
            draw = _ROTATING[family](sampler, rank.get(family, 0))
            rank[family] = rank.get(family, 0) + 1
        else:
            draw = _SIMPLE[family](sampler)
        draw = _without_sans_objet_payment(draw)
        outcome = decide(draw.facts, draw.dates, HOLIDAYS).outcome
        if outcome != draw.intended:
            raise AssertionError(f"W{i:04d} ({family}) : visé {draw.intended}, règles {outcome}")
        plans.append(
            CasePlan(
                f"W{i:04d}",
                family,
                draw.item,
                draw.channel,
                draw.facts,
                draw.dates,
                outcome,
                draw.exclusion,
            )
        )
    return plans
