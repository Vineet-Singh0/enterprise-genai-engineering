#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.calibrate import classify_error, run_calibration
from src.cases import CASES
from src.judge import mock_judge


def test_reference_labels_present() -> None:
    assert len(CASES) >= 8
    assert all(c.human_label in (0, 1) for c in CASES)


def test_judge_output() -> None:
    out = mock_judge(CASES[0], biased=False)
    assert out.case_id == CASES[0].id
    assert out.score in (0, 1)


def test_agreement_and_disagreement() -> None:
    report = run_calibration(biased=False)
    assert 0.0 <= report["agreement"] <= 1.0
    assert "calibration_decision" in report


def test_false_positive_negative_classification() -> None:
    assert classify_error(0, 1) == "false_positive"
    assert classify_error(1, 0) == "false_negative"
    assert classify_error(1, 1) is None


def test_biased_judge_worse_or_different() -> None:
    u = run_calibration(biased=False)
    b = run_calibration(biased=True)
    # Biased mode should introduce confidence_bias tags on some rows
    assert any(r.get("bias_tag") for r in b["rows"]) or b["agreement"] <= u["agreement"]


def test_category_analysis_present() -> None:
    report = run_calibration(biased=False)
    assert "fluent_wrong" in report["by_category"]


def main() -> int:
    tests = [
        test_reference_labels_present,
        test_judge_output,
        test_agreement_and_disagreement,
        test_false_positive_negative_classification,
        test_biased_judge_worse_or_different,
        test_category_analysis_present,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
