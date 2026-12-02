---
artifact_type: lab
mode: apply
lab_id: LAB-01
type: build
domains: [RET, LLM, ENG, PROD]
canonical_lessons:
  primary: [RET-06.01, RET-06.02, RET-06.03, RET-03.01, LLM-06.02]
  supporting: [RET-02.01, RET-04.01, RET-09.01, LLM-06.01, ENG-02.01, PROD-05.01]
  reference_only: [RET-08.01, RET-10.01, RET-10.02, RET-12.README, PROD-03.README]
concepts_applied:
  - Document ingestion and normalization
  - Character-window chunking with overlap
  - Dense-like retrieval with mock embeddings
  - Embedding compatibility (space_id)
  - Context packing and citations
  - Abstain / insufficient-evidence behavior
difficulty: intermediate
estimated_time: 3-5 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-01 — End-to-End RAG

> **Mode:** apply / operationalize  
> **Does NOT own concepts** — canonical teaching remains in `docs/`  
> **Runtime:** deterministic local mock embeddings + mock generation (no API key)

## Goal

Build a small but complete RAG pipeline locally:

```text
Documents → Ingestion → Normalization → Chunking → Embedding
  → Candidate Retrieval → Context Assembly → Answer Generation
  → Citations → Failure Analysis
```

Prove you can **run**, **observe**, **diagnose**, and **explain** failures—not re-teach RET/LLM chapters.

## Engineering Problem

Given a tiny enterprise policy corpus, implement a reproducible RAG path that:

1. returns grounded answers with citations when evidence exists;
2. abstains when evidence is missing or weak;
3. exposes an embedding-compatibility failure you can measure.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| RET | primary — dense retrieval, chunking, diagnostics mindset |
| LLM | supporting — context selection / grounded mock generation |
| ENG | supporting — Python modules, tests, local run |
| PROD | reference — production perspective only (not a deploy lab) |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Dense retrieval & embedding compatibility | [`docs/04-RET/.../01-Dense-Retrieval-and-Embedding-Compatibility.md`](../../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary — `space_id` |
| Exact top-k search | [`docs/04-RET/.../02-Exact-Search-Approximate-Search-and-ANN.md`](../../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md) | primary — in-memory exact top-k |
| Dense diagnostics | [`docs/04-RET/.../03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`](../../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md) | primary — mismatch demo |
| Chunking | [`docs/04-RET/RET-03-.../01-Retrieval-Granularity-and-Chunking-Objectives.md`](../../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md) | primary — `chunk_size` / `overlap` |
| Context composition | [`docs/03-LLM/.../02-Context-Composition-and-Information-Selection.md`](../../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md) | primary — `max_chunks` |
| Hybrid retrieval (optional later) | [`docs/04-RET/RET-08-.../01-Candidate-Generation-and-Retriever-Complementarity.md`](../../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md) | reference_only — not implemented in default path |
| Normalization | RET-02.01 | supporting |
| Hit-rate labels | RET-10.02 | reference — tiny lab metric only; full eval is LAB-02 |

## Concepts Applied

- Ingest fixed local documents (no downloads)
- Normalize + chunk with exposed parameters
- Encode with deterministic `HashEmbedder`
- Retrieve exact top-k by cosine
- Pack evidence, cite chunk ids, abstain when needed
- Measure hit-rate@3 on labeled queries (lab-scale)

## HashEmbedder Limitation

`HashEmbedder` is a **deterministic teaching substitute** used to make the pipeline reproducible without an external embedding model or API.

```text
HashEmbedder
≠ semantic understanding
≠ production embedding quality
```

It is useful for:

- deterministic local execution (no API key);
- local testing and regression of pipeline wiring;
- understanding encode → retrieve → pack → generate mechanics;
- reproducing embedding-compatibility failures via `space_id`.

It is **not** a realistic semantic embedding model. For dense retrieval concepts, see:

[`RET-06.01 — Dense Retrieval and Embedding Compatibility`](../../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md)

## Prerequisites

- Canonical chapters: **RET-06**, **LLM-06** (at least READMEs + primary lessons)
- Python ≥ 3.10
- Prefer `uv` (repo convention)

## Difficulty

`intermediate`

## Estimated Time

`3–5 hours` (including reading primary lessons + optional extensions)

## Architecture

```text
SOURCE_DOCS
    → normalize_text
    → chunk_text(chunk_size, overlap)
    → HashEmbedder(space_id=A).encode
    → DenseRetriever exact top-k
    → mock_generate (citations / abstain)
```

Compatibility failure demo:

```text
Index encoded with space_id=A
Query encoded with space_id=B  → degraded hit-rate@3 (measured)
```

## Project Structure

```text
end-to-end-rag-mini/
├── README.md
├── requirements.txt
├── run_tests.py
├── src/
│   ├── normalize.py
│   ├── chunk.py
│   ├── corpus.py
│   ├── embed.py
│   ├── retrieve.py
│   ├── generate.py
│   ├── evaluate.py
│   ├── pipeline.py
│   └── __main__.py
└── tests/
    └── test_pipeline.py
```

## Setup

```bash
cd interview-readiness/labs/RET-LLM/end-to-end-rag-mini
# stdlib only for default mock path — no install required
# optional: uv run --with pytest pytest -q
```

## Implementation Steps

1. Read `normalize.py` / `chunk.py` — change `chunk_size` / `overlap` and observe chunk counts.
2. Read `embed.py` — note `space_id` as the compatibility contract.
3. Run baseline + mismatch demos; record measured `hit_rate@3`.
4. Run `--demo scenarios` — inspect correct / weak / insufficient / no-answer cases.
5. Trace a wrong or weak retrieval: was it embedding space, chunk boundaries, or generation abstain?

## How to Run

```bash
# from this lab directory
uv run --python 3.12 python -m src --demo all
uv run --python 3.12 python -m src --query "What is the VPN MFA rule?"
uv run --python 3.12 python run_tests.py
```

If `uv` is unavailable:

```bash
python -m src --demo all
python run_tests.py
```

## Expected Behavior

- Compatible mode: labeled queries retrieve the correct **document** ids among top-k chunks; password query cites `policy-reset#…`.
- Incompatible query space: hit-rate@3 is **≤** compatible baseline (often lower).
- `no_answer` / `insufficient_evidence` scenarios **abstain** and do not invent URLs/phone numbers.
- All numbers printed by the CLI are **measured on the fixed local corpus** — not production benchmarks.

## Actual Results

Filled after a real run in the Phase 1 report. Re-run locally to refresh.

## Tests

```bash
uv run --python 3.12 python run_tests.py
```

Coverage includes ingestion, chunk structure, relevant retrieval, citations, abstain/no-invent, and embedding mismatch.

## Failure Scenarios

| Case | Query intent | What to observe |
|---|---|---|
| correct | password reset | retrieve + cite `policy-reset` |
| wrong_retrieval_risk | cafeteria menu | weak/abstain — no menu docs |
| insufficient_evidence | exact SSO URL | abstain — detail not in corpus |
| no_answer | CEO mobile | abstain — refuse invention |
| embedding mismatch | same labels, bad `space_id` | measured hit-rate drop |

## Debugging

| Symptom | Likely cause | Check |
|---|---|---|
| hit-rate near 0 after “upgrade” | incompatible query space | compare `space_id` |
| Good doc, bad answer | context packing / abstain rules | `max_chunks`, `mock_generate` |
| Relevant text split oddly | chunk window | `chunk_size` / `overlap` |

## Engineering Trade-offs

- **Chunk size / overlap:** larger chunks improve local coherence, smaller improve precision of citations; overlap reduces boundary misses.
- **Hash embedder:** offline + deterministic; not real semantic similarity.
- **Exact top-k:** correct for tiny N; ANN belongs to larger corpora (RET-06.02).
- **Retrieval depth `k`:** higher k can raise hit-rate while packing noise into context.
- **Context size (`max_chunks`):** more evidence vs more distraction.
- **Abstention:** safer than hallucination; may over-abstain on weak mock scores.
- **Mock vs real generation:** mock is default; real LLM is optional extension only.

## Production Considerations

Keep short — full production belongs to PROD labs:

- ingestion pipelines + schema validation
- embedding model lifecycle / version pins
- index rebuilds and online updates
- evaluation harness (see **LAB-02**)
- stage-level observability
- access control / data classification
- cost and latency budgets
- failure handling and fallbacks

## Interview Questions

Skills demonstrated: end-to-end RAG assembly, failure localization (retrieval vs generation), embedding compatibility diagnosis, citation discipline, abstention.

Applied questions:

1. Why did you choose this chunking strategy?
2. What happens when the relevant document is not retrieved?
3. How would you distinguish retrieval failure from generation failure?
4. How would you evaluate retrieval independently from answer generation?
5. What would change when moving from this local implementation to production?
6. Why did changing only the query `space_id` degrade hit-rate?

## Extensions

- Optional local real embedder / LLM behind `--mode real` (keep mock default)
- Lexical candidates + merge (optional; see RET-08.01 reference_only — not part of this lab’s primary path)
- Hand off labeled queries to **LAB-02** for Recall@k / Precision@k / MRR

## Dependencies

`requirements.txt` — **stdlib baseline**; `pytest` optional.

## Ownership Reminder

This lab **applies** RET/LLM concepts. It is not a second canonical textbook for dense retrieval, evaluation methodology, or context engineering.
