#!/usr/bin/env python3
from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.gate import evaluate_report, load_report, run_gate
from src.validate_artifacts import validate_all, validate_ci_workflow, validate_dockerfile, validate_k8s_dir


def test_artifacts_ok() -> None:
    errs = validate_all()
    assert errs == [], errs


def test_dockerfile_requires_from() -> None:
    assert validate_dockerfile(ROOT / "container" / "Dockerfile") == []


def test_k8s_has_deployment_and_service() -> None:
    assert validate_k8s_dir() == []


def test_ci_workflow_parses() -> None:
    assert validate_ci_workflow() == []


def test_gate_passes_green_report() -> None:
    r = run_gate(ROOT / "fixtures" / "eval_report_pass.json")
    assert r.passed is True
    assert r.reasons == []


def test_gate_blocks_red_report() -> None:
    r = evaluate_report(load_report(ROOT / "fixtures" / "eval_report_fail.json"))
    assert r.passed is False
    assert any("hit_rate" in x for x in r.reasons)
    assert any("p95" in x for x in r.reasons)


def test_gate_blocks_failed_tests() -> None:
    r = evaluate_report({"tests_passed": False, "hit_rate_at_3": 0.9, "p95_latency_ms": 100})
    assert r.passed is False
    assert any("tests" in x for x in r.reasons)


def main() -> int:
    tests = [
        test_artifacts_ok,
        test_dockerfile_requires_from,
        test_k8s_has_deployment_and_service,
        test_ci_workflow_parses,
        test_gate_passes_green_report,
        test_gate_blocks_red_report,
        test_gate_blocks_failed_tests,
    ]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS {t.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {t.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
