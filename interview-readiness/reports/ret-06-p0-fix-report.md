# RET-06 P0 Fix Report

## Problem

The only interview artifact covering RET-06 was `interview/RET/dense-retrieval-and-rag-retrieval.md`, a **RAG composite** in which most questions primarily owned non-RET-06 lessons. Audit scored interview quality **7.0/10** with ownership **BLEED** — unsafe as the canonical RET-06 `test` artifact (P0-1).

## Old Artifact

| Field | Value |
|---|---|
| Path | `interview-readiness/interview/RET/dense-retrieval-and-rag-retrieval.md` |
| Total questions | 12 |
| Primary RET-06 lesson IDs | **5** (Q1 `RET-06.01`, Q3 `RET-06.02`, Q4 `RET-06.03`, Q10 `RET-06.02`, Q11 `RET-06.01`) |
| Primary non-RET-06 IDs | **7** (Q2 `RET-05`/`RET-08`, Q5 `RET-11`, Q6 `RET-08`, Q7 `RET-01`/`LLM-06`, Q8 `RET-10`/`LLM-06`, Q9 `RET-10`, Q12 `LLM-06`) |
| Why it failed | Majority of questions test lexical/hybrid/eval/diagnostics/context/RAG behavior outside RET-06 ownership; filename and frontmatter presented it as the RET-06 interview |

## New Canonical Artifact

| Field | Value |
|---|---|
| Path | `interview-readiness/interview/RET/RET-06-dense-retrieval.md` |
| Naming | Matches dedicated cheatsheet slug `RET-06-dense-retrieval.md` |
| Mode | `test` |
| Total questions | **12** |
| RET-06-owned questions | **10** (Q1–Q10 map to `RET-06.01` / `.02` / `.03`) |
| Boundary questions | **2** (Q11 stage hand-off vs RET-08/09; Q12 dense vs lexical without absorbing RET-05/08/10) |
| Reference-only (no re-teach) | Boundary answers name RET-05/08/09/10 as hand-offs only |
| Difficulty mix | junior 2 · mid 7 · senior 3 |

## Ownership Comparison

| | Old (legacy composite) | New (canonical) |
|---|---|---|
| Canonical for RET-06? | No (but was treated as sole IV) | **Yes** |
| RET-06-primary Qs | 5 / 12 | **12 / 12** (10 core + 2 boundary centered on RET-06) |
| Foreign primary owners | RET-05, RET-08, RET-10, RET-11, RET-01, LLM-06 | **None** |
| Cheatsheet alignment | Mismatch (CS pure; IV composite) | Aligned with `cheatsheets/RET/RET-06-dense-retrieval.md` |

## Question Coverage

| Lesson | Questions |
|---|---|
| RET-06.01 | Q1 definition, Q2 compatibility, Q3 revision mismatch scenario, Q4 similarity/normalization, Q12 dense↔lexical boundary |
| RET-06.02 | Q5 exact guarantees, Q6 exact vs ANN scale trade-off, Q7 ANN latency vs guarantees |
| RET-06.03 | Q8 exact-ok/ANN-miss debug, Q9 both-fail inspect-first, Q10 layered param diagnosis |
| RET-06.README | Q11 stage boundary (dense vs fusion vs rerank) |

## Boundary Coverage

| Seam | Where tested | Re-teach? |
|---|---|---|
| RET-05 ↔ RET-06 | Q12 | No — decision criteria only |
| RET-06 ↔ RET-08 / RET-09 | Q11 | No — stage ownership only |
| RET-06 ↔ RET-10 | Q12 mention of formal methodology | No — deferred |
| LLM / AGT / PROD / generation | Not owned | N/A |

## Legacy Alias Handling

| Action | Detail |
|---|---|
| Preserved | `dense-retrieval-and-rag-retrieval.md` **not deleted**; questions untouched |
| Front matter | `status: legacy`, `alias_of: interview/RET/RET-06-dense-retrieval.md`, `canonical_chapter: RET-06` |
| Body banner | Title marked `(LEGACY)`; blockquote states non-canonical + link to dedicated artifact |

## Validation Results

```text
validate-manifest: OK
validate-links: checked=2150 missing=0
validate-ownership: OK
validate-generated-artifacts: OK (150 files)
git status -- docs/: clean
```

Manual: new Paths resolve to RET-06.01–.03 and README under `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/`.

## Files Changed

1. **Created** `interview-readiness/interview/RET/RET-06-dense-retrieval.md`
2. **Updated** `interview-readiness/interview/RET/dense-retrieval-and-rag-retrieval.md` (alias metadata + banner only)
3. **Created** `interview-readiness/reports/ret-06-p0-fix-report.md`

## Files Intentionally Not Changed

- `docs/**` (untouched)
- RET-06 cheatsheet
- All other interview sets / cheatsheets / chapters
- Templates, validators, generation scripts, manifests
- PROD-05 and all other P1/P2 backlog items

## P0 Resolution

**RESOLVED.**

Acceptance checklist:

| Criterion | Status |
|---|---|
| Dedicated RET-06 interview primarily owns RET-06 | ✓ |
| Exactly one clear canonical RET-06 IV | ✓ `RET-06-dense-retrieval.md` |
| Legacy preserved and marked alias | ✓ |
| Questions have RET-06 purpose | ✓ |
| Answers RET-06-centered | ✓ |
| Boundaries without re-teach | ✓ |
| Links resolve | ✓ |
| Validators pass | ✓ |
| `docs/` untouched | ✓ |

## Remaining P1/P2 Issues

Unchanged from `post-bulk-quality-audit.md` (not fixed in this pass):

- **P1 backlog** (examples): PROD-05 legacy naming; ENG-02/05 coverage; AGT-05/06/07 seams; PROD-09↔AGT-11; ENT-03/05/08; RET-10.04 / RET-11.01 thin coverage; LLM-05/10 boundary gaps; AIF-01↔AIF-03
- **P2 backlog:** front-matter minimalism elsewhere; CS↔IV HV cross-links; dual-ID/single-Path; word-count nits; junior underweight patterns

RET-06-specific former P1s (unmarked alias; CS↔IV mismatch) are addressed by this fix; broader RET P1-5 (LLM IDs sparse on *other* dedicated RET sets) remains out of scope.
