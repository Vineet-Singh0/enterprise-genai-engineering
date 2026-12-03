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
**Risk** is a potential undesirable outcome; **impact** is the consequence if it occurs and its significance (including indirect and unintended effects); **uncertainty** is what is not known or predictable—an input to assessment that must be documented, not a synonym for risk. Likelihood alone does not determine significance; severity, exposure, reversibility, and scale matter too. Trade-off: collapsing these into one score creates false precision. Misconception: “risk is the chance the model is wrong.” Decision: name the undesirable outcome, characterize impact on stakeholders, and state uncertainty explicitly before treating or scoring.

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
Model accuracy is insufficient because enterprise AI risk lives in the whole system—data, prompts, retrieval, human interaction, downstream decisions, dependencies, and deployment context—not in a single metric. A highly accurate model can still cause severe harm if decisions are consequential, errors are unevenly distributed, stakeholders are indirect, or context shifts. Accuracy is one evidence input, not the assessment. Trade-off: accuracy thresholds feel objective but miss consequence and exposure. Misconception: “above threshold means low risk.” Decision: assess use-in-context, affected parties, and failure modes; use accuracy as evidence inside that frame.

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
The capability label is identical; the context is not. Hiring affects people who never use the tool, decisions are consequential and potentially hard to reverse, and reliance may be heavy—so assessment depth, stakeholders, impact dimensions, required oversight, and evidence should be materially higher than for an internal wiki. State assumptions and uncertainty explicitly. Trade-off: reusing one risk rating for “the summarizer” under-protects high-impact uses. Misconception: same model, same risk. Decision: attach risk to use-in-context, scale oversight and assurance to consequence, and reassess if the use expands.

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
A single quantitative risk score aids comparability and simple prioritization, but risks false precision on weak assumptions, hidden uncertainty, loss of context, and gaming. Better practice mixes qualitative and quantitative methods where each is defensible, keeps assumptions visible, and uses classification to drive proportionate attention—without treating the score as the decision. Trade-off: narrative-only assessments resist portfolio comparison; score-only assessments hide what matters. Misconception: “numbers are objective.” Decision: if you score, document inputs and limits; never let the number replace residual-risk ownership or treatment choice.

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
**Oversight** is how the AI system is supervised; **human control** is what authorized humans can actually do—intervene, override, stop, escalate; **assurance** is whether evidence supports justified confidence that requirements and controls are met. A system can have a human reviewer (oversight) with no real override (weak control), and neither equals evidence-backed assurance. Trade-off: adding reviewers without authority or information creates theater. Misconception: they all mean “a human checks the AI.” Decision: design supervision, intervention capability, and evidence separately, then verify each for the use’s consequence.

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
Presence is not oversight. A 98% near-instant approval pattern often signals rubber-stamping, automation bias, over-reliance, insufficient time or information, weak reviewer competence, or no practical override/escalation. Meaningful oversight needs information, competence, authority, time, intervention capability, and escalation—and should be judged by whether review changes outcomes. Trade-off: requiring deep review everywhere destroys throughput; empty HITL creates false comfort. Misconception: “there is a human, so risk is handled.” Decision: instrument whether humans can and do intervene; redesign information and authority before claiming control.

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
Structure assurance as objective → evidence → evaluation → confidence. Define what must be true (objectives tied to risk and requirements), gather relevant evidence (testing, validation, monitoring, traceability, independent review, production signals), evaluate sufficiency and quality, and state a confidence judgment with limits. Match independence and depth to consequence; evidence must be current and relevant to the assessed context. Trade-off: policy approval is not assurance. Misconception: “legal approved the policy.” Decision: bind confidence claims to evidence that maps to the high-impact use, and refresh when material context changes.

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
Balance oversight and efficiency with proportionality: concentrate human review and independent assurance where consequence, autonomy, irreversibility, or uncertainty are high; use lighter oversight elsewhere. Reduce reviewer workload through better information and clearer decision aids—not just more reviewers. “More humans” is not automatically safer; re-tune as evidence accumulates. Trade-off: blanket review burns scarce attention on low-consequence cases while high-autonomy paths stay under-assured. Misconception: “review everything—safety first.” Decision: tier oversight by consequence and reversibility, improve decision aids for reviewers, and escalate intensity only where residual uncertainty still warrants human judgment.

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
**Treatment** is the deliberate response (avoid, reduce, transfer, accept, restrict, pause, retire). **Controls** and mitigations are mechanisms that implement or support treatment. **Residual risk** is what remains after treatment; a control’s existence does not prove effectiveness or zero residual. Acceptance of residual risk is an explicit decision with an owner and reassessment conditions. Trade-off: stacking controls without measuring residual creates false closure. Misconception: “we added a guardrail, so risk is mitigated.” Decision: choose treatment, implement controls, measure residual, and assign who may accept what remains.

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
When residual risk stays higher than expected, treatment is contextual—not a fixed hierarchy: reduce further (stronger controls or oversight), restrict scope or autonomy, transfer part of the exposure where legitimate, pause until evidence improves, retire, or accept explicitly at the appropriate decision level with documented rationale and triggers. Escalate when residual exceeds what the current decision-maker may accept; ignoring it is not acceptance. Trade-off: endless filter-stacking without scope change rarely closes residual. Misconception: “add another filter until acceptable.” Decision: choose a proportionate treatment and escalate authority as needed—who holds that authority is ENT-02.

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
Triggers include model, data, user/population, purpose, autonomy, provider or dependency changes; obligation changes; incidents and failures; and emerging risks. Use materiality screening so only changes that may invalidate assumptions or evidence trigger reassessment; monitoring supplies signals but is not itself reassessment. Record rationale when “no reassessment needed.” Trade-off: calendar-only reassessment misses sudden material shifts; every-commit reassessment creates bottleneck and bypass. Misconception: “reassess annually” or “reassess on every commit.” Decision: define materiality screens and triggers up front, treat monitoring as input to screening, and document when a change does not invalidate prior risk evidence.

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
ENT-03 asks what could go wrong, how significant it is, what oversight and evidence justify confidence, how residual risk is treated, and when to reassess. ENT-02 owns who is accountable and who may approve, accept, or reapprove. ENT-04 supplies security/privacy/access governance as risk context. ENT-09 owns criticality and resilience—risk assessment is not criticality classification: a high-risk model may not be business-critical, and a critical dependency may need resilience controls beyond residual-risk acceptance. Trade-off: one compliance checklist collapses ownership. Misconception: residual risk equals criticality. Decision: defend risk/oversight/assurance here; hand authority to ENT-02, access governance to ENT-04, and criticality/resilience to ENT-09.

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
