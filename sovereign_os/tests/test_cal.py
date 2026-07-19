"""Integration tests for CAL_decide covering every branch of the precedence order."""

from __future__ import annotations

import pytest

from sovereign_os import (
    RC_COERENT_PASS,
    RC_DELTA_MISMATCH,
    RC_FC1_LAYER_COLLAPSE,
    RC_NO_DELTA,
    RC_ODR_BREACH,
    RC_ROLE_CONTAMINATION,
    RC_UNVERIFIABLE_SUCCESS_SIGNAL,
    CAL_decide,
    Context,
    Output,
    ParseError,
    State,
)


def test_coherent_pass_from_active(ctx: Context, make_intent, make_delta, make_event) -> None:
    intent = make_intent(obj="STATUS:CASE-1", value="APPROVED")
    delta = make_delta(make_event(obj="STATUS:CASE-1", evidence=[("REF", "DOC-1")]))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ACTIVE
    assert result.passed is True
    assert result.reasons == [RC_COERENT_PASS]
    assert ctx.state is State.ACTIVE
    assert ctx.rollback_anchor is not None
    assert ctx.audit_history == [True]


def test_no_delta_events(ctx: Context, make_intent) -> None:
    output, result = CAL_decide(make_intent(), "D: REGISTRY:", ctx)
    assert output is Output.ACTIVE
    assert result.passed is False
    assert result.reasons == [RC_NO_DELTA]


def test_unverifiable_success_signal(ctx: Context, make_intent, make_delta, make_event) -> None:
    # Satisfying SET event, but no evidence attached.
    intent = make_intent(obj="STATUS:CASE-1")
    delta = make_delta(make_event(obj="STATUS:CASE-1"))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ACTIVE
    assert result.passed is False
    assert result.reasons == [RC_UNVERIFIABLE_SUCCESS_SIGNAL]


def test_contamination_takes_precedence_over_fc1(
    ctx: Context, make_intent, make_delta, make_event
) -> None:
    ctx.fc1_flag = True
    delta = make_delta(
        make_event(evidence=[("REF", "DOC-1")]),
        make_event(predicate="ACK", obj="COMMENTARY:MOOD", value_type="TEXT", value="nice"),
    )
    output, result = CAL_decide(make_intent(), delta, ctx)
    assert output is Output.REDESIGN_REQUIRED
    assert result.reasons == [RC_ROLE_CONTAMINATION]
    # Short-circuits consume no ODR slot and leave state untouched.
    assert ctx.audit_history == []
    assert ctx.state is State.ACTIVE


def test_fc1_takes_precedence_over_audit(ctx: Context, make_intent, make_delta, make_event) -> None:
    ctx.fc1_flag = True
    delta = make_delta(make_event(evidence=[("REF", "DOC-1")]))
    output, result = CAL_decide(make_intent(), delta, ctx)
    assert output is Output.PAUSED
    assert result.passed is False
    assert result.reasons == [RC_FC1_LAYER_COLLAPSE]
    assert ctx.state is State.PAUSED
    assert ctx.audit_history == []


def test_odr_breach_pauses(ctx: Context, make_intent, make_delta, make_event) -> None:
    ctx.audit_history = [False, False, False, False]
    intent = make_intent(obj="STATUS:CASE-1", value="APPROVED")
    delta = make_delta(make_event(obj="STATUS:CASE-1", value="REJECTED", evidence=[("REF", "R")]))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.PAUSED
    assert result.reasons == [RC_DELTA_MISMATCH, RC_ODR_BREACH]
    assert ctx.state is State.PAUSED


def test_rollback_when_paused_failing_with_anchor(
    ctx: Context, make_intent, make_delta, make_event
) -> None:
    ctx.state = State.PAUSED
    ctx.rollback_anchor = "SET(STATUS:CASE-1, VAL:ENUM{APPROVED})"
    ctx.audit_history = [True, True, True, True]  # healthy window: no breach
    intent = make_intent(obj="STATUS:CASE-1", value="APPROVED")
    delta = make_delta(make_event(obj="STATUS:CASE-1", value="REJECTED", evidence=[("REF", "R")]))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ROLLBACK
    assert result.passed is False
    assert result.reasons == [RC_DELTA_MISMATCH]
    assert ctx.state is State.PAUSED


def test_paused_failure_without_anchor_stays_active_output(
    ctx: Context, make_intent, make_delta, make_event
) -> None:
    # Nothing to roll back to: occasional-failure default applies instead.
    ctx.state = State.PAUSED
    intent = make_intent(obj="STATUS:CASE-1", value="APPROVED")
    delta = make_delta(make_event(obj="STATUS:CASE-1", value="REJECTED", evidence=[("REF", "R")]))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ACTIVE
    assert result.reasons == [RC_DELTA_MISMATCH]


def test_recovery_from_paused(ctx: Context, make_intent, make_delta, make_event) -> None:
    ctx.state = State.PAUSED
    ctx.audit_history = [False, False, False, False]
    intent = make_intent(obj="STATUS:CASE-1", value="APPROVED")
    delta = make_delta(make_event(obj="STATUS:CASE-1", evidence=[("REF", "DOC-1")]))
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ACTIVE
    assert result.passed is True
    assert result.reasons == [RC_COERENT_PASS]
    assert ctx.state is State.ACTIVE
    assert ctx.rollback_anchor == "SET(STATUS:CASE-1, VAL:ENUM{APPROVED})"


def test_gain_intent_satisfied_by_set_delta(ctx: Context, make_delta, make_event) -> None:
    intent = "I: OPERATOR->GAIN(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})"
    delta = make_delta(
        make_event(obj="PERMISSION:ACCESS_X", value_type="BOOL", value="TRUE",
                   evidence=[("REF", "GRANT-77")])
    )
    output, result = CAL_decide(intent, delta, ctx)
    assert output is Output.ACTIVE
    assert result.passed is True


def test_parse_error_propagates(ctx: Context) -> None:
    with pytest.raises(ParseError):
        CAL_decide("not an intent", "D: SRC:", ctx)
