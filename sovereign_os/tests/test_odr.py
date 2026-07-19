"""Unit tests for the ODR rolling window."""

from __future__ import annotations

from sovereign_os import Context, update_odr_and_check


def _ctx(history: list[bool] | None = None, window: int = 5, min_hits: int = 1) -> Context:
    ctx = Context.create_default()
    ctx.odr_window_size = window
    ctx.odr_min_hits = min_hits
    ctx.audit_history = list(history or [])
    return ctx


def test_window_not_full_no_breach() -> None:
    ctx = _ctx([False, False, False])
    assert update_odr_and_check(ctx, False) is False
    assert ctx.audit_history == [False, False, False, False]


def test_window_full_all_failures_breaches() -> None:
    ctx = _ctx([False, False, False, False])
    assert update_odr_and_check(ctx, False) is True


def test_window_full_exactly_min_hits_no_breach() -> None:
    ctx = _ctx([False, False, False, True])
    assert update_odr_and_check(ctx, False) is False


def test_window_full_below_min_hits_breaches() -> None:
    ctx = _ctx([False, False, False, True], min_hits=2)
    assert update_odr_and_check(ctx, False) is True


def test_window_rolls_oldest_dropped() -> None:
    # The lone pass is the oldest entry; the new failure pushes it out.
    ctx = _ctx([True, False, False, False, False])
    assert update_odr_and_check(ctx, False) is True
    assert ctx.audit_history == [False, False, False, False, False]
    assert len(ctx.audit_history) == ctx.odr_window_size


def test_history_trimmed_to_window_size() -> None:
    ctx = _ctx([True] * 5, window=3)
    update_odr_and_check(ctx, True)
    assert ctx.audit_history == [True, True, True]
