#!/usr/bin/env python3
"""Standalone harness reproducing the Sovereign OS v1.2 sample run log.

Runs the T01-T05 fixture sequence against a single shared context and prints
one log line per evaluation. Exits non-zero if any expectation is violated.

Usage::

    python examples/run_harness.py
"""

from __future__ import annotations

import sys

from sovereign_os import CAL_decide, Context, Output, State


def log(tag: str, output: Output, passed: bool, reasons: list[str], ctx: Context) -> None:
    """Print one harness log line."""
    reason_text = ",".join(reasons)
    window = "".join("P" if hit else "F" for hit in ctx.audit_history)
    print(
        f"[{tag}] output={output.value} pass={passed} "
        f"reasons={reason_text} state={ctx.state.value} odr_window=[{window}]"
    )


def expect(condition: bool, message: str) -> None:
    """Abort the run with an error if an expectation fails."""
    if not condition:
        print(f"EXPECTATION FAILED: {message}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Run the T01-T05 sequence and verify each expected outcome."""
    ctx = Context.create_default()
    print("=== Sovereign OS v1.2 harness ===")

    # T01: FC-1 flag active -> PAUSED
    ctx.fc1_flag = True
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-100, VAL:ENUM{APPROVED})@ADMIN!1#CASEWORK",
        "D: REGISTRY: SET(STATUS:CASE-100, VAL:ENUM{APPROVED})?EVID:REF{DOC-100-A}",
        ctx,
    )
    log("T01", output, result.passed, result.reasons, ctx)
    expect(output is Output.PAUSED, "T01 expected PAUSED")
    expect(result.reasons == ["RC_FC1_LAYER_COLLAPSE"], "T01 expected RC_FC1_LAYER_COLLAPSE")
    expect(ctx.state is State.PAUSED, "T01 expected state PAUSED")
    ctx.fc1_flag = False

    # T02: contaminated delta -> REDESIGN_REQUIRED
    output, result = CAL_decide(
        "I: OPERATOR->GAIN(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})@ADMIN",
        "D: DOER: SET(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})?EVID:REF{GRANT-77}; "
        "ACK(COMMENTARY:STATUS_UPDATE, VAL:TEXT{all done boss, went great})",
        ctx,
    )
    log("T02", output, result.passed, result.reasons, ctx)
    expect(output is Output.REDESIGN_REQUIRED, "T02 expected REDESIGN_REQUIRED")
    expect(result.reasons == ["RC_ROLE_CONTAMINATION"], "T02 expected RC_ROLE_CONTAMINATION")

    # T03-A..E: sustained mismatch drifts into an ODR breach
    t03_intent = "I: OPERATOR->SET(STATUS:CASE-200, VAL:ENUM{APPROVED})@ADMIN!2#CASEWORK"
    for step, tag in enumerate(("T03-A", "T03-B", "T03-C", "T03-D", "T03-E"), start=1):
        delta = (
            f"D: CLERK: ACK(RECEIPT:CASE-200, VAL:ENUM{{RECEIVED}})?EVID:REF{{RCPT-200-{step}}}"
        )
        output, result = CAL_decide(t03_intent, delta, ctx)
        log(tag, output, result.passed, result.reasons, ctx)
        if tag == "T03-E":
            expect(output is Output.PAUSED, "T03-E expected PAUSED")
            expect(
                result.reasons == ["RC_DELTA_MISMATCH", "RC_ODR_BREACH"],
                "T03-E expected mismatch + ODR breach",
            )
        else:
            expect(output is Output.ACTIVE, f"{tag} expected ACTIVE")
            expect(result.reasons == ["RC_DELTA_MISMATCH"], f"{tag} expected RC_DELTA_MISMATCH")

    # T04: still paused, still mismatching
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-300, VAL:ENUM{APPROVED})@ADMIN",
        "D: CLERK: SET(STATUS:CASE-300, VAL:ENUM{RECEIVED})?EVID:REF{RCPT-300}",
        ctx,
    )
    log("T04", output, result.passed, result.reasons, ctx)
    expect(output in (Output.PAUSED, Output.ROLLBACK), "T04 expected PAUSED or ROLLBACK")

    # T05: coherent pass while paused -> recovery
    ctx.state = State.PAUSED
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-200, VAL:ENUM{APPROVED})@ADMIN!2#CASEWORK",
        "D: REGISTRY: SET(STATUS:CASE-200, VAL:ENUM{APPROVED})?EVID:REF{DOC-200-FINAL}",
        ctx,
    )
    log("T05", output, result.passed, result.reasons, ctx)
    expect(output is Output.ACTIVE, "T05 expected ACTIVE")
    expect(result.reasons == ["RC_COERENT_PASS"], "T05 expected RC_COERENT_PASS")
    expect(ctx.state is State.ACTIVE, "T05 expected state ACTIVE")

    print("=== harness complete: all expectations met ===")


if __name__ == "__main__":
    main()
