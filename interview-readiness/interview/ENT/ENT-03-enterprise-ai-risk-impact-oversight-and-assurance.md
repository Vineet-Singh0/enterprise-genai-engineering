---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-03.01
  - ENT-03.02
  - ENT-03.03
  - ENT-03.README
concepts_tested:
  - AI risk and impact assessment
  - Oversight, human control and assurance
  - Risk treatment, residual risk and continuous reassessment
---

# Interview Set — Enterprise AI Risk, Impact, Oversight & Assurance (ENT-03)

> **Mode:** test · Canonical teaching remains in ENT-03  
> Governance authority (ENT-02), security/privacy (ENT-04), data (ENT-05), criticality (ENT-09) referenced only.

## Source Note

- Adapted/deepened from ENT-03 lesson interview sections and reasoning frameworks.
- Scenarios are hypothetical; no fabricated enterprise metrics.

---

## Q1 — Definition

### Question
Distinguish AI risk, impact and uncertainty in an enterprise assessment.

### Expected Answer
Risk: a potential undesirable outcome. Impact: the consequence if it occurs and its significance (including indirect and unintended effects). Uncertainty: what is not known or predictable—it is an input to assessment that must be documented, not a synonym for risk. Likelihood alone does not determine significance; severity, exposure, reversibility and scale matter too.

### What the Interviewer Is Testing
Core vocabulary and refusal to collapse them into one score.

### Common Weak Answer
“Risk is the chance the model is wrong.”

### Canonical Lesson
- ID: `ENT-03.01`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is model accuracy insufficient as an enterprise AI risk assessment?

### Expected Answer
Risk lives in the whole system: data, prompts, retrieval, human interaction, downstream decisions, dependencies and deployment context. A highly accurate model can still cause severe harm if the decision is consequential, errors are unevenly distributed, stakeholders are indirect, or the context shifts. Accuracy is one evidence input, not the assessment.

### What the Interviewer Is Testing
System-level, context-dependent risk reasoning.

### Common Weak Answer
“If accuracy is above our threshold, risk is low.”

### Canonical Lesson
- ID: `ENT-03.01`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
The same summarization capability is used in an internal wiki and in an AI-assisted hiring workflow. How does the risk assessment differ?

### Expected Answer
The capability is identical; the context is not. Hiring affects people who never use the tool, decisions are consequential and potentially hard to reverse, and reliance may be heavy. Assessment depth, affected stakeholders, impact dimensions, required oversight and evidence should be materially higher. State assumptions and uncertainty explicitly. Risk attaches to use in context, not to the model label.

### What the Interviewer Is Testing
Context-dependent risk and indirect stakeholders.

### Common Weak Answer
“Same model, same risk rating.”

### Canonical Lesson
- ID: `ENT-03.01`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
What are the benefits and risks of using a single quantitative risk score across all AI systems?

### Expected Answer
Benefits: comparability and simple prioritization. Risks: false precision built on weak assumptions, hidden uncertainty, loss of context, and gaming. Better practice: use qualitative and quantitative methods where each is defensible, keep assumptions visible, classify to drive proportionate attention, and avoid treating the score as the decision.

### What the Interviewer Is Testing
Awareness of false precision.

### Common Weak Answer
“Numbers are objective, so scoring is always better.”

### Canonical Lesson
- ID: `ENT-03.01`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/01-AI-Risk-and-Impact-Assessment.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Comparison

### Question
Compare oversight, human control and assurance.

### Expected Answer
Oversight: how the AI system is supervised. Human control: what authorized humans can actually do—intervene, override, stop, escalate. Assurance: whether evidence supports justified confidence that requirements and controls are met. A system can have a human reviewer (oversight) with no real override (weak control), and neither equals evidence-backed assurance.

### What the Interviewer Is Testing
Distinguishing related-but-different concepts.

### Common Weak Answer
“They all mean a human checks the AI.”

### Canonical Lesson
- ID: `ENT-03.02`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
A reviewer approves 98% of AI recommendations within seconds. Why might “human-in-the-loop” still not be meaningful oversight?

### Expected Answer
Presence is not oversight. Likely failures: rubber-stamping, automation bias, over-reliance, insufficient time, missing information or reviewer competence, and no practical way to override or escalate. Meaningful oversight needs information, competence, authority, time, intervention capability and escalation. Evaluate whether review changes outcomes—approval rate alone neither proves nor disproves quality.

### What the Interviewer Is Testing
Depth beyond “add a human.”

### Common Weak Answer
“There is a human, so risk is handled.”

### Canonical Lesson
- ID: `ENT-03.02`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
How would you structure assurance for a high-impact AI capability?

### Expected Answer
Objective → evidence → evaluation → confidence. Define what must be true (objectives tied to risk and requirements), gather relevant evidence (testing, validation, monitoring, traceability, independent review, production signals), evaluate sufficiency and quality, and state a confidence judgment with limits. Match independence and depth to consequence. Evidence must be current and relevant to the assessed context.

### What the Interviewer Is Testing
Evidence-based assurance, not policy statements.

### Common Weak Answer
“Legal approved the policy, so we are assured.”

### Canonical Lesson
- ID: `ENT-03.02`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
How do you balance stronger oversight against operational efficiency?

### Expected Answer
Apply proportionality: concentrate human review and independent assurance where consequence, autonomy, irreversibility or uncertainty are high; use lighter oversight elsewhere. Reduce reviewer workload through better information, not just more reviewers. “More humans” is not automatically safer. Re-tune as evidence accumulates.

### What the Interviewer Is Testing
Proportionate, decision-oriented judgment.

### Common Weak Answer
“Review everything—safety first.”

### Canonical Lesson
- ID: `ENT-03.02`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/02-AI-Oversight-Human-Control-and-Assurance.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Definition

### Question
What is residual risk, and how does it differ from risk treatment and controls?

### Expected Answer
Treatment is the deliberate response (avoid, reduce, transfer, accept, restrict, pause, retire). Controls and mitigations are mechanisms that implement or support treatment. Residual risk is what remains after treatment; a control's existence does not prove effectiveness or zero residual. Acceptance of residual risk is an explicit decision with an owner and reassessment conditions.

### What the Interviewer Is Testing
Treatment vs control vs residual.

### Common Weak Answer
“We added a guardrail, so risk is mitigated.”

### Canonical Lesson
- ID: `ENT-03.03`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/03-AI-Risk-Treatment-Assurance-and-Continuous-Reassessment.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
Residual risk for a customer-facing decision-support system remains higher than expected after treatment. What options does the enterprise have?

### Expected Answer
Treatment is contextual, not a fixed hierarchy: reduce further (stronger controls or oversight), restrict scope or autonomy, transfer part of the exposure where legitimate, pause until evidence improves, retire, or accept explicitly at the appropriate decision level with documented rationale and triggers. Escalate when residual risk exceeds what the current decision-maker may accept. Ignoring it is not acceptance. Who holds that authority is ENT-02.

### What the Interviewer Is Testing
Treatment options and escalation, with ENT-02 boundary.

### Common Weak Answer
“Add another filter until it is acceptable.”

### Canonical Lesson
- ID: `ENT-03.03`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/03-AI-Risk-Treatment-Assurance-and-Continuous-Reassessment.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Engineering Judgment

### Question
What should trigger reassessment, and how do you avoid reassessing after every small change?

### Expected Answer
Triggers: model, data, user/population, purpose, autonomy, provider or dependency changes; obligation changes; incidents and failures; emerging risks. Use materiality screening so only changes that may invalidate assumptions or evidence trigger reassessment; monitoring supplies signals but is not itself reassessment. Record rationale for “no reassessment needed.”

### What the Interviewer Is Testing
Proportional, trigger-based reassessment.

### Common Weak Answer
“Reassess annually” or “reassess on every commit.”

### Canonical Lesson
- ID: `ENT-03.03`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/03-AI-Risk-Treatment-Assurance-and-Continuous-Reassessment.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do you separate ENT-03 from ENT-02, ENT-04, and ENT-09 when defending a high-impact AI deployment?

### Expected Answer
ENT-03: what could go wrong, how significant, what oversight and evidence justify confidence, how residual risk is treated and when to reassess. ENT-02: who is accountable and who has authority to approve, accept or reapprove. ENT-04: security, privacy and access control governance as risk context. **ENT-09** owns **criticality and resilience** (how critical the capability is to the enterprise, dependency/RTO-RPO style resilience decisions)—risk assessment is not the same as criticality classification. A high-risk model may not be business-critical, and a critical dependency may need resilience controls beyond residual-risk acceptance. Reference neighbors; do not deliver a cybersecurity or DR lecture.

### What the Interviewer Is Testing
Boundary discipline including risk ≠ criticality (ENT-03 ↔ ENT-09).

### Common Weak Answer
“Risk, security and governance are all compliance—one checklist covers them.” / Equating residual risk with criticality.

### Canonical Lesson
- ID: `ENT-03.README`
- Path: `docs/07-ENT/ENT-03-Enterprise-AI-Risk-Impact-Oversight-and-Assurance/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
