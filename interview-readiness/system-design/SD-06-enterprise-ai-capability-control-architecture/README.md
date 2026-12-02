---
artifact_type: system-design
mode: design
sd_id: SD-06
title: Enterprise AI Capability and Control Architecture
domains: [ENT, PROD, AGT]
canonical_lessons:
  primary: [ENT-01.01, ENT-01.02, ENT-06.01, ENT-06.02, ENT-02.01]
  supporting: [ENT-03.01, ENT-04.01, ENT-09.01, PROD-12.01, AGT-12.01]
  reference_only: [ENT-07.01, ENT-08.01, PROD-03.01]
concepts_applied:
  - Capability architecture and operating model
  - Platform vs gateway vs control architecture
  - Governance risk security and resilience constraints
difficulty: advanced
estimated_time: 60-90 min
related_labs: [LAB-13]
interview_format: timed
---

# SD-06 — Enterprise AI Capability and Control Architecture

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design what is centralized vs domain-owned — and how identity, policy, routing, and governance hook in  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Architecture judgment pack** · Not a Kubernetes control-plane tutorial · Framework-free first

## Problem / Users

A large enterprise has AI features sprouting in every business unit: chatbots, RAG search, agents, vendor copilots. Symptoms:

- inconsistent authz and audit
- duplicate “platforms”
- unclear ownership when something fails
- a gateway team claiming “we *are* the AI platform”

Design the **enterprise capability + control architecture**: which capabilities exist, what is centralized vs domain-owned, and how identity/policy/routing/governance hooks work without silent semantic breakage.

**Why this is a hard interview:** vocabulary collapses under pressure — you must separate **platform vs gateway vs Control Architecture**, and separate **AGT-12 / PROD-12 / ENT** concerns for the same launch.

## Clarify with the interviewer

Ask before drawing:

1. How many domains/BUs already ship AI — greenfield or retrofit?
2. Existing SSO, policy engines, API gateways — reuse or parallel?
3. Regulated workloads? Data residency? Vendor concentration already a concern?
4. Are agents mutating systems of record, or mostly assist/retrieve?
5. Who owns budget and on-call for shared services today?
6. Success metric for the architecture — time-to-enable, audit coverage, risk reduction, cost?

**State aloud (example assumptions for this pack):**

- SSO and enterprise policy engines exist; multiple model providers possible.
- Some agents will call tools that mutate systems of record.
- Hybrid operating model is the default posture unless evidence says otherwise.
- Gateway ≠ Platform ≠ Control Architecture (say this early).

## Requirements

### Functional

- Define AI **capabilities** (assist, retrieve, act, evaluate, …) with clear boundaries.
- Choose **operating model**: centralized / federated / hybrid — with decision rights.
- Specify **platform services** vs **AI gateway** vs **Enterprise AI Control Architecture**.
- Propagate **identity/security context** across hops without blindly trusting upstream claims.
- Provide **governance hooks**: registration, usage controls, policy enforcement points.
- Map **dependencies and concentration risk** for critical capabilities.
- Publish interface contracts that cover **semantic compatibility**, not only JSON schema.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Change safety | Versioned interfaces; no silent semantic breakage |
| Auditability | Who used which capability under which policy |
| Resilience | Correlated provider failure considered via criticality tiers |
| Time-to-enable | Domains ship without rebuilding IAM each time |
| Clarity of ownership | Named owners for platform services, gateway, control policies |

## Capacity estimation

Enterprise architecture interviews still need rough scale — label assumptions.

```text
Assume:
  Domains: 8–40 product teams consuming shared AI capabilities
  Shared model access: hundreds–thousands RPM aggregate (order-of-magnitude)
  Retrieval platform: multiple corpora / tenants; ACL-sensitive QPS separate per domain
  Gateway: authn context attach + route + rate-limit — must not be the only “platform”
  Registration: dozens of new AI apps/year; policy change tickets weekly–monthly
  Eval / prompt registry: high metadata churn; storage modest vs model spend

Org capacity (often dominates):
  Central platform team throughput ≈ limiting factor for “everything centralized”
  Policy review SLA and security review queue size the real enablement bottleneck
```

**Interview move:** size **organizational throughput** (reviews, ownership, registration) alongside technical QPS. Control Architecture scales with change management as much as with RPM.

## API / Interface

Think **capability contracts**, not only HTTP cosmetics.

```text
Capability registration:
  POST /control/capabilities/{id}/register
    { owner, risk_tier, data_classes, providers[], interfaces[], oncall }

Model access (platform capability):
  POST /ai/v1/complete  (via gateway)
    headers: identity-context, policy-context, residency-requirements
    → routed provider call + usage record

Retrieval platform:
  POST /retrieve/v1/search
    { corpus_id, query, acl_context }
    → results respecting data authority; semantic version of ranking contract

Governance / usage:
  GET  /control/usage?capability=&principal=
  POST /control/policy-bindings  { capability, policy_id, enforcement_point }

Compatibility expectation (non-JSON):
  “answer groundedness contract”, “citation shape”, “abstain semantics”
  bump minor/major when meaning changes — not only when fields rename
```

Domains consume **versioned capability interfaces**; the gateway attaches context and enforces edge policy; Control Architecture coordinates registration and decision rights.

## Constraints and Assumptions

**Hard**

```text
Gateway ≠ Platform ≠ Control Architecture
Architecture coherence (AGT-12) ≠ Production readiness (PROD-12) ≠ Enterprise fit (ENT)
Risk ≠ Criticality
Control Architecture ≠ Kubernetes/infrastructure control plane
```

- Identity context must be **propagated and verified**, not merely forwarded as trusted gossip.
- Shadow AI (bypass) is a first-class failure mode to design against.

**Soft**

- Centralize what creates enterprise-wide value; keep domain ownership where local context and accountability matter.
- Prefer hybrid operating models unless scale/regulation forces a pole.

**Assumptions**

- Multiple model providers and some vendor copilots will coexist.
- Information governance depth → ENT-05 (pointer, not re-teach).
- Provider strategy depth → ENT-07; FinOps → ENT-08 (reference).

## Architecture

```text
Domains / products
  → consume shared capabilities via versioned interfaces
        ↓
AI Platform (shared services)
  eval · prompt registry · retrieval platform · model access · shared tooling
        ↓
AI Gateway (integration / control boundary)
  authn context attach · routing · rate limits · logging hooks · edge policy
        ↓
Enterprise AI Control Architecture
  coordinates:
    identity context · policy integration · routing policy
    governance hooks · usage controls · capability registration
    decision rights / ownership map
        ↓
Providers / runtimes / data systems / IAM / GRC tools
```

**Principle:** centralize reusable controls and shared services; domains own product UX, domain data semantics, and accountable outcomes.

**Trust boundaries:** gateway is not omnipotent admin; platform services are least-privilege per domain; control policies are changed through governed process; providers are untrusted dependencies with concentration maps.

**State:** capability registry and policy bindings are control-plane state; domain apps hold product state; model/provider state is external.

## Hot path

**Domain agent call through enterprise controls (critical narrative):**

1. User hits domain product; domain authenticates via SSO.
2. Domain calls shared **capability interface** (e.g. retrieve + complete, or act).
3. **Gateway** attaches/validates identity and policy context; applies rate limits and routing policy; emits audit hooks.
4. **Platform service** executes (retrieval with ACL propagation; model access with residency allowlist).
5. If **act** capability: tool authz composes with enterprise identity; high-risk paths use approval patterns (SD-05 / AGT) — enterprise IAM still authoritative.
6. **Control Architecture** ensures the capability was registered, usage recorded, and policy enforcement points fired — not that the gateway “owns” product logic.
7. Failure: degrade per criticality tier (fallback provider, read-only mode, fail closed on mutate).
8. On-call uses ownership map: platform vs domain vs provider — no “page the gateway for everything.”

## Data / Retrieval

- Shared retrieval platforms must enforce **data authority** and **ACL propagation**.
- Information governance details → ENT-05 (don’t re-teach here).
- Interface contracts must cover **semantic change** (what “relevant” means, citation guarantees), not only JSON schema.
- Corpus onboarding is a governance event: owner, data class, retention, residency, access patterns.
- Domains may own specialized corpora; shared platform owns the *retrieval capability* patterns and shared infra — clarify the split aloud.

## Model / LLM Layer

- Model access is a **controlled capability**: routing, allowlists, residency, spend caps.
- Provider strategy and multi-vendor depth → ENT-07 reference; selection methodology → LLM-10 pointer if asked.
- Silent model upgrades are semantic changes — version pins and compatibility expectations belong in the control story (ties to SD-04 eval gates).
- Vendor copilots still register as capabilities with owners and audit expectations — “SaaS” is not “out of architecture.”

## Tools / Orchestration

- Agents are **consumers** of enterprise capabilities; tool authz must compose with enterprise identity (ENT-04 supporting).
- Agent design review (**AGT-12**) answers “is the agent architecture appropriate?” — not “is the enterprise ready?”
- Production readiness evidence remains **PROD-12**.
- Central “agent runtime” is optional; do not force every domain into one orchestrator unless justified — standardize **contracts and controls**, not necessarily one codebase.

## Deep dive — Platform vs gateway vs Control Architecture

This distinction wins or loses the interview.

| Concept | Owns | Does not own |
|---|---|---|
| **AI Platform** | Shared services: eval, prompt registry, retrieval platform, model access APIs, reusable pipelines | Every product UX; being the only integration choke by accident |
| **AI Gateway** | Integration boundary: authn/context attach, routing, rate limits, edge logging/policy hooks | Full platform product catalog; enterprise decision rights |
| **Control Architecture** | Coordination: identity context rules, policy integration, routing *policy*, governance hooks, usage controls, registration, ownership/decision rights | Kubernetes controllers; replacing IAM; rewriting every domain app |

**Anti-pattern:** gateway team renames itself “AI Platform” and blocks domain delivery without offering shared services or clear decision rights.

**Interview line:** “Gateway is a door with checks; platform is shared workshops; Control Architecture is how the enterprise decides and proves control.”

## Deep dive — Operating model and decision rights

| Model | Gains | Risks | When |
|---|---|---|---|
| Centralized | Consistency, reuse, uniform controls | Bottleneck, local misfit | Strong shared needs + funded center |
| Federated | Speed, local fit | Inconsistent controls, duplicate spend | High domain variance + weak center |
| Hybrid | Balance | Boundary disputes — must be explicit | Most enterprises |

**Decision rights (ENT-02.01):** who may register a capability, who may bind policy, who may waive a control, who owns incident command for shared vs domain failures.

**Centralize candidates:** identity context standards, model access brokerage, shared eval/prompt registries, baseline logging/audit schemas, high-risk approval patterns.

**Domain-own candidates:** product prompts/UX, domain ontologies, specialized tools into systems of record, local ranking features — *within* enterprise contracts.

## Deep dive — Risk vs criticality and concentration

- **Risk** (ENT-03): likelihood/impact of harm, misuse, compliance failure — treat with controls.
- **Criticality** (ENT-09): how badly the enterprise is hurt if the capability is *unavailable* — treat with resilience, fallbacks, dependency maps.
- A low-risk FAQ bot can still be **high criticality** if sales cannot operate without it; a high-risk agent may be low criticality if rarely used but still needs strong controls.
- Vendor concentration: single LLM provider outage → map which capabilities fail together; publish fallback policy per criticality tier.
- Shadow AI: domains bypass platform for speed — detect via spend/discovery; respond with usable self-service + network/registration controls, not only scolding.

## Evaluation / Correctness

Architecture “tests” are review evidence, not leaderboard scores:

- Ownership map exists and matches paging reality.
- Interfaces versioned; semantic compatibility rules documented.
- Identity context verified at enforcement points (spot-check incidents).
- Capability registry completeness vs discovered AI spend.
- Failure paths exercised: provider outage, policy deny, gateway overload.
- Evidence for readiness remains **PROD-12**; risk treatment evidence remains **ENT-03**.
- No single “correct” org chart — defend trade-offs with constraints.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Gateway equated to platform | Design review language | Split responsibilities; fund real shared services |
| Identity lost across hops | Authz incidents | Propagate + verify context at PEPs |
| Platform bottleneck | Delivery latency / ticket aging | Federate domain-owned pieces; slim central mandate |
| Shadow AI (bypass controls) | Discovery / spend anomalies | Registration + usable platform + network controls |
| Correlated provider outage | Dependency map | Criticality tier + fallback policy |
| Silent semantic breakage | Consumer incidents after “compatible” bump | Major version; contract tests; eval gates |
| Unclear incident ownership | War-room chaos | Ownership map; joint runbooks |

## Security

- Policy enforcement points vs authorization semantics (ENT-04).
- Least privilege for shared services; no ambient admin for all domains.
- Context propagation: signed/verified identity attributes — do not trust arbitrary headers from any internal caller.
- Governance hooks are not optional telemetry — they are part of the control story for regulated use.

## Cost / Latency

- Platform taxation vs duplication cost — make the trade explicit (ENT-08 reference).
- Publish gateway latency budgets to consumers; do not hide multi-hop tax.
- Central review queues have calendar cost; underfunding the center creates shadow AI, which creates risk cost.
- Model spend is often larger than gateway infra — FinOps hooks belong on usage records.

## Scaling

**Breaks first:** (1) central review/platform throughput, (2) inconsistent interfaces across domains, (3) gateway as accidental monolith, (4) provider concentration, (5) registry/process lag enabling shadow AI.

**Levers in order:**

1. Clarify platform vs gateway vs control ownership
2. Hybrid decision rights — slim central mandate, strong contracts
3. Self-service registration with automated baseline controls
4. Criticality-tiered resilience (fallback providers, degrade modes)
5. Split hot shared services before federating everything chaotically

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Central platform | Consistency, reuse | Bottleneck, local misfit | Strong shared needs |
| Fully federated | Speed | Inconsistent controls | High variance + weak center |
| Hybrid | Balance | Boundary disputes | Most enterprises |
| Heavy gateway mediation | Uniform enforcement | Choke point | High compliance |
| Thin gateway | Autonomy | Uneven enforcement | Low-risk apps |
| One agent runtime for all | Standardization | Forced fit | Only with real shared needs |

## Interview Discussion Points

1. **Q:** Define platform vs gateway vs Control Architecture in one minute.  
   **Sketch:** Platform = shared services; gateway = integration/edge control boundary; Control Architecture = identity/policy/governance/registration/decision-rights coordination — not K8s.

2. **Q:** What do you centralize vs leave to domains—and why?  
   **Sketch:** Centralize reusable controls and brokerage (IAM context, model access, audit schemas); domains own UX, domain data meaning, accountable product outcomes — hybrid by default.

3. **Q:** How can an interface break without a schema change?  
   **Sketch:** Semantic drift — abstain meaning, citation honesty, ranking behavior, residency routing — version compatibility must cover meaning, not only JSON fields.

4. **Q:** How do AGT-12, PROD-12, and ENT concerns differ for the same agent launch?  
   **Sketch:** AGT-12 = agent architecture appropriateness; PROD-12 = production readiness evidence; ENT = enterprise capability fit, governance, concentration, operating model.

5. **Q:** How do risk and criticality differ when a vendor is concentrated?  
   **Sketch:** Risk → harm/misuse controls; criticality → outage impact/resilience; concentration raises correlated criticality even if per-app risk is managed.

6. **Q:** What happens when a domain bypasses the platform?  
   **Sketch:** Shadow AI — detect spend/discovery; respond with usable self-service + registration/network controls; fix platform friction that caused bypass.

7. **Q:** What evidence would you require before calling the architecture “good enough”?  
   **Sketch:** Ownership map, versioned contracts, verified identity PEPs, registry coverage, exercised failure paths, PROD-12/ENT-03 evidence — not a pretty diagram alone.

8. **Q:** Who gets paged when retrieval is down vs when a domain prompt regresses?  
   **Sketch:** Shared retrieval platform on-call vs domain product on-call; Control Architecture defines the map in advance.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Capabilities / boundaries | [`ENT-01.01`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md) | primary — capability map |
| Operating models | [`ENT-01.02`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md) | primary — central/federated/hybrid |
| Integration patterns | [`ENT-06.01`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md) | primary — boundaries |
| Platforms / gateways / control | [`ENT-06.02`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md) | primary — vocabulary split |
| Governance / decision rights | [`ENT-02.01`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md) | primary — who decides |
| Risk / authz / criticality / readiness / agent review | ENT-03.01, ENT-04.01, ENT-09.01, PROD-12.01, AGT-12.01 | supporting |
| Provider / FinOps / serving | ENT-07.01, ENT-08.01, PROD-03.01 | reference_only |

## Notes / Non-goals

- Not a cloud landing-zone guide. Not re-teaching PROD serving or AGT runtime internals.
- Related lab: [LAB-13](../../labs/ENT/enterprise-ai-architecture-design/) (design rubric / ADR practice).
- Neighbor packs: SD-02 (agent approvals), SD-05 (untrusted content defenses), SD-01 (RAG), SD-04 (eval gates feeding enterprise release).
