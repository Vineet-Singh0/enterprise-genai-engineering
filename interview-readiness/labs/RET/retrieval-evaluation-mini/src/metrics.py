from __future__ import annotations


def recall_at_k(relevant: set[str], retrieved: list[str], k: int) -> float:
    """
    Recall@k = |relevant ∩ retrieved[:k]| / |relevant|

    If there are no relevant items, returns 0.0 (lab policy for answerable-metric sets;
    keep no-relevant queries out of this average or handle separately).
    """
    if k <= 0 or not relevant:
        return 0.0
    top = retrieved[:k]
    return len(relevant.intersection(top)) / len(relevant)


def precision_at_k(relevant: set[str], retrieved: list[str], k: int) -> float:
    """Precision@k = |relevant ∩ retrieved[:k]| / k (denominator is k, not |retrieved|)."""
    if k <= 0:
        return 0.0
    top = retrieved[:k]
    return len(relevant.intersection(top)) / k


def reciprocal_rank(relevant: set[str], retrieved: list[str], k: int | None = None) -> float:
    """
    Reciprocal rank of the first relevant item.

    If k is set, this is RR@k (0 if first hit is beyond k).
    """
    cutoff = len(retrieved) if k is None else min(k, len(retrieved))
    for i in range(cutoff):
        if retrieved[i] in relevant:
            return 1.0 / (i + 1)
    return 0.0


def mean_metric(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)
