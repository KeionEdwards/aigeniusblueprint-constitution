"""Fixture harness T01-T05: a stateful sequence sharing one context.

The context carries across all tests in this module, so ordering matters and
the ODR window accumulates exactly as it would in a live run.
"""

from __future__ import annotations

import pytest

from sovereign_os import (
    RC_COERENT_PASS,
    RC_DELTA_MISMATCH,
    RC_FC1_LAYER_COLLAPSE,
    RC_ODR_BREACH,
    RC_ROLE_CONTAMINATION,
    CAL_decide,
    Context,
    Output,
    State,
)


@pytest.fixture(scope="module")
def harness_ctx() -> Context:
    """Single context shared by the whole T01-T05 sequence."""
    return Context.create_default()


def test_t01_fc1_flag_pauses(harness_ctx: Context) -> None:
    harness_ctx.fc1_flag = True
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-100, VAL:ENUM{APPROVED})@ADMIN!1#CASEWORK",
        "D: REGISTRY: SET(STATUS:CASE-100, VAL:ENUM{APPROVED})?EVID:REF{DOC-100-A}",
        harness_ctx,
    )
    assert output is Output.PAUSED
    assert result.passed is False
    assert result.reasons == [RC_FC1_LAYER_COLLAPSE]
    assert harness_ctx.state is State.PAUSED
    harness_ctx.fc1_flag = False


def test_t02_contamination_forces_redesign(harness_ctx: Context) -> None:
    output, result = CAL_decide(
        "I: OPERATOR->GAIN(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})@ADMIN",
        "D: DOER: SET(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})?EVID:REF{GRANT-77}; "
        "ACK(COMMENTARY:STATUS_UPDATE, VAL:TEXT{all done boss, went great})",
        harness_ctx,
    )
    assert output is Output.REDESIGN_REQUIRED
    assert result.passed is False
    assert result.reasons == [RC_ROLE_CONTAMINATION]


T03_INTENT = "I: OPERATOR->SET(STATUS:CASE-200, VAL:ENUM{APPROVED})@ADMIN!2#CASEWORK"


def _t03_delta(n: int) -> str:
    return f"D: CLERK: ACK(RECEIPT:CASE-200, VAL:ENUM{{RECEIVED}})?EVID:REF{{RCPT-200-{n}}}"


@pytest.mark.parametrize("step", [1, 2, 3, 4])
def test_t03_a_through_d_drift_tolerated(harness_ctx: Context, step: int) -> None:
    output, result = CAL_decide(T03_INTENT, _t03_delta(step), harness_ctx)
    assert output is Output.ACTIVE
    assert result.passed is False
    assert result.reasons == [RC_DELTA_MISMATCH]
    assert harness_ctx.audit_history == [False] * step


def test_t03_e_odr_breach(harness_ctx: Context) -> None:
    output, result = CAL_decide(T03_INTENT, _t03_delta(5), harness_ctx)
    assert output is Output.PAUSED
    assert result.passed is False
    assert result.reasons == [RC_DELTA_MISMATCH, RC_ODR_BREACH]
    assert harness_ctx.state is State.PAUSED
    assert harness_ctx.audit_history == [False] * 5


def test_t04_paused_mismatch(harness_ctx: Context) -> None:
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-300, VAL:ENUM{APPROVED})@ADMIN",
        "D: CLERK: SET(STATUS:CASE-300, VAL:ENUM{RECEIVED})?EVID:REF{RCPT-300}",
        harness_ctx,
    )
    # Depending on the ODR window state this is PAUSED (still breached) or
    # ROLLBACK (paused + failing with an anchor). With an all-failure window
    # the breach persists, so PAUSED.
    assert output in (Output.PAUSED, Output.ROLLBACK)
    assert result.passed is False
    assert RC_DELTA_MISMATCH in result.reasons


def test_t05_recovery_while_paused(harness_ctx: Context) -> None:
    harness_ctx.state = State.PAUSED
    output, result = CAL_decide(
        "I: OPERATOR->SET(STATUS:CASE-200, VAL:ENUM{APPROVED})@ADMIN!2#CASEWORK",
        "D: REGISTRY: SET(STATUS:CASE-200, VAL:ENUM{APPROVED})?EVID:REF{DOC-200-FINAL}",
        harness_ctx,
    )
    assert output is Output.ACTIVE
    assert result.passed is True
    assert result.reasons == [RC_COERENT_PASS]
    assert harness_ctx.state is State.ACTIVE
