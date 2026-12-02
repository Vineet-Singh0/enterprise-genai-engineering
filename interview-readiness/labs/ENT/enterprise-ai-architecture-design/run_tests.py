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

from src.rubric import heuristic_scores, load_decision_record, passes_lab_bar, schema_ok


def test_example_artifact_schema() -> None:
    data = load_decision_record(ROOT / "artifacts" / "decision-record.json")
    missing = schema_ok(data)
    assert missing == []


def test_example_passes_lab_bar() -> None:
    data = load_decision_record(ROOT / "artifacts" / "decision-record.json")
    scores = heuristic_scores(data)
    assert passes_lab_bar(scores)
    assert sum(scores.values()) >= 16


def test_architecture_sketch_exists() -> None:
    assert (ROOT / "artifacts" / "architecture-sketch.txt").is_file()


def main() -> int:
    tests = [
        test_example_artifact_schema,
        test_example_passes_lab_bar,
        test_architecture_sketch_exists,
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
