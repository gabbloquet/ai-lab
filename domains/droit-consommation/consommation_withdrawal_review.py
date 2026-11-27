"""Relecture des cas rédigés (003, étape 1) par Gemini 4 Carbon, appelé dans l'UE.

Chaque fichier `review/<version>/<split>-<n>.md` (consigne, puis un bloc par cas) est envoyé tel
quel au relecteur, en sortie structurée. Il doit rendre un verdict `ok` ou `rewrite` par cas, ni
plus ni moins. Les verdicts sont écrits dans `<split>-<n>-verdicts.jsonl`, que lit le build. Un
fichier déjà relu n'est pas renvoyé.

Le relecteur passe par Gemini Enterprise Agent Platform (Vertex AI), multi-région `eu`, endpoint
`aiplatform.eu.rep.googleapis.com` : le traitement reste dans l'UE (page « Data residency »
consultée le 2026-11-27). Il s'authentifie par les identifiants par défaut de gcloud (ADC) ; une
clé d'API n'est pas acceptée par cette API.

    uv run python domains/droit-consommation/consommation_withdrawal_review.py \\
        --project <projet> golden/withdrawal-decision/review/v1/dev-*.md
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from consommation_withdrawal_check import EXTRACTOR_MODEL, Extractor, ExtractorResult

REVIEWER_MODEL = EXTRACTOR_MODEL  # gemini-4-carbon
REVIEWER_LOCATION = "eu"
REVIEWER_SYSTEM = (
    "Tu relis des cas de consommation rédigés à partir d'une liste de faits. Suis exactement la "
    "consigne du document. Rends un verdict par cas, dans l'ordre, pour chaque bloc « ## Cas »."
)
VERDICTS_SCHEMA: dict = {
    "type": "object",
    "properties": {
        "verdicts": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "case_id": {"type": "string"},
                    "verdict": {"type": "string", "enum": ["ok", "rewrite"]},
                    "reason": {"type": "string"},
                },
                "required": ["case_id", "verdict", "reason"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["verdicts"],
    "additionalProperties": False,
}
_CASE = re.compile(r"^## Cas (W\d{4})$", re.M)


def case_ids_of(review: str) -> list[str]:
    return _CASE.findall(review)


def verdicts_from_response(text: str, case_ids: list[str]) -> list[dict]:
    """Les verdicts, validés : un par cas du fichier, ni plus ni moins. ValueError sinon."""
    try:
        verdicts = json.loads(text)["verdicts"]
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise ValueError(f"réponse illisible : {error}") from error
    seen = [v["case_id"] for v in verdicts]
    if sorted(seen) != sorted(case_ids) or len(set(seen)) != len(seen):
        missing = sorted(set(case_ids) - set(seen))
        extra = sorted(set(seen) - set(case_ids))
        raise ValueError(f"verdicts incomplets : manquants {missing}, en trop ou doublés {extra}")
    if any(v["verdict"] not in {"ok", "rewrite"} for v in verdicts):
        raise ValueError("verdict inconnu")
    return verdicts


def review_file(review_path: Path, reviewer: Extractor) -> Path:
    """Relit un fichier et écrit ses verdicts à côté ; ne refait rien s'ils existent déjà."""
    out = review_path.with_name(f"{review_path.stem}-verdicts.jsonl")
    if out.exists():
        return out
    review = review_path.read_text(encoding="utf-8")
    result: ExtractorResult = reviewer.extract(REVIEWER_SYSTEM, review, VERDICTS_SCHEMA)
    verdicts = verdicts_from_response(result.text, case_ids_of(review))
    tmp = out.with_suffix(".tmp")
    tmp.write_text(
        "".join(json.dumps(v, ensure_ascii=False) + "\n" for v in verdicts), encoding="utf-8"
    )
    tmp.replace(out)
    return out


class GeminiEuReviewer:
    """Gemini 4 Carbon sur Agent Platform, multi-région `eu`, authentifié par ADC."""

    def __init__(self, project: str) -> None:
        from google import genai  # importé ici : les tests n'en ont pas besoin

        self._client = genai.Client(enterprise=True, project=project, location=REVIEWER_LOCATION)
        base_url = self._client._api_client._http_options.base_url
        if ".eu.rep." not in (base_url or ""):
            raise SystemExit(f"le client ne vise pas l'endpoint UE : {base_url}")

    def extract(self, system: str, text: str, schema: dict) -> ExtractorResult:
        from google.genai import types

        response = self._client.models.generate_content(
            model=REVIEWER_MODEL,
            contents=text,
            config=types.GenerateContentConfig(
                system_instruction=system,
                response_mime_type="application/json",
                response_json_schema=schema,
            ),
        )
        usage = response.usage_metadata
        return ExtractorResult(
            model=response.model_version or REVIEWER_MODEL,
            text=response.text or "",
            usage={
                "input_tokens": getattr(usage, "prompt_token_count", None),
                "output_tokens": getattr(usage, "candidates_token_count", None),
                "thoughts_tokens": getattr(usage, "thoughts_token_count", None),
            },
        )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", required=True, help="projet Google Cloud (Agent Platform)")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args(argv)

    reviewer = GeminiEuReviewer(args.project)
    for path in args.files:
        out = review_file(path, reviewer)
        verdicts = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
        rewrites = [v["case_id"] for v in verdicts if v["verdict"] == "rewrite"]
        print(f"{path.name} : {len(verdicts)} verdicts, {len(rewrites)} à réécrire {rewrites}")


if __name__ == "__main__":
    main()
