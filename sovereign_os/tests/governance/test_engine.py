"""Integration tests for GovernanceEngine."""

from __future__ import annotations

import pytest

from sovereign_os import Output, State
from sovereign_os.governance import (
    STATUS_FULFILLED,
    STATUS_WITHDRAWN,
    DeltaReport,
    GovernanceEngine,
    IntentDeclaration,
)

from .conftest import TASK_DELTA_FAIL, TASK_DELTA_PASS, TASK_INTENT


def _declare(engine: GovernanceEngine, intent_str: str = TASK_INTENT) -> IntentDeclaration:
    return engine.declare_intent(IntentDeclaration.create(intent_str))


def _report(delta_str: str, **kwargs) -> DeltaReport:
    kwargs.setdefault("source_system", "TEST")
    return DeltaReport.create(delta_str, **kwargs)


def test_full_pipeline_pass_fulfills_intent(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    verdicts = engine.submit_delta(_report(TASK_DELTA_PASS))
    assert len(verdicts) == 1
    verdict = verdicts[0]
    assert verdict.output is Output.ACTIVE
    assert verdict.audit_result.passed is True
    assert verdict.intent_id == declaration.intent_id
    assert declaration.status == STATUS_FULFILLED
    status = engine.get_intent_status(declaration.intent_id)
    assert status["context"]["audit_history"] == [{"passed": True}]
    assert status["recent_verdicts"] == [verdict]


def test_full_pipeline_mismatch_stays_active(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    verdicts = engine.submit_delta(_report(TASK_DELTA_FAIL))
    assert len(verdicts) == 1
    assert verdicts[0].output is Output.ACTIVE
    assert verdicts[0].audit_result.passed is False
    assert declaration.status != STATUS_FULFILLED


def test_unmatched_delta_returns_empty(engine: GovernanceEngine) -> None:
    _declare(engine)
    assert engine.submit_delta(_report("D: SRC: SET(STATUS:GHOST-1, VAL:ENUM{OK})")) == []


def test_odr_breach_scenario(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    breaches: list[object] = []
    engine.event_bus.subscribe("odr.breach", breaches.append)
    verdicts = [engine.submit_delta(_report(TASK_DELTA_FAIL))[0] for _ in range(5)]
    assert [v.output for v in verdicts[:4]] == [Output.ACTIVE] * 4
    final = verdicts[4]
    assert final.output is Output.PAUSED
    assert "RC_ODR_BREACH" in final.audit_result.reasons
    assert breaches == [final]
    status = engine.get_intent_status(declaration.intent_id)
    assert status["context"]["state"] == State.PAUSED.value


def test_simulate_does_not_mutate_state(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    before = engine.get_intent_status(declaration.intent_id)["context"]
    events: list[object] = []
    engine.event_bus.subscribe("verdict.pass", events.append)
    verdict = engine.simulate(declaration.intent_id, TASK_DELTA_PASS)
    assert verdict.output is Output.ACTIVE
    assert verdict.audit_result.passed is True
    after = engine.get_intent_status(declaration.intent_id)
    assert after["context"] == before
    assert after["recent_verdicts"] == []
    assert events == []  # no events fire for simulations
    assert declaration.status != STATUS_FULFILLED


def test_withdraw_publishes_event(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    withdrawn: list[object] = []
    engine.event_bus.subscribe("intent.withdrawn", withdrawn.append)
    engine.withdraw_intent(declaration.intent_id)
    assert declaration.status == STATUS_WITHDRAWN
    assert withdrawn == [declaration]
    # Withdrawn intents no longer auto-match deltas.
    assert engine.submit_delta(_report(TASK_DELTA_PASS)) == []


def test_snapshot_roundtrip_behaves_identically(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    for _ in range(4):
        engine.submit_delta(_report(TASK_DELTA_FAIL))

    snapshot = engine.snapshot()
    restored = GovernanceEngine.from_snapshot(snapshot)

    assert restored.get_intent_status(declaration.intent_id)["context"] == (
        engine.get_intent_status(declaration.intent_id)["context"]
    )
    # The fifth failure breaches the ODR window on both engines identically.
    original_verdict = engine.submit_delta(_report(TASK_DELTA_FAIL))[0]
    restored_verdict = restored.submit_delta(_report(TASK_DELTA_FAIL))[0]
    assert original_verdict.output is Output.PAUSED
    assert restored_verdict.output is Output.PAUSED
    assert original_verdict.audit_result.reasons == restored_verdict.audit_result.reasons


def test_snapshot_is_isolated_from_live_engine(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    snapshot = engine.snapshot()
    engine.submit_delta(_report(TASK_DELTA_FAIL))
    assert snapshot.contexts[declaration.intent_id]["audit_history"] == []
    assert snapshot.intents[declaration.intent_id].status == "ACTIVE"


def test_event_bus_fires_through_pipeline(engine: GovernanceEngine) -> None:
    fired: list[tuple[str, object]] = []
    for event_type in (
        "intent.declared",
        "verdict.pass",
        "verdict.fail",
        "intent.fulfilled",
    ):
        engine.event_bus.subscribe(
            event_type, lambda payload, et=event_type: fired.append((et, payload))
        )
    declaration = _declare(engine)
    engine.submit_delta(_report(TASK_DELTA_FAIL))
    engine.submit_delta(_report(TASK_DELTA_PASS))
    assert [event_type for event_type, _ in fired] == [
        "intent.declared",
        "verdict.fail",
        "verdict.pass",
        "intent.fulfilled",
    ]
    assert fired[0][1] is declaration
    assert fired[3][1] is declaration


def test_intent_expired_event_fires_through_engine(engine: GovernanceEngine) -> None:
    expired: list[object] = []
    engine.event_bus.subscribe("intent.expired", expired.append)
    declaration = engine.declare_intent(
        IntentDeclaration.create(TASK_INTENT, ttl_seconds=0)
    )
    # Routing sweeps the store, marking the intent expired and firing the event.
    assert engine.submit_delta(_report(TASK_DELTA_PASS)) == []
    assert expired == [declaration]


def test_redesign_event_fires_for_contaminated_delta(engine: GovernanceEngine) -> None:
    _declare(engine)
    redesigns: list[object] = []
    engine.event_bus.subscribe("verdict.redesign", redesigns.append)
    verdicts = engine.submit_delta(
        _report(
            "D: DOER: SET(STATUS:TASK-1, VAL:STATE{COMPLETE})?EVID:REF{X}; "
            "ACK(COMMENTARY:MOOD, VAL:TEXT{nailed it})"
        )
    )
    assert verdicts[0].output is Output.REDESIGN_REQUIRED
    assert redesigns == [verdicts[0]]


def test_rollback_event_fires_when_paused_with_anchor(engine: GovernanceEngine) -> None:
    declaration = _declare(engine)
    # A pass sets the rollback anchor.
    engine.submit_delta(_report(TASK_DELTA_PASS))
    # Force a pause, then fail without an ODR breach: rollback fires.
    from sovereign_os.governance import TrackedContext

    ctx = engine._contexts[declaration.intent_id]
    assert isinstance(ctx, TrackedContext)
    ctx.state = State.PAUSED
    declaration.status = "ACTIVE"  # re-arm routing after fulfilment
    rollbacks: list[object] = []
    engine.event_bus.subscribe("verdict.rollback", rollbacks.append)
    verdicts = engine.submit_delta(_report(TASK_DELTA_FAIL))
    assert verdicts[0].output is Output.ROLLBACK
    assert rollbacks == [verdicts[0]]


def test_intent_declared_with_malformed_string_raises(engine: GovernanceEngine) -> None:
    from sovereign_os.governance import GovernanceError

    with pytest.raises(GovernanceError):
        engine.declare_intent(IntentDeclaration.create("garbage"))
