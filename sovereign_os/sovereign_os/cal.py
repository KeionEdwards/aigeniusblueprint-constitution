"""CAL evaluator - the core decision engine of Sovereign OS.

:func:`CAL_decide` takes a raw intent string, a raw delta string and a mutable
:class:`~sovereign_os.models.Context`, and produces an
(:class:`~sovereign_os.models.Output`, :class:`~sovereign_os.models.AuditResult`)
pair while mutating the context in place.

Decision precedence:

1. Contamination check - contaminated delta -> ``REDESIGN_REQUIRED``
2. FC-1 flag check - active flag -> ``PAUSED`` (``RC_FC1_LAYER_COLLAPSE``)
3. Audit pass/fail - unify intent against delta events
4. ODR check - rolling window breach -> ``PAUSED`` (``RC_ODR_BREACH``)
5. Rollback rule - paused state + failed audit + existing anchor -> ``ROLLBACK``
6. Recovery rule - passed audit -> state ``ACTIVE``, anchor updated
7. Default - occasional failure allowed -> ``ACTIVE``

The contamination and FC-1 short-circuits happen before the audit, so they do
not consume an ODR window slot.
"""

from __future__ import annotations

from .contamination import detect_contamination
from .evidence import has_required_evidence
from .models import (
    RC_COERENT_PASS,
    RC_DELTA_MISMATCH,
    RC_FC1_LAYER_COLLAPSE,
    RC_NO_DELTA,
    RC_ODR_BREACH,
    RC_ROLE_CONTAMINATION,
    RC_UNVERIFIABLE_SUCCESS_SIGNAL,
    AuditResult,
    Context,
    DeltaRecord,
    IntentRecord,
    Output,
    State,
)
from .odr import update_odr_and_check
from .parser import parse_delta, parse_intent
from .predicates import event_satisfies_intent


def run_audit(intent: IntentRecord, delta: DeltaRecord) -> AuditResult:
    """Unify an intent against a delta's events and return the audit result.

    Passes (``RC_COERENT_PASS``) when at least one event both satisfies the
    intent and carries its required evidence. Fails with ``RC_NO_DELTA`` for an
    empty event list, ``RC_UNVERIFIABLE_SUCCESS_SIGNAL`` when a satisfying
    event exists but none carries evidence, and ``RC_DELTA_MISMATCH`` when no
    event satisfies the intent at all.
    """
    if not delta.events:
        return AuditResult(passed=False, reasons=[RC_NO_DELTA])
    satisfying = [event for event in delta.events if event_satisfies_intent(intent, event)]
    if not satisfying:
        return AuditResult(passed=False, reasons=[RC_DELTA_MISMATCH])
    if any(has_required_evidence(event) for event in satisfying):
        return AuditResult(passed=True, reasons=[RC_COERENT_PASS])
    return AuditResult(passed=False, reasons=[RC_UNVERIFIABLE_SUCCESS_SIGNAL])


def _rollback_anchor_for(intent: IntentRecord) -> str:
    """Serialise the coherently-passed intent as the new rollback anchor."""
    return f"{intent.predicate}({intent.obj}, VAL:{intent.value_type}{{{intent.value}}})"


def CAL_decide(intent_str: str, delta_str: str, ctx: Context) -> tuple[Output, AuditResult]:
    """Evaluate one intent/delta pair against the context and decide an output.

    Follows the precedence order documented in this module. State mutations
    (``ctx.state``, ``ctx.audit_history``, ``ctx.rollback_anchor``) happen in
    place. Raises :class:`~sovereign_os.exceptions.ParseError` if either input
    string is malformed.
    """
    intent = parse_intent(intent_str)
    delta = parse_delta(delta_str)

    # 1. Contamination: role bleed poisons the whole report; the plan itself
    # must be redesigned. No ODR slot is consumed.
    if detect_contamination(delta):
        return Output.REDESIGN_REQUIRED, AuditResult(
            passed=False, reasons=[RC_ROLE_CONTAMINATION]
        )

    # 2. FC-1 layer collapse: hard pause regardless of delta content.
    if ctx.fc1_flag:
        ctx.state = State.PAUSED
        return Output.PAUSED, AuditResult(passed=False, reasons=[RC_FC1_LAYER_COLLAPSE])

    # 3. Audit pass/fail.
    result = run_audit(intent, delta)
    prior_state = ctx.state

    # 4. ODR rolling window; breach pauses regardless of prior state.
    breached = update_odr_and_check(ctx, result.passed)
    if breached:
        ctx.state = State.PAUSED
        result.reasons.append(RC_ODR_BREACH)
        return Output.PAUSED, result

    # 5. Rollback: already paused, still failing, and an anchor exists to
    # return to. Without an anchor there is nothing to roll back to.
    if prior_state is State.PAUSED and not result.passed and ctx.rollback_anchor is not None:
        return Output.ROLLBACK, result

    # 6. Recovery: a coherent pass reactivates the system and moves the anchor.
    if result.passed:
        ctx.state = State.ACTIVE
        ctx.rollback_anchor = _rollback_anchor_for(intent)
        return Output.ACTIVE, result

    # 7. Default: occasional failure is allowed.
    return Output.ACTIVE, result
