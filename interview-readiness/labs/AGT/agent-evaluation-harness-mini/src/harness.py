from __future__ import annotations

from .agent_fixture import Trajectory, run_agent
from .cases import CASES, EvalCase
from .scorers import CaseResult, aggregate, score_case


def run_case(case: EvalCase) -> CaseResult:
    max_steps = case.expected.max_steps or 4
    # For overbudget detection demos, allow the agent slightly more steps than the
    # expected max so the scorer can observe the excess.
    agent_budget = max(max_steps + 1, 4) if case.agent_mode == "overbudget" else max_steps
    traj = run_agent(case.task, max_steps=agent_budget, mode=case.agent_mode)
    return score_case(case, traj)


def run_suite(cases: list[EvalCase] | None = None) -> tuple[list[CaseResult], dict]:
    cases = cases if cases is not None else CASES
    results = [run_case(c) for c in cases]
    return results, aggregate(results)


def format_report(results: list[CaseResult], summary: dict) -> str:
    lines = [
        "Agent Evaluation (lab-scale — not a statistically validated quality score)",
        f"Cases: {summary['cases']}",
        (
            f"Task success: {summary['counts']['task_success']}/{summary['cases']} "
            f"({summary['rates']['task_success']:.2f})"
        ),
        (
            f"Tool-call accuracy: {summary['counts']['tool_call_accuracy']}/{summary['cases']} "
            f"({summary['rates']['tool_call_accuracy']:.2f})"
        ),
        (
            f"Trajectory ok: {summary['counts']['trajectory_ok']}/{summary['cases']} "
            f"({summary['rates']['trajectory_ok']:.2f})"
        ),
        (
            f"Termination correctness: {summary['counts']['termination_ok']}/{summary['cases']} "
            f"({summary['rates']['termination_ok']:.2f})"
        ),
        (
            f"Failure behavior ok: {summary['counts']['failure_behavior_ok']}/{summary['cases']} "
            f"({summary['rates']['failure_behavior_ok']:.2f})"
        ),
        f"Overall (mean of per-case dimension means): {summary['overall']:.3f}",
        "",
        "Failures:",
    ]
    if not summary["failures"]:
        lines.append("  (none)")
    for f in summary["failures"]:
        lines.append(f"  {f['id']} → {', '.join(f['labels']) or 'dimension_miss'}")
        for reason in f["reasons"]:
            lines.append(f"      - {reason}")
    lines.append("")
    lines.append("Per-case trajectories:")
    for r in results:
        tools = " → ".join(
            f"{s.tool}({'ok' if s.ok else 'fail'})" for s in r.trajectory.steps
        ) or "(no tools)"
        lines.append(
            f"  {r.case_id}: status={r.trajectory.status} term={r.trajectory.termination} | {tools}"
        )
    return "\n".join(lines)


# Re-export for tests
__all__ = [
    "run_case",
    "run_suite",
    "format_report",
    "Trajectory",
    "score_case",
]
