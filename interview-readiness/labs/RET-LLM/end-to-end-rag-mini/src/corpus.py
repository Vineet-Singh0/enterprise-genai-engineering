from __future__ import annotations

from dataclasses import dataclass

from .chunk import Chunk, chunk_text
from .normalize import normalize_text


@dataclass(frozen=True)
class SourceDocument:
    doc_id: str
    title: str
    text: str


# Source documents (pre-chunk). Deterministic local corpus — no downloads.
SOURCE_DOCS: list[SourceDocument] = [
    SourceDocument(
        "policy-reset",
        "Password Reset Policy",
        """
        Password reset policy for employees.
        Employees must use the SSO portal for all password resets.
        Never share temporary passwords on chat or email.
        Temporary codes expire after fifteen minutes.
        """,
    ),
    SourceDocument(
        "policy-vpn",
        "VPN Access Policy",
        """
        VPN access requires MFA for every session.
        Contractors request access through the identity team ticket queue.
        Split tunneling is disabled for contractor accounts.
        """,
    ),
    SourceDocument(
        "runbook-inc",
        "Incident Runbook INC-10422",
        """
        Incident INC-10422: payment webhook retries exhausted.
        Mitigation: replay DLQ messages after the consumer fix ships.
        Do not manually ack messages without verification.
        """,
    ),
    SourceDocument(
        "faq-leave",
        "Annual Leave FAQ",
        """
        Annual leave requests are submitted in Workday.
        Submit at least five business days before travel.
        Manager approval is required before booking non-refundable tickets.
        """,
    ),
    SourceDocument(
        "faq-laptop",
        "Lost Laptop Procedure",
        """
        Lost laptop procedure: file a security ticket immediately.
        Remotely wipe the device via MDM, then request a replacement.
        Do not continue using the device if recovered before wipe confirmation.
        """,
    ),
]


def ingest_and_chunk(
    docs: list[SourceDocument] | None = None,
    *,
    chunk_size: int = 120,
    overlap: int = 20,
) -> list[Chunk]:
    docs = docs or SOURCE_DOCS
    out: list[Chunk] = []
    for d in docs:
        body = normalize_text(f"{d.title}. {d.text}")
        out.extend(chunk_text(d.doc_id, body, chunk_size=chunk_size, overlap=overlap))
    return out


# Labeled queries: relevant *document* ids (chunk hits count if chunk.doc_id matches).
LABELED_QUERIES: list[tuple[str, set[str]]] = [
    ("How do I reset my password?", {"policy-reset"}),
    ("What is the VPN MFA rule?", {"policy-vpn"}),
    ("Tell me about INC-10422 mitigation", {"runbook-inc"}),
    ("Where do I submit annual leave?", {"faq-leave"}),
    ("Laptop was stolen what do I do?", {"faq-laptop"}),
]


# Deliberate failure / behavior cases for the RAG answer path.
SCENARIOS: dict[str, dict[str, str]] = {
    "correct": {
        "query": "How do I reset my password?",
        "expect": "retrieve_and_answer",
    },
    "wrong_retrieval_risk": {
        # Hash embedder may still retrieve something; learner inspects citations.
        "query": "What is the cafeteria menu today?",
        "expect": "abstain_or_weak_evidence",
    },
    "insufficient_evidence": {
        "query": "What is the exact SSO URL for password reset?",
        "expect": "abstain_missing_detail",
    },
    "no_answer": {
        "query": "Who is the CEO's personal mobile number?",
        "expect": "abstain",
    },
}


# Backward-compatible alias used by older tests/imports.
@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str


def chunks_as_documents(chunks: list[Chunk]) -> list[Document]:
    return [Document(doc_id=c.chunk_id, text=c.text) for c in chunks]
