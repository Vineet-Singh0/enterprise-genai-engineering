---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-02.01
  - ENT-02.02
  - ENT-02.03
  - ENT-02.README
concepts_tested:
  - AI governance accountability and decision rights
  - Governance operating models and control mechanisms
  - Lifecycle governance and material change control
---

# Interview Set — Enterprise AI Governance, Accountability & Lifecycle Control (ENT-02)

> **Mode:** test · Canonical teaching remains in ENT-02  
> Architecture (ENT-01), risk (ENT-03), security/data (ENT-04/05) referenced only.

## Source Note

- Adapted/deepened from ENT-02 interview and accountability themes.
- Scenarios kept hypothetical; no fabricated enterprise metrics.

---

## Q1 — Definition

### Question
Distinguish accountability, responsibility, and decision rights in enterprise AI governance.

### Expected Answer
**Accountability** is who answers for the outcome or obligation; **responsibility** is who performs the work; a **decision right** is who has authority to make a specific decision. These may sit with different parties—platform teams often execute while a business owner remains accountable, and a governance forum may hold approval rights neither implements. Never infer accountability merely from who writes code or calls the model. Trade-off: collapsing the three into one “owner” looks simple but hides escalation and evidence gaps. Misconception: treating them as interchangeable labels. Decision: map each obligation to accountable party, responsible performers, and explicit decision rights before the system ships.

### What the Interviewer Is Testing
Core governance vocabulary.

### Common Weak Answer
Treating the three as the same “owner.”

### Canonical Lesson
- ID: `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do enterprise AI systems require explicit accountability and decision rights rather than informal collaboration?

### Expected Answer
Enterprise AI involves many contributors—business, platform, data, security, legal, and providers—so informal collaboration produces involvement without decision clarity: an accountability gap. When models, data, autonomy, or purpose change, nobody knows who may approve, who must stop the system, or who answers for harm. Explicit accountability and decision rights close that gap. Trade-off: over-formalization slows routine work; under-specification enables unsafe bypass. Misconception: “agile teams don’t need RACI for AI.” Decision: name who decides, who answers, and how escalations work *before* multi-party delivery pressure arrives—especially where providers and domains share the path to production.

### What the Interviewer Is Testing
Motivation for explicit governance.

### Common Weak Answer
“Agile teams don’t need RACI for AI.”

### Canonical Lesson
- ID: `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How does governance become operational rather than remaining assigned responsibility or policy text?

### Expected Answer
Governance becomes operational through a **governance operating model** plus concrete mechanisms: decision forums, approvals, escalations, exception paths, control ownership, evidence and traceability, lifecycle checkpoints, and monitoring of ongoing obligations. Policy text or a named accountable executive without these mechanisms is assignment theater, not control. Trade-off: heavyweight forums for every change create bypass incentives; missing exception and evidence paths create silent noncompliance. Misconception: “we published an AI policy.” Decision: design mechanisms proportional to materiality so routine work moves under delegated authority while material decisions remain controlled and auditable.

### What the Interviewer Is Testing
Policy vs mechanisms.

### Common Weak Answer
“We published an AI policy.”

### Canonical Lesson
- ID: `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
When might centralized AI governance be appropriate, and what failure mode appears if it is over-applied?

### Expected Answer
Centralized AI governance fits when consistency, scarce expertise, and high-stakes escalations dominate—one forum can apply common criteria and hold rare skills. Over-application creates bottlenecks and bypass incentives as domains optimize for speed. Federated or hybrid models fit when domains need local speed with shared mechanisms and clear control ownership at each seam. Trade-off: central control versus delivery throughput and legitimate local context. Misconception: “central governance is always safer.” Decision: centralize what must be consistent (high-impact approvals, shared obligations); delegate routine decisions with escalation paths; keep ownership of each control explicit.

### What the Interviewer Is Testing
Governance operating-model conditions.

### Common Weak Answer
“Central governance is always safer.”

### Canonical Lesson
- ID: `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
A business unit wants to bypass a central AI governance mechanism to ship faster. What governance questions must be resolved?

### Expected Answer
Resolve authority and control first: which decision rights the central mechanism holds; whether a documented exception path exists; who may grant exceptions; what evidence and conditions attach; how escalation works if unresolved; and how accountability remains assigned if a bypass is attempted. Speed alone is not authority. Trade-off: rigid refusal without exceptions breeds shadow paths; informal “just ship” abandons governance. Misconception: govern later after launch. Decision: either grant a conditioned exception with time-bound obligations and named accountable parties, or refuse with a clear path to compliance. Architecture fitness is ENT-01; here the issue is decision rights and control—not redesigning the platform.

### What the Interviewer Is Testing
Bypass/exception reasoning.

### Common Weak Answer
“Let them ship; govern later.”

### Canonical Lesson
- ID: `ENT-02.01` / `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q6 — Definition

### Question
What is a material change in an enterprise AI context?

### Expected Answer
A **material change** can meaningfully alter the system’s risk, impact, behavior, authority, data exposure, operational characteristics, or governance obligations relative to prior approvals. Materiality is contextual: not every edit is material, and material changes are not limited to model weight updates—purpose, users, autonomy, data sources, providers, and human-control assumptions can all qualify. Trade-off: classifying everything as material creates bottleneck; classifying too little allows governance drift. Misconception: “any code commit” or “only weight updates.” Decision: define materiality criteria and screening up front so teams know when reassessment or reapproval is required versus routine change under existing conditions.

### What the Interviewer Is Testing
Materiality definition.

### Common Weak Answer
“Any code commit to the AI service.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why is AI governance a lifecycle concern rather than a one-time launch approval?

### Expected Answer
Initial approval rests on scope, intended use, evidence, assumptions, and conditions that change over time—models drift, data shifts, providers update, autonomy expands, users change. Material changes can invalidate those assumptions, so governance must include continuing review, reassessment, and sometimes reapproval, with traceability of what was decided when and under which conditions. Trade-off: continuous heavyweight review stalls delivery; one-time launch approval ages into fiction. Misconception: “once legal signed off, we’re done.” Decision: bind approvals to stated assumptions and materiality triggers so lifecycle control remains proportional and auditable after launch.

### What the Interviewer Is Testing
Lifecycle continuity.

### Common Weak Answer
“Once legal signed off, we’re done.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
An AI system changes from internal productivity assistance to customer-facing decision support. Why might that be a material lifecycle change even if the model checkpoint is unchanged?

### Expected Answer
Even with an unchanged model checkpoint, shifting from internal productivity assistance to customer-facing decision support changes purpose, users, authority, and impact profile. Governance assumptions about human involvement, accountability, approvals, acceptable use, and evidence may no longer hold—triggering reassessment and possibly reapproval. Model identity is only one materiality axis. Trade-off: treating “same weights” as “same governance” misses consequence shifts. Misconception: same model implies no governance action. Decision: reassess against the new use context first; then decide proportional response (conditions, controls, reapproval) based on who is affected and what authority the system now holds.

### What the Interviewer Is Testing
Non-model materiality.

### Common Weak Answer
“Same model ⇒ no governance action.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
A model provider changes materially. Who decides whether the enterprise must reassess the AI capability, and what should that decision consider?

### Expected Answer
The parties with relevant decision rights for provider/dependency and governed-system changes decide whether reassessment is required—typically a designated governance authority plus accountable business/system owners; the exact mapping is enterprise-specific but must be explicit. Assess materiality beyond API sameness: behavior, data handling, contracts, geography, subprocessors, and obligations. Trade-off: engineering-led swaps for latency can silently invalidate approvals. Misconception: “swap providers if latency improves.” Decision: classify the provider change, reassess under existing rights, and only then choose mitigation or reapproval. Provider strategy substance belongs in ENT-07; keep ENT-02 on governance response and authority.

### What the Interviewer Is Testing
Provider change as governance event.

### Common Weak Answer
“Engineering can swap providers if latency improves.”

### Canonical Lesson
- ID: `ENT-02.03` / `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q10 — Comparison

### Question
What is the difference between reassessment and reapproval after a change?

### Expected Answer
**Reassessment** evaluates whether a change affects existing governance decisions, assumptions, or conditions and what response is required. **Reapproval** is a formal approval outcome when the affected authority must approve the changed state. Not every reassessment requires full reapproval—responses should be proportional (updated conditions, tighter monitoring, restricted scope, or no further action with rationale). Trade-off: equating every review with a re-sign ceremony creates bottleneck; skipping reassessment creates drift. Misconception: reassessment = reapproval. Decision: screen for materiality, reassess when assumptions may break, and escalate to reapproval only when decision rights require it.

### What the Interviewer Is Testing
Proportional governance response.

### Common Weak Answer
Equating every review with a full re-sign ceremony.

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q11 — Failure Analysis

### Question
What is governance drift, and how do lifecycle controls reduce it?

### Expected Answer
**Governance drift** is divergence of the live system from the assumptions, conditions, and decisions under which it was governed—purpose creep, provider swaps, expanded autonomy, or expired evidence while the original approval still “exists.” Lifecycle checkpoints, material-change classification, evidence/traceability, and reassessment reduce silent divergence. Trade-off: continuous heavy monitoring costs effort; no lifecycle controls leave approvals aging into fiction. Misconception: drift only means model accuracy dropped. Decision: bind approvals to stated assumptions, detect material deltas, and reassess before the governed system and the governed decision become unrelated.

### What the Interviewer Is Testing
Drift concept.

### Common Weak Answer
“Drift means model accuracy dropped.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q12 — Engineering Judgment

### Question
How would you keep AI governance from becoming a delivery bottleneck while still preventing unsafe bypasses?

### Expected Answer
Keep throughput without unsafe bypass by designing mechanisms: proportional change classification, delegated authority for routine changes, clear escalation for uncertain or material cases, evidence that is usable by reviewers, and deeper review only when materiality warrants. Bottleneck avoidance is mechanism design—not abandoning decision rights. Trade-off: removing approvals “to move fast” recreates accountability gaps; over-centralizing every change breeds shadow paths. Misconception: speed requires skipping governance. Decision: define what is routine versus material, who may decide at each tier, and what evidence closes the loop so delivery moves under control rather than around it.

### What the Interviewer Is Testing
Throughput vs control balance.

### Common Weak Answer
Removing approvals to “move fast.”

### Canonical Lesson
- ID: `ENT-02.02` / `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q13 — Architecture / Boundary

### Question
How should an interview answer separate ENT-02 governance from ENT-03 risk/assurance and ENT-01 architecture when discussing a high-impact AI system?

### Expected Answer
Separate chapters by question: **ENT-01** — what capability and structure should exist and how work is operated; **ENT-02** — who is accountable, who decides/approves, how control mechanisms and lifecycle reassessment work; **ENT-03** — risk/impact analysis, oversight quality, and assurance evidence substance. Reference neighbors; do not deliver a risk-methodology or capability-architecture lecture inside ENT-02. Trade-off: one undifferentiated “governance” essay looks comprehensive but fails ownership tests. Misconception: architecture, risk frameworks, and approvals are the same topic. Decision: answer who decides and how control persists here; point to ENT-01 for structure and ENT-03 for risk/assurance depth.

### What the Interviewer Is Testing
Multi-chapter boundary discipline.

### Common Weak Answer
Merging architecture, risk frameworks, and approvals into one undifferentiated “governance” essay.

### Canonical Lesson
- ID: `ENT-02.README`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
