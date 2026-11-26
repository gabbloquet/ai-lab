"""Client minimal de l'API Decisions d'OpenRouter (alpha) : `POST /api/alpha/decisions`.

Aucun SDK ne couvre cette API : le client tient en un appel httpx. Doc consultée le 2026-11-19 :
https://openrouter.ai/docs/guides/features/decisions. La clé (`OPENROUTER_API_KEY`) passe en
en-tête Bearer et n'apparaît jamais dans un message d'erreur.
"""

from __future__ import annotations

from dataclasses import dataclass

import httpx

BASE_URL = "https://openrouter.ai"
ENDPOINT = "/api/alpha/decisions"
TIMEOUT_S = 60.0


class DecisionsError(Exception):
    """Réponse HTTP en erreur : le statut et le corps, sans la clé."""

    def __init__(self, status: int, body: str) -> None:
        super().__init__(f"HTTP {status} : {body[:500]}")
        self.status = status


class DecisionsRateLimited(DecisionsError):
    """HTTP 429 : quota dépassé, à relancer après `retry_after_s` secondes."""

    def __init__(self, body: str, retry_after_s: float | None) -> None:
        super().__init__(429, body)
        self.retry_after_s = retry_after_s


@dataclass(frozen=True)
class DecisionResult:
    model: str
    answers: dict
    usage: dict
    cost_usd: float | None


class DecisionsClient:
    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = BASE_URL,
        transport: httpx.BaseTransport | None = None,
        timeout_s: float = TIMEOUT_S,
    ) -> None:
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY manquante")
        self._http = httpx.Client(
            base_url=base_url,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=timeout_s,
            transport=transport,
        )

    def decide(self, model: str, state: str, questions: dict[str, dict]) -> DecisionResult:
        response = self._http.post(
            ENDPOINT, json={"model": model, "state": state, "questions": questions}
        )
        if response.status_code == 429:
            retry_after = response.headers.get("retry-after")
            raise DecisionsRateLimited(response.text, float(retry_after) if retry_after else None)
        if response.status_code >= 400:
            raise DecisionsError(response.status_code, response.text)
        data = response.json()
        usage = data.get("usage") or {}
        cost = usage.get("cost")
        return DecisionResult(
            model=data.get("model", model),
            answers=data.get("answers") or {},
            usage=usage,
            cost_usd=None if cost is None else float(cost),
        )

    def close(self) -> None:
        self._http.close()
