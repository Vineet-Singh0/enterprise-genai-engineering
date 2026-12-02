from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str

    @property
    def body(self) -> str:
        return f"{self.title}. {self.text}"


# Tiny fixed corpus — independent of LAB-01 (no hidden coupling).
DOCUMENTS: list[Document] = [
    Document(
        "pwd-policy",
        "Password Reset Policy",
        "Employees reset passwords only through the SSO portal. "
        "Temporary codes expire in fifteen minutes. Never share reset codes on chat.",
    ),
    Document(
        "vpn-policy",
        "VPN Access Policy",
        "VPN access requires MFA every session. Contractors open an identity ticket. "
        "Split tunneling is disabled for contractor accounts.",
    ),
    Document(
        "leave-faq",
        "Annual Leave FAQ",
        "Submit annual leave in Workday at least five business days before travel. "
        "Manager approval is required before non-refundable bookings.",
    ),
    Document(
        "laptop-runbook",
        "Lost Laptop Procedure",
        "File a security ticket immediately for a lost or stolen laptop. "
        "Remotely wipe via MDM, then request a replacement device.",
    ),
    Document(
        "inc-runbook",
        "Incident Runbook INC-10422",
        "INC-10422: payment webhook retries exhausted. "
        "Mitigation: replay DLQ messages after the consumer fix. Do not manually ack.",
    ),
    Document(
        "cafeteria-hours",
        "Cafeteria Hours",
        "The building cafeteria opens at 08:00 and closes at 15:00 on weekdays. "
        "Weekend service is closed.",
    ),
]


@dataclass(frozen=True)
class Judgment:
    query_id: str
    query: str
    relevant: frozenset[str]
    case_type: str
    notes: str


# Binary relevance judgments (RET-10.02). Small by design.
JUDGMENTS: list[Judgment] = [
    Judgment(
        "q-easy",
        "password reset SSO portal",
        frozenset({"pwd-policy"}),
        "easy_exact",
        "Strong lexical overlap with the relevant doc.",
    ),
    Judgment(
        "q-para",
        "how do I change my login credentials",
        frozenset({"pwd-policy"}),
        "paraphrase",
        "Semantic need matches pwd-policy; weak lexical overlap (strategy risk).",
    ),
    Judgment(
        "q-multi",
        "contractor VPN MFA and identity ticket",
        frozenset({"vpn-policy"}),
        "multi_term",
        "Multiple distinctive terms point to one relevant doc.",
    ),
    Judgment(
        "q-none",
        "parental leave for contractors in India",
        frozenset(),
        "no_relevant",
        "No relevant document in corpus — evaluate separately from answerable metrics.",
    ),
    Judgment(
        "q-partial",
        "lost laptop wipe and replacement",
        frozenset({"laptop-runbook"}),
        "partial_risk",
        "Should retrieve laptop-runbook; distractors exist.",
    ),
    Judgment(
        "q-inc",
        "INC-10422 DLQ replay mitigation",
        frozenset({"inc-runbook"}),
        "identifier",
        "Identifier-heavy query; lexical should excel if tokens preserved.",
    ),
    Judgment(
        "q-menu",
        "cafeteria opening hours weekdays",
        frozenset({"cafeteria-hours"}),
        "easy_exact",
        "Exact topical match.",
    ),
]


ANSWERABLE = [j for j in JUDGMENTS if j.relevant]
NO_RELEVANT = [j for j in JUDGMENTS if not j.relevant]
