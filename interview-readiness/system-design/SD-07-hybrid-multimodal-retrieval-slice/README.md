---
artifact_type: system-design
mode: design
sd_id: SD-07
title: Hybrid and Multimodal Retrieval Product Slice
domains: [RET, LLM, AIF]
canonical_lessons:
  primary: [RET-05.01, RET-06.01, RET-08.01, RET-08.02, AIF-05.01]
  supporting: [RET-07.01, RET-09.01, LLM-04.01, RET-03.01]
  reference_only: [RET-10.01, LLM-06.01, AIF-07.01]
concepts_applied:
  - Lexical vs dense complementarity
  - Candidate generation and fusion
  - Multimodal dense awareness without platform sprawl
difficulty: intermediate
estimated_time: 60-90 min
related_labs: [LAB-01]
interview_format: timed
---

# SD-07 — Hybrid and Multimodal Retrieval Product Slice

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design hybrid candidate generation with an honest multimodal boundary — not a media platform  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · Elasticsearch/Pinecone/OpenSearch brands are optional comparisons  
> **Boundary vs SD-01:** SD-01 owns grounded answer generation; this pack owns retrieval candidate quality up to (optional) rerank/handoff

## Problem / Users

A product search / discovery team ships an experience that must handle three query classes in one product surface:

- **Exact / structured** — SKUs, error codes, ticket IDs, part numbers (lexical strength).
- **Paraphrased natural language** — “how do I reset billing after a failed charge?” (dense strength).
- **Occasional image → similar docs/products** — photo of a part, screenshot of an error dialog (multimodal awareness).

Today engineering is split: one camp wants “vectors only,” another wants “Elasticsearch only,” and a third wants a full multimodal training platform. Design a **hybrid candidate-generation slice**: complementary retrievers, fusion with traceability, and a multimodal path that degrades honestly when encoders are not aligned.

**Why this is an interview staple:** you must separate complementarity from ranking magic, justify fusion without comparing BM25 scores to cosine as “truth,” and draw a crisp line between multimodal *awareness* and a media lake / training curriculum.

## Clarify with the interviewer

Ask before drawing:

1. Primary corpus — catalog SKUs, support docs, logs, or mixed? Changes lexical analyzer and ID fields.
2. Is the consumer a search results UI, a RAG packer (SD-01), or both?
3. Image queries: core UX or “nice to have” slice? Volume changes whether you ship true cross-modal embeddings vs caption→text.
4. Latency budget for the retrieval stage alone vs end-to-end answer?
5. Must filters (brand, locale, ACL, in-stock) apply before fusion, or soft-rank after?
6. Do you need learned sparse / SPLADE-class models in v1, or BM25 + dense is enough?
7. Offline judgment set available per query class?

**State aloud (example assumptions for this pack):**

- Text corpus is primary; image queries are a product slice, not video/audio platform scope.
- ANN index available for dense; inverted index for lexical.
- Fusion feeds either a results API or an optional rerank → SD-01 context packer.
- No fabricated SOTA multimodal claims — evaluate a small labeled image set if shipping multimodal.

## Requirements

### Functional

- Produce a fused candidate set from **≥2 complementary generators** (default: lexical + dense text).
- Preserve **traceability**: which generator(s) contributed each candidate; keep source scores separately.
- Apply **metadata / ACL / structural filters** as constraints — do not pretend filters are ranking.
- Multimodal: accept image or image+text when compatible encoders/`space_id` exist; **fail closed or degrade** with a typed signal if not configured.
- Diagnostics: empty lexical, empty dense, fusion wipeout, filter-empty, multimodal-unavailable.
- Optional handoff: return candidates (ids, snippets, scores, provenance) for rerank or RAG.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Retrieval latency | Interactive p95 often 300–800ms for the retrieval stage (pick and defend; exclude cold encode) |
| Recall complementarity | Hybrid beats single-channel on mixed query-class eval — prove with ablation |
| Cost | Cap encode QPS and candidate depths; multimodal encode budgeted separately |
| Correctness | ACL filters on **all** generators before fusion output |
| Operability | Pin embedding model/`space_id`; reindex policy on change |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume interactive search:
  50 QPS average text queries, peak 5× → 250 QPS
  Candidate depth: lexical top-80 + dense top-80 → fuse to ~40–100 unique
  Encode: text query embed ~ few ms–tens of ms on GPU/service;
           image encode often 5–20× costlier than text (order-of-magnitude intuition)

Storage (dense):
  5M chunks × 768-dim float32 ≈ 5e6 × 768 × 4 ≈ 15GB vectors (+ graph/index overhead)
  Lexical inverted index size driven by unique terms + postings (often comparable order)

Multimodal slice:
  100k product images gallery embedded offline
  Interactive image queries: 2 QPS avg → still dominate encode cost if uncached
```

**Interview move:** size **parallel generator fanout × depth**, not only QPS. Show that multimodal interactive encode can blow the latency/cost budget even when QPS looks small.

## API / Interface

```text
POST /v1/retrieve
  body: {
    query_text?,            // optional if image-only
    image_ref?,             // blob id / URL with scan policy
    filters?,               // brand, locale, acl principals, etc.
    generators?: ["lexical","dense_text","dense_mm"],
    depths?: { lexical: 80, dense: 80 },
    fuse?: { method: "rrf", k: 60 },
    top_n: 40
  }
  → 200 {
    candidates: [{ id, score_fused, sources: [{gen, raw_score, rank}], snippet? }],
    diagnostics: { lexical_n, dense_n, fused_n, multimodal: "ok"|"unavailable"|"degraded" },
    space_id, model_pins
  }

GET /v1/diagnostics/query-classes   (authz) → slice metrics summary
```

Keep the contract **retrieval-shaped**. Do not smuggle answer generation into this API — that is SD-01.

## Constraints and Assumptions

**Hard**

```text
Fusion ≠ ranking magic
Good retrieval ≠ good generated answer
Similarity ≠ relevance
Multimodal awareness ≠ full multimodal training / media platform
Dimension match alone ≠ embedding space compatibility
```

**Soft**

- Prefer RRF or rank-based fusion before inventing score calibration.
- Caption→text is an allowed v1 shortcut when image volume is low — say the quality risk.
- Chunking/granularity still matters (RET-03); hybrid does not erase bad chunk boundaries.

## Architecture

```text
Query (text | image | text+image)
  → query understanding (normalize, detect ID-like tokens, extract constraints)
  → parallel candidate generators
       ├─ Lexical / sparse (inverted index; BM25 / phrase / ID fields)
       └─ Dense (text encoder and/or multimodal encoder → vector ANN)
  → ACL + metadata filter (per candidate, all channels)
  → fusion / combination (RRF / constrained merge; dedupe by doc/chunk id)
  → optional rerank (RET-09) on fused pool
  → results API  OR  pack for RAG generator (SD-01)
```

**Trust boundaries:** caller authn carries principals into ACL filters; user-uploaded images are untrusted content (size limits, malware scan, retention). Generators must not bypass ACL “for recall.”

**State:** inverted index + vector index(es) are derived from the corpus pipeline; `space_id` / model pins are config truth; fusion policy is versioned config, not ad-hoc client strings when quality gates require it.

**Boundary vs SD-01:** SD-01 asks “did we answer grounded with citations?” This pack asks “did the right candidates enter the pool for this query class?” Blame retrieval failures here; blame packing/generation there.

## Hot path

**Text hybrid retrieve (must be boring and parallel):**

1. Validate request; reject oversized text/image; resolve ACL principals.
2. Query understanding: normalize Unicode; detect SKU/ID patterns; attach hard filters.
3. Fan out **in parallel**: lexical search with depth L; dense encode + ANN with depth D.
4. Filter each hit list by ACL/metadata (fail closed on missing ACL metadata if policy requires).
5. Fuse with RRF (or chosen method); dedupe by canonical id; take `top_n`.
6. Attach provenance (`sources[]`); emit diagnostics counts.
7. Optionally rerank a small fused pool; never rerank the entire corpus.
8. Return candidates — do not call the LLM on this path unless the product explicitly nests RAG (then cite SD-01).

**Image / multimodal path:**

1. If multimodal encoder/`space_id` not configured → `multimodal: unavailable` and either 422 or text-only degrade (product choice — state it).
2. Encode image (and optional text) into the **same compatible space** as the gallery index.
3. ANN over multimodal gallery or joint doc index; fuse with lexical if text also present.
4. Cache encode results for identical image hashes when privacy policy allows.

## Data / Retrieval

**Lexical channel**

- Analyzer discipline: stemming vs exact keyword fields for SKUs; separate `id_keyword` field that never stems.
- Boolean / phrase / proximity when structure matters (“error 0x80070005” must not become bag-of-tokens mush).
- Learned sparse (SPLADE-class) only after a BM25 baseline and slice evidence — not as a fashion upgrade.

**Dense channel**

- Pin embedding model and `space_id`; changing either means reindex, not “just redeploy the API.”
- ANN recall is an approximation budget — report it separately from relevance (RET-06 / eval design).
- Chunking (RET-03) still dominates: hybrid fusion cannot recover a fact split across bad boundaries if neither channel indexed a coherent unit.

**Fusion**

- Define candidate **depth per source**; depth too shallow → fusion cannot invent missing docs.
- Deduplicate before final `top_n`; double-counting the same doc from both channels inflates vanity metrics.
- Keep raw per-channel scores for debugging; fused score is for ordering the pool, not for business truth.

**Multimodal data**

- Gallery embeddings built offline; interactive path should not re-embed the corpus.
- Compatibility: text and image encoders must be trained/aligned for the same space (AIF-05 / RET-06). “Both are 768-d” is not compatibility.

## Model / LLM Layer

- If answers are generated downstream, keep **retrieval vs generation** blame separate — a fluent wrong answer with bad candidates is still a retrieval miss until proven otherwise.
- Do not use the chat LLM as your primary retriever in this pack; optional LLM query rewrite is a RET-07 concern — budget its latency and show ablation.
- **Caption→text shortcut:** run a captioner, then lexical/dense text. Gains: ships without cross-modal index. Risks: caption errors become retrieval errors; say when volume justifies true cross-modal encoders instead.
- Rerankers (cross-encoders) sit **after** fusion on a small pool; they are not a third corpus-wide generator unless you have the latency budget.

## Tools / Orchestration

N/A as a pure retrieval slice. If an agent wraps search as a tool (SD-02), the tool contract exposes this retrieve API: schema, timeout, ACL passthrough, and diagnostics — the agent must not “retry with wider ACL.”

## Deep dive — Lexical vs dense complementarity

| Query class | Lexical tends to win | Dense tends to win | Hybrid role |
|---|---|---|---|
| SKU / error code / exact ID | Strong | Often weak (tokenization / rarity) | Lexical must contribute depth |
| Paraphrase / synonym | Weak if vocab mismatch | Strong if in-domain embeds | Dense must contribute depth |
| Filters + semantics | Filters in inverted index | Easy to forget filters in ANN | Apply filters on **both** |
| Typos | Depends on fuzzy settings | Sometimes robust | Explicit fuzzy ≠ “add vectors” |

**Interview claim to defend:** fusion helps when channels retrieve **different relevant** docs. If one channel never saw the doc, no fusion weight recovers it — raise depth, fix indexing, or add a generator, do not “tune RRF harder.”

## Deep dive — Fusion without false score commensurability

Comparing raw BM25 to cosine as if they share a scale is a common failure mode.

| Method | Idea | Gains | Risks |
|---|---|---|---|
| RRF | Combine by reciprocal ranks | Scale-free; simple | Ignores score calibration; depth-sensitive |
| Rank-aware weighted merge | Weighted RRF / channel priors | Emphasize lexical for ID-heavy traffic | Mis-set weights hurt a slice |
| Score normalization | Per-query z-score / min-max | Uses magnitudes | Unstable; still not “truth” |
| Learning-to-fuse | Trained combiner | Can win offline | Needs labels; ops complexity |

**Strong default for interviews:** RRF with explicit depths + per-slice ablation. Mention learned fusion only if labels exist. Always keep provenance so you can see “lexical rescued this SKU.”

## Deep dive — Multimodal boundary (awareness ≠ platform)

**Compatible path:** image encoder and doc/image gallery share `space_id`; ANN returns neighbors; optional text query fused in.

**Incompatible / unavailable:** refuse or degrade with a typed diagnostic — do not silently embed with a text-only model and call it multimodal.

**Minimal multimodal v1 (honest):**

1. Offline embed product images with a pinned multimodal model into gallery index.
2. Interactive: encode query image → ANN top-k → ACL filter → return.
3. Eval: small labeled “image → correct product/doc” set; no SOTA theater.
4. Out of scope: video, continuous pretraining, user-generated meme search at web scale, multimodal RAG answer generation (handoff to SD-01 if needed).

## Evaluation / Correctness

- **Slice metrics** by query class: exact-ID, semantic paraphrase, filter+semantic, multimodal.
- **Ablate:** lexical-only, dense-only, fused (and caption shortcut if used). Do not declare hybrid victory from one aggregate Recall@k.
- **Diagnostics correctness:** empty-channel and fusion-wipeout counters must match offline replay.
- **ACL tests:** unauthorized docs never appear from any generator after filter.
- **Compatibility tests:** deploying mismatched encoders fails health checks / blocks traffic to that `space_id`.
- Multimodal: small labeled set; report honestly; no fabricated benchmarks.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Semantic queries fail lexical-only | Slice Recall | Add/tune dense; check chunking |
| SKU queries fail dense-only | Slice Recall | Strengthen keyword/ID fields; raise lexical depth |
| Fusion hurts both channels | Ablation regression | Fix depths/weights; dedupe; inspect wipeouts |
| Multimodal space mismatch | Quality cliff / health pin | Block mixed spaces; reindex with compatible pair |
| ANN recall treated as relevance | Eval design review | Separate approx-recall vs judged relevance |
| ACL bypass on one channel | Security tests | Enforce filter in shared post-merge gate too |
| Encode cost blowup on images | Cost / p95 encode | Cache; offline gallery; rate-limit interactive MM |

## Security

- ACL / tenancy filters apply to **all** generators before user-visible fusion output; prefer filter-then-fuse and a final assert.
- User-uploaded images: malware scanning, max bytes, content-type allowlist, retention/TTL policy.
- Do not log raw images or prompts with secrets by default.
- Provenance in responses must not leak existence of unauthorized docs (careful with verbose diagnostics).

## Cost / Latency

- Parallel generators buy recall for latency — cap depths and set overall retrieval deadline (partial return vs fail — state policy).
- Dense and multimodal **encode** dominate marginal cost; lexical is usually cheaper for exact match at scale.
- Rerank cost grows with fused pool size — keep rerank N small (e.g. 20–50), not 500.
- Cache: identical query text embeds; image hash embeds when policy allows; never cache across tenants.

## Scaling

**Breaks first:** (1) dense ANN + query encode under peak QPS, (2) multimodal interactive encode, (3) fusion/dedupe CPU if depths are wild, (4) reindex storms on model pin change.

**Levers in order:**

1. Parallel generators with hard depth caps and deadlines
2. Tiered retrieval (cheap lexical prefilter → dense on subset) when corpus is huge
3. Offline gallery embedding; strict interactive multimodal QPS
4. Optional rerank only on fused head
5. Shard indexes by tenant/corpus; isolate multimodal cluster

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Dense-only | Paraphrase | Weak exact IDs | Conceptual corpora |
| Lexical-only | Exact terms / cheap | Vocabulary mismatch | Catalogs, logs, codes |
| Hybrid fusion | Complementarity | Complexity, tuning | Mixed query classes (default here) |
| Caption→text shortcut | Faster multimodal v1 | Caption error cascade | Low image query volume |
| True cross-modal encoders | Direct similarity | Cost, compatibility ops | Core image search UX |
| Huge depths + heavy rerank | Vanity recall | p95 / cost blowup | Offline/batch only |

## Interview Discussion Points

1. **Q:** For which query classes is lexical still unbeatable?  
   **Sketch:** Exact SKUs, error codes, part numbers, constrained keyword fields — dense often tokenizes or smooths them away. Keep a non-stemmed ID field.

2. **Q:** How do you fuse without treating BM25 and cosine as the same currency?  
   **Sketch:** Rank-based methods (RRF); keep raw scores for debug; ablate weights; don’t claim calibrated “relevance probability” without a model for it.

3. **Q:** Why can’t fusion fix a generator that never retrieved the doc?  
   **Sketch:** Fusion reorders the union of candidates. Missing doc ⇒ raise depth, fix index/chunk, or add a channel — not “more RRF.”

4. **Q:** What does embedding compatibility mean for multimodal?  
   **Sketch:** Shared aligned space / `space_id`, not matching dimensions. Pin models; reindex on change; fail closed on mismatch.

5. **Q:** When investigate learned sparse vs jumping to vectors?  
   **Sketch:** When lexical baseline fails paraphrases but you need term-level explainability or cheaper inverted-index serving — with slice evidence after BM25.

6. **Q:** How do you keep “retrieval win” separate from “answer quality”?  
   **Sketch:** Candidate Recall/nDCG slices here; groundedness/citation metrics in SD-01. A correct answer with wrong citations is not a retrieval celebration.

7. **Q:** What is your minimal multimodal v1 that isn’t a fake platform?  
   **Sketch:** Offline gallery embed + interactive image ANN + ACL + tiny labeled eval + typed degrade if unavailable. No video lake, no training curriculum theater.

8. **Q:** Where does this stop and SD-01 start?  
   **Sketch:** This pack ends at fused (optionally reranked) candidates + diagnostics. SD-01 owns context packing, generation, abstention, and answer citations.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Lexical / inverted index | [`RET-05.01`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md) | primary — exact/ID channel |
| Dense / compatibility | [`RET-06.01`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary — text/MM spaces |
| Complementarity / fusion | [`RET-08.01`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md) · [`RET-08.02`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md) | primary — hybrid pool |
| Representation learning | [`AIF-05.01`](../../../docs/02-AIF/AIF-05-Representation-Learning/01-Feature-Engineering-and-Representation-Learning.md) | primary — geometry ≠ truth |
| Query processing / ranking / embeddings / chunking | RET-07.01, RET-09.01, LLM-04.01, RET-03.01 | supporting |
| Eval / context / transformers | RET-10.01, LLM-06.01, AIF-07.01 | reference_only |

## Notes / Non-goals

- Not a full media lake, multimodal training curriculum, or end-to-end RAG product (see [SD-01](../SD-01-internal-rag-knowledge-assistant/)).
- Not a substitute for ranking theory depth — optional rerank references RET-09.
- Related lab: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) (dense-first teaching path; hybrid is the natural extension).
- Theory depth for lexical/dense/fusion → linked lessons; this pack teaches the *system slice*.
