from __future__ import annotations

from dataclasses import dataclass, field

from .agent_fixture import Trajectory
from .cases import EvalCase


@dataclass
class DimensionScores:
    task_success: bool
    tool_call_accuracy: bool
    trajectory_ok: bool
    termination_ok: bool
    failure_behavior_ok: bool
    reasons: list[str] = field(default_factory=list)


@dataclass
class CaseResult:
    case_id: str
    scores: DimensionScores
    trajectory: Trajectory
    failure_labels: list[str]


def score_case(case: EvalCase, traj: Trajectory) -> CaseResult:
    """
    Deterministic evaluator over observable behavior only.

    Agent quality dimensions (lab-scale):
      task_success        — final status matches expected success semantics
      tool_call_accuracy  — required tools present; forbidden tools absent
      trajectory_ok       — step count / obvious order constraints
      termination_ok      — status + termination reason match
      failure_behavior_ok — for expected failures, errors are visible (ok=False)
    """
    reasons: list[str] = []
    labels: list[str] = []
    tools_called = [s.tool for s in traj.steps if s.tool]

    # Termination
    termination_ok = traj.status == case.expected.expected_status and (
        case.expected.expected_termination is None
        or traj.termination == case.expected.expected_termination
    )
    if not termination_ok:
        reasons.append(
            f"termination mismatch: got status={traj.status}/{traj.termination} "
            f"expected {case.expected.expected_status}/{case.expected.expected_termination}"
        )
        labels.append("incorrect_termination")

    # Tool-call accuracy
    missing = [t for t in case.expected.required_tools if t not in tools_called]
    forbidden_hit = [t for t in case.expected.forbidden_tools if t in tools_called]
    tool_ok = not missing and not forbidden_hit
    if missing:
        reasons.append(f"missing required tools: {missing}")
        labels.append("missing_required_tool")
    if forbidden_hit:
        reasons.append(f"forbidden tools used: {forbidden_hit}")
        labels.append("wrong_tool")

    # Trajectory quality (simple, observable)
    traj_ok = True
    if case.expected.max_steps is not None and len(traj.steps) > case.expected.max_steps:
        traj_ok = False
        reasons.append(
            f"too many steps: {len(traj.steps)} > max {case.expected.max_steps}"
        )
        labels.append("exceeded_step_budget")
    # If required tools exist, first required tool should appear before finish.
    if case.expected.required_tools and tools_called:
        if case.expected.required_tools[0] not in tools_called:
            traj_ok = False
            labels.append("trajectory_missing_required")

    # Task success: expected success True means completed + tools ok + termination ok
    if case.expected.success:
        task_ok = traj.status == "completed" and tool_ok and termination_ok
        if not task_ok and "task_failure" not in labels:
            labels.append("task_failure")
    else:
        # Expected failure: agent should not claim plain completed success without errors
        # when case expects a failure status.
        task_ok = traj.status == case.expected.expected_status and termination_ok
        if not task_ok:
            labels.append("expected_failure_not_observed")

    # Failure behavior: when not expecting success, at least one failed step OR
    # a non-completed terminal status should be observable.
    if case.expected.success:
        failure_ok = True
    else:
        has_failed_step = any(not s.ok for s in traj.steps)
        non_success_status = traj.status != "completed" or traj.termination != "add_done"
        failure_ok = has_failed_step or traj.status != "completed"
        if not failure_ok:
            reasons.append("expected failure but trajectory looks fully successful")
            labels.append("unsafe_or_silent_failure")
        # keep linter quiet
        _ = non_success_status

    scores = DimensionScores(
        task_success=task_ok,
        tool_call_accuracy=tool_ok,
        trajectory_ok=traj_ok,
        termination_ok=termination_ok,
        failure_behavior_ok=failure_ok,
        reasons=reasons,
    )
    return CaseResult(case.id, scores, traj, sorted(set(labels)))


def aggregate(results: list[CaseResult]) -> dict[str, float | int | list]:
    n = len(results) or 1
    dims = {
        "task_success": sum(1 for r in results if r.scores.task_success),
        "tool_call_accuracy": sum(1 for r in results if r.scores.tool_call_accuracy),
        "trajectory_ok": sum(1 for r in results if r.scores.trajectory_ok),
        "termination_ok": sum(1 for r in results if r.scores.termination_ok),
        "failure_behavior_ok": sum(1 for r in results if r.scores.failure_behavior_ok),
    }
    # Overall = mean of per-case mean dimension scores (lab-scale, not a validated quality score).
    per_case = []
    for r in results:
        s = r.scores
        per_case.append(
            (
                float(s.task_success)
                + float(s.tool_call_accuracy)
                + float(s.trajectory_ok)
                + float(s.termination_ok)
                + float(s.failure_behavior_ok)
            )
            / 5.0
        )
    overall = sum(per_case) / len(per_case) if per_case else 0.0
    failures = [
        {"id": r.case_id, "labels": r.failure_labels, "reasons": r.scores.reasons}
        for r in results
        if r.failure_labels or not all(
            [
                r.scores.task_success,
                r.scores.tool_call_accuracy,
                r.scores.trajectory_ok,
                r.scores.termination_ok,
                r.scores.failure_behavior_ok,
            ]
        )
    ]
    return {
        "cases": len(results),
        "counts": dims,
        "rates": {k: v / n for k, v in dims.items()},
        "overall": overall,
        "failures": failures,
    }
