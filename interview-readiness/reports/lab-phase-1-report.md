# Lab Phase 1 Report — LAB-01 + LAB-02

**Mode:** Controlled Lab Generation  
**Scope:** LAB-01 End-to-End RAG · LAB-02 Retrieval Evaluation only  
**Stop condition:** met (no LAB-03+)

---

## LAB-01 Implementation

### Identity

| Field | Value |
|---|---|
| lab_id | LAB-01 |
| title | End-to-End RAG |
| type | build |
| difficulty | intermediate |
| path | `interview-readiness/labs/RET-LLM/end-to-end-rag-mini/` |

Expanded the existing seed in place (not replaced).

### Files created/changed

| Path | Action |
|---|---|
| `src/normalize.py` | created |
| `src/chunk.py` | created |
| `src/corpus.py` | rewritten (SourceDocument, ingest_and_chunk, SCENARIOS) |
| `src/embed.py` | preserved (HashEmbedder + space_id) |
| `src/retrieve.py` | updated for chunks |
| `src/generate.py` | citations + abstain rules |
| `src/evaluate.py` | hit_rate@k on doc ids |
| `src/pipeline.py` | baseline / mismatch / scenarios |
| `src/__main__.py` | CLI `--demo all\|scenarios\|…` |
| `tests/test_pipeline.py` | expanded behavioral tests |
| `run_tests.py` | stdlib runner |
| `README.md` | full LAB-01 contract |
| `requirements.txt` | unchanged (stdlib + optional pytest) |

### Canonical lessons

```yaml
primary: [RET-06.01, RET-06.02, RET-06.03, RET-03.01, RET-08.01, LLM-06.02]
supporting: [RET-02.01, RET-04.01, RET-09.01, LLM-06.01, ENG-02.01, PROD-05.01]
reference_only: [RET-10.01, RET-10.02, RET-12.README, PROD-03.README]
```

Aligned with curated `lab-map.yaml`. RET-08.01 is mapped as primary per map; default implementation remains dense-mock (hybrid is an optional extension pointer only).

### Domains

RET (primary), LLM (context/generation support), ENG (Python/tests), PROD (production perspective only).

### Dependencies

- **Required:** Python ≥3.10 stdlib only  
- **Optional:** `pytest` (listed in `requirements.txt`)  
- No LangChain / LlamaIndex / vector DB / paid APIs

### Execution mode

`mock` (deterministic HashEmbedder + mock_generate). No API key.

### Tests

```text
uv run --python 3.12 python run_tests.py
→ 13 passed, 0 failed
```

Covers: ingestion, normalize, chunk structure, relevant retrieval, hit-rate baseline, embedding mismatch, no-answer abstain, insufficient evidence, wrong-retrieval abstain, citations ↔ source chunks.

### Actual outputs (measured this run)

Command: `uv run --python 3.12 python -m src --demo all`

| Mode | Measured |
|---|---|
| compatible | `hit_rate@3=0.800`; password query cites `policy-reset#c0` (+ distractor chunk) |
| incompatible-query-space | `hit_rate@3=0.400` (≤ baseline) |
| correct scenario | abstained=False; citations include `policy-reset#c0` |
| wrong_retrieval_risk | abstained=True; reason=`wrong_or_mismatched_retrieval` |
| insufficient_evidence | abstained=True; reason=`insufficient_evidence` |
| no_answer | abstained=True; no invented phone/CEO facts |

These are **lab-scale measurements** on a fixed local corpus — not production benchmarks.

### Trade-offs (implemented)

chunk size/overlap · hash embedder vs real embeddings · exact top-k · retrieval depth k · max_chunks context packing · abstention vs hallucination · mock vs optional real generation

### Limitations

- Hash embedder is not semantic; distractor chunks can rank unexpectedly.
- Default path is dense-mock only (hybrid not implemented despite RET-08.01 map membership).
- Hit-rate@3 is a tiny labeled proxy — full metric suite lives in LAB-02.

---

## LAB-02 Implementation

### Identity

| Field | Value |
|---|---|
| lab_id | LAB-02 |
| title | Retrieval Evaluation and Failure Analysis |
| type | evaluate |
| difficulty | intermediate |
| path | `interview-readiness/labs/RET/retrieval-evaluation-mini/` |

New lab directory (no prior seed). Independent corpus/judgments (no import from LAB-01).

### Files created/changed

| Path | Action |
|---|---|
| `src/corpus.py` | documents + binary judgments |
| `src/retrieve.py` | TF·IDF cosine lexical retriever + ablation knobs |
| `src/metrics.py` | recall_at_k, precision_at_k, reciprocal_rank, mean_metric |
| `src/diagnose.py` | RET-11-style failure labels |
| `src/evaluate.py` | harness + compare_runs |
| `src/__main__.py` | baseline vs ablation CLI |
| `tests/test_metrics.py` | metric + taxonomy tests |
| `run_tests.py` | stdlib runner |
| `README.md` | full LAB-02 contract |
| `requirements.txt` | stdlib + optional pytest |

### Canonical lessons

```yaml
primary: [RET-10.01, RET-10.02, RET-10.03, RET-10.04, RET-11.01, RET-11.02]
supporting: [RET-05.01, RET-06.01, RET-08.01]
reference_only: [LLM-06.01, LLM-08.01, RET-11.03]
```

**nDCG omitted** — binary judgments only (graded relevance stays in RET-10.02 teaching).

### Domains

RET (primary), LLM (reference only — generation not scored here).

### Dependencies

stdlib only for default path; optional pytest.

### Execution mode

`mock` / local deterministic lexical retrieval.

### Tests

```text
uv run --python 3.12 python run_tests.py
→ 10 passed, 0 failed
```

Covers perfect/partial/zero/rank-1/later-rank metrics, taxonomy labels, live baseline run.

### Actual outputs (measured this run)

Command: `uv run --python 3.12 python -m src --demo both` (k=3)

| Run | mean Recall@3 | mean Precision@3 | MRR@3 |
|---|---:|---:|---:|
| baseline (stopwords + title_boost=2) | 1.000 | 0.333 | 1.000 |
| ablation (keep stopwords + title_boost=1) | 1.000 | 0.333 | 0.917 |

Notable per-query effect: `q-para` RR `1.00 → 0.50` with label `relevant_retrieved_but_ranked_poorly` after ablation. `q-none` classified as `no_relevant_in_corpus_but_results_returned` (held out of answerable metric means).

### Ablation

| Knob | Baseline | Ablation |
|---|---|---|
| drop_stopwords | True | False |
| title_boost | 2.0 | 1.0 |

**What changed?** Lexical representation/scoring knobs.  
**Why?** Controlled RET-10.03-style experiment.  
**Metric expected to respond:** MRR / ranking quality (Recall@k may stay flat).  
**What happened:** Recall@3 unchanged; MRR@3 dropped 1.000→0.917 via paraphrase ranking degradation.  
**Meaning:** Representation changes can hurt ranking without moving Recall@k — diagnose before “tuning.”

### Trade-offs

tiny judgment set · binary-only metrics · lexical-only retriever · transparent functions vs eval libraries

### Limitations

- Corpus is tiny; metrics are pedagogical, not statistically confident.
- Paraphrase case happens to retrieve under baseline lexical scoring — still useful when ablation degrades rank.
- `lab-map.yaml` still lists LAB-02 as `planned` with no `seed_path` (see Remaining Risks).

---

## Cross-Lab Validation

| Check | Result |
|---|---|
| Progression | LAB-01 build/observe → LAB-02 evaluate/diagnose/improve |
| Duplication | LAB-02 does not re-teach dense RAG; LAB-01 does not own full RET-10 metrics |
| Ownership | Labs apply canonical lessons; docs remain source of truth |
| Boundaries | RET owns retrieval/eval; LLM supports generation in LAB-01 only; PROD is perspective-only |
| Reproducibility | Both labs: `uv run --python 3.12 python -m src` + `run_tests.py`, mock default |
| Coupling | No shared Python imports; thematic corpus similarity only |

---

## Validation Results

Executed from repo root `enterprise-genai-engineering/`:

```text
validate-labs: OK (labs_in_map=13 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'])
validate-generated-artifacts: OK (152 files)
validate-links: checked=2150 missing=0
validate-ownership: OK
  (canonical_owner_concepts=236; override_chapters=28; ambiguous=0; blocked=0)
```

Commands:

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-labs.py
uv run --python 3.12 python interview-readiness/scripts/validate-generated-artifacts.py
uv run --python 3.12 python interview-readiness/scripts/validate-links.py
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-ownership.py
```

---

## Repository Safety

| Path | Status |
|---|---|
| `docs/` | clean (no Phase 1 edits; `git status --short -- docs/` empty) |
| `cheatsheets/` | unchanged (73 files; not edited this phase) |
| `interview/` | unchanged (75 files; not edited this phase) |
| `manifest/lab-map.yaml` | **unchanged** (no correction applied) |
| LAB-03 seed `labs/AGT/agent-runtime-tool-loop-mini/` | not modified this phase |

---

## Remaining Risks

1. **`lab-map.yaml` status lag:** LAB-01/LAB-02 are implemented on disk, but the curated map still says `status: planned` and LAB-02 has no `seed_path` / `existing_seeds` entry. Per Phase 1 rules this was **not** auto-updated — recommend a deliberate Phase 1.1 manifest patch after review:
   - LAB-01 `status: seed-implemented` → `implemented` (or keep seed-implemented)
   - LAB-02 add `seed_path: interview-readiness/labs/RET/retrieval-evaluation-mini/` and status update
2. **RET-08.01 primary on LAB-01** without hybrid implementation — map-compliant as optional extension only; learners should not assume hybrid is required to complete the lab.
3. **Mock dense distractors** in LAB-01 can cite secondary chunks alongside the correct doc — useful for teaching context noise; not a bug, but interview answers should call it out.

---

## Quality Gate

| Gate | Status |
|---|---|
| LAB-01 real build exercise | ✓ |
| LAB-02 real evaluation/debugging exercise | ✓ |
| Both reproducible (mock, local) | ✓ |
| Apply canonical concepts; no re-teach | ✓ |
| RET/LLM boundaries preserved | ✓ |
| Outputs measured, not fabricated | ✓ |
| Tests pass | ✓ (13 + 10) |
| Validators pass | ✓ |
| docs/ untouched | ✓ |
| Existing CS/IV untouched | ✓ |
| Stop before LAB-03+ | ✓ |

**Phase 1 complete. STOP for review.**
