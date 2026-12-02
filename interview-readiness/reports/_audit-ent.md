# Audit — ENT (ENT-01 … ENT-09) Interview-Readiness Artifacts

**Date:** 2026-11-25  
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)  
**Canonical:** `docs/07-ENT/` (read-only; chapter overviews use `Readme.md` except **ENT-07 → `README.md`**)  
**Scope:** 9 cheatsheets (`cheatsheets/ENT/`) + 9 interview files (`interview/ENT/`) = **110 interview questions** (ENT-01/02 = 13 each; ENT-03…09 = 12 each).

**Method:** Programmatic scan of all 18 files (front matter, 10-section CS template, per-Q schema completeness, lesson-ID ↔ path existence with case sensitivity, vendor leakage, fabricated-looking metrics) plus full reads of every cheatsheet and every interview question. Spine checks: architecture≠governance; Control Architecture owned under ENT-06; ENT↔PROD seams; no vendor inflation.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 9 / 9 |
| Dedicated interview sets | 9 / 9 |
| Questions | 110 (13+13+12×7) |
| Missing structural Q fields | 0 |
| Broken / case-mismatched canonical links (CS + interview) | 0 (ENT-07 correctly uses `README.md`) |
| ID ↔ path mismatches | 0 |
| Cheatsheet shape | Uniform 10-section template; body compress quality high; Canonical Lessons path tables inflate raw word counts |
| Vendor leakage | **None** (no named providers/products as facts) |
| Fabricated metrics | **None** (scenario traps like “98% approvals” / “99.9% uptime” / “Rank by ROI” are weak-answer framing, not claimed enterprise numbers) |
| **Domain average** | **8.5 / 10** |
| P0 | 0 |
| P1 | 4 |
| P2 | 9 |

**Verdict:** ENT is boundary-disciplined and vendor-clean. Spine ownership is largely correct (architecture vs governance; Control Architecture = ENT-06). Defects cluster on under-tested critical seams (ENT-03 risk↔ENT-09 criticality; ENT-05↔ENT-06 information authority; ENT-08.02 coverage; missing PROD chapter IDs on resilience/security hand-offs).

---

## 2. 9-Row Matrix

| Chapter | CS | Interview file | Qs | Score /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---|---|---|---|---|---|---|
| ENT-01 Capability / Ops Models | ✅ | `ENT-01-…` | 13 | **9.0** | Clean | **Strong** (vs ENT-02, ENT-06 Control Architecture) | OK | OK | Q5 dual-ID → single path (nit) |
| ENT-02 Governance / Lifecycle | ✅ | `ENT-02-…` | 13 | **8.5** | Clean | Strong (vs 01/03); ENT-06 absent in IV | OK | OK-notes | Lesson `.03` heavy (6 Qs) |
| ENT-03 Risk / Oversight / Assurance | ✅ | `ENT-03-…` | 12 | **8.0** | Clean | Partial — **ENT-09 risk≠criticality untested** | OK | OK-notes | Header cites ENT-09; no Q tests it |
| ENT-04 Security / Privacy / Access | ✅ | `ENT-04-…` | 12 | **8.5** | Clean | Strong vs ENT-06; PROD/AGT thin in IV | OK | OK-notes | Q12 omits PROD/AGT hand-off |
| ENT-05 Data / Information Control | ✅ | `ENT-05-…` | 12 | **8.0** | Clean | Partial — **ENT-06 seam missing in IV** | OK | OK-notes | Docs ENT-05↔ENT-06 not probed |
| ENT-06 Integration / Platform / Control Arch | ✅ | `ENT-06-…` | 12 | **9.0** | Clean | **Best-in-set** (Control Architecture ≠ infra plane) | OK | OK | None material |
| ENT-07 Model / Provider / Vendor | ✅ | `ENT-07-…` | 12 | **8.5** | Clean | Strong (vs 06/08/09); vendor-neutral | OK | OK-notes | Junior-heavy (4/6/2) |
| ENT-08 Economics / FinOps / Portfolio | ✅ | `ENT-08-…` | 12 | **8.0** | Clean | Good vs PROD FinOps≠tuning | OK | OK-notes | Lesson `.02` thin (2 Qs) |
| ENT-09 Criticality / Resilience / Dependency | ✅ | `ENT-09-…` | 12 | **9.0** | Clean | **Strong** ENT↔PROD (recovery ≠ RTO/RPO) | OK | OK-notes | PROD-06/10 IDs not named |

**Domain average: (9.0+8.5+8.0+8.5+8.0+9.0+8.5+8.0+9.0) / 9 = 76.5 / 9 = 8.5/10**

Status key: **OK** = no action; **OK-notes** = usable, P1/P2 items pending.

---

## 3. ENT Spine & Neighbor Watch

| Seam | Where covered | Assessment |
|---|---|---|
| **Architecture ≠ governance** (ENT-01 ↔ ENT-02) | CS mental models + ENT-01 Q8 + ENT-02 Q13 | **Strong** — consistently enforced |
| **Control Architecture = ENT-06** (≠ infra/K8s control plane) | ENT-06 CS definitions/traps + Q5/Q6/Q12; ENT-01 Q9; CS Notes on 01–05 | **Strong** — ownership correct; not re-taught in 07–09 |
| **Risk ≠ criticality** (ENT-03 ↔ ENT-09) | ENT-09 CS + Q1 + Q12; ENT-03 header only | **Weak on ENT-03 side** — no interview Q; P1 |
| **Authorization ≠ identity propagation** (ENT-04 ↔ ENT-06) | ENT-04 Q12; ENT-06 Q10 | **Strong** |
| **Information authority ↔ integration** (ENT-05 ↔ ENT-06) | ENT-05 CS Notes; IV Q12 cites ENT-04/RET/ENG/PROD only | **Gap in interview** — P1 |
| **Provider strategy ↔ resilience** (ENT-07 ↔ ENT-09) | ENT-07 Q12; ENT-09 CS/IV | **Strong** |
| **ENT ↔ PROD** (esp. 04/08/09) | ENT-08 Q4/Q12; ENT-09 Q5/Q7/Q12; ENT-04 header | **Good on 08/09 content; thin chapter IDs** (PROD-06/09/10 rarely named). ENT-04 IV omits PROD in boundary Q → P2 |
| **ENT ↔ AGT** | ENT-03/04 CS (AGT-10/11); ENT-04 IV tool-execution note; ENT-09 CS AGT-11 | **Adequate in Notes; thin in interview bodies** → P2 |
| Vendor / metrics inflation | All 18 files | **Clean** |

---

## 4. Per-Chapter Notes

### ENT-01 — Capability Architecture & Operating Models (9.0)
- Cheatsheet: excellent architecture≠governance and ENT-06 Control Architecture deferral; traps include TOGAF/vendor and K8s collapse.
- Interview: 13 Qs, junior 2 / mid 7 / senior 4; lessons `.01`×4 / `.02`×3 / `.03`×4 / README×2 — balanced.
- Q8/Q9 exemplary spine questions; Q11 correctly keeps RET out.
- **P2:** Q5 dual-ID (`ENT-01.02` / `.01`) links only the `.02` path.

### ENT-02 — Governance, Accountability & Lifecycle (8.5)
- Cheatsheet: WHO/HOW/WHEN model; material change and drift well compressed; Notes cite AGT-11/PROD-06.
- Interview: accountability vocabulary, bypass/exception, non-model materiality, provider-change as governance event — strong.
- **P2:** lesson `.03` covered by 6 Qs vs 3 each for `.01`/`.02` (lifecycle emphasis is intentional but skews test coverage).
- **P2:** no ENT-06 / Control Architecture pointer (neighbor only; not ownership error).

### ENT-03 — Risk, Impact, Oversight & Assurance (8.0)
- Cheatsheet: risk/impact/uncertainty, meaningful oversight, residual risk — high quality; defers AGT-10/11 and PROD signals.
- Interview: context-dependent risk (hiring vs wiki), rubber-stamp HITL, assurance structure, treatment options — strong senior material.
- **P1:** docs elevate **Risk vs Criticality** (ENT-03 ↔ ENT-09); header references ENT-09; **no Q tests the distinction** (Q12 covers only ENT-02/04).
- Hypothetical “98% approvals” is a scenario probe, not a fabricated enterprise metric — OK.

### ENT-04 — Security, Privacy & Access Governance (8.5)
- Cheatsheet: per-boundary authorization chain; ENT-04≠ENT-06 propagation; no vendor/IAM-product inflation.
- Interview: confused-deputy / broad service identity, exceptions with compensating controls, logging as exposure — good.
- Q12 cleanly splits ENT-03/05/06.
- **P2:** CS Notes → PROD + AGT; interview Q12 omits PROD (implementation) and AGT (tool-execution/agent safety) despite one in-body AGT mention on least privilege.

### ENT-05 — Data Governance & Information Control (8.0)
- Cheatsheet: ownership/stewardship/custodian; authority≠freshness≠relevance; derived-artifact constraints — excellent compress.
- Interview: conflicting sources, constraint propagation, secondary-use scenario — strong; Q12 correctly fences RET/ENG/PROD.
- **P1:** canonical cross-chapter relationship **ENT-05 ↔ ENT-06** (information authority ↔ enterprise integration) appears in CS Notes only; **interview never references ENT-06**.

### ENT-06 — Integration, Platform & Control Architecture (9.0)
- Cheatsheet: Control Architecture definition + explicit “not Kubernetes/infrastructure control plane”; gateway≠platform≠Control Architecture.
- Interview: Q5/Q6/Q10/Q12 are the domain’s clearest Control Architecture and ENT-04/07 separation items.
- Header mentions PROD; boundary Q focuses on ENT-01/04/07 — acceptable given chapter ownership.
- No material defects.

### ENT-07 — Model, Provider & Vendor Strategy (8.5)
- Cheatsheet: model≠provider; abstraction≠portability; exit trigger/criterion/readiness; **README.md** casing matches filesystem.
- Interview: fully vendor-neutral; Q12 cleanly separates 06/08/09; exit-readiness judgment strong.
- **P2:** difficulty skew junior 4 / mid 6 / senior 2 — lighter senior depth than peers.

### ENT-08 — Economics, FinOps & Portfolio (8.0)
- Cheatsheet: cost≠value; FinOps≠technical optimization (PROD); no made-up ROI; dispositions continue/scale/reduce/consolidate/sunset.
- Interview: economic vs technical optimization (PROD), expected vs realized value, consolidation/sunset evidence — good; “Rank by ROI” only as weak answer.
- **P1:** lesson `.02` (intake / prioritization / funding / value) tested by **only 2 Qs** (Q6–Q7) while `.01` and `.03` have 4 each — under-tests a core portfolio chapter.

### ENT-09 — Criticality, Resilience & Dependency (9.0)
- Cheatsheet: criticality≠risk; recovery requirement≠RTO/RPO; fallback independence; Notes → PROD/AGT-11.
- Interview: Q1 criticality vs risk; Q6 correlated-fallback failure; Q7 ENT↔PROD recovery boundary; Q12 vs ENT-03/07/PROD — **best ENT↔PROD treatment in the domain**.
- **P2:** uses generic “PROD” rather than docs’ explicit **PROD-06 / PROD-10**; AGT-11 appears in CS Notes only.

---

## 5. Issue Register

### P0 — none

### P1 (4)
| # | Chapter | Issue |
|---|---|---|
| P1-1 | ENT-03 | Risk vs criticality (ENT-09) is a canonical critical boundary; header cites ENT-09 but no interview question tests it (Q12 stops at ENT-02/04). |
| P1-2 | ENT-05 | ENT-05↔ENT-06 information-authority / integration seam absent from interview (Q12 and body); only CS Notes mention ENT-06. |
| P1-3 | ENT-08 | Lesson `.02` covered by 2 Qs only — intake/prioritization/funding/value under-tested vs `.01`/`.03`. |
| P1-4 | Systemic (03/05) | Highest-risk spine seams under-tested in the chapters that should own one side of the distinction (03 for risk≠criticality; 05 for info authority↔integration). |

### P2 (9)
| # | Scope | Issue |
|---|---|---|
| P2-1 | ENT-01 | Q5 dual lesson ID mapped to a single Path. |
| P2-2 | ENT-02 | Lesson `.03` 6× vs `.01`/`.02` 3×; no ENT-06 neighbor pointer in IV. |
| P2-3 | ENT-04 | Interview boundary Q omits PROD (impl) / AGT (tool/agent) hand-offs present in CS Notes. |
| P2-4 | ENT-07 | Junior-heavy difficulty mix (4 junior / 2 senior). |
| P2-5 | ENT-09 | PROD referred generically; docs name PROD-06/PROD-10; AGT-11 only in CS Notes. |
| P2-6 | ENT-01/02 vs 03–09 | Q count 13 vs 12 — harmless but breaks uniform-count assumptions. |
| P2-7 | All | CS “High-Value Interview Questions” (3 each) not cross-indexed to IV Q numbers. |
| P2-8 | All | Front matter minimal (`artifact_type`, `mode`, `canonical_lessons`, concepts); no `status` / review date / `question_count`. |
| P2-9 | Most | No dedicated `Scope note` blockquote (boundary signal lives in Mode line + Notes + IV boundary Qs instead) — inconsistent with stronger PROD chapters that use Scope notes. |

---

## 6. Systemic vs Local

### Systemic (apply to most/all chapters)
1. **Spine fidelity is high** — architecture≠governance and Control Architecture@ENT-06 are correctly owned; no chapter reclaims Control Architecture.
2. **Vendor- and metrics-clean** across all 18 artifacts.
3. **Link/path hygiene excellent** — including ENT-07 `README.md` vs others’ `Readme.md`.
4. **Schema complete** — every Q has Question / Expected / Testing / Weak / Canonical Lesson (ID+Path) / Difficulty / Tags.type.
5. **Interview schema differs from PROD** (`## Qn — Type` + `### Difficulty` backticks vs PROD `**Difficulty:**`) — consistent within ENT; tooling must not assume PROD field markup.
6. **Uniform short expected answers**; mid-heavy difficulty; CS↔IV high-value questions not cross-mapped (P2-7).
7. **Neighbor chapter IDs for PROD/AGT are uneven** — content often correct (“PROD”) without PROD-06/09/10 or AGT-11 in the interview boundary answers.

### Local
- ENT-03 missing risk≠criticality Q (P1-1)
- ENT-05 missing ENT-06 IV seam (P1-2)
- ENT-08.02 coverage (P1-3)
- ENT-06 / ENT-01 / ENT-09 are local strengths (Control Architecture; architecture≠governance; ENT↔PROD recovery)

---

## 7. Recommended Order of Remediation (not performed — audit only)
1. Add ENT-03 interview item (or extend Q12) for **risk vs criticality / ENT-09** (P1-1).
2. Add ENT-05 interview boundary coverage for **ENT-06** information-authority ↔ integration (P1-2).
3. Add 1–2 ENT-08.02 questions (intake evidence thresholds, funding stages, or stop conditions) (P1-3).
4. Name PROD-06/PROD-10 (and AGT-11 where relevant) on ENT-04/09 boundary answers; rebalance ENT-02/07 difficulty/lesson skew (P2s).
