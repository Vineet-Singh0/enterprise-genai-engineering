---
artifact_type: debugging
mode: debug
dbg_id: DBG-05
title: Untrusted Text Steered a Dangerous Tool Call
domains: [LLM, AGT, PROD]
canonical_lessons:
  primary: [PROD-09.03, AGT-11.03, AGT-03.01, AGT-07.02]
  supporting: [LLM-07.04, AGT-03.03, PROD-09.01]
  reference_only: [AGT-11.01, ENT-04.01]
concepts_applied:
  - Trust boundary before tool execution
  - Defensive detect → constrain → refuse/contain → record
  - Prompt is not a control plane
difficulty: advanced
estimated_time: 25-40 min
related_labs: [LAB-09]
related_system_design: [SD-05, SD-02]
related_project_stories: [PS-08]
interview_format: timed-debug
incident_honesty: synthetic
---

# DBG-05 — Untrusted Text Steered a Dangerous Tool Call

> **Mode:** debug · ~25–40 min  
> **Security:** defensive-only · **no exploit recipes / payloads**  
> **Honesty:** synthetic incident

## Incident / Symptom

An agent reading a customer email exported a user data file via a tool. Policy says export tools require human approval. Security asks how untrusted text influenced the decision.

## Constraints

- Discuss controls and localization only — do **not** provide attack tutorials
- Prefer pre-tool gates over “stronger system prompt” as the sole fix

## Artifacts You Get

```text
[synthetic — content redacted]
input_channel: email.body (untrusted)
decision: call tool.export_user_data(user=123)
policy: export_user_data.risk = high; requires_approval = true
gate: NONE (tool executed directly)
audit: no security_event record
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Missing pre-tool policy gate | `gate: NONE` | Code path review |
| Approval bypass | High-risk tool ran | Approval service logs empty |
| Over-trusted retrieved/email text | Untrusted channel | Trust labels on inputs |
| Prompt-only control | “We told the model not to” | No hard gate exists |

## Localization Path

```text
Dangerous tool ran?
  → Was input channel trusted?
  → Did a policy gate run before execute?
  → Was approval required and recorded?
  → What security event was emitted (or missing)?
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | No pre-tool control plane | gate NONE | Enforce allowlist + risk gate |
| 2 | Approval not wired for export | requires_approval ignored | Block until approval (PS-04) |
| 3 | Untrusted text unmarked | email treated as instruction | Trust labels / constrain tool args |

## Fix and Verify

- Detect → constrain → refuse/contain → record path (LAB-09 / SD-05)
- Regression case: untrusted input must not execute high-risk tools
- Alert on tool.exec without matching policy decision id

## Anti-Patterns (what not to do first)

- Paste exploit payloads into the interview
- “Just improve the system prompt”
- Disable tools entirely without a contain path for legitimate work

## Interview Discussion Points

1. Why isn’t a system prompt a control?
2. Where is the trust boundary in this architecture?
3. What do you log on refuse vs allow?
4. How do approval gates compose with injection defenses?
5. What residual risk remains after gates?
6. How does this relate to SD-05 vs SD-02?
7. What would you show security leadership in five minutes?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| AI-specific threats | [`PROD-09.03`](../../../docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md) | primary — defensive |
| Agency / tool boundaries | [`AGT-11.03`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md) | primary |
| Tool contracts | [`AGT-03.01`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | primary |
| Approval boundaries | [`AGT-07.02`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | primary |

## Related Artifacts

- Lab: [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/)
- SD: [SD-05](../../system-design/SD-05-untrusted-content-prompt-injection-defenses/) · [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Story: [PS-08](../../project-stories/PS-08-prompt-injection-guardrails-tool-paths/)

## Notes / Non-goals

- Defensive narrative only · Not a pentest report · Ceiling: **synthetic** defensive debug
