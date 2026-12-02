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
Text can be Unicode code points encoded as bytes. Words are linguistic units; tokens are tokenizer-defined units. A vocabulary holds entries, each associated with an identifier; a token ID identifies an entry. Boundaries and counts depend on the tokenizer. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “A token is basically a word or a piece of a word, and the ID is its meaning. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Token IDs identify vocabulary entries; their numeric values and distances do not express meaning. Learned vector representations are a separate step owned by LLM-04. Treating IDs as semantic coordinates is the classic error. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “IDs close together mean similar tokens. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Character/byte-oriented units give broad coverage but longer sequences. Word-level is compact for known words but struggles with unseen words and identifiers. Subword balances reusable pieces, vocabulary size, and sequence length. Byte-level can combine with subword grouping. Evaluate vocabulary size, sequence length, coverage, and rare-word handling together; boundaries need not be linguistic. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Subword is just better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Normalization prepares input; pre-tokenization sets initial boundaries; segmentation produces token units; vocabulary lookup maps to IDs; special tokens add structural information per the model interface; padding/truncation shape the constructed sequence. Decoding reconstructs text by tokenizer-specific rules and may not restore the original exactly. Implementations differ—inspect the real tokenizer. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Split on spaces, look up numbers. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
BPE builds units through learned merges. WordPiece learns a vocabulary under its objective; common inference uses greedy longest-match-first. Unigram learns scores over candidate pieces and selects a high-scoring segmentation (sampling optional in some implementations). Byte-level BPE applies BPE-style merging to a byte-oriented start; a token need not equal one byte. An algorithm label does not fully determine a specific artifact’s output. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “They’re all the same subword idea. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Language, script, training data, vocabulary, and implementation interact; examine Unicode code points vs bytes vs grapheme clusters, normalization, whitespace/punctuation, mixed or transliterated text. Evaluate representative, stratified data. High count signals representation inefficiency; it does not establish poor language understanding. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “That language is just bad in the model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Numbers, URLs, identifiers, and source code are structured text, not prose; a model tokenizer is not a programming-language lexer, so boundaries may not match syntax. Build dedicated, stratified test cases rather than hand-picked examples, and separate efficiency from model quality. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Tokenizers handle code like any other text. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Token IDs only have meaning under the relevant vocabulary and model input contract; a tokenizer must agree with the model’s expected representation. Not every change requires retraining, but changes to input representation can require coordinated model-side adaptation. Validate artifacts, special-token/padding/mask conventions, representative inputs, and downstream behavior before deploying. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Just re-tokenize the data; vocab size is similar so it works. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Tokenizer compatibility is distinct from API-schema compatibility: tokenizer and model artifacts, configs, and input construction should be managed together. Check tokenizer artifact/version, special tokens, padding/truncation, and mask conventions against the model; run representative input tests and behavioral comparison. Record identities to reproduce discrepancies. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “The schema didn’t change, so the tokenizer is irrelevant. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Counts depend on the tokenizer, configuration, and counting convention, so measure with the named tokenizer rather than words × constant. Fair comparison uses consistent inputs and counting policies, reports distributions plus diagnostic examples, and records artifacts, environment, and configuration for reproducibility. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: About 1.3 tokens per word, usually. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Fewer tokens does not automatically mean better quality or guaranteed operational savings; token count measures representation efficiency, and sequence length is one factor among others. LLM-03 owns how counts arise from the tokenizer; budgeting and context-management strategies using those counts belong to LLM-06. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Fewer tokens is always cheaper and better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
None as primary topics. Vector geometry → LLM-04; decoding → LLM-05; context budgeting → LLM-06; chunking and indexing → RET. LLM-03 owns tokenization approaches, pipeline, algorithms, vocabulary/special tokens, linguistic variation, compatibility, and inspection. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Claiming all “text handling” as tokenization. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Boundary hygiene.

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
