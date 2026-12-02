from __future__ import annotations

from dataclasses import dataclass

from .corpus import Judgment


@dataclass(frozen=True)
class FailureReport:
    query_id: str
    query: str
    case_type: str
    relevant: frozenset[str]
    retrieved: list[str]
    labels: list[str]
    hypothesis: str


def classify_retrieval_failure(
    judgment: Judgment,
    retrieved: list[str],
    *,
    k: int,
) -> FailureReport:
    """
    Lightweight taxonomy aligned with RET-11.01 triage language (applied, not re-taught).

    Labels are diagnostic hints for the learner — not a full production classifier.
    """
    top = retrieved[:k]
    relevant = set(judgment.relevant)
    labels: list[str] = []
    hypothesis = "ok"

    if not relevant:
        # Separate evaluation category (RET-10.02 / no-answer handling).
        if top:
            labels.append("no_relevant_in_corpus_but_results_returned")
            hypothesis = (
                "Corpus has no relevant doc; inspect whether the product should abstain "
                "rather than force a top-k hit."
            )
        else:
            labels.append("no_relevant_empty_retrieval")
            hypothesis = "No relevant docs and empty retrieval — confirm expected for this query."
        return FailureReport(
            judgment.query_id,
            judgment.query,
            judgment.case_type,
            judgment.relevant,
            top,
            labels,
            hypothesis,
        )

    hit_set = relevant.intersection(top)
    if not hit_set:
        # Is the relevant item anywhere in the full retrieved list beyond k?
        if relevant.intersection(retrieved):
            labels.append("retrieval_depth_too_small")
            labels.append("relevant_retrieved_but_ranked_poorly")
            hypothesis = (
                "Relevant id appears beyond cutoff k — try larger k before changing the ranker."
            )
        else:
            labels.append("relevant_item_not_retrieved")
            # Paraphrase / vocabulary gap often means strategy mismatch for pure lexical.
            if judgment.case_type == "paraphrase":
                labels.append("retrieval_strategy_mismatch")
                labels.append("query_document_mismatch")
                hypothesis = (
                    "Lexical overlap is weak for a paraphrase need — consider dense/hybrid "
                    "(RET-06/RET-08) rather than only tuning k."
                )
            else:
                labels.append("query_document_mismatch")
                hypothesis = (
                    "Relevant item absent from retrieved list — check tokenization, indexing, "
                    "and whether the query terms exist in the document."
                )
    else:
        # Relevant present — check ranking quality
        first_rel = min(
            (i for i, d in enumerate(top) if d in relevant),
            default=None,
        )
        if first_rel is not None and first_rel > 0:
            labels.append("relevant_retrieved_but_ranked_poorly")
            hypothesis = (
                "Relevant doc retrieved but not rank-1 — inspect scoring/title boost/distractors."
            )
        else:
            labels.append("ok")
            hypothesis = "Relevant evidence present at a useful rank for this k."

    return FailureReport(
        judgment.query_id,
        judgment.query,
        judgment.case_type,
        judgment.relevant,
        top,
        labels,
        hypothesis,
    )
