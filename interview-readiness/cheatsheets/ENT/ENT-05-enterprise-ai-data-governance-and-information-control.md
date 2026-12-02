---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-05.01
  - ENT-05.02
  - ENT-05.03
  - ENT-05.README
concepts_recalled:
  - AI data ownership, stewardship and classification
  - Provenance, lineage, quality, authority and trust
  - Usage, retention and information handling constraints
---

# Cheatsheet — ENT-05 Enterprise AI Data Governance & Information Control

> **Mode:** compress · Does **not** own access/authorization governance (ENT-04), retrieval engineering (RET), database/data engineering (ENG), or production mechanisms (PROD)

## Chapter

`ENT-05` — Enterprise AI Data Governance and Information Control

## Core Definition

- **Ownership:** who is accountable for governing the information. **Stewardship:** who operationalizes governance expectations. **Technical custodian:** operates the store—not automatically the owner.
- **Classification:** categorizing information by governance requirements.
- **Authority:** which source should govern when sources conflict. **Provenance:** where it originated. **Lineage:** how it moved and changed.
- **Quality:** fitness for the intended use. **Trust:** justified confidence for *this* use.
- **Usage constraint:** conditions under which information may be used, including secondary use. **Handling:** storage, transfer, transformation, sharing. **Retention:** how long and why; review then continue / restrict / retire.
- **Derived / AI-generated information:** new information that needs its own responsibility and handling, while inheriting source constraints.

## Mental Model

```text
WHO responsible?   ownership → stewardship → classification
WHAT to trust?     authority → provenance → lineage → quality → trust
WHAT allowed?      permitted use → handling → retention → review/retire
```

Information flow: `source → acquisition → transformation → AI processing → derived → AI output → downstream use → retention/retirement`

## Key Distinctions

| Keep separate | Why |
|---|---|
| Owner vs steward vs custodian | Accountable ≠ operational ≠ technical |
| Authority vs availability / freshness / retrieval relevance | Retrievable ≠ governing |
| Provenance vs lineage | Origin ≠ transformation path |
| Quality vs quality evidence vs trust | Property ≠ proof ≠ justified confidence |
| Access permission vs permitted use | Can read ≠ may use for this purpose |
| Source constraint vs derived-artifact constraint | Constraints propagate but derived items need new evaluation |
| AI-generated vs trustworthy | Fluent output carries no authority by default |
| ENT-05 information governance vs ENT-04 authorization | Meaning/use/retention ≠ who may access |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Strict classification and use limits | Clear boundaries | Friction, over-classification |
| Rich lineage capture | Traceability, trust evidence | Cost, partial coverage |
| Single authoritative source | Consistency | Staleness, single dependency |
| Long retention | Audit, reuse | Exposure, outdated obligations |
| Reusing information for new AI purposes | Value | Secondary-use violations |

## Common Failure Modes

- Ownership assumed from whoever hosts the data
- Retrieved, recent or popular source treated as authoritative
- Lineage lost after transformation or summarization; unknown source of an answer
- AI-generated summaries re-ingested as if they were source truth
- Constraints dropped when information is copied, embedded or derived
- Retention undefined for prompts, outputs and derived artifacts

## Interview Traps

- “Data governance = data catalog + access control.”
- “Freshest document wins.”
- “Quality is high, so trust is automatic.”
- Teaching vector search or pipeline tooling instead of governance
- Collapsing into generic corporate data-compliance language

## High-Value Interview Questions

1. Authority vs freshness vs relevance—how do you resolve conflicting sources?
2. What happens to usage constraints when information is transformed into AI-derived content?
3. Who owns AI-generated information?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Ownership / stewardship / classification | [`docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/01-AI-Data-Ownership-Stewardship-and-Classification.md`](../../../docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/01-AI-Data-Ownership-Stewardship-and-Classification.md) | Compressed |
| Authority / provenance / lineage / quality / trust | [`docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md`](../../../docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md) | Compressed |
| Usage / retention / handling | [`docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md`](../../../docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/Readme.md`](../../../docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/Readme.md) | Boundaries |

## Notes

- Decision rights → ENT-02. Risk → ENT-03. Access/privacy controls → ENT-04. Integration/Control Architecture → ENT-06. Providers → ENT-07. Retrieval engineering → RET-01 / RET-02. Production mechanisms → PROD-05 / PROD-09.
