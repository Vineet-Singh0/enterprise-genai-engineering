from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from .state import StepContext
from .tools import HIGH_RISK_TOOLS


@dataclass(frozen=True)
class Decision:
    kind: str  # act | await_approval | finish
    tool: str | None = None
    args: dict[str, Any] | None = None
    reason: str = ""


_AMOUNT = re.compile(r"refund\s+(\d+(?:\.\d+)?)", re.I)
_CUSTOMER = re.compile(r"customer\s+(c-\d+)", re.I)


def decide(ctx: StepContext) -> Decision:
    """
    Deterministic teaching substitute for model-driven decisions.

    Demonstrates state/approval/resume mechanics — NOT equivalent to an LLM agent.
    """
    if ctx.approval_result == "rejected":
        return Decision(kind="finish", reason="stop_on_rejection")
    if ctx.approval_result == "timeout":
        return Decision(kind="finish", reason="stop_on_approval_timeout")

    # After approval, execute the pending high-risk action exactly once.
    if ctx.approval_result == "approved" and ctx.pending_action:
        pa = ctx.pending_action
        return Decision(
            kind="act",
            tool=pa["tool"],
            args=dict(pa["args"]),
            reason="resume_approved_action",
        )

    if ctx.status == "awaiting_approval" and not ctx.approval_result:
        return Decision(kind="await_approval", reason="waiting_for_human")

    task = ctx.task
    amount_m = _AMOUNT.search(task)
    cust_m = _CUSTOMER.search(task)
    amount = float(amount_m.group(1)) if amount_m else 25.0
    customer_id = cust_m.group(1) if cust_m else "c-100"

    # Step plan driven by what memory already retained.
    if ctx.retained_profile is None:
        return Decision(
            kind="act",
            tool="lookup_customer",
            args={"customer_id": customer_id},
            reason="need_profile",
        )

    if ctx.retained_draft is None:
        return Decision(
            kind="act",
            tool="prepare_refund",
            args={"customer_id": customer_id, "amount": amount},
            reason="need_draft",
        )

    # High-risk: propose send_refund but do not auto-execute.
    draft = ctx.retained_draft
    pending = {
        "tool": "send_refund",
        "args": {
            "draft_id": draft["draft_id"],
            "customer_id": draft["customer_id"],
            "amount": draft["amount"],
        },
    }
    assert pending["tool"] in HIGH_RISK_TOOLS
    return Decision(
        kind="await_approval",
        tool=pending["tool"],
        args=pending["args"],
        reason="high_risk_requires_approval",
    )
