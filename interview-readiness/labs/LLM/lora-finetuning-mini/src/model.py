from __future__ import annotations

import math
import random
from dataclasses import dataclass

from .dataset import TEST, TRAIN, vectorize, vocab_from


def _dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _sigmoid(x: float) -> float:
    # numerically stable-ish
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


@dataclass
class LinearModel:
    weights: list[float]
    bias: float

    def score(self, x: list[float]) -> float:
        return _sigmoid(_dot(self.weights, x) + self.bias)

    def predict(self, x: list[float]) -> int:
        return 1 if self.score(x) >= 0.5 else 0


@dataclass
class LoRAAdapter:
    """
    Educational low-rank adapter: Δw ≈ B @ A contribution per feature.

    rank << d. This is NOT HuggingFace PEFT; it demonstrates the adaptation idea
    on a tiny linear model without GPU/torch.
    """

    rank: int
    A: list[list[float]]  # rank x d
    B: list[list[float]]  # 1 x rank  (maps to weight delta)
    scale: float = 1.0

    def delta(self) -> list[float]:
        # Δ = scale * B @ A  -> length d
        d = len(self.A[0])
        out = [0.0] * d
        for j in range(d):
            s = 0.0
            for r in range(self.rank):
                s += self.B[0][r] * self.A[r][j]
            out[j] = self.scale * s
        return out


def train_baseline(seed: int = 0, steps: int = 80, lr: float = 0.5) -> tuple[LinearModel, list[str]]:
    rng = random.Random(seed)
    vocab = vocab_from(TRAIN)
    w = [rng.uniform(-0.1, 0.1) for _ in vocab]
    b = 0.0
    for _ in range(steps):
        text, y = TRAIN[rng.randrange(len(TRAIN))]
        x = vectorize(text, vocab)
        p = _sigmoid(_dot(w, x) + b)
        err = p - y
        for i in range(len(w)):
            w[i] -= lr * err * x[i]
        b -= lr * err
    return LinearModel(w, b), vocab


def train_lora(
    base: LinearModel,
    vocab: list[str],
    *,
    rank: int = 2,
    seed: int = 1,
    steps: int = 60,
    lr: float = 0.4,
) -> LoRAAdapter:
    rng = random.Random(seed)
    d = len(vocab)
    A = [[rng.uniform(-0.05, 0.05) for _ in range(d)] for _ in range(rank)]
    B = [[0.0 for _ in range(rank)]]  # start near zero so base dominates initially
    for _ in range(steps):
        text, y = TRAIN[rng.randrange(len(TRAIN))]
        x = vectorize(text, vocab)
        # effective weights = base + delta(B,A)
        delta = [0.0] * d
        for j in range(d):
            s = 0.0
            for r in range(rank):
                s += B[0][r] * A[r][j]
            delta[j] = s
        eff = [base.weights[i] + delta[i] for i in range(d)]
        p = _sigmoid(_dot(eff, x) + base.bias)
        err = p - y
        # gradients w.r.t. B and A (simplified)
        for r in range(rank):
            # d p / d B[r] ≈ err * (A[r] · x)
            grad_b = err * _dot(A[r], x)
            B[0][r] -= lr * grad_b
            for j in range(d):
                # d p / d A[r,j] ≈ err * B[r] * x[j]
                A[r][j] -= lr * err * B[0][r] * x[j]
    return LoRAAdapter(rank=rank, A=A, B=B, scale=1.0)


def apply_adapter(base: LinearModel, adapter: LoRAAdapter) -> LinearModel:
    delta = adapter.delta()
    return LinearModel([w + dw for w, dw in zip(base.weights, delta)], base.bias)


def accuracy(model: LinearModel, vocab: list[str], rows=TEST) -> float:
    correct = 0
    for text, y in rows:
        if model.predict(vectorize(text, vocab)) == y:
            correct += 1
    return correct / len(rows) if rows else 0.0
