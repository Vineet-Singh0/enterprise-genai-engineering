# Batch 04 Chapter Selection

## Coverage Snapshot (pre-batch)

| Domain | Cheatsheet chapters | Interview chapters | Labs | Notes |
|---|---:|---:|---:|---|
| ENG | 2 | 2 | 0 | Batch 03 |
| AIF | 2 | 2 | 0 | Batch 03 |
| LLM | 0 | 0 | 0 (shared RET-LLM lab only) | **Unvalidated domain for compress/test** |
| RET | 4 | 4 | 1 | Phase 1A + Batch 01 |
| AGT | 4* | 4* | 1 | Phase 1B + Batch 02 (*includes combined 02/03) |
| PROD | 1 | 1 | 0 | Phase 1C |
| ENT | 0 | 0 | 0 | Not yet started |

## Selected Chapters

| Domain | Chapter | Title | Why Selected | Ownership Confidence |
|---|---|---|---|---|
| LLM | LLM-05 | Inference and Text Generation | Reviewed override; first LLM compress/test validation; generation lifecycle is high interview value; boundaries to AIF-07/PROD-03/LLM-06 explicit | reviewed |
| LLM | LLM-06 | Context Engineering and Context Constraints | Batch-03 recommended pair; explicit Scope Boundaries table; complementary to LLM-05 (input/context vs generation loop); strong RET/AGT/PROD non-ownership language | chapter README scope (explicit boundaries) |

## Rejected / Deferred (this batch)

| Domain | Chapter | Reason |
|---|---|---|
| LLM | LLM-03 | Strong candidate; deferred so batch validates generation+context pair rather than tokenization alone |
| LLM | LLM-04 | Embedding interfaces; AIF-05 already covered representation foundations—avoid adjacent duplication this batch |
| LLM | LLM-07–10 | Later; eval/optimization/selection after generation+context contract proven |
| ENG/AIF/RET/AGT/PROD/ENT | * | Out of scope for this LLM-first validation batch |
| Labs / system-design / debugging / reference | * | Not this batch |

## Decision

Batch 04 is the smallest controlled step that opens the **LLM** domain under the frozen compress/test contract, matches Batch 03’s recommended next batch, and stress-tests ownership against AIF-07 (transformers), RET (retrieval evidence), AGT (memory/orchestration), and PROD-03 (serving).
