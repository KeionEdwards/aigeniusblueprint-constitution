"""Role-contamination detection.

A delta is contaminated when the doer bleeds planner/narrator behaviour into
the report: commentary objects (``COMMENTARY:*``, ``NARRATIVE:*``) or free-text
result values (``VAL:TEXT{...}``, ``VAL:NARRATIVE{...}``). Contaminated deltas
cannot be audited and force a redesign.
"""

from __future__ import annotations

from .models import DeltaEvent, DeltaRecord

#: Object namespaces that mark an event as commentary rather than fact.
CONTAMINATED_NAMESPACES: frozenset[str] = frozenset({"COMMENTARY", "NARRATIVE"})

#: Value types that mark an event as free-form narrative text.
CONTAMINATED_VALUE_TYPES: frozenset[str] = frozenset({"TEXT", "NARRATIVE"})


def event_is_contaminated(event: DeltaEvent) -> bool:
    """Return True if a single event carries commentary or narrative content."""
    namespace = event.obj.split(":", 1)[0].strip().upper()
    if namespace in CONTAMINATED_NAMESPACES:
        return True
    return event.value_type.strip().upper() in CONTAMINATED_VALUE_TYPES


def detect_contamination(delta: DeltaRecord) -> bool:
    """Return True if any event in ``delta`` is contaminated."""
    return any(event_is_contaminated(event) for event in delta.events)
