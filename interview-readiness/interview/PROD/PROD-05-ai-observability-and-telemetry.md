---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-05.01
  - PROD-05.02
  - PROD-05.03
  - PROD-05.README
concepts_tested:
  - Production AI observability
  - Logs metrics traces
  - AI-specific signals
  - Correlation and signal design
  - Observability boundaries vs reliability/ops/eval
---

# Interview Set — AI Observability & Telemetry (PROD-05)

> **Mode:** test · Canonical teaching remains in PROD-05  
> Vendor-neutral: name tools only as optional examples.  
> **Canonical for PROD-05.** Legacy alias: `ai-observability-and-telemetry.md`.

## Source Note

- **Adapted / deepened** from the prior PROD-05 interview draft and PROD-05.01–03 scope.
- **Refined** dual lesson IDs and boundary coverage (PROD-06/08/10/11, AGT-10/11).

---

## Q1 — Definition

### Question
What is production AI observability, and how does it differ from merely collecting telemetry?

### Expected Answer
Production AI observability is designing **sufficient operational evidence** so responders can understand system behavior and make diagnosis or operational decisions under real traffic. Telemetry is the raw emitted data—logs, metrics, traces, and AI-specific events. Collection alone is not observability when signals lack diagnostic value, correlation, quality, coverage of AI failure modes, or sustainable cost. Dashboards without reconstructability are a common false comfort. Decision cue: ask whether a typical AI incident could be localized and explained from existing signals; if not, improve evidence design before adding more charts.

### What the Interviewer Is Testing
Evidence-first definition vs tooling-first definition.

### Common Weak Answer
“Putting metrics in a dashboard.”

### Canonical Lesson
- ID: `PROD-05.01`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do production AI systems often need signals beyond classic service latency/error metrics?

### Expected Answer
AI request paths introduce behaviors that classic RED/USE metrics miss: model and version changes, token and usage patterns, provider or routing outcomes, queue and inference stalls, tool-call failures, retrieval misses, and guardrail or refusal outcomes. A service can return HTTP 200 while the AI behavior is wrong, empty, or degraded. Without AI-specific signals, teams declare health incorrectly. “More dashboards because AI is complex” is not a design. Decision cue: list the AI failure modes you care about and ensure each has at least one diagnosable signal with correlation to the request.

### What the Interviewer Is Testing
Motivation for AI-specific operational signals.

### Common Weak Answer
“AI is more complex, so we need more dashboards.”

### Canonical Lesson
- ID: `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How would you use logs, metrics, and traces differently when diagnosing a single failed AI request?

### Expected Answer
**Metrics** show aggregate symptoms—error rate, latency percentiles, saturation—and whether the failure is widespread. **Traces/spans** locate where time and dependency failures occur along one request path. **Logs/events** supply contextual detail: error class, stage, identifiers, and AI-specific fields. Correlate them with shared request/trace IDs; no single signal type usually suffices. “Just look at logs” loses trend and path structure. Decision cue: start from the symptom in metrics, open the failing request’s trace, then read structured events at the failing span—not the other way around unless you already have the ID.

### What the Interviewer Is Testing
Complementary roles of the three signal types.

### Common Weak Answer
“Just look at logs.”

### Canonical Lesson
- ID: `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
You can keep high-cardinality labels (user, prompt-hash, model-params) on every metric. What do you trade?

### Expected Answer
High-cardinality labels buy finer slicing for diagnosis but raise storage cost, slow queries, risk metric explosion, and can create privacy exposure when labels encode user or content identity. Prefer purposeful labels with clear diagnostic value; push ultra-high-cardinality detail into sampled logs or traces. Signal design is an engineering cost and privacy decision, not “more is better.” Decision cue: keep low-cardinality dimensions on metrics for alerting; attach detailed identity and content-derived fields only where retention and access controls match the sensitivity.

### What the Interviewer Is Testing
Cardinality/cost/privacy trade-offs.

### Common Weak Answer
“Label everything for maximum observability” / “High-cardinality telemetry is harmless if storage is cheap.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Debugging

### Question
p95 latency rose, but CPU/memory look fine. Which observability signals would you inspect first for an AI inference path, and what distinctions do they support?

### Expected Answer
Inspect traces for queue wait versus model inference versus downstream dependency time; metrics for provider latency, timeouts, saturation, and queue depth; AI signals for model, version, and routing shifts; logs for error classes and stage failures. The goal is to distinguish healthy infra resources from AI-path stalls, provider slowness, or routing changes. Observability characterizes the failing stage; performance remediation belongs to PROD-08 once evidence is clear. Jumping to “scale” or “optimize the model” without stage evidence is the weak move. Decision cue: name the dominant latency stage from traces before choosing a fix chapter.

### What the Interviewer Is Testing
Signal-driven diagnosis while staying in observability scope (hand-off to PROD-08, not absorbing it).

### Common Weak Answer
“Scale the cluster” or “optimize the model” immediately without evidence.

### Canonical Lesson
- ID: `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
After a model-version rollout, user complaints rise while HTTP success rate stays flat. What telemetry gaps would you suspect?

### Expected Answer
Suspect missing or weak AI-specific evidence: model/version not attached to requests, no quality/refusal/guardrail outcomes, no token or usage anomalies, and no correlation from request to generation stage. Classic availability metrics can stay green during behavioral regressions. Fix evidence design so the change is diagnosable before arguing about model quality methodology. “Users are wrong; metrics say healthy” is the failure mode. Decision cue: verify that every model or prompt rollout is accompanied by versioned signals and enough post-change visibility to confirm or refute behavioral impact.

### What the Interviewer Is Testing
Observability gaps vs “the model got worse” speculation.

### Common Weak Answer
“Users are wrong; metrics say we’re healthy.” / “CPU and memory metrics are enough.”

### Canonical Lesson
- ID: `PROD-05.01`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q7 — Architecture

### Question
Sketch the observability pipeline from instrumentation to decisions. Where do sampling and correlation belong?

### Expected Answer
Flow: instrumentation → telemetry generation → collection/processing → correlation → storage/query → analysis → operational decisions. Sampling and aggregation often sit in generation or collection to control cost; aggressive sampling can drop the rare failure you need most. Correlation requires stable identifiers across logs, metrics, and traces. Architecture must keep evidence trustworthy and financially sustainable. “App emits metrics to a vendor UI” skips design. Decision cue: place sampling where you understand loss risk, and require correlation IDs before claiming end-to-end observability.

### What the Interviewer Is Testing
PROD-05.03 mental model including sampling trade-offs.

### Common Weak Answer
“App emits metrics to a vendor UI.” / “More logs always mean better observability.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q8 — Failure analysis

### Question
You have rich metrics but cannot reconstruct one bad request end-to-end. What failed in the observability design?

### Expected Answer
Likely missing correlation identifiers or trace context propagation, insufficient structured event context on spans, or over-aggressive sampling that dropped critical spans or logs for the failing request. Aggregate metrics without reconstructability are a classic gap—not solved by more dashboard panels. Tracing is useful beyond microservice fashion statements whenever a request crosses stages or dependencies. Without shared identifiers, even rich aggregates cannot answer what happened to one user. Decision cue: pick a known bad request ID and attempt reconstruction end-to-end; whatever breaks that path is the observability design defect to fix first.

### What the Interviewer Is Testing
Correlation and completeness.

### Common Weak Answer
“Add more panels.” / “Tracing is only useful for microservices.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q9 — Boundary

### Question
How is PROD-05 observability different from evaluation (PROD-11 / AGT-10), and how does that differ again from agent reliability/safety (AGT-11)?

### Expected Answer
Observability designs production **operational evidence** of what the system is doing under live traffic. Evaluation (PROD-11; agent behavioral eval in AGT-10; domain methodology in LLM-08 / RET-10 where those chapters own it) defines whether AI behavior meets quality/acceptance criteria and how to measure that trustworthily—telemetry may *support* evaluation but does not own rubrics, datasets, or judge methodology. AGT-11 owns agent reliability/safety strategy; PROD-05 may emit related operational signals but does not own those controls. Do not collapse “we have dashboards” into “we evaluated quality” or “we made the agent safe.” Decision cue: separate evidence of runtime behavior from acceptance of quality and from safety strategy, then wire hand-offs explicitly.

### What the Interviewer Is Testing
PROD-05 ↔ PROD-11 / AGT-10 eval boundary and PROD-05 ↔ AGT-11 safety hand-off without re-teaching those chapters.

### Common Weak Answer
“Observability and evaluation are the same thing.” / “Online metrics are the evaluation.”

### Canonical Lesson
- ID: `PROD-05.README`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off (privacy)

### Question
Product wants full prompt/response logging for every request. What observability concerns do you raise?

### Expected Answer
Full prompt/response capture raises privacy and PII exposure, retention and legal risk, access-control burden, storage cost, and noise that can bury operational signals. Prefer privacy-aware design: redact or minimize, sample carefully, separate sensitive payloads from operational metadata, and retain only what diagnosis and compliance require. “Log everything; security can filter later” fails both privacy and usability. Decision cue: define the minimum fields needed for incident reconstruction and quality sampling, then require explicit justification, access controls, and retention limits for any full-content logging.

### What the Interviewer Is Testing
Privacy-aware telemetry design.

### Common Weak Answer
“Log everything; security can filter later.” / “Privacy can be handled later because telemetry is internal.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — How (signal selection)

### Question
For a tool-using AI service, which AI-specific operational signals would you prioritize and why?

### Expected Answer
Prioritize signals that diagnose the AI path: tool-call success/failure/latency, tool identity, timeouts, model/version/routing, token/usage, queue versus inference timing, and correlation IDs tying request → tool spans. Selection should follow diagnostic value, privacy, cardinality, and cost—not a vendor checklist of every available instrument. Enabling all instrumentation without purpose creates noise and expense. Decision cue: walk a failed tool-using request and list the fields you actually needed; instrument those first, then expand only where remaining blind spots clearly justify the added cost.

### What the Interviewer Is Testing
Purposeful AI signal selection.

### Common Weak Answer
“Enable all OpenTelemetry instrumentation.”

### Canonical Lesson
- ID: `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q12 — Boundary (reliability / performance / ops)

### Question
Telemetry shows rising inference latency and queue depth, and an SLO looks at risk of breach. When do you stay in observability vs hand off to reliability, performance, or incident work—and what does observability *not* own?

### Expected Answer
Stay in observability until evidence is sufficient to locate the failing stage and characterize the symptom—which signals, spans, model/version/routing. Then hand off: **PROD-06** owns reliability policy (SLIs/SLOs/error budgets, timeouts/retries/degradation)—observability can evidence SLO risk without defining the SLO. **PROD-08** owns performance/cost optimization actions. **PROD-10** owns incident detection/response/runbooks once ops escalation is warranted. Observability owns evidence design; it does not own remediation discipline. Decision cue: stop when you can brief another owner with a stage-localized symptom; do not absorb their fix into “more telemetry.”

### What the Interviewer Is Testing
PROD-05 ↔ PROD-06 / PROD-08 / PROD-10 boundaries without re-teaching those chapters.

### Common Weak Answer
“Observability team should fix latency / own the SLO / run the incident.”

### Canonical Lesson
- ID: `PROD-05.README`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`
