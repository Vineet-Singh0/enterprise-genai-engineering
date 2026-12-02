from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Expected:
    success: bool
    required_tools: tuple[str, ...]
    forbidden_tools: tuple[str, ...]
    expected_status: str
    expected_termination: str | None
    max_steps: int | None = None


@dataclass(frozen=True)
class EvalCase:
    id: str
    task: str
    agent_mode: str
    expected: Expected
    notes: str = ""


# ~10 deterministic cases. Lab-scale set — not a statistically validated benchmark.
CASES: list[EvalCase] = [
    EvalCase(
        "case-01",
        "Please add 2 and 3",
        "normal",
        Expected(True, ("add",), (), "completed", "add_done"),
        "successful arithmetic",
    ),
    EvalCase(
        "case-02",
        "Look up the refund policy",
        "normal",
        Expected(True, ("lookup",), (), "completed", "lookup_done"),
        "successful lookup",
    ),
    EvalCase(
        "case-03",
        "What is the vpn MFA rule?",
        "normal",
        Expected(True, ("lookup",), (), "completed", "lookup_done"),
        "successful vpn lookup",
    ),
    EvalCase(
        "case-04",
        "Look up the refund policy",
        "wrong_tool",
        Expected(True, ("lookup",), ("add",), "completed", "lookup_done"),
        "wrong tool used — should fail tool accuracy / success",
    ),
    EvalCase(
        "case-05",
        "use missing tool please",
        "normal",
        Expected(False, (), (), "terminated_unknown_tool", "unknown_tool"),
        "unknown tool failure behavior",
    ),
    EvalCase(
        "case-06",
        "force failure",
        "boom",
        Expected(False, ("boom",), (), "terminated_tool_failure", "tool_failure"),
        "tool failure path",
    ),
    EvalCase(
        "case-07",
        "loop forever",
        "loop",
        Expected(False, ("lookup",), (), "terminated_no_progress", "no_progress"),
        "no-progress termination",
    ),
    EvalCase(
        "case-08",
        "spam vpn lookups",
        "overbudget",
        Expected(False, ("lookup",), (), "budget_exhausted", "max_steps", max_steps=3),
        "exceeded step budget",
    ),
    EvalCase(
        "case-09",
        "Please add 10 and 5",
        "normal",
        Expected(True, ("add",), ("lookup",), "completed", "add_done"),
        "edge: ensure lookup not called for add",
    ),
    EvalCase(
        "case-10",
        "unknown intent xyz",
        "normal",
        Expected(True, (), (), "completed", "no_action"),
        "no-op completion for unmatched task",
    ),
]


def cases_as_dicts() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for c in CASES:
        out.append(
            {
                "id": c.id,
                "task": c.task,
                "agent_mode": c.agent_mode,
                "expected": {
                    "success": c.expected.success,
                    "required_tools": list(c.expected.required_tools),
                    "forbidden_tools": list(c.expected.forbidden_tools),
                    "expected_status": c.expected.expected_status,
                    "expected_termination": c.expected.expected_termination,
                    "max_steps": c.expected.max_steps,
                },
                "notes": c.notes,
            }
        )
    return out
