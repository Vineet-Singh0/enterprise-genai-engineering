---
artifact_type: system-design
mode: design
sd_id: SD-XX  # or CSD-XX for classic track
track: genai  # genai | classic
title: ""
domains: []
canonical_lessons:
  primary: []
  supporting: []
  reference_only: []
concepts_applied: []
difficulty: intermediate  # intermediate | advanced
estimated_time: 45-60 min
related_labs: []
interview_format: timed  # timed interview pack
research_basis: ""  # required for classic track; optional for genai
---

# SD-XX — <Title>

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Track:** genai | classic  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Framework-free first** · Vendor/framework names are optional comparisons, not the architecture

## Problem / Users

<Who is stuck, what outcome they need, and why a system (not a model demo) is required.>

## Requirements

### Functional

- ...

### Non-functional

- Latency / availability / quality / cost / security / privacy (pick what is hard)

## Constraints and Assumptions

- Hard constraints (must not violate)
- Soft preferences
- Explicit assumptions (data volume, traffic, org maturity, budget)

## Architecture

```text
Client → API → Orchestration → Retrieval / Tools → Model → Eval / Telemetry
```

Describe responsibilities, trust boundaries, and where state lives. Prefer a composition of clear components over a framework brand.

## Data / Retrieval

- Corpus, indexing, freshness, access control (omit section body if N/A; keep heading or mark N/A)

## Model / LLM Layer

- Selection, prompts/context, structured outputs, tool-call *requests*, fallbacks

## Tools / Orchestration

- Runtime loop, tool contracts, approvals, durability (omit or mark N/A if not agentic)

## Evaluation

- Offline metrics / judgment sets
- Online signals / gates
- What must be true before calling the design “good enough”

## Failure Modes

- Likely failures, how you detect them, and first response

## Security

- Trust boundaries, untrusted content, authn/z, secrets, audit (depth as required by scenario)

## Cost / Latency

- Unit economics drivers and latency budget ownership

## Scaling

- What breaks first under load; capacity levers

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| | | | |

## Interview Discussion Points

1. ...
2. ...
3. ...
4. ...
5. ...

(5–8 prompts. Reasoning over recall. Not a second 12-question interview bank.)

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| | `docs/...` | primary / supporting / reference_only |

## Notes / Non-goals

- What this pack does **not** own (neighbor domains, deep lesson teaching, runnable lab work)
- Related labs (apply) and cheatsheets (compress) as pointers only
