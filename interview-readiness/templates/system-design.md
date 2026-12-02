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
estimated_time: 60-90 min
related_labs: []
interview_format: timed  # timed interview pack — learning depth, not overview
research_basis: ""  # required for classic track; optional for genai
---

# SD-XX — <Title>

> **Mode:** design · Learning pack for timed interviews (~60–90 min study / ~45–60 min mock)  
> **Track:** genai | classic  
> **Goal:** teach how to *design this system*, not summarize a chapter  
> **Canonical theory** still lives in `docs/` — this pack owns the *scenario design*  
> **Framework-free first** · Vendor names are optional comparisons, not the architecture

## Learning bar (author checklist)

Packs must be **study-ready**, not outline-only. Target **~2,500–4,500 words**.

Required depth (every pack):

1. **Clarify** — what you ask the interviewer; assumptions you lock
2. **Requirements** — functional + non-functional with *numbers you defend*
3. **Capacity estimation** — QPS, storage, bandwidth (order-of-magnitude, labeled as assumptions)
4. **API sketch** — main endpoints / events (classic) or request/response contracts (genai)
5. **Architecture** — component diagram + trust boundaries + where state lives
6. **Hot path** — step-by-step walkthrough of the critical request
7. **Data model** — key tables/collections/indexes (or genai: corpus/index/ACL)
8. **Deep dives** — 2–3 components that decide the interview (not one-liners)
9. **Failure modes** — detect → first response (table)
10. **Trade-offs** — option / gains / risks / *when*
11. **Scaling path** — what breaks first; levers in order
12. **Interview discussion** — 6–8 prompts + **short answer sketches** (reasoning, not trivia)
13. **Canonical lessons** — links with primary / supporting / reference_only
14. **Non-goals** — what this pack does not own

Track rules:

- **Classic:** omit `Model / LLM Layer` and GenAI-only sections; use classic-native headings.
- **GenAI:** keep retrieval / model / tools / eval sections with real design depth (no `N/A` filler unless truly out of scope — then one line + pointer).

## Problem / Users

<Who is stuck, what outcome they need, and why a system (not a demo) is required.>

## Clarify with the interviewer

- Questions you ask before drawing
- Assumptions you state aloud

## Requirements

### Functional

- ...

### Non-functional

- Latency / availability / durability / consistency / cost / security (with target numbers)

## Capacity estimation

```text
Assumptions → QPS → storage → bandwidth → machine-order sanity check
```

Label every number as an *interview assumption*, not a measured fact.

## API / Interface

- Main write/read (or event) contracts

## Constraints and Assumptions

- Hard constraints
- Soft preferences
- Explicit scale / org assumptions

## Architecture

```text
<component diagram>
```

Responsibilities, trust boundaries, state ownership.

## Hot path

1. Step-by-step for the critical request (e.g. redirect, publish, chat send, RAG answer)

## Data model

- Entities, keys, indexes, TTL / retention

<!-- GenAI: use "Data / Retrieval" instead or in addition -->

## Deep dive — <Component A>

<Enough to defend the design in an interview.>

## Deep dive — <Component B>

...

## Deep dive — <Component C> (optional)

...

## Evaluation / Correctness

- How you know the design works (tests, load, gates)

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| | | |

## Security

- Authn/z, abuse, trust boundaries (depth as required)

## Cost / Latency

- Budgets and who owns them

## Scaling

- What breaks first; capacity levers in priority order

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| | | | |

## Interview Discussion Points

1. **Q:** ...  
   **Sketch:** ...
2. ...

(6–8 prompts. Each has a short reasoning sketch — teach how to answer.)

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| | `docs/...` | primary / supporting / reference_only |

## Notes / Non-goals

- Neighbor problems, deep lesson theory, runnable lab work
- Related packs / labs as pointers only
