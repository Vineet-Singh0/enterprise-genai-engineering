from __future__ import annotations

from dataclasses import dataclass

from .normalize import normalize_text


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    text: str
    start: int
    end: int


def chunk_text(
    doc_id: str,
    text: str,
    *,
    chunk_size: int = 120,
    overlap: int = 20,
) -> list[Chunk]:
    """
    Character-window chunking with overlap (RET-03.01 applied, not re-taught).

    Parameters are exposed so learners can change them and observe retrieval impact.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and < chunk_size")

    text = normalize_text(text)
    if not text:
        return []

    chunks: list[Chunk] = []
    start = 0
    idx = 0
    n = len(text)
    while start < n:
        end = min(start + chunk_size, n)
        piece = text[start:end].strip()
        if piece:
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_id}#c{idx}",
                    doc_id=doc_id,
                    text=piece,
                    start=start,
                    end=end,
                )
            )
            idx += 1
        if end >= n:
            break
        start = end - overlap
    return chunks
