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

from tests import test_pipeline as tp


def main() -> int:
    tests = [
        tp.test_cosine_self,
        tp.test_ingestion_succeeds,
        tp.test_normalize_collapses_whitespace,
        tp.test_chunking_structure,
        tp.test_retrieval_returns_relevant_evidence,
        tp.test_baseline_hit_rate_positive,
        tp.test_mismatch_degrades_or_differs,
        tp.test_compatible_query_embedder_matches_retriever,
        tp.test_no_answer_does_not_invent_evidence,
        tp.test_insufficient_evidence_abstains,
        tp.test_wrong_retrieval_risk_abstains,
        tp.test_citations_reference_actual_source_material,
        tp.test_mock_generate_empty_hits_abstains,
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
