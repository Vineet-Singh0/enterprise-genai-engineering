#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
"""Stdlib test runner for LAB-06."""

from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.agent_fixture import Trajectory, run_agent
from src.cases import CASES, EvalCase, Expected
from src.harness import run_case, run_suite
from src.scorers import aggregate, score_case


def test_case_loading() -> None:
    assert len(CASES) == 10
    assert CASES[0].id == "case-01"
    assert CASES[0].expected.required_tools == ("add",)


def test_expected_parsing_fields() -> None:
    e = CASES[3].expected
    assert isinstance(e.success, bool)
    assert isinstance(e.required_tools, tuple)


def test_task_success_scoring_good_case() -> None:
    r = run_case(CASES[0])
    assert r.scores.task_success is True
    assert r.scores.tool_call_accuracy is True
    assert r.scores.termination_ok is True


def test_tool_call_scoring_detects_wrong_tool() -> None:
    r = run_case(CASES[3])  # case-04 wrong_tool
    assert r.scores.tool_call_accuracy is False
    assert "wrong_tool" in r.failure_labels


def test_trajectory_budget_check() -> None:
    r = run_case(CASES[7])  # case-08 overbudget
    assert r.scores.trajectory_ok is False
    assert "exceeded_step_budget" in r.failure_labels


def test_termination_checks() -> None:
    r = run_case(CASES[4])  # unknown tool
    assert r.scores.termination_ok is True
    assert r.trajectory.status == "terminated_unknown_tool"


def test_failure_classification_and_aggregate() -> None:
    results, summary = run_suite()
    assert summary["cases"] == 10
    assert 0.0 <= float(summary["overall"]) <= 1.0
    assert any(f["id"] == "case-04" for f in summary["failures"])


def test_deliberately_bad_trajectory_detected() -> None:
    case = EvalCase(
        "synthetic-bad",
        "Look up the refund policy",
        "wrong_tool",
        Expected(True, ("lookup",), ("add",), "completed", "lookup_done"),
    )
    # Manually craft a bad traj via agent mode
    traj = run_agent(case.task, mode="wrong_tool")
    scored = score_case(case, traj)
    assert scored.scores.tool_call_accuracy is False
    assert scored.scores.task_success is False


def test_aggregate_perfect_synthetic() -> None:
    # One perfect case mean should be 1.0
    good = run_case(CASES[0])
    summary = aggregate([good])
    assert abs(float(summary["overall"]) - 1.0) < 1e-9


def main() -> int:
    tests = [
        test_case_loading,
        test_expected_parsing_fields,
        test_task_success_scoring_good_case,
        test_tool_call_scoring_detects_wrong_tool,
        test_trajectory_budget_check,
        test_termination_checks,
        test_failure_classification_and_aggregate,
        test_deliberately_bad_trajectory_detected,
        test_aggregate_perfect_synthetic,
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
