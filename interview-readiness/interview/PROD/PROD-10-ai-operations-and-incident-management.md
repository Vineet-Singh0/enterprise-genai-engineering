---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-10.01
  - PROD-10.02
  - PROD-10.03
  - PROD-10.README
concepts_tested:
  - Operational ownership and on-call readiness
  - Incident triage, diagnosis, mitigation, recovery
  - Runbooks and postmortems
  - Disaster readiness
  - Operations vs reliability/observability/release boundaries
---

# Interview Set — AI Operations & Incident Management (PROD-10)

> **Mode:** test · Canonical teaching remains in PROD-10  
> Vendor-neutral: name incident tools only as optional examples.

## Q1 — Definition

### Question
What does it mean to be operationally ready to own a production AI service?

### Expected Answer
Clear service ownership and context, dependency awareness (providers, models, retrieval stores), appropriate access, usable documentation and runbooks, alert ownership, escalation paths, awareness of recent changes, and AI-specific knowledge such as model versions and token/resource behavior.

### What the Interviewer Is Testing
Operational ownership beyond “on-call rota.”

### Common Weak Answer
“We have a pager.”

### Canonical Lesson
- ID: `PROD-10.01`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/01-AI-Production-Operations-and-On-Call-Readiness.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why (alerts)

### Question
What is the difference between an alert and an incident, and why must on-call readiness include shared severity and escalation expectations?

### Expected Answer
An alert is a signal; an incident is confirmed or likely user/business impact requiring coordinated response. Not every alert is an incident, and incidents may occur without alerts. On-call readiness requires a shared understanding of severity, when to escalate, who owns the service, and what access/docs/runbooks are available—so responders triage impact and urgency instead of treating every page as a fire drill or ignoring real impact.

### What the Interviewer Is Testing
On-call readiness: alert vs incident plus severity/escalation context.

### Common Weak Answer
“They’re the same—page means incident.”

### Canonical Lesson
- ID: `PROD-10.01`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/01-AI-Production-Operations-and-On-Call-Readiness.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How (first minutes)

### Question
Users report poor AI answers; dashboards show normal latency and errors. What are your first steps?

### Expected Answer
Confirm and scope impact (who, what, since when); classify severity; check recent changes (model, prompt, config, dependency, provider); use layered diagnosis from infrastructure to AI behavior; consider mitigation such as reverting a change before root cause is known; communicate status.

### What the Interviewer Is Testing
Structured response to an AI-specific incident.

### Common Weak Answer
“Investigate the model until we find the cause.”

### Canonical Lesson
- ID: `PROD-10.02`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q4 — Diagnosis vs mitigation

### Question
Why separate diagnosis from mitigation during an incident?

### Expected Answer
The goal is restoring user service; mitigation (rollback, disabling a feature, switching a route) can proceed on partial understanding while diagnosis continues. Waiting for root cause prolongs impact, but mitigation should preserve evidence where possible.

### What the Interviewer Is Testing
Prioritizing restoration.

### Common Weak Answer
“Find root cause first.”

### Canonical Lesson
- ID: `PROD-10.02`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q5 — Debugging

### Question
How do you diagnose a suspected provider-side degradation?

### Expected Answer
Form hypotheses; use dependency analysis and timeline reconstruction; correlate onset with provider status, latency/error patterns, model/version changes, and your own releases; separate provider from internal causes. Use evidence from observability (PROD-05) and apply mitigation per reliability design (PROD-06).

### What the Interviewer Is Testing
Hypothesis-driven investigation.

### Common Weak Answer
“Blame the provider.”

### Canonical Lesson
- ID: `PROD-10.02`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q6 — Recovery

### Question
When is an incident actually recovered?

### Expected Answer
When the user-visible problem is resolved and verified, not merely when metrics look green or a mitigation was applied. Recovery verification checks real outcomes, tracks recovery states, and watches for recurrence.

### What the Interviewer Is Testing
Outcome-based recovery.

### Common Weak Answer
“When alerts clear.”

### Canonical Lesson
- ID: `PROD-10.02`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q7 — Runbooks

### Question
What makes a runbook effective for an AI service?

### Expected Answer
It encodes decisions, not just commands: symptoms, diagnosis branches, mitigation options with trade-offs, escalation criteria, verification steps, AI-specific cases (provider, model version, quality). It is maintained, tested, and linked to alerts; automation is added carefully.

### What the Interviewer Is Testing
Decision-oriented runbooks.

### Common Weak Answer
“A list of commands.”

### Canonical Lesson
- ID: `PROD-10.03`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/03-Runbooks-Postmortems-and-Operational-Learning.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q8 — Postmortems

### Question
What distinguishes a useful postmortem from a ceremonial one?

### Expected Answer
Blameless analysis with impact, timeline, triggering conditions and contributing factors, detection and response review, what worked/failed, and prioritized corrective and preventive actions with owners. Success is measured by action effectiveness, not completion count.

### What the Interviewer Is Testing
Learning quality.

### Common Weak Answer
“Find who made the mistake.”

### Canonical Lesson
- ID: `PROD-10.03`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/03-Runbooks-Postmortems-and-Operational-Learning.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q9 — Disaster readiness

### Question
How do you assess disaster and failover readiness operationally?

### Expected Answer
Define RTO/RPO expectations, verify backup/restore and failover paths actually work through recovery validation, understand dependency and regional failure modes, and rehearse. An unrehearsed plan is an assumption.

### What the Interviewer Is Testing
Recovery validation mindset.

### Common Weak Answer
“We have backups.”

### Canonical Lesson
- ID: `PROD-10.02`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q10 — Boundary (reliability)

### Question
How do PROD-06 and PROD-10 differ?

### Expected Answer
PROD-06: what the system should do when something fails (timeouts, retries, degradation). PROD-10: how operators detect, diagnose, manage, and recover from the resulting incident, then learn. Operations uses reliability mechanisms but doesn’t design them.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Ops handles retries.”

### Canonical Lesson
- ID: `PROD-10.README`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q11 — Boundary (observability/release)

### Question
During an incident, what do PROD-05 and PROD-04 provide, and what does PROD-10 own?

### Expected Answer
PROD-05 provides trustworthy evidence; PROD-04 provides rollback and traffic-control mechanisms. PROD-10 owns using them: triage, hypothesis, decision to mitigate, coordination, communication, verification, and learning. Agent-specific recovery remains AGT-11.

### What the Interviewer Is Testing
Using mechanisms vs owning them.

### Common Weak Answer
“Observability tools run incident response.”

### Canonical Lesson
- ID: `PROD-10.README`
- Path: `docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/Readme.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
