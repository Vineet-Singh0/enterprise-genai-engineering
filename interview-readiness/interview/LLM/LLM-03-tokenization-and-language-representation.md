---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-03.01
  - LLM-03.02
  - LLM-03.03
  - LLM-03.04
  - LLM-03.05
  - LLM-03.06
  - LLM-03.07
  - LLM-03.README
concepts_tested:
  - Text, tokens, vocabulary, token IDs
  - Tokenization approaches and pipeline
  - BPE, WordPiece, Unigram, byte-level BPE
  - Multilingual and technical text
  - Tokenizer-model compatibility and token counting
---

# Interview Set — Tokenization and Language Representation (LLM-03)

> **Mode:** test · Canonical teaching remains in LLM-03  
> Embeddings (LLM-04), generation (LLM-05), context budgeting (LLM-06), retrieval chunking (RET) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-03.01–07.
- No invented token outputs: exact tokenization must be verified on a named tokenizer and configuration.

---

## Q1 — Definition

### Question
Distinguish characters, bytes, words, tokens, token IDs, and vocabulary entries.

### Expected Answer
Text is Unicode code points typically stored as bytes; words are linguistic units; tokens are whatever units a specific tokenizer defines. Mechanism: a vocabulary lists discrete entries, each mapped to a token ID used as the model’s discrete input index—IDs identify entries, they do not carry meaning by themselves. Trade-off/boundary: boundaries and counts are tokenizer- and configuration-dependent, so “token ≈ word” is only a rough intuition. Misconception: “A token is basically a word or a piece of a word, and the ID is its meaning.” Decision: name each layer separately and refuse to treat IDs as semantic features before the embedding stage (LLM-04).

### What the Interviewer Is Testing
Representation-layer vocabulary.

### Common Weak Answer
“A token is basically a word or a piece of a word, and the ID is its meaning.”

### Canonical Lesson
- ID: `LLM-03.01`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/01-Language-as-Model-Input-and-Discrete-Representation.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why are token IDs not embeddings, and where does that boundary sit?

### Expected Answer
Token IDs are discrete vocabulary indices; their numeric values and arithmetic distances do not encode meaning. Mechanism: learned continuous vectors that represent tokens are produced later by an embedding lookup—owned by LLM-04—not by the ID assignment itself. Trade-off/boundary: LLM-03 stops at discrete representation and tokenizer contracts; semantic geometry begins after embedding. Misconception: “IDs close together mean similar tokens.” Decision: treat ID proximity as meaningless and place any similarity discussion after confirming the embedding matrix and representation space.

### What the Interviewer Is Testing
LLM-03 vs LLM-04 boundary.

### Common Weak Answer
“IDs close together mean similar tokens.”

### Canonical Lesson
- ID: `LLM-03.01`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/01-Language-as-Model-Input-and-Discrete-Representation.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Trade-off

### Question
Compare character-, word-, subword-, and byte-level tokenization.

### Expected Answer
Character/byte units maximize coverage but inflate sequence length; word-level stays compact on known words but breaks on OOV terms and many identifiers; subword units reuse reusable pieces to balance vocabulary size, coverage, and length. Mechanism: byte-level schemes often combine a byte-oriented base with subword merges so unknown strings remain representable. Trade-off/boundary: no scheme is universally “better”—judge vocabulary size, sequence length, coverage, and rare-word behavior together; token boundaries need not match linguistic morphology. Misconception: “Subword is just better.” Decision: choose the scheme from the workload’s coverage and length constraints, not from a default preference for subword labels.

### What the Interviewer Is Testing
Design trade-off reasoning.

### Common Weak Answer
“Subword is just better.”

### Canonical Lesson
- ID: `LLM-03.02`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/02-Tokenization-Approaches-and-Design-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
Walk through the conceptual tokenizer pipeline from text to IDs and back.

### Expected Answer
Normalization prepares text; pre-tokenization sets initial splits; segmentation produces token units; vocabulary lookup maps units to IDs; special tokens add structural markers; padding/truncation shapes the final sequence. Mechanism: decoding reverses IDs to text under tokenizer-specific rules and may not restore the original string exactly (normalization, spaces, special tokens). Trade-off/boundary: real implementations differ—inspect the named tokenizer rather than assuming a space-split mental model. Misconception: “Split on spaces, look up numbers.” Decision: narrate the full pipeline and verify each stage against the actual tokenizer artifact before debugging model behavior.

### What the Interviewer Is Testing
Pipeline clarity and implementation humility.

### Common Weak Answer
“Split on spaces, look up numbers.”

### Canonical Lesson
- ID: `LLM-03.03`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/03-Tokenizer-Pipeline-Vocabulary-and-Special-Tokens.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Comparison

### Question
Contrast BPE, WordPiece, Unigram, and byte-level BPE.

### Expected Answer
BPE learns merge operations that build larger units from smaller ones. WordPiece learns a vocabulary under its training objective and commonly decodes with greedy longest-match-first. Unigram assigns scores to candidate pieces and selects a high-scoring segmentation (some implementations allow sampling). Mechanism: byte-level BPE starts from a byte-oriented base and applies BPE-style merges—so a “token” need not equal one byte. Trade-off/boundary: an algorithm family label does not fully determine a specific tokenizer artifact’s outputs. Misconception: “They’re all the same subword idea.” Decision: name the learning rule and segmentation rule separately, then verify behavior on the concrete tokenizer you will ship.

### What the Interviewer Is Testing
Algorithm distinctions without conflation.

### Common Weak Answer
“They’re all the same subword idea.”

### Canonical Lesson
- ID: `LLM-03.04`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/04-Subword-Tokenization-Algorithms.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
A multilingual product shows high token counts for one language. What do you investigate, and what can you not conclude?

### Expected Answer
High token counts usually mean representation inefficiency for that language/script under the current tokenizer, not proof of poor language understanding. Mechanism: investigate Unicode vs bytes vs grapheme clusters, normalization, whitespace/punctuation, mixed or transliterated text, and how the vocabulary was trained; use stratified representative samples. Trade-off/boundary: count diagnostics inform cost/context pressure; they do not by themselves establish model quality. Misconception: “That language is just bad in the model.” Decision: measure with the production tokenizer on stratified text, then decide whether the issue is tokenizer coverage, input mix, or a separate model-capability question.

### What the Interviewer Is Testing
Workload-grounded tokenizer analysis.

### Common Weak Answer
“That language is just bad in the model.”

### Canonical Lesson
- ID: `LLM-03.05`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/05-Tokenization-Across-Languages-and-Technical-Text.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q7 — Failure Analysis

### Question
Code, URLs, and identifiers behave oddly in token counts and outputs. Why treat technical text as its own category?

### Expected Answer
Code, URLs, numbers, and identifiers are structured strings, not prose, so tokenizer boundaries often cut across syntax that humans treat as atomic. Mechanism: a model tokenizer is not a programming-language lexer; it optimizes for corpus statistics, which can fragment identifiers, inflate counts, and interact badly with generation. Trade-off/boundary: separate representation efficiency from model quality, and test with dedicated stratified technical cases rather than a few cherry-picked snippets. Misconception: “Tokenizers handle code like any other text.” Decision: add technical-text fixtures to tokenizer inspection and treat surprising splits as expected until proven otherwise for that artifact.

### What the Interviewer Is Testing
Technical-text tokenization awareness.

### Common Weak Answer
“Tokenizers handle code like any other text.”

### Canonical Lesson
- ID: `LLM-03.05`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/05-Tokenization-Across-Languages-and-Technical-Text.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q8 — Engineering Judgment

### Question
Someone proposes swapping to a “more efficient” tokenizer for a deployed model. What is your response?

### Expected Answer
Token IDs are meaningful only under the vocabulary and input contract the model was trained or adapted for. Mechanism: swapping a tokenizer can remap strings to different IDs even at similar vocabulary size, breaking the embedding-row correspondence unless the model side is coordinated. Trade-off/boundary: not every packaging change requires retraining, but any change to input representation needs artifact checks, special-token/padding/mask validation, and behavioral regression before deploy. Misconception: “Just re-tokenize the data; vocab size is similar so it works.” Decision: refuse the swap until tokenizer–model identity is proven compatible on representative inputs.

### What the Interviewer Is Testing
Compatibility risk awareness.

### Common Weak Answer
“Just re-tokenize the data; vocab size is similar so it works.”

### Canonical Lesson
- ID: `LLM-03.06`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/06-Tokenizer-Model-Compatibility-and-Input-Interface.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q9 — Debugging

### Question
After a dependency update, outputs degrade though the API schema is unchanged. How could tokenizer compatibility be involved?

### Expected Answer
API schema stability does not imply tokenizer–model contract stability. Mechanism: a dependency bump can change tokenizer artifacts, special tokens, padding/truncation, or mask construction while leaving request JSON fields unchanged—so the model receives different ID sequences for the “same” text. Trade-off/boundary: pin and record tokenizer/model identities together; compare encodings and outputs on representative fixtures before blaming the model weights. Misconception: “The schema didn’t change, so the tokenizer is irrelevant.” Decision: diff tokenizer versions and encode/decode fixtures first, then escalate only if the discrete input contract is unchanged.

### What the Interviewer Is Testing
Artifact-level debugging.

### Common Weak Answer
“The schema didn’t change, so the tokenizer is irrelevant.”

### Canonical Lesson
- ID: `LLM-03.06`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/06-Tokenizer-Model-Compatibility-and-Input-Interface.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q10 — Why

### Question
Why is token count a measurement rather than an estimate, and how do you compare tokenizers fairly?

### Expected Answer
Token count is defined by a named tokenizer, configuration, and counting convention—so “words × 1.3” is an estimate that can be badly wrong for your text. Mechanism: fair comparison holds inputs and counting policy fixed, reports distributions plus diagnostic examples, and records tokenizer identity/environment for reproducibility. Trade-off/boundary: LLM-03 owns how counts arise; cost/context budgeting that consumes those counts is LLM-06. Misconception: “About 1.3 tokens per word, usually.” Decision: measure with the production tokenizer on representative corpora before using counts for capacity, cost, or latency planning.

### What the Interviewer Is Testing
Measurement discipline.

### Common Weak Answer
“About 1.3 tokens per word, usually.”

### Canonical Lesson
- ID: `LLM-03.07`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/07-Tokenization-Efficiency-and-Practical-Inspection.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q11 — Comparison

### Question
Does fewer tokens mean better, and how does LLM-03’s view of token count differ from LLM-06’s?

### Expected Answer
Fewer tokens means higher representation efficiency for that text under that tokenizer—it does not automatically mean better model quality or guaranteed operational savings. Mechanism: sequence length interacts with compute, latency, and context pressure, but quality depends on whether the units preserve useful structure for the task. Trade-off/boundary: LLM-03 explains how counts arise; LLM-06 owns budgeting and context-management strategies that consume those counts. Misconception: “Fewer tokens is always cheaper and better.” Decision: treat count as an efficiency metric, then evaluate quality and budget impact separately before optimizing the tokenizer.

### What the Interviewer Is Testing
Efficiency vs quality, and LLM-03/06 boundary.

### Common Weak Answer
“Fewer tokens is always cheaper and better.”

### Canonical Lesson
- ID: `LLM-03.07`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/07-Tokenization-Efficiency-and-Practical-Inspection.md`

### Difficulty
`senior`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
Route these: nearest-neighbor checks on vectors, decoding settings, context-window budgeting, document chunking for retrieval. Which are LLM-03?

### Expected Answer
None of those are primary LLM-03 topics. Mechanism: nearest-neighbor/vector geometry → LLM-04 (internal) or RET (retrieval); decoding → LLM-05; context-window budgeting → LLM-06; document chunking/indexing → RET. LLM-03 owns tokenization approaches, pipeline, algorithms, vocabulary/special tokens, multilingual/technical variation, compatibility, and count inspection. Trade-off/boundary: “text handling” is not a license to absorb embeddings, generation, context strategy, or retrieval design. Misconception: claiming all text-processing questions as tokenization. Decision: route each item to its owner and keep LLM-03 answers inside discrete representation contracts.

### What the Interviewer Is Testing
Boundary hygiene.

### Common Weak Answer
Claiming all “text handling” as tokenization.

### Canonical Lesson
- ID: `LLM-03.README`
- Path: `docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
