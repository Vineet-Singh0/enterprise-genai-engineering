from __future__ import annotations

import argparse
import json

from .calibrate import run_calibration


def main() -> None:
    parser = argparse.ArgumentParser(description="LAB-08 LLM-as-a-Judge Calibration")
    parser.add_argument("--demo", choices=["unbiased", "biased", "both"], default="both")
    args = parser.parse_args()

    if args.demo in {"unbiased", "both"}:
        report = run_calibration(biased=False)
        print("=== Unbiased mock judge (measured lab output) ===")
        print(json.dumps({k: report[k] for k in report if k != "rows"}, indent=2, sort_keys=True))
        print("disagreements:", [r for r in report["rows"] if not r["agree"]])
        print()

    if args.demo in {"biased", "both"}:
        report = run_calibration(biased=True)
        print("=== Biased mock judge (measured lab output) ===")
        print(json.dumps({k: report[k] for k in report if k != "rows"}, indent=2, sort_keys=True))
        print("disagreements:", [r for r in report["rows"] if not r["agree"]])


if __name__ == "__main__":
    main()
