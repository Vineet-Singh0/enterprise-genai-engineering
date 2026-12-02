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
Reproducible packaging means capturing everything that determines runtime behavior—application code, direct and transitive dependencies, configuration contracts, AI assets such as weights, tokenizers, and indexes, plus runtime assumptions—into an identified artifact whose build inputs are known. The goal is consistent behavior across environments when those inputs and contracts match, not merely “it ran in Docker once.” Containers help isolate, but they are a vehicle, not the definition. A common misconception is equating packaging with a Dockerfile. Decision cue: if you cannot name the artifact identity and the inputs that produced it, the package is not yet reproducible in the production sense.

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
Build reproducibility means the same inputs produce the same artifact. Runtime reproducibility means that artifact behaves consistently when run in a compatible environment under the stated contract. Behavioral reproducibility means outputs are consistent for equivalent inputs—hardest for AI because of model nondeterminism, provider-side changes, sampling, and config drift. Each layer needs different controls and records; conflating them leads to false confidence. The weak answer collapses all three into “same output every time.” Decision cue: when debugging “it changed,” classify which reproducibility layer broke before changing the model or rewriting packaging.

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
Containers package and isolate a filesystem and process environment, but they do not freeze every source of variance. Unpinned dependencies, floating base tags, external model downloads at start, host or accelerator driver mismatches, injected configuration, and external services can still change behavior between runs. An image also differs from a running container once env, mounts, and secrets are applied. The misconception is “containers make it identical everywhere.” Decision cue: treat the image as necessary but insufficient—pin inputs, declare the runtime contract, and record what is injected outside the image.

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
State required and optional assumptions explicitly: configuration schema and validation rules, ports and interfaces, startup and shutdown behavior, health and readiness expectations, filesystem and network access, external dependencies, and resource or accelerator needs. Fail clearly at startup when the contract is unmet rather than failing ambiguously under traffic. Implicit environment “tribal knowledge” is not a contract. The weak answer stops at listing environment variable names. Decision cue: write the contract so a new environment can be judged pass/fail before serving production requests, and so ops can distinguish misconfiguration from application bugs.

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
Code and pinned dependencies belong in the versioned artifact. Configuration varies by environment, is injected at runtime, and is validated against a schema or contract so drift is detectable. Secrets are a distinct class: restricted access, rotation, never baked into images or source, and never logged; detailed handling controls belong to PROD-09. Separation enables different change rates and owners without rebuilding for every env tweak. The weak pattern dumps everything into environment variables without classification. Decision cue: if changing a secret requires rebuilding, or if config and secrets share the same store without access distinction, fix the packaging boundary.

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
Bundling yields a self-contained, easily reasoned unit and strong build-time coupling of app and model, but produces large images, slow pulls, and a shared release cadence. Externalizing shrinks images and allows independent model updates, at the cost of version-compatibility checks, fetch/mount startup dependencies, and more complex lineage. Either choice must preserve explicit identity and linkage between application and model artifacts. The misconception is “always bundle so it works.” Decision cue: bundle when change cadence and size are tolerable; externalize when models update faster than apps—and in both cases record exact versions and fail closed on mismatch.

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
Start with artifact identity and build inputs: lockfiles, base image digests, transitive dependency trees, and whether production rebuilt from different sources. Then compare model and tokenizer versions, environment configuration against the runtime contract, and host/accelerator driver compatibility. Use provenance and lineage records to diff what actually shipped. Do not assume “the model changed” first. The weak response is redeploy without a diff. Decision cue: produce a before/after artifact and config comparison; only escalate to model or serving diagnosis after packaging drift is ruled out or confirmed.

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
Identity answers what exactly this artifact is (digest, immutable reference). Provenance answers where it came from and how it was built (inputs, builders, timestamps). Lineage relates source, models, configs, and generated artifacts through to what ran in an environment. Together they enable rollback targets, audits, incident diagnosis, and promotion confidence. A version tag alone is not identity if it is mutable. Decision cue: if you cannot point from a running revision to the build inputs and related AI assets, improve packaging records before arguing about model quality or release process.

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
Drift appears when unpinned direct or transitive packages, floating base images, or native/accelerator libraries change without intentional application code changes. AI stacks are especially opaque because CUDA/runtime layers and model-adjacent libraries sit outside everyday app lockfiles. Effects may be subtle behavioral shifts rather than hard crashes, so teams miss them. The weak advice “update dependencies regularly” without pinning and comparison increases drift. Decision cue: pin and record; when behavior changes, diff lockfiles and image digests before attributing the issue to prompts or models.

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
PROD-02 owns identity, provenance, lineage, and reproducibility as packaging and traceability concepts—knowing what you built and from what. PROD-09 owns integrity protection and trust controls: signing, verification, vulnerability management, and adversarial supply-chain defenses. Provenance describes origin; security verifies and protects it. Packaging that “includes scanning and signing” without that split confuses chapters. Decision cue: use PROD-02 records as inputs to PROD-09 controls; do not treat a digest alone as a security guarantee, and do not treat security scanners as a substitute for reproducible packaging.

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
Packaging defines a reproducible artifact and the runtime contract that environments must satisfy. Deployment (PROD-04) promotes and releases that artifact across environments with gates and exposure control. Serving (PROD-03) executes inference requests against a running instance—admission, queues, routing, and response delivery. Packaging supplies what both depend on without owning promotion mechanics or request lifecycle. The misconception merges packaging into “the start of deployment.” Decision cue: ask whether the question is about what is built and identified, how it is released, or how requests are executed—and stay in the matching chapter.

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
