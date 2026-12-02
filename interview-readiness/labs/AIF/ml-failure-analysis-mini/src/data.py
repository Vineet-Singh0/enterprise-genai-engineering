from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Split:
    name: str
    rows: list[tuple[list[float], int]]


def make_dataset(
    *,
    n: int = 120,
    seed: int = 0,
    leakage: bool = False,
    shift: bool = False,
    imbalance: bool = False,
) -> tuple[Split, Split, Split]:
    """
    Synthetic binary classification.

    x = [x0 informative, x1 noise, x2 optional leakage/id]
    """
    rng = random.Random(seed)
    rows: list[tuple[list[float], int]] = []
    for i in range(n):
        x0 = rng.uniform(-2, 2)
        x1 = rng.uniform(-1, 1)
        # true label depends mainly on x0
        y = 1 if x0 > 0 else 0
        if imbalance and y == 1 and rng.random() < 0.7:
            # flip many positives away to create rare positive class
            continue
        x2 = float(y) if leakage else rng.uniform(-1, 1)
        rows.append(([x0, x1, x2], y))

    # ensure enough rows if imbalance skipped many
    while len(rows) < n // 2:
        x0 = rng.uniform(-2, 2)
        rows.append(([x0, rng.uniform(-1, 1), 0.0], 1 if x0 > 0 else 0))

    rng.shuffle(rows)
    n_train = int(0.6 * len(rows))
    n_val = int(0.2 * len(rows))
    train = rows[:n_train]
    val = rows[n_train : n_train + n_val]
    test = rows[n_train + n_val :]

    if shift:
        # distribution shift: flip informative feature sign on test
        test = [([-x[0], x[1], x[2]], y) for x, y in test]

    return Split("train", train), Split("val", val), Split("test", test)
