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
Deployment places a validated artifact into a target environment so it can run. Release is the decision and mechanism that exposes that deployed revision to production users or traffic. You can deploy without releasing broadly—for example staging, dark launches, or canaries—and progressive delivery plus gates control exposure and risk. Treating the words as synonyms hides blast-radius thinking. Decision cue: when planning a change, separately name where the artifact will run and how much traffic will see it, with stop criteria for expanding exposure.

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
Build once, then promote the same immutable artifact through environments so what was tested is what ships. Rebuilding per environment reintroduces dependency and config variance and breaks the “same bits” guarantee. Promotion carries controls, metadata, and provenance; deploying is a later step that uses the promoted artifact. The weak practice “rebuild in each environment for safety” often reduces safety. Decision cue: insist on immutable references (digests) for promotion; treat environment-specific rebuilds as an exception that needs justification and extra verification.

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
AI pipelines must version and validate not only code but models, prompts, retrieval/config assets, and related AI artifacts, and they need AI-quality evidence in addition to conventional tests. Those assets must be promotable with known identity so changes cannot bypass gates via side channels. The pipeline shape still uses build/test/promote patterns, but the change taxonomy is broader. The weak answer is “same as any app; just add a model step.” Decision cue: enumerate every change type that can alter behavior and ensure each has an identity, gate, and promotion path.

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
Application deployment assumes a prepared environment—compute, networking, secrets mounts, accelerators—so infrastructure defined as code makes environments reproducible and reviewable alongside app changes. Infrastructure drift is divergence between the defined desired state and what actually runs, which makes test results unrepresentative and releases risky. Treating infra as “someone else’s problem” leaves AI services on snowflake hosts. Decision cue: include environment parity and drift detection in release readiness; do not trust staging results if infra definitions or accelerator drivers differ silently from production.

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
Rolling updates are resource-efficient but run mixed versions during rollout and can recover slowly. Blue-green enables fast switch-back with duplicate capacity and possible state/schema coupling. Canary limits initial exposure and gathers early signals, including AI-quality signals, but needs traffic splitting and trustworthy metrics. Choose by risk, blast radius, recovery needs, and whether mixed versions are acceptable. “Canary is always best” ignores capacity and metric maturity. Decision cue: pick the strategy whose recovery story and signal quality match the change’s risk—not the trendiest name.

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
Blast radius is how bad impact could be if the change is wrong—users, regions, data, cost. Rollout scope is how much traffic, cohort, or geography is exposed at once. Progressive delivery keeps scope small initially and expands only as validation evidence accumulates, bounding realized blast radius even when potential impact is large. Rolling out to everyone after staging passes ignores production-only risks. Decision cue: for each release, state max acceptable exposure before the next gate, and what evidence expands or freezes that scope.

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
Use technical gates (build validity, tests), operational gates (health, readiness, capacity signals), and AI-quality gates (evidence that behavior meets acceptance criteria). Gates apply before deploy, during progressive exposure, and after full release. Thresholds and rubrics come from evaluation work in PROD-11; PROD-04 owns gate mechanics and when they block promotion or expansion. “Run the unit tests” alone is incomplete. Decision cue: map each change type to which gate classes must pass, and refuse expansion when AI-quality evidence is missing even if technical health is green.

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
Pause expansion; hold or reduce exposure while gathering more evidence against pre-defined stop, reduce, and rollback criteria. Technical health alone does not justify continuing if AI-quality gates are at risk or breached—especially when rollback is cheap relative to wider impact. Continuing because “HTTP is fine” is the classic failure mode for AI releases. Decision cue: follow the written canary policy; if criteria are ambiguous under pressure, bias toward freezing scope until owners agree the quality dip is noise versus a true regression.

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
Rollback of the application image may not reverse schema or data migrations, index updates, external side effects, already-emitted outputs, or coupled model/config versions that moved independently. The previous artifact may also be incompatible with current state. Reversibility must be planned before release, not assumed. “Just redeploy the old image” fails when state has already advanced. Decision cue: for each change class, document what rollback restores, what it cannot undo, and whether a forward fix or dual-write strategy is required instead.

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
PROD-11 answers whether a change is acceptable based on evaluation evidence against quality criteria. PROD-04 answers how an accepted change is promoted, exposed, gated operationally, and rolled back safely. An evaluation gate is not the same as a deployment gate, though both feed the release decision. Claiming release engineering “includes model evaluation” blurs ownership. Decision cue: keep acceptance criteria and evidence ownership in lifecycle/eval; keep promotion, progressive delivery, and rollback mechanics in release engineering—and require both green for risky AI changes.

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
PROD-04 supplies rollback levers, traffic-control mechanisms, and change records that make a bad release reversible and diagnosable. PROD-10 owns the incident process: detection, triage, severity, coordination, communication, recovery verification, and learning. Release engineering provides tools; operations decides when and how to use them under incident command. The weak view is “the release team handles incidents.” Decision cue: during an incident, ops leads; release mechanisms are options on the table, selected by impact and reversibility—not by who originally shipped the change.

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
