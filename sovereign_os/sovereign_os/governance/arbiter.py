"""Arbiter: wraps the core CAL evaluator with verdict construction."""

from __future__ import annotations

from ..cal import CAL_decide
from ..models import AuditResult, Context, Output
from .context_manager import ContextManager
from .models import DeltaReport, IntentDeclaration, Verdict, utc_now


class Arbiter:
    """Runs CAL decisions and turns them into governance verdicts."""

    def __init__(self, context_manager: ContextManager | None = None) -> None:
        """Optionally share a :class:`ContextManager` for snapshotting."""
        self._context_manager = context_manager or ContextManager()

    @staticmethod
    def _recommendations(output: Output, result: AuditResult, ctx: Context) -> list[str]:
        """Generate actionable next steps for a verdict."""
        if output is Output.REDESIGN_REQUIRED:
            return ["Contamination detected. Redesign delta pipeline to separate roles."]
        if output is Output.ROLLBACK:
            anchor = ctx.rollback_anchor or "<none>"
            return [f"Rolling back to anchor {anchor}. Resubmit from last coherent state."]
        if output is Output.PAUSED:
            reason = ", ".join(result.reasons) or "unspecified reason"
            return [f"System paused due to {reason}. Review audit history before resuming."]
        if result.passed:
            return ["Intent progressing. No action required."]
        return ["Delta did not advance intent. Consider resubmitting or escalating."]

    def evaluate(
        self,
        declaration: IntentDeclaration,
        report: DeltaReport,
        ctx: Context,
    ) -> Verdict:
        """Run CAL_decide on the pair and construct a Verdict.

        The context is mutated in place by the CAL evaluator; the verdict
        captures a serialized snapshot of it *after* the decision.
        """
        output, result = CAL_decide(declaration.intent_str, report.delta_str, ctx)
        return Verdict(
            intent_id=declaration.intent_id,
            report_id=report.report_id,
            output=output,
            audit_result=result,
            context_snapshot=self._context_manager.serialize(ctx),
            issued_at=utc_now(),
            recommendations=self._recommendations(output, result, ctx),
        )

    def evaluate_batch(
        self,
        declaration: IntentDeclaration,
        reports: list[DeltaReport],
        ctx: Context,
    ) -> list[Verdict]:
        """Evaluate deltas in sequence against one intent.

        Each evaluation sees the context as mutated by the previous one, so
        ODR accumulation and state transitions carry across the batch.
        """
        return [self.evaluate(declaration, report, ctx) for report in reports]
