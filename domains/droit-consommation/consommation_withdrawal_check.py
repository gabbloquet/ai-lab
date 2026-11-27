"""Contrôle des cas rédigés (003, étape 1) : extraction inverse, termes interdits, relecture.

1. Extraction inverse : Gemini 4 Carbon lit chaque texte et en extrait les 25 faits fermés ; un
   écart avec le plan signale un texte infidèle. Le modèle n'est d'aucune famille évaluée par la
   003 (Mistral, TypeSafe, Perplexity), ni de celle du rédacteur (Claude).
2. Termes interdits : une qualification juridique dans le texte ferait le travail du lecteur.
3. Relecture : un fichier Markdown, confié par le propriétaire à Gemini 4 Carbon, liste chaque
   cas avec les faits à retrouver et les écarts signalés ; les verdicts reviennent en JSONL.

Un cas signalé est réécrit, jamais retiré : retirer les cas difficiles biaiserait le golden set
vers les textes qu'un LLM lit facilement.

    uv run --env-file .env python domains/droit-consommation/consommation_withdrawal_check.py \\
        --split dev --n 150 --seed <graine>
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Protocol

from consommation_withdrawal_draft import GOLDEN_DIR, fact_statements
from consommation_withdrawal_facts import (
    closed_facts_schema,
    facts_from_json,
    facts_to_json,
    mismatched_facts,
)
from consommation_withdrawal_plan import CasePlan, plan_cases

EXTRACTOR_MODEL = "gemini-4-carbon"
EXTRACTOR_SYSTEM = (
    "Tu lis un cas de consommation et tu en relèves des faits. Réponds d'après le texte seul, "
    "sans rien supposer. Un fait que le texte ne mentionne pas, ou qui est sans objet, vaut "
    "faux, ou not_applicable quand la description le prévoit. Suis la description de chaque "
    "champ du schéma."
)
BANNED_TERMS = (
    "hors établissement",
    "contrat à distance",
    "démarchage",
    "délai de rétractation",
    "exclusion",
    "exclu",
    "expiré",
)
_ARTICLE = re.compile(r"\b[LRD]\.? ?\d{3}-\d+(?:-\d+)?\b")
VERDICTS = frozenset({"ok", "rewrite"})


def banned_terms(text: str) -> list[str]:
    """Les qualifications juridiques et numéros d'article présents dans un texte."""
    lowered = text.lower()
    found = [t for t in BANNED_TERMS if re.search(rf"\b{re.escape(t)}\b", lowered)]
    return found + _ARTICLE.findall(text)


# --- Extraction inverse ---------------------------------------------------------------------


@dataclass(frozen=True)
class ExtractorResult:
    model: str
    text: str
    usage: dict


class Extractor(Protocol):
    def extract(self, system: str, text: str, schema: dict) -> ExtractorResult: ...


class GeminiExtractor:
    """Gemini, en sortie structurée (JSON Schema)."""

    def __init__(self) -> None:
        from google import genai  # importé ici : les tests n'en ont pas besoin

        self._client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

    def extract(self, system: str, text: str, schema: dict) -> ExtractorResult:
        from google.genai import types

        response = self._client.models.generate_content(
            model=EXTRACTOR_MODEL,
            contents=text,
            config=types.GenerateContentConfig(
                system_instruction=system,
                response_mime_type="application/json",
                response_json_schema=schema,
            ),
        )
        usage = response.usage_metadata
        return ExtractorResult(
            model=response.model_version or EXTRACTOR_MODEL,
            text=response.text or "",
            usage={
                "input_tokens": getattr(usage, "prompt_token_count", None),
                "output_tokens": getattr(usage, "candidates_token_count", None),
                "thoughts_tokens": getattr(usage, "thoughts_token_count", None),
            },
        )


def check_case(p: CasePlan, draft: dict, extractor: Extractor) -> dict:
    text = draft["output"]["case_text"]
    result = extractor.extract(EXTRACTOR_SYSTEM, text, closed_facts_schema())
    try:
        read = facts_from_json(json.loads(result.text))
    except (json.JSONDecodeError, KeyError, ValueError):
        read = None
    return {
        "case_id": p.case_id,
        "model_requested": EXTRACTOR_MODEL,
        "model": result.model,
        "created_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "usage": result.usage,
        "extracted": None if read is None else facts_to_json(read),
        "mismatches": None if read is None else mismatched_facts(p.facts, read),
        "banned_terms": banned_terms(text),
        "raw_text": result.text,
    }


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def run_checks(
    plans: Sequence[CasePlan],
    drafts_dir: Path,
    checks_dir: Path,
    extractor: Extractor,
    *,
    workers: int = 4,
) -> list[str]:
    """Contrôle les brouillons qui ont un texte et pas encore de contrôle ; renvoie les cas
    contrôlés, dans l'ordre du plan."""
    checks_dir.mkdir(parents=True, exist_ok=True)
    pending = []
    for p in plans:
        draft_path = drafts_dir / f"{p.case_id}.json"
        if (checks_dir / f"{p.case_id}.json").exists() or not draft_path.exists():
            continue
        draft = _read_json(draft_path)
        if draft.get("output"):
            pending.append((p, draft))

    def one(item: tuple[CasePlan, dict]) -> str | None:
        p, draft = item
        try:
            check = check_case(p, draft, extractor)
        except Exception as error:  # noqa: BLE001 - un cas raté ne doit pas arrêter les autres
            print(f"{p.case_id} : échec de l'appel ({error})", file=sys.stderr)
            return None
        path = checks_dir / f"{p.case_id}.json"
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(check, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(path)
        return p.case_id

    with ThreadPoolExecutor(max_workers=workers) as pool:
        done = list(pool.map(one, pending))
    return [case_id for case_id in done if case_id is not None]


# --- Relecture ------------------------------------------------------------------------------

REVIEW_INSTRUCTIONS = """\
# Relecture des cas de rétractation

Chaque cas ci-dessous est un texte rédigé à partir d'une liste de faits. Ta tâche : dire, pour
chaque cas, si le texte permet à un lecteur attentif de retrouver **chacun** des faits listés,
**sans ambiguïté**, et sans fait en plus qui changerait la situation.

Réponds `rewrite` si au moins une de ces conditions est remplie, `ok` sinon :
- un fait de la liste manque, est flou, ou peut se lire de deux façons ;
- le texte contredit un fait de la liste, ou ajoute un fait qui pourrait changer la situation
  (une autre date, une précision sur l'emballage, la fraîcheur, la personnalisation, le prix) ;
- le texte emploie une qualification juridique (« hors établissement », « démarchage »,
  « exclu », « délai expiré »…), cite un article de loi, ou laisse entendre si le consommateur
  peut renoncer au contrat.

Les « écarts signalés » viennent d'une extraction automatique : ils indiquent où regarder, mais
ne suffisent pas à conclure. Juge sur le texte.

Format de réponse : une ligne JSON par cas, dans l'ordre, et rien d'autre :

    {"case_id": "W0000", "verdict": "ok", "reason": ""}
    {"case_id": "W0001", "verdict": "rewrite", "reason": "La date de livraison manque."}

`reason` est vide pour `ok`, et dit en une phrase ce qui ne va pas pour `rewrite`.
"""


def render_review(
    plans: Sequence[CasePlan], drafts: Mapping[str, dict], checks: Mapping[str, dict]
) -> str:
    """Le fichier de relecture : consigne, format de réponse, puis un bloc par cas rédigé."""
    blocks = [REVIEW_INSTRUCTIONS]
    for p in plans:
        draft = drafts.get(p.case_id)
        if not draft or not draft.get("output"):
            continue
        check = checks.get(p.case_id, {})
        mismatches = check.get("mismatches")
        flags = (
            "extraction illisible"
            if mismatches is None and check
            else ", ".join(f"`{m}`" for m in mismatches or []) or "aucun"
        )
        if check.get("banned_terms"):
            flags += " ; termes interdits : " + ", ".join(check["banned_terms"])
        statements = "\n".join(f"- {s}" for s in fact_statements(p))
        blocks.append(
            f"## Cas {p.case_id}\n\n**Texte**\n\n{draft['output']['case_text']}\n\n"
            f"**Faits à retrouver**\n\n{statements}\n\n**Écarts signalés** : {flags}\n"
        )
    return "\n".join(blocks)


def review_chunks(plans: Sequence[CasePlan], parts: int) -> list[list[CasePlan]]:
    """Découpe les cas en `parts` fichiers de relecture de tailles voisines, dans l'ordre."""
    size, extra = divmod(len(plans), parts)
    chunks, start = [], 0
    for i in range(parts):
        end = start + size + (1 if i < extra else 0)
        chunks.append(list(plans[start:end]))
        start = end
    return chunks


def load_verdicts(path: Path) -> dict[str, dict]:
    """Les verdicts du relecteur, par cas. Une ligne mal formée lève ValueError."""
    verdicts: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("verdict") not in VERDICTS:
            raise ValueError(f"verdict inconnu : {row!r}")
        verdicts[row["case_id"]] = {"verdict": row["verdict"], "reason": row.get("reason", "")}
    return verdicts


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--split", required=True, choices=("dev", "test"))
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--version", default="v1")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--review-parts", type=int, default=1)
    parser.add_argument(
        "--eu-project",
        help="extraire avec Gemini 4 Carbon sur Agent Platform, multi-région eu (projet GCP)",
    )
    args = parser.parse_args(argv)

    plans = plan_cases(args.n, args.seed)
    drafts_dir = GOLDEN_DIR / "drafts" / args.version / args.split
    checks_dir = GOLDEN_DIR / "checks" / args.version / args.split
    if args.eu_project:
        from consommation_withdrawal_review import GeminiEuReviewer

        extractor: Extractor = GeminiEuReviewer(args.eu_project)
    else:
        extractor = GeminiExtractor()
    done = run_checks(plans, drafts_dir, checks_dir, extractor, workers=args.workers)
    print(f"{len(done)} cas contrôlés dans {checks_dir}")

    drafts = {p.stem: _read_json(p) for p in drafts_dir.glob("*.json")}
    checks = {p.stem: _read_json(p) for p in checks_dir.glob("*.json")}
    review_dir = GOLDEN_DIR / "review" / args.version
    review_dir.mkdir(parents=True, exist_ok=True)
    chunks = review_chunks(plans, args.review_parts)
    for i, chunk in enumerate(chunks, 1):
        name = f"{args.split}.md" if len(chunks) == 1 else f"{args.split}-{i}.md"
        (review_dir / name).write_text(render_review(chunk, drafts, checks), encoding="utf-8")
    flagged = sum(1 for c in checks.values() if c.get("mismatches") or c.get("banned_terms"))
    print(
        f"Relecture : {len(chunks)} fichier(s) dans {review_dir} ({flagged} cas signalés sur "
        f"{len(checks)})"
    )


if __name__ == "__main__":
    main()
