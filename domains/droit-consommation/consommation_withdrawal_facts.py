"""Les 25 faits fermés : description en français, JSON Schema, lecture et comparaison.

Une seule source pour tous ceux qui lisent un cas : l'extraction inverse du golden set, le bras
LLM (sortie structurée) et le bras modèle de décision (une question `noul` ou `choice` par fait).
Les descriptions suivent le schéma du README de la 003 et le principe 3 (faits sans objet).
"""

from __future__ import annotations

import typing
from dataclasses import asdict, fields
from enum import StrEnum

from consommation_withdrawal_rules import ClosedFacts

FACT_DESCRIPTIONS: dict[str, str] = {
    "conclusion_mode": "remote : le contrat a été conclu sans que le professionnel et le "
    "consommateur soient physiquement ensemble, uniquement par internet, téléphone ou courrier. "
    "in_person : les deux étaient présents au moment de conclure.",
    "conclusion_place": "Pour un contrat conclu en présence des deux parties : "
    "professional_premises si c'est dans le lieu où le professionnel exerce d'habitude "
    "(magasin, agence), elsewhere sinon (domicile, lieu de travail, rue, excursion). "
    "not_applicable si le contrat a été conclu à distance.",
    "after_phone_solicitation": "Vrai si le professionnel a appelé le consommateur et que le "
    "contrat a été conclu à la suite de cet appel. Faux sinon.",
    "solicited_elsewhere_just_before": "Vrai si le contrat a été conclu dans les locaux du "
    "professionnel ou à distance, juste après que le consommateur a été sollicité "
    "personnellement par le professionnel, en sa présence, dans un autre lieu (la rue, un "
    "salon). Faux sinon, et faux si le contrat est conclu là où la sollicitation a eu lieu.",
    "during_sales_excursion": "Vrai si le contrat a été conclu pendant une excursion organisée "
    "par le professionnel pour vendre. Faux sinon.",
    "contract_object": "goods : un ou des biens. service : une prestation de service. "
    "goods_with_service : un bien avec un service associé (livraison et installation, par "
    "exemple). utility : eau, gaz ou électricité non conditionnés, ou chauffage urbain. "
    "digital_content : un contenu numérique sans support matériel (téléchargement, accès en "
    "ligne).",
    "delivery_pattern": "Pour un bien : single si tout arrive en un envoi, multiple_separate si "
    "plusieurs biens ou lots d'une même commande sont livrés séparément, regular_supply si des "
    "biens sont livrés régulièrement pendant une période. not_applicable si ce n'est pas un bien.",
    "withdrawal_info_before_conclusion": "Vrai si, avant la conclusion, le professionnel a "
    "donné les informations sur la possibilité de renoncer au contrat (conditions, délai, "
    "modalités, formulaire type). Faux s'il ne les a pas données à ce moment-là.",
    "payment_obligation": "Vrai si le consommateur paie un prix, ou s'engage à le payer, comme "
    "pour tout achat ou abonnement payant, même si le texte ne le dit pas. Faux seulement si le "
    "texte dit qu'il ne paie rien.",
    "prior_express_consent": "Vrai si le consommateur a demandé expressément, avant la "
    "conclusion, que l'exécution commence avant la fin des quatorze jours. Faux sinon, ou sans "
    "objet.",
    "loss_acknowledged": "Vrai si le consommateur a reconnu qu'il perdrait la possibilité de "
    "renoncer au contrat. Faux sinon, ou sans objet.",
    "consent_confirmation_provided": "Vrai si le professionnel a envoyé au consommateur une "
    "confirmation de son accord pour une exécution immédiate. Faux sinon, ou sans objet.",
    "price_fluctuation": "Le prix dépend de fluctuations que le professionnel ne contrôle pas : "
    "financial_market (cours d'un marché financier, de la bourse), other_market (cours d'un "
    "autre marché, par exemple celui du vin), none (prix fixe).",
    "made_to_spec_or_personalized": "Vrai si le bien est fabriqué selon les spécifications du "
    "consommateur ou nettement personnalisé. Faux sinon, ou sans objet.",
    "perishable": "Vrai si le bien se détériore ou se périme rapidement (fleurs, produits "
    "frais). Faux sinon, ou sans objet.",
    "hygiene_sealed": "Vrai si le bien a été livré scellé et ne peut pas être renvoyé, une fois "
    "ouvert, pour des raisons d'hygiène ou de santé. Faux sinon, ou sans objet.",
    "sealed_media_or_software": "Vrai si le bien est un enregistrement audio ou vidéo, ou un "
    "logiciel, livré scellé. Faux sinon, ou sans objet.",
    "unsealed_by_consumer": "Vrai si le consommateur a ouvert le scellé du bien après la "
    "livraison. Faux sinon, ou sans objet.",
    "inseparably_mixed": "Vrai si, après la livraison, le bien a été mélangé à d'autres articles "
    "sans pouvoir en être séparé. Faux sinon, ou sans objet.",
    "alcoholic_beverage": "Vrai si le bien est une boisson alcoolisée. Faux sinon.",
    "delivery_deferred_over_30_days": "Vrai si la livraison est prévue plus de trente jours "
    "après la conclusion. Faux sinon, ou sans objet.",
    "press_publication": "single_issue : un journal, un périodique ou un magazine acheté au "
    "numéro. subscription : un abonnement à une telle publication. not_applicable : pas de "
    "presse.",
    "public_auction": "Vrai si le contrat a été conclu lors d'une vente aux enchères publique. "
    "Faux sinon.",
    "service_category": "Pour un service : accommodation (hébergement autre que résidentiel : "
    "hôtel, gîte), goods_transport (transport de biens, déménagement), car_rental (location de "
    "voiture), catering (restauration, traiteur), leisure (loisirs : concert, activité), other "
    "(tout autre service). not_applicable si le contrat porte sur un bien, même avec un "
    "service associé (livraison, installation), ou sur de l'énergie ou un contenu numérique.",
    "fixed_date_or_period": "Vrai si le service doit être fourni à une date ou pendant une "
    "période fixée à l'avance. Faux sinon, ou sans objet.",
}

_HINTS = typing.get_type_hints(ClosedFacts)


def _enum_of(name: str) -> type[StrEnum] | None:
    hint = _HINTS[name]
    return hint if isinstance(hint, type) and issubclass(hint, StrEnum) else None


def closed_facts_schema() -> dict:
    """JSON Schema strict des 25 faits, dans l'ordre du dataclass."""
    properties: dict[str, dict] = {}
    for f in fields(ClosedFacts):
        enum = _enum_of(f.name)
        prop: dict = (
            {"type": "string", "enum": [e.value for e in enum]}
            if enum is not None
            else {"type": "boolean"}
        )
        properties[f.name] = {**prop, "description": FACT_DESCRIPTIONS[f.name]}
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def facts_to_json(facts: ClosedFacts) -> dict[str, object]:
    return {k: (v.value if isinstance(v, StrEnum) else v) for k, v in asdict(facts).items()}


def facts_from_json(data: dict[str, object]) -> ClosedFacts:
    """Lit des faits validés par le schéma ; une valeur inconnue lève ValueError."""
    values: dict[str, object] = {}
    for f in fields(ClosedFacts):
        enum = _enum_of(f.name)
        raw = data[f.name]
        if enum is not None:
            values[f.name] = enum(raw)
        elif isinstance(raw, bool):
            values[f.name] = raw
        else:
            raise ValueError(f"{f.name} : booléen attendu, reçu {raw!r}")
    return ClosedFacts(**values)  # type: ignore[arg-type]


def mismatched_facts(expected: ClosedFacts, read: ClosedFacts) -> list[str]:
    """Les faits lus qui diffèrent des faits attendus, dans l'ordre du schéma."""
    return [
        f.name for f in fields(ClosedFacts) if getattr(expected, f.name) != getattr(read, f.name)
    ]
