from __future__ import annotations

import json

from .diagnose import run_scenario


def main() -> None:
    print("=== LAB-12 ML failure analysis (measured lab output) ===")
    for name in ("healthy", "leakage", "shift", "threshold_error"):
        d = run_scenario(name)
        print(
            json.dumps(
                {
                    "scenario": d.scenario,
                    "hypothesis": d.hypothesis,
                    "root_cause": d.root_cause,
                    "corrective_action": d.corrective_action,
                    "before": d.before,
                    "after": d.after,
                },
                indent=2,
                sort_keys=True,
            )
        )
        print()


if __name__ == "__main__":
    main()
