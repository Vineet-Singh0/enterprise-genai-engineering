---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-02.01
  - PROD-02.02
  - PROD-02.03
  - PROD-02.README
concepts_tested:
  - Reproducibility types
  - Containers and runtime contracts
  - Artifact identity, provenance, lineage
  - Packaging boundaries for AI assets
  - Packaging vs deployment/serving/security boundaries
---

# Interview Set — AI Application Packaging & Runtime (PROD-02)

> **Mode:** test · Canonical teaching remains in PROD-02  
> Vendor-neutral: name tools only as optional examples.

## Q1 — Definition

### Question
What does it mean to package an AI application reproducibly?

### Expected Answer
Capture everything that determines runtime behavior—code, direct and transitive dependencies, configuration, AI assets (weights, tokenizers, indexes), and runtime assumptions—into an identified artifact whose build inputs are known, so it runs consistently across environments.

### What the Interviewer Is Testing
Beyond “put it in a container.”

### Common Weak Answer
“Dockerize it.”

### Canonical Lesson
- ID: `PROD-02.01`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/01-AI-Application-Packaging-and-Reproducibility.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Distinction

### Question
Distinguish build, runtime, and behavioral reproducibility.

### Expected Answer
Build: same inputs produce the same artifact. Runtime: the artifact behaves consistently in a compatible environment. Behavioral: outputs are consistent, which is hardest for AI (model nondeterminism, provider changes, config). Each needs different controls and records.

### What the Interviewer Is Testing
Nuance on AI reproducibility limits.

### Common Weak Answer
“Reproducible means the same output every time.”

### Canonical Lesson
- ID: `PROD-02.01` / `PROD-02.03`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md`

### Difficulty
`senior`

### Tags
- type: `definition`

---

## Q3 — Why

### Question
Why does containerization alone not guarantee reproducibility?

### Expected Answer
Containers isolate and package a runtime, but unpinned dependencies, floating base images, external model downloads, host/accelerator driver compatibility, injected configuration, and external services can still vary. Image vs running container also differ.

### What the Interviewer Is Testing
Limits of containers.

### Common Weak Answer
“Containers make it identical everywhere.”

### Canonical Lesson
- ID: `PROD-02.02`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q4 — How (runtime contract)

### Question
How would you define a runtime contract for an AI service?

### Expected Answer
State required and optional assumptions: configuration schema and validation, ports/interfaces, startup behavior, health/readiness expectations, filesystem and network access, external dependencies, resource and accelerator needs. Fail clearly at startup when the contract is not met.

### What the Interviewer Is Testing
Explicit assumptions vs implicit environment.

### Common Weak Answer
“Document the environment variables.”

### Canonical Lesson
- ID: `PROD-02.02`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q5 — Separation

### Question
How do you separate code, configuration, and secrets?

### Expected Answer
Code is versioned in the artifact. Configuration varies per environment and is injected and validated with a contract. Secrets are a distinct class with restricted handling and are never baked into images; handling controls belong to PROD-09. Keeping them separate allows different change rates and owners.

### What the Interviewer Is Testing
Configuration hygiene.

### Common Weak Answer
“Put everything in environment variables.”

### Canonical Lesson
- ID: `PROD-02.02`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q6 — Trade-off

### Question
Should model weights be bundled into the application image or externalized?

### Expected Answer
Bundling gives a self-contained, reproducible unit but large images, slow pulls, and coupled release cadence. Externalizing allows independent model updates and smaller images but adds version-compatibility and startup dependencies. Either way, preserve explicit identity and linkage between artifacts.

### What the Interviewer Is Testing
Packaging boundary judgment.

### Common Weak Answer
“Always bundle it so it works.”

### Canonical Lesson
- ID: `PROD-02.03`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q7 — Debugging

### Question
Staging works but production returns subtly different outputs after a rebuild. What do you check?

### Expected Answer
Compare artifact identity and build inputs (lockfiles, base image, transitive dependencies), model/tokenizer versions, configuration differences between environments, and runtime/driver compatibility. Use provenance and reproducibility records to diff. Don’t assume the model changed first.

### What the Interviewer Is Testing
Traceability and drift thinking.

### Common Weak Answer
“Redeploy and see.”

### Canonical Lesson
- ID: `PROD-02.03`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q8 — Concept (identity/provenance)

### Question
What are artifact identity, provenance, and lineage, and why do they matter?

### Expected Answer
Identity: what exactly this artifact is. Provenance: where it came from and how it was built. Lineage: relationship from source and inputs through generated artifacts to runtime. Together they enable traceability, rollback targets, audits, and incident diagnosis.

### What the Interviewer Is Testing
Traceability vocabulary.

### Common Weak Answer
“A version tag.”

### Canonical Lesson
- ID: `PROD-02.03`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/03-Production-Artifacts-Dependencies-and-Environment-Configuration.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q9 — Failure analysis

### Question
Dependency drift: how does it happen in an AI app, and why is it hard to see?

### Expected Answer
Unpinned direct or transitive dependencies, floating base images, or native/accelerator library changes alter behavior without code changes. It’s hard to see because transitive layers are invisible and failures may be subtle behavioral differences. Remedy: pin, record, and compare.

### What the Interviewer Is Testing
Transitive dependency awareness.

### Common Weak Answer
“Just update dependencies regularly.”

### Canonical Lesson
- ID: `PROD-02.01` / `PROD-02.03`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/01-AI-Application-Packaging-and-Reproducibility.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`

---

## Q10 — Boundary (security)

### Question
Where does PROD-02 end and PROD-09 supply-chain security begin?

### Expected Answer
PROD-02 owns identity, provenance, lineage, and reproducibility as traceability concepts. PROD-09 owns integrity protection, signing, verification, dependency/vulnerability security, and trust controls. Provenance says where it came from; security verifies and protects it.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Packaging includes scanning and signing.”

### Canonical Lesson
- ID: `PROD-02.README`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q11 — Boundary (deployment/serving)

### Question
How is packaging different from deployment and from serving?

### Expected Answer
Packaging defines a reproducible artifact and runtime contract. Deployment (PROD-04) promotes and releases it across environments. Serving (PROD-03) executes inference requests at runtime. Packaging supplies what both depend on without owning them.

### What the Interviewer Is Testing
Curriculum boundary clarity.

### Common Weak Answer
“Packaging is the start of deployment.”

### Canonical Lesson
- ID: `PROD-02.README`
- Path: `docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
