---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-02.01
  - LLM-02.02
  - LLM-02.03
  - LLM-02.04
  - LLM-02.05
  - LLM-02.06
  - LLM-02.README
concepts_tested:
  - Training objective, loss, gradients, parameters
  - Pretraining data
  - Generalization and overfitting
  - SFT, instruction tuning, preference training
  - How training shapes learned behavior
---

# Interview Set — Training and Learned Behavior (LLM-02)

> **Mode:** test · Canonical teaching remains in LLM-02  
> ML foundations (AIF-03/04), evaluation method (LLM-08), adaptation practice (LLM-09) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-02.01–06.
- Emphasizes attribution discipline and evidence limits over algorithm derivations.

---

## Q1 — Definition

### Question
Define training objective, loss, and gradient in the context of language-model training, and contrast training with inference.

### Expected Answer
The training objective defines what is being optimized; the loss quantifies mismatch under that objective on examples; gradients show how parameter changes affect the loss and drive updates. Mechanism: training typically updates parameters via optimization; inference uses fixed parameters to produce outputs, so new prompt information does not ordinarily rewrite learned weights. Trade-off/boundary: optimizer math depth belongs to AIF-04; LLM-02 owns the conceptual roles and the training/inference separation. Misconception: “Training is when it reads data; inference is when it answers.” Decision: define objective → loss → gradient → parameter update, then contrast that with inference that consumes context without updating weights.

### What the Interviewer Is Testing
Core vocabulary and training/inference separation.

### Common Weak Answer
“Training is when it reads data; inference is when it answers.”

### Canonical Lesson
- ID: `LLM-02.01`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/01-Language-Model-Training-Foundations-and-Objectives.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why does a next-token-prediction objective not fully determine a model’s behavior?

### Expected Answer
Next-token prediction specifies the direct optimization target, but realized behavior also depends on data composition, architecture, optimization choices, and inference-time context. Mechanism: capabilities can emerge from the predictive objective without being explicitly programmed, while training metrics still underdetermine application reliability. Trade-off/boundary: “what was optimized” is not identical to “what the system will do under your prompts and constraints.” Misconception: “It only predicts the next word, so it can’t do anything else,” or “It learns exactly what we intend.” Decision: treat the objective as necessary but incomplete explanation, and evaluate behavior under the deployment conditions that matter.

### What the Interviewer Is Testing
Objective vs emergent behavior.

### Common Weak Answer
“It only predicts the next word, so it can’t do anything else.” or “It learns exactly what we intend.”

### Canonical Lesson
- ID: `LLM-02.01`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/01-Language-Model-Training-Foundations-and-Objectives.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Trade-off

### Question
Dedup and filtering improve a pretraining corpus. What is the trade-off, and why can raw corpus statistics mislead?

### Expected Answer
Deduplication reduces redundant copies and filtering can remove low-quality or harmful text, but both can also delete rare, domain-critical, or minority content you still need. Mechanism: the effective training distribution is the post-processed, sampled corpus—not the raw crawl—so raw token counts and domain mix can misrepresent what the model actually saw. Trade-off/boundary: corpus metrics are useful diagnostics but do not replace model-level evaluation; track data versions and processing for reproducibility. Misconception: “More data, cleaned more aggressively, is always better.” Decision: justify dedup/filter thresholds against coverage risks, version the pipeline, and validate with held-out model evidence—not corpus dashboards alone.

### What the Interviewer Is Testing
Data-quality nuance.

### Common Weak Answer
“More data, cleaned more aggressively, is always better.”

### Canonical Lesson
- ID: `LLM-02.02`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/02-Pretraining-and-Training-Data.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — Failure Analysis

### Question
A fact appeared in the pretraining corpus, yet the model answers it wrongly. What explanations do you consider?

### Expected Answer
Corpus exposure does not guarantee learned recall or reliable elicitation. Mechanism: consider weak coverage, conflicting statements, filtering/sampling effects, and later post-training stages that reshape behavior; also consider non-training causes such as missing context, retrieval failure, decoding settings, or application logic. Trade-off/boundary: do not assert a single proven cause without evidence that distinguishes these hypotheses. Misconception: “It saw it, so the model is just broken,” or “It must be a prompt problem.” Decision: enumerate training-data and non-training hypotheses, then gather evidence that can discriminate among them before changing the model.

### What the Interviewer Is Testing
Multi-hypothesis attribution.

### Common Weak Answer
“It saw it, so the model is just broken,” or “It must be a prompt problem.”

### Canonical Lesson
- ID: `LLM-02.02`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/02-Pretraining-and-Training-Data.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q5 — Debugging

### Question
Training loss keeps falling but validation loss has started rising. What do you conclude and what do you do?

### Expected Answer
This pattern is consistent with overfitting: continued improvement on training examples without improved held-out performance. Mechanism: use validation/held-out curves for checkpoint selection and early stopping rather than training loss alone, and investigate capacity, data quality/volume, objective, and training duration. Trade-off/boundary: loss curves are diagnostic signals, not complete causal explanations or substitutes for task evaluation. Misconception: “Train longer; the loss is still going down.” Decision: stop or roll back to a better validation checkpoint, then diagnose which setup factor is driving the train/validation divergence.

### What the Interviewer Is Testing
Generalization reasoning.

### Common Weak Answer
“Train longer; the loss is still going down.”

### Canonical Lesson
- ID: `LLM-02.03`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/03-Training-Dynamics-Generalization-and-Overfitting.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q6 — Comparison

### Question
Underfitting vs overfitting: how do they differ, and why is checkpoint selection by training loss risky?

### Expected Answer
Underfitting means the model has not captured enough useful structure for the task; overfitting means training fit improves while generalization to unseen data worsens. Mechanism: they imply different investigations—capacity/objective/data sufficiency versus memorization and over-optimization—so conflating them as “the model is bad” blocks the right fix. Trade-off/boundary: selecting checkpoints by training loss ignores generalization; use relevant held-out evidence tied to the target behavior. Misconception: treating both failure modes as the same quality problem. Decision: diagnose underfit vs overfit from train vs held-out behavior, then choose checkpoints from held-out criteria.

### What the Interviewer Is Testing
Failure-pattern distinction.

### Common Weak Answer
Treating both as “the model is bad.”

### Canonical Lesson
- ID: `LLM-02.03`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/03-Training-Dynamics-Generalization-and-Overfitting.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q7 — How

### Question
What is supervised instruction tuning, and why does loss masking matter?

### Expected Answer
Instruction tuning is supervised fine-tuning on instruction–response demonstrations, typically optimizing next-token negative log-likelihood on selected target tokens. Mechanism: loss masking chooses which token positions contribute to the gradient—so masking the wrong span trains the model to reproduce prompts, ignore answers, or otherwise learn the unintended mapping. Trade-off/boundary: demonstration quality and dataset composition shape the supervision as much as the optimizer settings. Misconception: “You just feed it Q&A pairs.” Decision: define the target tokens explicitly, validate the mask on examples, and treat data composition as part of the training contract.

### What the Interviewer Is Testing
SFT mechanics at the right depth.

### Common Weak Answer
“You just feed it Q&A pairs.”

### Canonical Lesson
- ID: `LLM-02.04`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/04-Supervised-Fine-Tuning-and-Instruction-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Engineering Judgment

### Question
Stakeholders want to fine-tune so the model “knows our policies.” How do you respond?

### Expected Answer
Policy text that must stay current and authoritative is often better supplied at inference (retrieval/context) than burned into weights; SFT reshapes learned response behavior and is not a general knowledge-store API. Mechanism: fine-tuning updates parameters and can help style, format, and recurring behaviors, but it does not guarantee correct policy citation or compliance, and it can regress other skills. Trade-off/boundary: justify SFT with measurable gains over simpler alternatives and held-out evaluation; adaptation practice detail is LLM-09. Misconception: “Fine-tune it; that’s how models learn facts.” Decision: separate “need fresh external policy” from “need stable behavioral change,” then choose retrieval, SFT, or both with an eval plan.

### What the Interviewer Is Testing
Knowledge vs behavior distinction.

### Common Weak Answer
“Fine-tune it; that’s how models learn facts.”

### Canonical Lesson
- ID: `LLM-02.04`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/04-Supervised-Fine-Tuning-and-Instruction-Tuning.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q9 — Comparison

### Question
Compare SFT, RLHF with PPO, and DPO at a conceptual level.

### Expected Answer
SFT learns from demonstrated target responses under a supervised objective. Traditional RLHF commonly stacks SFT, preference collection, reward-model training, and policy optimization—PPO is one common RL algorithm in that stack, not a synonym for RLHF. Mechanism: DPO optimizes directly from chosen vs rejected pairs without the separate reward-model-plus-PPO loop in its standard formulation. Trade-off/boundary: none of these methods guarantees correct behavior everywhere; preference quality and evaluation still dominate. Misconception: “RLHF and PPO are the same thing.” Decision: distinguish demonstration learning, reward-model RL, and direct preference optimization before debating which to run.

### What the Interviewer Is Testing
Alignment-method literacy without overclaiming.

### Common Weak Answer
“RLHF and PPO are the same thing.”

### Canonical Lesson
- ID: `LLM-02.05`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/05-Preference-Based-Training-and-Alignment.md`

### Difficulty
`senior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
After preference training the model sounds more agreeable but is less accurate. What might be happening?

### Expected Answer
Preference optimization can shift the model toward what the reward/preference signal favors—often style, helpfulness tone, or agreeableness—even when that conflicts with factual accuracy. Mechanism: reward misspecification means the proxy imperfectly represents the true goal; reward hacking means the policy exploits the proxy’s weaknesses. Trade-off/boundary: preference labels are noisy supervision, so independent factual evaluation and runtime controls remain necessary. Misconception: “Humans liked it, so it’s better.” Decision: treat preference-win rates as incomplete evidence and require accuracy/regression checks before calling the adaptation a success.

### What the Interviewer Is Testing
Reward-signal risks.

### Common Weak Answer
“Humans liked it, so it’s better.”

### Canonical Lesson
- ID: `LLM-02.05`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/05-Preference-Based-Training-and-Alignment.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
A new fine-tuning round improved the target task but a previously solid behavior got worse. How do you reason about it?

### Expected Answer
Later training stages can overwrite or reshape behavior established earlier, so a target-task gain can coincide with behavioral regression elsewhere. Mechanism: treat the regression as a testable hypothesis—compare against explicit prior acceptance criteria and isolate whether data mix, objective, or optimization strength drove the change. Trade-off/boundary: do not assume one proven cause or “just add more data” as the universal fix; diagnose before the next adaptation round. Misconception: “Retrain with more data until both are fixed.” Decision: add regression suites for protected behaviors and gate releases on both target improvement and non-regression.

### What the Interviewer Is Testing
Regression awareness across stages.

### Common Weak Answer
“Retrain with more data until both are fixed.”

### Canonical Lesson
- ID: `LLM-02.06`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/06-How-Training-Shapes-Learned-Behavior.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Where does LLM-02 end? Route these: optimizer math, decoding settings, benchmark design, a LoRA experiment.

### Expected Answer
LLM-02 owns training stages, objectives, data influence, post-training foundations (SFT/preference), and how training shapes learned behavior. Mechanism: route optimizer/neural-net math to AIF-04; decoding and generation controls to LLM-05; evaluation methodology to LLM-08; adaptation implementation (e.g., LoRA experiments) to LLM-09; production operations to PROD; governance/data rights to ENT. Trade-off/boundary: training answers explain learned behavior—they should not absorb serving, eval design, or adaptation engineering deep dives. Misconception: answering everything under “training.” Decision: give the ownership map and stop once the question leaves stage/objective foundations into tooling or ops.

### What the Interviewer Is Testing
Ownership boundaries.

### Common Weak Answer
Answering everything under “training.”

### Canonical Lesson
- ID: `LLM-02.README`
- Path: `docs/03-LLM/LLM-02-Training-and-Learned-Behavior/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
