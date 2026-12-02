---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-09.01
  - PROD-09.02
  - PROD-09.03
  - PROD-09.README
concepts_recalled:
  - Identity, secrets, access control
  - Application, container, supply-chain security
  - AI-specific production threats and protection
---

# Cheatsheet — PROD-09 Production AI Security

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-09-...`  
> Vendor-neutral: security products are examples, not the curriculum.

## Chapter

`PROD-09` — Production AI Security (technical controls; **≠ ENT-04 enterprise security governance**)

## Core Definition

- **Production AI security:** protecting identities, credentials, artifacts, infrastructure, and AI attack surfaces without breaking required functionality.
- **Three areas:** (1) identity/secrets/access, (2) application/container/supply-chain trust, (3) AI-specific threats.
- **Residual risk:** what remains after controls; stated explicitly.

## Mental Model

```text
What is protected? → who/what requests it (identity) → what may it do (authz, least privilege)
  → what code/model/artifact runs (supply chain, integrity)
  → AI-specific attack surface → controls → residual risk
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Authentication vs authorization | Authenticated ≠ allowed |
| Human vs workload/service identity | No shared credentials; short-lived, scoped |
| Provenance (PROD-02) vs integrity/trust (PROD-09) | Where it came from vs signing/verification |
| Severity vs real risk | Reachability and exposure matter |
| Image vs runtime security | Build-time trust ≠ runtime isolation |
| DoS vs denial-of-wallet | Cost abuse is an AI-amplified threat |
| PROD-09 vs ENT-04 | Technical controls vs organizational governance/compliance/policy |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Strict least privilege | Smaller blast radius | Breakage, access friction |
| Rate/cost limits | Abuse control | Legit-user throttling |
| Input/output filtering | Reduces some abuse | Not sufficient vs prompt injection |
| Aggressive dependency updates | Fewer vulns | Compatibility breaks |
| Data minimization | Less exfil exposure | Reduced context/utility |

## Common Failure Modes

- Over-privileged workloads; secrets in code/images/logs
- Authorization lost at the AI boundary (retrieval/tool returns data user shouldn’t see)
- Unverified model/dependency artifacts
- Unmetered endpoints enabling denial-of-wallet or extraction
- Treating model output as trusted

## Interview Traps

- “Add a prompt filter” as prompt-injection mitigation
- Reciting compliance frameworks (that’s ENT)
- Confusing vulnerability count with risk

## High-Value Interview Questions

1. How do you apply least privilege to an AI workload?
2. What does denial-of-wallet protection look like?
3. How is the model/dependency supply chain trusted?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Identity, secrets, access | [`docs/06-PROD/PROD-09-Production-AI-Security/01-Production-AI-Identity-Secrets-and-Access-Control.md`](../../../docs/06-PROD/PROD-09-Production-AI-Security/01-Production-AI-Identity-Secrets-and-Access-Control.md) | Compressed |
| App, container, supply chain | [`docs/06-PROD/PROD-09-Production-AI-Security/02-AI-Application-Container-and-Supply-Chain-Security.md`](../../../docs/06-PROD/PROD-09-Production-AI-Security/02-AI-Application-Container-and-Supply-Chain-Security.md) | Compressed |
| AI-specific threats | [`docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md`](../../../docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-09-Production-AI-Security/Readme.md`](../../../docs/06-PROD/PROD-09-Production-AI-Security/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Enterprise governance/compliance/policy → ENT-04; agent safety → AGT-11; telemetry design → PROD-05; incident execution → PROD-10; artifact identity → PROD-02.
