# Lab Phase 1 Freeze Report — LAB-01 + LAB-02

**Pass type:** Final targeted correction (truthfulness + freeze)  
**Scope:** LAB-01, LAB-02, `lab-map.yaml`, this report only  
**Verdict:** READY TO FREEZE

---

## 1. Final Status

```text
READY TO FREEZE
```

---

## 2. LAB-01 Changes

Documentation / mapping only — no retrieval feature expansion.

| Change | Detail |
|---|---|
| FIX A | Moved `RET-08.01` from `primary` → `reference_only` (hybrid not implemented; optional extension pointer only) |
| FIX A | README canonical table + front matter updated to match |
| FIX B | Added **HashEmbedder Limitation** section (teaching substitute ≠ semantic/production embeddings; links RET-06.01) |
| Extensions | Clarified RET-08 is reference_only / optional |

Code paths (`HashEmbedder`, dense-mock retrieve, abstain scenarios) unchanged in this pass.

---

## 3. LAB-02 Changes

Documentation / interpretation only — metrics code unchanged.

| Change | Detail |
|---|---|
| FIX C | Documented measured baseline vs ablation table; Recall@k vs MRR interpretation; `q-para` RR `1.00 → 0.50` |
| FIX D | Explicit `q-none` methodology: answerable metrics vs no-answer/corpus-coverage diagnostics |

No new metrics, no nDCG, no framework additions.

---

## 4. Manifest Changes

`interview-readiness/manifest/lab-map.yaml` — LAB-01 / LAB-02 only.

| Lab | status | path |
|---|---|---|
| LAB-01 | `planned` → **`implemented`** | `seed_path` preserved: `interview-readiness/labs/RET-LLM/end-to-end-rag-mini/` |
| LAB-02 | `planned` → **`implemented`** | **added** `seed_path: interview-readiness/labs/RET/retrieval-evaluation-mini/` |

Also updated:

- `existing_seeds`: LAB-01 note + status; **added** LAB-02 seed entry
- LAB-01 `capability_clusters`: `dense/hybrid` → `dense-mock`
- LAB-01 `canonical_lessons`: `RET-08.01` moved to `reference_only`

**Unrelated entries (LAB-03–LAB-13, optional/deferred):** unchanged.

---

## 5. Canonical Mapping

```yaml
LAB-01:
  primary: [RET-06.01, RET-06.02, RET-06.03, RET-03.01, LLM-06.02]
  supporting: [RET-02.01, RET-04.01, RET-09.01, LLM-06.01, ENG-02.01, PROD-05.01]
  reference_only: [RET-08.01, RET-10.01, RET-10.02, RET-12.README, PROD-03.README]

LAB-02:
  primary: [RET-10.01, RET-10.02, RET-10.03, RET-10.04, RET-11.01, RET-11.02]
  supporting: [RET-05.01, RET-06.01, RET-08.01]
  reference_only: [LLM-06.01, LLM-08.01, RET-11.03]
```

**RET-08.01 decision:** Option 2 — reference_only on LAB-01. Canonical RET-08.01 owns candidate-generation / hybrid complementarity; LAB-01 default path is single dense-mock retriever only.

---

## 6. Validation Results

```text
validate-labs: OK (labs_in_map=13 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'])
validate-generated-artifacts: OK (152 files)
validate-links: checked=2150 missing=0
validate-ownership: OK
  (canonical_owner_concepts=236; override_chapters=28; ambiguous=0; blocked=0)
```

---

## 7. Execution Results

### LAB-01 tests

```text
uv run --python 3.12 python run_tests.py
→ 13 passed, 0 failed
```

### LAB-01 demo (measured)

```text
uv run --python 3.12 python -m src --demo all

compatible:               hit_rate@3=0.800; cites policy-reset#c0
incompatible-query-space: hit_rate@3=0.400 (degraded vs compatible)
correct:                  abstained=False; citations include policy-reset#c0
wrong_retrieval_risk:     abstained=True; reason=wrong_or_mismatched_retrieval
insufficient_evidence:    abstained=True; reason=insufficient_evidence
no_answer:                abstained=True; no invented phone/CEO facts
```

### LAB-02 tests

```text
uv run --python 3.12 python run_tests.py
→ 10 passed, 0 failed
```

### LAB-02 baseline / ablation (measured)

```text
uv run --python 3.12 python -m src --demo both

Baseline:  Recall@3=1.000  Precision@3=0.333  MRR@3=1.000
Ablation:  Recall@3=1.000  Precision@3=0.333  MRR@3=0.917
q-para:    RR 1.00 → 0.50  (relevant_retrieved_but_ranked_poorly)
q-none:    no_relevant_in_corpus_but_results_returned (excluded from answerable means)
```

Lab-scale measured outputs — not production benchmarks.

---

## 8. Regression Results

```text
docs/: unchanged
cheatsheets/: unchanged
interview/: unchanged
LAB-03 seed: unchanged
LAB-03+: not generated
```

No hybrid / BM25 / vector DB / LangChain / eval-framework dependencies added.

---

## 9. Remaining Issues

```text
None.
```

---

## Freeze Criteria Checklist

| Criterion | Status |
|---|---|
| LAB-01 mapping matches implementation | ✓ |
| LAB-02 mapping matches implementation | ✓ |
| HashEmbedder limitation explicit | ✓ |
| Recall vs MRR distinction explicit | ✓ |
| q-none methodology explicit | ✓ |
| lab-map reflects LAB-01/02 state | ✓ |
| tests pass | ✓ |
| validators pass | ✓ |
| measured demos execute | ✓ |
| docs/ unchanged | ✓ |
| cheatsheets/ unchanged | ✓ |
| interview/ unchanged | ✓ |
| LAB-03 seed unchanged | ✓ |
| no unnecessary dependencies | ✓ |
| no artificial scope expansion | ✓ |

**STOP.** Phase 2 / LAB-03+ not started.
