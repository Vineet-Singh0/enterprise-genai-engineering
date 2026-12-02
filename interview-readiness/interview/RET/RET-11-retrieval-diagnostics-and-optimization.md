---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-11.01
  - RET-11.02
  - RET-11.03
  - RET-11.README
concepts_tested:
  - Retrieval failure taxonomy and triage
  - Layered diagnostics and root-cause confidence
  - Targeted optimization, acceptance, and regression validation
---

# Interview Set — Retrieval Diagnostics & Optimization (RET-11)

> **Mode:** test · Canonical teaching remains in RET-11  
> Evaluation methodology (RET-10), production observability (PROD), and the integration lab (RET-12) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-11 interview prompts and model answers.
- **New IR framing** for triage, causality, acceptance, and boundary questions.

---

## Q1 — Definition

### Question
Distinguish symptom, failure mode, contributing factor, and root cause using the example "the right document is missing from the final results."

### Expected Answer
The symptom is the observable behavior (the right document is missing from final results). The failure mode is how the system fails—for example the document is absent from the candidate set. A contributing factor makes that more likely (a restrictive candidate limit). A root cause is an underlying reason established by evidence, such as an incorrect metadata constraint consistently excluding the document. Mechanism: these layers prevent collapsing “what we saw” into “why it happened.” Trade-off/boundary: a contributing factor is not automatically the root cause; several can coexist. Misconception: “the root cause is that retrieval is broken.” Decision: name symptom → mode → factors → evidenced cause separately before proposing a fix.

### What the Interviewer Is Testing
Precise diagnostic vocabulary.

### Common Weak Answer
"The root cause is that retrieval is broken."

### Canonical Lesson
- ID: `RET-11.01`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
What does initial triage produce, and what should it not do?

### Expected Answer
Initial triage produces a handoff record, not a root-cause verdict. Mechanism: describe the symptom without a presumed cause; determine scope (queries, segments, documents, languages, filtered vs unfiltered); map plausible stages from the taxonomy; collect focused initial evidence; check severity/escalation requirements; and order ordinary work by priority. Trade-off/boundary: triage must not assert a root cause, and the priority heuristic must not override severity or mandatory response. Misconception: “find the bug and fix it” during triage. Decision: exit triage with scoped hypotheses and evidence requests, then enter layered diagnosis before changing production knobs.

### What the Interviewer Is Testing
Separation of triage and diagnosis.

### Common Weak Answer
"Find the bug and fix it."

### Canonical Lesson
- ID: `RET-11.01`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Debugging

### Question
A relevant document is missing from results. Walk through your layered investigation.

### Expected Answer
Use the failure taxonomy to map the symptom to plausible stages before asserting a cause. Confirm the document is in the corpus and processed correctly, then in the index (compare processed and indexed inventories), then whether chunks preserved the relevant content, whether query transformation kept the intent, whether filters excluded it, whether it appeared in candidate output, whether it was demoted or cut in ranking, and finally whether the application discarded it. At each boundary, note initial evidence that would support or weaken that stage hypothesis. The first stage where it becomes unavailable is the triage lead for deeper RCA—not yet a proven root cause.

### What the Interviewer Is Testing
Taxonomy-guided stage mapping and triage direction (RET-11.01).

### Common Weak Answer
"Tune the retriever and rerun."

### Canonical Lesson
- ID: `RET-11.01`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why does "quality dropped after the new embedding model" not prove the model is at fault?

### Expected Answer
Timing correlation is not causation. Mechanism: the same release may also have changed chunking, rebuilt the index, altered a filter, or changed candidate limits—so the embedding model is only one competing hypothesis. Form competing hypotheses and run focused checks that isolate the suspected mechanism (e.g., incompatible query/document model versions), seeking reproducibility, expected intermediate differences, and ruled-out alternatives. Trade-off/boundary: record limits when isolation isn’t possible rather than over-claiming. Misconception: “the timing matches, so it’s the model.” Decision: withhold root-cause assignment until isolating evidence supports one mechanism over confounded co-changes.

### What the Interviewer Is Testing
Causal reasoning.

### Common Weak Answer
"The timing matches, so it's the model."

### Canonical Lesson
- ID: `RET-11.02`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
What makes a diagnostic check useful, and how do observational, comparative, controlled, and intervention checks differ?

### Expected Answer
A useful diagnostic check states the evidence collected, which hypothesis it tests, what would support or weaken it, what must remain comparable, and its type. Mechanism: observational checks inspect existing evidence; comparative checks compare artifacts or executions; controlled tests isolate a condition in an authorized test scope; interventions change the system and belong to optimization. Trade-off/boundary: avoid changing multiple components during diagnosis—that turns diagnosis into uncontrolled experimentation. Misconception: “try changes until results improve.” Decision: design each check to confirm or weaken one hypothesis under stated comparability constraints before authorizing interventions.

### What the Interviewer Is Testing
Experimental hygiene in diagnosis.

### Common Weak Answer
"Try changes until results improve."

### Canonical Lesson
- ID: `RET-11.02`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
Exact-term queries work but paraphrased queries fail. How do you investigate?

### Expected Answer
Investigate paraphrase failures by comparing paths, not by immediately “adding keywords.” Mechanism: check whether both queries used the same transformation and whether the paraphrase lost entities or conditions; compare lexical and dense candidate outputs for the target document; then inspect candidate combination and ranking evidence. If transformation dropped a concept, that supports a query-processing hypothesis; if intent is preserved but the document is missing only from dense candidates, move to dense-retrieval evidence. Trade-off/boundary: segment comparison is a diagnostic technique; formal segmentation and metrics are RET-10. Misconception: “dense retrieval is weak; add keywords.” Decision: follow the first diverging stage with isolating evidence before changing channels or fusion.

### What the Interviewer Is Testing
Segment-aware diagnosis.

### Common Weak Answer
"Dense retrieval is weak; add keywords."

### Canonical Lesson
- ID: `RET-11.02`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q7 — Failure Analysis

### Question
A retrieved chunk has the amount but not the eligibility condition. Evidence shows extraction preserved both, chunking separated them, and the condition chunk never appeared in candidates. What do you conclude?

### Expected Answer
Conclude two contributing causes with different confidence rather than one incident label. Mechanism: a context-preservation defect is strongly supported by chunk inspection; a candidate-generation failure to retrieve the condition chunk is established as a failure, but its mechanism is unresolved. Extraction is weakened as a hypothesis; ranking is not implicated because the chunk never entered it. Trade-off/boundary: collapsing both into “chunking is the root cause” loses unresolved candidate-generation work. Misconception: “the chunking is the root cause. Done.” Decision: record each conclusion separately with its own confidence and next evidence needed.

### What the Interviewer Is Testing
Multi-cause reasoning and calibrated claims.

### Common Weak Answer
"The chunking is the root cause. Done."

### Canonical Lesson
- ID: `RET-11.02`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/02-Layered-Diagnostics-and-Root-Cause-Analysis.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
Why is increasing candidate depth not a universal fix for low recall, and how should you choose an intervention?

### Expected Answer
Depth only helps when relevant candidates exist in the candidate space but are cut by depth or selection. It cannot recover documents missing from the corpus or index, excluded by filters, damaged by query transformation, or ranked badly with the document already present. Match the intervention to the failure mechanism and evidence scope: fix the metadata path, adjust the transformation, tune a retriever for a class, adjust combination, or correct downstream handling. Use a decision matrix: causal alignment, scope, quality risk, latency, resource, reversibility, validation effort.

### What the Interviewer Is Testing
Causal alignment of fixes.

### Common Weak Answer
"More candidates always help."

### Canonical Lesson
- ID: `RET-11.03`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — How

### Question
How do you validate that an optimization worked without introducing regressions, and what is the relationship to RET-10?

### Expected Answer
Validate optimizations with a problem statement and reused RET-10 measurement, not ad-hoc demos. Mechanism: write observed behavior, scope, supported cause, desired and protected behavior; change one logical variable; reuse the existing RET-10 baseline, judgments, and evaluation set under comparable conditions; check target behavior, protected segments, constraints independently, latency, resources, and stability; distinguish regression from noise (or classify as inconclusive). Trade-off/boundary: don’t create a second evaluation methodology—RET-10 owns how to measure. Misconception: “re-run a few queries and compare.” Decision: accept only when target and protected criteria pass under the established RET-10 setup.

### What the Interviewer Is Testing
Validation discipline and reuse of RET-10.

### Common Weak Answer
"Re-run a few queries and compare."

### Canonical Lesson
- ID: `RET-11.03`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
A change improves the aggregate quality metric but introduces invalid candidates in compliance queries with strict metadata constraints. Accept or reject?

### Expected Answer
Reject or revise—hard acceptance gates cannot be traded for aggregate quality gains. Mechanism: authorization, tenant isolation, and required filtering are gates; aggregates dominated by general queries can hide critical-segment regressions. Define gates and segment-level criteria before running the candidate, validate constraints independently of quality metrics, and don’t move criteria after seeing results. Trade-off/boundary: a narrower intervention for the affected segment may rescue the idea. Misconception: “the overall number improved, ship it.” Decision: fail closed on gate violations even when headline metrics improve.

### What the Interviewer Is Testing
Gates versus objectives.

### Common Weak Answer
"The overall number improved, ship it."

### Canonical Lesson
- ID: `RET-11.03`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q11 — Trade-off

### Question
What are the possible decision outcomes for an optimization, and what is rollback's role?

### Expected Answer
Optimization decisions are accept, revise, or reject—not a binary “works.” Mechanism: accept when the target improved, protected behavior and gates remain intact, and evidence is sufficient; revise when promising but a correctable regression or cost remains; reject when it doesn’t address the cause, has bad side effects, unproven benefit, or a better alternative exists. Rollback is an operational action after deployment when a regression, gate violation, or SLO breach appears—using staged rollout, post-deployment comparison, and rollback triggers. Trade-off/boundary: offline results don’t guarantee production behavior; production monitoring platforms are PROD. Misconception: “either it works or it doesn’t.” Decision: separate offline accept/revise/reject from production rollback readiness.

### What the Interviewer Is Testing
Decision framework and operational awareness.

### Common Weak Answer
"Either it works or it doesn't."

### Canonical Lesson
- ID: `RET-11.03`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/03-Targeted-Optimization-and-Regression-Validation.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do RET-11, RET-10, and RET-12 divide responsibility, and how do you separate retrieval from generation failures?

### Expected Answer
RET-10 defines how to measure and compare (metrics, judgments, baselines); RET-11 investigates why behavior occurs and what to do next; RET-12 applies diagnostics inside an integrated application without reproducing this framework. Mechanism for retrieval vs generation: if the correct evidence is missing from retrieval output, investigate retrieval; if it is present but omitted or misrepresented downstream, investigate the application or generation layer. Trade-off/boundary: production observability platforms are PROD. Misconception: “a bad answer always means a retrieval problem.” Decision: separate measurement (RET-10), diagnosis/optimization (RET-11), and integration application (RET-12), and split answer failures by whether retrieval delivered the evidence.

### What the Interviewer Is Testing
Ownership-aware scoping.

### Common Weak Answer
"A bad answer always means a retrieval problem."

### Canonical Lesson
- ID: `RET-11.README`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
