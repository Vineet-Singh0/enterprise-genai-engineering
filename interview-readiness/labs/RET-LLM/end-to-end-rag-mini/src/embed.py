from __future__ import annotations

import hashlib
import math
import re
from collections import Counter


_TOKEN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


class HashEmbedder:
    """
    Deterministic mock dense embedder (NOT a production model).

    Maps tokens into a fixed-dimension hashed bag-of-words vector.
    `space_id` must match between query and document encoding — this lab uses
    that to demonstrate embedding compatibility failures.
    """

    def __init__(self, dim: int = 64, space_id: str = "default") -> None:
        if dim <= 0:
            raise ValueError("dim must be positive")
        self.dim = dim
        self.space_id = space_id

    def encode(self, text: str) -> list[float]:
        vec = [0.0] * self.dim
        tokens = tokenize(text)
        if not tokens:
            return vec
        counts = Counter(tokens)
        for token, tf in counts.items():
            digest = hashlib.sha256(f"{self.space_id}:{token}".encode("utf-8")).hexdigest()
            idx = int(digest[:8], 16) % self.dim
            sign = 1.0 if int(digest[8:10], 16) % 2 == 0 else -1.0
            vec[idx] += sign * float(tf)
        return _l2_normalize(vec)


def _l2_normalize(vec: list[float]) -> list[float]:
    norm = math.sqrt(sum(v * v for v in vec))
    if norm == 0.0:
        return vec
    return [v / norm for v in vec]


def cosine(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("vector dimensions differ — incompatible embedding spaces/contracts")
    return sum(x * y for x, y in zip(a, b))
