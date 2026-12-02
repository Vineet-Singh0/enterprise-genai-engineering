# Audit — ENG (ENG-01 … ENG-10) Interview-Readiness Artifacts

**Date:** 2026-11-25  
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)  
**Canonical:** `docs/01-ENG/` (read-only)  
**Scope:** 10 cheatsheets (`cheatsheets/ENG/`) + 10 interview sets (`interview/ENG/`) = **122 interview questions**. No legacy/alias/extra ENG files.

**Method:** Full read of all 10 cheatsheets and all 122 interview questions (no sampling). Compared claims, ownership language, and lesson IDs against chapter READMEs and lesson files. Programmatic checks: word counts, 7-field schema, difficulty/type mix, per-lesson coverage, markdown/path existence (case-sensitive), dual-ID↔Path pairing. Validators: `validate-links` missing=0; `validate-ownership` OK.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 10 / 10 |
| Dedicated interview sets | 10 / 10 |
| Questions | 122 (12×8 chapters + 13×2 for ENG-07/10) |
| Missing structural fields (7 fields × 122 Qs) | 0 |
| Broken / case-mismatched canonical links | 0 |
| ID ↔ path existence mismatches | 0 (all listed paths resolve) |
| Cheatsheet size | 542–737 words (2 above ~700: ENG-02=737, ENG-05=724) |
| Vendor / GenAI inflation | None material; boundaries defer PROD/LLM/RET/AGT |
| **Domain average (Overall)** | **8.9 / 10** |
| P0 | 0 |
| P1 | 3 |
| P2 | 9 |

**Verdict:** ENG is freeze-ready on correctness, linking, and ownership. Defects are coverage skew on large chapters (ENG-02/05), one chapter’s lesson-weight imbalance (ENG-06), and systemic dual-ID Path incompleteness — not ownership violations or broken teaching.

**Weakest chapters:** ENG-02 (8.0), ENG-05 (8.5), then ENG-01 (8.5) for thin `.01` interview coverage.

---

## 2. 10-Row Matrix

| Chapter | CS path | IV path | CS words | Qs | Diff (J/M/S) | Overall /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---:|---:|---|---:|---|---|---|---|---|
| ENG-01 CS Fundamentals | `cheatsheets/ENG/ENG-01-computer-science-fundamentals.md` | `interview/ENG/ENG-01-computer-science-fundamentals.md` | 662 | 12 | 4/6/2 | **8.5** | CLEAN | CLEAN | PASS | OK-notes | Lesson `.01` untested in IV |
| ENG-02 Programming Foundations | `…/ENG-02-programming-foundations.md` | `…/ENG-02-programming-foundations.md` | 737 | 12 | 4/7/1 | **8.0** | CLEAN | CLEAN | PASS | OK-notes | 4 lessons untested; 1 senior; CS oversize |
| ENG-03 SE Principles | `…/ENG-03-software-engineering-principles.md` | `…/ENG-03-…` | 669 | 12 | 2/7/3 | **9.0** | CLEAN | CLEAN | PASS | OK | None material |
| ENG-04 VCS & Collaboration | `…/ENG-04-version-control-and-collaborative-development.md` | `…/ENG-04-…` | 664 | 12 | 4/5/3 | **9.0** | CLEAN | CLEAN | PASS | OK-notes | Dual-ID Path gaps (systemic) |
| ENG-05 Linux & Dev Env | `…/ENG-05-linux-and-development-environment.md` | `…/ENG-05-…` | 724 | 12 | 2/7/3 | **8.5** | CLEAN | CLEAN | PASS | OK-notes | Lessons `.04`/`.09`/`.14` untested; CS oversize |
| ENG-06 Networking | `…/ENG-06-networking-fundamentals.md` | `…/ENG-06-…` | 560 | 12 | 2/7/3 | **9.0** | CLEAN | CLEAN (best-in-set w/ 07) | PASS | OK-notes | `.10`×5 vs `.01`×0 coverage skew |
| ENG-07 Database | `…/ENG-07-database-fundamentals.md` | `…/ENG-07-…` | 542 | 13 | 2/7/4 | **9.0** | CLEAN | CLEAN (RET/AGT explicit) | PASS | OK-notes | Lesson `.02` (SQL) untested |
| ENG-08 Dev Quality | `…/ENG-08-development-quality.md` | `…/ENG-08-…` | 651 | 12 | 3/7/2 | **9.0** | CLEAN | CLEAN | PASS | OK | None material |
| ENG-09 Dev Workflow | `…/ENG-09-development-workflow.md` | `…/ENG-09-…` | 662 | 12 | 3/7/2 | **9.0** | CLEAN | CLEAN | PASS | OK | None material |
| ENG-10 Concurrency | `…/ENG-10-concurrency-fundamentals.md` | `…/ENG-10-…` | 685 | 13 | 2/6/5 | **9.5** | CLEAN | CLEAN | PASS | OK | None material |

**Domain average (Overall):** (8.5+8.0+9.0+9.0+8.5+9.0+9.0+9.0+9.0+9.5) / 10 = **89.5 / 10 → 8.9/10**

Status key: **OK** = no action; **OK-notes** = usable, P1/P2 items pending.

---

## 3. Dimension Scores (/10)

| Chapter | CS Tech | Compression | Utility | IV Q | IV A | Reasoning | Boundaries | Links | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ENG-01 | 9 | 8.5 | 9 | 8.5 | 9 | 8.5 | 9 | 9 | **8.5** |
| ENG-02 | 9 | 7.5 | 8.5 | 8.0 | 8.5 | 8.0 | 9 | 9 | **8.0** |
| ENG-03 | 9.5 | 9 | 9 | 9 | 9 | 9 | 9.5 | 9.5 | **9.0** |
| ENG-04 | 9 | 8.5 | 9 | 9 | 9 | 8.5 | 9 | 9 | **9.0** |
| ENG-05 | 9 | 7.5 | 8.5 | 8.5 | 8.5 | 8.5 | 9 | 9 | **8.5** |
| ENG-06 | 9 | 9 | 9 | 9 | 9 | 9 | 9.5 | 9.5 | **9.0** |
| ENG-07 | 9 | 9 | 9 | 9 | 9 | 9 | 9.5 | 9.5 | **9.0** |
| ENG-08 | 9 | 8.5 | 9 | 8.5 | 9 | 8.5 | 9 | 9 | **9.0** |
| ENG-09 | 9 | 8.5 | 9 | 8.5 | 9 | 8.5 | 9.5 | 9.5 | **9.0** |
| ENG-10 | 9.5 | 9 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | **9.5** |
| **Domain avg** | **9.1** | **8.5** | **9.0** | **8.8** | **9.0** | **8.8** | **9.3** | **9.3** | **8.9** |

---

## 4. ENG↔Neighbor Watch

| Seam | Where covered | Assessment |
|---|---|---|
| **ENG↔ENG** (internal) | CS Notes + IV answers consistently defer (01↔05/10, 02↔03/05/08, 04↔PROD, 05↔06, 08↔10, 09↔04/08) | **CLEAN** — no chapter absorbs a sibling’s teaching |
| **ENG↔PROD/ENT** | ENG-04/05/08/09 CS scope lines; ENG-06 Q11 | **CLEAN** — CI/CD, containers, LB/VPC, observability deferred |
| **ENG↔LLM** | ENG-06 Q11 (provider timeout before model debugging) | **CLEAN** — communication-path first |
| **ENG↔RET** | ENG-07 Q9 (vector/ANN indexes) | **CLEAN** — explicit RET-04/06 hand-off |
| **ENG↔AGT** | ENG-07 Q13 (persist run state vs AGT memory) | **CLEAN** — storage modeling ≠ AGT-04 |
| **ENG↔AIF** | Not a high-risk seam for these artifacts | No inflation observed |

---

## 5. Per-Chapter Notes

### ENG-01 — Computer Science Fundamentals (8.5)
- **Paths:** CS/IV as in matrix. **Words/Qs:** 662 / 12. **Diff:** 4 junior / 6 mid / 2 senior.
- CS: strong mental model (compute/memory/I/O-bound), process vs thread, buffered I/O durability; correctly defers ENG-05/10/07.
- IV: Q1–Q12 all schema-complete; answers accurate vs lessons (program vs process, locality scenario, OS role, I/O-bound diagnosis).
- **Coverage:** lessons `.02`–`.08` tested; **`.01` (Computing Systems Overview) has 0 IV hits** (concepts partially appear via other Qs / CS).
- **P2:** `.01` untested; Q12 dual-ID (`.03`/`.05`) lists only Memory path.
- Ownership: **CLEAN**. Links: **PASS**.

### ENG-02 — Programming Foundations (8.0) — weakest
- **Words/Qs:** 737 / 12. **Diff:** 4/7/1 (only **1 senior**).
- CS compresses 17 lessons into one sheet — still accurate and useful, but **over the ~700 target** and denser than peers (Compression 7.5).
- IV strengths: mutable default (Q3), `==`/`is`, generators, mutation-while-iterating, venv with ENG-05 deferral, composition vs inheritance with ENG-03 hand-off.
- **Coverage gap (P1):** IV never cites `.01`, `.09` (OOP basics), `.14` (functional), `.17` (best practices) — 4/17 lessons. OOP appears only via advanced `.15`.
- Ownership: **CLEAN** (ENG-03/05/08 deferred correctly). Links: **PASS**.

### ENG-03 — Software Engineering Principles (9.0)
- **Words/Qs:** 669 / 12. **Diff:** 2/7/3. **Coverage:** all `.01`–`.10` hit.
- Exemplary principle-vs-rule framing; DI vs DIP (Q7); LSP/OCP (Q6); debt prioritization (Q12); layered vs clean (Q9). No GenAI inflation.
- Ownership: **CLEAN**. Links: **PASS**. No issues above dual-ID Path nit.

### ENG-04 — Version Control & Collaborative Development (9.0)
- **Words/Qs:** 664 / 12. **Diff:** 4/5/3. **Coverage:** all `.01`–`.09` hit.
- Strong merge/rebase safety (Q5–Q6), PR size, SemVer, end-to-end issue→release (Q11), bisect (Q12). CI/CD correctly out of scope.
- **P2:** several dual-ID questions with a single Path (systemic pattern).
- Ownership: **CLEAN**. Links: **PASS** (including lowercase `readme.md` matching disk).

### ENG-05 — Linux & Development Environment (8.5)
- **Words/Qs:** 724 / 12. **Diff:** 2/7/3.
- Strong least-privilege diagnosis, venv≠container, scripting safety, ordered network checks with ENG-06 deferral, reproducibility without “just Docker.”
- **Coverage gap (P1):** `.04` (file ops), `.09` (env setup), `.14` (CLI productivity) untested — adjacent topics partially covered via `.05`/`.10`/`.15`.
- CS slightly oversized (724). Ownership: **CLEAN**. Links: **PASS**.

### ENG-06 — Networking Fundamentals (9.0)
- **Words/Qs:** 560 / 12. **Diff:** 2/7/3. Batch-03 quality retained.
- Layered diagnosis (Q4), REST≠JSON/HTTP (Q6), connectivity≠correctness (Q10), LLM-provider timeout boundary (Q11) are excellent.
- **Coverage skew (P1):** `.10` referenced on **5** questions; **`.01` (Networking Basics) untested**. Content still strong; weight is uneven.
- Ownership: **CLEAN**. Links: **PASS**.

### ENG-07 — Database Fundamentals (9.0)
- **Words/Qs:** 542 / 13. **Diff:** 2/7/4.
- Index economics, ACID nuance, normalize/denormalize, relational vs document, RET vector-index boundary (Q9), AGT persistence boundary (Q13).
- **P2:** lesson `.02` (SQL Fundamentals) has 0 dedicated IV hits — intentional judgment bias, but SQL-as-skill is under-probed.
- Ownership: **CLEAN**. Links: **PASS**.

### ENG-08 — Development Quality (9.0)
- **Words/Qs:** 651 / 12. **Diff:** 3/7/2. **Coverage:** all `.01`–`.10`.
- Unit vs integration, mock harm, intermittent debugging with ENG-10 escalate, measure-before-optimize, coverage skepticism — all solid.
- Ownership: **CLEAN**. Links: **PASS**.

### ENG-09 — Development Workflow (9.0)
- **Words/Qs:** 662 / 12. **Diff:** 3/7/2. **Coverage:** all `.01`–`.08`.
- Ambiguous “make search faster” → acceptance criteria; explore-before-edit; build vs dependency resolution; automation judgment with CI/CD out of scope.
- Ownership: **CLEAN**. Links: **PASS**.

### ENG-10 — Concurrency Fundamentals (9.5) — strongest
- **Words/Qs:** 685 / 13. **Diff:** 2/6/5. **Coverage:** all `.01`–`.10`.
- Race vs data race, RMW lost updates, deadlock ordering, backpressure, model selection, Heisenbug investigation, “should we add threads?” — deepest reasoning set in ENG.
- Ownership: **CLEAN** (distributed locks/consensus deferred). Links: **PASS**.

---

## 6. Issue Register

### P0 — none

### P1 (3)
| # | Chapter | Issue | Evidence |
|---|---|---|---|
| P1-1 | ENG-02 | Interview coverage gaps on a 17-lesson chapter | IV lesson IDs miss `.01`, `.09`, `.14`, `.17` (0 hits). OOP basics only via `.15`; no dedicated best-practices or FP probe. |
| P1-2 | ENG-05 | Three lessons untested in interview | `.04` file ops, `.09` env setup, `.14` CLI productivity absent from Canonical Lesson IDs across all 12 Qs. |
| P1-3 | ENG-06 | Lesson-weight skew | `.10` cited on 5 Qs; `.01` on 0. Diagnosis depth is good but fundamentals lesson is unexercised. |

### P2 (9)
| # | Scope | Issue | Evidence |
|---|---|---|---|
| P2-1 | ENG-02 | CS word count 737 (above ~700) | Metrics + batch-06 note; content justified but denser than compress ideal. |
| P2-2 | ENG-05 | CS word count 724 | Same pattern as ENG-02. |
| P2-3 | ENG-02 | Difficulty mix senior-light | 1 senior / 12 Qs. |
| P2-4 | ENG-01 | Lesson `.01` untested | Coverage map: `.02`–`.08` only. |
| P2-5 | ENG-07 | Lesson `.02` (SQL) untested | 0 IV hits; schema/index/tx emphasized instead. |
| P2-6 | All ENG IV | Dual-ID Canonical Lesson with single Path | 24 questions list ≥2 lesson IDs but one Path (e.g. ENG-01 Q12, ENG-08 Q9 with 3 IDs). Paths resolve; mapping incomplete. |
| P2-7 | All ENG CS | HV questions not cross-indexed to IV Q numbers | Each CS lists 3–4 HV prompts without Q# mapping (same systemic gap as PROD). |
| P2-8 | ENG-04 (+others) | Dual-ID Path incompleteness instances | Q3/Q6/Q9/Q11/Q12 among others — see P2-6. |
| P2-9 | Front matter | Minimal metadata | No `chapter`/`status`/`question_count`/`reviewed` fields — status inferred (systemic with other domains). |

---

## 7. Systemic vs Local

### Systemic (most/all ENG chapters)
1. **Dual-ID → single Path** on 24 questions — links are valid but second/third lesson IDs lack Path rows.
2. **CS “High-Value Interview Questions” not mapped** to IV Q numbers.
3. **Front-matter minimalism** — structural validators pass; audit status must be inferred.
4. **Positives (systemic):** 0 broken links; 122/122 complete 7-field schema; no trivial “I don’t know” weak answers; vendor-neutral; GenAI not used as filler; every chapter has explicit non-ownership language; difficulty never junior-only.

### Local
- ENG-02 coverage + length + senior scarcity (P1-1, P2-1, P2-3)
- ENG-05 coverage + length (P1-2, P2-2)
- ENG-06 `.10`/`.01` skew (P1-3)
- ENG-01 `.01` gap; ENG-07 `.02` gap (P2)

### Pattern (ENG-domain)
- Largest chapters (02=17 lessons, 05=15) under-cover tail lessons when forced into ~12 Qs — compress/test budget stress, not ownership failure.

---

## 8. Inventory Confirmation

| Item | Count |
|---|---:|
| Eligible ENG chapters | 10 |
| Canonical cheatsheets | 10 |
| Canonical interview sets | 10 |
| Missing CS / IV | 0 / 0 |
| Legacy / alias / duplicate ENG files | 0 |
| Total interview questions audited | 122 |

---

## 9. Recommended Remediation Order (not performed — audit only)
1. Add IV coverage for ENG-02 `.09` (OOP) and at least one of `.14`/`.17` (P1-1); optionally raise senior count.
2. Add 1–2 ENG-05 Qs covering file ops and/or reproducible setup/CLI (P1-2).
3. Rebalance ENG-06: one Q on `.01` layers/why-networks; reduce redundant `.10` duplicates (P1-3).
4. Fix dual-ID Path completeness and CS↔IV HV cross-links when a domain-wide polish pass runs (P2-6/7).

---

## 10. Freeze Readiness (ENG slice)

| Criterion | ENG result |
|---|---|
| P0 defects | 0 |
| Ownership violations | 0 |
| Broken links | 0 |
| Systemic quality collapse | No |
| Domain average ≥ freeze bar (qualitative) | **8.9/10** — strong |

ENG chapter-level IR artifacts are **acceptable to freeze** pending the three P1 coverage fixes (optional before freeze if global freeze tolerates known P1 backlog).
