# Audit — AGT (AGT-01 … AGT-12) Interview-Readiness Artifacts

**Date:** 2026-11-25  
**Mode:** AUDIT-ONLY (no artifact, doc, script, template, or manifest modified; this file is the only write)  
**Canonical curriculum:** `docs/05-AGT/` (read-only)  
**Scope:** 12 dedicated cheatsheets + 12 dedicated interview sets in `interview-readiness/cheatsheets/AGT/` and `interview-readiness/interview/AGT/`; plus 2 legacy combined artifacts (classify only, **do not delete**).  
**Questions audited:** **147** dedicated (`AGT-XX-*`) + **12** legacy combined = every question read (no sampling).

**Method:** Full inventory of CS/IV paths; word counts; per-question 7-field schema check; difficulty/type/lesson-ID distribution; link resolution (case-sensitive path existence); comparison of claims against chapter `Readme.md` + teaching lessons; explicit watch on AGT↔LLM, AGT↔PROD, AGT↔RET eval, AGT-08↔AGT-09 (A2A vs multi-agent), AGT-07↔AGT-11 (approval vs safety).

---

## 1. Summary

| Metric | Result |
|---|---|
| Dedicated cheatsheets | 12 / 12 |
| Dedicated interview sets | 12 / 12 |
| Dedicated questions | **147** (11–15 per chapter) |
| Missing 7-field schema cells | **0** |
| Broken / case-mismatched canonical links (CS + IV paths) | **0** → Links **PASS** domain-wide |
| CS size (dedicated) | 492–624 words (uniform 10-section template) |
| Legacy combined CS | `cheatsheets/AGT/AGT-02-03-runtime-and-tools.md` (499 words) — **LEGACY COMBINED** |
| Legacy combined/alias IV | `interview/AGT/agent-runtime-and-tool-execution.md` (12 Q) — **LEGACY COMBINED/ALIAS** |
| Vendor leakage | None substantive |
| **Domain average (Overall)** | **8.5 / 10** |
| P0 | **0** |
| P1 | **3** |
| P2 | **11** |

**Verdict:** AGT interview-readiness is strong and boundary-aware on the highest-risk seams (runtime vs planning, A2A vs multi-agent, approval vs safety, agent eval vs RET-10, AGT-04 vs LLM-06). Defects are mostly local coverage skew and a few missing cross-domain hand-offs (ENT, PROD, AGT-06↔AGT-11 recovery). Legacy combined artifacts overlap dedicated AGT-02/03(+08) by design—classify, keep.

**Short summary:** domain avg **8.5/10**; **P0=0**, **P1=3**, **P2=11**.

---

## 2. 12-Row Matrix

| Chapter | Canonical CS | Canonical IV | CS words | Qs | Diff (j/m/s) | Overall /10 | Ownership | Links | Status | Top issue |
|---|---|---|---:|---:|---|---:|---|---|---|---|
| AGT-01 Foundations | `cheatsheets/AGT/AGT-01-agent-systems-foundations.md` | `interview/AGT/AGT-01-agent-systems-foundations.md` | 615 | 12 | 2/8/2 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | Mid-heavy; capability↔auth omits ENT |
| AGT-02 Runtime / bounds | `…/AGT-02-agent-runtime-loops-and-bounded-autonomy.md` | `…/AGT-02-agent-runtime-loops-and-bounded-autonomy.md` | 517 | 13 | 3/7/3 | **9.0** | CLEAN | PASS | PASS | None material |
| AGT-03 Tools / actions | `…/AGT-03-tools-and-action-execution.md` | `…/AGT-03-tools-and-action-execution.md` | 511 | 13 | 2/7/4 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | `.03` thin; some Qs keyed to `AGT-03.README` |
| AGT-04 State/context/memory | `…/AGT-04-state-context-and-memory.md` | `…/AGT-04-state-context-and-memory.md` | 546 | 12 | 2/6/4 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | IV has LLM-06; no dedicated RET hand-off Q |
| AGT-05 Planning | `…/AGT-05-planning-and-adaptive-execution.md` | `…/AGT-05-planning-and-adaptive-execution.md` | 571 | 12 | 2/7/3 | **8.0** | CLEAN | PASS | PASS_WITH_NOTES | **`.01` = 1 Q only** |
| AGT-06 Workflows / durable | `…/AGT-06-workflow-orchestration-and-durable-execution.md` | `…/AGT-06-workflow-orchestration-and-durable-execution.md` | 571 | 12 | 1/6/5 | **8.0** | MINOR OVERLAP | PASS | PASS_WITH_NOTES | IV soft-owns recovery *strategy* without AGT-11 |
| AGT-07 Human control | `…/AGT-07-human-control-and-approval.md` | `…/AGT-07-human-control-and-approval.md` | 570 | 11 | 1/7/3 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | Strong vs AGT-11; **ENT absent**; HOTL wording blur |
| AGT-08 Interfaces / MCP / A2A | `…/AGT-08-agent-interfaces-and-protocols.md` | `…/AGT-08-agent-interfaces-and-protocols.md` | 492 | 15 | 4/8/3 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | A2A (`.03`) only 2 Qs; some README lesson IDs |
| AGT-09 Multi-agent | `…/AGT-09-multi-agent-systems.md` | `…/AGT-09-multi-agent-systems.md` | 548 | 11 | 1/6/4 | **9.0** | CLEAN | PASS | PASS | Best A2A↔architecture seam |
| AGT-10 Evaluation | `…/AGT-10-agent-evaluation-and-behavioral-testing.md` | `…/AGT-10-agent-evaluation-and-behavioral-testing.md` | 597 | 12 | 1/5/6 | **9.0** | CLEAN | PASS | PASS | Strong RET-10 + AGT-05 verification seam |
| AGT-11 Reliability / safety | `…/AGT-11-agent-reliability-and-safety.md` | `…/AGT-11-agent-reliability-and-safety.md` | 624 | 12 | 1/6/5 | **8.5** | CLEAN | PASS | PASS_WITH_NOTES | Strong vs 03/07; PROD/ENT silent |
| AGT-12 Architecture review | `…/AGT-12-agent-architecture-and-design-review.md` | `…/AGT-12-agent-architecture-and-design-review.md` | 611 | 12 | 1/7/4 | **8.0** | CLEAN | PASS | PASS_WITH_NOTES | `.02` thin; PROD/ENT / PROD-12 silent |

**Domain average:** (8.5+9.0+8.5+8.5+8.0+8.0+8.5+8.5+9.0+9.0+8.5+8.0) / 12 = **102 / 12 = 8.5 / 10**

**Legacy (not in average):**

| Artifact | Class | Notes |
|---|---|---|
| `cheatsheets/AGT/AGT-02-03-runtime-and-tools.md` | LEGACY COMBINED | Compresses AGT-02+03; superseded by dedicated CS; keep |
| `interview/AGT/agent-runtime-and-tool-execution.md` | LEGACY COMBINED/ALIAS | 12 Q spanning AGT-02/03 (+ one AGT-08.01); overlaps dedicated sets; keep |

Status key: **PASS** = no action; **PASS_WITH_NOTES** = usable, P1/P2 pending; no chapter **FAIL**.

---

## 3. Score Detail (per chapter, /10)

| Chapter | CS Acc | CS Comp | CS Util | IV Qs | IV Ans | Reasoning | Boundaries | Links | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AGT-01 | 9 | 8 | 9 | 9 | 9 | 9 | 8 | 10 | **8.5** |
| AGT-02 | 9 | 9 | 9 | 9 | 9 | 9 | 10 | 10 | **9.0** |
| AGT-03 | 9 | 9 | 9 | 8 | 9 | 9 | 9 | 10 | **8.5** |
| AGT-04 | 9 | 9 | 9 | 8 | 9 | 9 | 8 | 10 | **8.5** |
| AGT-05 | 9 | 9 | 9 | 7 | 9 | 9 | 9 | 10 | **8.0** |
| AGT-06 | 9 | 9 | 9 | 8 | 8 | 8 | 7 | 10 | **8.0** |
| AGT-07 | 8 | 8 | 9 | 9 | 9 | 9 | 8 | 10 | **8.5** |
| AGT-08 | 9 | 8 | 9 | 8 | 9 | 9 | 10 | 10 | **8.5** |
| AGT-09 | 9 | 9 | 9 | 9 | 9 | 9 | 10 | 10 | **9.0** |
| AGT-10 | 9 | 9 | 9 | 9 | 9 | 9 | 10 | 10 | **9.0** |
| AGT-11 | 9 | 8 | 9 | 9 | 9 | 9 | 8 | 10 | **8.5** |
| AGT-12 | 9 | 8 | 9 | 8 | 8 | 9 | 7 | 10 | **8.0** |

---

## 4. Watch Seams (AGT ↔ neighbors)

| Seam | Where covered | Assessment |
|---|---|---|
| **AGT ↔ LLM** (memory/context) | AGT-04 CS scope + boundary prose + **IV Q4 (LLM-06)**; AGT-01 agent-vs-LLM | **Strong.** Execution-context vs model/context-window ownership is explicit. |
| **AGT ↔ RET eval** | AGT-10 CS + **IV Q3 (RET-10)**; AGT-04 CS distinction “Memory retrieval vs Retrieval Engineering” | **Strong in AGT-10.** AGT-04 interview never tests the RET hand-off (CS-only) → P2. |
| **AGT ↔ PROD** | AGT-03 CS notes (PROD/ENT); AGT-08 IV Q13 (PROD/ENT) | **Thin elsewhere.** AGT-11/12 curriculum points at production ops / readiness; artifacts mostly silent → P2. |
| **AGT-08 ↔ AGT-09** (A2A vs multi-agent) | AGT-08 CS + Q8/Q15; AGT-09 CS + **Q3** | **Best-in-set.** Mutual, accurate, curriculum-aligned. |
| **AGT-07 ↔ AGT-11** (approval vs safety) | AGT-07 CS + **Q6**; AGT-11 CS + **Q9** | **Strong mutual.** |
| **AGT-06 ↔ AGT-11** (compensation exec vs recovery strategy) | Domain + AGT-06 README: *AGT-11 decides strategy; AGT-06 executes*; CS Notes mention AGT-11 | **Weak in interview.** Q10 answers with “business recovery policy” without naming AGT-11 → P1 / MINOR OVERLAP. |
| **AGT-07 ↔ ENT** (human approval vs enterprise authz) | Curriculum: AGT-07 ≠ enterprise governance; ENT owns authorization | **Missing in CS Notes and IV** → P1. |

---

## 5. Per-Chapter Notes

### AGT-01 — Foundations (8.5) — PASS_WITH_NOTES
- **Paths:** CS/IV as matrix.  
- **CS:** Accurate responsibility-based agent definition; clear vs LLM/RAG/workflow; defers mechanics. Slightly long (615).  
- **IV:** 12 Q; lessons `.01`×5 / `.02`×4 / `.03`×3; mid-heavy (8 mid). Q3 correctly defers enforcement to AGT-07/11 but not ENT.  
- **Ownership:** CLEAN.  
- **Links:** PASS.

### AGT-02 — Runtime, Loops & Bounded Autonomy (9.0) — PASS
- Strong compress of harness/loop/termination; excellent IV coverage of no-progress, layered bounds, runtime vs planning (Q2) and vs safety (Q9).  
- Lesson skew toward `.03` (6) is justified by interview value of termination.  
- **Ownership:** CLEAN (dedicated). Legacy combined is separate.  
- **Links:** PASS.

### AGT-03 — Tools & Action Execution (8.5) — PASS_WITH_NOTES
- Contracts, selection, side effects/idempotency compressed cleanly; strong boundary Qs to AGT-07/11/08.  
- **P2:** lesson `.03` only 2 primary IDs (Q7, Q13); Q11/Q12 use `AGT-03.README` as canonical lesson ID (metadata smell).  
- **Ownership:** CLEAN.  
- **Links:** PASS.

### AGT-04 — State, Context & Memory (8.5) — PASS_WITH_NOTES
- Matches actual lessons (`01` lifecycle, `02` context engineering, `03` memory)—not the stale titles in domain nav text.  
- LLM-06 boundary is CS+IV.  
- **P2:** no interview Q that states “RET owns retrieval systems; AGT-04 consumes results into context/memory.”  
- **Ownership:** CLEAN.  
- **Links:** PASS.

### AGT-05 — Planning & Adaptive Execution (8.0) — PASS_WITH_NOTES
- Content quality high (deviation vs invalidation, local adapt vs replan, verification vs critique, vs AGT-02/10).  
- **P1:** `AGT-05.01` (decomposition/planning foundations) appears as primary ID on **only Q1**; `.02` has 7. Under-tests chapter foundation.  
- **Ownership:** CLEAN.  
- **Links:** PASS.

### AGT-06 — Workflow Orchestration & Durable Execution (8.0) — PASS_WITH_NOTES
- Excellent durability/checkpoint/compensation teaching; clean vs AGT-02 and AGT-04 memory.  
- **P1 / MINOR OVERLAP:** curriculum hard rule—*AGT-11 decides recovery strategy; AGT-06 executes compensation*. CS Notes mention Safety→AGT-11, but IV never tests that seam; Q10 (“Decide by business recovery policy…”) answers the *strategy* question inside AGT-06.  
- **P2:** `.01` patterns covered by only 2 Qs.  
- **Links:** PASS.

### AGT-07 — Human Control & Approval (8.5) — PASS_WITH_NOTES
- Strong HITL/HOTL/approval/escalation set; **Q6** is the reference approval↔safety boundary.  
- **P2 (accuracy):** CS collapses “HOTL / human-over-the-loop”; IV Q1 title says “human-on/over-the-loop (HOTL)” though the answer does separate three levels—curriculum treats on-the-loop vs over-the-loop as distinct.  
- **P1:** no ENT hand-off for enterprise identity/authorization/governance (README: chapter is not enterprise governance). Q5 defines authorization without naming ENT.  
- **Ownership:** CLEAN vs AGT-11.  
- **Links:** PASS.

### AGT-08 — Interfaces, MCP & A2A (8.5) — PASS_WITH_NOTES
- Leanest CS (492) but dense and accurate; maturity-ladder rejection (Q15) and A2A≠multi-agent (Q8) are excellent.  
- **P2:** `.03` A2A only Q8–Q9; MCP-heavy; Q11/Q13/Q15 keyed to `AGT-08.README`; junior count highest in domain (4).  
- PROD/ENT boundary present in Q13 (good).  
- **Ownership:** CLEAN.  
- **Links:** PASS.

### AGT-09 — Multi-Agent Systems (9.0) — PASS
- Justification test, delegation contract, failure containment, deadlock/livelock, and **Q3 A2A boundary** are curriculum-faithful.  
- Balanced lesson mix. No ownership violations.  
- **Links:** PASS.

### AGT-10 — Evaluation & Behavioral Testing (9.0) — PASS
- Agent quality vs evaluation quality, trajectory vs outcome, RET-10, AGT-05 verification vs eval, LLM-judge risks—all present and accurate.  
- Senior-leaning mix appropriate.  
- **Links:** PASS.

### AGT-11 — Reliability & Safety (8.5) — PASS_WITH_NOTES
- Failure/recovery, execution/state safety, excessive agency, tool-output-as-instructions (Q10), vs AGT-03/07 all solid.  
- **P2:** no PROD (infra/runtime security) or ENT (enterprise policy) pointer despite domain cross-domain table.  
- Balanced `.01/.02/.03` (4/4/4).  
- **Links:** PASS.

### AGT-12 — Architecture & Design Review (8.0) — PASS_WITH_NOTES
- Correct synthesis posture (does not re-own mechanics); ADR, review vs validation, least-autonomous selection good.  
- **P2:** `.02` end-to-end design only 2 Qs; docs README connects PROD readiness and enterprise concerns—artifacts silent (no PROD-12 / ENT).  
- **Ownership:** CLEAN (integration, not re-teach).  
- **Links:** PASS.

---

## 6. Issue Register

### P0 — none

### P1 (3)

| # | Chapter | Finding | Evidence | Why it matters | Recommended action (no rewrite performed) |
|---|---|---|---|---|---|
| P1-1 | AGT-05 | Lesson `.01` (decomposition / planning foundations) under-tested | Primary lesson IDs: `.01`=1, `.02`=7, `.03`=4 | Interviewers probing planning *construction* get almost no dedicated coverage; skew hides curriculum weight of lesson 01 | Add 1–2 Qs on decomposition / plan structure / dependencies (map to `.01`); optionally retag one `.02` Q if dual-fit |
| P1-2 | AGT-06 | Recovery-*strategy* vs compensation-*execution* seam missing in IV | Domain + AGT-06 README: AGT-11 decides retry/compensation/containment; AGT-06 executes. IV Q10 answers strategy (“Decide by business recovery policy…”) with no AGT-11 pointer; CS Notes only | Soft ownership of AGT-11 concepts inside AGT-06 answers; candidates may conflate durable mechanics with safety strategy | Add a Boundary Q (or amend Q10 expected answer) naming AGT-11 strategy vs AGT-06 execution; keep compensation mechanics in AGT-06 |
| P1-3 | AGT-07 | ENT enterprise-authorization hand-off absent | AGT-07 README / domain: human control ≠ enterprise governance; ENT owns identity/authz/compliance. CS Notes list AGT-11/06/03 but not ENT; IV Q5 defines authorization without ENT | Approval-vs-authz is a common interview trap; without ENT, AGT-07 appears to own enterprise authorization | Add one sentence in CS Notes + IV expected answer / Boundary Q pointing authorization policy to ENT |

### P2 (11)

| # | Scope | Finding | Evidence | Why it matters | Recommended action |
|---|---|---|---|---|---|
| P2-1 | AGT-07 | HOTL vs human-over-the-loop conflated in CS / Q1 title | CS Core Definition merges “HOTL / human-over-the-loop”; IV Q1 title “human-on/over-the-loop (HOTL)” though answer distinguishes three levels | Curriculum carefully separates on-the-loop vs over-the-loop | Split terminology in CS and Q1 stem to match lesson 01 |
| P2-2 | AGT-04 | RET boundary CS-only | CS distinction + mode line mention RET; IV only LLM-06 (Q4) | Incomplete AGT↔RET watch in test mode | Add one IV Boundary Q: agent memory/context vs RET retrieval systems |
| P2-3 | AGT-03 | Lesson `.03` thin; README lesson IDs | `.03` = Q7+Q13; Q11/Q12 ID = `AGT-03.README` | Side-effect/idempotency is high-stakes; README IDs break lesson analytics | Add one `.03` scenario; map boundary Qs to nearest teaching lesson |
| P2-4 | AGT-08 | A2A (`.03`) thin; README IDs; junior-heavy | `.03`=Q8–Q9 only; Q11/13/15 → README; 4 junior | Protocol vs architecture interviews need deeper A2A contract probes | Add 1 A2A failure/identity Q; retag README Qs; shift one junior to mid |
| P2-5 | AGT-12 | End-to-end design (`.02`) thin; PROD/ENT silent | `.02`=2 Qs; CS/IV never mention PROD-12 / ENT despite chapter README | Synthesis chapter should name production/enterprise review neighbors | Add one composition Q + PROD/ENT pointer in Notes or Boundary Q |
| P2-6 | AGT-11 | PROD/ENT security boundary absent | Domain table: AGT-11 ≠ PROD infra security ≠ ENT policy; artifacts silent | Safety interviews often ask where agent safety stops | Add short CS Notes + optional Boundary clause in Q8/Q9 answers |
| P2-7 | AGT-06 | Lesson `.01` thin | Patterns Q1+Q3 only | Branch/loop/parallelism underrepresented vs durability | Add one parallelism/fan-in failure Q on `.01` |
| P2-8 | Legacy | Combined CS/IV unmarked | `AGT-02-03-runtime-and-tools.md`; `agent-runtime-and-tool-execution.md` (also pulls AGT-08.01) | Tooling cannot distinguish legacy vs canonical; learner confusion | Front-matter `status: legacy_combined` / `superseded_by: […]`; do **not** delete |
| P2-9 | Systemic | Uneven Q counts (11–15) | AGT-07/09=11; AGT-08=15; others 12–13 | Breaks uniform coverage assumptions | Normalize toward 12±1 when editing |
| P2-10 | Systemic | CS “High-Value Interview Questions” not mapped to IV Q# | All 12 CS files | Compress↔test cross-navigation weak | Add Q# references or drop section if redundant |
| P2-11 | Systemic | Minimal front matter | Only `artifact_type`, `mode`, `canonical_lessons`, concepts_* | Same gap as PROD audit: no alias/status/dates | Optionally add `chapter`, `status`, `question_count` |

---

## 7. Systemic vs Local

### Systemic (most/all chapters)
1. Uniform template quality: 10-section CS; 7-field IV; zero broken links; vendor-neutral.  
2. Boundary culture is generally strong inside AGT (especially 02/08/09/10/07↔11).  
3. Cross-domain PROD/ENT pointers inconsistent (present mainly in 03/08).  
4. Lesson-coverage mapping unenforced → skew in 05, 03, 06, 08, 12.  
5. Front-matter / legacy marking / CS↔IV index gaps (P2-8…P2-11).  
6. Short expected answers (~30–50 words): good recall density; limited staff-depth rubrics (acceptable for current IR mode).

### Local
- AGT-05 `.01` coverage (P1-1)  
- AGT-06↔AGT-11 recovery seam (P1-2)  
- AGT-07 ENT + HOTL wording (P1-3, P2-1)  
- AGT-04 RET IV gap; AGT-11/12 PROD silence; AGT-08 A2A thin; legacy combined overlap  

### Weakest chapters (Overall)
1. **AGT-05 (8.0)** — coverage skew  
2. **AGT-06 (8.0)** — recovery-strategy overlap risk  
3. **AGT-12 (8.0)** — thin `.02` + missing PROD/ENT  

### Strongest
**AGT-02, AGT-09, AGT-10 (9.0)**

---

## 8. Ownership Summary

| Chapter | Ownership label | Rationale |
|---|---|---|
| AGT-01 … AGT-05, AGT-07 … AGT-12 (dedicated) | **CLEAN** | Concepts match chapter ownership tables; cross-refs are pointers, not re-teaching |
| AGT-06 (dedicated) | **MINOR OVERLAP** | Compensation execution correct; IV Q10 answers strategy without AGT-11 |
| Legacy CS `AGT-02-03-…` | **SIGNIFICANT OVERLAP** (by design) | Intentionally combines AGT-02+03; superseded by dedicated files |
| Legacy IV `agent-runtime-and-tool-execution.md` | **SIGNIFICANT OVERLAP** (by design) | Combines AGT-02/03 (+ AGT-08.01); alias/combined of dedicated sets |
| Any chapter | **OWNERSHIP VIOLATION** | **None found** in dedicated artifacts |

---

## 9. Links

**Domain Links: PASS**  
All cheatsheet relative links and all interview `Path:` values resolve to existing `docs/05-AGT/...` files (including `Readme.md` casing). No FAIL chapters.

---

## 10. Recommended Remediation Order (audit only — not performed)
1. AGT-06 IV: add AGT-11 strategy vs AGT-06 execution boundary (P1-2).  
2. AGT-05: add `.01` planning-foundation Qs (P1-1).  
3. AGT-07: ENT hand-off + HOTL terminology fix (P1-3, P2-1).  
4. Mark legacy combined artifacts in front matter (P2-8).  
5. Batch P2 coverage/pointer fixes (04 RET, 03/08/12 lesson skew, 11/12 PROD/ENT).

---

*End of AGT audit.*
