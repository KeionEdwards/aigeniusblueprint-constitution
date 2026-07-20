"""Parsers for the Sovereign OS intent and delta grammars.

Grammar summary::

    Intent: I: ACTOR->PRED(OBJ, VAL:TYPE{VALUE})@LAYER!PRIORITY#TAGS
    Delta:  D: SOURCE: PRED(OBJ, VAL:TYPE{VALUE})?EVID:KIND{REF}; ...

The ``@LAYER``, ``!PRIORITY`` and ``#TAGS`` segments are optional and may
appear in any combination. ``#`` delimits the tag list, so object identifiers
must use ``-`` (``CASE-123``), never ``#``. Commas and other delimiters inside
``{...}`` are treated as literal text.
"""

from __future__ import annotations

from .exceptions import ParseError
from .models import (
    DEFAULT_PRIORITY,
    DeltaEvent,
    DeltaRecord,
    EvidenceToken,
    IntentRecord,
    Layer,
)

# ---------------------------------------------------------------------------
# Low-level helpers
# ---------------------------------------------------------------------------


def split_respecting_braces(text: str, delimiter: str) -> list[str]:
    """Split ``text`` on ``delimiter``, ignoring delimiters inside ``{...}``.

    Raises :class:`ParseError` on unbalanced braces.
    """
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in text:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                raise ParseError(f"unbalanced '}}' in: {text!r}")
        if ch == delimiter and depth == 0:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    if depth != 0:
        raise ParseError(f"unbalanced '{{' in: {text!r}")
    parts.append("".join(buf))
    return parts


def split_by_comma_respecting_braces(text: str) -> list[str]:
    """Split an argument list on commas, treating ``{...}`` contents as opaque."""
    return split_respecting_braces(text, ",")


def parse_value_token(token: str) -> tuple[str, str]:
    """Parse a ``VAL:TYPE{VALUE}`` token into ``(type, value)``.

    The type is normalised to upper case; the value is stripped but otherwise
    preserved verbatim.
    """
    token = token.strip()
    if not token.upper().startswith("VAL:"):
        raise ParseError(f"expected VAL:TYPE{{VALUE}} token, got: {token!r}")
    rest = token[len("VAL:"):]
    if "{" not in rest:
        raise ParseError(f"value token missing '{{': {token!r}")
    if not rest.endswith("}"):
        raise ParseError(f"value token missing closing '}}': {token!r}")
    vtype, _, inner = rest.partition("{")
    vtype = vtype.strip().upper()
    if not vtype:
        raise ParseError(f"value token missing type: {token!r}")
    return vtype, inner[:-1].strip()


def _parse_call(text: str) -> tuple[str, str, str]:
    """Parse ``PRED(<args>)<rest>`` into ``(predicate, args, rest)``.

    The closing parenthesis is located with brace awareness so ``)`` inside a
    ``{...}`` value does not terminate the argument list.
    """
    open_idx = text.find("(")
    if open_idx <= 0:
        raise ParseError(f"expected PRED(...) call, got: {text!r}")
    predicate = text[:open_idx].strip().upper()
    if not predicate:
        raise ParseError(f"missing predicate in: {text!r}")
    depth = 0
    for i in range(open_idx + 1, len(text)):
        ch = text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif ch == ")" and depth == 0:
            return predicate, text[open_idx + 1 : i], text[i + 1 :]
    raise ParseError(f"missing closing ')' in: {text!r}")


def _parse_obj_and_value(args: str, context: str) -> tuple[str, str, str]:
    """Parse a two-argument list ``OBJ, VAL:TYPE{VALUE}``."""
    parts = split_by_comma_respecting_braces(args)
    if len(parts) != 2:
        raise ParseError(
            f"expected exactly 2 arguments (OBJ, VAL:TYPE{{VALUE}}) in {context}: {args!r}"
        )
    obj = parts[0].strip().upper()
    if not obj:
        raise ParseError(f"missing object in {context}: {args!r}")
    value_type, value = parse_value_token(parts[1])
    return obj, value_type, value


# ---------------------------------------------------------------------------
# Intent parsing
# ---------------------------------------------------------------------------


def _parse_layer(segment: str) -> Layer:
    """Resolve an ``@LAYER`` segment to a :class:`Layer` member."""
    name = segment.strip().upper()
    if not name:
        raise ParseError("empty '@' layer segment in intent")
    try:
        return Layer[name]
    except KeyError:
        known = ", ".join(member.name for member in Layer)
        raise ParseError(f"unknown layer {segment!r}; expected one of: {known}") from None


def _parse_priority(segment: str) -> int:
    """Resolve a ``!PRIORITY`` segment to an integer priority."""
    text = segment.strip()
    try:
        return int(text)
    except ValueError:
        raise ParseError(f"priority must be an integer, got: {segment!r}") from None


def _parse_intent_tail(tail: str) -> tuple[Layer, int, list[str]]:
    """Parse the optional ``@LAYER``, ``!PRIORITY`` and ``#TAGS`` segments.

    ``#`` is the delimiter between the goal and the tag list, so everything
    after the first ``#`` is treated as comma-separated tags. The remaining
    ``@`` and ``!`` segments may appear in either order.
    """
    tags: list[str] = []
    if "#" in tail:
        tail, _, tag_text = tail.partition("#")
        tags = [tag.strip() for tag in tag_text.split(",") if tag.strip()]

    layer = Layer.UNSPECIFIED
    priority = DEFAULT_PRIORITY
    tail = tail.strip()
    if not tail:
        return layer, priority, tags

    marker_positions = [i for i, ch in enumerate(tail) if ch in "@!"]
    if not marker_positions or tail[: marker_positions[0]].strip():
        raise ParseError(f"unexpected text after intent goal: {tail!r}")
    for n, pos in enumerate(marker_positions):
        end = marker_positions[n + 1] if n + 1 < len(marker_positions) else len(tail)
        segment = tail[pos + 1 : end]
        if tail[pos] == "@":
            layer = _parse_layer(segment)
        else:
            priority = _parse_priority(segment)
    return layer, priority, tags


def parse_intent(text: str) -> IntentRecord:
    """Parse an intent string into an :class:`IntentRecord`.

    Raises :class:`ParseError` on malformed input.
    """
    stripped = text.strip()
    if not stripped.startswith("I:"):
        raise ParseError(f"intent must start with 'I:', got: {text!r}")
    body = stripped[len("I:"):].strip()
    if "->" not in body:
        raise ParseError(f"intent missing '->' between actor and goal: {text!r}")
    actor_text, goal_text = body.split("->", 1)
    actor = actor_text.strip().upper()
    if not actor:
        raise ParseError(f"intent missing actor: {text!r}")
    predicate, args, tail = _parse_call(goal_text.strip())
    obj, value_type, value = _parse_obj_and_value(args, "intent goal")
    layer, priority, tags = _parse_intent_tail(tail)
    return IntentRecord(
        actor=actor,
        predicate=predicate,
        obj=obj,
        value_type=value_type,
        value=value,
        layer=layer,
        priority=priority,
        tags=tags,
    )


# ---------------------------------------------------------------------------
# Delta parsing
# ---------------------------------------------------------------------------


def _parse_evidence_token(token: str) -> EvidenceToken:
    """Parse a single ``EVID:KIND{REF}`` token."""
    token = token.strip()
    if not token.upper().startswith("EVID:"):
        raise ParseError(f"expected EVID:KIND{{REF}} token, got: {token!r}")
    rest = token[len("EVID:"):]
    if "{" not in rest:
        raise ParseError(f"evidence token missing '{{': {token!r}")
    if not rest.endswith("}"):
        raise ParseError(f"evidence token missing closing '}}': {token!r}")
    kind, _, inner = rest.partition("{")
    kind = kind.strip().upper()
    if not kind:
        raise ParseError(f"evidence token missing kind: {token!r}")
    return EvidenceToken(kind=kind, ref=inner[:-1].strip())


def _parse_event(segment: str) -> DeltaEvent:
    """Parse a single delta event ``PRED(OBJ, VAL:TYPE{VALUE})?EVID:...``."""
    predicate, args, rest = _parse_call(segment)
    obj, value_type, value = _parse_obj_and_value(args, "delta event")
    evidence: list[EvidenceToken] = []
    rest = rest.strip()
    if rest:
        if not rest.startswith("?"):
            raise ParseError(f"unexpected text after delta event: {rest!r}")
        for token in split_respecting_braces(rest, "?"):
            token = token.strip()
            if token:
                evidence.append(_parse_evidence_token(token))
    return DeltaEvent(
        predicate=predicate,
        obj=obj,
        value_type=value_type,
        value=value,
        evidence=evidence,
    )


def parse_delta(text: str) -> DeltaRecord:
    """Parse a delta string into a :class:`DeltaRecord`.

    Events are separated by ``;``; empty segments (for example from a trailing
    semicolon) are skipped gracefully. Raises :class:`ParseError` on malformed
    input.
    """
    stripped = text.strip()
    if not stripped.startswith("D:"):
        raise ParseError(f"delta must start with 'D:', got: {text!r}")
    body = stripped[len("D:"):].strip()
    source_text, sep, events_text = body.partition(":")
    if not sep:
        raise ParseError(f"delta missing 'SOURCE:' segment: {text!r}")
    source = source_text.strip().upper()
    if not source:
        raise ParseError(f"delta missing source: {text!r}")
    if "(" in source or "{" in source:
        raise ParseError(f"delta missing 'SOURCE:' segment before events: {text!r}")
    events: list[DeltaEvent] = []
    for segment in split_respecting_braces(events_text, ";"):
        segment = segment.strip()
        if segment:
            events.append(_parse_event(segment))
    return DeltaRecord(source=source, events=events)
