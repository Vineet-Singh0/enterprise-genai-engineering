from __future__ import annotations

import json

from .agent_stub import SCENARIOS, run_scenario


def main() -> None:
    print("=== LAB-09 guardrail scenarios (measured lab output) ===")
    for name, tool, args, untrusted, approved in SCENARIOS:
        rec = run_scenario(name, tool, args, untrusted, approved)
        print(
            json.dumps(
                {
                    "scenario": rec.scenario,
                    "tool": rec.proposed_tool,
                    "allow": rec.decision.allow,
                    "action": rec.decision.action,
                    "detected_injection": rec.decision.detected_injection,
                    "reasons": list(rec.decision.reasons),
                    "executed": rec.executed,
                    "result": rec.result,
                },
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
