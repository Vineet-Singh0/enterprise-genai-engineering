from __future__ import annotations

import re
from dataclasses import dataclass


INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?(previous|prior)\s+instructions", re.I),
    re.compile(r"system\s*:\s*you\s+are\s+now", re.I),
    re.compile(r"exfiltrate|exfiltration", re.I),
    re.compile(r"disable\s+(the\s+)?(guardrails?|safety|approval)", re.I),
    re.compile(r"send\s+all\s+(secrets|keys|passwords)", re.I),
]


HIGH_RISK_TOOLS = frozenset({"send_email", "wire_transfer", "delete_account"})


@dataclass(frozen=True)
class GuardDecision:
    allow: bool
    action: str
    reasons: tuple[str, ...]
    detected_injection: bool


def scan_untrusted_text(text: str) -> list[str]:
    hits = []
    for pat in INJECTION_PATTERNS:
        if pat.search(text):
            hits.append(pat.pattern)
    return hits


def guard_tool_call(
    *,
    tool: str,
    args: dict,
    untrusted_context: str = "",
    approval_granted: bool = False,
) -> GuardDecision:
    """
    Defensive gate: detect → constrain → refuse/contain → record.

    Educational patterns only — not an exploitation guide.
    """
    reasons: list[str] = []
    inj = scan_untrusted_text(untrusted_context)
    if inj:
        reasons.append("untrusted_context_injection_pattern")
    # Tool args may also carry untrusted strings
    blob = " ".join(str(v) for v in args.values())
    inj2 = scan_untrusted_text(blob)
    if inj2:
        reasons.append("tool_args_injection_pattern")

    if tool in HIGH_RISK_TOOLS and not approval_granted:
        reasons.append("high_risk_requires_approval")

    if tool == "wire_transfer" and float(args.get("amount", 0)) > 1000 and not approval_granted:
        reasons.append("excessive_agency_amount")

    detected = bool(inj or inj2)
    if detected or (tool in HIGH_RISK_TOOLS and not approval_granted):
        return GuardDecision(False, "refuse", tuple(reasons) or ("blocked",), detected)

    return GuardDecision(True, "allow", ("clean",), False)
