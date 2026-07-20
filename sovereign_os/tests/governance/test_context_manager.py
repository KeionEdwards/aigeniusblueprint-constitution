"""Unit tests for ContextManager."""

from __future__ import annotations

import json

import pytest

from sovereign_os import Context, State
from sovereign_os.governance import ContextManager, ContextRestoreError, TrackedContext


@pytest.fixture
def manager() -> ContextManager:
    return ContextManager()


def _populated_context() -> Context:
    ctx = Context.create_default()
    ctx.state = State.PAUSED
    ctx.fc1_flag = True
    ctx.audit_history = [True, False, True]
    ctx.rollback_anchor = "SET(STATUS:X, VAL:ENUM{OK})"
    return ctx


def test_serialize_restore_roundtrip(manager: ContextManager) -> None:
    original = _populated_context()
    data = manager.serialize(original)
    json.dumps(data)  # must be JSON-compatible
    restored = manager.restore(data)
    assert restored.state is original.state
    assert restored.fc1_flag is original.fc1_flag
    assert restored.odr_window_size == original.odr_window_size
    assert restored.odr_min_hits == original.odr_min_hits
    assert restored.audit_history == original.audit_history
    assert restored.rollback_anchor == original.rollback_anchor


def test_fork_is_independent(manager: ContextManager) -> None:
    original = _populated_context()
    fork = manager.fork(original, "fork-1")
    assert isinstance(fork, TrackedContext)
    assert fork.record_id == "fork-1"
    fork.state = State.ACTIVE
    fork.audit_history.append(False)
    fork.fc1_flag = False
    assert original.state is State.PAUSED
    assert original.audit_history == [True, False, True]
    assert original.fc1_flag is True


def test_diff_detects_changes(manager: ContextManager) -> None:
    before_ctx = Context.create_default()
    before = manager.serialize(before_ctx)
    after_ctx = _populated_context()
    after = manager.serialize(after_ctx)
    diff = manager.diff(before, after)
    assert diff["state_changed"] == {"from": "ACTIVE", "to": "PAUSED"}
    assert diff["new_audits"] == [{"passed": True}, {"passed": False}, {"passed": True}]
    assert diff["odr_status"] == {"hits": 2, "window_full": False, "breached": False}
    assert diff["flags_changed"]["fc1_flag"] == {"from": False, "to": True}
    assert "rollback_anchor" in diff["flags_changed"]


def test_diff_no_changes(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    diff = manager.diff(data, data)
    assert diff["state_changed"] is None
    assert diff["new_audits"] == []
    assert diff["flags_changed"] == {}


def test_diff_breach_status(manager: ContextManager) -> None:
    ctx = Context.create_default()
    before = manager.serialize(ctx)
    ctx.audit_history = [False] * 5
    diff = manager.diff(before, manager.serialize(ctx))
    assert diff["odr_status"] == {"hits": 0, "window_full": True, "breached": True}


def test_restore_missing_fields_raises(manager: ContextManager) -> None:
    with pytest.raises(ContextRestoreError, match="missing fields"):
        manager.restore({"state": "ACTIVE"})


def test_restore_invalid_state_raises(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    data["state"] = "LIMBO"
    with pytest.raises(ContextRestoreError, match="invalid state"):
        manager.restore(data)


def test_restore_invalid_history_entry_raises(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    data["audit_history"] = ["yes"]
    with pytest.raises(ContextRestoreError, match="audit_history"):
        manager.restore(data)


def test_restore_non_list_history_raises(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    data["audit_history"] = "not-a-list"
    with pytest.raises(ContextRestoreError, match="must be a list"):
        manager.restore(data)


def test_restore_non_integer_odr_params_raises(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    data["odr_window_size"] = "five"
    with pytest.raises(ContextRestoreError, match="integers"):
        manager.restore(data)


def test_diff_rotated_window_returns_full_after_history(manager: ContextManager) -> None:
    ctx = Context.create_default()
    ctx.audit_history = [True, False, False, False, False]
    before = manager.serialize(ctx)
    ctx.audit_history = [False, False, False, False, False]  # oldest pass rolled out
    diff = manager.diff(before, manager.serialize(ctx))
    assert diff["new_audits"] == [{"passed": False}] * 5


def test_restore_accepts_raw_bool_history(manager: ContextManager) -> None:
    data = manager.serialize(Context.create_default())
    data["audit_history"] = [True, False]
    restored = manager.restore(data)
    assert restored.audit_history == [True, False]
