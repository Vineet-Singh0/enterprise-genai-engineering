---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-09.01
  - PROD-09.02
  - PROD-09.03
  - PROD-09.README
concepts_tested:
  - Identity, secrets, least privilege
  - Application, container, supply-chain trust
  - AI-specific threats and protection
  - Production security vs enterprise governance boundary
---

# Interview Set — Production AI Security (PROD-09)

> **Mode:** test · Canonical teaching remains in PROD-09  
> Vendor-neutral: name security products only as optional examples.  
> Scope note: PROD-09 technical controls ≠ ENT-04 enterprise security governance.

## Q1 — Definition

### Question
Distinguish identity, authentication, and authorization for a production AI system.

### Expected Answer
Identity is who or what is making the request (human, workload, service); authentication verifies it; authorization decides what it may do. Authentication does not imply authorization, and AI workloads often need explicit scoping beyond login.

### What the Interviewer Is Testing
Security vocabulary precision.

### Common Weak Answer
“Login and permissions.”

### Canonical Lesson
- ID: `PROD-09.01`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/01-Production-AI-Identity-Secrets-and-Access-Control.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — How (least privilege)

### Question
How do you apply least privilege to an AI workload that calls models, a vector store, and tools?

### Expected Answer
Give each workload its own identity, scope access per resource and action, use short-lived credentials, avoid shared credentials, and review privileges as integrations change. Over-privileged workloads magnify compromise and abuse. It’s a design problem, not a one-time setting.

### What the Interviewer Is Testing
Workload identity design.

### Common Weak Answer
“Use one service account with an API key.”

### Canonical Lesson
- ID: `PROD-09.01`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/01-Production-AI-Identity-Secrets-and-Access-Control.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q3 — Secrets

### Question
How should secrets and credentials be handled in an AI application?

### Expected Answer
Keep them out of code, images, and logs; store them in managed secret storage; authorize secret access; rotate and prefer short-lived credentials; watch for exposure through application behavior (errors, prompts, traces). Shared long-lived keys are a boundary failure.

### What the Interviewer Is Testing
Secret lifecycle.

### Common Weak Answer
“Environment variables are safe.”

### Canonical Lesson
- ID: `PROD-09.01`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/01-Production-AI-Identity-Secrets-and-Access-Control.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Supply chain

### Question
What does the AI software supply chain include, and how do you establish trust?

### Expected Answer
Code, direct and transitive dependencies, base images, containers, models, and data/AI artifacts. Establish trust via pinning, vulnerability management, artifact integrity (signing and verification), provenance, SBOM concepts, and controls in build and release. Provenance from PROD-02 informs verification.

### What the Interviewer Is Testing
AI-aware supply-chain thinking.

### Common Weak Answer
“Scan the container image.”

### Canonical Lesson
- ID: `PROD-09.02`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/02-AI-Application-Container-and-Supply-Chain-Security.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q5 — Vulnerability judgment

### Question
A scanner reports a critical CVE in a dependency. How do you decide what to do?

### Expected Answer
Severity isn’t risk: assess reachability, exposure, exploitability, and compensating controls; consider scanner limits and patch compatibility. Prioritize by actual risk, then remediate, mitigate, or accept with rationale.

### What the Interviewer Is Testing
Risk-based triage.

### Common Weak Answer
“Patch everything critical immediately.”

### Canonical Lesson
- ID: `PROD-09.02`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/02-AI-Application-Container-and-Supply-Chain-Security.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q6 — Container security

### Question
Does running in a container secure the AI application?

### Expected Answer
No. Containers give isolation but not a security guarantee. Image security (minimal images, trusted bases) differs from runtime security (privileges, boundaries). Reduce privileges, harden images, and don’t equate build-time trust with runtime trust.

### What the Interviewer Is Testing
Limits of containers.

### Common Weak Answer
“Containers isolate everything.”

### Canonical Lesson
- ID: `PROD-09.02`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/02-AI-Application-Container-and-Supply-Chain-Security.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q7 — AI threat (cost abuse)

### Question
What is denial-of-wallet, and how do you protect against it?

### Expected Answer
Abuse that drives excessive inference cost via unauthorized or amplified usage rather than outright downtime. Protect with authentication, per-identity quotas and rate limits, concurrency and queue controls, input-size/amplification limits, cost-aware monitoring. Balance against legitimate-user impact.

### What the Interviewer Is Testing
AI-amplified threat reasoning.

### Common Weak Answer
“Rate limit by IP.”

### Canonical Lesson
- ID: `PROD-09.03`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q8 — Data exposure

### Question
Why must authorization survive the AI boundary, and what goes wrong otherwise?

### Expected Answer
If retrieval, tools, or the model can access data beyond the caller’s rights, the AI interface becomes an exfiltration path—even when the API is authenticated. Enforce the caller’s permissions on data and actions, minimize data exposed to the model, and treat output as potentially sensitive.

### What the Interviewer Is Testing
Authorization in AI integrations.

### Common Weak Answer
“The model decides what to reveal.”

### Canonical Lesson
- ID: `PROD-09.03`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q9 — Prompt injection

### Question
Is input filtering enough to address prompt injection in production?

### Expected Answer
No. Treat untrusted content as untrusted, enforce instruction boundaries, limit privileges and tool/data access, validate and handle outputs as untrusted, and monitor. Defense is layered, with residual risk acknowledged. When the system is agentic, also hand off excessive agency / tool-boundary / action-authorization failures to **AGT-11** (agent reliability and safety)—PROD-09 covers production security controls, not the full agent safety strategy.

### What the Interviewer Is Testing
Layered defense mindset and PROD-09 ↔ AGT-11 boundary on agentic injection/tool abuse.

### Common Weak Answer
“Add a prompt filter.” / “Security filters cover agent safety.”

### Canonical Lesson
- ID: `PROD-09.03`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q10 — Model protection

### Question
How do you reason about model extraction and theft?

### Expected Answer
Separate artifact theft (protect storage, access, and distribution) from extraction through endpoint use (authentication, rate and volume limits, monitoring for systematic querying). Choose controls proportional to the model’s value and residual risk.

### What the Interviewer Is Testing
Distinguishing threat paths.

### Common Weak Answer
“Obfuscate the API.”

### Canonical Lesson
- ID: `PROD-09.03`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q11 — Boundary

### Question
Where does PROD-09 end and ENT-04 enterprise security governance begin?

### Expected Answer
PROD-09 covers technical controls inside the production system: identity, secrets, artifacts, containers, AI endpoint threats. ENT-04 covers organizational governance—policy, compliance, risk ownership, and enterprise-wide security programs. PROD-09 may produce evidence; it doesn’t set enterprise policy. Telemetry design stays in PROD-05; incident execution in PROD-10. Agentic tool-boundary and excessive-agency controls belong to **AGT-11**, not PROD-09’s endpoint/threat catalog.

### What the Interviewer Is Testing
Boundary discipline across ENT-04, PROD-05/10, and AGT-11.

### Common Weak Answer
“Security is security.”

### Canonical Lesson
- ID: `PROD-09.README`
- Path: `docs/06-PROD/PROD-09-Production-AI-Security/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
