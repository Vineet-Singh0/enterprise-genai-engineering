from __future__ import annotations

from dataclasses import dataclass

from .corpus import ANSWERABLE, JUDGMENTS, Judgment, NO_RELEVANT
from .diagnose import FailureReport, classify_retrieval_failure
from .metrics import mean_metric, precision_at_k, recall_at_k, reciprocal_rank
from .retrieve import LexicalRetriever


@dataclass(frozen=True)
class QueryMetricRow:
    query_id: str
    case_type: str
    retrieved: list[str]
    recall_at_k: float
    precision_at_k: float
    rr_at_k: float
    failure: FailureReport


@dataclass(frozen=True)
class EvalSummary:
    name: str
    k: int
    mean_recall_at_k: float
    mean_precision_at_k: float
    mrr_at_k: float
    rows: list[QueryMetricRow]
    no_relevant_reports: list[FailureReport]


def run_evaluation(
    retriever: LexicalRetriever,
    *,
    k: int = 3,
    judgments: list[Judgment] | None = None,
    name: str = "run",
) -> EvalSummary:
    judgments = judgments if judgments is not None else JUDGMENTS
    answerable = [j for j in judgments if j.relevant]
    none = [j for j in judgments if not j.relevant]

    rows: list[QueryMetricRow] = []
    recalls: list[float] = []
    precisions: list[float] = []
    rrs: list[float] = []

    for j in answerable:
        # Retrieve deeper than k so diagnostics can see "beyond cutoff" cases.
        hits = retriever.search(j.query, k=max(k, 10))
        retrieved = [h.doc_id for h in hits]
        r = recall_at_k(set(j.relevant), retrieved, k)
        p = precision_at_k(set(j.relevant), retrieved, k)
        rr = reciprocal_rank(set(j.relevant), retrieved, k=k)
        failure = classify_retrieval_failure(j, retrieved, k=k)
        rows.append(
            QueryMetricRow(
                query_id=j.query_id,
                case_type=j.case_type,
                retrieved=retrieved[:k],
                recall_at_k=r,
                precision_at_k=p,
                rr_at_k=rr,
                failure=failure,
            )
        )
        recalls.append(r)
        precisions.append(p)
        rrs.append(rr)

    no_rel_reports = [
        classify_retrieval_failure(
            j,
            [h.doc_id for h in retriever.search(j.query, k=max(k, 10))],
            k=k,
        )
        for j in none
    ]

    return EvalSummary(
        name=name,
        k=k,
        mean_recall_at_k=mean_metric(recalls),
        mean_precision_at_k=mean_metric(precisions),
        mrr_at_k=mean_metric(rrs),
        rows=rows,
        no_relevant_reports=no_rel_reports,
    )


def compare_runs(baseline: EvalSummary, modified: EvalSummary) -> str:
    lines = [
        f"Comparison: {baseline.name} vs {modified.name} (k={baseline.k})",
        f"  mean Recall@{baseline.k}: {baseline.mean_recall_at_k:.3f} → {modified.mean_recall_at_k:.3f}",
        f"  mean Precision@{baseline.k}: {baseline.mean_precision_at_k:.3f} → {modified.mean_precision_at_k:.3f}",
        f"  MRR@{baseline.k}: {baseline.mrr_at_k:.3f} → {modified.mrr_at_k:.3f}",
        "Per-query (answerable):",
    ]
    by_mod = {r.query_id: r for r in modified.rows}
    for r in baseline.rows:
        m = by_mod[r.query_id]
        lines.append(
            f"  - {r.query_id} ({r.case_type}): "
            f"R {r.recall_at_k:.2f}→{m.recall_at_k:.2f} | "
            f"P {r.precision_at_k:.2f}→{m.precision_at_k:.2f} | "
            f"RR {r.rr_at_k:.2f}→{m.rr_at_k:.2f} | "
            f"ret {r.retrieved} → {m.retrieved}"
        )
    return "\n".join(lines)


# Re-exports for learners inspecting imports
__all__ = [
    "EvalSummary",
    "QueryMetricRow",
    "run_evaluation",
    "compare_runs",
    "ANSWERABLE",
    "NO_RELEVANT",
]
