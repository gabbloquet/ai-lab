"""Métrique DeepEval personnalisée pour la spec withdrawal-decision v1.

Une enveloppe fine autour du cœur de notation (withdrawal_decision.py), comme `RagQaV2Metric`. Le
LLMTestCase porte dans `metadata` :
- `item` : la ligne du golden set ;
- `execution` : l'exécution observée, sous la forme canonique du § 3.2 de la spec.
"""

from __future__ import annotations

from deepeval.metrics import BaseMetric
from deepeval.test_case import LLMTestCase

from ailab_evals.withdrawal_decision import score_execution


class WithdrawalDecisionMetric(BaseMetric):
    """Score 1.0 si `correct` (§ 4), 0.0 sinon ; toutes les métriques dans `score_breakdown`."""

    def __init__(self) -> None:
        self.threshold = 1.0
        self.async_mode = False
        self.include_reason = True

    def measure(self, test_case: LLMTestCase, *args, **kwargs) -> float:
        metadata = test_case.metadata or {}
        execution = metadata["execution"]
        self.score_breakdown = score_execution(metadata["item"], execution)
        correct = self.score_breakdown["correct"]
        self.score = 1.0 if correct else 0.0
        self.success = correct
        detail = ", ".join(f"{k}={v}" for k, v in self.score_breakdown.items() if v is not None)
        error = execution["error"]
        self.reason = f"Erreur d'exécution : {error}. {detail}" if error else detail
        return self.score

    async def a_measure(self, test_case: LLMTestCase, *args, **kwargs) -> float:
        return self.measure(test_case)

    def is_successful(self) -> bool:
        return bool(self.success)

    @property
    def __name__(self) -> str:
        return "Rétractation (spec withdrawal-decision v1)"
