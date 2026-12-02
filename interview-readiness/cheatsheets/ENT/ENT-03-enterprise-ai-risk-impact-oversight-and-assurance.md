---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-03.01
  - ENT-03.02
  - ENT-03.03
  - ENT-03.README
concepts_recalled:
  - AI risk and impact assessment
  - Oversight, human control and assurance
  - Risk treatment, residual risk and continuous reassessment
---

# Cheatsheet — ENT-03 Enterprise AI Risk, Impact, Oversight & Assurance

> **Mode:** compress · Does **not** own governance authority (ENT-02), security/privacy controls (ENT-04), data governance (ENT-05), criticality/resilience (ENT-09), or agent safety engineering (AGT-11)

## Chapter

`ENT-03` — Enterprise AI Risk, Impact, Oversight and Assurance

## Core Definitions

- **Risk:** a potential undesirable outcome. **Impact:** the consequence if it occurs and how significant it is. **Uncertainty:** what is unknown—not the same as risk.
- **Oversight:** how the AI is supervised. **Human control:** what authorized humans can actually do (intervene, override, escalate). **Assurance:** evidence supporting *justified confidence*—never certainty.
- **Risk treatment:** deliberate response—avoid, reduce, transfer, accept, restrict, pause, retire. A **control** implements a treatment; it is not the treatment.
- **Residual risk:** what remains after treatment. **Acceptance** is an explicit decision, not inaction.
- **Reassessment:** revisiting assessment, evidence and decisions when assumptions change.

## Mental Model

```text
ASSESS    risk + impact (system, stakeholders, context)
OVERSEE   proportionate oversight + real human control
ASSURE    objective → evidence → evaluation → confidence
TREAT     response → controls → residual risk → accept/restrict/pause
REASSESS  material change, incident, emerging risk → decide again
```

**Proportionality:** depth of assessment, oversight and evidence scales with consequence, autonomy, reversibility, scale and uncertainty.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Risk vs impact vs uncertainty | Outcome ≠ consequence ≠ unknown |
| Model accuracy vs system risk | Risk spans people, process, dependencies, context |
| Human present vs meaningful oversight | Needs information, competence, authority, time, intervention |
| Oversight vs assurance | Supervision ≠ evidence of confidence |
| Treatment vs control | Response ≠ mechanism |
| Monitoring vs reassessment | Signal ≠ re-decision |
| ENT-03 vs ENT-02 | Risk substance ≠ approval authority |
| Risk vs criticality (ENT-09) | What could go wrong (severity/likelihood/uncertainty/consequence) ≠ how essential the capability is to continued operation if unavailable/degraded—**criticality is not simply another risk score** |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Stronger oversight | Catches harm | Reviewer overload, latency |
| More evidence | Higher confidence | Cost, stale-evidence illusion |
| Independent assurance | Credibility | Slower, costlier |
| Quantified scoring | Comparability | False precision on weak assumptions |
| Continue under acceptance | Business value | Residual risk persists—needs owner and trigger |

## Common Failure Modes

- Rubber-stamping, automation bias, over-reliance; override that exists but cannot be used
- Single risk score applied across contexts; low likelihood treated as low risk
- Assessment filed once, never revisited after purpose, population, autonomy or provider change
- Control existence treated as effectiveness; old evidence reused out of context
- Incidents ignored as risk evidence

## Interview Traps

- “Accuracy is our risk assessment.”
- “A human reviews outputs, so we're controlled.”
- “We have a control, so residual risk is zero.”
- Drifting into security, privacy, or generic corporate compliance checklisting
- Reassessing everything after every minor change

## High-Value Interview Questions

1. How do risk, impact and uncertainty differ—give an example?
2. What makes human oversight meaningful rather than nominal?
3. When does residual risk justify restriction, pause or retirement?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Risk and impact assessment | [`docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md`](../../../docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md) | Compressed |
| Oversight / human control / assurance | [`docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md`](../../../docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md) | Compressed |
| Treatment / residual risk / reassessment | [`docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/03-AI-Risk-Treatment-Assurance-and-Continuous-Reassessment.md`](../../../docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/03-AI-Risk-Treatment-Assurance-and-Continuous-Reassessment.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/Readme.md`](../../../docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/Readme.md) | Boundaries |

## Notes

- Governance authority → ENT-02. Security/privacy → ENT-04. Data → ENT-05. Integration/Control Architecture → ENT-06. Providers → ENT-07. Economics → ENT-08. Criticality/resilience → ENT-09. Agent evaluation/safety → AGT-10/11; production signals → PROD.
