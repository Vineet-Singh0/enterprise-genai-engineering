# Phase 1B — AGT Cross-Domain Generation Contract Audit

**Date:** 2026-11-25  
**Prior:** Phase 0 + Phase 1A (RET/RAG trio)  
**Constraint:** `docs/` untouched  

---

## 1. Selected AGT Topic

| Field | Value |
|---|---|
| **Selected topic** | **Agent Runtime + Tool Execution** (AGT-02 + AGT-03) |
| **Why selected** | Strongest framework-free runnable surface; explicit Owns/Out-of-Scope on AGT-03; structurally different from RET pipelines (control loop + action boundary vs retrieve/rank/generate). MCP (AGT-08) would tempt protocol SDKs; AGT-10 eval would invite fabricated judge metrics. |
| **Canonical chapters** | AGT-02, AGT-03 (boundary pointer to AGT-08 in interview architecture Q) |
| **Canonical lessons** | AGT-02.01–03, AGT-03.01–03 |
| **Concepts** | Runtime loop; continuation; bounded autonomy; tool contracts; invocation; tool failures/side effects |
| **Why good cross-domain contract test** | Exercises compress/test/apply on **stateful control + side-effecting actions**, not retrieval metrics; forces LLM-vs-AGT boundary (baseline decision is rule-based, not an LLM rewrite) |

---

## 2. Ownership Validation

| Concept | Canonical Owner | Artifact Usage | Ownership Status |
|---|---|---|---|
| Runtime harness / execution loop | AGT-02 | Lab apply; cheatsheet compress; interview test | explicit/high in curriculum README |
| Decision → action → observation → continuation | AGT-02 | Lab + interview | curriculum |
| Termination / budgets / no-progress | AGT-02 | Lab apply (measured stops) | curriculum |
| Tool definitions & contracts | AGT-03 | Lab registry; interview | explicit Out-of-Scope list in AGT-03 README |
| Tool selection / invocation | AGT-03 | Lab invoke path | curriculum |
| Tool failures / side effects / idempotency | AGT-03 | Lab errors + `side_effecting` flag | curriculum |
| MCP / A2A interoperability | AGT-08 | Interview architecture distinction only | referenced, not re-owned |
| Agent evaluation methodology | AGT-10 | Explicitly out of lab scope | not used as owner |
| Model generation / reasoning | LLM | Not baseline-owned; rule router instead | preserved |

---

## 3. AGT Cheatsheet

| Field | Value |
|---|---|
| Path | `interview-readiness/cheatsheets/AGT/AGT-02-03-runtime-and-tools.md` |
| Word count | **~499** |
| Concepts compressed | runtime loop, bounds, tool contracts, failures |
| Canonical lessons | AGT-02.01–03, AGT-03.01–03 |
| Duplication | Compress-only; MCP/eval deferred with pointers |
| Validation | ownership + generated-artifacts **OK** |

---

## 4. AGT Interview Set

| Field | Value |
|---|---|
| Path | `interview-readiness/interview/AGT/agent-runtime-and-tool-execution.md` |
| Question count | **12** |
| Type mix | definition, why, how (×2), trade-off (×2), debugging (×2), scenario (×2), architecture, failure-analysis |
| Canonical coverage | AGT-02, AGT-03, AGT-08 (boundary) |
| Expected answers | All 12 present |
| Duplication | Reasoning-focused; not lesson prose dumps |
| Validation | **OK** |

---

## 5. AGT Lab

| Field | Value |
|---|---|
| Path | `interview-readiness/labs/AGT/agent-runtime-tool-loop-mini/` |
| Architecture | decide → registry.invoke → observe → continue/terminate |
| Dependencies | **stdlib only** |
| Commands | `python3 -m compileall src`; `python3 -m src --demo all`; `python3 run_tests.py` |
| Execution | Demo OK |
| Tests | **4 passed, 0 failed** |
| Measured outputs | success `completed` + `sum=5.0`; unknown → `unknown_tool` then `stop_on_unknown_tool`; loop → `terminated_no_progress` |
| Duplication | No agent textbook; applies controls via code tasks |

---

## 6. RET vs AGT Contract Comparison

| Dimension | RET/RAG | AGT | Contract Consistent? |
|---|---|---|---|
| Cheatsheet mode | compress | compress | **Yes** |
| Interview mode | test | test | **Yes** |
| Lab mode | apply | apply | **Yes** |
| Canonical links | real `docs/` paths | real `docs/` paths | **Yes** |
| Ownership enforcement | no re-own; validators | no re-own; validators | **Yes** |
| Duplication protection | theory deferred to lessons | theory deferred; MCP/eval out | **Yes** |
| Runnable validation | mock dense RAG measured | stdlib runtime measured | **Yes** |
| Artifact metadata | frontmatter modes | frontmatter modes | **Yes** |

---

## 7. Problems

### P0
- None.

### P1
- First AGT lab README failed validator for missing `Implementation Steps` heading — fixed with minimal section (contract still enforced).
- AGT-02/03 were not in the Phase 1A 28-override set (already high-confidence); still documented ownership table for this phase.

### P2
- Rule-based decision router is intentionally not an LLM; interviewers may ask for LLM tool-calling next — keep as extension, not Phase 1B scope.
- Learning platform still does not index `interview-readiness/`.

---

## 8. Generation Contract Assessment

| Area | Grade |
|---|---|
| Ownership | **PASS** |
| Metadata | **PASS** |
| Canonical linking | **PASS** |
| Compress/Test/Apply modes | **PASS** |
| Duplication protection | **PASS** |
| Validation | **PASS** |
| Cross-domain mapping | **PASS** (RET family ≠ AGT family both OK) |
| Runnable labs | **PASS** |

---

## 9. Bulk Generation Verdict

```text
READY FOR CONTROLLED BULK GENERATION
```

Rationale: the same contract (compress / test / apply + canonical links + ownership non-claims + runnable measured labs) held on a **second, structurally different** domain family.  

Still **controlled**: generate in small reviewed batches (chapter families), not “all artifacts at once.” Spot-check PROD or ENT before claiming universal coverage.

---

## 10. Recommended Next Step

Generate a **bounded batch** of cheatsheets only for **AGT-02, AGT-03, AGT-08** (plus matching interview sets if review capacity allows) — **or** one PROD compress+test pair (e.g., PROD-05) as a third-structure smoke test — then human review. Do **not** auto-generate all 72 chapters.

---

## Appendix — Commands

```bash
python3 interview-readiness/scripts/validate-manifest.py   # OK
python3 interview-readiness/scripts/validate-links.py      # 2150/0
python3 interview-readiness/scripts/validate-ownership.py  # OK
python3 interview-readiness/scripts/validate-generated-artifacts.py  # OK

cd interview-readiness/labs/AGT/agent-runtime-tool-loop-mini
python3 -m compileall src
python3 -m src --demo all
python3 run_tests.py   # 4 passed

git status -- docs/   # clean
# Phase 1A RET artifacts still present
```
