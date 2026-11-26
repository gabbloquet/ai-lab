"""Barème daté des LLM de la 003, pour le coût d'une exécution du bras LLM.

Dollars par million de tokens (entrée, sortie), relevés le 2026-11-26 sur
https://docs.mistral.ai/inference/pricing (palier Standard) : « Mistral Small 4 »
(mistral-small-4-0-26-03), « Mistral Large 4 » (mistral-large-4-0), « Ministral 3 (14B) »
(ministral-3-14b-25-12). Chaque prix vaut à partir de sa date. Le coût d'un modèle de décision,
lui, vient de `usage.cost` d'OpenRouter.
"""

from __future__ import annotations

PRICES: dict[str, list[tuple[str, float, float]]] = {
    "mistral-small-2603": [("2026-03-16", 0.15, 0.60)],
    "mistral-large-4-0": [("2026-11-05", 0.70, 2.10)],
    "ministral-14b-2512": [("2025-12-01", 0.20, 0.20)],
}
PRICE_SOURCES = {"checked": "2026-11-26", "mistral": "https://docs.mistral.ai/inference/pricing"}


def cost_usd(model: str, usage: dict, *, day: str) -> float | None:
    """Tokens × barème en vigueur le jour du run ; None sans barème ou sans tokens."""
    prices = [p for p in PRICES.get(model, []) if p[0] <= day]
    tokens_in, tokens_out = usage.get("input_tokens"), usage.get("output_tokens")
    if not prices or tokens_in is None or tokens_out is None:
        return None
    _, price_in, price_out = prices[-1]
    return (tokens_in * price_in + tokens_out * price_out) / 1_000_000
