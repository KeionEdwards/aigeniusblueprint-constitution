"""Delta report intake: validation and routing to matching intents."""

from __future__ import annotations

from ..exceptions import ParseError
from ..parser import parse_delta
from .errors import GovernanceError
from .intent_store import IntentStore
from .models import DeltaReport, IntentDeclaration


class DeltaIngestion:
    """Receives delta reports, validates them, and routes them to intents."""

    def __init__(self, intent_store: IntentStore) -> None:
        """The store is needed for explicit lookups and object auto-matching."""
        self._store = intent_store

    def receive(self, report: DeltaReport) -> DeltaReport:
        """Validate that the report's delta string parses correctly.

        Raises :class:`GovernanceError` if the delta is malformed.
        """
        try:
            parse_delta(report.delta_str)
        except ParseError as exc:
            raise GovernanceError(
                f"malformed delta string in report {report.report_id!r}: {exc}"
            ) from exc
        return report

    def route(self, report: DeltaReport) -> list[tuple[IntentDeclaration, DeltaReport]]:
        """Determine which intents this delta should be evaluated against.

        Explicit ``target_intent_ids`` win; otherwise the delta's event objects
        are auto-matched against active intents via
        :meth:`IntentStore.match_by_object`. An unmatched delta yields an empty
        list.
        """
        if report.target_intent_ids is not None:
            return [
                (self._store.get(intent_id), report)
                for intent_id in report.target_intent_ids
            ]
        record = parse_delta(report.delta_str)
        matched: dict[str, IntentDeclaration] = {}
        for event in record.events:
            for declaration in self._store.match_by_object(event.obj):
                matched[declaration.intent_id] = declaration
        return [(declaration, report) for declaration in matched.values()]

    def receive_and_route(
        self, report: DeltaReport
    ) -> list[tuple[IntentDeclaration, DeltaReport]]:
        """Validate then route in one call."""
        return self.route(self.receive(report))
