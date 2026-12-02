---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-02.01
  - AIF-02.02
  - AIF-02.03
  - AIF-02.04
  - AIF-02.README
concepts_recalled:
  - AI, machine learning, and deep learning relationships
  - Symbolic versus statistical approaches
  - Problem formulation, search, reasoning, and knowledge representation
  - AI problem types and system lifecycle
---

# Cheatsheet — AIF-02 AI Fundamentals

> **Mode:** compress · Does **not** own ML methodology (AIF-03), neural networks (AIF-04), embeddings (AIF-05), transformers (AIF-07), or agent/production engineering (AGT, PROD)

## Chapter

`AIF-02` — AI Fundamentals

## Core Definitions

- **AI / ML / DL:** AI is the broad field; ML learns behavior from data; DL is ML with deep neural networks.
- **Symbolic AI:** explicit symbols, facts, and rules. **Statistical AI:** behavior learned from data patterns.
- **Problem formulation:** states, actions, transitions, goal, constraints, optional objective—defined before solving.
- **Search / reasoning / knowledge representation:** explore alternatives / derive conclusions / structure information for computation.
- **Problem types:** classification, regression, clustering, ranking, recommendation, search, generation, planning.
- **Lifecycle:** define problem → requirements → data/knowledge → approach → build → evaluate → deploy → keep assessing (iterative).

## Mental Model

```text
Need → formulate (goal, constraints)
  → classify problem type
  → pick approach: rules / search / learned / hybrid
  → evaluate against full task and failure cost
  → operate and reassess
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| AI vs ML vs DL | Nested scope, not synonyms |
| Constraint vs objective | Allowed vs preferred |
| Search vs reasoning | Exploring options vs deriving conclusions |
| Prediction vs guarantee | Mandatory rules need explicit enforcement |
| Model vs system | Data, interfaces, safeguards shape outcomes |
| Newer vs better | Older approaches remain right for some problems |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Rules / symbolic | Transparency, enforceable policy | Brittle, costly to maintain |
| Learned / statistical | Handles patterns hard to specify | Data dependence, uncertainty |
| Hybrid | Combines strengths | Integration complexity |
| Richer representation | Expressive reasoning | Modeling and upkeep effort |
| Adding AI | Capability | Cost, uncertainty, operational burden |

## Common Failure Modes

- Solving the wrong formulation perfectly
- Choosing a model before defining the problem
- Letting a learned prediction enforce a mandatory rule
- Treating a demo as evidence of reliability
- Judging the model in isolation, not the whole task
- Treating deployment as the end of the lifecycle

## Interview Traps

- “AI and ML are the same thing”
- “Deep learning replaced symbolic methods”
- “More advanced technique means better solution”
- Starting to teach cross-validation or attention (other owners)

## High-Value Interview Questions

1. When would you choose rules over a learned model, or combine them?
2. What do you specify before choosing any approach?
3. Why is a good model not a good system?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| AI concepts / evolution | [`docs/02-AIF/AIF-02-AI-Fundamentals/01-AI-Concepts-and-Evolution.md`](../../../docs/02-AIF/AIF-02-AI-Fundamentals/01-AI-Concepts-and-Evolution.md) | Compressed |
| Symbolic / statistical | [`docs/02-AIF/AIF-02-AI-Fundamentals/02-Symbolic-and-Statistical-AI.md`](../../../docs/02-AIF/AIF-02-AI-Fundamentals/02-Symbolic-and-Statistical-AI.md) | Compressed |
| Search / reasoning / KR | [`docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md`](../../../docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md) | Compressed |
| Problem types / lifecycle | [`docs/02-AIF/AIF-02-AI-Fundamentals/04-AI-Problem-Types-and-System-Lifecycle.md`](../../../docs/02-AIF/AIF-02-AI-Fundamentals/04-AI-Problem-Types-and-System-Lifecycle.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-02-AI-Fundamentals/Readme.md`](../../../docs/02-AIF/AIF-02-AI-Fundamentals/Readme.md) | Boundaries |

## Notes

- Learning from data and evaluation → AIF-03. Neural training → AIF-04. Agent planning and tool use → AGT. Deployment and monitoring → PROD.
