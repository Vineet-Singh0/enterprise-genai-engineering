---
artifact_type: system-design
mode: design
sd_id: SD-04
title: Retrieval and Generation Evaluation System
domains: [RET, LLM, AGT]
canonical_lessons:
  primary: [RET-10.01, RET-10.02, RET-10.03, LLM-08.04, LLM-08.05, AGT-10.01]
  supporting: [RET-11.01, LLM-08.01, AGT-10.02, PROD-11.01]
  reference_only: [PROD-05.01, RET-09.01]
concepts_applied:
  - Separating retrieval blame from generation blame
  - Agent behavioral eval vs judge calibration
  - Release gates without metric worship
difficulty: advanced
estimated_time: 60-90 min
related_labs: [LAB-02, LAB-06, LAB-08]
interview_format: timed
---

# SD-04 — Retrieval and Generation Evaluation System

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design an evaluation *system* that blames the right stage and feeds honest release gates  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · RAGAS/DeepEval/etc. are optional runners, not the architecture

## Problem / Users

A team ships RAG plus optional tools/agents. Stakeholders ask “is quality good?” Debates mix incompatible signals:

- retrieval metrics (Recall@k, MRR)
- answer rubrics and citation checks
- LLM-as-judge scores
- agent trajectory / task success
- production thumbs-up and escalation rates

Design an **evaluation architecture** that assigns the right method to the right question, keeps runs reproducible, and feeds release gates without metric worship.

**Why this is a hard interview:** you must separate stage blame, pin artifacts for fair comparisons, calibrate judges, and refuse to ship on a single blended number.

## Clarify with the interviewer

Ask before drawing:

1. What is shipping — retrieval-only, RAG answers, or tool-using agents?
2. Do you already have graded judgments / golden queries, or must labeling be part of the design?
3. Release cadence: PR smoke, nightly, pre-release — which tiers exist?
4. Is LLM-as-judge allowed for gating, or only advisory until calibrated?
5. Must online production traces feed an offline review queue?
6. Unanswerable / abstain cases — are they first-class in the dataset?

**State aloud (example assumptions for this pack):**

- Modest golden set exists (~200–2k queries) with room to grow; not a full crowd-eval org on day one.
- Index, prompt, model, and agent policy are versioned artifacts you can pin.
- Online thumbs and offline gates have different jobs; neither replaces the other.
- Agent eval uses sandboxed/stubbed tools with deterministic fixtures.

## Requirements

### Functional

- Store **versioned datasets**: queries, relevance judgments, conversation/tool traces, human labels, no-answer categories.
- Run **retrieval eval** independent of answer text (Recall@k, Precision@k, MRR; unanswerable held out of answerable means).
- Run **generation / application eval** with rubrics (human and/or automated checkers).
- Run **agent behavioral eval** (task success, tool-call accuracy, termination) without requiring hidden CoT as a product artifact.
- **Calibrate judges** against human labels before trusting them (agreement, bias slices).
- Produce **comparable reports** across config versions (baseline vs candidate) with pinned artifacts.
- Emit a **gate decision**: pass / fail / waive-with-owner.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Reproducibility | Same pins → same suite inputs; drift only from non-determinism you measure |
| Cost | Smoke cheap enough for PR; full suite for nightly; deep suite pre-release |
| Honesty | No fake statistical confidence from n≈10 toy sets |
| Latency of feedback | Smoke minutes; full hours OK if scheduled |
| Auditability | Every report names dataset version, index build, model, prompt, policy |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume:
  Golden set N = 500 queries (core product slices)
  Retrieval: top-k = 20; ~1 ANN query + optional rerank per query
  Smoke suite: 50 queries × 1 config ≈ cheap (CPU / small GPU)
  Nightly: 500 queries × 3 configs (baseline, candidate, ablation)
  Judge calls: ~500 answers × 1–2 judge prompts ≈ 500–1k LLM calls / nightly
  Agent harness: 80 tasks × 5–15 tool steps; stubbed tools → wall clock, not provider bill

Storage:
  Judgments + metadata: low MB–GB
  Traces / trajectories: grow with agent eval — budget retention + sampling
  Report artifacts: keep immutable run records (ids, metrics, failure taxonomies)

Labeling capacity (often the real bottleneck):
  Human rubric labels ~2–10 min/item → 500 items ≈ days of expert time
  → active learning / slice sampling before “label everything”
```

**Interview move:** size **human labeling** and **judge spend** separately from retrieval compute. What breaks first is usually labels, not ANN.

## API / Interface

```text
POST /eval/runs
  body: {
    suite: smoke|nightly|release,
    baseline_pins: { index_id, prompt_id, model_id, policy_id, dataset_id },
    candidate_pins: { ... },
    stages: [retrieval, generation, agent, judge_calibration]
  }
  → 202 { run_id }

GET  /eval/runs/{run_id}
  → { status, report_uri, gate: pass|fail|waive, waiver_owner? }

GET  /eval/datasets/{dataset_id}
  → schema, slice defs, judgment coverage, no-answer counts

POST /eval/judgments/import   (authz)  → versioned judgment set
POST /eval/online-samples/enqueue     → offline review queue from prod traces

Gate contract (consumed by CI / release):
  retrieval: no regression beyond ε on core slices; unanswerable handling intact
  generation: rubric floor + citation checks if RAG
  agent: zero illegal tool executions on suite; task success floor
  judge: calibrated_or_disabled_for_gating
```

Keep the orchestrator **stage-pluggable**: a retrieval-only team should not be forced through agent harnesses.

## Constraints and Assumptions

**Hard**

- Retrieval reports must be interpretable **without** answer text (stage blame).
- Unanswerable / abstain cases must not inflate answerable means.
- Judge scores cannot gate releases until calibrated (or explicitly waived).
- Pins are mandatory for baseline↔candidate comparison.

**Soft**

- Prefer deterministic checkers (schema, ID presence, citation format) before LLM judges.
- Prefer slice-based reporting over one global mean.
- Online sampling is advisory enrichment, not the sole release gate.

**Theory map (do not re-teach in the interview):**

```text
RET-10  → retrieval quality questions
LLM-08  → generation/judge methodology
AGT-10  → agent behavior
PROD-11 → lifecycle gates (supporting)
PROD-05 → online telemetry (reference; not a substitute for offline eval)
```

## Architecture

```text
Artifact registry
  (prompts, index build id, model ids, agent policies, dataset versions)
        ↓
Eval orchestrator
  ├─ Retrieval runner  → metrics + failure taxonomy hooks
  ├─ Generation runner → rubric scores / task checks / citation checks
  ├─ Agent harness     → trajectory + tool success (fixtures / sandbox)
  └─ Judge calibrator  → agreement vs human labels; bias slices
        ↓
Report store + gate decision (pass / fail / waive with owner)
        ↓
Optional: sample online traces → offline review / labeling queue
        ↓
CI / release consumer (blocks or advises per policy)
```

**Trust boundaries:** dataset and judgment imports are privileged; CI can trigger runs but not silently rewrite golden labels; production sampling must honor retention/PII policy before offline storage.

**State:** artifact registry and datasets are source of truth for *what was evaluated*; run reports are immutable; online traces are derived samples, not ground truth.

## Hot path

**Comparable release eval (the path that decides ship/no-ship):**

1. Resolve **pins** for baseline and candidate (index, prompt, model, policy, dataset).
2. Materialize suite queries + slice membership (core, rare, unanswerable, adversarial-light).
3. **Retrieval stage:** run candidate retrieval; score vs judgments; write stage report (no generator yet).
4. **Generation stage (if RAG):** pack context from *that run’s* retrieval (or fixed context fixtures for generator-only ablations); score rubrics / citations / abstain correctness.
5. **Agent stage (if applicable):** execute harness tasks with stubbed tools; score task success, illegal tool attempts, termination.
6. **Judge path (if used):** score only after calibration status is green — else advisory-only or disabled for gate.
7. Diff baseline vs candidate on **paired slices**; apply gate rules; emit pass/fail/waive.
8. Publish immutable report URI to CI / release train.

**Smoke path:** subset queries + retrieval + cheap deterministic checkers only — minutes, not hours.

## Data / Retrieval

Design the judgment store as a first-class product, not a spreadsheet.

```text
datasets(dataset_id, version, slices[], created_by)
queries(query_id, text, slice_ids[], answerability: answerable|unanswerable|partial)
judgments(query_id, doc_id, grade: binary|graded, judge_id, judged_at)
fixtures_generation(query_id, fixed_context_ids[]?)  -- for generator-only ablations
```

- **Graded or binary relevance** both work; be consistent within a slice and document the scale.
- Keep **no-answer / abstain** categories separate so means are not poisoned.
- Retrieval reports stay **independent of answer text** so you can blame retrieval vs packing vs generation.
- Maintain an **exact-search or high-recall reference path** for diagnosing ANN regressions (eval tooling, not production default).
- When only the generator prompt changes, **cache retrieval results** keyed by `(index_id, query_id, retrieval_config)` to cut cost.

## Model / LLM Layer

- **Application eval first:** deterministic checkers (exact IDs, JSON schema, citation presence, abstain policy) before expensive judges.
- **LLM-as-judge** is a model with bias and drift risk — treat scores as *estimates* until calibrated against humans.
- Calibration artifacts: agreement tables, confusion by slice, known bias probes (verbosity, position, brand).
- Pin judge model + judge prompt the same way you pin the system under test; a silent judge upgrade can fake “quality wins.”
- Do not treat agreement on ~10 toy items as production validation.

## Tools / Orchestration

- Agent eval needs a **harness**: deterministic tasks, stubbed or sandboxed tools, recorded expected tool graphs where applicable.
- Capture **actions and observations** for behavioral scoring — not a product requirement to store private chain-of-thought.
- Illegal tool execution on the suite is a **hard fail** regardless of fluent final answers.
- Flakiness controls: seed RNG where possible, freeze tool mocks, separate “model non-determinism” metrics from harness bugs.
- Orchestrator owns scheduling tiers (smoke / nightly / release) and concurrency budgets so judge spend cannot starve CI.

## Deep dive — Stage blame and paired reporting

The interview dies if you only show one blended “quality score.”

| Stage question | Primary evidence | Common false friend |
|---|---|---|
| Did we retrieve the right docs? | Recall@k / MRR / judgment hits | Fluency of the answer |
| Did packing preserve evidence? | Citation coverage; context audits | Retrieval Recall alone |
| Did generation stay grounded? | Rubric + citation entailment checks | Judge style preference |
| Did the agent behave? | Task success + tool legality | Final-message politeness |

**Paired reports:** for every candidate vs baseline, show *per-stage* deltas on the *same* query ids. A Recall↑ with answer↓ is a packing/generation problem — do not ship on Recall. A answer↑ with retrieval flat may be prompt/model — still verify citation honesty.

**Failure taxonomy hooks:** empty retrieval, wrong-doc-high-rank, right-doc-low-rank, unanswerable-answered, citation-hallucination, illegal-tool — feed triage (RET-11 supporting).

## Deep dive — Judge calibration and gate honesty

Before a judge can gate:

1. Collect human labels on a calibration slice (stratified: easy / hard / unanswerable / contentious).
2. Run judge; measure agreement and **slice-conditioned** bias (not only global κ).
3. Decide: gate-eligible, advisory-only, or disabled.
4. Re-calibrate on judge prompt/model change — treat like a model upgrade.

**Gate policy sketch:**

- Retrieval: no regression beyond ε on core slices; unanswerable handling intact.
- Generation: rubric floor + citation checks if RAG.
- Agent: zero illegal tool executions; task success floor on suite.
- Judge: calibrated **or** disabled for gating (advisory reports still useful).

**Waivers:** fail/waive-with-owner beats silent green. Waivers expire and appear in release notes.

## Deep dive — Dataset design and labeling economy

- Start from **eval questions** (RET-10.01): what decision does this suite support?
- Core golden set small but **slice-covered**; grow with active learning from production failures and online thumbs that disagree with offline scores.
- Hold out unanswerable from answerable means; track abstain precision/recall as its own story.
- Baselines and ablations (RET-10.03): change one pin at a time when claiming causality.
- Public leaderboards are marketing supplements — poor fit for internal ACL/RAG workloads; never sole gate.

## Evaluation / Correctness

Meta: this pack *is* the eval system. Prove it works by:

- **Repro check:** re-run same pins → metrics within expected non-determinism band.
- **Stage isolation check:** generator-only ablation with fixed contexts moves generation metrics without pretending retrieval improved.
- **Unanswerable audit:** mixing unanswerable into answerable means fails a dataset lint.
- **Calibration gate:** uncalibrated judge cannot flip CI to green.
- **Flake budget:** agent suite flake rate monitored; harness bugs fixed before blaming the agent.
- **Online→offline loop:** sampled failures land in review queue with trace ids (PROD-05 reference), not as a replacement for offline suites.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Metric worship (Recall↑ answer↓) | Paired stage reports | Block ship; blame packing/generation |
| Unanswerable mixed into means | Dataset lint / audit | Hold out; fix taxonomy |
| Uncalibrated judge gates | Calibration status flag | Disable for gating; human labels |
| Flaky agent eval | Run-to-run variance | Seed/mocks; fix harness first |
| Online thumbs replace offline | Incident reviews / process drift | Restore offline gates; dual track |
| Pin drift (silent model bump) | Artifact diff in report header | Fail run; require explicit pin bump |
| Label starvation | Coverage dashboards | Slice-first labeling; shrink smoke set honestly |

## Security

- Eval corpora may contain sensitive docs — **ACL and retention** on datasets and traces.
- Production sampling: redact PII/secrets before offline storage; minimize raw prompt dumps.
- Judge and generator calls may exfiltrate corpus snippets to a provider — residency/policy applies to eval too.
- Write access to golden judgments is privileged; CI tokens are run-only.

## Cost / Latency

- Judge calls and large ablations dominate $ — **tier suites** (smoke / full / release).
- Cache retrieval when only generator/judge pins change.
- Human labeling is calendar cost; budget it like infra.
- Publish cost-per-run so teams do not “eval less” silently under budget pressure.

## Scaling

**Breaks first:** (1) human labeling capacity, (2) judge spend, (3) trace storage, (4) orchestrator queue contention near release freezes.

**Levers in order:**

1. Slice-based sampling and smoke subsets
2. Retrieval result cache across prompt ablations
3. Active learning for labels; shared fixtures across teams
4. Parallel runners with spend caps
5. Separate advisory online review from blocking offline gates

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Human-only rubrics | Trust | Slow/expensive | High-stakes launches |
| LLM judge (calibrated) | Speed | Bias/drift | After calibration |
| Retrieval-only gates | Cheap | Misses answer errors | Early retrieval work |
| Single blended score | Simple narrative | Hides stage failures | Avoid for gates |
| Huge public benchmarks | Marketing | Poor workload fit | Supplement only |
| Fixed-context gen ablations | Clean generator blame | Misses retrieval coupling | Prompt/model diffs |
| Online-only eval | Real traffic | Confounded, slow, unsafe | Never sole gate |

## Interview Discussion Points

1. **Q:** How do you separate retrieval failure from generation failure in a report?  
   **Sketch:** Independent retrieval metrics vs judgments; generation scored with either that run’s context or fixed fixtures; paired per-query stage deltas — never one blended score for gates.

2. **Q:** When is MRR more informative than Recall@k?  
   **Sketch:** When rank position matters for a tiny context budget; Recall@k answers “was it in the candidate set?” — use both, don’t worship one.

3. **Q:** Why calibrate an LLM judge before using it as a gate?  
   **Sketch:** Judges have bias/drift; agreement on toys ≠ production validity; uncalibrated gates create false greens and false blocks.

4. **Q:** What belongs in agent behavioral eval vs model quality eval?  
   **Sketch:** Agent: task success, tool legality, termination with fixtures; model: rubric/fluency/groundedness on fixed contexts — different harnesses, different failures.

5. **Q:** How small can a golden set be before gates become theater?  
   **Sketch:** Not a magic N — need slice coverage + enough for stable diffs; n≈10 with no slices is theater; honest smoke + growing golden beats fake confidence.

6. **Q:** What online signals would send a case back to offline review?  
   **Sketch:** Thumbs-down, escalations, abstain spikes, citation-click disagreement, tool-block events — sampled into labeling queue, not auto-gates alone.

7. **Q:** How do you compare two RAG configs fairly?  
   **Sketch:** Pin dataset + index/prompt/model; change one factor when claiming causality; paired queries; report stage-level deltas and confidence honestly.

8. **Q:** What do you waive vs fail?  
   **Sketch:** Known flake or documented slice debt can waive with owner/expiry; illegal tool execution and uncalibrated judge gating should fail closed.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Eval questions / test queries | [`RET-10.01`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md) | primary — what the suite decides |
| Judgments / metrics | [`RET-10.02`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | primary — retrieval stage evidence |
| Baselines / ablations | [`RET-10.03`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md) | primary — fair config comparison |
| Human rubrics / LLM judge | [`LLM-08.04`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/04-Human-Evaluation-and-Rubric-Design.md) · [`LLM-08.05`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/05-Automated-Evaluation-and-LLM-as-a-Judge.md) | primary — generation + calibration |
| Agent task success | [`AGT-10.01`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | primary — behavioral harness |
| Triage / eval foundations / trajectory / lifecycle | RET-11.01, LLM-08.01, AGT-10.02, PROD-11.01 | supporting |
| Telemetry / ranking | PROD-05.01, RET-09.01 | reference_only |

## Notes / Non-goals

- Not a RAGAS/DeepEval tutorial. Frameworks optional after the architecture is clear.
- Not a full experiment platform / feature store redesign.
- Labs: [LAB-02](../../labs/RET/retrieval-evaluation-mini/), [LAB-06](../../labs/AGT/agent-evaluation-harness-mini/), [LAB-08](../../labs/LLM/llm-judge-calibration-mini/).
- Neighbor packs: SD-01 (RAG system under test), SD-02 (agent approvals), SD-08 (cost/latency under load).
