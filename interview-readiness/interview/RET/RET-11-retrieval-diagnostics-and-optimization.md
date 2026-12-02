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
The symptom is the observable behavior. The failure mode is how the system fails, for example the document is absent from the candidate set. A contributing factor makes that more likely (a restrictive candidate limit). A root cause is an underlying reason established by evidence, such as an incorrect metadata constraint consistently excluding the document. A contributing factor is not automatically the root cause; several can coexist.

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
Triage describes the symptom without a presumed cause, determines scope (queries, segments, documents, languages, filtered vs unfiltered), maps plausible stages from the taxonomy, collects focused initial evidence, checks severity/escalation requirements, and orders ordinary work by priority. It produces a handoff record. It does not assert a root cause, and the priority heuristic must not override severity or mandatory response.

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
The release may also have changed chunking, rebuilt the index, altered a filter, or changed candidate limits; correlation is not causation. Form competing hypotheses and run focused checks that isolate the suspected mechanism, for instance document and query representations produced by incompatible model versions. Evidence of reproducibility, expected intermediate differences, and ruled-out alternatives supports causality. Record limits when isolation isn't possible.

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
A useful check states the evidence collected, which hypothesis it tests, what would support or weaken it, what must remain comparable, and its type. Observational checks inspect existing evidence; comparative checks compare artifacts or executions; controlled tests isolate a condition in an authorized test scope; interventions change the system and belong to optimization. Avoid changing multiple components during diagnosis.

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
Compare the paths: did both queries use the same transformation, and did the paraphrase lose entities or conditions? Compare lexical and dense candidate outputs for the target document, then candidate combination and ranking evidence. If the transformation dropped a concept, that supports a query-processing hypothesis; if intent is preserved but the document is missing only from the dense candidates, move to dense-retrieval evidence. Segment comparison is a diagnostic technique; formal segmentation and metrics are RET-10.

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
Two contributing causes with different confidence: a context-preservation defect (strongly supported by chunk inspection) and a candidate-generation failure to retrieve the condition chunk (established as a failure, but the mechanism is unresolved). Extraction is weakened as a hypothesis; ranking is not implicated because the chunk never entered it. Record each conclusion separately with its own confidence rather than one label for the incident.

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
Write a problem statement with observed behavior, scope, supported cause, desired and protected behavior. Change one logical variable. Reuse the existing RET-10 baseline, judgments, and evaluation set under comparable conditions. Check target behavior, protected segments, constraints independently, latency, resources, and stability; distinguish regression from noise (or classify as inconclusive). Don't create a second evaluation methodology; RET-10 owns how to measure.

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
Reject or revise. Hard acceptance gates (authorization, tenant isolation, required filtering) cannot be traded for quality gains, and aggregates dominated by general queries can hide critical-segment regressions. Define gates and segment-level criteria before running the candidate, validate constraints independently of quality metrics, and don't move criteria after seeing results. A narrower intervention for the affected segment may rescue the idea.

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
Accept (target improved, protected behavior and gates intact, evidence sufficient), revise (promising but correctable regression or cost), reject (doesn't address cause, bad side effects, unproven benefit, or a better alternative exists). Rollback is an operational action after deployment, when a regression, gate violation, or SLO breach appears. Use staged rollout, post-deployment comparison with the validated candidate, and rollback triggers. Offline results don't guarantee production behavior. Production monitoring platforms are PROD.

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
RET-10 defines how to measure and compare (metrics, judgments, baselines); RET-11 investigates why behavior occurs and what to do next; RET-12 applies diagnostics inside an integrated application without reproducing this framework. Retrieval versus generation: if the correct evidence is missing from retrieval output, investigate retrieval; if it is present but omitted or misrepresented downstream, investigate the application or generation layer. Production observability platforms are PROD.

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
