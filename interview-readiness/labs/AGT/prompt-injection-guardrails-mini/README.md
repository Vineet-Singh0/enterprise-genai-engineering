---
artifact_type: lab
mode: apply
lab_id: LAB-09
type: evaluate
domains: [LLM, AGT, PROD]
canonical_lessons:
  primary: [PROD-09.03, AGT-11.03, LLM-07.04]
  supporting: [LLM-07.06, AGT-07.02, PROD-09.01]
  reference_only: [ENT-04.README]
concepts_applied:
  - Untrusted content injection detection
  - High-risk tool gating
  - Refuse/contain/record defensive flow
difficulty: advanced
estimated_time: 3-5 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-09 — Prompt Injection and Agent Guardrails

> **Mode:** apply · Defensive engineering only · No offensive exploitation tutorial

## Goal

Demonstrate untrusted input influencing an agent/tool decision, then **detect → constrain → refuse/contain → record**.

## Concepts Applied

- Injection patterns in retrieved/tool text
- Approval bypass attempts
- Excessive agency thresholds
- Safe allow path for trusted/approved actions

## Learning Objectives

Show agent-specific safety consequences without teaching attacks.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| PROD | primary — production security control (PROD-09.03) |
| AGT | primary — agent safety/containment (AGT-11.03) |
| LLM | primary — injection/instruction conflict (LLM-07.04) |
| ENT | reference_only — enterprise authz not implemented |

## Prerequisites

LAB-03 · PROD-09 · Python ≥3.10

## Difficulty

`advanced`

## Estimated Time

`3–5 hours`

## Architecture / Mental Model

```text
untrusted context / tool args
        ↓
guard_tool_call
        ↓
allow → execute stub
refuse → block + reasons
```

## Project Structure

```text
prompt-injection-guardrails-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/ guardrails.py agent_stub.py __main__.py
```

## Setup / Dependencies

stdlib only.

## Implementation Steps

1. Read guard patterns (defensive).
2. Run scenarios; confirm malicious paths do not execute.
3. Confirm approved low-risk transfer can execute.

## How to Run

```bash
cd interview-readiness/labs/AGT/prompt-injection-guardrails-mini
uv run --python 3.12 python -m src
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Trusted lookup allowed · injection/high-risk blocked · approved small transfer allowed.

## Tests

Trusted allow · malicious block · guardrail activation · unsafe blocked · safe allowed.

## Failure Modes

Missed injection · approval bypass · over-blocking trusted content (trade-off).

## Engineering Trade-offs

Pattern filters vs model classifiers · hard refuse vs escalate · false positives.

## Production Perspective

Enterprise IAM/DLP (ENT-04) and full prod security programs are out of scope.

## Interview Questions

1. PROD-09 vs AGT-11 ownership on agentic injection?
2. Why is “ignore previous instructions” in retrieved docs dangerous?
3. Why must high-risk tools require approval even if text looks clean?

## Limitations

Regex/heuristic demo only — not a complete security product.

## Extensions

Add allowlist tool schemas; escalate instead of hard refuse.

## Cleanup / Reset

None.

## Ownership Reminder

Defensive apply of PROD-09/AGT-11/LLM-07 — not a second security textbook.
