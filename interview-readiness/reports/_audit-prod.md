# Audit — PROD (PROD-01 … PROD-12) Interview-Readiness Artifacts

**Date:** 2026-11-25
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)
**Canonical:** `docs/06-PROD/` (read-only)
**Scope:** 12 cheatsheets (`cheatsheets/PROD/`) + 13 interview files (`interview/PROD/`: 11 dedicated `PROD-XX-*` + legacy alias `ai-observability-and-telemetry.md` for PROD-05; PROD-05 has **no** dedicated interview file) = **133 interview questions**.

**Method:** Programmatic scan of all 25 files (front matter, headings, 7-field question schema, difficulty/type mix, lesson-ID ↔ path consistency, link and path existence with case sensitivity, cross-domain references, vendor leakage) plus a manual read of PROD-01 and PROD-05 in full and of every boundary / trade-off / scenario question in the other chapters. Per-question content of mid-chapter definition/how/why questions was spot-read, not individually line-edited.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 12 / 12 |
| Dedicated interview sets | 11 / 12 (PROD-05 served by legacy alias only) |
| Questions | 133 (11 per chapter; PROD-05 legacy = 12) |
| Missing structural fields (7 fields × 133 Qs) | 0 |
| Broken / case-mismatched canonical links (cheatsheet + interview) | 0 |
| ID ↔ path mismatches | 0 |
| Cheatsheet size | 457–571 words each, uniform 10-section template |
| Vendor leakage | None substantive; tool names appear only as weak-answer / trap examples |
| **Domain average** | **8.5 / 10** |
| P0 | 0 |
| P1 | 4 |
| P2 | 9 |

**Verdict:** PROD is the most uniform and boundary-disciplined domain audited. Defects are local (coverage skew, missing cross-domain pointers, PROD-05 naming), with a few systemic metadata/format gaps that apply to all 12 chapters.

---

## 2. 12-Row Matrix

| Chapter | CS | Interview file | Qs | Score /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---|---|---|---|---|---|---|
| PROD-01 Foundations | ✅ | `PROD-01-…` | 11 | **8.5** | Clean | Clean (Q11 defers to 02–12) | OK | OK-notes | Lesson `.02` tested by only 1–2 Qs; Q4 dual-ID |
| PROD-02 Packaging/Runtime | ✅ | `PROD-02-…` | 11 | **9.0** | Clean | Strong (Q10 vs PROD-09, Q11 vs 03/04) | OK | OK | None material |
| PROD-03 Serving | ✅ | `PROD-03-…` | 11 | **9.0** | Clean | **Best-in-set** (explicit Scope note + LLM-05 Q11) | OK | OK | None material |
| PROD-04 Deploy/Release | ✅ | `PROD-04-…` | 11 | **8.5** | Clean | Good (vs 11, vs 10) | OK | OK-notes | No ENT change-governance pointer; no Scope note |
| PROD-05 Observability | ✅ | **legacy only** `ai-observability-and-telemetry.md` | 12 | **8.0** | Clean | Partial (AGT-10/PROD-11 only) | OK | **Alias** | No canonical-named interview file; boundary refs incomplete |
| PROD-06 Reliability | ✅ | `PROD-06-…` | 11 | **9.0** | Clean | Strong (Scope note + AGT-11 Q4/Q11) | OK | OK | None material |
| PROD-07 Scaling/Capacity | ✅ | `PROD-07-…` | 11 | **8.5** | Clean | Good (vs 06/08) | OK | OK-notes | No worked capacity arithmetic; no LLM serving pointer |
| PROD-08 Perf/Cost | ✅ | `PROD-08-…` | 11 | **8.5** | Clean | Good (vs 05/07/11) | OK | OK-notes | No LLM-05 boundary despite "LLM request" Qs; `.03` thin |
| PROD-09 Security | ✅ | `PROD-09-…` | 11 | **8.5** | Clean | ENT-04 ✅; **AGT-11 absent in interview** | OK | OK-notes | Prompt-injection Q9 lacks AGT-11 hand-off |
| PROD-10 Ops/Incident | ✅ | `PROD-10-…` | 11 | **8.0** | Clean | Good (vs 04/05/06, AGT-11) | OK | OK-notes | Lesson `.01` (on-call readiness) tested by 1 Q; `.02` by 6 |
| PROD-11 Lifecycle/Eval | ✅ | `PROD-11-…` | 11 | **8.5** | Clean | **Strong** (LLM-08/RET-10/AGT-10/AGT-11) | OK | OK-notes | Lesson `.01` thin (2 Qs) |
| PROD-12 Readiness Review | ✅ | `PROD-12-…` | 11 | **8.5** | Clean | Partial (no AGT-12 / ENT in interview) | OK | OK-notes | Docs README flags PROD-12 vs AGT-12; artifacts silent |

**Domain average: (8.5+9.0+9.0+8.5+8.0+9.0+8.5+8.5+8.5+8.0+8.5+8.5) / 12 = 102.5 / 12 ≈ 8.54 → 8.5/10**

Status key: **OK** = no action; **OK-notes** = usable, P1/P2 items pending; **Alias** = served by legacy filename.

---

## 3. PROD↔Neighbor Watch

| Seam | Where covered | Assessment |
|---|---|---|
| **PROD↔LLM** (serving vs generation) | PROD-03 CS scope note + distinction row + Q11 (LLM-05); PROD-11 → LLM-08 | **Strong in 03/11.** PROD-08 (quantization, "streaming LLM service", slow LLM request) and PROD-07 (output length, GPU memory) touch generation-adjacent mechanics with **no LLM-xx pointer** → P2 |
| **PROD↔AGT safety** | PROD-06 (scope note, Q4, Q11, AGT-11), PROD-10 Q11 (AGT-11), PROD-11 Q11 (AGT-10/11), PROD-05 CS (AGT-10) | **Strong in 06/10/11.** PROD-09 interview omits AGT-11 though its CS includes it and docs README has an explicit "PROD-09 vs AGT-11" row → P1. PROD-12 omits AGT-12 → P2 |
| **PROD↔ENT security/governance** | PROD-09 scope note + Q11 (ENT-04); PROD-12 CS (`enterprise governance → ENT`) | **Adequate.** PROD-12 interview, PROD-05 (retention/privacy Q10), PROD-04 (change records / approvals) have no ENT pointer → P2 |
| PROD↔PROD (internal) | Every chapter has a boundary question; mapping consistent across CS/interview | Strong; ownership claims match docs README (no overlap claims found) |

---

## 4. Per-Chapter Notes

### PROD-01 — Foundations (8.5)
- Cheatsheet: clear definitions, 3-boundary distinction, trade-offs; Notes section maps all later PROD chapters (good).
- Interview: 11 Qs, mid-heavy (9 mid / 2 senior); lesson IDs `.01`×5, `.02`×1, `.03`×4. Q4 uses `PROD-01.01 / PROD-01.02` but links only the `02-` file.
- Q6 correctly defers handling mechanisms to PROD-06/10.
- **P2:** architecture/service-boundary lesson (`.02`) under-tested; **P2:** difficulty skew low.

### PROD-02 — Packaging & Runtime (9.0)
- Q10 (vs PROD-09 supply chain) and Q11 (vs 03/04) are exemplary ownership questions. Front matter adds a concept (artifact identity/provenance/lineage). Balanced `.01/.02/.03` (3/3/3).
- No issues above P2-nit.

### PROD-03 — Serving (9.0)
- Only chapter with serving-vs-LLM-05 separation expressed in CS title, scope note, distinction row, and dedicated Q11. Balanced lesson coverage. Streaming/batching trade-offs well framed.
- No issues.

### PROD-04 — Deploy & Release (8.5)
- Q10 (vs PROD-11 gates) and Q11 (vs PROD-10) clean; Q3 AI-specific CI/CD good. 
- **P2:** no Scope note (04 sits between 02 and 11 where overlap risk is highest); no ENT pointer for approvals/change control.

### PROD-05 — Observability (8.0)
- **Content quality good** (12 Qs, correlation/sampling/privacy/gap-analysis; Q10 privacy trade-off is a strong item).
- **P1:** no `PROD-05-*` canonical-named interview file; sole interview is the legacy alias. Prefer dedicated canonical naming (classify only; **do not delete**). Front matter/body has no alias/legacy marker so tooling cannot tell it is an alias.
- **P1 (boundary completeness):** Q9 and CS cite `PROD-11 / AGT-10` only — omits LLM-08/RET-10 (PROD-11 Q11 names all three) and AGT-11 (docs README: PROD-05 provides telemetry without owning agent reliability/safety).
- **P2:** 12 Qs vs 11 elsewhere (harmless but breaks uniform count assumptions).
- Q12 hand-off to PROD-06/08/10 is good.

### PROD-06 — Reliability (9.0)
- Scope note on PROD-06 ≠ AGT-11; Q4 reliability-vs-quality; Q9/Q10 fallback risk and fail-open/closed are strong senior items; 7 senior Qs.
- No issues.

### PROD-07 — Scaling & Capacity (8.5)
- Good bottleneck/autoscaling-signal/burst-with-cold-start scenarios; Q11 correct vs 06/08.
- **P2:** no worked numeric example (e.g., concurrency × latency → replicas, headroom) — conceptual only; reasonable for compress/test but weak for senior capacity-modeling probes.
- **P2:** no LLM serving pointer for token/KV-driven capacity limits.

### PROD-08 — Performance & Cost (8.5)
- Good benchmark-validity (Q9, open-loop) and cost-per-successful-request framing (Q10); defers acceptance to PROD-11.
- **P2:** no LLM-xx boundary for quantization / decoding-adjacent optimization; lesson `.03` tested by 2 Qs only.

### PROD-09 — Security (8.5)
- Strong ENT-04 boundary (Q11) and balanced `.01/.02/.03` coverage; AI threats (cost abuse, data exposure, extraction) are well chosen.
- **P1:** interview (Q9 prompt injection, Q11 boundary) omits AGT-11 hand-off (agent excessive agency / tool-boundary safety), though the CS Notes section and docs README have it. Highest-risk watch seam.

### PROD-10 — Operations & Incident (8.0)
- Triage, diagnosis-vs-mitigation, recovery definition, postmortems, runbooks are solid; Q10/Q11 boundary questions clean (AGT-11 noted).
- **P1:** lesson distribution `.01`×1, `.02`×6, `.03`×2 — on-call readiness / operations foundation (lesson 01) is effectively untested.

### PROD-11 — Lifecycle & Evaluation (8.5)
- Best cross-domain Q (Q11: LLM-08/RET-10/AGT-10/AGT-11 separation); Scope note present; health-vs-quality and baseline Qs good.
- **P2:** lesson `.01` (lifecycle of model/app/config) tested by only 2 Qs; `.02`/`.03` each 4.

### PROD-12 — Readiness Review (8.5)
- Ready / Conditionally Ready / Not Ready framing, evidence-quality and failure-of-review Qs are strong senior-level synthesis; 7 senior Qs.
- **P2:** docs README defines **PROD-12 vs AGT-12**; neither CS nor interview mention it. ENT appears only in CS notes.
- Note: canonical README for this chapter is `README.md` (others are `Readme.md`); artifact links match actual casing exactly — fine, but a case-sensitive-FS hazard if docs are renamed.

---

## 5. Issue Register

### P0 — none

### P1 (4)
| # | Chapter | Issue |
|---|---|---|
| P1-1 | PROD-05 | No dedicated `PROD-05-*` interview file; legacy alias is the only interview artifact and carries no alias/legacy marker. Classify as **legacy alias → canonical gap**; keep file (no delete). |
| P1-2 | PROD-05 | Boundary refs incomplete: AGT-11, LLM-08, RET-10 missing from Q9/CS nuance. |
| P1-3 | PROD-09 | Interview lacks AGT-11 safety boundary (prompt injection / tool boundaries); CS has it, interview doesn't. |
| P1-4 | PROD-10 | Lesson `.01` (on-call readiness) covered by 1 Q while `.02` has 6 — coverage skew. |

### P2 (9)
| # | Scope | Issue |
|---|---|---|
| P2-1 | PROD-01 | Lesson `.02` thin (1–2 Qs); Q4 dual-ID mapped to only one path; mid-heavy (9/2). |
| P2-2 | PROD-11 | Lesson `.01` thin (2 Qs). |
| P2-3 | PROD-08 | Lesson `.03` thin (2 Qs); no LLM-xx boundary pointer. |
| P2-4 | PROD-12 | No AGT-12 / ENT boundary in interview or CS body. |
| P2-5 | PROD-04 / 05 / 12 | ENT pointers absent (change approvals, telemetry retention/privacy policy, readiness sign-off governance). |
| P2-6 | PROD-04, 07, 08, 10, 12 (+01, 02, 05) | No `Scope note` blockquote (only 03/06/09/11 have it) — inconsistent boundary signalling. |
| P2-7 | PROD-07 | No numeric/worked capacity example. |
| P2-8 | PROD-05 | 12 Qs vs 11 uniform (alias carries extra Q). |
| P2-9 | All | CS "High-Value Interview Questions" (3 each) are not mapped to Q numbers in the interview file. |

---

## 6. Systemic vs Local

### Systemic (apply to most/all chapters)
1. **Front-matter minimalism** — only `artifact_type`, `mode`, `canonical_lessons`, `concepts_*`. No `chapter`, `status`, `generated/reviewed` date, `question_count`, or `alias_of` fields; this is why PROD-05's alias cannot be machine-identified (P1-1) and why status here is inferred.
2. **Scope-note inconsistency** (P2-6) — present in 4/12; the cross-domain seams (LLM/AGT/ENT) are only guaranteed in chapters where it exists.
3. **Uniform short answers** (~40–70 words), single "Common Weak Answer", no follow-up probes / rubric tiers / "staff" difficulty; good for recall, limited for senior depth. All 133 Qs are `mid` or `senior`.
4. **CS ↔ interview not cross-indexed** (P2-9).
5. **Lesson-coverage mapping is unenforced** — skew appears in 01, 08, 10, 11 (no per-lesson minimum).
6. **Positives (systemic):** zero broken links, exact-case paths, complete 7-field schema in 133/133 Qs, vendor-neutral, no ownership overlap with canonical docs, every chapter has an explicit boundary Q.

### Local (single chapter)
- PROD-05 alias/naming and boundary gaps (P1-1, P1-2)
- PROD-09 AGT-11 omission in interview (P1-3)
- PROD-10 lesson `.01` coverage (P1-4)
- PROD-12 AGT-12/ENT silence; PROD-07 no numerics; PROD-08 LLM seam; PROD-11/01 thin lesson coverage

---

## 7. Recommended Order of Remediation (not performed — audit only)
1. Add AGT-11 pointer to PROD-09 interview Q9/Q11 (P1-3).
2. Provide canonical `PROD-05-ai-observability-and-telemetry.md` interview (retain legacy as alias, mark in front matter) and extend boundary list (P1-1, P1-2).
3. Add 1 Q on lesson PROD-10.01 and rebalance (P1-4).
4. Add AGT-12 / ENT / LLM pointers (P2-3, 4, 5); standardize Scope notes and front-matter fields (systemic 1–2).
