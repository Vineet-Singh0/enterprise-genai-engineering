from __future__ import annotations

from .retrieve import DenseRetriever


def hit_rate_at_k(
    retriever: DenseRetriever,
    labeled_queries: list[tuple[str, set[str]]],
    k: int = 3,
) -> float:
    """
    Fraction of queries where at least one labeled relevant *document* appears
    among retrieved chunks' doc_ids in top-k.

    Lab metric on a tiny fixed set — measured lab output, not a production benchmark.
    """
    if not labeled_queries:
        return 0.0
    hits = 0
    for query, relevant_docs in labeled_queries:
        top_docs = {s.chunk.doc_id for s in retriever.search(query, k=k)}
        if top_docs & relevant_docs:
            hits += 1
    return hits / len(labeled_queries)
