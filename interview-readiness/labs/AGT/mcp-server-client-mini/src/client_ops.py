"""
Client-side helpers for LAB-04.

Verified MCP Python SDK v2 Client API:
  from mcp import Client
  async with Client(server_or_stdio_params) as client:
      await client.list_tools()
      await client.call_tool(name, arguments)

In-memory form Client(mcp) is documented for tests:
  https://py.sdk.modelcontextprotocol.io/get-started/testing/
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from mcp import Client
from mcp.server import MCPServer


@dataclass(frozen=True)
class CallOutcome:
    ok: bool
    text: str
    structured: dict[str, Any] | None
    tool: str


def _text_of(result: Any) -> str:
    content = getattr(result, "content", None) or []
    parts: list[str] = []
    for block in content:
        text = getattr(block, "text", None)
        if text is not None:
            parts.append(str(text))
    return "\n".join(parts)


async def list_tool_names(client: Client) -> list[str]:
    listed = await client.list_tools()
    return sorted(t.name for t in listed.tools)


async def call(client: Client, name: str, arguments: dict[str, Any]) -> CallOutcome:
    result = await client.call_tool(name, arguments)
    # SDK v2 uses snake_case on CallToolResult (is_error, structured_content).
    is_error = bool(getattr(result, "is_error", False))
    structured = getattr(result, "structured_content", None)
    return CallOutcome(
        ok=not is_error,
        text=_text_of(result),
        structured=structured if isinstance(structured, dict) else None,
        tool=name,
    )


async def run_scenarios(server: MCPServer) -> dict[str, Any]:
    """
    Deterministic in-memory scenarios (no subprocess, no network).

    Returns a JSON-serializable report of measured outcomes.
    """
    report: dict[str, Any] = {}
    async with Client(server) as client:
        names = await list_tool_names(client)
        report["discovered_tools"] = names

        ok = await call(client, "lookup_policy", {"key": "vpn"})
        report["success"] = {
            "ok": ok.ok,
            "text": ok.text,
            "structured": ok.structured,
        }

        unknown = await call(client, "not_exposed", {})
        report["unknown_tool"] = {"ok": unknown.ok, "text": unknown.text}

        bad_args = await call(client, "add", {"a": "x"})
        report["invalid_input"] = {"ok": bad_args.ok, "text": bad_args.text[:240]}

        failed = await call(client, "boom", {"message": "lab demo boom"})
        report["server_failure"] = {"ok": failed.ok, "text": failed.text}

        # Capability boundary: client can only call exposed tools.
        report["capability_boundary"] = {
            "exposed": names,
            "unexposed_call_failed": unknown.ok is False,
        }
    return report
