from __future__ import annotations

from dataclasses import dataclass

from .chunk import Chunk
from .embed import HashEmbedder, cosine


@dataclass(frozen=True)
class ScoredChunk:
    chunk: Chunk
    score: float

    @property
    def doc_id(self) -> str:
        return self.chunk.doc_id

    @property
    def chunk_id(self) -> str:
        return self.chunk.chunk_id


# Backward-compatible name for generate/tests that expect ScoredDocument-like API.
@dataclass(frozen=True)
class ScoredDocument:
    """Compatibility wrapper: `.doc.doc_id` is the chunk_id; `.doc.text` is chunk text."""

    chunk: Chunk
    score: float

    @property
    def doc(self) -> Chunk:
        return self.chunk


class DenseRetriever:
    """In-memory dense retriever over chunks (exact top-k by cosine)."""

    def __init__(self, chunks: list[Chunk], embedder: HashEmbedder) -> None:
        self.chunks = chunks
        self.embedder = embedder
        self._index: list[tuple[Chunk, list[float]]] = [
            (c, embedder.encode(c.text)) for c in chunks
        ]

    def search(self, query: str, k: int = 3) -> list[ScoredDocument]:
        if k <= 0:
            return []
        q = self.embedder.encode(query)
        scored = [ScoredDocument(chunk=c, score=cosine(q, v)) for c, v in self._index]
        scored.sort(key=lambda s: s.score, reverse=True)
        return scored[:k]
