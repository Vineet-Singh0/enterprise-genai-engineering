from __future__ import annotations

from dataclasses import dataclass

from .data import Split


@dataclass
class ThresholdModel:
    """Uses feature index as score; threshold on that feature."""

    feature_index: int = 0
    threshold: float = 0.0

    def predict_row(self, x: list[float]) -> int:
        return 1 if x[self.feature_index] > self.threshold else 0


def accuracy(model: ThresholdModel, split: Split) -> float:
    if not split.rows:
        return 0.0
    correct = sum(1 for x, y in split.rows if model.predict_row(x) == y)
    return correct / len(split.rows)


def fit_threshold_on_feature(split: Split, feature_index: int) -> ThresholdModel:
    # Choose threshold maximizing train accuracy over a tiny grid.
    vals = sorted({x[feature_index] for x, _ in split.rows})
    best = ThresholdModel(feature_index, 0.0)
    best_acc = -1.0
    candidates = vals + [0.0]
    for t in candidates:
        m = ThresholdModel(feature_index, t)
        acc = accuracy(m, split)
        if acc > best_acc:
            best_acc = acc
            best = m
    return best
