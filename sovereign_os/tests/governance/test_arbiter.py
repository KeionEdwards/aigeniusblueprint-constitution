"""Unit tests for the Arbiter."""

from __future__ import annotations

from sovereign_os import Context, Output, State
from sovereign_os.governance import Arbiter, DeltaReport

from .conftest import TASK_DELTA_FAIL, TASK_DELTA_PASS


def test_passing_delta_verdict(make_declaration, make_report) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    declaration = make_declaration()
    report = make_report(TASK_DELTA_PASS)
    verdict = arbiter.evaluate(declaration, report, ctx)
    assert verdict.output is Output.ACTIVE
    assert verdict.audit_result.passed is True
    assert verdict.intent_id == declaration.intent_id
    assert verdict.report_id == report.report_id
    assert any("progressing" in r for r in verdict.recommendations)
    assert verdict.context_snapshot["audit_history"] == [{"passed": True}]


def test_failing_delta_verdict(make_declaration, make_report) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    verdict = arbiter.evaluate(make_declaration(), make_report(TASK_DELTA_FAIL), ctx)
    assert verdict.output is Output.ACTIVE
    assert verdict.audit_result.passed is False
    assert any("resubmitting" in r for r in verdict.recommendations)


def test_contaminated_delta_verdict(make_declaration, make_report) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    report = make_report(
        "D: DOER: SET(STATUS:TASK-1, VAL:STATE{COMPLETE})?EVID:REF{X}; "
        "ACK(COMMENTARY:MOOD, VAL:TEXT{crushed it})"
    )
    verdict = arbiter.evaluate(make_declaration(), report, ctx)
    assert verdict.output is Output.REDESIGN_REQUIRED
    assert any("Redesign delta pipeline" in r for r in verdict.recommendations)


def test_paused_verdict_recommendation(make_declaration, make_report) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    ctx.audit_history = [False] * 4
    verdict = arbiter.evaluate(make_declaration(), make_report(TASK_DELTA_FAIL), ctx)
    assert verdict.output is Output.PAUSED
    assert any("System paused due to" in r for r in verdict.recommendations)


def test_rollback_verdict_recommendation(make_declaration, make_report) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    ctx.state = State.PAUSED
    ctx.rollback_anchor = "SET(STATUS:TASK-1, VAL:STATE{COMPLETE})"
    ctx.audit_history = [True] * 4
    verdict = arbiter.evaluate(make_declaration(), make_report(TASK_DELTA_FAIL), ctx)
    assert verdict.output is Output.ROLLBACK
    assert any("Rolling back to anchor" in r for r in verdict.recommendations)


def test_evaluate_batch_context_carries(make_declaration) -> None:
    arbiter = Arbiter()
    ctx = Context.create_default()
    declaration = make_declaration()
    reports = [DeltaReport.create(TASK_DELTA_FAIL, source_system="TEST") for _ in range(5)]
    verdicts = arbiter.evaluate_batch(declaration, reports, ctx)
    assert len(verdicts) == 5
    # The first four tolerate the drift; the fifth breaches the ODR window.
    assert [v.output for v in verdicts[:4]] == [Output.ACTIVE] * 4
    assert verdicts[4].output is Output.PAUSED
    assert ctx.audit_history == [False] * 5
