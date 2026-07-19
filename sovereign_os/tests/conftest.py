"""Shared fixtures: default context factory and intent/delta string builders."""

from __future__ import annotations

from typing import Callable, Protocol, Sequence

import pytest

from sovereign_os import Context


class IntentBuilder(Protocol):
    def __call__(
        self,
        predicate: str = ...,
        obj: str = ...,
        value_type: str = ...,
        value: str = ...,
        actor: str = ...,
        layer: str | None = ...,
        priority: int | None = ...,
        tags: Sequence[str] | None = ...,
    ) -> str: ...


@pytest.fixture
def ctx() -> Context:
    """A fresh default context (window 5, min hits 1, ACTIVE)."""
    return Context.create_default()


@pytest.fixture
def make_intent() -> IntentBuilder:
    """Build a well-formed intent string from keyword parts."""

    def _make(
        predicate: str = "SET",
        obj: str = "STATUS:CASE-1",
        value_type: str = "ENUM",
        value: str = "APPROVED",
        actor: str = "OPERATOR",
        layer: str | None = None,
        priority: int | None = None,
        tags: Sequence[str] | None = None,
    ) -> str:
        text = f"I: {actor}->{predicate}({obj}, VAL:{value_type}{{{value}}})"
        if layer is not None:
            text += f"@{layer}"
        if priority is not None:
            text += f"!{priority}"
        if tags:
            text += "#" + ",".join(tags)
        return text

    return _make


@pytest.fixture
def make_event() -> Callable[..., str]:
    """Build a single delta-event string from keyword parts."""

    def _make(
        predicate: str = "SET",
        obj: str = "STATUS:CASE-1",
        value_type: str = "ENUM",
        value: str = "APPROVED",
        evidence: Sequence[tuple[str, str]] = (),
    ) -> str:
        text = f"{predicate}({obj}, VAL:{value_type}{{{value}}})"
        for kind, ref in evidence:
            text += f"?EVID:{kind}{{{ref}}}"
        return text

    return _make


@pytest.fixture
def make_delta() -> Callable[..., str]:
    """Assemble a delta string from pre-built event strings."""

    def _make(*events: str, source: str = "REGISTRY") -> str:
        return f"D: {source}: " + "; ".join(events)

    return _make
