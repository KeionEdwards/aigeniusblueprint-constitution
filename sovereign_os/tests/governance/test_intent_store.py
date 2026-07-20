"""Unit tests for IntentStore."""

from __future__ import annotations

import pytest

from sovereign_os.governance import (
    STATUS_ACTIVE,
    STATUS_EXPIRED,
    STATUS_WITHDRAWN,
    GovernanceError,
    IntentDeclaration,
    IntentNotFoundError,
    IntentStore,
)


def test_declare_and_retrieve(store: IntentStore, make_declaration) -> None:
    declaration = make_declaration()
    store.declare(declaration)
    assert store.get(declaration.intent_id) is declaration
    assert declaration.status == STATUS_ACTIVE


def test_declare_duplicate_id_raises(store: IntentStore, make_declaration) -> None:
    declaration = make_declaration()
    store.declare(declaration)
    duplicate = IntentDeclaration.create(declaration.intent_str)
    duplicate.intent_id = declaration.intent_id
    with pytest.raises(GovernanceError, match="already exists"):
        store.declare(duplicate)


def test_declare_malformed_intent_raises(store: IntentStore, make_declaration) -> None:
    with pytest.raises(GovernanceError, match="malformed"):
        store.declare(make_declaration("not an intent at all"))


def test_get_missing_raises(store: IntentStore) -> None:
    with pytest.raises(IntentNotFoundError):
        store.get("nope")


def test_withdraw_changes_status(store: IntentStore, make_declaration) -> None:
    declaration = store.declare(make_declaration())
    updated = store.withdraw(declaration.intent_id)
    assert updated.status == STATUS_WITHDRAWN


def test_list_active_excludes_withdrawn_and_expired(
    store: IntentStore, make_declaration
) -> None:
    active = store.declare(make_declaration("I: A->SET(STATUS:KEEP-1, VAL:ENUM{OK})"))
    withdrawn = store.declare(make_declaration("I: A->SET(STATUS:DROP-1, VAL:ENUM{OK})"))
    expired = store.declare(
        make_declaration("I: A->SET(STATUS:DROP-2, VAL:ENUM{OK})", ttl_seconds=0)
    )
    store.withdraw(withdrawn.intent_id)
    listed = store.list_active()
    assert listed == [active]
    assert expired.status == STATUS_EXPIRED


def test_ttl_expiry_marks_expired_and_notifies(make_declaration) -> None:
    expired_seen: list[IntentDeclaration] = []
    store = IntentStore(on_expire=expired_seen.append)
    declaration = store.declare(make_declaration(ttl_seconds=0))
    assert store.list_active() == []
    assert declaration.status == STATUS_EXPIRED
    assert expired_seen == [declaration]
    # A second sweep does not re-fire the callback.
    store.list_active()
    assert expired_seen == [declaration]


def test_parsed_record_cached(store: IntentStore, make_declaration) -> None:
    declaration = store.declare(make_declaration("I: A->SET(STATUS:TASK-1, VAL:STATE{DONE})"))
    record = store.parsed_record(declaration.intent_id)
    assert record.obj == "STATUS:TASK-1"
    with pytest.raises(IntentNotFoundError):
        store.parsed_record("ghost")


def test_match_by_object(store: IntentStore, make_declaration) -> None:
    task1 = store.declare(make_declaration("I: A->SET(STATUS:TASK-1, VAL:STATE{DONE})"))
    store.declare(make_declaration("I: A->SET(STATUS:TASK-2, VAL:STATE{DONE})"))
    matches = store.match_by_object("status:task-1")
    assert matches == [task1]
    assert store.match_by_object("STATUS:TASK-99") == []
