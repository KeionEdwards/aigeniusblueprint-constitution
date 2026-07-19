"""Core domain models for Sovereign OS.

Contains the enums (:class:`Layer`, :class:`State`, :class:`Output`), the
dataclasses that represent parsed intents/deltas and audit results, the
mutable :class:`Context` carried across CAL evaluations, and the canonical
reason-code constants.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

# ---------------------------------------------------------------------------
# Reason codes
# ---------------------------------------------------------------------------

#: Delta satisfies intent. The typo is intentional for backward compatibility
#: with existing logs; use :data:`RC_COHERENT_PASS` in new code.
RC_COERENT_PASS = "RC_COERENT_PASS"
#: Forward-facing alias of :data:`RC_COERENT_PASS`.
RC_COHERENT_PASS = RC_COERENT_PASS
#: Delta contains commentary/narrative (role bleed between planner and doer).
RC_ROLE_CONTAMINATION = "RC_ROLE_CONTAMINATION"
#: FC-1 layer-collapse flag is active on the context.
RC_FC1_LAYER_COLLAPSE = "RC_FC1_LAYER_COLLAPSE"
#: The ODR rolling window breached its minimum pass threshold.
RC_ODR_BREACH = "RC_ODR_BREACH"
#: Delta does not satisfy the intent.
RC_DELTA_MISMATCH = "RC_DELTA_MISMATCH"
#: The delta carried no events at all.
RC_NO_DELTA = "RC_NO_DELTA"
#: A satisfying event was found but lacked the required evidence.
RC_UNVERIFIABLE_SUCCESS_SIGNAL = "RC_UNVERIFIABLE_SUCCESS_SIGNAL"

#: Priority assigned to an intent when the ``!PRIORITY`` segment is omitted.
DEFAULT_PRIORITY = 3

# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------


class Layer(str, Enum):
    """Operational layer an intent is scoped to (``@LAYER`` segment)."""

    ADMIN = "ADMIN"
    LEGAL = "LEGAL"
    FINANCIAL = "FINANCIAL"
    SOCIAL = "SOCIAL"
    TECHNICAL = "TECHNICAL"
    PHYSICAL = "PHYSICAL"
    UNSPECIFIED = "UNSPECIFIED"


class State(str, Enum):
    """Persistent machine state carried on the :class:`Context`."""

    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"


class Output(str, Enum):
    """Decision emitted by a single CAL evaluation."""

    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ROLLBACK = "ROLLBACK"
    REDESIGN_REQUIRED = "REDESIGN_REQUIRED"


# ---------------------------------------------------------------------------
# Dataclasses
# ---------------------------------------------------------------------------


@dataclass
class EvidenceToken:
    """A single ``EVID:KIND{REF}`` token attached to a delta event."""

    kind: str
    ref: str


@dataclass
class IntentRecord:
    """A parsed intent: ``I: ACTOR->PRED(OBJ, VAL:TYPE{VALUE})@LAYER!PRIORITY#TAGS``."""

    actor: str
    predicate: str
    obj: str
    value_type: str
    value: str
    layer: Layer = Layer.UNSPECIFIED
    priority: int = DEFAULT_PRIORITY
    tags: list[str] = field(default_factory=list)


@dataclass
class DeltaEvent:
    """A single event inside a delta: ``PRED(OBJ, VAL:TYPE{VALUE})?EVID:...``."""

    predicate: str
    obj: str
    value_type: str
    value: str
    evidence: list[EvidenceToken] = field(default_factory=list)


@dataclass
class DeltaRecord:
    """A parsed delta: ``D: SOURCE: <event>; <event>; ...``."""

    source: str
    events: list[DeltaEvent] = field(default_factory=list)


@dataclass
class AuditResult:
    """Outcome of unifying one intent against one delta."""

    passed: bool
    reasons: list[str] = field(default_factory=list)


@dataclass
class Context:
    """Mutable evaluation context threaded through successive CAL decisions.

    ``audit_history`` is the ODR rolling window; it is trimmed to
    ``odr_window_size`` entries after every update. ``rollback_anchor`` records
    the last coherently-passed intent and is required for the rollback rule to
    fire (there is nothing to roll back to before the first pass).
    """

    state: State = State.ACTIVE
    fc1_flag: bool = False
    odr_window_size: int = 5
    odr_min_hits: int = 1
    audit_history: list[bool] = field(default_factory=list)
    rollback_anchor: str | None = None

    @classmethod
    def create_default(cls) -> Context:
        """Return a context with default settings (window 5, min hits 1)."""
        return cls()
