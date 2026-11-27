"""Lecture d'un cas par les deux bras de l'étape 1 : le contexte commun et le lecteur LLM.

Les deux bras reçoivent la même consigne de lecture, les mêmes articles (L221-1, L221-4, L221-18
à L221-28) et les mêmes descriptions de faits (consommation_withdrawal_facts). Le LLM rend les 25
faits en sortie structurée ; le modèle de décision reçoit une question par fait (questions.py).
"""

from __future__ import annotations

import asyncio
import json
import time
from dataclasses import dataclass
from enum import StrEnum
from typing import Literal

from consommation_withdrawal_facts import FACT_DESCRIPTIONS, closed_facts_schema
from pydantic import BaseModel, ConfigDict, Field, create_model
from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelConnectionError, ModelServerError, ModelUnavailableError
from pydantic_ai.models import Model
from pydantic_ai.settings import ModelSettings

from exp003_decision import DOMAIN_DIR

ARTICLES_PATH = DOMAIN_DIR / "data" / "v1" / "articles.jsonl"
STEP1_ARTICLES = (
    "L221-1",
    "L221-4",
    "L221-18",
    "L221-19",
    "L221-20",
    "L221-21",
    "L221-22",
    "L221-23",
    "L221-24",
    "L221-25",
    "L221-26",
    "L221-26-1",
    "L221-27",
    "L221-28",
)
READING_INSTRUCTIONS = (
    "Tu lis un cas de consommation et tu en relèves des faits. Réponds d'après le texte du cas "
    "seul, sans rien supposer. Un fait que le texte ne mentionne pas, ou qui est sans objet, vaut "
    "faux, ou not_applicable quand la description le prévoit. Suis la description de chaque fait. "
    "Les articles du Code de la consommation ci-dessous donnent le sens des faits ; ne décide pas "
    "toi-même si le consommateur peut renoncer au contrat."
)
TEMPERATURE = 0.0
# Une panne du fournisseur (5xx, connexion coupée) n'est pas une lecture du modèle : on relance,
# comme le client Decisions relance un 429. Une sortie hors schéma, elle, n'est pas relancée.
TRANSIENT_ERRORS = (ModelUnavailableError, ModelServerError, ModelConnectionError)
TRANSIENT_RETRIES = 4


def load_articles(nums: tuple[str, ...]) -> list[dict]:
    by_num = {}
    for line in ARTICLES_PATH.read_text(encoding="utf-8").splitlines():
        article = json.loads(line)
        if article["num"] in nums:
            by_num[article["num"]] = article
    return [by_num[num] for num in nums]


def articles_block(nums: tuple[str, ...] = STEP1_ARTICLES) -> str:
    return "\n\n".join(f"Article {a['num']}\n{a['text']}" for a in load_articles(nums))


def decision_state(case_text: str) -> str:
    """Le `state` de la requête Decisions : consigne, articles, puis le cas."""
    return f"{READING_INSTRUCTIONS}\n\n{articles_block()}\n\n---\n\nCas :\n{case_text}"


def facts_model() -> type[BaseModel]:
    """Le modèle pydantic des 25 faits, généré depuis le schéma partagé, dans le même ordre."""
    fields: dict[str, tuple] = {}
    for name, prop in closed_facts_schema()["properties"].items():
        kind = Literal[tuple(prop["enum"])] if "enum" in prop else bool  # type: ignore[misc]
        fields[name] = (kind, Field(description=FACT_DESCRIPTIONS[name]))
    return create_model("ClosedFacts", __config__=ConfigDict(extra="forbid"), **fields)


@dataclass(frozen=True)
class Reading:
    facts: dict[str, object] | None
    usage: dict
    latency_s: float
    error: str | None


def _plain(value: object) -> object:
    return value.value if isinstance(value, StrEnum) else value


class LlmReader:
    """Le bras LLM : une sortie structurée des 25 faits, sans nouvel essai en cas d'échec."""

    def __init__(
        self, model: Model | str, *, settings: ModelSettings | None = None, backoff_s: float = 5.0
    ) -> None:
        self._backoff_s = backoff_s
        self._agent = Agent(
            model,
            output_type=facts_model(),
            instructions=f"{READING_INSTRUCTIONS}\n\n{articles_block()}",
            retries=0,
            model_settings=settings or ModelSettings(temperature=TEMPERATURE),
        )

    async def read(self, case_text: str) -> Reading:
        start = time.monotonic()
        for attempt in range(TRANSIENT_RETRIES + 1):
            try:
                result = await self._agent.run(f"Cas :\n{case_text}")
                break
            except TRANSIENT_ERRORS as exc:
                if attempt == TRANSIENT_RETRIES:
                    elapsed = time.monotonic() - start
                    return Reading(None, {}, elapsed, f"{type(exc).__name__}: {exc}")
                await asyncio.sleep(self._backoff_s * 2**attempt)
            except Exception as exc:  # noqa: BLE001 - une lecture ratée est notée, pas levée
                return Reading(None, {}, time.monotonic() - start, f"{type(exc).__name__}: {exc}")
        usage = result.usage
        facts = {k: _plain(v) for k, v in result.output.model_dump().items()}
        return Reading(
            facts,
            {"input_tokens": usage.input_tokens, "output_tokens": usage.output_tokens},
            time.monotonic() - start,
            None,
        )
