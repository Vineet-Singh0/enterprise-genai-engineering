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
The objective defines what is optimized; loss measures mismatch under that objective; gradients indicate how parameter changes affect the loss, and optimization uses them to update parameters. Training normally updates parameters; inference normally uses them unchanged, so supplying new information at inference does not ordinarily update learned weights. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Training is when it reads data; inference is when it answers. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
The objective defines what is directly optimized, but behavior also depends on data, architecture, optimization, and inference context. Training can yield capabilities without guaranteeing reliability in every situation. Training metrics are necessary but insufficient evidence of application quality. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It only predicts the next word, so it can’t do anything else.” or “It learns exactly what we intend. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Deduplication reduces redundancy and filtering can improve quality, but both can unintentionally remove useful content. Effective training data can differ from the raw corpus after preprocessing, filtering, and sampling. Corpus metrics make properties visible but do not replace model-level evaluation; track data versions and processing for reproducibility. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “More data, cleaned more aggressively, is always better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Exposure does not guarantee learned capability or reliable recall. Consider data quality, duplication or coverage issues, conflicting examples, and the effect of later training stages. Also rule out non-training causes: missing context, retrieval, generation settings, or app logic. Avoid asserting a single proven cause without evidence. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It saw it, so the model is just broken, or “It must be a prompt problem. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
This pattern is consistent with overfitting: better fit to training examples without better unseen-data performance. Use held-out evidence, checkpoint selection, and early stopping rather than training loss alone, and investigate capacity, data, objective, and duration. Curves are diagnostic signals, not complete explanations. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Train longer; the loss is still going down. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Underfitting means not enough useful patterns captured for the task; overfitting means improved training fit that does not carry to unseen data. They require different investigation of the setup. Selecting checkpoints by training loss ignores generalization; use relevant held-out evidence. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Treating both as “the model is bad. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Instruction tuning is SFT on instruction–response demonstrations, commonly with next-token negative log-likelihood over selected target tokens. Loss masking controls which positions contribute to the objective, so a wrong mask changes what the model is trained to reproduce and must be validated. Demonstration quality and composition directly shape the supervision. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “You just feed it Q&A pairs. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Retrieval supplies external information; SFT updates parameters to shape learned behavior; they address different problems and can be combined. Fine-tuning should be justified by measurable improvement over simpler alternatives, with held-out evaluation, and it does not guarantee correctness or compliance. Adaptation practice detail lives in LLM-09. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Fine-tune it; that’s how models learn facts. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
SFT learns from demonstrated target responses. Traditional RLHF commonly combines SFT, preference collection, reward-model training, and policy optimization (PPO is one such algorithm). DPO optimizes chosen vs rejected responses directly, without the separate reward-model-plus-PPO loop in its standard formulation. None guarantees correct behavior everywhere. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “RLHF and PPO are the same thing. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Reward models approximate preference patterns and can misrepresent the intended goal (reward misspecification); optimization can exploit the reward (reward hacking), amplifying its weaknesses. Preference labels are imperfect supervision. Independent evaluation must test whether objective gains translate into desired behavior, and runtime controls remain necessary. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Humans liked it, so it’s better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Later training stages can change behavior established earlier; adaptation can improve one task while weakening another (behavioral regression). Treat it as a hypothesis to test using regression checks against explicit acceptance criteria. Diagnose the source before changing model or system, and don’t assume one proven cause. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Retrain with more data until both are fixed. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
LLM-02 owns training stages, objectives, post-training foundations, and how training influences behavior. Neural-network optimization → AIF-04; decoding/generation → LLM-05; evaluation methodology → LLM-08; adaptation implementation → LLM-09; production operations → PROD; governance and data rights → ENT. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Answering everything under “training. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
