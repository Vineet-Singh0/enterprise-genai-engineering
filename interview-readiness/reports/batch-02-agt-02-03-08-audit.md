# Batch 02 Audit — AGT-02 / AGT-03 / AGT-08

**Date:** 2026-11-25  
**Scope:** Controlled bulk-generation batch 2 (cheatsheet + interview set only)  
**Precondition:** Batch 01 verdict = `BATCH APPROVED` (verified)

---

## 1. Batch Scope

### Chapters

| Chapter | Title |
|---|---|
| AGT-02 | Agent Runtime, Loops & Bounded Autonomy |
| AGT-03 | Tools & Action Execution |
| AGT-08 | Agent Interfaces & Protocols |

### Generated

- 3 cheatsheets (`mode: compress`)
- 3 interview sets (`mode: test`)
- **6 learner-facing artifacts**
- **No labs**, system-design, debugging packs, or project stories
- No other AGT chapters

### Ownership evidence used

| Chapter | Evidence | Override file |
|---|---|---|
| AGT-02 | Explicit Scope + Cross-Chapter Boundaries in README | Not in 28-override set (high-confidence curriculum) |
| AGT-03 | Explicit Scope + Out of Scope list in README | Same |
| AGT-08 | Explicit MCP/A2A boundary + relationship tables in README | Same |

Internal ownership table used during generation:

| Chapter | Canonical Concepts | Explicitly Out of Scope | Referenced Chapters |
|---|---|---|---|
| AGT-02 | Runtime harness/loop; Decision→Action→Observation→Continuation; termination; budgets; bounded autonomy | Tool contracts; memory; planning; workflows; approvals; protocols; multi-agent; eval; safety strategy | AGT-01, AGT-03, AGT-05, AGT-07, AGT-11 |
| AGT-03 | Tool definitions/contracts/schemas; selection/routing/invocation; failures; side effects; idempotency | Runtime-loop design; memory; planning; workflows; approvals; protocols; multi-agent; eval; safety strategy; ENT/PROD security stacks | AGT-02, AGT-05, AGT-07, AGT-08, AGT-11 |
| AGT-08 | Capability interfaces; interoperability; MCP (capability interop); A2A (agent↔agent); contracts/discovery/versioning | Multi-agent architecture; tool-invocation depth; agent eval; full safety program; PROD ops; ENT governance | AGT-03, AGT-09, AGT-10, AGT-11, PROD, ENT |

---

## 2. Ownership Audit

| Chapter | Concept | Canonical Owner | Artifact Usage | Status |
|---|---|---|---|---|
| AGT-02 | Runtime harness / execution loop | AGT-02.01 | Compressed + tested | OK |
| AGT-02 | Decision → Action → Observation → Continuation | AGT-02.02 | Compressed + tested | OK |
| AGT-02 | Termination / bounded autonomy | AGT-02.03 | Compressed + tested | OK |
| AGT-03 | Tool contracts / capability boundaries | AGT-03.01 | Compressed + tested | OK |
| AGT-03 | Selection / routing / invocation | AGT-03.02 | Compressed + tested | OK |
| AGT-03 | Failures / side effects / idempotency | AGT-03.03 | Compressed + tested | OK |
| AGT-08 | Interoperability foundations | AGT-08.01 | Compressed + tested | OK |
| AGT-08 | MCP capability/tool interop | AGT-08.02 | Compressed + tested | OK |
| AGT-08 | A2A agent↔agent interop | AGT-08.03 | Compressed + tested | OK |
| — | Planning / replanning | AGT-05 | Referenced only | OK |
| — | Multi-agent architecture | AGT-09 | Referenced only | OK |
| — | Agent evaluation | AGT-10 | Referenced only | OK |
| — | Safety / containment | AGT-11 | Referenced only | OK |

No lesson-title-proxy ownership used. No invented ownership.

---

## 3. Artifact Inventory

| Chapter | Artifact | Path | Mode | Count | Validation |
|---|---|---|---|---:|---|
| AGT-02 | Cheatsheet | `interview-readiness/cheatsheets/AGT/AGT-02-agent-runtime-loops-and-bounded-autonomy.md` | compress | 430 words | PASS |
| AGT-02 | Interview | `interview-readiness/interview/AGT/AGT-02-agent-runtime-loops-and-bounded-autonomy.md` | test | 13 Q | PASS |
| AGT-03 | Cheatsheet | `interview-readiness/cheatsheets/AGT/AGT-03-tools-and-action-execution.md` | compress | 433 words | PASS |
| AGT-03 | Interview | `interview-readiness/interview/AGT/AGT-03-tools-and-action-execution.md` | test | 13 Q | PASS |
| AGT-08 | Cheatsheet | `interview-readiness/cheatsheets/AGT/AGT-08-agent-interfaces-and-protocols.md` | compress | 412 words | PASS |
| AGT-08 | Interview | `interview-readiness/interview/AGT/AGT-08-agent-interfaces-and-protocols.md` | test | 15 Q | PASS |

**Note:** Phase 1B combined artifacts (`AGT-02-03-runtime-and-tools.md`, `agent-runtime-and-tool-execution.md`) remain as representative regression artifacts; Batch 02 adds **per-chapter** compress/test pairs without deleting them.

---

## 4. Duplication Audit

### AGT-02

- **Compressed:** harness/loop, cycle stages, termination taxonomy, bounded autonomy
- **Tested:** no-termination risk, bound layering, no-progress, runtime vs planning/safety
- **Deferred:** tool contracts; planning; durable workflows; approvals; protocols; eval
- **Duplicate teaching found:** none material
- **Boundary refs:** AGT-03, AGT-05, AGT-07, AGT-11

### AGT-03

- **Compressed:** contract/boundary, selection/invocation, side effects/idempotency
- **Tested:** narrow tools, schema≠safe, tool vs decision failure, ambiguous timeout writes
- **Deferred:** runtime loop design; MCP/A2A design; approval architecture; safety strategy
- **Duplicate teaching found:** none material — curriculum Qs adapted/deepened, not pasted as lesson prose
- **Boundary refs:** AGT-02, AGT-05, AGT-07, AGT-08, AGT-11, PROD/ENT

### AGT-08

- **Compressed:** interop foundations; MCP vs A2A; anti-maturity-ladder; protocol selection
- **Tested:** tools-without-agents scenario; discovery≠authz; semantic incompatibility; A2A≠multi-agent
- **Deferred:** AGT-09 multi-agent design; AGT-10 eval; AGT-03 invocation depth; SDK tutorials
- **Duplicate teaching found:** none material — protocol trivia avoided
- **Boundary refs:** AGT-03, AGT-09, AGT-11, PROD, ENT

---

## 5. AGT Boundary Audit

| Boundary | Result |
|---|---|
| AGT-02 ↔ AGT-03 | Clean — runtime action stage vs tool contracts/invocation |
| AGT-02 ↔ AGT-04 | Clean — execution state mentioned only as non-owned pointer |
| AGT-02 ↔ AGT-05 | Clean — “what happens next” vs “right plan” |
| AGT-03 ↔ AGT-08 | Clean — local tool use vs capability/protocol interop |
| AGT-08 ↔ AGT-09 | Clean — A2A interop ≠ multi-agent requirement |
| AGT-08 ↔ AGT-10 | Clean — no agent-eval re-teaching |
| AGT-08 ↔ AGT-11 | Clean — protocol identity/authz vs safety strategy |
| AGT ↔ LLM | Clean — runtime ≠ model call |
| AGT ↔ RET | Not absorbed |
| AGT ↔ PROD / ENT | Referenced as ops/governance owners only |

**Informational:** AGT-02/03/08 chapter READMEs use `Readme.md` casing (same class of inconsistency as RET-05). Links use actual paths; `docs/` not modified.

---

## 6. Interview Quality

### AGT-02 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 3 / mid 7 / senior 3 |
| Types | definition, why, how, debugging, trade-off, scenario, failure-analysis, architecture |
| Expected / weak answers | Complete |
| Canonical coverage | AGT-02.01–03 + README |
| Reasoning quality | Termination/no-progress and ownership boundaries emphasized |

### AGT-03 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | definition, why, how, debugging, trade-off, scenario, failure-analysis, architecture |
| Expected / weak answers | Complete |
| Canonical coverage | AGT-03.01–03 + README |
| Reasoning quality | Contract/blast-radius and retry/idempotency judgment |

### AGT-08 (15)

| Dimension | Result |
|---|---|
| Difficulty | junior 4 / mid 8 / senior 3 |
| Types | definition, why, scenario, trade-off, failure-analysis, architecture, how |
| Expected / weak answers | Complete |
| Canonical coverage | AGT-08.01–03 + README |
| Reasoning quality | Architectural scenarios; explicit rejection of MCP→A2A→multi-agent ladder |

Framework-neutral: no LangGraph/LangChain/AutoGen/CrewAI inflation.

---

## 7. Validation Results

Commands via `uv run --python 3.12 python …`:

| Validator | Result |
|---|---|
| `validate-manifest.py` | **OK** — curriculum_content_rows=426; chapters=72 |
| `validate-links.py` | **OK** — checked=2150 missing=0 |
| `validate-ownership.py` | **OK** — overrides reviewed=28; ambiguous=0; blocked=0 |
| `validate-generated-artifacts.py` | **OK** — 21 files |

Targeted six-artifact checks (frontmatter, modes, canonical lessons, relative links, word/Q counts, expected answers): **PASS**.

No validator weakening. No infrastructure hotfix required.

---

## 8. Regression Results

| Prior phase / batch | Status |
|---|---|
| Phase 1A RET (cheatsheet/interview/lab) | **PASS** (included in 21-file artifact validation) |
| Phase 1B AGT representative (combined AGT-02/03 + lab) | **PASS** |
| Phase 1C PROD-05 | **PASS** |
| Batch 1 RET-05/08/10 | **PASS** |
| `docs/` untouched | **PASS** (`git status -- docs/` clean) |

---

## 9. Problems

### P0

None.

### P1

None.

### P2

1. **Dual AGT-02/03 artifact shapes** — Phase 1B combined compress/test artifacts coexist with Batch 02 per-chapter files. Informational; consider later consolidation guidance (not blocking).
2. **`Readme.md` casing** on AGT-02/03/08 — curriculum inconsistency reported, not fixed in `docs/`.
3. **Host Python shim** — validators still require `uv run --python 3.12` on this machine.

---

## 10. Batch Verdict

```text
BATCH APPROVED
```

---

## 11. Recommended Next Batch

**Smallest logical next batch:** cheatsheet + interview for **AGT-05** and **AGT-07** only (planning vs human control—complements runtime/tools/interop without opening multi-agent or eval yet).

Do **not** auto-generate AGT-09/10/11 or cross-domain bulk until that pair is reviewed.
