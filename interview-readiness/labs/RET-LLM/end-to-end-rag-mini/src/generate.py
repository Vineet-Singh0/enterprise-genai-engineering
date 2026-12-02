from __future__ import annotations

from dataclasses import dataclass

from .retrieve import ScoredDocument


@dataclass(frozen=True)
class GenerationResult:
    answer: str
    citations: list[str]
    abstained: bool
    reason: str


_STOP = {
    "what",
    "when",
    "where",
    "which",
    "who",
    "whom",
    "whose",
    "why",
    "how",
    "does",
    "do",
    "did",
    "the",
    "a",
    "an",
    "for",
    "with",
    "from",
    "into",
    "about",
    "today",
    "exact",
    "personal",
}


def _evidence_mentions_key_terms(query: str, text: str) -> bool:
    q_terms = {t.strip("?.!,") for t in query.lower().split() if len(t) > 3 and t not in _STOP}
    if not q_terms:
        return True
    blob = text.lower()
    return any(t in blob for t in q_terms)


def mock_generate(
    query: str,
    hits: list[ScoredDocument],
    max_chunks: int = 2,
    *,
    min_score: float = 0.05,
) -> GenerationResult:
    """
    Deterministic mock generator — NOT an LLM API.

    Applies context selection + citation + abstain rules so learners can see
    retrieval vs generation/evidence failure without calling a provider.
    """
    selected = [h for h in hits[:max_chunks] if h.score >= min_score]
    if not selected:
        return GenerationResult(
            answer=(
                f"Query: {query}\n"
                "Answer: Insufficient retrieved evidence. Abstaining — will not invent facts."
            ),
            citations=[],
            abstained=True,
            reason="no_hits_above_threshold",
        )

    evidence_text = " ".join(h.chunk.text for h in selected)
    # Soft check: if query looks for a detail clearly absent (e.g. URL / phone), abstain.
    detail_markers = ("http", "url", "phone", "mobile", "ceo")
    q_l = query.lower()
    if any(m in q_l for m in detail_markers) and not any(
        m in evidence_text.lower() for m in detail_markers if m in q_l
    ):
        cits = [h.chunk.chunk_id for h in selected]
        return GenerationResult(
            answer=(
                f"Query: {query}\n"
                "Retrieved evidence lacked the requested detail.\n"
                f"Citations inspected: {', '.join(cits)}\n"
                "Answer: Abstain — evidence is insufficient for a grounded answer."
            ),
            citations=cits,
            abstained=True,
            reason="insufficient_evidence",
        )

    # Similarity alone is not grounding: require overlap with meaningful query terms.
    if not _evidence_mentions_key_terms(query, evidence_text):
        cits = [h.chunk.chunk_id for h in selected]
        return GenerationResult(
            answer=(
                f"Query: {query}\n"
                "Retrieved chunks lack key query terms (possible wrong retrieval).\n"
                f"Citations inspected: {', '.join(cits)}\n"
                "Answer: Abstain — refusing to invent an answer from mismatched evidence."
            ),
            citations=cits,
            abstained=True,
            reason="wrong_or_mismatched_retrieval",
        )

    lines = [f"Query: {query}", "Retrieved evidence:"]
    citations: list[str] = []
    for h in selected:
        citations.append(h.chunk.chunk_id)
        lines.append(
            f"- [{h.chunk.chunk_id} | doc={h.chunk.doc_id} | score={h.score:.3f}] {h.chunk.text}"
        )
    lines.append(
        "Answer: Based only on the cited evidence above; do not invent procedures absent from citations."
    )
    lines.append(f"Citations: {', '.join(citations)}")
    return GenerationResult(
        answer="\n".join(lines),
        citations=citations,
        abstained=False,
        reason="ok",
    )
