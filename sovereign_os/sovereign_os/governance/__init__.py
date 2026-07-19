"""Sovereign OS governance layer.

The interface through which AI agents, automation pipelines, and human
operators use Sovereign OS as a real-time audit and control system::

    from sovereign_os.governance import GovernanceEngine, IntentDeclaration, DeltaReport

    engine = GovernanceEngine()
    intent = engine.declare_intent(IntentDeclaration.create("I: AGENT->SET(...)"))
    verdicts = engine.submit_delta(DeltaReport.create("D: WORLD: SET(...)"))
"""

from __future__ import annotations

from .arbiter import Arbiter
from .context_manager import ContextManager, TrackedContext
from .delta_ingestion import DeltaIngestion
from .engine import GovernanceEngine
from .errors import ContextRestoreError, GovernanceError, IntentNotFoundError
from .event_bus import KNOWN_EVENT_TYPES, EventBus
from .intent_store import IntentStore
from .models import (
    STATUS_ACTIVE,
    STATUS_EXPIRED,
    STATUS_FULFILLED,
    STATUS_WITHDRAWN,
    DeltaReport,
    GovernanceState,
    IntentDeclaration,
    Verdict,
    generate_id,
    utc_now,
)

__all__ = [
    "GovernanceEngine",
    "IntentStore",
    "Arbiter",
    "ContextManager",
    "TrackedContext",
    "DeltaIngestion",
    "EventBus",
    "KNOWN_EVENT_TYPES",
    "IntentDeclaration",
    "DeltaReport",
    "Verdict",
    "GovernanceState",
    "STATUS_ACTIVE",
    "STATUS_FULFILLED",
    "STATUS_EXPIRED",
    "STATUS_WITHDRAWN",
    "generate_id",
    "utc_now",
    "GovernanceError",
    "IntentNotFoundError",
    "ContextRestoreError",
]
