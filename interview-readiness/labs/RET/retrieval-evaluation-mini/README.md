---
artifact_type: lab
mode: apply
lab_id: LAB-02
type: evaluate
domains: [RET, LLM]
canonical_lessons:
  primary: [RET-10.01, RET-10.02, RET-10.03, RET-10.04, RET-11.01, RET-11.02]
  supporting: [RET-05.01, RET-06.01, RET-08.01]
  reference_only: [LLM-06.01, LLM-08.01, RET-11.03]
concepts_applied:
  - Relevance judgments (binary)
  - Recall@k / Precision@k / MRR@k
  - Controlled ablation
  - Retrieval failure triage labels
difficulty: intermediate
estimated_time: 2-4 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-02 — Retrieval Evaluation and Failure Analysis

> **Mode:** apply / operationalize  
> **Does NOT own concepts** — canonical teaching remains in `docs/`  
> **Runtime:** deterministic local lexical retriever (no API key)

## Goal

Build a small retrieval evaluation harness that separates **retrieval quality** from **generation quality**, and answer:

> Is retrieval actually working, and if not, why?

Flow:

```text
Queries → Judgments → Retriever → Retrieved IDs
  → Metrics → Failure analysis → Hypothesis
  → Retrieval change → Re-run → Compare
```

## Engineering Problem

You have a tiny labeled judgment set. Implement transparent metrics, classify failures, run one controlled ablation, and explain the measured deltas—without building a benchmark platform.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| RET | primary — judgments, metrics, ablations, failure triage |
| LLM | reference — generation quality is out of band; do not confuse with retrieval metrics |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Test queries / eval questions | [`docs/04-RET/RET-10-.../01-...`](../../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md) | primary — judgment set design |
| Judgments + metrics | [`docs/04-RET/RET-10-.../02-...`](../../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | primary — Recall@k, Precision@k, MRR |
| Baselines / ablations | [`docs/04-RET/RET-10-.../03-...`](../../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md) | primary — stopword/title-boost ablation |
| Reproducible report | [`docs/04-RET/RET-10-.../04-...`](../../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/04-Reproducible-Retrieval-Benchmark-and-Report.md) | primary — tiny lab report shape |
| Failure taxonomy | [`docs/04-RET/RET-11-.../01-...`](../../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md) | primary — classify before changing |
| Layered diagnostics | [`docs/04-RET/RET-11-.../02-...`](../../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md) | primary — hypothesis text |
| Lexical retrieval | RET-05.01 | supporting — TF-IDF cosine toy retriever |
| Dense / hybrid | RET-06.01 / RET-08.01 | supporting pointers when paraphrase fails |

**nDCG:** omitted — this lab uses **binary** judgments only (graded relevance / nDCG stays in the canonical lesson).

## Concepts Applied

- Binary relevance judgments on a fixed corpus
- Transparent `recall_at_k` / `precision_at_k` / `reciprocal_rank`
- Mean aggregation for answerable queries only
- Separate handling for no-relevant queries
- Failure labels before parameter fiddling
- One controlled ablation with before/after metrics

## Prerequisites

- Canonical chapters: **RET-10**, **RET-06** (for strategy context)
- Optional: complete **LAB-01** first (progression), but LAB-02 runs independently
- Python ≥ 3.10; prefer `uv`

## Difficulty

`intermediate`

## Estimated Time

`2–4 hours`

## Architecture

```text
DOCUMENTS + JUDGMENTS
        │
        ▼
 LexicalRetriever (TF·IDF cosine)
   knobs: drop_stopwords, title_boost, k
        │
        ▼
 metrics.py (inspectable functions)
        │
        ▼
 diagnose.classify_retrieval_failure
        │
        ▼
 baseline vs ablation comparison
```

## Project Structure

```text
retrieval-evaluation-mini/
├── README.md
├── requirements.txt
├── run_tests.py
├── src/
│   ├── corpus.py
│   ├── retrieve.py
│   ├── metrics.py
│   ├── diagnose.py
│   ├── evaluate.py
│   └── __main__.py
└── tests/
    └── test_metrics.py
```

## Setup

```bash
cd interview-readiness/labs/RET/retrieval-evaluation-mini
# stdlib only for default path
```

## Implementation Steps

1. Read `metrics.py` — verify the formulas against RET-10.02.
2. Inspect `corpus.py` judgments — note `no_relevant` is held out of MRR/Recall averages.
3. Run baseline evaluation; record measured means.
4. For each non-ok row, read the failure labels + hypothesis **before** changing code.
5. Run ablation (`drop_stopwords=False`, `title_boost=1.0`); compare deltas.
6. Explain what changed and what the metrics mean (lab-scale only).

## How to Run

```bash
uv run --python 3.12 python -m src --demo both
uv run --python 3.12 python -m src --k 5 --demo baseline
uv run --python 3.12 python run_tests.py
```

Without `uv`:

```bash
python -m src --demo both
python run_tests.py
```

## Expected Behavior

- Metrics are in `[0, 1]` and match the hand-checkable functions in `metrics.py`.
- Easy exact queries should show high Recall@k on the baseline.
- Paraphrase queries may fail lexically — labels should mention strategy / query-document mismatch.
- Ablation prints measured before→after deltas (direction is an observation, not a claim of universal improvement).

## Actual Results

Measured on a Phase 1 freeze run (`uv run --python 3.12 python -m src --demo both`, k=3). Re-run locally to refresh; do not treat as a production benchmark.

| Run | Recall@3 | Precision@3 | MRR@3 |
|---|---:|---:|---:|
| Baseline (`drop_stopwords=True`, `title_boost=2.0`) | 1.000 | 0.333 | 1.000 |
| Ablation (`drop_stopwords=False`, `title_boost=1.0`) | 1.000 | 0.333 | 0.917 |

### Recall@k vs MRR (interpretation)

```text
Recall@k:
  Did we retrieve the relevant item(s) within the top k?
  (fraction of labeled relevant ids found in retrieved[:k])

MRR / RR@k:
  How highly was the first relevant item ranked?
  (1/rank of first hit; 0 if none in top k)
```

**Engineering lesson:** Recall@k can remain unchanged while ranking quality gets worse.

In this measured ablation, means stayed at Recall@3=`1.000` / Precision@3=`0.333`, but MRR@3 fell `1.000 → 0.917`. The driver was `q-para`:

```text
q-para RR: 1.00 → 0.50
  baseline top:  ['pwd-policy', ...]
  ablation top:  ['inc-runbook', 'pwd-policy', ...]
  label: relevant_retrieved_but_ranked_poorly
```

The relevant document was still retrieved within k=3 (Recall unchanged) but dropped from rank 1 to rank 2 (RR halved).

### `q-none` methodology

`q-none` (`parental leave for contractors in India`) has **empty relevance judgments** — no document in the corpus answers it.

```text
Answerable retrieval metrics
  → Recall@k / Precision@k / MRR@k over queries with ≥1 relevant id

No-answer / corpus-coverage diagnostics
  → q-none and similar; classified separately (e.g. no_relevant_in_corpus_but_results_returned)
```

`q-none` is **not** included in the answerable-query metric means.

Reason: Recall / Precision / MRR assume an answerable relevance judgment. A query with no relevant document in the corpus is a different diagnostic condition (corpus coverage / abstain policy) and must not be treated as ordinary retrieval failure without considering whether the corpus can support the query at all. See RET-10.02 on no-answer evaluation categories.

## Tests

```bash
uv run --python 3.12 python run_tests.py
```

Tests cover perfect / partial / zero / rank-1 / later-rank metric cases plus taxonomy labels and a live baseline run.

## Failure Scenarios / Debugging

| Label | Meaning | First check |
|---|---|---|
| `relevant_item_not_retrieved` | Relevant id absent | tokens, indexing, strategy |
| `relevant_retrieved_but_ranked_poorly` | Hit exists but low rank | scoring, distractors, title boost |
| `retrieval_depth_too_small` | Hit beyond k | raise k before redesign |
| `query_document_mismatch` | Vocabulary gap | query wording / doc text |
| `retrieval_strategy_mismatch` | Lexical unfit (e.g. paraphrase) | dense/hybrid pointer |
| `no_relevant_in_corpus_but_results_returned` | Unanswerable query | corpus coverage / abstain policy — not an answerable-metric miss |

## Ablation

| | Baseline | Ablation |
|---|---|---|
| `drop_stopwords` | `True` | `False` |
| `title_boost` | `2.0` | `1.0` |

Checklist (filled from measured freeze run above):

1. **What changed?** Stopword dropping off; title boost 2.0→1.0.
2. **Why was it changed?** Controlled RET-10.03-style representation/scoring change.
3. **What metric should respond?** MRR / ranking quality (Recall@k may stay flat).
4. **What actually happened?** Recall@3 unchanged at 1.000; MRR@3 1.000→0.917 via `q-para` RR 1.00→0.50.
5. **What does the result mean?** Ranking can degrade without Recall@k moving — diagnose before tuning randomly.

## Engineering Trade-offs

- Tiny judgment set → teachable, not statistically confident
- Binary relevance → no nDCG in this lab
- Lexical-only retriever → exposes paraphrase failures intentionally
- Transparent metrics vs evaluation libraries — libraries optional later

## Production Considerations

Real systems add: larger judgment sets, dataset versioning, confidence intervals, regression gates, multi-retriever comparison, experiment tracking, human review, evaluation governance. Do not build that platform here.

## Interview Questions

Skills: metric literacy without worship, retrieval-vs-generation blame separation, ablation discipline, failure triage.

Applied questions:

1. Recall@k improved but answer quality did not. What might explain this?
2. Why can high retrieval recall still produce poor answers?
3. When would MRR be more informative than Recall@k?
4. How would you debug a query with zero recall?
5. What would you change first if retrieval is failing?
6. How would you distinguish retrieval failure from generation failure?

## Cross-Lab Relationship

```text
LAB-01 Build RAG → observe retrieval behavior
        ↓
LAB-02 Evaluate retrieval → diagnose → improve
```

LAB-02 uses its **own** corpus/judgments (no hidden import from LAB-01).

## Dependencies

`requirements.txt` — **stdlib baseline**; `pytest` optional.

## Ownership Reminder

This lab **applies** RET-10 / RET-11. It does not re-own metrics definitions or failure taxonomy teaching.
