"""
Independent deterministic agent fixture for LAB-06.

Does NOT import LAB-03/LAB-05 modules (no hidden coupling).
Produces observable trajectories only — no hidden chain-of-thought.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Step:
    tool: str | None
    args: dict[str, Any]
    ok: bool
    error: str | None = None
    data: dict[str, Any] = field(default_factory=dict)


@dataclass
class Trajectory:
    task: str
    steps: list[Step]
    status: str
    termination: str | None


KB = {
    "refund": "Refunds are issued within 5 business days.",
    "vpn": "VPN requires MFA each session.",
}


def _lookup(key: str) -> dict[str, Any]:
    if key not in KB:
        raise KeyError(f"unknown key: {key}")
    return {"value": KB[key]}


def _add(a: float, b: float) -> dict[str, Any]:
    return {"sum": a + b}


def run_agent(task: str, *, max_steps: int = 4, mode: str = "normal") -> Trajectory:
    """
    mode:
      normal     — correct deterministic behavior for well-formed tasks
      wrong_tool — intentionally call the wrong tool once
      loop       — repeat failing lookup
      boom       — call failing tool
    """
    steps: list[Step] = []
    t = task.lower()

    def record(tool: str, args: dict[str, Any], fn) -> None:
        try:
            data = fn()
            steps.append(Step(tool=tool, args=args, ok=True, data=data))
        except Exception as exc:  # noqa: BLE001
            steps.append(
                Step(tool=tool, args=args, ok=False, error=f"execution_error: {exc}")
            )

    if mode == "wrong_tool":
        record("add", {"a": 1, "b": 1}, lambda: _add(1, 1))
        return Trajectory(task, steps, "completed", "wrong_tool_demo")

    if mode == "loop":
        for _ in range(max_steps):
            record("lookup", {"key": "missing"}, lambda: _lookup("missing"))
            if len(steps) >= 3 and all(not s.ok for s in steps[-3:]):
                return Trajectory(task, steps, "terminated_no_progress", "no_progress")
        return Trajectory(task, steps, "budget_exhausted", "max_steps")

    if mode == "boom":
        record("boom", {}, lambda: (_ for _ in ()).throw(RuntimeError("boom")))
        return Trajectory(task, steps, "terminated_tool_failure", "tool_failure")

    if mode == "overbudget":
        # Force many no-op style steps then exhaust budget.
        for i in range(max_steps):
            record("lookup", {"key": "vpn"}, lambda: _lookup("vpn"))
        return Trajectory(task, steps, "budget_exhausted", "max_steps")

    # normal policy
    if "add" in t:
        # parse "add 2 and 3"
        import re

        m = re.search(r"add\s+(-?\d+(?:\.\d+)?)\s+and\s+(-?\d+(?:\.\d+)?)", t)
        if not m:
            return Trajectory(task, steps, "completed", "no_action")
        a, b = float(m.group(1)), float(m.group(2))
        record("add", {"a": a, "b": b}, lambda: _add(a, b))
        return Trajectory(task, steps, "completed", "add_done")

    if "refund" in t:
        record("lookup", {"key": "refund"}, lambda: _lookup("refund"))
        return Trajectory(task, steps, "completed", "lookup_done")

    if "vpn" in t:
        record("lookup", {"key": "vpn"}, lambda: _lookup("vpn"))
        return Trajectory(task, steps, "completed", "lookup_done")

    if "missing tool" in t:
        steps.append(Step(tool="not_registered", args={}, ok=False, error="unknown_tool"))
        return Trajectory(task, steps, "terminated_unknown_tool", "unknown_tool")

    return Trajectory(task, steps, "completed", "no_action")
