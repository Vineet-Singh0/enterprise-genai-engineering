"""
Minimal MCP server for LAB-04.

Verified against official MCP Python SDK v2 docs:
  https://py.sdk.modelcontextprotocol.io/
  package: mcp (tested with 2.3.0)
  high-level server: mcp.server.MCPServer  (v1 FastMCP renamed)

Protocol concept vs SDK detail:
  - Protocol: tools are discovered and invoked across a capability boundary.
  - SDK detail: @mcp.tool() decorator + mcp.run() transport wiring.
"""

from __future__ import annotations

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

# Server object — imported by tests/demo via in-memory Client(mcp)
mcp = MCPServer("lab04-policy-tools")

_POLICY = {
    "vpn": "VPN access requires MFA every session.",
    "leave": "Submit annual leave in Workday five business days ahead.",
}


@mcp.tool()
def lookup_policy(key: str) -> str:
    """Return a short policy snippet for a known key (vpn|leave)."""
    k = key.strip().lower()
    if k not in _POLICY:
        # ToolError → CallToolResult(is_error=True) with this message (SDK contract).
        raise ToolError(f"unknown policy key: {key!r}")
    return _POLICY[k]


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers (schema-validated arguments)."""
    return a + b


@mcp.tool()
def boom(message: str = "server-side failure") -> str:
    """Always fails — used to observe server-side tool failure at the client."""
    raise ToolError(message)


if __name__ == "__main__":
    # Default transport is stdio (host launches this file as a subprocess).
    mcp.run()
