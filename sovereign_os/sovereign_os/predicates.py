"""Predicate equivalence and intent/event unification rules.

Equivalence rules:

* ``GAIN`` can be satisfied by ``GAIN`` or ``SET``
* ``LOSE`` can be satisfied by ``LOSE`` or ``SET``
* Special case: ``LOSE(CONSTRAINT:X, VAL:BOOL{TRUE})`` is satisfied by
  ``SET(CONSTRAINT:X, VAL:BOOL{FALSE})`` (removing a constraint == setting it
  to false).
"""

from __future__ import annotations

from .models import DeltaEvent, IntentRecord

_EQUIVALENTS: dict[str, frozenset[str]] = {
    "GAIN": frozenset({"GAIN", "SET"}),
    "LOSE": frozenset({"LOSE", "SET"}),
}


def _norm(text: str) -> str:
    """Normalise a token for comparison (strip + upper-case)."""
    return text.strip().upper()


def predicate_equivalents(predicate: str) -> frozenset[str]:
    """Return the set of delta predicates that can satisfy an intent predicate."""
    normalised = _norm(predicate)
    return _EQUIVALENTS.get(normalised, frozenset({normalised}))


def value_equivalence(intent: IntentRecord, event: DeltaEvent) -> bool:
    """Return True if the event's value satisfies the intent's value.

    Comparison is case-insensitive on both type and value. The special
    ``LOSE(CONSTRAINT:X, TRUE)`` / ``SET(CONSTRAINT:X, FALSE)`` inversion is
    honoured here.
    """
    if (
        _norm(intent.predicate) == "LOSE"
        and _norm(event.predicate) == "SET"
        and _norm(intent.obj).startswith("CONSTRAINT:")
        and _norm(intent.value_type) == "BOOL"
        and _norm(event.value_type) == "BOOL"
        and _norm(intent.value) == "TRUE"
        and _norm(event.value) == "FALSE"
    ):
        return True
    return (
        _norm(intent.value_type) == _norm(event.value_type)
        and _norm(intent.value) == _norm(event.value)
    )


def event_satisfies_intent(intent: IntentRecord, event: DeltaEvent) -> bool:
    """Return True if ``event`` unifies with ``intent``.

    Requires an equivalent predicate, an exact (case-insensitive) object match,
    and value equivalence. Evidence is checked separately by
    :mod:`sovereign_os.evidence`.
    """
    if _norm(event.predicate) not in predicate_equivalents(intent.predicate):
        return False
    if _norm(event.obj) != _norm(intent.obj):
        return False
    return value_equivalence(intent, event)
