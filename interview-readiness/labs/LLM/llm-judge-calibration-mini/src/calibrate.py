from __future__ import annotations

from dataclasses import dataclass

from .cases import CASES, JudgeCase
from .judge import JudgeOutput, mock_judge


@dataclass
class CaseCompare:
    case_id: str
    human: int
    judge: int
    agree: bool
    category: str
    error_type: str | None
    rationale: str
    bias_tag: str | None


def classify_error(human: int, judge: int) -> str | None:
    if human == judge:
        return None
    if human == 0 and judge == 1:
        return "false_positive"
    if human == 1 and judge == 0:
        return "false_negative"
    return "disagreement"


def run_calibration(*, biased: bool = False, cases: list[JudgeCase] | None = None) -> dict:
    cases = cases or CASES
    rows: list[CaseCompare] = []
    for c in cases:
        out: JudgeOutput = mock_judge(c, biased=biased)
        err = classify_error(c.human_label, out.score)
        rows.append(
            CaseCompare(
                c.id,
                c.human_label,
                out.score,
                err is None,
                c.category,
                err,
                out.rationale,
                out.bias_tag,
            )
        )
    n = len(rows) or 1
    agree = sum(1 for r in rows if r.agree)
    fp = sum(1 for r in rows if r.error_type == "false_positive")
    fn = sum(1 for r in rows if r.error_type == "false_negative")
    by_cat: dict[str, dict[str, int]] = {}
    for r in rows:
        by_cat.setdefault(r.category, {"n": 0, "agree": 0})
        by_cat[r.category]["n"] += 1
        by_cat[r.category]["agree"] += int(r.agree)

    decision = (
        "reject_biased_judge"
        if biased and agree / n < 0.8
        else "accept_for_lab_use"
        if agree / n >= 0.8
        else "needs_rubric_or_judge_revision"
    )
    return {
        "mode": "biased" if biased else "unbiased",
        "cases": n,
        "agreement": agree / n,
        "false_positives": fp,
        "false_negatives": fn,
        "by_category": by_cat,
        "calibration_decision": decision,
        "rows": [
            {
                "id": r.case_id,
                "human": r.human,
                "judge": r.judge,
                "agree": r.agree,
                "error": r.error_type,
                "category": r.category,
                "rationale": r.rationale,
                "bias_tag": r.bias_tag,
            }
            for r in rows
        ],
    }
