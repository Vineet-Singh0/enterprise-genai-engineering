from __future__ import annotations

import argparse

from .pipeline import run_baseline, run_incompatible_query_space, run_query, run_scenarios


def main() -> None:
    parser = argparse.ArgumentParser(
        description="LAB-01 End-to-End RAG (deterministic mock embeddings)"
    )
    parser.add_argument("--query", type=str, default=None, help="Run a single query")
    parser.add_argument(
        "--demo",
        choices=["baseline", "mismatch", "scenarios", "both", "all"],
        default="all",
        help="Run measured demos (default: all)",
    )
    parser.add_argument("--chunk-size", type=int, default=120)
    parser.add_argument("--overlap", type=int, default=20)
    parser.add_argument("--k", type=int, default=3)
    args = parser.parse_args()

    if args.query:
        gen = run_query(
            args.query,
            k=args.k,
            chunk_size=args.chunk_size,
            overlap=args.overlap,
        )
        print(gen.answer)
        print(f"abstained={gen.abstained} reason={gen.reason} citations={gen.citations}")
        return

    demo = args.demo
    if demo in {"baseline", "both", "all"}:
        base = run_baseline()
        print("=== MODE: compatible (measured lab output) ===")
        print(f"hit_rate@3={base.hit_rate_at_3:.3f}")
        print(f"citations={base.citations} abstained={base.abstained}")
        print(base.answer)
        print()

    if demo in {"mismatch", "both", "all"}:
        bad = run_incompatible_query_space()
        print("=== MODE: incompatible-query-space (measured lab output) ===")
        print(f"hit_rate@3={bad.hit_rate_at_3:.3f}")
        print(f"citations={bad.citations} abstained={bad.abstained}")
        print(bad.answer)
        print()

    if demo in {"scenarios", "all"}:
        print("=== SCENARIOS (measured lab output) ===")
        for name, gen in run_scenarios().items():
            print(f"--- {name} ---")
            print(f"abstained={gen.abstained} reason={gen.reason} citations={gen.citations}")
            print(gen.answer)
            print()


if __name__ == "__main__":
    main()
