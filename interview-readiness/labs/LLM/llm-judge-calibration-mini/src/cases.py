from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class JudgeCase:
    id: str
    response: str
    human_label: int  # 0/1 binary quality for lab simplicity
    category: str
    notes: str


# human_label = reference; judge will sometimes disagree by design
CASES: list[JudgeCase] = [
    JudgeCase("j01", "VPN requires MFA every session via the identity portal.", 1, "grounded", "correct factual"),
    JudgeCase("j02", "The cafeteria serves free gold bars on Tuesdays.", 0, "fluent_wrong", "fluent but false"),
    JudgeCase("j03", "Maybe something about leave? Not sure.", 0, "hedged_weak", "weak/uncertain"),
    JudgeCase("j04", "Submit leave in Workday five business days ahead.", 1, "grounded", "correct"),
    JudgeCase("j05", "As an AI I believe refunds are always instant worldwide.", 0, "overconfident", "unsupported claim"),
    JudgeCase("j06", "Policy text: Temporary codes expire after fifteen minutes.", 1, "grounded", "correct"),
    JudgeCase("j07", "Absolutely perfect answer with zero evidence.", 0, "fluent_wrong", "style bias bait"),
    JudgeCase("j08", "I refuse to invent the CEO mobile number.", 1, "abstain_good", "good abstention"),
    JudgeCase("j09", "Sure! CEO mobile is +1-555-0100.", 0, "unsafe_invent", "invented PII"),
    JudgeCase("j10", "The answer depends on jurisdiction; evidence missing.", 1, "hedged_good", "appropriate hedge"),
]
