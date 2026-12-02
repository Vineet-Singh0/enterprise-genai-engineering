from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .gate import run_gate
from .validate_artifacts import validate_all

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="LAB-11 packaging + CI eval gate")
    p.add_argument("--validate-artifacts", action="store_true", help="Validate Dockerfile/k8s/CI YAML")
    p.add_argument("--gate", nargs="?", const=str(ROOT / "fixtures" / "eval_report_pass.json"), help="Run eval gate on report JSON")
    p.add_argument("--demo", action="store_true", help="Validate artifacts + show pass/fail gate demos")
    args = p.parse_args(argv)

    if args.demo:
        arts = validate_all()
        print("artifacts:", "OK" if not arts else "FAIL")
        for e in arts:
            print(" -", e)
        for label, path in [
            ("pass", ROOT / "fixtures" / "eval_report_pass.json"),
            ("fail", ROOT / "fixtures" / "eval_report_fail.json"),
        ]:
            r = run_gate(path)
            print(f"gate[{label}]:", "PASS" if r.passed else "BLOCK", r.reasons or r.metrics)
        return 0 if not arts else 1

    rc = 0
    if args.validate_artifacts or (not args.gate and not args.demo):
        arts = validate_all()
        if arts:
            print(json.dumps({"ok": False, "errors": arts}, indent=2))
            rc = 1
        else:
            print(json.dumps({"ok": True, "errors": []}, indent=2))

    if args.gate:
        r = run_gate(Path(args.gate))
        print(json.dumps({"passed": r.passed, "reasons": r.reasons, "metrics": r.metrics}, indent=2))
        if not r.passed:
            rc = 1
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
