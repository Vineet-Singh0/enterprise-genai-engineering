---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-03.01
  - LLM-03.02
  - LLM-03.03
  - LLM-03.04
  - LLM-03.05
  - LLM-03.06
  - LLM-03.07
  - LLM-03.README
concepts_recalled:
  - Text, tokens, vocabulary, token IDs
  - Tokenization approaches and pipeline
  - BPE, WordPiece, Unigram, byte-level BPE
  - Multilingual and technical text
  - Tokenizer-model compatibility and token counting
---

# Cheatsheet — LLM-03 Tokenization and Language Representation

> **Mode:** compress · Does **not** own embeddings (LLM-04), generation (LLM-05), context budgeting (LLM-06), or chunking/indexing (RET)

## Chapter

`LLM-03` — Tokenization and Language Representation

## Core Definition

- **Tokenization:** converts text into discrete units, then token IDs, as the model’s input interface.
- **Units differ:** code points, bytes, words, token strings, token IDs, vocabulary entries are not interchangeable.
- **Token ID:** an identifier of a vocabulary entry, not a meaning and not an embedding.
- **Pipeline (conceptual):** normalization → pre-tokenization → segmentation → vocabulary lookup/ID mapping → special tokens → (later) decoding.
- **Approaches:** character, word, subword, byte-level; trade vocabulary size, sequence length, coverage, rare-word handling.
- **Algorithms:** BPE learns merges; WordPiece commonly segments by greedy longest match; Unigram scores candidate pieces; byte-level BPE merges over bytes.
- **Compatibility:** tokenizer and model must agree on the input representation; IDs only mean something under that vocabulary.
- **Token count:** a measurement under a named tokenizer and counting convention.

## Mental Model

```text
text → normalize → pre-tokenize → segment → vocab lookup → token IDs (+ special tokens)
        ↑ implementation-specific: inspect the real artifact, don't assume
IDs → decode → text (not guaranteed to restore the input exactly)
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Token IDs vs embeddings | IDs index; learned vectors are LLM-04 |
| Words vs tokens | Counts differ and depend on the tokenizer |
| Algorithm label vs artifact behavior | Exact output needs the real configuration |
| Tokenizer compatibility vs API-schema compatibility | Representation contract ≠ request format |
| Padding vs truncation | Different purposes in input construction |
| Model tokenizer vs language lexer | Token boundaries are not syntax |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Smaller units (char/byte) | Coverage, flexibility | Longer sequences |
| Whole-word vocab | Compact common words | Unseen words/identifiers |
| Subword / byte-level BPE | Balance and broad coverage | Boundaries not linguistic; text-specific efficiency gaps |
| Larger vocabulary | Fewer tokens per text | Larger input representation tables (LLM-04) |
| Changing tokenizer | Possible efficiency/coverage | Can require model-side adaptation |

## Common Failure Modes

- Estimating tokens as words × constant, then mis-sizing inputs
- Mixing tokenizer and model checkpoints or special-token conventions
- Assuming decode(encode(x)) is always the original string
- Ignoring multilingual, code, URL, or number inputs when evaluating a tokenizer
- Equating low token count with better model quality or guaranteed savings
- Comparing tokenizers on inconsistent inputs or counting policies

## Interview Traps

- “Token IDs are semantic coordinates”
- “BPE and WordPiece are the same”
- “Byte-level means one byte per token”
- “Vocabulary size alone proves compatibility”
- Teaching embedding math or context budgeting here

## High-Value Interview Questions

1. Why do token counts differ across tokenizers, and why does it matter?
2. Compare BPE, WordPiece, and Unigram at a conceptual level.
3. What breaks if you swap a tokenizer on a deployed model?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Discrete input / approaches | [`01`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/01-Language-as-Model-Input-and-Discrete-Representation.md) · [`02`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/02-Tokenization-Approaches-and-Design-Trade-offs.md) | Compressed |
| Pipeline / algorithms | [`03`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/03-Tokenizer-Pipeline-Vocabulary-and-Special-Tokens.md) · [`04`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/04-Subword-Tokenization-Algorithms.md) | Compressed |
| Languages / technical text | [`05`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/05-Tokenization-Across-Languages-and-Technical-Text.md) | Compressed |
| Compatibility / measurement | [`06`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/06-Tokenizer-Model-Compatibility-and-Input-Interface.md) · [`07`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/07-Tokenization-Efficiency-and-Practical-Inspection.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-03-Tokenization-and-Language-Representation/Readme.md) | Boundaries |

## Notes

- Embeddings → LLM-04. Generation → LLM-05. Context budgets → LLM-06. Chunking/indexing → RET. Transformers → AIF-07. Exact token outputs must be verified on the named tokenizer.
