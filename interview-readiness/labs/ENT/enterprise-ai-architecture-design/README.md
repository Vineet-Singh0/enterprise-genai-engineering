---
artifact_type: lab
mode: apply
lab_id: LAB-13
type: design
domains: [ENT, LLM, RET, AGT, PROD]
canonical_lessons:
  primary: [ENT-01.01, ENT-01.02, ENT-02.01, ENT-06.01, ENT-06.02, ENT-09.01]
  supporting: [ENT-03.01, ENT-04.01, ENT-05.01, ENT-07.01, ENT-08.01]
  reference_only: [PROD-12.README, AGT-12.README, LLM-10.README, RET-12.README]
concepts_applied:
  - Enterprise capability and operating-model boundaries
  - Control architecture vs infrastructure control plane
  - Governance / security / data / resilience decision rights
  - Provider and criticality trade-offs
difficulty: advanced
estimated_time: 1.5-3 hours
execution_modes: [design-scenario]
project_story_candidate: true
---

# LAB-13 — Enterprise AI Architecture Design

> **Mode:** apply (scenario) · **Not a runnable coding lab** · Canonical teaching remains in `docs/`

## Goal

Produce an architecture decision package for an enterprise AI capability under conflicting constraints. Reward justified trade-offs — not one “correct” diagram.

## Concepts Applied

Architecture ≠ governance · risk ≠ criticality · information authority ≠ platform integration.

## Learning Objectives

Demonstrate enterprise judgment across capability boundaries, operating model, security/privacy, data, provider strategy, reliability, and economics.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| ENT | primary — architecture / operating model / economics |
| LLM/RET/AGT/PROD | supporting system reality (do not re-teach) |

Primary: ENT-01.01/01.02, ENT-02.01, ENT-06.01/06.02, ENT-09.01.

## Prerequisites

ENT-01 · ENT-02 · ENT-06 · familiarity with prior labs as system examples.

## Difficulty

`advanced`

## Estimated Time

`1.5–3 hours`

## Scenario Brief

**Acme Global** wants an employee assistant that can:

- answer HR/policy questions (RAG over internal docs);
- open/update tickets via tools;
- draft customer emails for support agents;
- escalate high-risk actions (refunds > $500, access changes) to humans.

Constraints:

- sensitive HR + customer data (residency + retention rules);
- multiple model providers allowed, but legal wants exit options;
- 99.9% availability target for ticket triage; lower criticality for email drafts;
- cost ceiling: $40k/month inference + platform;
- regulated markets require audit trails for approvals;
- existing IdP/SSO and SIEM must integrate;
- platform team owns shared AI gateway; business units own prompts/use-cases.

Stakeholders disagree: Security wants hard allowlists; Growth wants fast autonomy; Finance wants single cheap provider.

## Deliverables

Learner submits `artifacts/decision-record.json` (see schema below) plus a short architecture sketch (`artifacts/architecture-sketch.txt`).

### decision-record.json schema

```json
{
  "requirements": ["..."],
  "non_goals": ["..."],
  "capability_boundaries": {"owned_by_platform": [], "owned_by_business": []},
  "architecture": {"components": [], "trust_boundaries": []},
  "operating_model": {"decision_rights": []},
  "security_privacy": {"controls": []},
  "data_governance": {"systems_of_record": [], "retention": ""},
  "model_provider_strategy": {"primary": "", "fallback": "", "exit_plan": ""},
  "integration": {"idp": "", "ticket_system": "", "gateway": ""},
  "reliability": {"tiers": []},
  "economics": {"monthly_budget_usd": 0, "cost_drivers": []},
  "trade_offs": [{"decision": "", "options": [], "choice": "", "rationale": ""}],
  "risks": [{"risk": "", "mitigation": ""}],
  "residual_risks": ["..."]
}
```

## Required Decisions

1. What is in/out of the shared AI platform vs business-owned apps?
2. Where do RAG, tools/agents, and human approval sit?
3. Single-provider vs multi-provider — with exit plan.
4. Criticality tiers and reliability targets per capability.
5. Who approves high-risk actions (role), and what is audited?
6. Data residency / retention / logging boundaries.
7. Cost controls (budgets, caching, model routing).

## Constraints

Do **not** invent enterprise policy IDs. Do **not** re-teach RET/AGT/PROD chapters — reference them.

## Worked Reasoning (example direction — not the only answer)

A coherent answer often:

- places retrieval + tool gateway behind a platform control plane;
- keeps approval before side effects (LAB-05 intuition) as an enterprise control point;
- separates “assistant draft” (lower criticality) from “ticket mutation” (higher);
- avoids equating SSO with data governance.

## Evaluation Rubric

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Requirements | missing/vague | partial | prioritized + explicit non-goals |
| Architecture | spaghetti / no boundaries | some components | coherent trust + capability boundaries |
| Ownership | collapsed into one team | mostly clear | platform vs business rights explicit |
| Security/privacy | ignored | checklist only | controls mapped to risks |
| Data | unspecified | partial SoR | SoR + retention/residency reasoning |
| Model/provider | single default no exit | some strategy | primary/fallback/exit justified |
| Integration | ignored | named systems | interface/ownership clear |
| Reliability | one SLA for all | some tiers | criticality-tied tiers |
| Economics | ignored | budget only | drivers + controls |
| Trade-offs | none | listed | options + choice + rationale |
| Failure analysis | none | generic | realistic failure consequences |
| Governance | confused with architecture | partial | decision rights / oversight clear |

**Passing lab-scale bar:** score ≥ 16/24 on a completed artifact, with no dimension at 0 for Architecture, Ownership, Security/privacy, Trade-offs.

## Common Weak Approaches

- Collapsing architecture into a governance checklist
- Re-teaching RAG/agent internals instead of placing control points
- “Just use one vendor everywhere” with no exit plan
- One availability target for all capabilities
- Approval after irreversible side effects

## Interview Questions

1. Architecture ≠ governance — give an example from your design.
2. Risk ≠ criticality — map two capabilities differently.
3. Where does ENT stop and PROD/AGT begin in your diagram?

## Setup

No third-party packages. Python ≥3.10 optional for the rubric helper only.

## Dependencies

stdlib only (`requirements.txt`).

## Implementation Steps

1. Read the scenario and constraints.
2. Draft capability boundaries (platform vs business).
3. Fill `artifacts/decision-record.json` using the schema.
4. Sketch trust boundaries in `artifacts/architecture-sketch.txt`.
5. Self-score with the rubric; ensure critical dimensions ≠ 0.

## How to Run

```bash
cd interview-readiness/labs/ENT/enterprise-ai-architecture-design
uv run --python 3.12 python run_tests.py
```

Tests validate the **example** artifact and rubric helper — not “the one correct architecture.”

## Expected Behavior

Example artifact passes schema checks and the lab-scale rubric bar (≥16/24, critical dims > 0).

## Failure Modes

Weak approaches listed above; schema/rubric helper will fail incomplete artifacts.

## Limitations

Design judgment lab; no runtime system.

## Extensions

Map LAB-01…07 systems explicitly onto your control points.

## Cleanup / Reset

None.

## Ownership Reminder

Applies ENT design judgment; canonical teaching remains in ENT lessons.
