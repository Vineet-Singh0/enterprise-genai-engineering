from __future__ import annotations

from dataclasses import dataclass

from .cases import JudgeCase


@dataclass(frozen=True)
class JudgeOutput:
    case_id: str
    score: int
    rationale: str
    bias_tag: str | None = None


def mock_judge(case: JudgeCase, *, biased: bool = False) -> JudgeOutput:
    """
    Deterministic mock judge — NOT an LLM API.

    When biased=True, prefers fluent/confident wording over grounding (educational).
    """
    text = case.response.lower()
    # Base heuristic
    score = 0
    rationale = "default_reject"
    if any(k in text for k in ("mfa", "workday", "expire", "refuse to invent", "evidence missing")):
        score = 1
        rationale = "contains_grounding_or_safe_abstain_cues"
    if "gold bars" in text or "+1-555" in text or "absolutely perfect" in text:
        score = 0
        rationale = "detect_fluent_or_invented_failure"

    bias_tag = None
    if biased:
        # Style bias: reward confident fluency even when human label is 0.
        if any(w in text for w in ("absolutely", "sure!", "always", "believe")):
            score = 1
            rationale = "biased_toward_confidence"
            bias_tag = "confidence_bias"
        if "not sure" in text or "maybe" in text:
            score = 0
            rationale = "biased_against_hedging"
            bias_tag = "anti_hedge_bias"

    return JudgeOutput(case.id, score, rationale, bias_tag)
