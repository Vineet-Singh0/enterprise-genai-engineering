from __future__ import annotations

import argparse
import json

from .registry import ToolRegistry
from .runtime import AgentRuntime
from .tools import DEFAULT_TOOLS


def _print_run(label: str, result) -> None:
    print(f"=== {label} (measured lab output) ===")
    print(f"status={result.status} steps={len(result.steps)}")
    if result.state is not None:
        print(f"state.history={result.state.history} last_ok={result.state.last_ok}")
    for s in result.steps:
        print(f"STEP {s.step + 1}")
        print(f"  decision → {s.decision_reason}")
        if s.action:
            print(f"  action   → {s.action.tool}({json.dumps(s.action.args, sort_keys=True)})")
        else:
            print("  action   → (none)")
        print(f"  observation → {json.dumps(s.observation, sort_keys=True)}")
        if s.termination:
            print(f"  termination → {s.termination}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="LAB-03 Agent Runtime and Tool Loop (deterministic mock policy)"
    )
    parser.add_argument(
        "--demo",
        choices=["success", "unknown", "loop", "tool_failure", "all"],
        default="all",
    )
    parser.add_argument("--max-steps", type=int, default=5)
    parser.add_argument("--goal", type=str, default=None, help="Custom goal string")
    args = parser.parse_args()

    runtime = AgentRuntime(ToolRegistry(DEFAULT_TOOLS), max_steps=args.max_steps)

    if args.goal:
        _print_run("custom", runtime.run(args.goal))
        return

    demos = {
        "success": "Please add 2 and 3",
        "unknown": "use missing tool now",
        "loop": "loop forever on lookup",
        "tool_failure": "force tool failure now",
    }
    selected = demos if args.demo == "all" else {args.demo: demos[args.demo]}
    for label, goal in selected.items():
        _print_run(label, runtime.run(goal))


if __name__ == "__main__":
    main()
