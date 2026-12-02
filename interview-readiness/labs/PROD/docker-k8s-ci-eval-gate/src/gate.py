from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class GateResult:
    passed: bool
    reasons: list[str]
    metrics: dict[str, Any]


def load_report(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def evaluate_report(
    report: dict[str, Any],
    *,
    min_hit_rate: float = 0.7,
    max_p95_latency_ms: float = 2000.0,
    require_tests_passed: bool = True,
) -> GateResult:
    """CI evaluation gate: block promote when quality/SLO signals fail."""
    reasons: list[str] = []
    metrics = {
        "tests_passed": report.get("tests_passed"),
        "hit_rate_at_3": report.get("hit_rate_at_3"),
        "p95_latency_ms": report.get("p95_latency_ms"),
        "error_rate": report.get("error_rate"),
    }

    if require_tests_passed and not report.get("tests_passed"):
        reasons.append("unit/integration tests not passed")

    hit = report.get("hit_rate_at_3")
    if hit is None:
        reasons.append("missing hit_rate_at_3")
    elif float(hit) < min_hit_rate:
        reasons.append(f"hit_rate_at_3 {hit} < {min_hit_rate}")

    p95 = report.get("p95_latency_ms")
    if p95 is None:
        reasons.append("missing p95_latency_ms")
    elif float(p95) > max_p95_latency_ms:
        reasons.append(f"p95_latency_ms {p95} > {max_p95_latency_ms}")

    err = report.get("error_rate")
    if err is not None and float(err) > 0.05:
        reasons.append(f"error_rate {err} > 0.05")

    return GateResult(passed=not reasons, reasons=reasons, metrics=metrics)


def run_gate(report_path: Path | None = None) -> GateResult:
    report_path = report_path or (ROOT / "fixtures" / "eval_report_pass.json")
    return evaluate_report(load_report(report_path))
