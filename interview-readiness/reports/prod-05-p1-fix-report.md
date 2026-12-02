# PROD-05 P1 Fix Report

## Problem

PROD-05 had a dedicated cheatsheet (`PROD-05-ai-observability-and-telemetry.md`) but its only interview lived under the non-prefixed path `ai-observability-and-telemetry.md`. Audit classified it as a **legacy alias** (Status: Alias; Overall 8.0) with **partial boundary coverage**—primarily a canonical naming/identity gap plus incomplete neighbor hand-offs, not ownership bleed.

## Existing Artifact

| Field | Value |
|---|---|
| Path | `interview-readiness/interview/PROD/ai-observability-and-telemetry.md` |
| Question count | 12 |
| Primary ownership | PROD-05 (CLEAN) |
| Boundary coverage (before) | Partial — Q9 named PROD-11/AGT-10 only; Q12 named PROD-06/08/10 lightly; AGT-11 / LLM-08 / RET-10 seams thin |
| Why legacy | Missing dedicated `PROD-05-*` filename; unmarked as alias; tooling could not distinguish canonical pairing |

## New Canonical Artifact

| Field | Value |
|---|---|
| Path | `interview-readiness/interview/PROD/PROD-05-ai-observability-and-telemetry.md` |
| Question count | **12** |
| PROD-05-owned | **12 / 12** (all primary IDs are PROD-05.*) |
| Boundary questions | **2** (Q9 eval/safety; Q12 reliability/perf/ops) |
| Difficulty | junior 0 · mid 7 · senior 5 |
| Naming | Matches cheatsheet slug |

## Existing Question Classification

| Q | Classification | Notes |
|---|---|---|
| Q1 Definition | **KEEP** | Strong observability vs telemetry |
| Q2 Why AI signals | **REFINE** | Kept content; single primary ID → `PROD-05.02` |
| Q3 Logs/metrics/traces | **KEEP** | Core `.02` coverage |
| Q4 Cardinality | **REFINE** | Kept; weak-answer nits aligned to audit examples |
| Q5 Latency debug | **REFINE** | Explicit PROD-08 hand-off without absorbing optimization |
| Q6 Model rollout scenario | **KEEP** | Strong evidence-gap scenario |
| Q7 Pipeline / sampling | **REFINE** | Emphasized sampling information-loss trade-off |
| Q8 Correlation failure | **REFINE** | Single ID `PROD-05.03`; weak-answer nits |
| Q9 Eval boundary | **REFINE** | Expanded to PROD-11/AGT-10 + LLM-08/RET-10 mention + AGT-11 safety hand-off |
| Q10 Privacy | **KEEP** | Privacy-aware observability |
| Q11 Tool-path signals | **KEEP** | AI-specific signal selection |
| Q12 Escalation | **REFINE** | Explicit PROD-06 SLO/policy vs evidence; PROD-08; PROD-10 |

**REPLACE:** none — content was already PROD-05-owned; gaps were naming + boundary completeness.

## New Question Coverage

| Lesson | Questions |
|---|---|
| PROD-05.01 | Q1, Q6 |
| PROD-05.02 | Q2, Q3, Q5, Q11 |
| PROD-05.03 | Q4, Q7, Q8, Q10 |
| PROD-05.README | Q9, Q12 |

## Boundary Coverage

| Seam | Where | Re-teach? |
|---|---|---|
| PROD-05 ↔ PROD-06 | Q12 (evidence vs SLO/reliability policy) | No |
| PROD-05 ↔ PROD-08 | Q5, Q12 (evidence vs optimization) | No |
| PROD-05 ↔ PROD-10 | Q12 (evidence vs incident process) | No |
| PROD-05 ↔ PROD-11 / AGT-10 | Q9 (ops evidence vs evaluation) | No |
| PROD-05 ↔ LLM-08 / RET-10 | Q9 (methodology ownership reference) | No |
| PROD-05 ↔ AGT-11 | Q9 (telemetry ≠ agent safety ownership) | No |

## Legacy Alias Handling

| Action | Detail |
|---|---|
| Preserved | `ai-observability-and-telemetry.md` not deleted; body questions unchanged |
| Front matter | `status: legacy`, `alias_of: interview/PROD/PROD-05-ai-observability-and-telemetry.md`, `canonical_chapter: PROD-05` |
| Banner | LEGACY title + link to canonical dedicated file |

## Canonical Pairing

```text
cheatsheets/PROD/PROD-05-ai-observability-and-telemetry.md
interview/PROD/PROD-05-ai-observability-and-telemetry.md
```

Cheatsheet not modified (pairing already consistent).

## Validation Results

```text
validate-manifest: OK
validate-links: checked=2150 missing=0
validate-ownership: OK
validate-generated-artifacts: OK
git status -- docs/: clean
```

Manual: Paths use `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/` with `Readme.md` casing matching disk.

## Files Changed

1. **Created** `interview-readiness/interview/PROD/PROD-05-ai-observability-and-telemetry.md`
2. **Updated** `interview-readiness/interview/PROD/ai-observability-and-telemetry.md` (alias metadata + banner only)
3. **Created** `interview-readiness/reports/prod-05-p1-fix-report.md`

## Files Intentionally Not Changed

- `docs/**`
- PROD-05 cheatsheet
- All other chapters / interview sets / cheatsheets
- Templates, validators, scripts, manifests
- Remaining P1/P2 backlog (ENG-02/05, AGT-*, ENT-*, LLM-*, RET-10/11, PROD-09/10, etc.)

## P1 Resolution

**RESOLVED** for PROD-05 naming/canonicality + boundary completeness addressed in this pass.

| Criterion | Status |
|---|---|
| Dedicated `PROD-05-*` canonical IV | ✓ |
| Exactly one clear canonical | ✓ |
| PROD-05 ownership | ✓ |
| Neighbor boundaries without re-teach | ✓ |
| Legacy preserved + marked | ✓ |
| Links / validators / docs clean | ✓ |

## Remaining P1/P2 Issues

Unchanged backlog (not fixed here), including:

- ENG-02 / ENG-05 coverage gaps
- AIF-01↔AIF-03; LLM-05 tool-call↔AGT; LLM-10 RET/AGT
- AGT-05/06/07 seams
- PROD-09↔AGT-11; PROD-10.01 skew
- ENT-03/05/08; RET-10.04 / RET-11.01
- Systemic P2: front-matter elsewhere, CS↔IV HV cross-links, dual-ID Path patterns
