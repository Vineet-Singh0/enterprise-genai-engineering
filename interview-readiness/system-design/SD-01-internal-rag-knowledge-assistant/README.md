---
artifact_type: system-design
mode: design
sd_id: SD-01
title: Internal RAG Knowledge Assistant
domains: [RET, LLM, PROD]
canonical_lessons:
  primary: [RET-01.01, RET-03.01, RET-06.01, RET-09.01, LLM-06.02, PROD-05.01]
  supporting: [RET-02.01, RET-04.01, RET-10.01, LLM-05.01, PROD-03.01]
  reference_only: [RET-08.01, RET-11.01, ENT-04.01]
concepts_applied:
  - Grounded internal Q&A with stage ownership
  - Retrieval vs context vs generation failure localization
  - Citations, abstention, freshness, ACL-aware retrieval
difficulty: intermediate
estimated_time: 45-60 min
related_labs: [LAB-01, LAB-02]
interview_format: timed
---

# SD-01 — Internal RAG Knowledge Assistant

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Framework-free first** · Vendor/framework names are optional comparisons, not the architecture

## Problem / Users

A mid-size company wants an **internal knowledge assistant** for employees: policies, runbooks, product docs, and engineering FAQs.

Today people search Confluence/Drive/Slack and get stale or contradictory answers. Leadership wants:

- answers grounded in approved documents
- citations back to source chunks
- abstain / escalate when evidence is weak
- ACL respect (users must not see docs they cannot open)

This is a **system design**, not a chatbot demo: ingestion, retrieval, context packing, generation policy, and observability must have clear owners.

## Requirements

### Functional

- Answer natural-language questions over an internal corpus with **citations** (doc id + chunk id / deep link).
- **Abstain** when no supporting evidence is retrieved or evidence is insufficient.
- Support **corpus refresh** (new/updated docs appear within a defined freshness SLO).
- Enforce **document ACLs** at retrieval time (filter before ranking/context).
- Expose stage traces for debugging (query → candidates → selected context → answer/abstain).

### Non-functional

- **Latency:** p95 end-to-end answer < 4s for typical queries (excluding cold index builds).
- **Quality:** groundedness preferred over fluency; inventing policy text is worse than abstaining.
- **Availability:** answer path degrades gracefully if the generator is down (e.g. retrieval-only snippets + “model unavailable”).
- **Cost:** controllable context size and model tier; no unbounded top-k into the prompt.
- **Security/privacy:** no cross-ACL leakage; prompts/logs redacted of secrets.

## Constraints and Assumptions

**Hard**

- Must not answer from parametric memory alone when the question requires internal policy truth.
- Must not return chunks the caller is unauthorized to read.
- Hybrid retrieval (lexical+dense) is allowed later; **v1 may be dense-first** if justified.

**Assumptions (state them in the interview)**

- ~50k–500k chunks; mostly English text docs (PDF/HTML/Markdown).
- Interactive Q&A, not batch summarization of entire corpora.
- Single region; SSO identity available to the API.
- Evaluation budget exists for a labeled query set (do not pretend production quality without it).

## Architecture

```text
Employee → API Gateway (authn)
  → Query service
      → ACL context (user/groups)
      → Retriever (encode query → ANN/exact top-k → ACL filter → optional rerank)
      → Context packer (budget, dedupe, citation ids)
      → Generator (grounded answer | abstain)
  → Response {answer|abstain, citations, trace_id}
  → Telemetry (stage latency, hit emptiness, abstain rate, token cost)

Async: Docs → Ingest/Normalize → Chunk → Embed (space_id pin) → Index → Freshness watermark
```

**Trust boundaries:** client auth at gateway; ACL filter before context; generator sees only filtered evidence; tools/admin APIs separate from employee Q&A.

**State:** indexes and embeddings are derived state; request path is mostly stateless; conversation memory (if any) is optional and must not bypass ACL.

## Data / Retrieval

- **Ingestion/normalization:** extract text, preserve structure signals that matter for chunking (headings, lists); drop boilerplate.
- **Chunking:** objective-first (answerable units), not arbitrary token windows; track parent doc + offsets for citations.
- **Representation:** dense embeddings with explicit **embedding-space compatibility** (same model/version/`space_id` for query and docs).
- **Index:** ANN at scale with an exact-search reference path for eval; re-embed on model change (never mix spaces silently).
- **Ranking:** score ≠ truth; reranker **cannot recover** docs never retrieved—fix candidate generation first.
- **ACL:** filter candidates by authorization **before** packing; do not rely on the LLM to “not mention” forbidden content.
- **Freshness:** watermark last successful index build; surface stale-corpus risk in ops dashboards.

## Model / LLM Layer

- Generator consumes **packed evidence + instruction hierarchy** (system policy > developer > retrieved content).
- Prefer **cite-or-abstain** decoding policy over “always helpful.”
- Structured citation fields when possible; still validate citation ids against packed set.
- Fallbacks: smaller/cheaper model for easy FAQ; retrieval-only mode if generator times out.
- Tool-calling is **out of scope** for v1 Q&A (no side effects).

## Tools / Orchestration

N/A for core v1 (read-only Q&A). If the interview expands to “open a ticket,” treat that as a separate agent boundary (SD-02), not a prompt bolt-on.

## Evaluation

**Offline**

- Retrieval: Recall@k / MRR on labeled queries; hold out unanswerable queries (do not average them as ordinary misses).
- End-to-end: groundedness / citation correctness / abstain correctness on a frozen set.
- Ablations: chunk size, top-k, with/without rerank—change one variable at a time (LAB-02 mindset).

**Online**

- Empty-candidate rate, abstain rate, p95 stage latency, token cost/query, thumbs-down with reason codes.
- Gate: do not ship a new embedder/`space_id` without offline parity checks.

**Good enough:** retrieval and abstain behavior measured; no claim of “human-level” from a tiny set.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Relevant doc never retrieved | Offline Recall@k; online “missing citation” complaints | Fix candidate generation / ACL / chunking—not the prompt |
| Retrieved but wrong rank / cut by K | MRR / boundary swaps near K | Rerank depth or final-K policy |
| Context packed poorly | Citation audit; answer ignores key chunk | Packer budget / ordering |
| Hallucinated policy | Citation check; spot audits | Stronger abstain; reduce free generation |
| Embedding space mismatch | Sudden quality cliff after model change | Pin `space_id`; reindex; block mixed encode |
| ACL leak | Security review / adversarial ACL tests | Fail closed on missing ACL metadata |

## Security

- Authn at gateway; authz on every retrieval.
- Treat retrieved text as **untrusted content** for instruction following (do not let docs override system policy).
- Redact secrets in logs/traces; separate admin reindex APIs.
- Enterprise IAM depth → ENT-04 (reference); do not redesign IdP here.

## Cost / Latency

- Drivers: embed/reindex jobs, ANN depth, rerank depth, prompt tokens, generation tokens.
- Own a **context budget** (max chunks / tokens) and a model tier policy.
- Measure cost per successful answered query, not only per token.

## Scaling

- Breaks first: hot query QPS on generator, then ANN fanout, then reindex backlog.
- Levers: cache frequent FAQ answers with TTL + corpus watermark, async reindex, read replicas, separate ingest workers from Q&A path.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Dense-only v1 | Semantic paraphrase coverage | Weak on IDs/exact terms | Corpus is conceptual prose |
| Add lexical/hybrid | Exact identifiers, error codes | Fusion complexity | Tickets/SKUs/error strings matter |
| Larger top-k | Coverage | Noise, cost, latency | Diagnosed candidate misses |
| Cross-encoder rerank | Better pairwise order | Latency/cost | Candidate pool already good |
| Always-answer policy | User delight short-term | Policy hallucination | Never for compliance content |
| Cite-or-abstain | Trust | More “I don’t know” | High-stakes internal truth |

## Interview Discussion Points

1. Where do you place ACL filtering, and why not “let the model be careful”?
2. How do you tell a retrieval miss from a generation failure in production?
3. When is abstaining better than a fluent wrong answer?
4. What changes when you swap embedding models?
5. Why can’t a reranker fix a missing candidate?
6. How would you define a launch gate with a small labeled set without fake confidence?
7. What would you add next: hybrid retrieval, conversation memory, or ticketing tools—and why that order?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Information need / retrieval problem | [`RET-01.01`](../../../docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md) | primary — why RAG exists |
| Chunking objectives | [`RET-03.01`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md) | primary — answerable units + citations |
| Dense retrieval / compatibility | [`RET-06.01`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary — encode/index/`space_id` |
| Scores vs ordering | [`RET-09.01`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md) | primary — rerank limits |
| Context composition | [`LLM-06.02`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md) | primary — packer budget |
| Observability | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary — stage traces |
| Ingestion / indexes / eval / serving | RET-02.01, RET-04.01, RET-10.01, LLM-05.01, PROD-03.01 | supporting |
| Hybrid / triage / IAM | RET-08.01, RET-11.01, ENT-04.01 | reference_only |

## Notes / Non-goals

- Does **not** re-teach dense retrieval math, full RET-10 methodology, or enterprise IAM.
- Hybrid fusion depth → SD-07 / RET-08. Agent tools/approvals → SD-02. Serving edge depth → SD-03.
- Related labs: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) (build), [LAB-02](../../labs/RET/retrieval-evaluation-mini/) (eval). Cheatsheets compress; this pack designs.
- **Classic building blocks often underneath RAG edges:** [CSD-07](../CSD-07-distributed-cache/) (embedding/query cache — carefully), [CSD-08](../CSD-08-async-job-queue-workers/) (ingestion/reindex jobs).
