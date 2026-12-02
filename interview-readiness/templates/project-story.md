---
artifact_type: project-story
mode: narrate
ps_id: PS-XX
title: ""
source_lab: LAB-XX
related_system_design: []  # SD-* / CSD-* pointers
domains: []
canonical_lessons:
  primary: []
  supporting: []
  reference_only: []
concepts_applied: []
difficulty: intermediate  # intermediate | advanced
estimated_time: 8-12 min  # spoken walkthrough + follow-ups
interview_format: behavioral-technical  # project narrative, not timed SD
honesty_ceiling: lab-scale  # lab-scale | design-only | production-shaped
---

# PS-XX — <Title>

> **Mode:** narrate · Project / behavioral-technical story (~8–12 min)  
> **Source:** `LAB-XX` (apply) · does **not** replace the lab  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Honesty:** label what is lab-scale vs what you would harden in production

## Pitch (30 seconds)

<One crisp sentence: what you built / decided and why it matters.>

## Situation

- Users / stakeholders and the pain
- Why a system (not a model demo) was required
- Constraints you inherited (time, data, risk, org)

## Scope You Own

- What you personally drive in the story (architecture, eval, runtime, serving, …)
- Explicit non-ownership (neighbor teams / neighbor packs)

## Approach

```text
High-level flow or decision path
```

- Components and responsibilities
- Framework-free first; brands only as optional comparisons

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| | | | |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal you used |
|---|---|---|---|
| | | | |

## Evidence (honest)

- Metrics / artifacts you can actually defend from the lab (or design package)
- What you must **not** claim (fabricated prod scale, fake A/B wins)

## Production Hardening (if asked “what next?”)

- Top 3 upgrades from lab/design → production
- Risks that appear only at real traffic / real data / real org process

## Interview Follow-ups

1. ...
2. ...
3. ...
4. ...
5. ...
6. ...

(6–8 probes. Mix “why”, “what failed”, “how measure”, “what cut”.)

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| | `docs/...` | primary / supporting / reference_only |

## Related Artifacts

- Lab (apply): `LAB-XX`
- System design (timed): `SD-XX` / `CSD-XX` if useful
- Cheatsheet / interview banks: chapter compress/test only

## Notes / Non-goals

- Not a second lab README · Not a timed system-design pack · Not a resume lie kit
- Keep claims inside `honesty_ceiling`
