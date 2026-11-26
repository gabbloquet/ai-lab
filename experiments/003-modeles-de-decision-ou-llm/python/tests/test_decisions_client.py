import json

import httpx
import pytest

from exp003_decision.decisions_client import (
    DecisionsClient,
    DecisionsError,
    DecisionsRateLimited,
)

RESPONSE = {
    "id": "gen-dec-1",
    "model": "typesafe/jev-1.14",
    "provider": "TypeSafe",
    "answers": {"perishable": {"type": "noul", "noul": 0.9, "confidence": 0.9}},
    "usage": {"input_tokens": 128, "output_tokens": 0, "cost": 0.0000384},
}


def client_with(handler) -> DecisionsClient:
    return DecisionsClient("test-key-123", transport=httpx.MockTransport(handler))


def test_posts_state_and_questions_with_bearer_auth() -> None:
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["auth"] = request.headers["authorization"]
        seen["body"] = json.loads(request.content)
        return httpx.Response(200, json=RESPONSE)

    result = client_with(handler).decide(
        "typesafe/jev-1.14", "Le cas.", {"perishable": {"type": "noul"}}
    )

    assert seen["url"] == "https://openrouter.ai/api/alpha/decisions"
    assert seen["auth"] == "Bearer test-key-123"
    assert seen["body"] == {
        "model": "typesafe/jev-1.14",
        "state": "Le cas.",
        "questions": {"perishable": {"type": "noul"}},
    }
    assert result.answers == RESPONSE["answers"]
    assert result.model == "typesafe/jev-1.14"
    assert result.cost_usd == pytest.approx(0.0000384)
    assert result.usage == RESPONSE["usage"]


def test_rate_limit_carries_retry_after() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, headers={"retry-after": "12"}, json={"error": "slow down"})

    with pytest.raises(DecisionsRateLimited) as caught:
        client_with(handler).decide("m", "s", {})
    assert caught.value.retry_after_s == 12.0


def test_http_error_keeps_status_and_body_but_never_the_key() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(400, json={"error": {"message": "question key invalid"}})

    with pytest.raises(DecisionsError) as caught:
        client_with(handler).decide("m", "s", {})
    assert caught.value.status == 400
    assert "question key invalid" in str(caught.value)
    assert "test-key-123" not in str(caught.value)


def test_free_model_reports_zero_cost_as_is() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={**RESPONSE, "usage": {"input_tokens": 10, "cost": 0}})

    assert client_with(handler).decide("m", "s", {}).cost_usd == 0.0


def test_missing_key_is_refused_at_construction() -> None:
    with pytest.raises(ValueError):
        DecisionsClient("")
