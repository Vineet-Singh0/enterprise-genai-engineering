---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-02.01
  - PROD-02.02
  - PROD-02.03
  - PROD-02.README
concepts_recalled:
  - Packaging and reproducibility
  - Containers, configuration, runtime contracts
  - Artifact identity, provenance, lineage
  - Dependencies and environment configuration
---

# Cheatsheet — PROD-02 AI Application Packaging & Runtime

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-02-...`  
> Vendor-neutral: tools are examples, not the curriculum.

## Chapter

`PROD-02` — AI Application Packaging and Runtime

## Core Definition

- **Packaging:** turning an AI application (code + dependencies + configuration + AI assets) into a **reproducible, identifiable production artifact**.
- **Runtime contract:** explicit assumptions the artifact needs (config, ports, filesystem, network, resources, startup/readiness, accelerator compatibility).
- **Artifact identity / provenance / lineage:** *what exactly is this*, *where did it come from and how was it built*, and how it traces to inputs.

## Mental Model

```text
Source + dependencies + configuration + AI assets (weights, tokenizers, indexes)
  → build → identified artifact (with provenance)
  → defined runtime contract → consistent execution
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Build vs runtime vs behavioral reproducibility | Same bits ≠ same environment ≠ same model behavior |
| Image vs running container | Image is a template; container is a running instance |
| Configuration vs code vs secrets | Different change rates, owners, and handling |
| Direct vs transitive dependencies | Drift usually hides in transitive and native/accelerator layers |
| Identity/provenance vs integrity/trust | PROD-02 traces; signing and verification belong to PROD-09 |
| Packaging vs deployment/serving | Artifact definition ≠ promotion (PROD-04) ≠ inference serving (PROD-03) |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Bundle model weights in artifact | Self-contained, reproducible | Huge images, slow pulls, coupled release cadence |
| Externalize models/indexes | Independent updates, small images | Version-compatibility drift, startup dependency |
| Single artifact | Simplicity | Coarse change granularity |
| Multiple artifacts | Independent lifecycle | Compatibility tracking burden |

## Common Failure Modes

- “Works on my machine”: unpinned or drifting dependencies
- Container treated as a reproducibility guarantee
- Configuration baked into code; secrets leaking into images
- Model/tokenizer/runtime version mismatch
- Artifact not traceable to commit, inputs, or build

## Interview Traps

- “Docker solves reproducibility”
- Listing tools instead of contract and identity
- Treating behavioral reproducibility as automatic for non-deterministic models

## High-Value Interview Questions

1. What does a container guarantee, and what does it not?
2. What belongs in an AI artifact vs external, and what links them?
3. How do you make a runtime contract explicit?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Packaging & reproducibility | [`docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/01-AI-Application-Packaging-and-Reproducibility.md`](../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/01-AI-Application-Packaging-and-Reproducibility.md) | Compressed |
| Containers, config, runtime contracts | [`docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md`](../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md) | Compressed |
| Artifacts, dependencies, environment config | [`docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md`](../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/Readme.md`](../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Promotion/deployment → PROD-04; serving → PROD-03; signing/verification/supply-chain → PROD-09; lifecycle/versioning decisions → PROD-11.
