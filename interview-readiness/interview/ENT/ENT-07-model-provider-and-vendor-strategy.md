---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-07.01
  - ENT-07.02
  - ENT-07.03
  - ENT-07.README
concepts_tested:
  - Enterprise model and provider selection strategy
  - Provider diversification, portability and vendor lock-in
  - AI vendor risk, procurement and exit strategy
---

# Interview Set — Model, Provider & Vendor Strategy (ENT-07)

> **Mode:** test · Canonical teaching remains in ENT-07  
> Routing (ENT-06), economics (ENT-08), resilience requirements (ENT-09) referenced only.

## Source Note

- Adapted/deepened from ENT-07 lesson themes and the choose → manage → exit progression.
- Scenarios are hypothetical; no named vendors, prices or fabricated metrics.

---

## Q1 — Definition

### Question
What is the difference between a model decision and a provider decision?

### Expected Answer
A model decision asks what AI capability is suitable for the requirement. A provider decision asks who should supply it and under what conditions (service, data handling, geography, support, contract). One provider may offer several models, and one model may be available from several providers, so dependency on each differs and must be assessed separately.

### What the Interviewer Is Testing
Separating model and provider dependency.

### Common Weak Answer
“Pick the best model; the vendor comes with it.”

### Canonical Lesson
- ID: `ENT-07.01`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/01-Enterprise-Model-and-Provider-Selection-Strategy.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is benchmark performance not enough to select a model or provider for an enterprise?

### Expected Answer
Benchmarks measure generic capability, not enterprise suitability. Selection must also weigh technical fit (latency, integration), enterprise requirements (governance, data handling, geography, support) and strategic fit (evolution, dependency, exit). Task-specific evaluation on the enterprise's own use is stronger evidence than public rankings, and the architectural consequences of the choice matter.

### What the Interviewer Is Testing
Multi-dimensional suitability.

### Common Weak Answer
“Choose whoever tops the leaderboard.”

### Canonical Lesson
- ID: `ENT-07.01`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/01-Enterprise-Model-and-Provider-Selection-Strategy.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
Walk through how you would run an enterprise model/provider selection.

### Expected Answer
Start with enterprise requirements in four categories: capability, technical, enterprise, strategic. Identify candidate models, then candidate providers. Evaluate technical suitability, then enterprise suitability, then strategic fit including future evolution. Make trade-offs explicit (for example capability vs portability, performance vs dependency), record the decision rationale, and note reassessment conditions. Cost inputs feed in; cost analysis is ENT-08.

### What the Interviewer Is Testing
Structured, decision-oriented process.

### Common Weak Answer
“Run a bake-off and pick the winner.”

### Canonical Lesson
- ID: `ENT-07.01`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/01-Enterprise-Model-and-Provider-Selection-Strategy.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Comparison

### Question
Why does an abstraction layer not guarantee portability?

### Expected Answer
Abstraction hides implementation differences; portability is the practical ability to substitute at acceptable cost, effort and risk. Behavior, prompts, evaluation baselines, data formats, fine-tunes, operations and team knowledge may remain provider-specific. A thick abstraction can also hide coupling and cap capability at the lowest common denominator. Test substitution, do not assume it.

### What the Interviewer Is Testing
Abstraction vs portability.

### Common Weak Answer
“We wrapped the API, so we can switch anytime.”

### Canonical Lesson
- ID: `ENT-07.02`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
What dimensions make up vendor lock-in for AI capabilities?

### Expected Answer
Technical, data, application, operational, commercial and organizational dependency. Data dependency and organizational knowledge are often under-weighted. Lock-in is a spectrum to be understood and made intentional; it is not always a defect, because dependency can buy capability and simplicity.

### What the Interviewer Is Testing
Multi-dimensional lock-in.

### Common Weak Answer
“Lock-in means being unable to change the API.”

### Canonical Lesson
- ID: `ENT-07.02`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
When is provider concentration acceptable, and when does diversification justify its complexity?

### Expected Answer
Concentration gives standardization, simplicity, volume leverage and focus, but strategic exposure. Diversification reduces exposure and may improve bargaining position but adds engineering, evaluation and governance complexity, and alternatives may behave differently. Justify diversification by strategic exposure and substitution needs for the capability in question, not as a default. The continuity-driven case is ENT-09.

### What the Interviewer Is Testing
Contextual judgment, no dogma.

### Common Weak Answer
“Always multi-source to avoid lock-in.”

### Canonical Lesson
- ID: `ENT-07.02`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A team proposes moving a production capability to a cheaper provider because the API is “compatible.” What do you evaluate before approving?

### Expected Answer
Behavioral equivalence for the use case (re-evaluate, not schema compatibility), data-handling and geography changes, contractual and service obligations, dependencies on the incumbent (data, tuning, operations), and exit/rollback ability. The move may be a material change that needs governance reassessment (ENT-02/ENT-03). Cost savings are a real input (ENT-08) but not the sole criterion.

### What the Interviewer Is Testing
Substitution reasoning beyond API sameness.

### Common Weak Answer
“Same API, lower price—switch.”

### Canonical Lesson
- ID: `ENT-07.02`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Definition

### Question
What makes AI vendor risk different from generic vendor risk?

### Expected Answer
Beyond viability and contractual exposure, AI vendors can change model behavior, capabilities, pricing, data-handling terms, geographic or regulatory posture, and support. These changes may silently alter the behavior and obligations of dependent capabilities. Assess provider viability, strategic alignment, concentration, contractual exposure and change risk—not a generic vendor questionnaire alone.

### What the Interviewer Is Testing
AI-specific vendor risk without generic compliance.

### Common Weak Answer
“Vendor risk is financial stability and SOC reports.”

### Canonical Lesson
- ID: `ENT-07.03`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — How

### Question
Which procurement and contractual conditions preserve strategic flexibility?

### Expected Answer
Service and data conditions, geography, support, notice periods for product or terms changes, substitution and termination conditions, and data/artifact exportability. Technical, commercial and contractual dependency reinforce one another, raising exit difficulty. Contract language should map to the exit options the enterprise actually needs. Legal drafting detail is out of scope.

### What the Interviewer Is Testing
Procurement as strategy lever.

### Common Weak Answer
“Negotiate the lowest price and longest discount term.”

### Canonical Lesson
- ID: `ENT-07.03`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Comparison

### Question
What is the difference between an exit trigger and an exit criterion?

### Expected Answer
A trigger starts reassessment (for example a material provider change, a terms change, or a capability decline). A criterion supports the decision whether to exit or substitute (conditions that justify action, weighed against cost and readiness). Triggers do not automatically mandate exit; criteria should be defined before pressure arrives.

### What the Interviewer Is Testing
Exit governance precision.

### Common Weak Answer
“Both mean we leave the vendor.”

### Canonical Lesson
- ID: `ENT-07.03`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q11 — Engineering Judgment

### Question
How would you assess whether an exit plan for a provider is credible?

### Expected Answer
Check that a substitute exists and has been evaluated for adequacy, data and artifacts are exportable, application and operational changes are scoped, contractual notice and termination terms allow the timeline, and organizational skills exist. Re-examine as dependencies change. A paper plan that was never tested is not exit readiness. How continuity during the transition is guaranteed is ENT-09.

### What the Interviewer Is Testing
Exit readiness as evidence.

### Common Weak Answer
“We have a document called Exit Plan.”

### Canonical Lesson
- ID: `ENT-07.03`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do you separate ENT-07 from ENT-06, ENT-08 and ENT-09 in a provider-strategy discussion?

### Expected Answer
ENT-07: which models/providers are strategically suitable and how dependency, portability, vendor risk and exit are managed. ENT-06: how providers integrate and are routed in the platform. ENT-08: cost, FinOps, investment and portfolio decisions. ENT-09: continuity, degraded-mode and recovery requirements arising from the dependency. ENT-07 asks how dependency can be strategically managed; ENT-09 asks what resilience that dependency requires.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Provider strategy is routing plus pricing plus failover.”

### Canonical Lesson
- ID: `ENT-07.README`
- Path: `docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
