"""Shared fixtures for governance-layer tests."""

from __future__ import annotations

from typing import Callable

import pytest

from sovereign_os.governance import (
    DeltaReport,
    GovernanceEngine,
    IntentDeclaration,
    IntentStore,
)

#: A well-formed intent targeting STATUS:TASK-1.
TASK_INTENT = "I: AGENT->SET(STATUS:TASK-1, VAL:STATE{COMPLETE})@TECHNICAL!2#PIPELINE"

#: A delta that coherently satisfies TASK_INTENT (with evidence).
TASK_DELTA_PASS = "D: CI: SET(STATUS:TASK-1, VAL:STATE{COMPLETE})?EVID:REF{PR-42}"

#: A delta on the same object that mismatches the intent value.
TASK_DELTA_FAIL = "D: CI: SET(STATUS:TASK-1, VAL:STATE{IN_REVIEW})?EVID:REF{PR-42}"


@pytest.fixture
def engine() -> GovernanceEngine:
    """A fresh governance engine with default ODR parameters."""
    return GovernanceEngine()


@pytest.fixture
def store() -> IntentStore:
    """A fresh intent store with no expiry callback."""
    return IntentStore()


@pytest.fixture
def make_declaration() -> Callable[..., IntentDeclaration]:
    """Build an IntentDeclaration for a given intent string."""

    def _make(intent_str: str = TASK_INTENT, **kwargs) -> IntentDeclaration:
        return IntentDeclaration.create(intent_str, **kwargs)

    return _make


@pytest.fixture
def make_report() -> Callable[..., DeltaReport]:
    """Build a DeltaReport for a given delta string."""

    def _make(delta_str: str = TASK_DELTA_PASS, **kwargs) -> DeltaReport:
        kwargs.setdefault("source_system", "TEST")
        return DeltaReport.create(delta_str, **kwargs)

    return _make
