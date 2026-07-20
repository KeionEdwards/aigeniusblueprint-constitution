"""Unit tests for DeltaIngestion."""

from __future__ import annotations

import pytest

from sovereign_os.governance import (
    DeltaIngestion,
    GovernanceError,
    IntentNotFoundError,
    IntentStore,
)

from .conftest import TASK_DELTA_PASS


@pytest.fixture
def ingestion(store: IntentStore) -> DeltaIngestion:
    return DeltaIngestion(store)


def test_receive_valid_delta(ingestion: DeltaIngestion, make_report) -> None:
    report = make_report(TASK_DELTA_PASS)
    assert ingestion.receive(report) is report


def test_receive_malformed_delta_raises(ingestion: DeltaIngestion, make_report) -> None:
    with pytest.raises(GovernanceError, match="malformed delta"):
        ingestion.receive(make_report("this is not a delta"))


def test_route_explicit_targets(
    store: IntentStore, ingestion: DeltaIngestion, make_declaration, make_report
) -> None:
    one = store.declare(make_declaration("I: A->SET(STATUS:ONE-1, VAL:ENUM{OK})"))
    two = store.declare(make_declaration("I: A->SET(STATUS:TWO-1, VAL:ENUM{OK})"))
    report = make_report(target_intent_ids=[one.intent_id, two.intent_id])
    routed = ingestion.route(report)
    assert [declaration for declaration, _ in routed] == [one, two]


def test_route_explicit_unknown_target_raises(
    ingestion: DeltaIngestion, make_report
) -> None:
    with pytest.raises(IntentNotFoundError):
        ingestion.route(make_report(target_intent_ids=["ghost"]))


def test_route_auto_match_by_object(
    store: IntentStore, ingestion: DeltaIngestion, make_declaration, make_report
) -> None:
    match = store.declare(make_declaration("I: A->SET(STATUS:TASK-1, VAL:STATE{COMPLETE})"))
    store.declare(make_declaration("I: A->SET(STATUS:OTHER-1, VAL:ENUM{OK})"))
    routed = ingestion.receive_and_route(make_report(TASK_DELTA_PASS))
    assert [declaration for declaration, _ in routed] == [match]


def test_route_no_matches_returns_empty(
    ingestion: DeltaIngestion, make_report
) -> None:
    assert ingestion.route(make_report("D: SRC: SET(STATUS:GHOST-1, VAL:ENUM{OK})")) == []


def test_route_deduplicates_multi_event_matches(
    store: IntentStore, ingestion: DeltaIngestion, make_declaration, make_report
) -> None:
    declaration = store.declare(make_declaration("I: A->SET(STATUS:TASK-1, VAL:STATE{COMPLETE})"))
    report = make_report(
        "D: SRC: SET(STATUS:TASK-1, VAL:STATE{IN_REVIEW})?EVID:REF{A}; "
        "SET(STATUS:TASK-1, VAL:STATE{COMPLETE})?EVID:REF{B}"
    )
    routed = ingestion.route(report)
    assert [d for d, _ in routed] == [declaration]
