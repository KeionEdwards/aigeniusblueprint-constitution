#!/usr/bin/env python3
"""Demonstrates an AI agent using the Sovereign OS governance layer.

Three scenarios:

1. Task completion — an agent declares an intent, the world first reports
   partial progress (mismatch), then completion (coherent pass).
2. Drift — receipts keep arriving but the deployment never happens; the ODR
   window breaches, the system pauses, then a real deployment recovers it.
3. What-if — the agent uses simulate() to test a hypothetical delta without
   touching real state.

Usage::

    python examples/agent_scenario.py
"""

from __future__ import annotations

from sovereign_os.governance import (
    DeltaReport,
    GovernanceEngine,
    IntentDeclaration,
    Verdict,
)


def show_verdict(label: str, verdict: Verdict) -> None:
    """Print a verdict in a compact, readable form."""
    window = "".join(
        "P" if entry["passed"] else "F" for entry in verdict.context_snapshot["audit_history"]
    )
    print(f"  [{label}] output={verdict.output.value} pass={verdict.audit_result.passed}")
    print(f"           reasons={','.join(verdict.audit_result.reasons)} odr_window=[{window}]")
    for recommendation in verdict.recommendations:
        print(f"           -> {recommendation}")


def main() -> None:
    """Run the three governance scenarios."""
    engine = GovernanceEngine()

    # Wire up observers so we can see the event bus fire.
    def observer(event_type: str):
        def _handle(payload: object) -> None:
            name = getattr(payload, "intent_id", None) or getattr(payload, "report_id", "?")
            print(f"  (event) {event_type} fired for {name}")

        return _handle

    for event_type in (
        "intent.declared",
        "intent.fulfilled",
        "verdict.pass",
        "verdict.fail",
        "verdict.pause",
        "odr.breach",
    ):
        engine.event_bus.subscribe(event_type, observer(event_type))

    # ------------------------------------------------------------------
    print("=== Scenario 1: task completion ===")
    task = engine.declare_intent(
        IntentDeclaration.create(
            "I: CODING_AGENT->SET(STATUS:TASK-001, VAL:STATE{COMPLETE})@TECHNICAL!1#SPRINT-9",
            metadata={"description": "Ship the parser fix"},
        )
    )
    print(f"Agent declared intent {task.intent_id}: complete TASK-001")

    print("World reports: tests pass, PR created (still in review)...")
    verdicts = engine.submit_delta(
        DeltaReport.create(
            "D: CI: SET(STATUS:TASK-001, VAL:STATE{IN_REVIEW})?EVID:REF{PR-42}",
            source_system="CI",
        )
    )
    show_verdict("S1-A", verdicts[0])

    print("World reports: PR merged, task complete...")
    verdicts = engine.submit_delta(
        DeltaReport.create(
            "D: CI: SET(STATUS:TASK-001, VAL:STATE{COMPLETE})?EVID:REF{MERGE-42}",
            source_system="CI",
        )
    )
    show_verdict("S1-B", verdicts[0])
    print(f"Intent status is now: {engine.get_intent_status(task.intent_id)['declaration'].status}")

    # ------------------------------------------------------------------
    print()
    print("=== Scenario 2: drift into ODR breach, then recovery ===")
    deploy = engine.declare_intent(
        IntentDeclaration.create(
            "I: CODING_AGENT->SET(STATUS:TASK-002, VAL:STATE{DEPLOYED})@TECHNICAL!1#SPRINT-9"
        )
    )
    print(f"Agent declared intent {deploy.intent_id}: deploy TASK-002")
    print("World keeps acknowledging the request without ever deploying...")
    for step in range(1, 6):
        verdicts = engine.submit_delta(
            DeltaReport.create(
                f"D: OPS: SET(STATUS:TASK-002, VAL:STATE{{ACKNOWLEDGED}})?EVID:REF{{ACK-{step}}}",
                source_system="OPS",
            )
        )
        show_verdict(f"S2-{step}", verdicts[0])

    print("A real deployment finally lands...")
    verdicts = engine.submit_delta(
        DeltaReport.create(
            "D: OPS: SET(STATUS:TASK-002, VAL:STATE{DEPLOYED})?EVID:REF{DEPLOY-77}",
            source_system="OPS",
        )
    )
    show_verdict("S2-R", verdicts[0])
    print(f"Intent status is now: {engine.get_intent_status(deploy.intent_id)['declaration'].status}")

    # ------------------------------------------------------------------
    print()
    print("=== Scenario 3: what-if analysis with simulate() ===")
    audit = engine.declare_intent(
        IntentDeclaration.create(
            "I: CODING_AGENT->SET(STATUS:TASK-003, VAL:STATE{AUDITED})@TECHNICAL"
        )
    )
    print(f"Agent declared intent {audit.intent_id}: audit TASK-003")
    print("Simulating a hypothetical delta without evidence (no events fire)...")
    verdict = engine.simulate(
        audit.intent_id, "D: SIM: SET(STATUS:TASK-003, VAL:STATE{AUDITED})"
    )
    show_verdict("S3-SIM", verdict)
    real = engine.get_intent_status(audit.intent_id)
    print(
        "Real context untouched: "
        f"audit_history={real['context']['audit_history']} "
        f"state={real['context']['state']}"
    )

    print()
    print("=== scenario complete ===")


if __name__ == "__main__":
    main()
