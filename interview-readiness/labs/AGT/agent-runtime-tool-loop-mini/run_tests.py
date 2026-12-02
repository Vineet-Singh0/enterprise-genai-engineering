#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
"""Stdlib test runner (no pytest required)."""

from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.registry import ToolRegistry
from src.runtime import AgentRuntime
from src.tools import DEFAULT_TOOLS


def _rt(max_steps: int = 5) -> AgentRuntime:
    return AgentRuntime(ToolRegistry(DEFAULT_TOOLS), max_steps=max_steps)


def test_successful_completion() -> None:
    result = _rt().run("Please add 2 and 3")
    assert result.status == "completed"
    assert any(s.observation.get("data", {}).get("sum") == 5.0 for s in result.steps)
    assert result.state is not None
    assert "add" in result.state.history
    assert result.state.last_ok is True
    assert result.state.last_data.get("sum") == 5.0


def test_unknown_tool() -> None:
    result = _rt().run("use missing tool now")
    assert any(s.observation.get("error") == "unknown_tool" for s in result.steps)
    assert result.status == "terminated_unknown_tool"
    assert result.steps[-1].termination == "stop_on_unknown_tool"


def test_tool_failure() -> None:
    result = _rt().run("force tool failure now")
    assert any(
        (s.observation.get("ok") is False)
        and str(s.observation.get("error") or "").startswith("execution_error")
        for s in result.steps
    )
    assert result.status == "terminated_tool_failure"
    assert result.steps[-1].termination == "stop_on_tool_failure"
    # Must not pretend success
    assert not any(s.observation.get("ok") is True for s in result.steps if s.action)


def test_no_progress_termination() -> None:
    result = _rt(max_steps=8).run("loop forever on lookup")
    assert result.status == "terminated_no_progress"


def test_step_budget() -> None:
    result = _rt(max_steps=2).run("loop forever on lookup")
    assert result.status in {"budget_exhausted", "terminated_no_progress"}


def test_state_propagation_lookup() -> None:
    result = _rt().run("Tell me about vpn access")
    assert result.status == "completed"
    assert result.state is not None
    assert result.state.last_data.get("value")
    assert "lookup" in result.state.history


def main() -> int:
    tests = [
        test_successful_completion,
        test_unknown_tool,
        test_tool_failure,
        test_no_progress_termination,
        test_step_budget,
        test_state_propagation_lookup,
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
