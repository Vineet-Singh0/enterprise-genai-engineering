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
estimated_time: 60-90 min
related_labs: [LAB-01, LAB-02]
interview_format: timed
---

# SD-01 — Internal RAG Knowledge Assistant

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn to design a grounded internal Q&A system end-to-end — not a chatbot sketch  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · Vendor/framework names are optional comparisons, not the architecture

## Problem / Users

A mid-size company wants an **internal knowledge assistant** for employees: policies, runbooks, product docs, and engineering FAQs.

Today people search Confluence/Drive/Slack and get stale or contradictory answers. Leadership wants:

- answers grounded in approved documents
- citations back to source chunks
- abstain / escalate when evidence is weak
- ACL respect (users must not see docs they cannot open)

This is a **system design**, not a chatbot demo: ingestion, retrieval, context packing, generation policy, and observability must have clear owners. Interviewers use this prompt because it forces stage ownership, failure localization, and security that a “call an LLM” answer cannot fake.

## Clarify with the interviewer

Ask before drawing:

1. Corpus size and types (Markdown/HTML/PDF only, or also tickets/Slack)? Changes chunking and hybrid need.
2. Freshness SLO — minutes, hours, or next-day for policy updates?
3. Must every answer cite sources, or is abstain/escalate enough when evidence is thin?
4. ACL model — document ACLs via groups/SSO, or folder-level only?
5. Interactive single-turn Q&A vs multi-turn chat with memory?
6. Latency budget (p95) and whether generator downtime may degrade to retrieval-only?
7. Evaluation budget — is there a labeled query set, or greenfield?

**State aloud (example assumptions for this pack):**

- ~50k–500k chunks; mostly English text (PDF/HTML/Markdown).
- Interactive Q&A, not batch corpus summarization.
- Single region; SSO identity available at the API.
- Dense-first v1 is acceptable if justified; hybrid is a follow-up (SD-07 / RET-08).
- Evaluation budget exists for a labeled set — do not claim production quality without it.

## Requirements

### Functional

- Answer natural-language questions over an internal corpus with **citations** (doc id + chunk id / deep link).
- **Abstain** when no supporting evidence is retrieved or evidence is insufficient for the claim.
- Support **corpus refresh** so new/updated docs appear within a defined freshness SLO.
- Enforce **document ACLs** at retrieval time (filter before ranking/context).
- Expose stage traces for debugging (query → candidates → selected context → answer/abstain).
- Optional escalate path: “route to human / open ticket” is out of v1 write path (see SD-02).

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Latency | p95 end-to-end answer &lt; 4s for typical queries (exclude cold index builds) |
| Quality | Groundedness over fluency; inventing policy text worse than abstaining |
| Availability | Answer path degrades if generator is down (retrieval-only snippets + “model unavailable”) |
| Cost | Bounded context size and model tier; no unbounded top-k into the prompt |
| Security | No cross-ACL leakage; prompts/logs redacted of secrets |
| Freshness | Surface watermark of last successful index; ops can see stale-corpus risk |

## Capacity estimation

Use interview assumptions; show the method. Label every number as an assumption, not a measured benchmark.

```text
Assume (state aloud):
  2,000 employees; ~20% ask daily → ~400 users/day
  ~5 queries/user/day → ~2,000 queries/day ≈ 0.05 QPS average
  Peak ~20× lunch/incident spike → ~1 QPS peak (toy); or “all-hands FAQ” → tens of QPS

Corpus:
  10k–50k docs × ~10–20 chunks/doc → ~100k–1M chunks (pack uses 50k–500k)
  Embedding dim 768–1536 × 4B ≈ 3–6 KB/vector
  500k × 6 KB ≈ 3 GB vectors (+ inverted/ANN overhead, replicas) → single-node ANN often fine at this scale

Ingest / reindex:
  Full re-embed of 500k at ~100 embeds/s → ~1.4 hours (order-of-magnitude)
  Incremental updates preferred; full rebuild when space_id changes

Prompt cost drivers:
  Context budget e.g. 2–4k tokens evidence + system + query
  Generation 200–800 tokens → own $/answered-query, not only $/token
```

**Interview move:** size the *chunk corpus* and the *context budget* before arguing exotic ANN topologies. At mid-size internal scale, correctness/ACL/freshness beat cluster diagrams.

## API / Interface

```text
POST /api/v1/ask
  auth: SSO bearer / session
  body: { question, conversation_id?, debug?: bool }
  → 200 {
      status: "answered" | "abstained" | "degraded",
      answer?: string,
      abstain_reason?: string,
      citations: [{ doc_id, chunk_id, title?, url? }],
      trace_id,
      stages?: { retrieve_ms, pack_ms, generate_ms }  // if debug
    }

POST /api/v1/admin/reindex   (privileged)
  body: { corpus_id?, full?: bool }
  → 202 { job_id }

GET  /api/v1/admin/jobs/{job_id}  → watermark, status
GET  /api/v1/health               → serving + index watermark age
```

Keep employee Q&A on a **read-only** contract. Side-effect tools (tickets) belong to a separate agent boundary (SD-02), not this endpoint.

## Constraints and Assumptions

**Hard**

- Must not answer from parametric memory alone when the question requires internal policy truth.
- Must not return chunks the caller is unauthorized to read.
- Citation ids in the response must refer only to packed evidence for that request.
- Fail closed on missing ACL metadata for a candidate.

**Soft / v1 choices**

- Hybrid retrieval (lexical+dense) allowed later; **v1 may be dense-first** if the corpus is conceptual prose.
- Conversation memory optional; if present, must not bypass ACL on prior turns’ evidence.
- Exact-search reference path retained for offline eval even if production uses ANN.

**Assumptions:** scale and language as in Clarify; single region; SSO groups map to doc ACLs.

## Architecture

```text
Employee → API Gateway (authn)
  → Query service
      → ACL context (user/groups from SSO)
      → Retriever (encode query → ANN/exact top-k → ACL filter → optional rerank)
      → Context packer (budget, dedupe, citation ids)
      → Generator (grounded answer | abstain)
  → Response {answer|abstain, citations, trace_id}
  → Telemetry (stage latency, empty hits, abstain rate, token cost)

Async: Docs → Ingest/Normalize → Chunk → Embed (space_id pin) → Index → Freshness watermark
```

**Trust boundaries:** client auth at gateway; ACL filter before context; generator sees only filtered evidence; admin reindex APIs separate from employee Q&A.

**State:** indexes and embeddings are derived state; request path is mostly stateless; corpus store + ACL metadata are sources of truth for “what exists” and “who may see it.” Conversation memory (if any) is optional and ACL-bound.

## Hot path

**Ask (must stay stage-owned and observable):**

1. Authenticate at gateway; resolve `user_id` + groups into an ACL context.
2. Normalize question (trim, language, PII redaction for logs — not for retrieval semantics).
3. Encode query with the **pinned** embedding model/`space_id` matching the index.
4. Retrieve top-k candidates (ANN); optionally widen k before ACL if filter attrition is high.
5. **ACL-filter** candidates; drop anything without explicit allow for this principal.
6. Optional rerank on the authorized pool only; select final-K for packing.
7. Pack context under token budget; attach stable citation ids; dedupe near-duplicate chunks.
8. Generate with cite-or-abstain policy; validate returned citation ids ⊆ packed set.
9. Emit stage telemetry (retrieve/pack/generate latency, candidate count post-ACL, abstain).
10. On generator timeout/5xx: degrade to retrieval-only snippets + clear “model unavailable” status — do not invent an answer.

**Ingest (async, not on ask path):** normalize → chunk → embed → upsert index → advance watermark. Failures leave watermark unchanged so ops see lag.

## Data / Retrieval

- **Ingestion/normalization:** extract text; preserve structure signals that matter for chunking (headings, lists); drop boilerplate nav/footers.
- **Chunking:** objective-first (answerable units), not arbitrary token windows; track parent doc + offsets for citations (RET-03).
- **Representation:** dense embeddings with explicit **embedding-space compatibility** — same model/version/`space_id` for query and docs (RET-06).
- **Index:** ANN at scale with an exact-search reference path for eval; re-embed on model change (never mix spaces silently).
- **Ranking:** score ≠ truth; reranker **cannot recover** docs never retrieved — fix candidate generation first (RET-09).
- **ACL:** filter candidates by authorization **before** packing; do not rely on the LLM to “not mention” forbidden content.
- **Freshness:** watermark last successful index build; surface stale-corpus risk in ops dashboards.

Logical entities (framework-free):

```text
documents(doc_id, title, uri, acl_version, updated_at, ...)
chunks(chunk_id, doc_id, text, offsets, ...)
embeddings(chunk_id, space_id, vector, ...)
acl_grants(doc_id, principal_type, principal_id, ...)  -- or sync from IdP
index_watermark(corpus_id, built_at, space_id, job_id)
```

## Model / LLM Layer

- Generator consumes **packed evidence + instruction hierarchy** (system policy > developer > retrieved content).
- Prefer **cite-or-abstain** decoding policy over “always helpful.”
- Prefer structured citation fields when the model API supports them; still validate citation ids against the packed set.
- Fallbacks: smaller/cheaper model for easy FAQ; retrieval-only mode if generator times out.
- Treat retrieved text as **untrusted content** for instruction following (docs must not override system policy — overlaps SD-05).
- Tool-calling is **out of scope** for v1 Q&A (no side effects).

## Tools / Orchestration

N/A for core v1 (read-only Q&A). If the interview expands to “open a ticket,” treat that as a separate agent boundary ([SD-02](../SD-02-tool-using-support-agent-approvals/)), not a prompt bolt-on.

## Deep dive — ACL-aware retrieval

Where you filter decides whether the system is safe.

| Placement | Gains | Risks | When |
|---|---|---|---|
| Pre-retrieve (ACL in index query) | Never scores forbidden docs | Complex index/ACL sync; stale grants | Strong IdP sync + index filters |
| Post-retrieve filter before pack | Simple; clear trust boundary | High filter attrition → empty sets | Default interview answer |
| Post-generation “don’t leak” | None real | Model may quote forbidden text | Never for compliance |

**Defend this:** authorization is a **retrieval invariant**, not a generation style. The LLM is not an access-control system.

**Attrition:** if ACL drops most of top-k, widen pre-filter k or push ACL into the index query — measure empty-after-ACL rate. Fail **closed** when a chunk lacks ACL metadata (missing ≠ public).

**Eval:** adversarial pairs (same question, two users, different grants) must not share forbidden citations. Enterprise IAM depth → ENT-04 (reference); do not redesign the IdP in this pack.

## Deep dive — Retrieval and embedding space

Dense retrieval only works inside one **embedding space**.

1. Pin `space_id` = model id + version + any dimensionality/normalization contract.
2. Query encode and document encode must share that pin; mismatch looks like “sudden dumb retrieval.”
3. Model swap ⇒ **reindex** (or dual-write / dual-serve with a cutover), never silent mixed encode.
4. ANN is approximate: keep an exact/brute reference path for offline Recall@k so you can separate “ANN recall loss” from “embedding quality.”
5. Rerankers reorder an existing candidate set; they cannot invent missing docs — diagnose candidate generation, chunking, and ACL first (RET-09).

**Chunking link:** bad granularity (too big / too split) is a retrieval failure that looks like generation hallucination. Own chunk objectives for answerable units + stable citation offsets (RET-03). Hybrid lexical+dense is the usual next lever when IDs/error codes matter ([SD-07](../SD-07-hybrid-multimodal-retrieval-slice/), RET-08) — say so as follow-up, not v1 scope creep.

## Deep dive — Cite-or-abstain

Groundedness is a **product policy**, not a temperature knob.

| Policy | Gains | Risks | When |
|---|---|---|---|
| Always answer | Short-term delight | Policy hallucination | Never for compliance content |
| Cite-or-abstain | Trust; auditability | More “I don’t know” | High-stakes internal truth (default) |
| Retrieve-only degrade | Availability under model outage | No synthesis | Generator down / timeout |

**Mechanics to defend:**

- System instruction: answer only from evidence; if insufficient, abstain with a short reason.
- Require citations; **validate** ids against packed set (strip or abstain on invented ids).
- Separate offline metrics: groundedness, citation correctness, abstain correctness on **unanswerable** holdouts — do not average unanswerables as ordinary retrieval misses (LAB-02 mindset).
- Online: abstain rate + thumbs-down reason codes; spike in fluent answers with empty citations is a red alert.

Abstaining is better than a fluent wrong policy answer whenever the cost of acting on bad guidance exceeds the cost of a human follow-up.

## Evaluation

**Offline**

- Retrieval: Recall@k / MRR on labeled queries; hold out unanswerable queries.
- End-to-end: groundedness / citation correctness / abstain correctness on a frozen set.
- Ablations: chunk size, top-k, with/without rerank — change one variable at a time ([LAB-02](../../labs/RET/retrieval-evaluation-mini/)).
- ACL: cross-user leakage suite on shared corpus.

**Online**

- Empty-candidate rate (pre/post ACL), abstain rate, p95 stage latency, token cost/query, thumbs-down with reason codes.
- Gate: do not ship a new embedder/`space_id` without offline parity checks.

**Good enough:** retrieval and abstain behavior measured; no claim of “human-level” from a tiny set. Deeper eval system design → [SD-04](../SD-04-retrieval-generation-evaluation-system/).

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Relevant doc never retrieved | Offline Recall@k; “missing citation” complaints | Fix candidate generation / ACL / chunking — not the prompt |
| Retrieved but wrong rank / cut by K | MRR; boundary swaps near K | Rerank depth or final-K policy |
| Context packed poorly | Citation audit; answer ignores key chunk | Packer budget / ordering |
| Hallucinated policy | Citation check; spot audits | Stronger abstain; reduce free generation |
| Embedding space mismatch | Quality cliff after model change | Pin `space_id`; reindex; block mixed encode |
| ACL leak | Security review / adversarial ACL tests | Fail closed on missing ACL metadata |
| Stale corpus | Watermark age vs freshness SLO | Drain ingest backlog; pause “confident” answers if policy requires |
| Generator outage | 5xx / timeout on generate stage | Degrade to retrieval-only; page on-call |

## Security

- Authn at gateway; authz on every retrieval.
- Treat retrieved text as untrusted for instruction following (do not let docs override system policy).
- Redact secrets in logs/traces; separate admin reindex APIs.
- Prompt-injection from corpus docs → defense depth in [SD-05](../SD-05-untrusted-content-prompt-injection-defenses/); here: hierarchy + cite validation + no tools.
- Enterprise IAM depth → ENT-04 (reference); do not redesign IdP here.

## Cost / Latency

- Drivers: embed/reindex jobs, ANN depth, rerank depth, prompt tokens, generation tokens.
- Own a **context budget** (max chunks / tokens) and a model tier policy.
- Measure cost per **successful answered** query, not only per token — abstains and empties still cost retrieve/pack.
- Cache frequent FAQ answers only with TTL **and** corpus watermark invalidation (see [CSD-07](../CSD-07-distributed-cache/) carefully — ACL-aware cache keys required).

## Scaling

**Breaks first:** (1) generator QPS / token budget on hot FAQ spikes, (2) ANN fanout under widened top-k, (3) reindex backlog after embedder change or corpus flood.

**Levers in order:**

1. Bound context + model tier; shed debug traces under load
2. Cache ACL-keyed FAQ answers with watermark TTL
3. Async ingest workers separate from Q&A path ([CSD-08](../CSD-08-async-job-queue-workers/))
4. Read replicas / shard ANN when vector store grows
5. Hybrid retrieval when exact-ID misses dominate — not as premature complexity
6. Broader load/cost playbooks → [SD-08](../SD-08-cost-latency-reliability-under-load/)

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Dense-only v1 | Semantic paraphrase coverage | Weak on IDs/exact terms | Corpus is conceptual prose |
| Add lexical/hybrid | Exact identifiers, error codes | Fusion complexity | Tickets/SKUs/error strings matter |
| Larger top-k | Coverage | Noise, cost, latency | Diagnosed candidate misses |
| Cross-encoder rerank | Better pairwise order | Latency/cost | Candidate pool already good |
| Always-answer policy | User delight short-term | Policy hallucination | Never for compliance content |
| Cite-or-abstain | Trust | More “I don’t know” | High-stakes internal truth |
| Post-retrieve ACL | Simple boundary | Attrition → empties | Default; measure attrition |
| Index-time ACL | Less wasted scoring | Sync complexity | Mature IdP → index filters |

## Interview Discussion Points

1. **Q:** Where do you place ACL filtering, and why not “let the model be careful”?  
   **Sketch:** Filter before pack (or in index query). The model is not an ACL enforcer; fail closed on missing grants; measure empty-after-ACL.

2. **Q:** How do you tell a retrieval miss from a generation failure in production?  
   **Sketch:** Stage traces — empty/poor candidates vs packed evidence ignored or uncited claims. Offline Recall@k vs groundedness/citation audits separate the layers.

3. **Q:** When is abstaining better than a fluent wrong answer?  
   **Sketch:** Anytime acting on bad policy/runbook guidance is costly; cite-or-abstain with unanswerable holdouts in eval.

4. **Q:** What changes when you swap embedding models?  
   **Sketch:** New `space_id`; reindex or dual-serve; block mixed query/doc encode; offline parity gate before cutover.

5. **Q:** Why can’t a reranker fix a missing candidate?  
   **Sketch:** Rerank only reorders the retrieved set; missing docs need candidate generation / chunking / ACL / hybrid fixes.

6. **Q:** How would you define a launch gate with a small labeled set without fake confidence?  
   **Sketch:** Freeze set; report retrieval + abstain + citation metrics with intervals/holdouts; no “human-level” claim; ship gates on regressions, not vanity scores.

7. **Q:** What would you add next — hybrid retrieval, conversation memory, or ticketing tools — and why that order?  
   **Sketch:** Fix measured failure mode first: ID/exact misses → hybrid (SD-07); multi-turn UX → memory with ACL; side effects → SD-02 approvals. Do not bolt tools onto a broken retriever.

8. **Q:** Generator is down — what do users get?  
   **Sketch:** Degraded retrieval-only snippets + explicit status; never silent parametric answers for internal policy truth.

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
- Hybrid fusion depth → [SD-07](../SD-07-hybrid-multimodal-retrieval-slice/) / RET-08. Agent tools/approvals → [SD-02](../SD-02-tool-using-support-agent-approvals/). Serving edge depth → [SD-03](../SD-03-production-llm-api-serving-edge/). Eval platform → [SD-04](../SD-04-retrieval-generation-evaluation-system/). Injection defenses → [SD-05](../SD-05-untrusted-content-prompt-injection-defenses/). Load/cost → [SD-08](../SD-08-cost-latency-reliability-under-load/).
- Related labs: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) (build), [LAB-02](../../labs/RET/retrieval-evaluation-mini/) (eval). Cheatsheets compress; this pack designs.
- **Classic building blocks often underneath RAG edges:** [CSD-07](../CSD-07-distributed-cache/) (embedding/query cache — carefully, ACL-keyed), [CSD-08](../CSD-08-async-job-queue-workers/) (ingestion/reindex jobs).
- Theory depth for retrieval/LLM/prod → linked lessons; this pack teaches the *system*.
