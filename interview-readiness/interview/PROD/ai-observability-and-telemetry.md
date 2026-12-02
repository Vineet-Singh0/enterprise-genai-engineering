---
artifact_type: interview-question-set
mode: test
status: legacy
alias_of: interview/PROD/PROD-05-ai-observability-and-telemetry.md
canonical_chapter: PROD-05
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

# Interview Set — AI Observability & Telemetry (PROD-05) (LEGACY)

> **Legacy artifact:** This interview set is preserved for historical/reference purposes.  
> It is **not** the canonical PROD-05 interview set.  
> **Canonical PROD-05 interview:** [`PROD-05-ai-observability-and-telemetry.md`](PROD-05-ai-observability-and-telemetry.md)

> **Mode:** test · Canonical teaching remains in PROD-05  
> Vendor-neutral: name tools only as optional examples.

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
- ID: `PROD-05.01` / `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How

### Question
How would you use logs, metrics, and traces differently when diagnosing a single failed AI request?

### Expected Answer
**Metrics** show aggregate symptoms (error rate, latency). **Traces/spans** show where time and dependency failures occur across the request path. **Logs/events** provide contextual detail (error class, identifiers, stage). You correlate them with shared IDs; no single signal type is usually enough.

### What the Interviewer Is Testing
 complementary roles of the three signal types.

### Common Weak Answer
“Just look at logs.”

### Canonical Lesson
- ID: `PROD-05.02`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Trade-off

### Question
You can keep high-cardinality labels (user, prompt-hash, model-params) on every metric. What do you trade?

### Expected Answer
Finer diagnosis vs cardinality cost, query degradation, storage growth, and possible privacy risk. Prefer purposeful labels with diagnostic value; push ultra-high-cardinality detail into sampled logs/traces when needed. Signal design is an engineering cost decision, not “more is better.”

### What the Interviewer Is Testing
Cardinality/cost/privacy trade-offs (PROD-05.03).

### Common Weak Answer
“Label everything for maximum observability.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q5 — Debugging

### Question
p95 latency rose, but CPU/memory look fine. Which observability signals would you inspect first for an AI inference path, and what distinctions do they support?

### Expected Answer
Inspect request traces for queue wait vs model inference vs downstream dependencies; metrics for provider latency, timeouts, saturation/queue depth; AI signals for model/version/routing shifts; logs for error classes. Goal: distinguish infra health from AI-path stalls/provider/routing issues—without jumping into PROD-08 optimization yet.

### What the Interviewer Is Testing
Signal-driven diagnosis while staying in observability scope.

### Common Weak Answer
“Scale the cluster” immediately.

### Canonical Lesson
- ID: `PROD-05.02` / `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q6 — Scenario

### Question
After a model-version rollout, user complaints rise while HTTP success rate stays flat. What telemetry gaps would you suspect?

### Expected Answer
Missing/weak AI-specific signals: model/version not on requests, no quality/refusal/guardrail outcomes, no token/usage anomalies, no correlation from request → generation stage. Classic availability metrics can hide behavioral regressions. Fix evidence design first so the change is diagnosable.

### What the Interviewer Is Testing
Observability gaps vs “the model got worse” speculation.

### Common Weak Answer
“Users are wrong; metrics say we’re healthy.”

### Canonical Lesson
- ID: `PROD-05.01`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q7 — Architecture

### Question
Sketch the observability pipeline from instrumentation to decisions. Where do sampling and correlation belong?

### Expected Answer
Instrumentation → telemetry generation → collection/processing → correlation → storage/query → analysis → operational decisions. Sampling/aggregation often sit in generation/collection/processing to control cost; correlation needs stable identifiers across signals. Architecture must keep evidence trustworthy and sustainable.

### What the Interviewer Is Testing
PROD-05.03 mental model.

### Common Weak Answer
“App emits metrics to a vendor UI.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q8 — Failure analysis

### Question
You have rich metrics but cannot reconstruct one bad request end-to-end. What failed in the observability design?

### Expected Answer
Likely missing correlation identifiers / trace context, insufficient structured event context, or over-aggressive sampling that dropped the critical spans/logs. Aggregate metrics without reconstructability are a classic observability gap—not a “need more charts” problem.

### What the Interviewer Is Testing
Correlation and completeness.

### Common Weak Answer
“Add more panels.”

### Canonical Lesson
- ID: `PROD-05.02` / `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`

---

## Q9 — Boundary

### Question
How is PROD-05 observability different from PROD-11 / AGT-10 evaluation?

### Expected Answer
Observability designs production operational evidence of what the system is doing. Evaluation defines whether AI behavior meets quality/acceptance criteria and how to measure that trustworthily. Telemetry may *support* evaluation, but does not own rubrics, datasets, or judge methodology.

### What the Interviewer Is Testing
Curriculum boundary discipline.

### Common Weak Answer
“Online metrics are the evaluation.”

### Canonical Lesson
- ID: `PROD-05.README`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q10 — Trade-off (privacy)

### Question
Product wants full prompt/response logging for every request. What observability concerns do you raise?

### Expected Answer
Privacy/PII exposure, retention risk, access control, and cost/noise. Prefer privacy-aware signal design: redact/minimize, sample carefully, separate sensitive payloads from operational metadata, retain only what diagnosis requires. Observability must remain sustainable and safe.

### What the Interviewer Is Testing
Privacy-aware telemetry design.

### Common Weak Answer
“Log everything; security can filter later.”

### Canonical Lesson
- ID: `PROD-05.03`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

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

---

## Q12 — Scenario (neighboring domains)

### Question
Telemetry shows rising inference latency and queue depth. When do you stay in observability vs hand off to reliability/performance/ops work?

### Expected Answer
Stay in observability until evidence is sufficient to locate the failing stage and characterize the symptom. Then hand off: reliability controls (PROD-06), performance/cost actions (PROD-08), or incident process (PROD-10) use that evidence. Observability owns evidence design; it does not own the full remediation discipline.

### What the Interviewer Is Testing
Boundary-aware escalation.

### Common Weak Answer
“Observability team should fix latency.”

### Canonical Lesson
- ID: `PROD-05.README`
- Path: `docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
