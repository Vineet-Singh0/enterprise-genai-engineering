---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-04.01
  - PROD-04.02
  - PROD-04.03
  - PROD-04.README
concepts_tested:
  - AI CI/CD and artifact promotion
  - Infrastructure provisioning and environment progression
  - Deployment strategies and progressive delivery
  - Release gates, rollback, change safety
---

# Interview Set — Deployment & Release Engineering (PROD-04)

> **Mode:** test · Canonical teaching remains in PROD-04  
> Vendor-neutral: name tools only as optional examples.

## Q1 — Definition

### Question
What is the difference between deployment and release?

### Expected Answer
Deployment places a validated artifact into an environment; release exposes it to production users or traffic. A deployment is not automatically a safe release—progressive delivery and gates control exposure and risk.

### What the Interviewer Is Testing
Separation of mechanics from exposure.

### Common Weak Answer
“They’re the same thing.”

### Canonical Lesson
- ID: `PROD-04.02`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/02-Deployment-Strategies-and-Progressive-Delivery.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why

### Question
Why separate artifact creation from artifact promotion?

### Expected Answer
Build once, then promote the same immutable artifact through environments so what was tested is what ships. Rebuilding per environment breaks that guarantee. Promotion carries controls, metadata, and provenance records; deployment is a separate step.

### What the Interviewer Is Testing
Immutability and traceability.

### Common Weak Answer
“We rebuild in each environment for safety.”

### Canonical Lesson
- ID: `PROD-04.01`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — AI-specific

### Question
What makes CI/CD for an AI application different from conventional CI/CD?

### Expected Answer
Changes include models, prompts, retrieval/config, and AI assets alongside code, and validation includes AI-quality evidence, not just unit tests. Artifacts and configuration must be versioned and promotable together. The pipeline must not let AI changes bypass gates.

### What the Interviewer Is Testing
AI-specific pipeline concerns without generic DevOps.

### Common Weak Answer
“Same as any app; just add a model step.”

### Canonical Lesson
- ID: `PROD-04.01`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Concept (infrastructure)

### Question
Why does infrastructure provisioning belong in the deployment lifecycle, and what is infrastructure drift?

### Expected Answer
Deployment depends on a prepared environment; defining infrastructure as code gives reproducible, reviewable environments. Drift is divergence between defined and actual infrastructure, undermining environment consistency and making test results unrepresentative.

### What the Interviewer Is Testing
Environment preparation vs application deployment.

### Common Weak Answer
“Infra is the cloud team’s problem.”

### Canonical Lesson
- ID: `PROD-04.01`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q5 — Trade-off (strategies)

### Question
Compare rolling, blue-green, and canary deployments for an AI service.

### Expected Answer
Rolling: resource-efficient but runs mixed versions and recovers slowly. Blue-green: quick switch-back but duplicate capacity and state/schema concerns. Canary: small exposure with early signals but needs routing and trustworthy metrics, including AI-quality signals. Choose by risk, blast radius, and recovery needs.

### What the Interviewer Is Testing
Risk-based strategy selection.

### Common Weak Answer
“Canary is the best.”

### Canonical Lesson
- ID: `PROD-04.02`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/02-Deployment-Strategies-and-Progressive-Delivery.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q6 — Concept (blast radius)

### Question
What are blast radius and rollout scope, and how do they shape rollout?

### Expected Answer
Blast radius is the potential impact if the change is bad; rollout scope is how much traffic/users/regions are exposed at once. Progressive delivery keeps scope small initially and expands only as validation evidence accumulates.

### What the Interviewer Is Testing
Exposure control reasoning.

### Common Weak Answer
“Roll out to everyone after staging passes.”

### Canonical Lesson
- ID: `PROD-04.02`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/02-Deployment-Strategies-and-Progressive-Delivery.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q7 — Architecture (gates)

### Question
What classes of release gates would you set for an AI change?

### Expected Answer
Technical (tests, build validity), operational (health, readiness, capacity), and AI-quality gates (evidence of acceptable quality). Gates apply pre-deployment, during deployment, and post-deployment. Gate thresholds come from evaluation criteria in PROD-11; PROD-04 owns gate mechanics.

### What the Interviewer Is Testing
Gate coverage and boundary with PROD-11.

### Common Weak Answer
“Run the unit tests.”

### Canonical Lesson
- ID: `PROD-04.03`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q8 — Scenario

### Question
During a canary, quality signals dip slightly while technical health is fine. What do you do?

### Expected Answer
Pause expansion, hold or reduce exposure while gathering evidence; roll back if the criteria are breached or reversibility is cheap. Technical health alone doesn’t justify continuing. The decision follows pre-defined stop/reduce/rollback criteria.

### What the Interviewer Is Testing
Continue/pause/rollback judgment.

### Common Weak Answer
“HTTP is fine, so continue.”

### Canonical Lesson
- ID: `PROD-04.03`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q9 — Failure analysis (rollback)

### Question
Why might rollback not restore the previous behavior for an AI system?

### Expected Answer
State, schema, data migrations, indexes, external side effects, or already-sent outputs may not revert; configuration and model versions may be coupled; the previous artifact may no longer be compatible. Plan reversibility before release.

### What the Interviewer Is Testing
Rollback limitations.

### Common Weak Answer
“Just redeploy the old image.”

### Canonical Lesson
- ID: `PROD-04.03`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q10 — Boundary

### Question
How do PROD-04 and PROD-11 split responsibility for an AI change?

### Expected Answer
PROD-11 answers whether the change is acceptable based on evidence; PROD-04 answers how the accepted change is released and rolled back safely. An evaluation gate differs from a deployment gate, though both feed the release decision.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Release engineering includes model evaluation.”

### Canonical Lesson
- ID: `PROD-04.README`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q11 — Boundary (operations)

### Question
When a release causes an incident, what is PROD-04’s role vs PROD-10’s?

### Expected Answer
PROD-04 provides the rollback and traffic-control mechanisms and change records. PROD-10 owns the incident process: detection, triage, decision, coordination, recovery verification, and learning. Release engineering supplies levers; operations decides how and when to use them.

### What the Interviewer Is Testing
Mechanisms vs response.

### Common Weak Answer
“Release team handles incidents.”

### Canonical Lesson
- ID: `PROD-04.README`
- Path: `docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/Readme.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
