from __future__ import annotations

from dataclasses import dataclass

from .corpus import LABELED_QUERIES, SCENARIOS, ingest_and_chunk
from .embed import HashEmbedder, cosine
from .evaluate import hit_rate_at_k
from .generate import GenerationResult, mock_generate
from .retrieve import DenseRetriever, ScoredDocument


@dataclass
class PipelineResult:
    answer: str
    hit_rate_at_3: float
    mode: str
    citations: list[str]
    abstained: bool


def build_retriever(
    space_id: str = "default",
    *,
    chunk_size: int = 120,
    overlap: int = 20,
) -> DenseRetriever:
    chunks = ingest_and_chunk(chunk_size=chunk_size, overlap=overlap)
    return DenseRetriever(chunks, HashEmbedder(dim=64, space_id=space_id))


def search_with_query_embedder(
    index: DenseRetriever,
    query: str,
    query_embedder: HashEmbedder,
    k: int = 3,
) -> list[ScoredDocument]:
    q = query_embedder.encode(query)
    scored = [ScoredDocument(chunk=c, score=cosine(q, v)) for c, v in index._index]
    scored.sort(key=lambda s: s.score, reverse=True)
    return scored[:k]


def hit_rate_with_query_embedder(
    index: DenseRetriever,
    query_embedder: HashEmbedder,
    labeled_queries: list[tuple[str, set[str]]],
    k: int = 3,
) -> float:
    if not labeled_queries:
        return 0.0
    hits = 0
    for query, relevant in labeled_queries:
        top = {
            s.chunk.doc_id
            for s in search_with_query_embedder(index, query, query_embedder, k=k)
        }
        if top & relevant:
            hits += 1
    return hits / len(labeled_queries)


def run_query(
    query: str,
    space_id: str = "default",
    k: int = 3,
    max_chunks: int = 2,
    *,
    chunk_size: int = 120,
    overlap: int = 20,
) -> GenerationResult:
    retriever = build_retriever(space_id=space_id, chunk_size=chunk_size, overlap=overlap)
    hits = retriever.search(query, k=k)
    return mock_generate(query, hits, max_chunks=max_chunks)


def run_baseline() -> PipelineResult:
    retriever = build_retriever(space_id="default")
    rate = hit_rate_at_k(retriever, LABELED_QUERIES, k=3)
    gen = run_query("How do I reset my password?", space_id="default")
    return PipelineResult(
        answer=gen.answer,
        hit_rate_at_3=rate,
        mode="compatible",
        citations=gen.citations,
        abstained=gen.abstained,
    )


def run_incompatible_query_space() -> PipelineResult:
    index = build_retriever(space_id="default")
    bad_q = HashEmbedder(dim=64, space_id="other-space")
    rate = hit_rate_with_query_embedder(index, bad_q, LABELED_QUERIES, k=3)
    hits = search_with_query_embedder(index, "How do I reset my password?", bad_q, k=3)
    gen = mock_generate("How do I reset my password?", hits, max_chunks=2)
    return PipelineResult(
        answer=gen.answer,
        hit_rate_at_3=rate,
        mode="incompatible-query-space",
        citations=gen.citations,
        abstained=gen.abstained,
    )


def run_scenarios() -> dict[str, GenerationResult]:
    out: dict[str, GenerationResult] = {}
    for name, spec in SCENARIOS.items():
        out[name] = run_query(spec["query"])
    return out
