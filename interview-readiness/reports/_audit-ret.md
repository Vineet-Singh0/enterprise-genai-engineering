# Audit — RET (RET-01 … RET-12) Interview-Readiness Artifacts

**Date:** 2026-11-25  
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)  
**Canonical:** `docs/04-RET/` (read-only)  
**Scope:** 12 cheatsheets (`interview-readiness/cheatsheets/RET/`) + 12 interview files (`interview-readiness/interview/RET/`: 11 dedicated `RET-XX-*` + legacy alias `dense-retrieval-and-rag-retrieval.md` for RET-06; RET-06 has **no** dedicated interview file) = **149 interview questions**.

**Legacy classification (do not delete):** `interview-readiness/interview/RET/dense-retrieval-and-rag-retrieval.md` — Phase 1A composite “dense + RAG” set used as the sole RET-06 interview. User path alias `interview/RET/…` resolves here under `interview-readiness/`. No separate `interview/RET/` tree exists.

**Method:** Full inventory of all 24 learner-facing files; programmatic check of RET 7-field schema (Expected Answer / Interviewer Testing / Weak Answer / Canonical Lesson / Difficulty / type Tags), lesson-ID coverage, and path existence (all lesson Paths OK, including `LLM-06.02`); manual read of every cheatsheet; full read of RET-01, RET-06 alias, RET-10, RET-12 interviews; boundary/architecture questions read for all other chapters.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 12 / 12 |
| Dedicated interview sets | 11 / 12 (RET-06 served by legacy alias only) |
| Questions | 149 (mostly 12/chapter; RET-05 & RET-08 = 13; RET-10 = 15; RET-06 alias = 12) |
| Missing structural fields (RET schema × 149 Qs) | 0 |
| Broken / case-mismatched canonical Paths | 0 |
| Cheatsheet markdown link breaks | 0 |
| Cheatsheet size | 433–614 words; uniform 10-section template |
| Vendor leakage | None substantive |
| **Domain average** | **8.4 / 10** |
| P0 | 1 |
| P1 | 5 |
| P2 | 10 |

**Verdict:** Intra-RET ownership is generally strong (cheatsheets + dedicated interviews). The outlier is **RET-06**: its only interview is a legacy cross-domain RAG composite that primarily owns non-RET-06 lessons. Cross-domain RET↔LLM↔AGT signaling is thin outside RET-10 (and the RET-06 alias’s LLM bleed). Cheatsheets are consistently high quality.

---

## 2. 12-Row Matrix

| Chapter | CS | Interview file | Qs | Score /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---|---|---|---|---|---|---|
| RET-01 Foundations | ✅ | `RET-01-…` | 12 | **8.5** | Clean | Strong intra-RET map (Q11) | OK | OK-notes | No LLM-xx for retrieval-vs-answer; junior-heavy |
| RET-02 Ingestion | ✅ | `RET-02-…` | 12 | **9.0** | Clean | Strong (Q12 → 03/04/07/09/11) | OK | OK | None material |
| RET-03 Chunking | ✅ | `RET-03-…` | 12 | **9.0** | Clean | Strong (Q12 stage hand-offs) | OK | OK | None material |
| RET-04 Indexing | ✅ | `RET-04-…` | 12 | **8.5** | Clean | Good (Q11 coverage vs ranking) | OK | OK-notes | Auth-vs-filter trap in CS; no ENT ID in interview |
| RET-05 Lexical | ✅ | `RET-05-…` | 13 | **8.5** | Clean | Good (Q11 → 08/09/10/LLM) | OK | OK-notes | LLM named without LLM-06 ID; +1 Q vs uniform |
| RET-06 Dense | ✅ | **legacy only** `dense-retrieval-and-rag-retrieval.md` | 12 | **7.0** | **Bleed** | Mixed (good LLM seam; re-owns 05/08/10/11/01) | OK | **Alias** | No `RET-06-*` interview; 7/12 primary IDs non-06 |
| RET-07 Query/Constraints | ✅ | `RET-07-…` | 12 | **8.5** | Clean | Good intra-RET; ENT/AGT in CS only | OK | OK-notes | Interview omits ENT/AGT IDs present in CS Notes |
| RET-08 Hybrid/Candidates | ✅ | `RET-08-…` | 13 | **9.0** | Clean | Strong complementarity/fusion discipline | OK | OK | None material |
| RET-09 Ranking | ✅ | `RET-09-…` | 12 | **8.5** | Clean | Strong vs 08/10/11 (Q11) | OK | OK-notes | No Scope note; mid-heavy |
| RET-10 Evaluation | ✅ | `RET-10-…` | 15 | **8.5** | Clean | **Best RET↔AGT** (Q14 AGT-10) | OK | OK-notes | Lesson `.04` = 1 Q; LLM named without ID |
| RET-11 Diagnostics | ✅ | `RET-11-…` | 12 | **8.0** | Clean | Good vs 10/12 + gen split (Q12) | OK | OK-notes | Lesson `.01` thin (2 Qs); PROD named in CS only |
| RET-12 E2E Lab | ✅ | `RET-12-…` | 12 | **8.5** | Clean | Strong consumer/contract; light LLM/AGT/PROD | OK | OK-notes | Cross-domain IDs mostly prose, not LLM-/AGT-/PROD-xx |

**Domain average: (8.5+9.0+9.0+8.5+8.5+7.0+8.5+9.0+8.5+8.5+8.0+8.5) / 12 = 101.0 / 12 ≈ 8.42 → 8.4/10**

Status key: **OK** = no action; **OK-notes** = usable, P1/P2 pending; **Alias** = served by legacy filename.

---

## 3. RET↔Neighbor Watch

| Seam | Where covered | Assessment |
|---|---|---|
| **Intra-RET** (01↔12 stage ownership) | Every dedicated chapter has a boundary Q and CS Notes map | **Strong.** Stage hand-offs (ingestion→chunk→index→lexical/dense→query→hybrid→rank→eval→diag→integrate) are consistent and rarely over-claim. |
| **RET↔LLM** (retrieval vs generation / context) | RET-06 alias Q7/Q8/Q12 (LLM-06); RET-05 Q11; RET-10 Q14; RET-12 Q10/CS Notes; RET-01 distinction row | **Uneven.** Best explicit IDs live in the RET-06 *alias* (ironically the ownership problem). Dedicated RET-01/05/10/11/12 usually say “LLM” in prose without `LLM-06`/`LLM-08`. RET-06 **cheatsheet** has no LLM pointer despite RAG traps. |
| **RET↔AGT** | RET-10 CS + Q14 (AGT-10); RET-07 CS Notes (“Agent planning → AGT”); RET-12 CS Notes / Q12 prose | **Adequate only at RET-10.** RET-07/12 CS mention AGT; interviews do not cite `AGT-xx`. No AGT-11/12 seams. |
| **RET↔PROD / ENT** | RET-10 Q11 (PROD offline vs ops); RET-11 CS (PROD monitoring); RET-12 CS (PROD/ENT); RET-04/07 auth/filter traps | **Thin.** PROD/ENT appear as prose hand-offs; almost no `PROD-xx` / `ENT-xx` IDs in interviews. RET-07 CS correctly defers authorization policy to ENT; interview Q12 stays intra-RET. |
| **RET↔AIF** | RET-06 CS (AIF-05 representation theory ≠ RET-06 system behavior) | **Good on CS;** absent from RET-06 interview. |

---

## 4. Per-Chapter Notes

### RET-01 — Problem Formulation (8.5)
- Cheatsheet: excellent need/query/unit/relevance distinctions; defers metrics to RET-10.
- Interview: 12 Qs, schema complete; lessons `.01`×3 / `.02`×4 / `.03`×4 balanced. Q11 ownership map is exemplary.
- **P2:** “retrieval success vs answer success” never cites LLM-xx. Difficulty skew junior/mid (3/7/2).

### RET-02 — Ingestion (9.0)
- Identity/provenance/lifecycle compressed cleanly; Q12 routes chunk/index/query/ranking hypotheses correctly.
- No issues above P2-nit.

### RET-03 — Chunking (9.0)
- Objective-before-splitter framing; overlap-vs-boundary traps solid; Q12 in-scope vs elsewhere is clean.
- No issues.

### RET-04 — Representations & Indexing (8.5)
- Strong “index = derived state,” freshness, and eligibility-vs-relevance distinctions; Q11 coverage/ranking/e2e split good.
- **P2:** CS trap “search filter ≠ authorization” without ENT pointer in interview.

### RET-05 — Lexical (8.5)
- Matching-before-ranking, analyzer-before-BM25, hybrid/eval deferrals correct; 13 Qs with good debugging density.
- **P2:** Q11 names “LLM (context engineering)” without `LLM-06`; count non-uniform (+1).

### RET-06 — Dense (7.0) — **primary domain defect**
- **Cheatsheet quality high** (compatibility, ANN≠relevance recall, AIF-05 / RET-08/09/10 deferrals) — roughly 8.5–9.0 alone.
- **Interview = legacy alias only** (`dense-retrieval-and-rag-retrieval.md`):
  - No `RET-06-*` canonical filename; no `alias`/`legacy`/`alias_of` front-matter marker.
  - Primary Canonical Lesson IDs: **RET-06 on 5/12** (Q1, Q3, Q4, Q10, Q11); others primary-own RET-05, RET-08, RET-11, RET-01, RET-10 (×2), LLM-06.
  - Content quality of individual Qs is often good, but as a *RET-06 test set* it violates apply/compress/test ownership (re-tests hybrid, eval design, diagnostics, context packing).
- **P0:** sole RET-06 interview is a cross-chapter RAG composite, not a RET-06-owned set.
- **P1:** missing dedicated `RET-06-dense-retrieval…md` + unmarked alias (classify; **do not delete** legacy).

### RET-07 — Query & Constraints (8.5)
- Hard vs preference, trusted scope vs model filters, empty-result triage are interview-ready; CS correctly cites ENT/AGT.
- **P2:** interview boundary Q12 omits ENT/AGT IDs that CS Notes already state.

### RET-08 — Hybrid & Candidates (9.0)
- Complementarity, RRF vs score fusion, coverage≠size, ranker-cannot-recover-missing-candidates — all well tested (13 Qs).
- Prior batch audit findings still hold; no new material defects.

### RET-09 — Ranking & Reranking (8.5)
- Bi-/cross-encoder, depth types, score≠truth, Q11 “don’t claim metrics from RET-09” is strong ownership.
- **P2:** no Scope-note blockquote; mid-heavy (1/7/4).

### RET-10 — Evaluation (8.5)
- Claim-first eval, pooling bias, ablation hygiene, AGT-10 Q14 — best cross-domain chapter in RET.
- **P1:** lesson `.04` (reproducible report) covered by **1 Q** (Q13); `.02` has 7.
- **P2:** Q14 mentions LLM-side needs without `LLM-xx`; 15 Qs vs ~12 elsewhere.

### RET-11 — Diagnostics (8.0)
- Taxonomy/triage/confidence/regression gates well compressed; Q12 RET-10/11/12 + retrieval-vs-generation split good.
- **P1:** lesson `.01` (taxonomy/triage) only **2 Qs** while `.02` has 5 — triage foundation under-tested relative to RCA.
- **P2:** PROD monitoring hand-off only in CS Notes.

### RET-12 — E2E Integration (8.5)
- Consumer-independent retrieval, status semantics, evidence identity, “apply don’t re-teach 10/11” — strong synthesis; senior-heavy (6).
- **P2:** CS Notes name LLM/AGT/PROD/ENT; interview uses prose (“LLM-domain”, “AGT”, “PROD”) without chapter IDs; no AGT-12/PROD-12 style seam.

---

## 5. Issue Register

### P0 (1)
| # | Chapter | Issue |
|---|---|---|
| P0-1 | RET-06 | Sole interview artifact is legacy `dense-retrieval-and-rag-retrieval.md`: **7/12 questions primary-own non-RET-06 lessons** (RET-05/08/11/01/10×2/LLM-06). Violates test-mode ownership for RET-06. Retain file as classified legacy alias; needs a dedicated RET-06-owned interview (remediation not performed). |

### P1 (5)
| # | Chapter | Issue |
|---|---|---|
| P1-1 | RET-06 | No dedicated `RET-06-*` interview filename; alias has no front-matter `alias`/`legacy`/`alias_of` marker (tooling cannot classify). **Do not delete** legacy. |
| P1-2 | RET-06 CS↔IV | Cheatsheet is RET-06-pure; interview is RAG-composite — CS↔interview contract mismatch for the chapter. |
| P1-3 | RET-10 | Lesson `.04` tested by 1 Q only (reproducible report under-covered vs `.02`×7). |
| P1-4 | RET-11 | Lesson `.01` tested by 2 Qs only (taxonomy/triage thin vs layered RCA). |
| P1-5 | RET↔LLM (systemic seam) | Dedicated chapters that discuss answer/generation failure (01, 05, 10, 11, 12) lack stable `LLM-06`/`LLM-08` pointers; only the RET-06 alias carries explicit LLM-06 IDs. |

### P2 (10)
| # | Scope | Issue |
|---|---|---|
| P2-1 | RET-07 / 12 | ENT/AGT (and PROD) appear in CS Notes but not as interview boundary IDs. |
| P2-2 | RET-04 | Authorization-vs-filter trap lacks ENT pointer in interview. |
| P2-3 | RET-01 | Retrieval-vs-answer success distinction without LLM-xx. |
| P2-4 | RET-12 | Design-review Q12 names AGT/PROD in prose only; no AGT-12 / PROD readiness IDs. |
| P2-5 | RET-05 / 08 / 10 | Non-uniform Q counts (13/13/15 vs 12). |
| P2-6 | All CS | No `Scope note` blockquote pattern (ownership lived in mode banner + Notes); weaker than best PROD chapters for skimmable seams. |
| P2-7 | RET-06 CS | AIF-05 cited; no LLM hand-off despite “RAG answer quality” trap. |
| P2-8 | RET-01 / 09 | Difficulty mid-skew (few senior probes). |
| P2-9 | All | CS “High-Value Interview Questions” (3 each) not cross-indexed to interview Q numbers. |
| P2-10 | Front matter (all) | Minimal metadata (`artifact_type`, `mode`, lessons, concepts); no `chapter`, `status`, `alias_of`, `question_count`, or review date — same systemic gap as PROD audit. |

---

## 6. Systemic vs Local

### Systemic
1. **Front-matter minimalism** — cannot machine-detect aliases or review status (directly enables P1-1).
2. **Cross-domain ID sparsity** — intra-RET excellent; LLM/AGT/PROD/ENT mostly prose except RET-10↔AGT-10 and the RET-06 alias↔LLM-06.
3. **No Scope-note blockquotes** on cheatsheets (P2-6).
4. **Complete RET interview schema** on 149/149 Qs; Paths resolve; vendor-neutral; compress/test modes respected on dedicated `RET-XX-*` files.
5. **CS quality floor is high** — every sheet hits the template, stays in ~400–700 words, and defers neighbors in Notes.

### Local
- RET-06 alias ownership/naming (P0-1, P1-1, P1-2) — dominant domain issue.
- RET-10.04 / RET-11.01 lesson skew (P1-3, P1-4).
- RET-07/12/04 ENT·AGT·PROD pointer gaps (P2-1, P2-2, P2-4).

---

## 7. Recommended Order of Remediation (not performed — audit only)

1. **Author a dedicated `RET-06-dense-retrieval…` interview** owning `.01–.03` only; keep `dense-retrieval-and-rag-retrieval.md` as marked legacy alias (RAG/LLM composite or migrate Qs to LLM/RET-08/10 homes) — addresses P0-1, P1-1, P1-2.
2. Add 1–2 Qs for RET-10.04 and RET-11.01; rebalance (P1-3, P1-4).
3. Add explicit `LLM-06` / `AGT-10` / `ENT` / `PROD` pointers on dedicated boundary Qs for 01/05/07/10/11/12 (P1-5, P2-1–4).
4. Standardize Scope notes + front-matter `alias_of` / `chapter` fields (P2-6, P2-10).

---

## 8. Inventory Appendix

| Chapter | Cheatsheet | Interview | Qs | Diff mix (j/m/s) |
|---|---|---|---:|---|
| RET-01 | `cheatsheets/RET/RET-01-retrieval-problem-formulation-and-system-fundamentals.md` | `interview/RET/RET-01-…` | 12 | 3/7/2 |
| RET-02 | `…/RET-02-document-ingestion-and-retrieval-oriented-processing.md` | `…/RET-02-…` | 12 | 2/5/5 |
| RET-03 | `…/RET-03-chunking-and-document-structure.md` | `…/RET-03-…` | 12 | 2/6/4 |
| RET-04 | `…/RET-04-retrieval-representations-and-indexing.md` | `…/RET-04-…` | 12 | 1/6/5 |
| RET-05 | `…/RET-05-lexical-retrieval-and-sparse-search.md` | `…/RET-05-…` | 13 | 3/7/3 |
| RET-06 | `…/RET-06-dense-retrieval.md` | **`dense-retrieval-and-rag-retrieval.md` (legacy)** | 12 | 1/6/5 |
| RET-07 | `…/RET-07-query-processing-and-metadata-constraints.md` | `…/RET-07-…` | 12 | 1/6/5 |
| RET-08 | `…/RET-08-hybrid-retrieval-and-candidate-generation.md` | `…/RET-08-…` | 13 | 2/7/4 |
| RET-09 | `…/RET-09-ranking-reranking-and-relevance-optimization.md` | `…/RET-09-…` | 12 | 1/7/4 |
| RET-10 | `…/RET-10-retrieval-evaluation-and-experimental-design.md` | `…/RET-10-…` | 15 | 2/8/5 |
| RET-11 | `…/RET-11-retrieval-diagnostics-and-optimization.md` | `…/RET-11-…` | 12 | 1/6/5 |
| RET-12 | `…/RET-12-end-to-end-retrieval-integration-and-application-lab.md` | `…/RET-12-…` | 12 | 1/5/6 |

**Totals:** 12 CS + 12 IV files · **149** questions · domain average **8.4/10**.
