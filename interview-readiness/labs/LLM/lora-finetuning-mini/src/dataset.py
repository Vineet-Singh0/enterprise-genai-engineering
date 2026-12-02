from __future__ import annotations

# Tiny sentiment-like bag-of-words dataset (educational).
TRAIN = [
    ("good product great quality", 1),
    ("excellent service loved it", 1),
    ("amazing and wonderful", 1),
    ("bad product terrible quality", 0),
    ("awful service hated it", 0),
    ("horrible and disappointing", 0),
]

TEST = [
    ("great quality product", 1),
    ("terrible quality product", 0),
    ("wonderful experience", 1),
    ("awful experience", 0),
    ("loved the service", 1),
    ("hated the service", 0),
]


def vocab_from(rows: list[tuple[str, int]]) -> list[str]:
    toks: set[str] = set()
    for text, _ in rows:
        toks.update(text.lower().split())
    return sorted(toks)


def vectorize(text: str, vocab: list[str]) -> list[float]:
    bag = set(text.lower().split())
    return [1.0 if t in bag else 0.0 for t in vocab]
