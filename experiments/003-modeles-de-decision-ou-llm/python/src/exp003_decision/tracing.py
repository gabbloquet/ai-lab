"""Traces et scores des exécutions de la 003 dans Langfuse (auto-hébergé). Les fichiers JSONL
restent la source de vérité : Langfuse sert à explorer un run, pas à le noter."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager, contextmanager
from typing import Any

type Observe = Callable[[dict[str, Any], dict[str, Any]], None]

BOOLEAN_SCORES = ("correct", "valid")
NUMERIC_SCORES = ("facts_accuracy", "missing_facts", "facts_correct")
OUTPUT_KEYS = ("facts", "outcome", "error")


class NoTracing:
    @contextmanager
    def execution(self, *, item: dict[str, Any], variant: str, repeat: int) -> Iterator[Observe]:
        yield lambda execution, score: None

    def flush(self) -> None:
        pass


class LangfuseTracing:
    """Une trace par exécution, regroupées par run (session), avec les scores de la spec § 4."""

    def __init__(
        self,
        client: Any,
        *,
        run_id: str,
        split: str,
        propagate: Callable[..., AbstractContextManager[Any]] | None = None,
        instrument: bool = True,
    ) -> None:
        if propagate is None:
            from langfuse import propagate_attributes

            propagate = propagate_attributes
        if instrument:
            from pydantic_ai import Agent

            # Les requêtes du bras LLM passent par OpenTelemetry, que le client Langfuse exporte.
            Agent.instrument_all()
        self._client, self._propagate = client, propagate
        self._run_id, self._split = run_id, split

    @contextmanager
    def execution(self, *, item: dict[str, Any], variant: str, repeat: int) -> Iterator[Observe]:
        name = f"{item['id']} {variant} #{repeat}"
        with (
            self._propagate(
                session_id=self._run_id,
                trace_name=name,
                tags=[self._split, variant, item.get("family", "")],
                metadata={
                    "item_id": item["id"],
                    "variant": variant,
                    "repeat": str(repeat),
                    "split": self._split,
                },
            ),
            self._client.start_as_current_observation(
                name=name, as_type="agent", input=item["case_text"]
            ) as span,
        ):
            trace_id = self._client.get_current_trace_id()

            def observe(execution: dict[str, Any], score: dict[str, Any]) -> None:
                span.update(output={key: execution.get(key) for key in OUTPUT_KEYS})
                if trace_id is None:
                    return
                for name in BOOLEAN_SCORES:
                    self._client.create_score(
                        name=name, value=float(score[name]), trace_id=trace_id, data_type="BOOLEAN"
                    )
                for name in NUMERIC_SCORES:
                    if score[name] is not None:
                        self._client.create_score(
                            name=name,
                            value=float(score[name]),
                            trace_id=trace_id,
                            data_type="NUMERIC",
                        )

            yield observe

    def flush(self) -> None:
        self._client.flush()
