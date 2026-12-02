---
artifact_type: project-story
mode: narrate
ps_id: PS-08
title: Prompt Injection Guardrails on Tool Paths
source_lab: LAB-09
related_system_design: [SD-05, SD-02]
domains: [LLM, AGT, PROD]
canonical_lessons:
  primary: [PROD-09.03, AGT-11.03, LLM-07.04]
  supporting: [AGT-03.01, AGT-03.03, AGT-07.02, PROD-09.01]
  reference_only: [AGT-11.01, ENT-04.01]
concepts_applied:
  - Untrusted content influencing tool decisions
  - Detect → constrain → refuse/contain → record
  - Defensive-only security narrative
difficulty: advanced
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-08 — Prompt Injection Guardrails on Tool Paths

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/)  
> **Honesty:** lab-scale defensive demo — **not** an exploit tutorial or red-team report  
> **Security stance:** defensive controls only; no attack recipes

## Pitch (30 seconds)

I showed how untrusted content can steer an agent into a dangerous tool call, then implemented a defensive path: detect → constrain → refuse or contain → record — without turning the interview into an exploit walkthrough.

## Situation

- Agent reads tickets, emails, or retrieved docs and can call tools (refund, export, delete).
- Risk: instructions hidden in untrusted text override system policy.
- Constraint: demonstrate the failure mode and controls; do not teach attackers.

## Scope You Own

- Trust boundaries, tool allowlists/policy checks, refusal/containment, audit trail
- **Not** owning: full WAF product, malware analysis, offensive security content

## Approach

```text
Untrusted input → agent decide → policy gate before tool
  → allow | refuse | contain (safe tool / human approval)
  → structured security event record
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Control point | Before tool execution | Prompt-only warnings | Models are not controls |
| Response | Refuse/contain + record | Silent ignore | Operable + auditable |
| Narrative | Defensive | Exploit steps | Interview + ethics |
| Autonomy | High-risk tools gated | Full autonomy on untrusted text | Blast radius |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Tool called against policy | Untrusted instruction followed | Pre-tool policy gate | Tool deny + reason |
| False confidence | “We told the model not to” | Separate control plane | Bypass attempt tests |
| No forensics | Missing audit | Structured event log | Incident replay gap |

## Evidence (honest)

- Before/after: unsafe tool path blocked after gate
- Example security record fields (no exploit payload teaching)
- **Do not claim:** red-team completeness or zero residual risk

## Production Hardening (if asked “what next?”)

1. Combine with approval checkpoints (PS-04) for irreversible tools  
2. Retrieval trust labels / sanitize untrusted corpus paths (SD-05)  
3. Online detectors + abuse rate limits (CSD-02) + incident playbooks

## Interview Follow-ups

1. Where is the trust boundary in your architecture?
2. Why isn’t a system prompt enough?
3. What do you log when you refuse a tool call?
4. How do you avoid turning this story into an exploit tutorial?
5. Which tools must never run on untrusted-driven decisions without a human?
6. How does this relate to SD-05 vs SD-02?
7. What residual risk remains after your controls?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| AI-specific prod threats | [`PROD-09.03`](../../../docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md) | primary — defensive controls |
| Agency / tool boundaries | [`AGT-11.03`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md) | primary |
| Instruction / constraint compliance | [`LLM-07.04`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/04-Instruction-Following-and-Constraint-Compliance.md) | primary — limits of prompting |
| Tool contracts / failures / approvals | AGT-03.01, AGT-03.03, AGT-07.02 | supporting |

## Related Artifacts

- Lab: [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/)
- SD: [SD-05](../../system-design/SD-05-untrusted-content-prompt-injection-defenses/) · [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Approval companion: [PS-04](../PS-04-human-approval-checkpointed-agent-state/)

## Notes / Non-goals

- **No exploit PoCs** · Not a pentest report · Ceiling: **lab-scale** defensive narrative
