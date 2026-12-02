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
Identity names who or what is acting—human user, workload, or service. Authentication verifies that claimed identity. Authorization decides which resources and actions that verified identity may use. Authentication does not imply authorization; AI systems often need fine-grained scopes for models, tools, and data beyond “logged in.” Collapsing the three into “login and permissions” loses precision. Decision cue: for every call path, name the identity, how it is verified, and the least privileges required—especially for non-human workloads calling models and tools.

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
Give each workload its own identity; scope access per resource and action (read versus write, which collections, which tools); prefer short-lived credentials; avoid shared long-lived keys; and revisit privileges when integrations change. Over-privileged workloads magnify compromise and abuse across the AI path. One shared service account with a broad API key is the classic failure. Decision cue: inventory every outbound call the workload makes and grant only those permissions, with separate identities when blast radius or ownership differs across model, store, and tools.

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
Keep secrets out of source, images, and logs; store them in managed secret storage; authorize who can fetch them; rotate and prefer short-lived credentials; and watch for leakage through errors, prompts, traces, or tool outputs. Shared long-lived keys blur identity and complicate rotation. “Environment variables are safe” is incomplete—env can still be over-exposed or baked into images. Decision cue: treat any credential that can call a model or tool as high-value: inject at runtime, minimize scope, and audit access and exposure paths regularly.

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
The chain includes application code, direct and transitive dependencies, base images, containers, models, and related data/AI artifacts. Establish trust with pinning, vulnerability management, artifact integrity (signing and verification), provenance records, SBOM-style inventory, and controls in build and release. Provenance from PROD-02 informs verification; PROD-09 owns the trust and integrity controls. Scanning only the final container image is too narrow. Decision cue: inventory every AI asset that can change behavior, require integrity verification before promotion, and refuse mutable “latest” references for production.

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
Severity labels are not risk by themselves: assess reachability, exposure, exploitability in your deployment, and compensating controls; consider scanner false positives and patch compatibility with the AI stack. Prioritize by actual risk, then remediate, mitigate, or accept with recorded rationale and owners. Blindly "patch everything critical immediately" can break serving without reducing real exposure. Record the accept/mitigate rationale so the next scan cycle does not restart from zero. Decision cue: triage with reachability evidence first; schedule emergency change only when the vulnerability is reachable and impact is high in your production context.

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
No. Containers provide process and filesystem isolation boundaries but are not a security guarantee by themselves. Image hygiene (minimal, trusted bases) differs from runtime posture (privileges, mounts, network, capabilities). Build-time trust does not equal runtime trust. Believing "containers isolate everything" invites privileged containers and shared-host risks that bypass the illusion of safety. Runtime policy reviews matter as much as image scanning for AI workloads with broad mounts. Decision cue: harden images and run with least privilege separately; verify what the container can access at runtime, not only how it was built.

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
Denial-of-wallet is abuse that drives excessive inference or tool cost through unauthorized or amplified usage, harming economics even when the service stays up. Protect with authentication, per-identity quotas and rate limits, concurrency and queue bounds, input-size and amplification limits, and cost-aware monitoring with alerts. Balance controls against legitimate high-volume users. IP-only rate limits are weak against authenticated or distributed abuse. Decision cue: bind spend controls to identity and request cost drivers (tokens, tools), and alert on anomalous spend before budgets are exhausted.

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
If retrieval, tools, or the model can access data beyond the caller’s rights, the AI interface becomes an exfiltration or privilege-escalation path—even when the outer API is authenticated. Enforce the caller’s permissions on data and actions, minimize what reaches the model, and treat outputs as potentially sensitive. Letting “the model decide what to reveal” abandons authorization. Decision cue: for every retrieval or tool call, propagate and enforce caller authorization at the data/action layer, not only at the chat API gateway.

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
No. Treat untrusted content as untrusted, enforce instruction boundaries, limit privileges and tool/data access, validate and handle outputs as untrusted, and monitor for abuse. Defense is layered, with residual risk acknowledged rather than claimed eliminated. When the system is agentic, hand off excessive agency, tool-boundary, and action-authorization failures to **AGT-11**—PROD-09 covers production security controls, not the full agent safety strategy. A single “prompt filter” is insufficient. Decision cue: assume filters will miss cases; design so a successful injection cannot reach powerful tools or unauthorized data.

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
Separate artifact theft—protecting storage, access, and distribution of weights—from extraction via endpoint use, where adversaries systematically query a service to approximate behavior. Controls differ: access control and integrity for artifacts; authentication, rate/volume limits, and monitoring for systematic querying on endpoints. Choose proportional to model value and residual risk; obfuscating an API is not a strategy. Revisit controls when model value or public exposure changes, not only at initial launch. Decision cue: classify which path you fear (steal the file versus query the API), then apply matching controls and accept residual risk explicitly.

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
PROD-09 covers technical controls inside the production system: identity, secrets, artifacts, containers, and AI endpoint threats. ENT-04 covers organizational governance—policy, compliance, risk ownership, and enterprise-wide programs. PROD-09 may produce evidence for governance; it does not set enterprise policy. Telemetry design stays in PROD-05; incident execution in PROD-10. Agentic tool-boundary and excessive-agency controls belong to **AGT-11**, not PROD-09’s endpoint/threat catalog. Decision cue: implement technical controls here; escalate policy and program questions to ENT-04; do not treat “security is security” as one chapter.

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
