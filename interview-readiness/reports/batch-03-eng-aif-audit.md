# Batch 03 Audit — ENG / AIF

**Date:** 2026-11-25  
**Contract:** Docs teach · Cheatsheets compress · Interview sets test  
**Selection:** `interview-readiness/reports/batch-03-selection.md`

---

## 1. Scope

- Domains newly validated at batch scale: **ENG**, **AIF**
- Artifacts: **4 cheatsheets** + **4 interview sets** (8 learner-facing)
- No labs, system-design, debugging packs, project stories, tools reference
- `docs/` read-only

---

## 2. Selected Chapters

| Domain | Chapter | Title | Ownership |
|---|---|---|---|
| ENG | ENG-06 | Networking Fundamentals | reviewed |
| ENG | ENG-07 | Database Fundamentals | reviewed |
| AIF | AIF-03 | Machine Learning Foundations | reviewed |
| AIF | AIF-05 | Representation Learning | reviewed |

Rationale summarized in the selection report: clear ownership, interview density, structural difference from RET/AGT/PROD batches.

---

## 3. Artifact Inventory

| Domain | Chapter | Artifact | Path | Mode | Size/Count | Validation |
|---|---|---|---|---|---:|---|
| ENG | ENG-06 | Cheatsheet | `interview-readiness/cheatsheets/ENG/ENG-06-networking-fundamentals.md` | compress | 560 words | PASS |
| ENG | ENG-06 | Interview | `interview-readiness/interview/ENG/ENG-06-networking-fundamentals.md` | test | 12 Q | PASS |
| ENG | ENG-07 | Cheatsheet | `interview-readiness/cheatsheets/ENG/ENG-07-database-fundamentals.md` | compress | 542 words | PASS |
| ENG | ENG-07 | Interview | `interview-readiness/interview/ENG/ENG-07-database-fundamentals.md` | test | 13 Q | PASS |
| AIF | AIF-03 | Cheatsheet | `interview-readiness/cheatsheets/AIF/AIF-03-machine-learning-foundations.md` | compress | 516 words | PASS |
| AIF | AIF-03 | Interview | `interview-readiness/interview/AIF/AIF-03-machine-learning-foundations.md` | test | 13 Q | PASS |
| AIF | AIF-05 | Cheatsheet | `interview-readiness/cheatsheets/AIF/AIF-05-representation-learning.md` | compress | 488 words | PASS |
| AIF | AIF-05 | Interview | `interview-readiness/interview/AIF/AIF-05-representation-learning.md` | test | 13 Q | PASS |

Mandatory cheatsheet section contract followed for all four sheets.

---

## 4. Ownership Audit

| Chapter | Concept | Canonical Owner | Usage | Status |
|---|---|---|---|---|
| ENG-06 | Layers / addressing / TCP-UDP | ENG-06.01–02 | Compressed + tested | OK |
| ENG-06 | DNS / HTTP / HTTPS / REST / lifecycle | ENG-06.03–08 | Compressed + tested | OK |
| ENG-06 | Serialization / distributed troubleshooting | ENG-06.09–10 | Compressed + tested | OK |
| ENG-07 | Relational / SQL / schema / keys | ENG-07.01–04 | Compressed + tested | OK |
| ENG-07 | Indexes / transactions / normalization | ENG-07.05–07 | Compressed + tested | OK |
| ENG-07 | Execution / NoSQL / modeling | ENG-07.08–10 | Compressed + tested | OK |
| AIF-03 | Formulation / paradigms / data+leakage | AIF-03.01–03 | Compressed + tested | OK |
| AIF-03 | Bias–variance / eval / metrics | AIF-03.04–06 | Compressed + tested | OK |
| AIF-05 | Feature eng vs representation learning | AIF-05.01 | Compressed + tested | OK |
| AIF-05 | Embeddings / spaces / metrics / quality | AIF-05.02–04 | Compressed + tested | OK |
| — | Vector/ANN retrieval indexes | RET-04/06 | Referenced only | OK |
| — | Retrieval evaluation methodology | RET-10 | Referenced only | OK |
| — | LLM embedding interfaces | LLM-04 | Referenced only | OK |
| — | Prod networking/ops / serving | PROD | Referenced only | OK |
| — | Enterprise integration / data governance | ENT-06 / ENT-05 | Referenced only | OK |

No lesson-title-proxy ownership. No invented ownership.

---

## 5. Cheatsheet Quality Audit

| Chapter | Words | Required sections | Concept coverage | Duplication | Boundary quality |
|---|---:|---|---|---|---|
| ENG-06 | 560 | All present | Network→API→debug arc | Compress, not textbook | PROD/ENT/LLM refs only |
| ENG-07 | 542 | All present | Model→integrity→index/tx→NoSQL | Compress | RET/AGT/ENT refs only |
| AIF-03 | 516 | All present | Formulate→generalize→evaluate→select | Compress | RET-10/LLM-08/PROD deferred |
| AIF-05 | 488 | All present | Rep→embedding→metric→quality | Compress | RET-06/LLM-04/AIF-07 deferred |

All within ~400–700 target; none padded to fill.

---

## 6. Interview Quality Audit

### ENG-06 (12)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 3 |
| Types | definition, trade-off, why, debugging, comparison, how, failure-analysis, scenario, architecture |
| Expected / weak answers | Complete |
| Reasoning | Layered diagnosis + REST vs HTTP + GenAI-call boundary without GenAI inflation |
| Canonical coverage | ENG-06.01–10 + README |

### ENG-07 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | definition, why, trade-off, comparison, how, scenario, architecture, failure-analysis |
| Expected / weak answers | Complete |
| Reasoning | Index economics, ACID, relational vs document, RET vector-index boundary |
| Canonical coverage | ENG-07.01–10 + README |

### AIF-03 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | why, comparison, failure-analysis, definition, how, scenario, trade-off, engineering-judgment, architecture, debugging |
| Expected / weak answers | Complete |
| Reasoning | Leakage, temporal splits, metric–decision fit, RAG-eval boundary |
| Canonical coverage | AIF-03.01–06 + README |

### AIF-05 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | definition, comparison, why, trade-off, how, failure-analysis, scenario, architecture, debugging, engineering-judgment |
| Expected / weak answers | Complete |
| Reasoning | Cosine vs Euclidean, geometry≠truth, RET/LLM ownership under failure scenarios |
| Canonical coverage | AIF-05.01–04 + README |

Framework/vendor inflation: none.

---

## 7. Duplication Audit

| Chapter | Compressed | Tested | Deferred | Duplicate teaching |
|---|---|---|---|---|
| ENG-06 | Layered mental model + traps | Diagnosis scenarios | Cloud/K8s/LB design | None material |
| ENG-07 | Integrity/index/tx judgment | Modeling + RET boundary | ORM/admin/distributed DB internals | None material |
| AIF-03 | ML workflow recall | Leakage/eval/selection | DL arches; LLM/RET eval systems | None material |
| AIF-05 | Geometry + quality | Metric fit + boundaries | ANN/RAG/transformer teaching | None material |

---

## 8. Cross-Domain Boundary Audit

| Boundary | Result |
|---|---|
| ENG-06 ↔ PROD / ENT | Clean — foundations vs ops/enterprise integration |
| ENG-06 ↔ LLM | Clean — provider-call diagnosis uses ENG-06 without LLM teaching |
| ENG-07 ↔ RET | Clean — DB indexes ≠ vector/retrieval indexes |
| ENG-07 ↔ AGT | Clean — persistence modeling ≠ memory architecture |
| ENG-07 ↔ ENT-05 | Clean — modeling ≠ data governance |
| AIF-03 ↔ RET-10 / LLM-08 | Clean — ML eval ≠ retrieval/LLM eval ownership |
| AIF-03 ↔ PROD | Clean — generalization gap before infra blame |
| AIF-05 ↔ RET-06 | Clean — representation foundations ≠ dense retrieval systems |
| AIF-05 ↔ LLM-04 | Clean — embedding concept ≠ LLM embedding interfaces |
| AIF-05 ↔ AIF-07 | Clean — no transformer re-teaching |
| ENG ↔ AIF | No false GenAI inflation in ENG artifacts |

---

## 9. Validation Results

Via `uv run --python 3.12 python …`:

| Validator | Result |
|---|---|
| `validate-manifest.py` | **OK** (426 content rows; 72 chapters) |
| `validate-links.py` | **OK** (2150 checked; 0 missing) |
| `validate-ownership.py` | **OK** (28 reviewed overrides; 0 ambiguous/blocked) |
| `validate-generated-artifacts.py` | **OK** (29 files) |

Targeted 8-artifact frontmatter/section/link/count checks: **PASS**.

No validator weakening; no infrastructure hotfix.

---

## 10. Regression Results

| Prior work | Status |
|---|---|
| Phase 1A RET | **PASS** |
| Phase 1B AGT | **PASS** |
| Phase 1C PROD | **PASS** |
| Batch 01 RET-05/08/10 | **PASS** |
| Batch 02 AGT-02/03/08 | **PASS** |
| `docs/` untouched | **PASS** (`git status -- docs/` clean) |

---

## 11. Problems

### P0

None.

### P1

None.

### P2

1. **ENG-06/07 lesson breadth** — 10 lessons each compressed into ~550-word sheets; intentional lossy compression; deep detail remains in docs.
2. **AIF-03.01 missing curriculum interview heading** — known from interview-map; IR set supplies reasoning questions without claiming to fix docs.
3. **Host Python shim** — validators still require `uv run --python 3.12`.

---

## 12. Batch Verdict

```text
BATCH APPROVED
```

---

## 13. Recommended Next Batch

**Smallest logical next batch:** cheatsheet + interview for **LLM-05** and **LLM-06** only (inference/generation + context engineering)—first controlled LLM-domain pair, with hard boundaries against AIF-07 transformers and RET retrieval ownership.

Do not auto-expand remaining ENG/AIF or other domains until that pair is reviewed.
