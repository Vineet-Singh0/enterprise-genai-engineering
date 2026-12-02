from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Action:
    tool: str
    args: dict[str, Any]


@dataclass(frozen=True)
class Decision:
    kind: str  # "act" | "finish"
    action: Action | None = None
    reason: str = ""


_ADD = re.compile(r"add\s+(-?\d+(?:\.\d+)?)\s+(?:and|to|\+)\s*(-?\d+(?:\.\d+)?)", re.I)
_LOOKUP = re.compile(r"\b(vpn|leave)\b", re.I)
_CHARGE = re.compile(r"charge\s+(\d+(?:\.\d+)?)", re.I)


def decide(goal: str, step: int, last_error: str | None) -> Decision:
    """
    Deterministic rule-based decision policy (NOT an LLM).

    Teaching substitute for decision-making so the lab can exercise runtime
    controls without an API key. This is not equivalent to an LLM agent.
    """
    g = goal.lower()

    # Bounded failure policies after observed tool errors.
    if last_error == "unknown_tool":
        return Decision(kind="finish", reason="stop_on_unknown_tool")
    if last_error == "execution_error" and "force tool failure" in g:
        return Decision(kind="finish", reason="stop_on_tool_failure")
    if last_error == "validation_error":
        return Decision(kind="finish", reason="stop_on_validation_error")

    if m := _ADD.search(goal):
        if step == 0:
            return Decision(
                kind="act",
                action=Action("add", {"a": float(m.group(1)), "b": float(m.group(2))}),
                reason="parse_add",
            )
        return Decision(kind="finish", reason="add_done")

    if m := _CHARGE.search(goal):
        if step == 0:
            return Decision(
                kind="act",
                action=Action("charge", {"amount": float(m.group(1))}),
                reason="parse_charge",
            )
        return Decision(kind="finish", reason="charge_done")

    if m := _LOOKUP.search(goal):
        if step == 0:
            return Decision(
                kind="act",
                action=Action("lookup", {"key": m.group(1).lower()}),
                reason="parse_lookup",
            )
        return Decision(kind="finish", reason="lookup_done")

    # Scenario B — unknown tool
    if "use missing tool" in g:
        if step == 0:
            return Decision(
                kind="act",
                action=Action("not_registered", {}),
                reason="forced_unknown",
            )
        return Decision(kind="finish", reason="after_unknown")

    # Scenario D — registered tool that fails
    if "force tool failure" in g:
        if step == 0:
            return Decision(
                kind="act",
                action=Action("boom", {"message": "lab demo failure"}),
                reason="forced_tool_failure",
            )
        return Decision(kind="finish", reason="after_tool_failure")

    # Scenario C — no-progress / loop
    if "loop forever" in g:
        return Decision(
            kind="act",
            action=Action("lookup", {"key": "missing"}),
            reason="forced_loop",
        )

    return Decision(kind="finish", reason="no_action")
