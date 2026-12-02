# P1 Batch Fix Report

**Mode:** targeted remediation only (no bulk regeneration; `docs/` untouched)  
**Prior completed:** RET-06 P0 · PROD-05 P1 naming/alias  
**This pass:** remaining audit P1 backlog (boundaries + coverage)

## Summary

| Track | Items | Status |
|---|---|---|
| Boundary patches | PROD-09, LLM-05, LLM-10, AGT-06, AGT-07, ENT-03, ENT-05, AIF-01 | Done |
| Dual-ID normalize | LLM-06 Q10/Q13 | Done |
| Coverage rebalance | ENG-02/05/06, AGT-05, PROD-10, ENT-08, RET-10/11 | Done |
| Light RET↔LLM pointers | RET-01 Q7, RET-05 Q11 | Done |
| AIF-03 → LLM-08 hand-off | AIF-03 Q11 | Done |
| Validators | manifest / links / ownership / generated-artifacts | **OK** |
| `docs/` | | **clean** |

## Boundary fixes

| Chapter | Change |
|---|---|
| PROD-09 | Q9 + Q11: AGT-11 hand-off for agentic injection/tool abuse |
| LLM-05 | Q10: tool-call **request** (generation) vs AGT **execution** + PROD-03 serving |
| LLM-10 | Q12: RET + AGT selection hand-offs added |
| AGT-06 | Q10: AGT-11 owns recovery *strategy*; AGT-06 executes |
| AGT-07 | Q5: ENT owns enterprise authorization/IAM |
| ENT-03 | Q12: risk ≠ criticality → ENT-09 |
| ENT-05 | Q12: information authority ≠ ENT-06 integration |
| AIF-01 | Q12: AIF-03 ML methodology + AIF-04 backprop hand-offs |

## Coverage fixes

| Chapter | Change |
|---|---|
| ENG-02 | Q9 → `ENG-02.09` OOP basics |
| ENG-05 | Q1 → `.09` env setup; Q2 → `.04` file ops |
| ENG-06 | Q12 → `ENG-06.01` networking basics |
| AGT-05 | Q12 → `.01` (now ≥2 primaries on foundations) |
| PROD-10 | Q2 → `PROD-10.01` on-call readiness |
| ENT-08 | Q5 → `ENT-08.02` intake/funding |
| RET-10 | Q15 → `RET-10.04` (`.04` now 2×) |
| RET-11 | Q3 → `RET-11.01` (`.01` now 3×) |
| RET-01 / RET-05 | Explicit `LLM-06` pointers on generation-adjacent Qs |
| LLM-06 | Q10 single ID `LLM-06.05` + matching Path; Q13 `LLM-06.07` |
| AIF-03 | Q11 Expected Answer → LLM-08 eval methodology hand-off |

## Files changed (this batch)

Under `interview-readiness/interview/`:

- `PROD/PROD-09-production-ai-security.md`
- `LLM/LLM-05-inference-and-text-generation.md`
- `LLM/LLM-10-model-selection-and-ecosystem-decisions.md`
- `LLM/LLM-06-context-engineering-and-context-constraints.md`
- `AGT/AGT-06-workflow-orchestration-and-durable-execution.md`
- `AGT/AGT-07-human-control-and-approval.md`
- `AGT/AGT-05-planning-and-adaptive-execution.md`
- `ENT/ENT-03-enterprise-ai-risk-impact-oversight-and-assurance.md`
- `ENT/ENT-05-enterprise-ai-data-governance-and-information-control.md`
- `ENT/ENT-08-ai-economics-finops-and-portfolio-governance.md`
- `AIF/AIF-01-mathematics-foundation.md`
- `AIF/AIF-03-machine-learning-foundations.md`
- `ENG/ENG-02-programming-foundations.md`
- `ENG/ENG-05-linux-and-development-environment.md`
- `ENG/ENG-06-networking-fundamentals.md`
- `PROD/PROD-10-ai-operations-and-incident-management.md`
- `RET/RET-10-retrieval-evaluation-and-experimental-design.md`
- `RET/RET-11-retrieval-diagnostics-and-optimization.md`
- `RET/RET-01-*.md`, `RET/RET-05-*.md`

Plus this report.

## Intentionally not changed

- `docs/**`
- Cheatsheets (except prior RET-06/PROD-05 work)
- Systemic **P2** polish (front-matter everywhere, CS↔IV HV cross-links, dual-ID Path completeness across all domains, junior-mix rebalance, word-count nits)
- Labs / system-design / debugging / project-stories

## Validation

```text
validate-manifest: OK
validate-links: missing=0
validate-ownership: OK
validate-generated-artifacts: OK
git status -- docs/: clean
```

## Freeze status (updated)

| Item | Status |
|---|---|
| P0 RET-06 | Resolved (prior) |
| P1 PROD-05 naming | Resolved (prior) |
| Remaining audit P1s | **Resolved (this batch)** |
| P2 backlog | **Still open** (local/cosmetic/systemic polish) |

**Recommended verdict after this batch:** 🟢 **READY TO FREEZE** for chapter-level IR **if** P2 issues are accepted as non-blocking polish — or remain 🟡 until a dedicated P2 polish pass.

## Remaining P2 (not fixed)

Examples only — full list in domain `_audit-*.md` / `post-bulk-quality-audit.md`:

- Minimal front matter / missing `alias_of` on older legacy AGT combined files
- CS High-Value Questions not cross-indexed to IV Q#
- Dual Canonical Lesson ID + single Path elsewhere (ENG pattern)
- Junior underweight on some LLM sets
- Scope-note inconsistency across PROD
- Minor word-count overs (ENG-02/05)
