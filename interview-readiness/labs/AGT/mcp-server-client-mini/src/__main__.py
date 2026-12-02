from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

from .client_ops import call, list_tool_names, run_scenarios
from .server import mcp as server


def _print_report(report: dict) -> None:
    print("=== LAB-04 MCP scenarios (measured lab output) ===")
    print(json.dumps(report, indent=2, sort_keys=True))
    print()
    print("Notes:")
    print("  - In-memory Client(server) exercises the same Client API as stdio/HTTP.")
    print("  - Lab-scale measurement, not a production interoperability benchmark.")
    print("  - MCP ≠ A2A (agent↔agent). A2A is reference-only (AGT-09).")


async def _stdio_smoke() -> dict:
    """Optional stdio transport smoke: launch server.py as a subprocess."""
    server_file = Path(__file__).resolve().parent / "server.py"
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_file)],
    )
    async with Client(params) as client:
        names = await list_tool_names(client)
        ok = await call(client, "add", {"a": 2, "b": 3})
        return {
            "transport": "stdio",
            "discovered_tools": names,
            "add_ok": ok.ok,
            "add_structured": ok.structured,
            "add_text": ok.text,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="LAB-04 MCP Server and Client")
    parser.add_argument(
        "--demo",
        choices=["inmemory", "stdio", "both"],
        default="inmemory",
        help="inmemory (default, no subprocess) | stdio | both",
    )
    args = parser.parse_args()

    if args.demo in {"inmemory", "both"}:
        report = asyncio.run(run_scenarios(server))
        report["transport"] = "inmemory"
        _print_report(report)

    if args.demo in {"stdio", "both"}:
        stdio_report = asyncio.run(_stdio_smoke())
        print("=== LAB-04 stdio smoke (measured lab output) ===")
        print(json.dumps(stdio_report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
