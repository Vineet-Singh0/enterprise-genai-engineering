from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.diagnose import classify_retrieval_failure  # noqa: E402
from src.corpus import Judgment  # noqa: E402
from src.evaluate import run_evaluation  # noqa: E402
from src.metrics import mean_metric, precision_at_k, recall_at_k, reciprocal_rank  # noqa: E402
from src.retrieve import LexicalRetriever  # noqa: E402


def test_perfect_retrieval_metrics():
    relevant = {"A"}
    retrieved = ["A", "B", "C"]
    assert recall_at_k(relevant, retrieved, 3) == 1.0
    assert precision_at_k(relevant, retrieved, 3) == 1.0 / 3
    assert reciprocal_rank(relevant, retrieved, k=3) == 1.0


def test_partial_retrieval():
    relevant = {"A", "B"}
    retrieved = ["A", "X", "Y"]
    assert abs(recall_at_k(relevant, retrieved, 3) - 0.5) < 1e-9
    assert abs(precision_at_k(relevant, retrieved, 3) - 1.0 / 3) < 1e-9


def test_zero_relevant_in_metric_fn():
    assert recall_at_k(set(), ["A"], 3) == 0.0
    assert precision_at_k({"A"}, [], 3) == 0.0


def test_relevant_at_rank_1():
    assert reciprocal_rank({"A"}, ["A", "B"], k=5) == 1.0


def test_relevant_at_later_rank():
    assert abs(reciprocal_rank({"A"}, ["B", "C", "A"], k=5) - 1.0 / 3) < 1e-9
    assert reciprocal_rank({"A"}, ["B", "C", "A"], k=2) == 0.0


def test_mean_metric():
    assert abs(mean_metric([1.0, 0.0, 0.5]) - 0.5) < 1e-9


def test_baseline_runs_and_scores_in_range():
    summary = run_evaluation(
        LexicalRetriever(drop_stopwords=True, title_boost=2.0),
        k=3,
        name="baseline",
    )
    assert 0.0 <= summary.mean_recall_at_k <= 1.0
    assert 0.0 <= summary.mean_precision_at_k <= 1.0
    assert 0.0 <= summary.mrr_at_k <= 1.0
    assert summary.rows
    # Easy exact queries should usually retrieve the labeled doc at k=3.
    easy = next(r for r in summary.rows if r.query_id == "q-easy")
    assert easy.recall_at_k == 1.0


def test_ablation_is_measurable():
    base = run_evaluation(LexicalRetriever(drop_stopwords=True, title_boost=2.0), k=3, name="b")
    abl = run_evaluation(LexicalRetriever(drop_stopwords=False, title_boost=1.0), k=3, name="a")
    # Not asserting direction — asserting the harness produces comparable numbers.
    assert isinstance(base.mean_recall_at_k, float)
    assert isinstance(abl.mean_recall_at_k, float)


def test_failure_taxonomy_not_retrieved():
    j = Judgment("t1", "q", frozenset({"A"}), "paraphrase", "")
    report = classify_retrieval_failure(j, ["X", "Y", "Z"], k=3)
    assert "relevant_item_not_retrieved" in report.labels
    assert "retrieval_strategy_mismatch" in report.labels


def test_failure_taxonomy_depth_too_small():
    j = Judgment("t2", "q", frozenset({"A"}), "easy_exact", "")
    report = classify_retrieval_failure(j, ["X", "Y", "A"], k=2)
    assert "retrieval_depth_too_small" in report.labels
