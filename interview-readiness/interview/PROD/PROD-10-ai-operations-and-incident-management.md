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
Operational readiness means clear service ownership and context; awareness of dependencies such as providers, models, and retrieval stores; appropriate access; usable documentation and runbooks; alert ownership; escalation paths; awareness of recent changes; and AI-specific knowledge such as model versions and token or resource behavior. A pager rota without that context is not readiness. Decision cue: before taking a shift, verify you can identify the service, its critical dependencies, where to find runbooks, and how to escalate—otherwise you are not ready to own it.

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
An alert is a signal that something may need attention; an incident is confirmed or likely user or business impact requiring coordinated response. Not every alert is an incident, and incidents can start from user reports without alerts. On-call readiness therefore needs shared severity definitions, escalation rules, ownership, and access to docs/runbooks so responders triage impact and urgency instead of treating every page as a fire drill or ignoring real impact. Equating “page” with “incident” causes noise and missed severity. Decision cue: classify impact first, then decide incident declaration—do not let alert volume dictate severity.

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
Confirm and scope impact (who, what flows, since when); classify severity; check recent changes (model, prompt, config, dependency, provider); use layered diagnosis from infrastructure health to AI behavior signals; consider mitigation such as reverting a recent change before root cause is known; and communicate status clearly. Waiting to "investigate the model until we find the cause" prolongs user harm when a reversible change is available. Decision cue: stabilize and scope first; use change timelines and quality signals early when classic RED metrics look green.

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
The primary goal is restoring acceptable user service. Mitigation—rollback, feature disable, traffic shift, fallback—can proceed on partial understanding while deeper diagnosis continues. Waiting for full root cause before acting prolongs impact; conversely, reckless mitigation without preserving evidence hurts learning. "Find root cause first" is usually wrong under active harm. Communicate the mitigation clearly so responders do not undo it while chasing root cause. Decision cue: ask whether a safe mitigation exists now; if yes, apply it, preserve evidence for later analysis, then continue diagnosis in parallel.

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
Form competing hypotheses; use dependency analysis and timeline reconstruction; correlate onset with provider status, latency/error patterns, model/version changes, and your own releases; and separate provider faults from internal regressions. Lean on observability evidence (PROD-05) and apply mitigation consistent with reliability design (PROD-06) rather than leaping to blame. "Blame the provider" without evidence wastes time and can miss your own change. Decision cue: compare your change timeline and provider signals; mitigate with fallback or degrade if impact is high while evidence accumulates.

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
Recovery means the user-visible problem is resolved and verified against real outcomes—not merely that alerts cleared or a mitigation was applied. Track recovery states, confirm the affected cohorts are healthy, and watch for recurrence after the fix. Green infrastructure metrics with lingering bad answers are not recovery for an AI quality incident. Hand back to normal operations only after verification owners agree the impact is closed. Decision cue: define verification checks up front (including AI-behavior checks when relevant) and keep the incident open until those checks pass for the impacted scope.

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
An effective runbook encodes decisions, not only commands: symptoms, diagnosis branches, mitigation options with trade-offs, escalation criteria, verification steps, and AI-specific cases such as provider degradation, model-version issues, and quality regressions. It must be maintained, tested, and linked from alerts; automation should be added carefully where it is safe. A bare command list fails under novel conditions. Keep AI-specific failure branches next to the alert that should open them. Decision cue: write runbooks that answer "what do I decide next?" and rehearse them so on-call can execute under stress.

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
A useful postmortem is blameless and includes impact, timeline, triggering conditions and contributing factors, detection and response review, what worked and failed, and prioritized corrective and preventive actions with owners. Success is measured by whether actions reduce recurrence, not by document completion. Hunting for "who made the mistake" destroys learning and hides systemic causes. Review open actions in the next ops forum until they are done or explicitly dropped. Decision cue: end every postmortem with owned actions and follow-up dates; treat incomplete action tracking as a failed learning loop.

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
Define RTO/RPO expectations for the service, verify that backup/restore and failover paths actually work through recovery validation, understand dependency and regional failure modes, and rehearse periodically. An unrehearsed plan is an assumption, not readiness; "we have backups" without restore drills is insufficient for AI systems with model and index state. Include provider and model-artifact recovery in the drill scope, not only VM restore. Decision cue: require evidence of a successful recovery exercise within a defined window before claiming disaster readiness for a critical AI dependency path.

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
PROD-06 designs what the system should do when something fails or overloads—timeouts, retries, degradation, shedding. PROD-10 covers how operators detect, diagnose, manage, recover, and learn from the resulting incident. Operations uses reliability mechanisms as levers but does not own designing them. "Ops handles retries" confuses mechanism ownership with response ownership. Keep the boundary explicit in runbooks so responders know which levers are pre-designed. Decision cue: during design, build reliability controls in PROD-06; during an incident, PROD-10 decides whether and when to invoke those controls.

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
PROD-05 provides trustworthy operational evidence; PROD-04 provides rollback and traffic-control mechanisms and change records. PROD-10 owns using them: triage, hypothesis, mitigation decisions, coordination, communication, verification, and learning. Agent-specific recovery remains AGT-11. Observability tools do not run incident response by themselves. Close the loop with a short timeline, owners, and verification notes so learning does not wait on a perfect root-cause write-up after the user impact is gone. Decision cue: ops leads the incident; pull evidence from observability and levers from release/reliability design, then verify recovery against user impact—not against tooling alone.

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
