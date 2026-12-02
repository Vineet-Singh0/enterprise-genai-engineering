from __future__ import annotations

import argparse

from .evaluate import compare_runs, run_evaluation
from .retrieve import LexicalRetriever


def _print_summary(summary) -> None:
    print(f"=== {summary.name} (measured lab output, k={summary.k}) ===")
    print(f"mean Recall@{summary.k}={summary.mean_recall_at_k:.3f}")
    print(f"mean Precision@{summary.k}={summary.mean_precision_at_k:.3f}")
    print(f"MRR@{summary.k}={summary.mrr_at_k:.3f}")
    for row in summary.rows:
        print(
            f"- {row.query_id} [{row.case_type}] "
            f"R={row.recall_at_k:.2f} P={row.precision_at_k:.2f} RR={row.rr_at_k:.2f} "
            f"retrieved={row.retrieved} labels={row.failure.labels}"
        )
        if "ok" not in row.failure.labels:
            print(f"  hypothesis: {row.failure.hypothesis}")
    for rep in summary.no_relevant_reports:
        print(f"- {rep.query_id} [no_relevant] labels={rep.labels}")
        print(f"  hypothesis: {rep.hypothesis}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="LAB-02 Retrieval Evaluation and Failure Analysis"
    )
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument(
        "--demo",
        choices=["baseline", "ablation", "both"],
        default="both",
        help="baseline = stopwords on + title boost; ablation = stopwords off + no title boost",
    )
    args = parser.parse_args()

    baseline = None
    if args.demo in {"baseline", "both"}:
        baseline = run_evaluation(
            LexicalRetriever(drop_stopwords=True, title_boost=2.0),
            k=args.k,
            name="baseline(stopwords+title_boost)",
        )
        _print_summary(baseline)

    modified = None
    if args.demo in {"ablation", "both"}:
        modified = run_evaluation(
            LexicalRetriever(drop_stopwords=False, title_boost=1.0),
            k=args.k,
            name="ablation(keep_stopwords+no_title_boost)",
        )
        _print_summary(modified)

    if baseline is not None and modified is not None:
        print(compare_runs(baseline, modified))
        print()
        print("Ablation checklist:")
        print("  What changed? drop_stopwords True→False; title_boost 2.0→1.0")
        print("  Why? Controlled RET-10.03-style change to lexical representation/scoring.")
        print("  What metric should respond? Often MRR / Precision@k (ranking noise); Recall@k may move on paraphrase cases.")
        print("  What actually happened? See measured deltas above (not a production benchmark).")
        print("  Meaning? Diagnose before 'improving' — representation changes are not free.")


if __name__ == "__main__":
    main()
