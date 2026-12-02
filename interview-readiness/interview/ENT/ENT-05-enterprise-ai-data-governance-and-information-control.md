---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-05.01
  - ENT-05.02
  - ENT-05.03
  - ENT-05.README
concepts_tested:
  - AI data ownership, stewardship and classification
  - Provenance, lineage, quality, authority and trust
  - Usage, retention and information handling constraints
---

# Interview Set — Enterprise AI Data Governance & Information Control (ENT-05)

> **Mode:** test · Canonical teaching remains in ENT-05  
> Security/access (ENT-04), retrieval (RET), production mechanisms (PROD) referenced only.

## Source Note

- Adapted/deepened from ENT-05 lesson themes and the information-lifecycle model.
- Scenarios are hypothetical; no fabricated enterprise metrics.

---

## Q1 — Definition

### Question
Distinguish information owner, steward and technical custodian.

### Expected Answer
Owner: accountable for governing the information. Steward: operationalizes governance expectations (quality, definitions, handling). Technical custodian: operates the systems that store or process it. The custodian is not automatically the owner; who hosts data does not determine who answers for it. Responsibility (a duty) and accountability (answering for fulfillment) should also be kept separate.

### What the Interviewer Is Testing
Core responsibility vocabulary.

### Common Weak Answer
“The team that runs the database owns the data.”

### Canonical Lesson
- ID: `ENT-05.01`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/01-AI-Data-Ownership-Stewardship-and-Classification.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do AI systems make information ownership and classification more pressing?

### Expected Answer
AI systems consume, transform and generate information across many sources and downstream uses, creating derived and AI-generated content whose responsibility is otherwise unclear. Classification drives use, handling and retention decisions; without owners and classes, those decisions have no basis. Information moves across stages (source, processed, derived, AI-generated, downstream), each with potentially different responsibilities.

### What the Interviewer Is Testing
Motivation tied to AI-specific information flow.

### Common Weak Answer
“It's required by policy.”

### Canonical Lesson
- ID: `ENT-05.01`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/01-AI-Data-Ownership-Stewardship-and-Classification.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
An AI assistant generates a customer-risk summary used by other teams. Who is responsible for that derived information?

### Expected Answer
Responsibility must be assigned explicitly, not assumed. Source owners remain accountable for source information and its constraints; the team or capability that produces and publishes the derived summary needs an owner and steward for the derived artifact, including quality, use constraints, handling and retention. Derived information inherits relevant source constraints but also needs its own evaluation. The enterprise should avoid “nobody owns AI output.”

### What the Interviewer Is Testing
Responsibility for derived and AI-generated information.

### Common Weak Answer
“The model provider is responsible.”

### Canonical Lesson
- ID: `ENT-05.01`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/01-AI-Data-Ownership-Stewardship-and-Classification.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q4 — Comparison

### Question
Distinguish authority, provenance, lineage, quality and trust.

### Expected Answer
Authority: which source should govern when sources conflict. Provenance: where the information originated. Lineage: how it moved and changed. Quality: whether it satisfies requirements for the intended use. Trust: how much confidence is justified for that use. Provenance confidence is not trust; quality is not quality evidence; freshness is not authority.

### What the Interviewer Is Testing
Precise distinctions rather than a blended “data quality.”

### Common Weak Answer
“They all mean the data is good.”

### Canonical Lesson
- ID: `ENT-05.02`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
Two documents in the knowledge base give conflicting policy answers; one is newer and ranks higher in retrieval. How should the enterprise decide which governs?

### Expected Answer
Authority is determined by governance, not retrieval rank or recency. Identify the authoritative source and owner, assess provenance and lineage (is the newer document an approved revision or a copy?), and define handling for conflicts. Retrieval relevance is not governance authority. Retrieval ranking mechanics belong to RET; here the question is which source the enterprise recognizes as governing.

### What the Interviewer Is Testing
Authority vs availability/freshness/relevance.

### Common Weak Answer
“Use the most recent document.”

### Canonical Lesson
- ID: `ENT-05.02`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
An AI-generated summary is re-ingested into a corpus and later cited as a source. What governance failures does this reveal?

### Expected Answer
Loss of provenance and lineage (generated content treated as source), no distinction between authoritative and derived artifacts, and assumed trust (“AI-generated ≠ trustworthy”). Risk: circular reinforcement of errors with untraceable origin. Controls: label derived content, preserve lineage, define whether derived artifacts may become sources, and require trust evidence for the intended use.

### What the Interviewer Is Testing
Derived-information governance.

### Common Weak Answer
“Improve the model so it summarizes better.”

### Canonical Lesson
- ID: `ENT-05.02`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Why

### Question
Why is “fitness for intended use” central to AI information quality?

### Expected Answer
Quality is relative to purpose: information adequate for exploratory summarization may be inadequate for a consequential decision. Governance defines the quality requirements per use, gathers evidence (quality evidence is not the same as quality), and ties trust to that use. The same data may be fit for one capability and unfit for another.

### What the Interviewer Is Testing
Use-relative quality and evidence.

### Common Weak Answer
“Quality means no missing values.”

### Canonical Lesson
- ID: `ENT-05.02`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/02-AI-Data-Provenance-Lineage-Quality-and-Trust.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Comparison

### Question
How does “permitted use” differ from “access permission,” and what is secondary use?

### Expected Answer
Access permission (ENT-04) says who may reach information; permitted use says for which purposes and under what conditions it may be used. Secondary use is use beyond the original purpose—including reuse for AI training, embedding, summarization or sharing—and needs explicit governance review. Being able to read data does not authorize using it for any AI purpose.

### What the Interviewer Is Testing
Use constraints vs access control.

### Common Weak Answer
“If the team can read it, they can use it.”

### Canonical Lesson
- ID: `ENT-05.03`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — How

### Question
How should constraints propagate when source information is transformed by an AI workflow?

### Expected Answer
Existing constraints carry forward into derived information, and the derivation gets a new evaluation: transformation may reduce, change or add sensitivity. Constraint propagation plus new evaluation determines the derived artifact's classification, permitted use, handling and retention. Silently dropping constraints during summarization, embedding or sharing is a governance gap.

### What the Interviewer Is Testing
Constraint propagation to derived information.

### Common Weak Answer
“Summaries are new content, so no constraints.”

### Canonical Lesson
- ID: `ENT-05.03`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
What are the trade-offs in setting retention for prompts, outputs and derived artifacts?

### Expected Answer
Longer retention supports audit, reuse, investigation and quality evidence; it increases exposure, may conflict with purpose limits or obligations, and keeps outdated content alive. Shorter retention reduces exposure but removes evidence. Define retention by purpose/obligation, trigger and review point, then continue, restrict or retire with disposition. Logging exposure controls are ENT-04.

### What the Interviewer Is Testing
Purpose-driven retention reasoning.

### Common Weak Answer
“Keep everything in case we need it.”

### Canonical Lesson
- ID: `ENT-05.03`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Engineering Judgment

### Question
A team wants to reuse customer-service transcripts to power a new internal AI assistant. What information-governance questions must be answered?

### Expected Answer
Ownership and classification of the transcripts; original purpose versus the new purpose (secondary use) and who may approve it; constraints that must propagate; quality and authority fitness for the new use; handling and sharing limits for derived outputs; retention for transcripts and derived artifacts. Access entitlements are ENT-04; decision authority is ENT-02; risk of the new use is ENT-03.

### What the Interviewer Is Testing
Structured governance reasoning without sprawl.

### Common Weak Answer
“Anonymize it and proceed.”

### Canonical Lesson
- ID: `ENT-05.03`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/03-AI-Data-Usage-Retention-and-Information-Handling-Constraints.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
How do you separate ENT-05 from ENT-04, ENT-06, RET and generic data-engineering answers?

### Expected Answer
ENT-05: information meaning, responsibility, authority, trust, permitted use, handling and retention. ENT-04: who/what may access and how security/privacy controls are governed. **ENT-06** owns enterprise integration/platform and Control Architecture—how governed information is routed, registered, and hooked into enterprise systems—not the information-authority rules themselves. RET: how retrieval is engineered. ENG/PROD: storage and pipeline mechanisms. Anchor in the information-governance question; avoid database, catalog-tool or generic compliance tangents.

### What the Interviewer Is Testing
Boundary discipline including ENT-05 ↔ ENT-06 (information authority vs integration).

### Common Weak Answer
“Data governance is the data catalog and access policy.” / Collapsing information authority into platform integration.

### Canonical Lesson
- ID: `ENT-05.README`
- Path: `docs/07-ENT/ENT-05-Enterprise-AI-Data-Governance-and-Information-Control/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
