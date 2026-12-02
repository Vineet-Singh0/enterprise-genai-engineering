---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-04.01
  - PROD-04.02
  - PROD-04.03
  - PROD-04.README
concepts_recalled:
  - AI CI/CD, infrastructure provisioning, artifact promotion
  - Deployment strategies and progressive delivery
  - Release gates, rollback, change safety
---

# Cheatsheet — PROD-04 Deployment & Release Engineering

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-04-...`  
> Vendor-neutral: pipeline tools are examples, not the curriculum.

## Chapter

`PROD-04` — Deployment and Release Engineering (AI-change-focused, not generic DevOps)

## Core Definition

- **Deployment:** placing a validated artifact into an environment.
- **Release:** exposing it to production users/traffic. **A deployment is not automatically a safe release.**
- **Progressive delivery:** controlled exposure to bound blast radius.
- **Release gate:** an evidence-based checkpoint (technical, operational, AI-quality) before/while exposure expands.

## Mental Model

```text
Change → validation → build → immutable artifact → promotion
  → environment/infra prepared → deployment → progressive release
  → production validation → continue / pause / reduce exposure / rollback
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Build vs promote vs deploy | Build once; promote the same artifact; deploy is separate |
| CI vs delivery vs deployment | Integrate/validate vs releasable vs automatic production push |
| Rolling / blue-green / canary / staged | Different exposure and recovery profiles |
| Stop vs reduce exposure vs rollback | Escalating responses to bad signals |
| Environment preparation vs deployment | Infra (IaC, drift) ≠ app rollout |
| PROD-04 vs PROD-11 | PROD-11 decides acceptability from evidence; PROD-04 decides *how to release* |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Canary / staged | Small blast radius, early signal | Slower, needs good signals and routing |
| Blue-green | Fast switch-back | Duplicate capacity; state/schema issues |
| Rolling | Resource-efficient | Mixed versions; slower rollback |
| Strict gates | Safer releases | Slower velocity, false blocks |
| Automation | Speed, consistency | Silent bad rollouts without guardrails |

## Common Failure Modes

- Rebuilding per environment (artifact no longer the tested one)
- Infrastructure drift between environments
- Gates measuring only technical health, not AI quality
- Rollback impossible due to state, schema, data, or external side effects
- Model/prompt/config changes bypassing the pipeline

## Interview Traps

- “We use Kubernetes/CI tool X”
- Equating rollback with “redeploy old image” when state changed
- Treating a successful deploy as validation

## High-Value Interview Questions

1. Why separate artifact creation from promotion?
2. When do you pause, reduce exposure, or roll back?
3. What limits rollback for AI systems?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| CI/CD, IaC, promotion | [`docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md`](../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md) | Compressed |
| Deployment strategies, progressive delivery | [`docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/02-Deployment-Strategies-and-Progressive-Delivery.md`](../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/02-Deployment-Strategies-and-Progressive-Delivery.md) | Compressed |
| Release gates, rollback, change safety | [`docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md`](../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/Readme.md`](../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Artifact definition → PROD-02; acceptance evidence → PROD-11; incident response → PROD-10; security gates/controls → PROD-09.
