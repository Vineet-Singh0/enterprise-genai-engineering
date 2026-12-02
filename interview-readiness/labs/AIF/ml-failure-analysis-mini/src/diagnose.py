from __future__ import annotations

from dataclasses import dataclass

from .data import make_dataset
from .model import ThresholdModel, accuracy, fit_threshold_on_feature


@dataclass
class Diagnosis:
    scenario: str
    hypothesis: str
    evidence: dict
    root_cause: str
    corrective_action: str
    before: dict
    after: dict


def run_scenario(name: str) -> Diagnosis:
    if name == "leakage":
        tr, va, te = make_dataset(leakage=True, seed=1)
        # Model "cheats" by using leakage feature index 2
        bad = fit_threshold_on_feature(tr, feature_index=2)
        before = {
            "train": round(accuracy(bad, tr), 4),
            "val": round(accuracy(bad, va), 4),
            "test": round(accuracy(bad, te), 4),
            "feature_index": 2,
        }
        # Corrective: ignore leakage feature; use informative x0
        good = fit_threshold_on_feature(tr, feature_index=0)
        after = {
            "train": round(accuracy(good, tr), 4),
            "val": round(accuracy(good, va), 4),
            "test": round(accuracy(good, te), 4),
            "feature_index": 0,
        }
        return Diagnosis(
            name,
            "Suspiciously high train/val/test using feature correlated with label identity",
            before,
            "feature_leakage",
            "Remove leakage feature; retrain on legitimate features; re-evaluate",
            before,
            after,
        )

    if name == "shift":
        tr, va, te = make_dataset(shift=True, seed=2)
        model = fit_threshold_on_feature(tr, feature_index=0)
        before = {
            "train": round(accuracy(model, tr), 4),
            "val": round(accuracy(model, va), 4),
            "test": round(accuracy(model, te), 4),
        }
        # Corrective diagnostic step: evaluate on unshifted test for comparison
        tr2, va2, te2 = make_dataset(shift=False, seed=2)
        model2 = fit_threshold_on_feature(tr2, feature_index=0)
        after = {
            "train": round(accuracy(model2, tr2), 4),
            "val": round(accuracy(model2, va2), 4),
            "test_unshifted": round(accuracy(model2, te2), 4),
            "note": "shift detected via train/val vs test gap",
        }
        return Diagnosis(
            name,
            "Train/val healthy but test collapses → distribution shift",
            before,
            "distribution_shift",
            "Detect shift; refresh training distribution / add robust features; re-evaluate",
            before,
            after,
        )

    if name == "threshold_error":
        tr, va, te = make_dataset(seed=3)
        # Wrong threshold choice on purpose
        bad = ThresholdModel(feature_index=0, threshold=1.5)
        before = {
            "train": round(accuracy(bad, tr), 4),
            "val": round(accuracy(bad, va), 4),
            "test": round(accuracy(bad, te), 4),
            "threshold": 1.5,
        }
        good = fit_threshold_on_feature(tr, feature_index=0)
        after = {
            "train": round(accuracy(good, tr), 4),
            "val": round(accuracy(good, va), 4),
            "test": round(accuracy(good, te), 4),
            "threshold": good.threshold,
        }
        return Diagnosis(
            name,
            "Underfitting-like poor accuracy from bad decision threshold",
            before,
            "threshold_error",
            "Tune threshold on validation; re-evaluate on test once",
            before,
            after,
        )

    if name == "healthy":
        tr, va, te = make_dataset(seed=4)
        model = fit_threshold_on_feature(tr, feature_index=0)
        metrics = {
            "train": round(accuracy(model, tr), 4),
            "val": round(accuracy(model, va), 4),
            "test": round(accuracy(model, te), 4),
        }
        return Diagnosis(
            name,
            "Train/val/test aligned on informative feature",
            metrics,
            "none",
            "No corrective action required for this synthetic case",
            metrics,
            metrics,
        )

    raise ValueError(f"unknown scenario: {name}")
