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

from src.diagnose import run_scenario


def test_reproducible_leakage_failure() -> None:
    d = run_scenario("leakage")
    assert d.root_cause == "feature_leakage"
    assert d.before["train"] >= d.after["train"] or d.before["feature_index"] == 2


def test_diagnostic_signal_shift() -> None:
    d = run_scenario("shift")
    assert d.root_cause == "distribution_shift"
    assert d.before["test"] < d.before["train"]


def test_root_cause_threshold() -> None:
    d = run_scenario("threshold_error")
    assert d.root_cause == "threshold_error"
    assert d.after["test"] >= d.before["test"]


def test_corrective_change_improves_or_explains() -> None:
    d = run_scenario("leakage")
    assert "Remove leakage" in d.corrective_action


def test_reevaluation_present() -> None:
    d = run_scenario("threshold_error")
    assert "test" in d.after


def main() -> int:
    tests = [
        test_reproducible_leakage_failure,
        test_diagnostic_signal_shift,
        test_root_cause_threshold,
        test_corrective_change_improves_or_explains,
        test_reevaluation_present,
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
