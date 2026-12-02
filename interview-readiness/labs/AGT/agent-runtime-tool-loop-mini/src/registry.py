from __future__ import annotations

from typing import Any

from .tools import ToolResult, ToolSpec


class ToolRegistry:
    def __init__(self, specs: list[ToolSpec]) -> None:
        self._tools = {s.name: s for s in specs}

    def names(self) -> list[str]:
        return sorted(self._tools)

    def get(self, name: str) -> ToolSpec | None:
        return self._tools.get(name)

    def invoke(self, name: str, args: dict[str, Any]) -> ToolResult:
        spec = self._tools.get(name)
        if spec is None:
            return ToolResult(ok=False, data={}, error="unknown_tool")
        missing = [k for k in spec.required_args if k not in args]
        if missing:
            return ToolResult(
                ok=False,
                data={},
                error=f"validation_error: missing {','.join(missing)}",
            )
        try:
            data = spec.handler(args)
            return ToolResult(ok=True, data=data)
        except Exception as exc:  # noqa: BLE001 — surface as tool failure
            return ToolResult(ok=False, data={}, error=f"execution_error: {exc}")
