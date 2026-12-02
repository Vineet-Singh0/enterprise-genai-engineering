#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
"""Stdlib test runner (no pytest required)."""

from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from tests import test_metrics as tm


def main() -> int:
    tests = [
        tm.test_perfect_retrieval_metrics,
        tm.test_partial_retrieval,
        tm.test_zero_relevant_in_metric_fn,
        tm.test_relevant_at_rank_1,
        tm.test_relevant_at_later_rank,
        tm.test_mean_metric,
        tm.test_baseline_runs_and_scores_in_range,
        tm.test_ablation_is_measurable,
        tm.test_failure_taxonomy_not_retrieved,
        tm.test_failure_taxonomy_depth_too_small,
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
