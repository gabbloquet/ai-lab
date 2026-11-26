import json
from pathlib import Path

from deepeval.test_case import LLMTestCase

from ailab_evals.withdrawal_decision_metric import WithdrawalDecisionMetric

SPEC_DIR = Path(__file__).resolve().parents[2] / "spec" / "withdrawal-decision" / "v1"


def _vector(vector_id: str) -> dict:
    for line in (SPEC_DIR / "conformance.jsonl").read_text(encoding="utf-8").splitlines():
        vector = json.loads(line)
        if vector["id"] == vector_id:
            return vector
    raise LookupError(vector_id)


def _case(vector: dict) -> LLMTestCase:
    return LLMTestCase(
        input="cas",
        actual_output="",
        metadata={"item": vector["item"], "execution": vector["execution"]},
    )


def test_correct_reading_scores_one() -> None:
    metric = WithdrawalDecisionMetric()

    assert metric.measure(_case(_vector("cv-001"))) == 1.0
    assert metric.is_successful()


def test_error_scores_zero_and_says_why() -> None:
    metric = WithdrawalDecisionMetric()

    assert metric.measure(_case(_vector("cv-006"))) == 0.0
    assert not metric.is_successful()
    assert metric.reason.startswith("Erreur d'exécution : délai dépassé")
