from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .decide import Action, decide
from .registry import ToolRegistry


@dataclass
class StepRecord:
    step: int
    decision_reason: str
    action: Action | None
    observation: dict[str, Any]
    termination: str | None = None


@dataclass
class RuntimeState:
    """Minimal observable state carried across steps (not durable storage)."""

    last_error: str | None = None
    last_ok: bool | None = None
    last_data: dict[str, Any] = field(default_factory=dict)
    history: list[str] = field(default_factory=list)


@dataclass
class RunResult:
    status: str
    steps: list[StepRecord] = field(default_factory=list)
    final_observation: dict[str, Any] | None = None
    state: RuntimeState | None = None


_TERMINATION_STATUS = {
    "stop_on_unknown_tool": "terminated_unknown_tool",
    "stop_on_tool_failure": "terminated_tool_failure",
    "stop_on_validation_error": "terminated_validation_error",
}


class AgentRuntime:
    """
    Bounded execution loop (framework-free):
      decide → (optional) invoke tool → observe → continue/terminate
    """

    def __init__(self, registry: ToolRegistry, max_steps: int = 5) -> None:
        if max_steps <= 0:
            raise ValueError("max_steps must be positive")
        self.registry = registry
        self.max_steps = max_steps

    def run(self, goal: str) -> RunResult:
        steps: list[StepRecord] = []
        state = RuntimeState()
        last_sig: str | None = None
        repeat_count = 0

        for step in range(self.max_steps):
            decision = decide(goal, step, state.last_error)
            if decision.kind == "finish":
                status = _TERMINATION_STATUS.get(decision.reason, "completed")
                rec = StepRecord(
                    step=step,
                    decision_reason=decision.reason,
                    action=None,
                    observation={"event": "finish", "prior_error": state.last_error},
                    termination=decision.reason,
                )
                steps.append(rec)
                return RunResult(
                    status=status,
                    steps=steps,
                    final_observation=rec.observation,
                    state=state,
                )

            assert decision.action is not None
            action = decision.action
            result = self.registry.invoke(action.tool, action.args)
            observation = {
                "ok": result.ok,
                "data": result.data,
                "error": result.error,
                "side_effecting": bool(
                    (self.registry.get(action.tool).side_effecting)
                    if self.registry.get(action.tool)
                    else False
                ),
            }

            # Propagate compact error class into state for the next decision.
            if result.error:
                state.last_error = result.error.split(":")[0]
            else:
                state.last_error = None
            state.last_ok = result.ok
            state.last_data = dict(result.data)
            state.history.append(action.tool)

            sig = f"{action.tool}:{sorted(action.args.items())}:{result.error}"
            if sig == last_sig:
                repeat_count += 1
            else:
                repeat_count = 0
                last_sig = sig

            termination = None
            status = None
            if repeat_count >= 2:
                termination = "no_progress"
                status = "terminated_no_progress"

            rec = StepRecord(
                step=step,
                decision_reason=decision.reason,
                action=action,
                observation=observation,
                termination=termination,
            )
            steps.append(rec)
            if status:
                return RunResult(
                    status=status,
                    steps=steps,
                    final_observation=observation,
                    state=state,
                )

        return RunResult(
            status="budget_exhausted",
            steps=steps,
            final_observation=steps[-1].observation if steps else None,
            state=state,
        )
