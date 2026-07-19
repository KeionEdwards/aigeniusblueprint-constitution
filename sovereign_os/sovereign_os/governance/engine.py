"""GovernanceEngine: top-level orchestrator of the governance layer."""

from __future__ import annotations

import copy
from datetime import datetime
from typing import Any

from ..models import RC_ODR_BREACH, Context, Output
from .arbiter import Arbiter
from .context_manager import ContextManager, TrackedContext
from .delta_ingestion import DeltaIngestion
from .event_bus import EventBus
from .intent_store import IntentStore
from .models import (
    DeltaReport,
    GovernanceState,
    IntentDeclaration,
    Verdict,
    generate_id,
    utc_now,
)


class GovernanceEngine:
    """Main entry point for the governance layer.

    Usage::

        engine = GovernanceEngine()
        engine.declare_intent(IntentDeclaration.create("I: AGENT->SET(...)"))
        verdicts = engine.submit_delta(DeltaReport.create("D: WORLD: SET(...)"))
        state = engine.snapshot()
        # ... later ...
        engine = GovernanceEngine.from_snapshot(state)
    """

    def __init__(self, odr_window_size: int = 5, odr_min_hits: int = 1) -> None:
        """Create an engine with fresh subsystems and default ODR parameters."""
        self._odr_window_size = odr_window_size
        self._odr_min_hits = odr_min_hits
        self._bus = EventBus()
        self._store = IntentStore(on_expire=self._on_intent_expired)
        self._context_manager = ContextManager()
        self._arbiter = Arbiter(self._context_manager)
        self._ingestion = DeltaIngestion(self._store)
        self._contexts: dict[str, Context] = {}
        self._audit_log: list[Verdict] = []
        self._created_at: datetime = utc_now()

    def _on_intent_expired(self, declaration: IntentDeclaration) -> None:
        """Publish ``intent.expired`` when the store sweeps a TTL-elapsed intent."""
        self._bus.publish("intent.expired", declaration)

    @property
    def event_bus(self) -> EventBus:
        """The engine's event bus, exposed for external subscription."""
        return self._bus

    def _new_context(self, intent_id: str) -> TrackedContext:
        """Create a fresh tracked context for an intent."""
        return TrackedContext(
            odr_window_size=self._odr_window_size,
            odr_min_hits=self._odr_min_hits,
            record_id=intent_id,
        )

    def declare_intent(self, declaration: IntentDeclaration) -> IntentDeclaration:
        """Register an intent, create its context, publish ``intent.declared``."""
        self._store.declare(declaration)
        self._contexts[declaration.intent_id] = self._new_context(declaration.intent_id)
        self._bus.publish("intent.declared", declaration)
        return declaration

    def withdraw_intent(self, intent_id: str) -> IntentDeclaration:
        """Withdraw an intent and publish ``intent.withdrawn``."""
        declaration = self._store.withdraw(intent_id)
        self._bus.publish("intent.withdrawn", declaration)
        return declaration

    def _publish_verdict_events(self, verdict: Verdict) -> None:
        """Translate a verdict into the appropriate event bus publications."""
        if verdict.output is Output.REDESIGN_REQUIRED:
            self._bus.publish("verdict.redesign", verdict)
        elif verdict.output is Output.ROLLBACK:
            self._bus.publish("verdict.rollback", verdict)
        elif verdict.output is Output.PAUSED:
            self._bus.publish("verdict.pause", verdict)
            if RC_ODR_BREACH in verdict.audit_result.reasons:
                self._bus.publish("odr.breach", verdict)
        elif verdict.audit_result.passed:
            self._bus.publish("verdict.pass", verdict)
        else:
            self._bus.publish("verdict.fail", verdict)

    def submit_delta(self, report: DeltaReport) -> list[Verdict]:
        """Run the main pipeline for one delta report.

        Receive/validate, route to matching intents, evaluate each via the
        arbiter, publish events, mark fulfilled intents, and return all
        verdicts (empty list for an unmatched delta).
        """
        pairs = self._ingestion.receive_and_route(report)
        verdicts: list[Verdict] = []
        for declaration, routed_report in pairs:
            ctx = self._contexts.setdefault(
                declaration.intent_id, self._new_context(declaration.intent_id)
            )
            verdict = self._arbiter.evaluate(declaration, routed_report, ctx)
            self._audit_log.append(verdict)
            self._publish_verdict_events(verdict)
            if verdict.output is Output.ACTIVE and verdict.audit_result.passed:
                self._store.mark_fulfilled(declaration.intent_id)
                self._bus.publish("intent.fulfilled", declaration)
            verdicts.append(verdict)
        return verdicts

    def get_intent_status(self, intent_id: str) -> dict[str, Any]:
        """Return the declaration, context snapshot, and recent verdicts."""
        declaration = self._store.get(intent_id)
        ctx = self._contexts.setdefault(intent_id, self._new_context(intent_id))
        recent = [v for v in self._audit_log if v.intent_id == intent_id][-5:]
        return {
            "declaration": declaration,
            "context": self._context_manager.serialize(ctx),
            "recent_verdicts": recent,
        }

    def simulate(self, intent_id: str, delta_str: str) -> Verdict:
        """What-if analysis: evaluate a delta without mutating engine state.

        Runs the arbiter against a forked context; nothing is written to the
        audit log, no events fire, and the intent's real context is untouched.
        """
        declaration = self._store.get(intent_id)
        ctx = self._contexts.setdefault(intent_id, self._new_context(intent_id))
        fork = self._context_manager.fork(ctx, f"sim-{generate_id()}")
        report = DeltaReport.create(delta_str, source_system="SIMULATION")
        self._ingestion.receive(report)
        return self._arbiter.evaluate(declaration, report, fork)

    def snapshot(self) -> GovernanceState:
        """Serialize the entire engine state for persistence."""
        return GovernanceState(
            intents=copy.deepcopy(self._store.all()),
            contexts={
                intent_id: self._context_manager.serialize(ctx)
                for intent_id, ctx in self._contexts.items()
            },
            audit_log=copy.deepcopy(self._audit_log),
            created_at=self._created_at,
            last_updated=utc_now(),
        )

    @classmethod
    def from_snapshot(cls, state: GovernanceState) -> GovernanceEngine:
        """Reconstruct an engine from a serialized snapshot."""
        engine = cls()
        for declaration in state.intents.values():
            engine._store.declare(copy.deepcopy(declaration))
        engine._contexts = {
            intent_id: engine._context_manager.restore(data)
            for intent_id, data in state.contexts.items()
        }
        engine._audit_log = copy.deepcopy(state.audit_log)
        engine._created_at = state.created_at
        return engine
