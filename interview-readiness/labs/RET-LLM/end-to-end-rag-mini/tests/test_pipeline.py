from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.chunk import chunk_text  # noqa: E402
from src.corpus import LABELED_QUERIES, SOURCE_DOCS, SCENARIOS, ingest_and_chunk  # noqa: E402
from src.embed import HashEmbedder, cosine  # noqa: E402
from src.generate import mock_generate  # noqa: E402
from src.normalize import normalize_text  # noqa: E402
from src.pipeline import (  # noqa: E402
    build_retriever,
    hit_rate_with_query_embedder,
    run_baseline,
    run_incompatible_query_space,
    run_query,
)
from src.retrieve import DenseRetriever  # noqa: E402


def test_cosine_self():
    v = HashEmbedder().encode("password reset policy")
    assert abs(cosine(v, v) - 1.0) < 1e-9


def test_ingestion_succeeds():
    chunks = ingest_and_chunk()
    assert len(chunks) >= len(SOURCE_DOCS)
    doc_ids = {c.doc_id for c in chunks}
    assert doc_ids == {d.doc_id for d in SOURCE_DOCS}


def test_normalize_collapses_whitespace():
    assert normalize_text("  a\n\nb  ") == "a b"


def test_chunking_structure():
    chunks = chunk_text("doc-x", "word " * 50, chunk_size=40, overlap=10)
    assert chunks
    assert all(c.doc_id == "doc-x" for c in chunks)
    assert all(c.chunk_id.startswith("doc-x#c") for c in chunks)
    assert all(c.start < c.end for c in chunks)
    assert chunks[0].start == 0


def test_retrieval_returns_relevant_evidence():
    retriever = build_retriever("default")
    hits = retriever.search("How do I reset my password?", k=3)
    assert hits
    assert any(h.chunk.doc_id == "policy-reset" for h in hits)


def test_baseline_hit_rate_positive():
    result = run_baseline()
    assert result.mode == "compatible"
    assert result.hit_rate_at_3 >= 0.6
    assert result.citations
    assert any(c.startswith("policy-reset") for c in result.citations)


def test_mismatch_degrades_or_differs():
    good = run_baseline()
    bad = run_incompatible_query_space()
    assert bad.mode == "incompatible-query-space"
    assert bad.hit_rate_at_3 <= good.hit_rate_at_3


def test_compatible_query_embedder_matches_retriever():
    index = build_retriever("default")
    rate = hit_rate_with_query_embedder(
        index, HashEmbedder(space_id="default"), LABELED_QUERIES, k=3
    )
    assert abs(rate - run_baseline().hit_rate_at_3) < 1e-9


def test_no_answer_does_not_invent_evidence():
    gen = run_query(SCENARIOS["no_answer"]["query"])
    assert gen.abstained is True
    assert "Abstain" in gen.answer or "abstain" in gen.answer.lower()
    # Must not invent a phone number or CEO identity
    assert "+1" not in gen.answer
    assert "555" not in gen.answer


def test_insufficient_evidence_abstains():
    gen = run_query(SCENARIOS["insufficient_evidence"]["query"])
    assert gen.abstained is True
    assert gen.reason in {
        "insufficient_evidence",
        "weak_evidence",
        "wrong_or_mismatched_retrieval",
        "no_hits_above_threshold",
    }


def test_wrong_retrieval_risk_abstains():
    gen = run_query(SCENARIOS["wrong_retrieval_risk"]["query"])
    assert gen.abstained is True
    assert gen.reason in {"wrong_or_mismatched_retrieval", "weak_evidence", "no_hits_above_threshold"}


def test_citations_reference_actual_source_material():
    gen = run_query("How do I reset my password?")
    assert gen.abstained is False
    chunks = {c.chunk_id: c for c in ingest_and_chunk()}
    assert gen.citations
    for cid in gen.citations:
        assert cid in chunks
    # At least one cited chunk must contain grounded password/SSO evidence.
    joined = " ".join(chunks[cid].text.lower() for cid in gen.citations)
    assert "password" in joined or "sso" in joined


def test_mock_generate_empty_hits_abstains():
    gen = mock_generate("anything", [])
    assert gen.abstained is True
    assert gen.citations == []
