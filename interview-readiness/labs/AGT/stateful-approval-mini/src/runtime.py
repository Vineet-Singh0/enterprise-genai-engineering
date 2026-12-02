from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

from .checkpoint import load_checkpoint, save_checkpoint
from .policy import Decision, decide
from .state import AgentState, MemoryStore, assemble_context
from .tools import HIGH_RISK_TOOLS, TOOL_HANDLERS


ApprovalChoice = Literal["approved", "rejected", "timeout"]


@dataclass
class RunResult:
    state: AgentState
    memory: MemoryStore
    checkpoint_path: Path | None = None


class StatefulRuntime:
    """
    Framework-free stateful runtime with an approval boundary.

    Flow: decide → (maybe) tool → observe → update state/memory →
          pause for approval OR continue OR terminate.
    """

    def __init__(
        self,
        checkpoint_dir: Path,
        *,
        max_steps: int = 8,
    ) -> None:
        self.checkpoint_dir = checkpoint_dir
        self.max_steps = max_steps

    def _ckpt_path(self, run_id: str) -> Path:
        return self.checkpoint_dir / f"{run_id}.json"

    def _invoke(self, tool: str, args: dict[str, Any]) -> dict[str, Any]:
        if tool not in TOOL_HANDLERS:
            return {"ok": False, "error": "unknown_tool", "data": {}}
        try:
            data = TOOL_HANDLERS[tool](args)
            return {"ok": True, "error": None, "data": data, "tool": tool}
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "error": f"execution_error: {exc}", "data": {}, "tool": tool}

    def _apply_observation(
        self,
        state: AgentState,
        memory: MemoryStore,
        obs: dict[str, Any],
    ) -> None:
        state.observations.append(obs)
        state.last_tool = obs.get("tool")
        state.last_ok = bool(obs.get("ok"))
        if obs.get("ok") and obs.get("tool"):
            state.completed_tools.append(str(obs["tool"]))
        data = obs.get("data") or {}
        if obs.get("tool") == "lookup_customer" and obs.get("ok"):
            memory.customer_profile = dict(data)
        if obs.get("tool") == "prepare_refund" and obs.get("ok"):
            memory.refund_draft = dict(data)
        if obs.get("tool") == "send_refund" and obs.get("ok"):
            # Clear pending after successful high-risk execution.
            state.pending_action = None
            state.approval_required = False

    def run_until_pause_or_done(
        self,
        task: str,
        run_id: str = "demo",
        *,
        state: AgentState | None = None,
        memory: MemoryStore | None = None,
    ) -> RunResult:
        state = state or AgentState(task=task)
        memory = memory or MemoryStore()

        while state.step < self.max_steps and state.status == "running":
            ctx = assemble_context(state, memory)
            decision = decide(ctx)
            state.step += 1

            if decision.kind == "finish":
                state.status = (
                    "terminated_rejected"
                    if decision.reason == "stop_on_rejection"
                    else "terminated_approval_timeout"
                    if decision.reason == "stop_on_approval_timeout"
                    else "completed"
                )
                state.termination_reason = decision.reason
                break

            if decision.kind == "await_approval":
                # Propose high-risk action; do NOT execute it yet.
                state.pending_action = {
                    "tool": decision.tool,
                    "args": dict(decision.args or {}),
                    "reason": decision.reason,
                }
                state.approval_required = True
                state.approval_result = None
                state.status = "awaiting_approval"
                path = save_checkpoint(self._ckpt_path(run_id), state, memory)
                return RunResult(state=state, memory=memory, checkpoint_path=path)

            assert decision.tool is not None
            # Hard gate: never execute high-risk tools without approval_result=approved.
            if decision.tool in HIGH_RISK_TOOLS and state.approval_result != "approved":
                state.status = "terminated_policy_violation"
                state.termination_reason = "blocked_high_risk_without_approval"
                break

            obs = self._invoke(decision.tool, dict(decision.args or {}))
            self._apply_observation(state, memory, obs)

            # After successful approved send, finish.
            if decision.tool == "send_refund" and obs.get("ok"):
                state.status = "completed"
                state.termination_reason = "refund_sent"
                break

        if state.status == "running":
            state.status = "budget_exhausted"
            state.termination_reason = "max_steps"

        path = save_checkpoint(self._ckpt_path(run_id), state, memory)
        return RunResult(state=state, memory=memory, checkpoint_path=path)

    def apply_approval(self, run_id: str, choice: ApprovalChoice) -> RunResult:
        path = self._ckpt_path(run_id)
        state, memory = load_checkpoint(path)
        if state.status != "awaiting_approval":
            raise RuntimeError(f"run {run_id} is not awaiting approval (status={state.status})")
        if not state.pending_action:
            raise RuntimeError("no pending_action to approve")

        state.approval_result = choice
        if choice == "approved":
            state.status = "running"
            # Resume from preserved state — does not restart completed tools.
            return self.run_until_pause_or_done(
                state.task, run_id=run_id, state=state, memory=memory
            )

        # rejected / timeout: do not execute pending high-risk action.
        state.status = "running"
        # One more decide() tick will finish with rejection/timeout reason.
        return self.run_until_pause_or_done(
            state.task, run_id=run_id, state=state, memory=memory
        )

    def load(self, run_id: str) -> tuple[AgentState, MemoryStore]:
        return load_checkpoint(self._ckpt_path(run_id))
