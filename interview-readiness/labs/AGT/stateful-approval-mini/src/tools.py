from __future__ import annotations

from typing import Any


CUSTOMERS = {
    "c-100": {"name": "Ada", "plan": "pro", "balance": 42.0},
    "c-200": {"name": "Ben", "plan": "basic", "balance": 10.0},
}


def lookup_customer(args: dict[str, Any]) -> dict[str, Any]:
    cid = str(args["customer_id"])
    if cid not in CUSTOMERS:
        raise KeyError(f"unknown customer: {cid}")
    return dict(CUSTOMERS[cid], customer_id=cid)


def prepare_refund(args: dict[str, Any]) -> dict[str, Any]:
    amount = float(args["amount"])
    if amount <= 0:
        raise ValueError("amount must be positive")
    return {
        "draft_id": f"draft-{args['customer_id']}-{int(amount)}",
        "customer_id": args["customer_id"],
        "amount": amount,
        "status": "prepared",
    }


def send_refund(args: dict[str, Any]) -> dict[str, Any]:
    """High-risk side-effecting action — must be approval-gated."""
    return {
        "refund_id": f"rf-{args['draft_id']}",
        "customer_id": args["customer_id"],
        "amount": float(args["amount"]),
        "status": "sent",
    }


TOOL_HANDLERS = {
    "lookup_customer": lookup_customer,
    "prepare_refund": prepare_refund,
    "send_refund": send_refund,
}

HIGH_RISK_TOOLS = frozenset({"send_refund"})
