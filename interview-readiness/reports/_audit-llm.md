# Audit — LLM (LLM-01 … LLM-10) Interview-Readiness Artifacts

**Date:** 2026-11-25
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)
**Canonical:** `docs/03-LLM/` (read-only)
**Scope:** 10 cheatsheets (`cheatsheets/LLM/`) + 10 interview files (`interview/LLM/`) = **123 interview questions** (12 each for LLM-01–04, 07–08, 10; **13** each for LLM-05, 06, 09).

**Method:** Programmatic scan of all 20 files (front matter, headings, 7-field question schema, difficulty/type mix, lesson-ID ↔ path consistency, link existence with case sensitivity, cross-domain references, vendor leakage) plus full reads of LLM-01/04/05/09 and boundary / trade-off / scenario questions across all chapters; remaining mid-chapter definition/how/why content spot-read against canonical chapter READMEs. Watch seams checked: **LLM↔AIF-07**, **LLM↔RET**, **LLM↔AGT**, **LLM-05 vs PROD serving**, **LLM-09 vs PROD**.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 10 / 10 |
| Dedicated interview sets | 10 / 10 |
| Questions | 123 |
| Missing structural fields (Question / Expected Answer / What the Interviewer Is Testing / Common Weak Answer / Canonical Lesson ID+Path / Difficulty / Tags × 123) | 0 |
| Broken / case-mismatched canonical links (cheatsheet + interview) | 0 (linked endpoints resolve; README vs Readme casing matches each chapter) |
| ID ↔ path mismatches | 0 (paths resolve; dual-ID fields noted under P1) |
| Cheatsheet size | ~611–681 words; uniform compress template (Mode line, Core Definition, Mental Model, Distinctions, Trade-offs, Failures, Traps, HVQs, Canonical Lessons, Notes) |
| Vendor leakage | None substantive; Source Notes forbid rankings/prices; metric names (BLEU/ROUGE) appear as method vocabulary only |
| **Domain average** | **8.8 / 10** |
| P0 | 0 |
| P1 | 3 |
| P2 | 10 |

**Verdict:** LLM is strong on ownership discipline and the critical PROD/RET/AIF seams. Defects are mostly boundary-completeness and metadata (dual lesson IDs, missing RET/AGT on LLM-10, tool-call↔AGT gap on LLM-05), not content contamination or broken links.

---

## 2. 10-Row Matrix

| Chapter | CS | Interview file | Qs | Score /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---|---|---|---|---|---|---|
| LLM-01 Landscape | ✅ | `LLM-01-…` | 12 | **8.8** | Clean | Strong (AIF-07, LLM-10, PROD/ENT) | OK | OK-notes | CS range omits discrete `.07` href |
| LLM-02 Training | ✅ | `LLM-02-…` | 12 | **8.8** | Clean | Strong CS / Partial IV (AIF-07 in Notes only) | OK | OK-notes | Interview Q12 omits AIF-07 |
| LLM-03 Tokenization | ✅ | `LLM-03-…` | 12 | **8.9** | Clean | Strong (RET + LLM-04/05/06; AIF-07 CS-only) | OK | OK-notes | IV boundary omits AIF-07; `.02–.04` single-Q |
| LLM-04 Embeddings | ✅ | `LLM-04-…` | 12 | **9.0** | Clean | **Best RET seam** (Q5/Q11/Q12 + AIF-07) | OK | OK | None material |
| LLM-05 Inference | ✅ | `LLM-05-…` | 13 | **8.7** | Clean | **Best PROD-03** (Q10); **AGT tool-call absent** | OK | OK-notes | No tool-call-request ↔ AGT-execution boundary |
| LLM-06 Context | ✅ | `LLM-06-…` | 13 | **8.8** | Clean | Strong (RET Q9, AGT-04 Q10) | OK* | OK-notes | Dual Canonical Lesson IDs on Q10/Q13 |
| LLM-07 Behavior | ✅ | `LLM-07-…` | 12 | **8.8** | Clean | Strong content (RET/AGT); Partial architecture Q | OK | OK-notes | Q12 routes only to LLM-08 |
| LLM-08 Evaluation | ✅ | `LLM-08-…` | 12 | **9.0** | Clean | **Strong** (RET-10 / AGT / LLM-10 / PROD) | OK* | OK | CS range omits discrete `.04` href |
| LLM-09 Optimize | ✅ | `LLM-09-…` | 13 | **9.0** | Clean | **Best LLM-09↔PROD** (Q13) + RET in Q3 | OK | OK | None material |
| LLM-10 Selection | ✅ | `LLM-10-…` | 12 | **8.5** | Clean | Partial (PROD/ENT ✅; **RET/AGT missing**) | OK | OK-notes | Docs Scope claims RET/AGT; artifacts silent |

\*Linked endpoints OK; some CS “range” rows skip a middle lesson href (see P2).

**Domain average: (8.8+8.8+8.9+9.0+8.7+8.8+8.8+9.0+9.0+8.5) / 10 = 88.3 / 10 = 8.83 → 8.8/10**

Status key: **OK** = no action; **OK-notes** = usable, P1/P2 items pending.

---

## 3. LLM↔Neighbor Watch

| Seam | Where covered | Assessment |
|---|---|---|
| **LLM↔AIF-07** (transformers) | CS Notes on LLM-01/02/03/04/05/09; interview deferrals in LLM-01 Q3/Q12, LLM-04 Q6/Q12, LLM-05 header | **Clean ownership** — no attention-math re-teaching. **Gap:** LLM-02 and LLM-03 interview boundary Qs omit AIF-07 though CS Notes have it → P2 |
| **LLM↔RET** | LLM-03 Q12 (chunking); LLM-04 Q5/Q11/Q12 (internal vs retrieval embeddings); LLM-05 Notes (evidence supply); LLM-06 Q8–Q9; LLM-07 Q5; LLM-08 Q12 → RET-10; LLM-09 Q3 | **Strong on 03–09.** **LLM-10** docs Scope table lists RET; CS Notes + interview Q12 omit → **P1** |
| **LLM↔AGT** (tool-call gen vs execution; memory) | LLM-06 Q10 → AGT-04; LLM-07 Q8 (attempted ≠ completed → AGT); LLM-08 Q12 (trajectories); LLM-05 README lists AGT but **IR artifacts never teach tool-call request as model output** | **Strong on 06–08.** **LLM-05** structured Qs stop at JSON/schema — domain LO + domain readme require tool-call-request vs AGT execution → **P1**. **LLM-10** omits AGT → bundled with RET P1 |
| **LLM-05 vs PROD serving** | LLM-05 CS distinction row + Notes (PROD-03) + **Q10** dedicated boundary | **Exemplary.** No serving-stack contamination |
| **LLM-09 vs PROD** | LLM-09 CS Mode/Distinctions/Notes + **Q9/Q12/Q13** (schedulers/batching/pipelines → PROD) | **Exemplary.** Model-level resource reasoning kept separate from serving infra |
| LLM↔PROD (elsewhere) | LLM-01 Q9/Q12; LLM-02 Q12; LLM-08 Q1/Q12; LLM-10 Q7/Q12 | Consistent; no false ownership |
| LLM↔ENT | LLM-01, LLM-02 Q12, LLM-10 Q3/Q12 | Adequate for landscape/selection/governance hand-offs |

---

## 4. Per-Chapter Notes

### LLM-01 — Evolution and Landscape (8.8)
- Cheatsheet: clear axes (architecture/purpose/modality/access), capability≠reliability, open-weights≠open-source; AIF-07 trap explicit.
- Interview: 12 Qs (3 junior / 7 mid / 2 senior); lessons `.01–.08` all hit; Q12 ownership map includes AIF-07, PROD, ENT.
- **P2:** CS Canonical Lessons uses `06`–`08` range — multimodal `.07` has no discrete href (file exists; interview Path for `.07` OK).

### LLM-02 — Training and Learned Behavior (8.8)
- Ownership clean (objectives/stages/post-training → behavior); defers decoding, eval method, adaptation labs, ops.
- Lesson coverage even `.01–.05`×2; `.06`×1.
- **P2:** Interview Q12 names AIF-04/LLM-05/08/09/PROD/ENT but **omits AIF-07** (present in CS Notes).

### LLM-03 — Tokenization (8.9)
- Strong separation from embeddings/generation/budgets; RET chunking boundary in Q12; CS Notes → AIF-07.
- **P2:** Interview Q12 omits AIF-07; lessons `.02/.03/.04` covered by 1 Q each.

### LLM-04 — Embedding Systems (9.0)
- Best-in-set RET discipline: internal token embeddings ≠ retrieval embeddings; equal-`d` ≠ compatible; vector DB → RET; attention → AIF-07.
- Schema complete; symbolic \(V,d,b,B,L\) only — no invented measurements.
- No issues above P2-nit (`.05` has 3 Qs vs `.01/.03/.06` with 1 — acceptable skew).

### LLM-05 — Inference and Text Generation (8.7)
- Prefill/decode/KV, decoding/stopping, structured vs prompt-JSON, streaming partials, determinism limits are excellent.
- **PROD-03 Q10** is the domain’s cleanest serving boundary question; Q12 correctly attributes missing constraints to LLM-06.
- **P1:** Domain readme requires model-generated **tool-call requests** (output only; execution → AGT). LLM-05 CS/interview cover structured JSON but **never** state tool-call-request ≠ tool execution / AGT. LLM-05 canonical README lists AGT in Connections; IR Notes omit AGT.
- Q count 13 (vs 12 modal) — harmless.

### LLM-06 — Context Engineering (8.8)
- Selection/budgeting/ordering/history vs RET pipelines and AGT-04 memory are well tested (Q9, Q10).
- **P1:** Dual Canonical Lesson IDs — Q10 ``LLM-06.README` / `LLM-06.05``; Q13 ``LLM-06.07` / `LLM-06.README`` (single Path each). Breaks singular-ID assumptions for tooling/coverage maps.
- **P2:** CS `04`–`06` range omits discrete href for `.05` (Long Conversation…).

### LLM-07 — Behavior, Reasoning, Failure Modes (8.8)
- Strong diagnosis habits; RET grounding (Q5) and AGT attempted-vs-completed (Q8) in content Qs.
- **P2:** Architecture Q12 only contrasts LLM-08; no `how` type; `.05–.07` single coverage.

### LLM-08 — Evaluation and Benchmarking (9.0)
- Q12 cleanly separates RET-10 / AGT / LLM-10; Q1 separates eval from PROD monitoring; avoids invented scores.
- **P2:** CS `03`–`05` range omits discrete href for `.04` (Human Evaluation…); interview still links `.04` via Q6.

### LLM-09 — Optimization and Adaptation (9.0)
- Four-category taxonomy, least-invasive-sufficient, PEFT literacy, compression skepticism, TTFT vs decode, controlled adaptation lab — all strong.
- **Q13** explicitly draws LLM-09 ↔ PROD / LLM-08 / LLM-10; Q3 routes missing information → RET.
- No material issues.

### LLM-10 — Model Selection (8.5)
- Decision workflow, eligibility, evidence use, TCO, ecosystem fit, decision records — solid; vendor-neutral.
- **P1:** Canonical Scope table assigns RET and AGT as related ownership (consider requirements without duplicating). CS Notes and interview Q12 list LLM-01/08/09/PROD/ENT only — **RET and AGT absent**.
- **P2:** No `debugging` / `why` types; junior thin (1/12).

---

## 5. Issue Register

### P0 — none

### P1 (3)
| # | Chapter | Issue |
|---|---|---|
| P1-1 | LLM-10 | RET and AGT neighbor refs missing from CS Notes and interview (incl. Q12) despite docs Scope ownership table. |
| P1-2 | LLM-06 | Dual Canonical Lesson IDs on **Q10** and **Q13** (singular-ID contract gap; Path points at one file only). |
| P1-3 | LLM-05 | Tool-call-request ↔ AGT-execution seam absent from CS and interview; domain LO + domain readme + LLM-05 Connections expect the distinction; structured Qs cover JSON only. |

### P2 (10)
| # | Scope | Issue |
|---|---|---|
| P2-1 | LLM-02 | Interview boundary Q12 omits AIF-07 (CS Notes have it). |
| P2-2 | LLM-03 | Interview Q12 omits AIF-07; `.02–.04` single-Q coverage. |
| P2-3 | LLM-06 | CS Canonical Lessons omits discrete href for lesson `.05`. |
| P2-4 | LLM-08 | CS omits discrete href for lesson `.04`. |
| P2-5 | LLM-01 | CS `06`–`08` range omits discrete href for multimodal `.07`. |
| P2-6 | LLM-07 | Boundary Q12 only → LLM-08; no `how` type; `.05–.07` thin. |
| P2-7 | LLM-10 | Type-mix gaps (`debugging`, `why`); junior underweight. |
| P2-8 | Cross-cutting | Junior underweight pattern (often 1/12) on 02/04/07/08/09/10. |
| P2-9 | LLM-05/06/09 | 13 Qs vs 12 modal — breaks uniform count assumptions (content OK). |
| P2-10 | All | CS “High-Value Interview Questions” (3 each) not mapped to interview Q numbers; front matter lacks `chapter` / `status` / dates / `question_count`. |

---

## 6. Systemic vs Local

### Systemic (apply to most/all chapters)
1. **Front-matter minimalism** — `artifact_type`, `mode`, `canonical_lessons`, `concepts_*` only; status inferred.
2. **CS ↔ interview not cross-indexed** (P2-10).
3. **Junior underweight** on most mid/late chapters (P2-8).
4. **Range-link pattern** in CS Canonical Lessons tables can skip middle lesson hrefs while endpoints resolve (P2-3/4/5) — not broken links, but incomplete navigation.
5. **Positives (systemic):** zero broken/case-mismatched links; complete 7-field schema on 123/123 Qs; vendor-neutral; every chapter has Mode “does not own…” + boundary Notes; no ownership overlap with canonical docs; LLM-05↔PROD-03 and LLM-09↔PROD seams are curriculum-grade.

### Local (single chapter)
- LLM-10 RET/AGT silence (P1-1)
- LLM-06 dual IDs (P1-2)
- LLM-05 tool-call↔AGT gap (P1-3)
- LLM-02/03 AIF-07 interview omissions; LLM-07 narrow architecture Q; LLM-10 type mix

---

## 7. Recommended Order of Remediation (not performed — audit only)
1. Add RET/AGT pointers to LLM-10 CS Notes + interview Q12 (P1-1).
2. Normalize LLM-06 Q10/Q13 to a single Canonical Lesson ID (or dual Path rows) (P1-2).
3. Add one LLM-05 Q (and CS Notes line) on tool-call **request** as model output vs AGT execution (P1-3).
4. Name AIF-07 on LLM-02/03 interview boundary Qs; add discrete CS hrefs for skipped middle lessons; rebalance thin lessons / junior mix (P2 set).
