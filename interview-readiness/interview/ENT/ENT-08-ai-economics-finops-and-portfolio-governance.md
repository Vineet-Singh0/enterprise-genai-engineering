---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-08.01
  - ENT-08.02
  - ENT-08.03
  - ENT-08.README
concepts_tested:
  - AI cost models, FinOps and unit economics
  - Portfolio intake, prioritization, funding and value
  - Portfolio governance, optimization and sunset decisions
---

# Interview Set — AI Economics, FinOps & Portfolio Governance (ENT-08)

> **Mode:** test · Canonical teaching remains in ENT-08  
> Governance (ENT-02), providers (ENT-07), resilience (ENT-09), PROD cost-performance engineering referenced only.

## Source Note

- Adapted/deepened from ENT-08 lesson themes: economics → investment decisions → portfolio evolution.
- Scenarios are hypothetical; no fabricated cost, ROI or pricing figures.

---

## Q1 — Definition

### Question
Distinguish cost, price and value for an enterprise AI capability.

### Expected Answer
Price is what a provider or supplier charges. Cost is the enterprise's full economic consumption, including direct and shared costs (platform, data, people, governance, operations). Value is the useful outcome produced. Lower cost is not better economics if value falls; price is only one input to cost.

### What the Interviewer Is Testing
Economic vocabulary.

### Common Weak Answer
“Cost is the API bill.”

### Canonical Lesson
- ID: `ENT-08.01`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
What is the difference between cost allocation and cost attribution, and why does it matter for shared AI platforms?

### Expected Answer
Allocation assigns shared cost (for example platform or gateway cost) to consumers by a defined rule. Attribution associates cost with a workload, capability, consumer or outcome. Without both, shared costs hide or distort the true economics of individual capabilities, undermining accountability and investment decisions. The rule used must be explicit and defensible.

### What the Interviewer Is Testing
FinOps fundamentals for shared platforms.

### Common Weak Answer
“They're the same—just split the bill.”

### Canonical Lesson
- ID: `ENT-08.01`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why is unit cost not the same as unit economics?

### Expected Answer
Unit cost is cost per unit of activity (for example per request). Unit economics relates cost to success and outcome: cost per successful task, per operational outcome, ultimately to business value. A cheap call that fails or yields no useful outcome has poor unit economics. Measurement runs activity → successful task → operational outcome → business outcome → economic value, and each step is distinct.

### What the Interviewer Is Testing
Outcome-linked economics.

### Common Weak Answer
“Cost per token is our unit economics.”

### Canonical Lesson
- ID: `ENT-08.01`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
How is economic optimization different from technical optimization, and when do they conflict?

### Expected Answer
Economic optimization improves the economic efficiency of a workload or capability against its outcome; technical optimization improves implementation characteristics (latency, throughput, resource use) and belongs to PROD. A technical gain may not be economically meaningful, and an economic win (cheaper path) may degrade quality or value. Evaluate against cost-to-outcome, not isolated technical metrics.

### What the Interviewer Is Testing
Separating ENT-08 from PROD tuning.

### Common Weak Answer
“Optimization means making inference faster.”

### Canonical Lesson
- ID: `ENT-08.01`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
In AI portfolio intake, distinguish an AI opportunity, initiative, capability, and system/solution—and why must funding decisions state the level?

### Expected Answer
An opportunity is a proposed problem/value hypothesis entering intake; an initiative is the investment effort to pursue it; a capability is the enduring enterprise function being created or improved; a system/solution is the concrete implementation that delivers it. Funding, prioritization, and later scale/reduce decisions differ by level—for example, funding an experiment is not the same as funding scale of a system, and retiring a system may still preserve the capability. Name the level before committing investment capacity.

### What the Interviewer Is Testing
Intake terminology and decision-level discipline for funding.

### Common Weak Answer
“They're all just projects to fund or kill.”

### Canonical Lesson
- ID: `ENT-08.02`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/02-AI-Portfolio-Intake-Prioritization-Funding-and-Value.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — How

### Question
How would you evaluate and prioritize AI initiatives competing for limited investment capacity?

### Expected Answer
Use decision dimensions rather than a universal score: strategic alignment, expected value (a hypothesis), economic feasibility, evidence strength, technical feasibility, capability reuse, dependencies, organizational capacity and risk inputs. Compare opportunities against capacity and sequence them; balance the portfolio. Make the value hypothesis explicit so it can later be tested against realized value.

### What the Interviewer Is Testing
Evidence-based prioritization.

### Common Weak Answer
“Rank by projected ROI.”

### Canonical Lesson
- ID: `ENT-08.02`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/02-AI-Portfolio-Intake-Prioritization-Funding-and-Value.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A pilot shows promising demos but weak adoption evidence. Leadership wants to scale. What do you advise?

### Expected Answer
Funding progresses uncertainty → experiment → evidence → pilot → evidence → scale. Demos are weak evidence of value. Define what evidence would justify scaling (adoption, outcome, economics, risk inputs), consider a bounded extension or redesign, and keep stop/reduce as options. Scaling without evidence converts uncertainty into committed cost. Risk or governance gates sit with ENT-03/ENT-02.

### What the Interviewer Is Testing
Experiment-versus-scale judgment.

### Common Weak Answer
“Scale now—the business is excited.”

### Canonical Lesson
- ID: `ENT-08.02`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/02-AI-Portfolio-Intake-Prioritization-Funding-and-Value.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Comparison

### Question
Compare expected value and realized value in the AI portfolio lifecycle.

### Expected Answer
Expected value is the hypothesis that justifies investment; realized value is observed evidence after deployment. Lesson-level flow: expected value informs the investment decision; realized value informs later portfolio review (continue, scale, reduce, consolidate, sunset). Treating the original business case as proof of value is a failure; so is dismissing value that is real but hard to monetize directly.

### What the Interviewer Is Testing
Value-realization discipline.

### Common Weak Answer
“The business case already proved the value.”

### Canonical Lesson
- ID: `ENT-08.03`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — Engineering Judgment

### Question
Three business units run overlapping AI assistants. Should you consolidate?

### Expected Answer
Overlap does not automatically mean consolidation. Assess realized value, adoption, domain-specific needs, reuse potential, migration cost and risk, dependencies, and what the portfolio loses (domain fit, autonomy). Options include consolidate, keep distinct with shared services, reduce one, or reposition. Architecture of sharing is ENT-06; provider implications are ENT-07.

### What the Interviewer Is Testing
Evidence-based consolidation.

### Common Weak Answer
“Duplicates are waste—merge them.”

### Canonical Lesson
- ID: `ENT-08.03`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
A capability was sunset because it was old and costly, then a dependent process degraded. What portfolio-governance failure occurred?

### Expected Answer
Age and cost were treated as sufficient sunset evidence. Missing considerations: realized value, dependencies, downstream consumers, replacement or transition path, and criticality implications (ENT-09). Sunset needs evidence and an explicit decision, not budget pressure. Consider reduce, consolidate or reposition before retirement, and plan consumer transition.

### What the Interviewer Is Testing
Sunset decisions and dependency awareness.

### Common Weak Answer
“Retire anything that costs more than it earns this year.”

### Canonical Lesson
- ID: `ENT-08.03`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Trade-off

### Question
How do you distinguish economic optimization from portfolio optimization when a capability looks expensive?

### Expected Answer
Economic optimization asks how this capability can become economically efficient. Portfolio optimization asks whether it is the right use of investment capacity given other capabilities. An expensive capability may justify its cost through strategic value, while a cheap one may not deserve scale. Run the first to improve economics; run the second to decide continue, scale, reduce, consolidate or sunset.

### What the Interviewer Is Testing
Decision scope separation.

### Common Weak Answer
“If it's expensive, cut cost.”

### Canonical Lesson
- ID: `ENT-08.03`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do you keep ENT-08 distinct from ENT-02, ENT-07 and PROD, and from generic corporate finance?

### Expected Answer
ENT-08: how economic evidence and portfolio reasoning drive fund/scale/continue/consolidate/sunset decisions. ENT-02: authority and decision rights over those decisions. ENT-07: provider/model strategy (price is an input). PROD: technical cost-performance engineering and operations. Avoid generic budgeting, accounting or project-management framing; stay on AI-specific cost drivers, unit economics and value realization.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“It's cloud budgeting plus project prioritization.”

### Canonical Lesson
- ID: `ENT-08.README`
- Path: `docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
