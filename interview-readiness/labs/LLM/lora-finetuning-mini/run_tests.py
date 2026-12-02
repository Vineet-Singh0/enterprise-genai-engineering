#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# ///
from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.dataset import TEST, TRAIN, vectorize, vocab_from
from src.model import accuracy, apply_adapter, train_baseline, train_lora


def test_dataset_load() -> None:
    assert len(TRAIN) >= 4 and len(TEST) >= 4


def test_baseline_inference() -> None:
    model, vocab = train_baseline(seed=0)
    x = vectorize(TEST[0][0], vocab)
    assert model.predict(x) in (0, 1)
    acc = accuracy(model, vocab)
    assert 0.0 <= acc <= 1.0


def test_training_configuration_lora() -> None:
    base, vocab = train_baseline(seed=0)
    adapter = train_lora(base, vocab, rank=2, seed=1, steps=20)
    assert adapter.rank == 2
    assert len(adapter.A) == 2
    assert len(adapter.A[0]) == len(vocab)


def test_adapter_application_and_eval() -> None:
    base, vocab = train_baseline(seed=0)
    adapter = train_lora(base, vocab, rank=2, seed=1)
    adapted = apply_adapter(base, adapter)
    # Adapted model remains a valid predictor
    assert accuracy(adapted, vocab) >= 0.0
    # Weights should differ unless adapter is exactly zero
    assert adapted.weights != base.weights or adapter.delta() == [0.0] * len(vocab)


def main() -> int:
    tests = [
        test_dataset_load,
        test_baseline_inference,
        test_training_configuration_lora,
        test_adapter_application_and_eval,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
