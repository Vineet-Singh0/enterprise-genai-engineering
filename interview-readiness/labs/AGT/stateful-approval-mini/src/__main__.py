from __future__ import annotations

import argparse
import json
import tempfile
from pathlib import Path

from .runtime import StatefulRuntime
from .tools import HIGH_RISK_TOOLS


def _print(label: str, result) -> None:
    s = result.state
    print(f"=== {label} (measured lab output) ===")
    print(f"status={s.status} step={s.step} termination={s.termination_reason}")
    print(f"approval_required={s.approval_required} approval_result={s.approval_result}")
    print(f"pending_action={s.pending_action}")
    print(f"completed_tools={s.completed_tools}")
    print(f"checkpoint={result.checkpoint_path}")
    for i, obs in enumerate(s.observations, start=1):
        print(f"  obs[{i}] {json.dumps(obs, sort_keys=True)}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="LAB-05 Stateful Agent and Human Approval")
    parser.add_argument(
        "--demo",
        choices=["approve", "reject", "timeout", "all"],
        default="all",
    )
    parser.add_argument(
        "--task",
        default="Refund 25 for customer c-100",
    )
    parser.add_argument(
        "--checkpoint-dir",
        default=None,
        help="Directory for JSON checkpoints (default: temp dir)",
    )
    args = parser.parse_args()

    base = Path(args.checkpoint_dir) if args.checkpoint_dir else Path(tempfile.mkdtemp(prefix="lab05-"))
    rt = StatefulRuntime(base)

    demos = {
        "approve": "approved",
        "reject": "rejected",
        "timeout": "timeout",
    }
    selected = demos if args.demo == "all" else {args.demo: demos[args.demo]}

    print(f"high_risk_tools={sorted(HIGH_RISK_TOOLS)}")
    print(f"checkpoint_dir={base}")
    print()

    for label, choice in selected.items():
        run_id = f"run-{label}"
        paused = rt.run_until_pause_or_done(args.task, run_id=run_id)
        _print(f"{label}/paused", paused)
        assert paused.state.status == "awaiting_approval"
        assert paused.state.pending_action is not None
        assert paused.state.pending_action["tool"] == "send_refund"
        # Prove side effect not yet executed:
        assert "send_refund" not in paused.state.completed_tools

        resumed = rt.apply_approval(run_id, choice)  # type: ignore[arg-type]
        _print(f"{label}/after_{choice}", resumed)
        if choice == "approved":
            assert resumed.state.status == "completed"
            assert "send_refund" in resumed.state.completed_tools
        else:
            assert resumed.state.status in {
                "terminated_rejected",
                "terminated_approval_timeout",
            }
            assert "send_refund" not in resumed.state.completed_tools


if __name__ == "__main__":
    main()
