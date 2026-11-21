"""Fait rédiger par un LLM le texte de chaque cas d'un plan de rétractation (003, étape 1).

Le rédacteur reçoit la liste des faits à raconter, jamais l'issue. Chaque brouillon est enregistré
tel quel dans `drafts/<version>/<cas>.json`, avec le modèle qui l'a écrit et l'empreinte du prompt.
Un cas déjà rédigé n'est jamais redemandé.

Rédacteur : Claude Opus 5.5, un autre fournisseur que les modèles évalués (Mistral, TypeSafe,
Perplexity). Pas de modèle de repli en cas de refus, comme pour rag-qa : un brouillon écrit par un
autre modèle changerait la provenance du golden set. Un refus est enregistré sans texte.

    uv run --env-file .env python domains/droit-consommation/consommation_withdrawal_draft.py \\
        --split dev --n 150 --seed <graine>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Protocol

from consommation_withdrawal_plan import CasePlan, plan_cases
from consommation_withdrawal_rules import (
    ContractObject,
    DeliveryPattern,
    PriceFluctuation,
)

DOMAIN_DIR = Path(__file__).parent
GOLDEN_DIR = DOMAIN_DIR / "golden" / "withdrawal-decision"
SYSTEM_PROMPT_PATH = GOLDEN_DIR / "prompts" / "system.md"

WRITER_MODEL = "claude-opus-5-5"
WRITER_EFFORT = "medium"
MAX_TOKENS = 16000

CASE_SCHEMA: dict = {
    "type": "object",
    "properties": {"case_text": {"type": "string"}, "doubt": {"type": "string"}},
    "required": ["case_text", "doubt"],
    "additionalProperties": False,
}

MONTHS = (
    "janvier",
    "février",
    "mars",
    "avril",
    "mai",
    "juin",
    "juillet",
    "août",
    "septembre",
    "octobre",
    "novembre",
    "décembre",
)
SERVICE_DATE_GAP = timedelta(days=21)  # un service daté a lieu trois semaines après D


def french_date(day: date) -> str:
    number = "1er" if day.day == 1 else str(day.day)
    return f"le {number} {MONTHS[day.month - 1]} {day.year}"


# --- Les faits à raconter -------------------------------------------------------------------


def _object_statements(p: CasePlan) -> list[str]:
    f, d = p.facts, p.dates
    out: list[str] = []
    if f.contract_object in {ContractObject.GOODS, ContractObject.GOODS_WITH_SERVICE}:
        if d.receipt_dates:
            receipts = ", puis ".join(french_date(r) for r in d.receipt_dates)
            out.append(f"Le consommateur a reçu la livraison {receipts}.")
            if f.delivery_pattern == DeliveryPattern.MULTIPLE_SEPARATE:
                out.append("C'est la dernière livraison de la commande.")
            if f.delivery_pattern == DeliveryPattern.REGULAR_SUPPLY:
                out.append("Les livraisons continuent chaque mois.")
        elif f.delivery_deferred_over_30_days:
            out.append("La livraison est prévue dans dix-huit mois : rien n'est encore livré.")
        else:
            out.append("Rien n'est encore livré au moment de la demande.")
    if f.contract_object == ContractObject.SERVICE and d.service_fully_performed_date:
        out.append(
            f"Le service a été entièrement exécuté {french_date(d.service_fully_performed_date)}."
        )
    if f.contract_object == ContractObject.DIGITAL_CONTENT:
        if d.performance_start_date:
            out.append(
                "Le consommateur a commencé à télécharger ou à utiliser le contenu "
                f"{french_date(d.performance_start_date)}."
            )
        else:
            out.append("Le consommateur n'a encore ni téléchargé ni utilisé le contenu.")
    if f.fixed_date_or_period:
        when = french_date(d.withdrawal_date + SERVICE_DATE_GAP)
        out.append(f"Le service doit être fourni {when}, date fixée à la réservation.")
    return out


def _consent_statements(p: CasePlan) -> list[str]:
    """Paiement, accord et reconnaissance : dits pour les services et contenus exécutés."""
    f, d = p.facts, p.dates
    performed = d.service_fully_performed_date or d.performance_start_date
    if f.contract_object not in {ContractObject.SERVICE, ContractObject.DIGITAL_CONTENT}:
        return []
    out = [
        "Le contrat est payant."
        if f.payment_obligation
        else "Le consommateur ne paie rien pour ce contrat."
    ]
    if performed is None or not f.payment_obligation:
        return out
    out.append(
        "Avant la conclusion, le consommateur a demandé expressément que l'exécution commence "
        "tout de suite, sans attendre quatorze jours."
        if f.prior_express_consent
        else "Le consommateur n'a jamais demandé que l'exécution commence avant quatorze jours."
    )
    out.append(
        "Il a reconnu par écrit qu'il perdrait alors la possibilité de renoncer au contrat."
        if f.loss_acknowledged
        else "Il n'a pas reconnu qu'il perdrait la possibilité de renoncer au contrat."
    )
    if f.contract_object == ContractObject.DIGITAL_CONTENT:
        out.append(
            "Le professionnel lui a envoyé une confirmation écrite de cet accord."
            if f.consent_confirmation_provided
            else "Le professionnel ne lui a envoyé aucune confirmation de cet accord."
        )
    return out


def _nature_statements(p: CasePlan) -> list[str]:
    f = p.facts
    out: list[str] = []
    if f.price_fluctuation == PriceFluctuation.FINANCIAL_MARKET:
        out.append("Le prix suit le cours d'un marché financier, que le vendeur ne contrôle pas.")
    if f.price_fluctuation == PriceFluctuation.OTHER_MARKET:
        out.append("Le prix suit les cours d'un marché, que le vendeur ne contrôle pas.")
    if f.hygiene_sealed:
        out.append(
            "Le bien est livré scellé pour des raisons d'hygiène : une fois ouvert, il ne peut "
            "plus être renvoyé."
        )
    if f.sealed_media_or_software:
        out.append("Le bien est livré sous scellé.")
    if f.hygiene_sealed or f.sealed_media_or_software:
        out.append(
            "Après la livraison, le consommateur a ouvert l'emballage scellé."
            if f.unsealed_by_consumer
            else "L'emballage scellé n'a pas été ouvert."
        )
    if f.inseparably_mixed:
        out.append(
            "Après la livraison, le produit a été mélangé au reste, sans pouvoir l'en séparer."
        )
    return out


def _information_statements(p: CasePlan) -> list[str]:
    if p.facts.withdrawal_info_before_conclusion:
        return [
            "Avant la conclusion, le professionnel a remis les informations sur la possibilité "
            "de renoncer au contrat : conditions, délai, modalités et formulaire type."
        ]
    out = [
        "À la conclusion, le professionnel n'a remis aucune information sur la possibilité de "
        "renoncer au contrat."
    ]
    late = p.dates.withdrawal_info_late_date
    if late is not None:
        out.append(f"Le consommateur a reçu ces informations plus tard, {french_date(late)}.")
    return out


def fact_statements(p: CasePlan) -> list[str]:
    """Les faits à raconter, en phrases simples : ce que le texte doit permettre de retrouver."""
    return [
        f"Ce qui est vendu : {p.item}.",
        f"Comment le contrat a été conclu : {p.channel}, {french_date(p.dates.conclusion_date)}.",
        *_object_statements(p),
        *_consent_statements(p),
        *_nature_statements(p),
        *_information_statements(p),
        f"Le consommateur écrit au professionnel {french_date(p.dates.withdrawal_date)} pour "
        "renoncer au contrat.",
    ]


def render_request(p: CasePlan, system: str) -> tuple[str, str, dict]:
    statements = "\n".join(f"- {s}" for s in fact_statements(p))
    user = f"Faits à raconter, tous et seulement eux :\n\n{statements}"
    return system, user, CASE_SCHEMA


# --- Rédacteur ------------------------------------------------------------------------------


@dataclass(frozen=True)
class WriterResult:
    model: str
    stop_reason: str | None
    text: str
    usage: dict


class Writer(Protocol):
    def write(self, system: str, user: str, schema: dict) -> WriterResult: ...


class AnthropicWriter:
    """Claude, en sortie structurée (JSON Schema)."""

    def __init__(self) -> None:
        import anthropic  # importé ici : les tests n'en ont pas besoin

        self._client = anthropic.Anthropic()

    def write(self, system: str, user: str, schema: dict) -> WriterResult:
        response = self._client.messages.create(
            model=WRITER_MODEL,
            max_tokens=MAX_TOKENS,
            system=system,
            messages=[{"role": "user", "content": user}],
            output_config={
                "effort": WRITER_EFFORT,
                "format": {"type": "json_schema", "schema": schema},
            },
        )
        text = next((block.text for block in response.content if block.type == "text"), "")
        return WriterResult(
            model=response.model,
            stop_reason=response.stop_reason,
            text=text,
            usage={
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
            },
        )


def draft_case(p: CasePlan, writer: Writer, system: str) -> dict:
    system, user, schema = render_request(p, system)
    result = writer.write(system, user, schema)
    output = None
    if result.stop_reason != "refusal":
        try:
            output = json.loads(result.text)
        except json.JSONDecodeError:
            output = None
    return {
        "case_id": p.case_id,
        "model_requested": WRITER_MODEL,
        "model": result.model,
        "effort": WRITER_EFFORT,
        "prompt_sha256": hashlib.sha256(system.encode()).hexdigest(),
        "created_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "stop_reason": result.stop_reason,
        "usage": result.usage,
        "request": user,
        "output": output,
        "raw_text": result.text,
    }


def _write_atomically(path: Path, content: str) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(path)


def run_drafts(
    plans: Sequence[CasePlan], writer: Writer, drafts_dir: Path, system: str, *, workers: int = 4
) -> list[str]:
    """Rédige les cas sans brouillon ; renvoie ceux écrits, dans l'ordre du plan. Un appel qui
    échoue n'écrit rien : le cas sera retenté au prochain run."""
    drafts_dir.mkdir(parents=True, exist_ok=True)
    pending = [p for p in plans if not (drafts_dir / f"{p.case_id}.json").exists()]

    def one(p: CasePlan) -> str | None:
        try:
            draft = draft_case(p, writer, system)
        except Exception as error:  # noqa: BLE001 - un cas raté ne doit pas arrêter les autres
            print(f"{p.case_id} : échec de l'appel ({error})", file=sys.stderr)
            return None
        _write_atomically(
            drafts_dir / f"{p.case_id}.json", json.dumps(draft, ensure_ascii=False, indent=2)
        )
        return p.case_id

    with ThreadPoolExecutor(max_workers=workers) as pool:
        written = list(pool.map(one, pending))
    return [case_id for case_id in written if case_id is not None]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--split", required=True, choices=("dev", "test"))
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--version", default="v1")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)

    plans = plan_cases(args.n, args.seed)
    system = SYSTEM_PROMPT_PATH.read_text(encoding="utf-8").strip()
    drafts_dir = GOLDEN_DIR / "drafts" / args.version / args.split
    written = run_drafts(plans, AnthropicWriter(), drafts_dir, system, workers=args.workers)
    print(f"{len(written)} brouillons écrits dans {drafts_dir}")


if __name__ == "__main__":
    main()
