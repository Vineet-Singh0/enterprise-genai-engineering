from __future__ import annotations

import argparse
import json

from .cases import cases_as_dicts
from .harness import format_report, run_suite


def main() -> None:
    parser = argparse.ArgumentParser(description="LAB-06 Agent Evaluation Harness")
    parser.add_argument(
        "--demo",
        choices=["summary", "cases", "all"],
        default="all",
    )
    args = parser.parse_args()

    if args.demo in {"cases", "all"}:
        print("=== Evaluation cases (deterministic) ===")
        print(json.dumps(cases_as_dicts(), indent=2))
        print()

    if args.demo in {"summary", "all"}:
        results, summary = run_suite()
        print("=== Measured evaluation report ===")
        print(format_report(results, summary))
        print()
        print("Scoring note:")
        print("  overall = mean over cases of (mean of 5 boolean dimensions)")
        print("  Lab-scale measurement only — not a production quality gate.")


if __name__ == "__main__":
    main()
