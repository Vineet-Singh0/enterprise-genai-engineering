from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    required_args: tuple[str, ...]
    side_effecting: bool
    handler: Callable[[dict[str, Any]], dict[str, Any]]


@dataclass(frozen=True)
class ToolResult:
    ok: bool
    data: dict[str, Any]
    error: str | None = None


def tool_add(args: dict[str, Any]) -> dict[str, Any]:
    return {"sum": float(args["a"]) + float(args["b"])}


def tool_lookup(args: dict[str, Any]) -> dict[str, Any]:
    kb = {
        "vpn": "VPN requires MFA via the identity portal.",
        "leave": "Submit leave in Workday five business days ahead.",
    }
    key = str(args["key"]).lower()
    if key not in kb:
        raise KeyError(f"unknown key: {key}")
    return {"value": kb[key]}


def tool_charge(args: dict[str, Any]) -> dict[str, Any]:
    # Side-effecting demo tool — not a real payment system.
    amount = float(args["amount"])
    if amount <= 0:
        raise ValueError("amount must be positive")
    return {"charged": amount, "status": "accepted"}


def tool_boom(args: dict[str, Any]) -> dict[str, Any]:
    """Valid registered tool that always fails — Scenario D."""
    raise RuntimeError(str(args.get("message") or "intentional tool failure"))


DEFAULT_TOOLS: list[ToolSpec] = [
    ToolSpec("add", "Add two numbers", ("a", "b"), False, tool_add),
    ToolSpec("lookup", "Lookup a policy snippet", ("key",), False, tool_lookup),
    ToolSpec("charge", "Demo side-effecting charge", ("amount",), True, tool_charge),
    ToolSpec("boom", "Always fails (lab Scenario D)", (), False, tool_boom),
]
