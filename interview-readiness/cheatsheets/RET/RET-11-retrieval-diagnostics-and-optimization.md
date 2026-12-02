---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-11.01
  - RET-11.02
  - RET-11.03
  - RET-11.README
concepts_recalled:
  - Retrieval failure taxonomy and triage
  - Layered diagnostics and root-cause analysis
  - Targeted optimization and regression validation
---

# Cheatsheet — RET-11 Retrieval Diagnostics & Optimization

> **Mode:** compress · Does **not** own metric/benchmark methodology (RET-10), production observability platforms (PROD), or the integration lab (RET-12)

## Chapter

`RET-11` — Retrieval Diagnostics and Optimization

## Core Definition

- **Symptom → failure mode → contributing factor → root cause:** four different claims; only evidence upgrades one to the next.
- **Taxonomy (by stage):** corpus/processing, indexing, chunking, query, metadata/constraints, candidate generation, ranking, system behavior.
- **Triage:** describe symptom, scope, plausible stages, initial evidence, priority. It does *not* assign root cause.
- **Layered diagnosis:** trace stage by stage with competing hypotheses and focused checks.
- **Confidence labels:** confirmed / strongly supported / unresolved.
- **Optimization:** a targeted change tied to a diagnosed cause, validated against protected behavior.

## Mental Model

```text
Observe → scope (query/segment/doc/filter) → candidate stages
→ evidence per stage → competing hypotheses → focused checks
→ root cause (with confidence) → minimal intervention
→ reuse RET-10 baseline/eval → target + regression + constraints + latency → accept / revise / reject / roll back
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Observation vs diagnosis vs intervention | Collapsing them yields speculative fixes |
| Retrieval failure vs generation failure | Correct evidence retrieved but misused is downstream |
| Correlation vs causation | Several things change in one deploy |
| Observational vs comparative vs controlled checks vs interventions | Only the last changes production |
| Hard acceptance gates vs optimization objectives | Authorization/tenant correctness can't be traded for recall |
| Triage priority vs incident severity | The heuristic must not override escalation |
| RET-11 (why/what next) vs RET-10 (how to measure) | Reuse evaluation assets, don't reinvent |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Increase candidate depth | Rescue cut candidates | Latency/cost; useless if doc never generated |
| Broad pipeline change | Possible big gain | Unattributable effects, regression risk |
| Segment-specific fix | Targeted | Complexity, drift from main path |
| Faster rollout | Speed | Weak rollback/validation |

## Common Failure Modes

- Treating every miss as a ranking problem; raising `top_k` first
- Assuming source-repo existence means index membership
- Treating empty filtered results as an empty corpus
- Aggregate metrics hiding segment/constraint regressions
- Changing several components at once
- Moving acceptance criteria after seeing results
- Declaring "root cause" from timing alone

## Interview Traps

- “Quality dropped after the new embedding model, so it's the model”
- “Relax filters to recover recall”
- “Improved overall metric = accept”
- “High investigation-priority score means high severity”

## High-Value Interview Questions

1. A relevant document is missing from final results — what's your investigation order?
2. Why isn't raising candidate depth a universal fix?
3. When do you reject an optimization that improves the aggregate metric?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Failure taxonomy & triage | [`docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md) | Compressed |
| Layered diagnostics & RCA | [`docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md) | Compressed |
| Optimization & regression validation | [`docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/Readme.md`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/Readme.md) | Boundaries |

## Notes

- Metrics, judgments, baselines, ablations → RET-10. Stage mechanics → RET-02…RET-09. Production monitoring → PROD. Integration lab → RET-12.
