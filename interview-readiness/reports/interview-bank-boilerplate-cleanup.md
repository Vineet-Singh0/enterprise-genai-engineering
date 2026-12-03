# Interview Bank — Boilerplate Cleanup

**Date:** 2026-12-03  
**Trigger:** Thickened Expected Answers were mostly factually grounded, but LLM/AIF/AGT/ENT had AI pad phrases that felt hallucinated.

## Removed pad patterns

- collapsing this into a slogan…
- state the claim with its mechanism…
- keep ownership boundaries explicit…
- name the check that would reverse…
- Prefer reversible evidence over labels…
- treat the claim as a contract you can test…
- Keep the explanation decision-useful…
- Ground the answer in failure modes…
- if two engineers disagree…
- Separate what this chapter owns…

## Scope

| Domain | Action |
|---|---|
| LLM (10 packs, 123 answers) | Full Expected Answer rewrite (substance, no pad) |
| AIF + AGT | Pad stripped / rewritten to question-specific |
| ENT | 17 remaining pad answers cleaned |
| RET / PROD / ENG | Already clean — untouched |

## Verification

```text
boilerplate phrase hits: 0
Expected Answers still study-length (target ~80–120)
```

## Verdict

```text
INTERVIEW EXPECTED ANSWERS — BOILERPLATE CLEANED
```

Trust bar: answers should read like strong interview responses, not padded filler.
