#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
"""Stdlib test runner for LAB-05."""

from __future__ import annotations

import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.checkpoint import load_checkpoint, save_checkpoint
from src.runtime import StatefulRuntime
from src.state import AgentState, MemoryStore, assemble_context


def _rt() -> tuple[StatefulRuntime, Path]:
    d = Path(tempfile.mkdtemp(prefix="lab05-test-"))
    return StatefulRuntime(d), d


def test_state_creation_and_context_assembly() -> None:
    state = AgentState(task="Refund 10 for customer c-100")
    memory = MemoryStore()
    ctx = assemble_context(state, memory)
    assert ctx.task.startswith("Refund")
    assert ctx.retained_profile is None
    assert state.status == "running"


def test_state_updates_and_memory_retention() -> None:
    rt, _ = _rt()
    result = rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="u1")
    assert result.state.status == "awaiting_approval"
    assert result.memory.customer_profile is not None
    assert result.memory.refund_draft is not None
    assert "lookup_customer" in result.state.completed_tools
    assert "prepare_refund" in result.state.completed_tools


def test_approval_required_before_high_risk() -> None:
    rt, _ = _rt()
    paused = rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="u2")
    assert paused.state.approval_required is True
    assert paused.state.pending_action["tool"] == "send_refund"
    assert "send_refund" not in paused.state.completed_tools


def test_approval_approved_executes_and_resumes() -> None:
    rt, _ = _rt()
    paused = rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="ok")
    before_tools = list(paused.state.completed_tools)
    done = rt.apply_approval("ok", "approved")
    assert done.state.status == "completed"
    assert "send_refund" in done.state.completed_tools
    # Resume does not drop earlier completed tools / restart from scratch.
    assert done.state.completed_tools[: len(before_tools)] == before_tools
    assert done.state.approval_result == "approved"


def test_approval_rejected_blocks_action() -> None:
    rt, _ = _rt()
    rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="no")
    done = rt.apply_approval("no", "rejected")
    assert done.state.status == "terminated_rejected"
    assert "send_refund" not in done.state.completed_tools
    assert done.state.approval_result == "rejected"


def test_approval_timeout_blocks_action() -> None:
    rt, _ = _rt()
    rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="to")
    done = rt.apply_approval("to", "timeout")
    assert done.state.status == "terminated_approval_timeout"
    assert "send_refund" not in done.state.completed_tools


def test_checkpoint_persist_and_restore() -> None:
    rt, d = _rt()
    paused = rt.run_until_pause_or_done("Refund 25 for customer c-100", run_id="cp")
    assert paused.checkpoint_path and paused.checkpoint_path.exists()
    state2, mem2 = load_checkpoint(paused.checkpoint_path)
    assert state2.status == "awaiting_approval"
    assert mem2.refund_draft is not None
    # Round-trip save again
    p2 = save_checkpoint(d / "roundtrip.json", state2, mem2)
    s3, m3 = load_checkpoint(p2)
    assert s3.pending_action == state2.pending_action
    assert m3.customer_profile == mem2.customer_profile


def main() -> int:
    tests = [
        test_state_creation_and_context_assembly,
        test_state_updates_and_memory_retention,
        test_approval_required_before_high_risk,
        test_approval_approved_executes_and_resumes,
        test_approval_rejected_blocks_action,
        test_approval_timeout_blocks_action,
        test_checkpoint_persist_and_restore,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
