"""Ongoing Discrepancy Rate (ODR) rolling-window breach detection.

The context keeps the last ``odr_window_size`` audit outcomes. Once the window
is full, fewer than ``odr_min_hits`` passes constitutes a breach: the failure
pattern is sustained, not occasional, and the system must pause.
"""

from __future__ import annotations

from .models import Context


def update_odr_and_check(ctx: Context, audit_passed: bool) -> bool:
    """Record an audit outcome and return True if the ODR window breached.

    Appends ``audit_passed`` to ``ctx.audit_history``, trims the history to the
    newest ``ctx.odr_window_size`` entries, and reports a breach only when the
    window is full and contains fewer than ``ctx.odr_min_hits`` passes.
    """
    ctx.audit_history.append(audit_passed)
    if len(ctx.audit_history) > ctx.odr_window_size:
        del ctx.audit_history[: len(ctx.audit_history) - ctx.odr_window_size]
    if len(ctx.audit_history) < ctx.odr_window_size:
        return False
    hits = sum(1 for outcome in ctx.audit_history if outcome)
    return hits < ctx.odr_min_hits
