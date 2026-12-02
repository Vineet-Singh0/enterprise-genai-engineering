---
artifact_type: debugging
mode: debug
dbg_id: DBG-XX
title: ""
domains: []
canonical_lessons:
  primary: []
  supporting: []
  reference_only: []
concepts_applied: []
difficulty: intermediate  # intermediate | advanced
estimated_time: 25-40 min
related_labs: []
related_system_design: []
related_project_stories: []
interview_format: timed-debug  # symptom → localize → fix/verify
incident_honesty: synthetic  # synthetic | lab-derived | design-only
---

# DBG-XX — <Title>

> **Mode:** debug · Timed failure-localization interview (~25–40 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Not a lab** · Not timed system-design · Not a project narrative  
> **Honesty:** synthetic / lab-derived incident — no fabricated production war stories

## Incident / Symptom

<What the user, oncall, or interviewer reports. Keep concrete.>

## Constraints

- Time box and what is in/out of scope
- Hard rules (e.g. do not restart prod blindly; defensive-only for security packs)

## Artifacts You Get

```text
Synthetic traces / metrics / configs the candidate may use
(Keep short; label as synthetic.)
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| | | |

## Localization Path

```text
Symptom → stage boundaries → evidence → root cause class → fix → verify
```

Ordered questions / checks you should run (not a script dump).

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | | | |

## Fix and Verify

- Minimal safe change
- What metric / trace proves the fix
- What you watch for regressions

## Anti-Patterns (what not to do first)

- ...

## Interview Discussion Points

1. ...
2. ...
3. ...
4. ...
5. ...
6. ...

(6–8 probes. Force localization judgment over trivia.)

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| | `docs/...` | primary / supporting / reference_only |

## Related Artifacts

- Lab (apply): …
- System design (design): …
- Project story (narrate): …

## Notes / Non-goals

- Not a second chapter interview bank · Not an exploit tutorial · Not a full runbook product
- Keep claims inside `incident_honesty`
