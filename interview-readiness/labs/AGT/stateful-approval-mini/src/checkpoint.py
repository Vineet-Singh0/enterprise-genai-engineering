from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .state import AgentState, MemoryStore


def save_checkpoint(
    path: Path,
    state: AgentState,
    memory: MemoryStore,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "state": state.to_dict(),
        "memory": memory.to_dict(),
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return path


def load_checkpoint(path: Path) -> tuple[AgentState, MemoryStore]:
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return AgentState.from_dict(data["state"]), MemoryStore.from_dict(data["memory"])
