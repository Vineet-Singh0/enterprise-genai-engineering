#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3"]
# ///
"""Async-capable stdlib-style runner for LAB-04 (uses verified mcp SDK)."""

from __future__ import annotations

import asyncio
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from mcp import Client

from src.client_ops import call, list_tool_names
from src.server import mcp as server


async def test_tool_registration_and_discovery() -> None:
    async with Client(server) as client:
        names = await list_tool_names(client)
    assert "lookup_policy" in names
    assert "add" in names
    assert "boom" in names
    assert "not_exposed" not in names


async def test_successful_invocation() -> None:
    async with Client(server) as client:
        outcome = await call(client, "lookup_policy", {"key": "vpn"})
    assert outcome.ok is True
    assert "MFA" in outcome.text


async def test_unknown_capability() -> None:
    async with Client(server) as client:
        outcome = await call(client, "not_exposed", {})
    assert outcome.ok is False
    assert "Unknown tool" in outcome.text or "unknown" in outcome.text.lower()


async def test_invalid_input() -> None:
    async with Client(server) as client:
        outcome = await call(client, "add", {"a": "not-an-int"})
    assert outcome.ok is False
    assert outcome.text  # validation/error text present


async def test_server_side_failure() -> None:
    async with Client(server) as client:
        outcome = await call(client, "boom", {"message": "fail-now"})
    assert outcome.ok is False
    assert "fail-now" in outcome.text


async def test_add_structured_result() -> None:
    async with Client(server) as client:
        outcome = await call(client, "add", {"a": 2, "b": 3})
    assert outcome.ok is True
    assert outcome.structured is not None
    assert outcome.structured.get("result") == 5


def main() -> int:
    tests = [
        test_tool_registration_and_discovery,
        test_successful_invocation,
        test_unknown_capability,
        test_invalid_input,
        test_server_side_failure,
        test_add_structured_result,
    ]
    failed = 0
    for fn in tests:
        try:
            asyncio.run(fn())
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
