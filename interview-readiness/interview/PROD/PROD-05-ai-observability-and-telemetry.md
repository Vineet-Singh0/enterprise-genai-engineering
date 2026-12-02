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
Observability is designing **sufficient operational evidence** to understand system behavior and support diagnosis/decisions. Telemetry is the raw emitted signals. Collection alone is not observability if signals lack diagnostic value, correlation, quality, or coverage of AI-specific failure modes.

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
AI paths add behaviors that infra RED metrics miss: model/version changes, token/usage patterns, provider/routing outcomes, queue/inference stalls, tool-call failures, retrieval misses, guardrail outcomes. Without AI-specific signals, teams can see “HTTP 200” while the AI behavior is wrong or degraded.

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
**Metrics** show aggregate symptoms (error rate, latency). **Traces/spans** show where time and dependency failures occur across the request path. **Logs/events** provide contextual detail (error class, identifiers, stage). You correlate them with shared IDs; no single signal type is usually enough.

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
Finer diagnosis vs cardinality cost, query degradation, storage growth, and possible privacy risk. Prefer purposeful labels with diagnostic value; push ultra-high-cardinality detail into sampled logs/traces when needed. Signal design is an engineering cost decision, not “more is better.”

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
Inspect request traces for queue wait vs model inference vs downstream dependencies; metrics for provider latency, timeouts, saturation/queue depth; AI signals for model/version/routing shifts; logs for error classes. Goal: distinguish infra health from AI-path stalls/provider/routing issues. Observability supplies the evidence; performance optimization actions belong to PROD-08 once the failing stage is characterized.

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
Missing/weak AI-specific signals: model/version not on requests, no quality/refusal/guardrail outcomes, no token/usage anomalies, no correlation from request → generation stage. Classic availability metrics can hide behavioral regressions. Fix evidence design first so the change is diagnosable.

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
Instrumentation → telemetry generation → collection/processing → correlation → storage/query → analysis → operational decisions. Sampling/aggregation often sit in generation/collection/processing to control cost; aggressive sampling can drop the rare failure you need. Correlation needs stable identifiers across signals. Architecture must keep evidence trustworthy and sustainable.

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
Likely missing correlation identifiers / trace context, insufficient structured event context, or over-aggressive sampling that dropped the critical spans/logs. Aggregate metrics without reconstructability are a classic observability gap—not a “need more charts” problem.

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
Observability designs production **operational evidence** of what the system is doing. Evaluation (PROD-11; agent behavioral eval in AGT-10; domain methodology in LLM-08 / RET-10 where those chapters own it) defines whether AI behavior meets quality/acceptance criteria and how to measure that trustworthily—telemetry may *support* evaluation but does not own rubrics, datasets, or judge methodology. AGT-11 owns agent reliability/safety strategy; PROD-05 may emit related operational signals but does not own those controls. Do not collapse “we have dashboards” into “we evaluated quality” or “we made the agent safe.”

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
Privacy/PII exposure, retention risk, access control, and cost/noise. Prefer privacy-aware signal design: redact/minimize, sample carefully, separate sensitive payloads from operational metadata, retain only what diagnosis requires. Observability must remain sustainable and safe.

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
Prioritize signals that diagnose the AI path: tool-call success/failure/latency, tool identity, timeouts, model/version/routing, token/usage, queue/inference timing, and correlation IDs tying request → tool spans. Choose by diagnostic value, privacy, cardinality, and cost—not by copying a vendor checklist.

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
Stay in observability until evidence is sufficient to locate the failing stage and characterize the symptom (which signals, which span, which model/version/routing). Then hand off: **PROD-06** owns reliability policy (SLIs/SLOs/error budgets, timeouts/retries/degradation)—observability can evidence an SLO risk without defining the SLO. **PROD-08** owns performance/cost optimization actions. **PROD-10** owns incident detection/response/runbooks once ops escalation is warranted. Observability owns evidence design; it does not own remediation discipline.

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

---
