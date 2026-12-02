from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class AgentState:
    """
    State = current execution/session/workflow condition (AGT-04).

    This is NOT context and NOT memory.
    """

    task: str
    status: str = "running"  # running | awaiting_approval | completed | terminated_*
    step: int = 0
    observations: list[dict[str, Any]] = field(default_factory=list)
    pending_action: dict[str, Any] | None = None
    approval_required: bool = False
    approval_result: str | None = None  # approved | rejected | timeout | None
    termination_reason: str | None = None
    last_tool: str | None = None
    last_ok: bool | None = None
    completed_tools: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AgentState:
        return cls(**data)


@dataclass
class StepContext:
    """
    Context = information assembled for a particular execution step (AGT-04).

    Ephemeral view used by the decision policy for *this* step only.
    """

    task: str
    step: int
    status: str
    last_observation: dict[str, Any] | None
    pending_action: dict[str, Any] | None
    approval_result: str | None
    retained_profile: dict[str, Any] | None
    retained_draft: dict[str, Any] | None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class MemoryStore:
    """
    Memory = information intentionally retained for future use (AGT-04).

    Tiny lab store — not a production memory system.
    """

    customer_profile: dict[str, Any] | None = None
    refund_draft: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MemoryStore:
        return cls(**data)


def assemble_context(state: AgentState, memory: MemoryStore) -> StepContext:
    last_obs = state.observations[-1] if state.observations else None
    return StepContext(
        task=state.task,
        step=state.step,
        status=state.status,
        last_observation=last_obs,
        pending_action=state.pending_action,
        approval_result=state.approval_result,
        retained_profile=memory.customer_profile,
        retained_draft=memory.refund_draft,
    )
