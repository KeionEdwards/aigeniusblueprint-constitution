"""Unit tests for predicate equivalence and unification."""

from __future__ import annotations

from sovereign_os import (
    DeltaEvent,
    IntentRecord,
    event_satisfies_intent,
    predicate_equivalents,
)


def _intent(
    predicate: str = "SET",
    obj: str = "STATUS:CASE-1",
    value_type: str = "ENUM",
    value: str = "APPROVED",
) -> IntentRecord:
    return IntentRecord(
        actor="OPERATOR", predicate=predicate, obj=obj, value_type=value_type, value=value
    )


def _event(
    predicate: str = "SET",
    obj: str = "STATUS:CASE-1",
    value_type: str = "ENUM",
    value: str = "APPROVED",
) -> DeltaEvent:
    return DeltaEvent(predicate=predicate, obj=obj, value_type=value_type, value=value)


def test_equivalents_table() -> None:
    assert predicate_equivalents("GAIN") == {"GAIN", "SET"}
    assert predicate_equivalents("LOSE") == {"LOSE", "SET"}
    assert predicate_equivalents("SET") == {"SET"}
    assert predicate_equivalents("VERIFY") == {"VERIFY"}


def test_exact_predicate_match() -> None:
    assert event_satisfies_intent(_intent("SET"), _event("SET")) is True


def test_gain_satisfied_by_set() -> None:
    intent = _intent("GAIN", obj="PERMISSION:ACCESS_X", value_type="BOOL", value="TRUE")
    event = _event("SET", obj="PERMISSION:ACCESS_X", value_type="BOOL", value="TRUE")
    assert event_satisfies_intent(intent, event) is True


def test_lose_satisfied_by_set() -> None:
    intent = _intent("LOSE", obj="FLAG:X", value_type="ENUM", value="GONE")
    event = _event("SET", obj="FLAG:X", value_type="ENUM", value="GONE")
    assert event_satisfies_intent(intent, event) is True


def test_lose_constraint_true_satisfied_by_set_constraint_false() -> None:
    intent = _intent("LOSE", obj="CONSTRAINT:CURFEW", value_type="BOOL", value="TRUE")
    event = _event("SET", obj="CONSTRAINT:CURFEW", value_type="BOOL", value="FALSE")
    assert event_satisfies_intent(intent, event) is True


def test_lose_constraint_inversion_requires_constraint_namespace() -> None:
    intent = _intent("LOSE", obj="FLAG:CURFEW", value_type="BOOL", value="TRUE")
    event = _event("SET", obj="FLAG:CURFEW", value_type="BOOL", value="FALSE")
    assert event_satisfies_intent(intent, event) is False


def test_set_not_satisfied_by_gain() -> None:
    assert event_satisfies_intent(_intent("SET"), _event("GAIN")) is False


def test_object_mismatch_fails() -> None:
    intent = _intent("SET", obj="STATUS:CASE-1")
    event = _event("SET", obj="STATUS:CASE-2")
    assert event_satisfies_intent(intent, event) is False


def test_value_mismatch_fails() -> None:
    intent = _intent("SET", value="APPROVED")
    event = _event("SET", value="REJECTED")
    assert event_satisfies_intent(intent, event) is False


def test_value_type_mismatch_fails() -> None:
    intent = _intent("SET", value_type="ENUM", value="TRUE")
    event = _event("SET", value_type="BOOL", value="TRUE")
    assert event_satisfies_intent(intent, event) is False


def test_comparison_is_case_insensitive() -> None:
    intent = _intent("set", obj="status:case-1", value="approved")
    event = _event("SET", obj="STATUS:CASE-1", value="APPROVED")
    assert event_satisfies_intent(intent, event) is True
