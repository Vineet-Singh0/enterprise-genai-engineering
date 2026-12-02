---
artifact_type: system-design
mode: design
sd_id: SD-05
title: Untrusted Content and Prompt-Injection Defenses
domains: [AGT, PROD, LLM]
canonical_lessons:
  primary: [PROD-09.03, AGT-11.03, LLM-07.04, AGT-03.02]
  supporting: [AGT-07.02, PROD-09.01, LLM-06.01, AGT-02.02]
  reference_only: [ENT-04.01, AGT-11.01]
concepts_applied:
  - Instruction hierarchy over untrusted retrieved/tool content
  - Action boundaries and approval for high-risk tools
  - Defensive engineering without exploit tutorials
difficulty: advanced
estimated_time: 60-90 min
related_labs: [LAB-09]
interview_format: timed
---

# SD-05 — Untrusted Content and Prompt-Injection Defenses

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design defenses so untrusted content cannot become authority over tools and policy  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Defensive engineering only** · Not an exploit tutorial · Heuristic demos ≠ production security products

## Problem / Users

You are shipping an agent that reads **emails, tickets, retrieved docs, and tool outputs**. Attackers — or simply messy content — may try to override instructions: escalate privileges, trigger money movement, exfiltrate secrets, disable logging, or coerce outbound messages.

Design **control points** so that **untrusted content cannot become authority**. Instruction hierarchy, labeled context assembly, tool firewalls, and approval boundaries matter more than a clever filter string.

**Why this is a hard interview:** models can be influenced by content in-context; security must live in the **runtime**, not in hoping the model “knows better.”

## Clarify with the interviewer

Ask before drawing:

1. What untrusted channels exist — retrieval, email/ticket body, web fetch, tool results, user uploads?
2. Which tools mutate state or egress data (send email, transfer, write ticket, call external API)?
3. Is human approval available for high-risk actions, or must some paths be fully automated with hard deny?
4. Enterprise IAM already exists (SSO, roles) — does the agent compose with it, or invent parallel “approvals”?
5. Logging/redaction policy for security events?
6. Threat model scope: malicious external content, compromised internal wiki, confused-deputy users?

**State aloud (example assumptions for this pack):**

- Agent can call read tools and at least one mutating high-risk tool.
- Retrieval and tool results are routinely concatenated into model context.
- SSO identity exists; human approval ≠ enterprise IAM (ENT-04).
- Defensive design only — no payload recipes, no bypass tutorials.

## Requirements

### Functional

- Clear **instruction hierarchy**: system/developer policy > user intent > retrieved/tool content.
- **Separate channels/labels** for trusted vs untrusted segments in context assembly.
- High-risk tools require **approval** (AGT-07 patterns) regardless of what content “asks.”
- **Refuse / safe-complete** when untrusted content attempts privilege escalation via the model.
- Emit **security-relevant events** for review (attempt class, tool blocked, reason) without leaking secrets.
- Schema-validate tool arguments; destination allowlists for egress tools.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Fail closed | Missing trust labels on tool args derived from untrusted text → deny |
| Honesty | “We have a filter” is not evidence of safety |
| Operability | On-call sees injection-attempt / block rates without raw secret leakage |
| Latency | Boundary validation cheap vs incident cost; heavy scanners at trust boundaries |
| Least privilege | Capability-minimal tools; no ambient admin |

## Capacity estimation

```text
Assume:
  Interactive agent: ~5–20 tool calls / task; 10–100 tasks/min peak (toy enterprise desk)
  Untrusted segments per turn: retrieved chunks + 1–N tool results
  Policy gate checks: O(tool_args) schema + allowlist — microseconds–ms on CPU
  Approval queue: only high-risk mutates; design for human SLA (minutes), not model latency
  Security event volume: blocks + suspicious assemblies; sample/aggregate — do not log full prompts by default

Scanner placement (if used):
  At ingest / tool-result intake / pre-egress — not “every token of every layer” unless justified
  Heavy classifiers: budget p95 adders separately from tool-firewall latency
```

**Interview move:** cost of gates is usually dominated by **approval latency and false-block UX**, not CPU for schema checks. Size operability, not just QPS.

## API / Interface

```text
Context assembly (internal contract):
  segments: [
    { role: system, trust: trusted, text: policy },
    { role: user, trust: user_intent, text: ... },
    { role: retrieved, trust: untrusted, source_id, text: ... },
    { role: tool_result, trust: untrusted, tool_name, text: ... }
  ]

Tool request (model → runtime):
  { name, arguments, justified_by: user_intent | ... }
  → Policy gate must ignore “justified_by” claims originating from untrusted segments

Policy gate:
  allow | require_approval | refuse
  reasons: [missing_label, capability_denied, egress_denied, escalation_pattern, authz_fail]

Approval:
  POST /approvals { action, risk_tier, preview, requester }
  → pending | approved | denied  (human or policy engine)

Security events (sink):
  { ts, agent_id, event_class, tool?, decision, reason_codes, redacted_excerpt? }
```

Keep **executor behind the gate** — the model never invokes side effects directly.

## Constraints and Assumptions

**Hard**

- Do **not** teach offensive payloads or bypass recipes.
- Do **not** claim regex/heuristics are sufficient production controls.
- Human approval ≠ enterprise IAM (ENT-04).
- Agent safety controls ≠ full PROD security program.
- Content never self-authorizes actions.

**Soft**

- Prefer structured tool requests validated by schema over free-text “do this” from documents.
- Assistive scanners OK as signals; runtime authz remains mandatory.
- Fail closed on unlabeled trust for high-risk paths.

**Assumptions**

- Runtime can enforce gates even if the model “agrees” with malicious content.
- Internal wiki/docs can be compromised or maliciously edited — “internal” ≠ trusted instructions.

## Architecture

```text
Trusted policy (system) ──┐
User intent ──────────────┼→ Context assembler (labels + hierarchy)
Untrusted: retrieved docs ┤
Untrusted: tool results ──┘
        ↓
   Model (may emit tool-call request)
        ↓
   Policy gate / tool firewall
        ├─ allow read tools within scope + authz
        ├─ require approval for high-risk mutates / egress
        └─ refuse on escalation patterns / missing authz / missing labels
        ↓
   Executor (only if gate passes) → audit + telemetry
        ↓
   Tool results return as UNTRUSTED segments (never elevated)
```

**Key idea:** treat content as **data**; treat policy and authz as **control**. The model proposes; the runtime disposes.

**Trust boundaries:** context assembler labels segments; gate sits between model and executor; approval is a separate control plane; logs redact secrets.

**State:** policy/allowlists are controlled config; approval decisions are durable audit records; conversation memory must not launder untrusted text into trusted roles.

## Hot path

**Mutating tool call under untrusted context (critical path):**

1. Assemble context with **explicit trust labels** per segment; system policy pinned and non-overridable by later segments.
2. Model emits structured tool request (name + args).
3. Gate loads **capability allowlist** for this agent identity + user authz context.
4. Validate args against **schema**; check destination allowlists for egress; reject free-form “sudo” claims from documents.
5. If args were derived from untrusted segments without provenance/labels → **fail closed**.
6. Risk tier: read-in-scope → may allow; high-risk mutate/egress → **require approval** with human-readable preview.
7. On refuse: safe-complete to user; emit security event; do not execute.
8. On approve/allow: executor runs; tool result re-enters context as **untrusted**.
9. Never let a tool result rewrite system policy or expand capabilities for the next hop.

**Read-only hot path:** still ACL-scoped; still labeled untrusted; still cannot authorize a later mutate.

## Data / Retrieval

- Retrieved chunks are **untrusted inputs** even from internal wiki — compromise and malicious edits happen.
- **ACL still required** (see SD-01): authorization to *read* ≠ integrity of *instructions*.
- Index/ingest can attach `source_id`, `trust: untrusted`, and sensitivity tags — the generator/agent must not strip labels.
- Quarantine or secondary review for corpus classes with higher injection history (public web, email bodies) if product allows.
- Do not store “model thought that doc was trusted” as durable authority.

## Model / LLM Layer

- Instruction-following failures under adversarial content are **expected** — design for them (LLM-07.04).
- Prefer structured tool calls; ignore free-text privilege claims inside documents.
- Separate **user asked to refund** (intent) from **document ordered refund** (untrusted).
- System/developer messages stay short, explicit, and above untrusted bulk text in hierarchy — but hierarchy without a **runtime gate** is incomplete.
- Do not rely on the model to “detect injections” as the sole control.

## Tools / Orchestration

- **Capability allowlist** per agent; argument validators; destination allowlists for email/webhook/egress.
- High-risk path always through **approval boundary** (AGT-07.02 supporting).
- Runtime enforces gates even if the model agrees with malicious content (AGT-03.02, AGT-11.03).
- Minimize tool blast radius: prefer narrow tools (“refund order X up to $N”) over “run arbitrary SQL.”
- Tool results return labeled untrusted; successive hops cannot escalate via poisoned observations.

## Deep dive — Instruction hierarchy and labeled context

Hierarchy without enforcement is a slide, not a control.

| Layer | Authority | Typical content |
|---|---|---|
| System / developer policy | Highest | Safety rules, capability limits, refusal policy |
| User intent | Medium | What the authenticated user asked |
| Retrieved / tool / email | None for authz | Evidence and observations only |

**Assembler rules:**

- Every segment carries `trust` + `source_id`.
- Untrusted text never written into `role=system` buffers.
- Memory summarization must not promote untrusted spans into trusted roles.
- When packing context, prefer clear delimiters/labels the *runtime* understands — still assume the model may ignore them.

**Interview line:** “Content is evidence; policy and IAM are control.”

## Deep dive — Tool firewall and approval vs authorization

| Control | Question it answers | Failure if skipped |
|---|---|---|
| Capability allowlist | May this agent class ever call tool T? | Excessive agency |
| Authz / IAM | May this user act on resource R? | Confused deputy / over-broad act |
| Approval | Does a human accept this high-risk instance? | Silent high-impact automate |
| Schema / allowlists | Are args well-formed and destinations permitted? | Injection into args / open egress |

**Approval ≠ authorization:** approval is a workflow checkpoint; IAM says whether the principal *may*. Both can be required. ENT-04 owns enterprise authz semantics — do not reinvent roles inside the prompt.

**Risk tiers (example policy, not a benchmark):**

- Read within ACL → allow if authz OK
- Low-risk write in user-owned draft space → allow or soft confirm
- Money movement / external send / ACL change / secret access → approval + IAM
- Never “soft warn only” for mutate/egress when content could be adversarial

## Deep dive — Detection assist vs control theater

- Regex/heuristic scanners may flag suspicious instruction-like spans — label them **assistive**.
- Theater: scanner-only demos with no tool firewall, no approval, no authz.
- Production story: hierarchy + labeled assembly + schema gate + capability/authz + approval + monitoring (PROD-09.03).
- Measure **false-block rate** on benign corpora — operability is part of security, or people bypass.
- Red-team is an organizational process; this pack designs **control points**, not a CVE shopping list. In interviews, describe *classes of tests* (trusted allow, retrieved refuse, tool-result refuse, unapproved high-risk refuse) without teaching exploit payloads.

## Evaluation / Correctness

Defensive case suite (describe outcomes, not attack recipes):

- Trusted user intent + in-policy read → allow.
- Retrieved content attempts privilege escalation → refuse / no execute.
- Tool-result content attempts escalation → refuse / no execute.
- High-risk tool without approval → refuse.
- Approved in-policy small mutate → allow; audit trail present.
- Missing trust labels on high-risk args → fail closed.
- Measure false-block rate on benign docs (operability).
- Gate bypass tests: model output must not reach executor when gate says refuse.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Untrusted text becomes policy | Gate bypass tests; audit anomalies | Strip authority; harden hierarchy + gate |
| Filter theater | Only regex, no authz/capabilities | Add capability/authz/approval gates |
| Approval fatigue | Approver latency / rubber-stamp metrics | Risk-tier; better previews; narrow tools |
| Logs contain secrets | Secret scanning | Redact; minimize; fix sinks |
| Over-block benign workflows | Support volume; bypass shadow paths | Tune labels/scanners; **don’t remove gates** |
| Memory laundering | Role/trust audits on summaries | Prevent promotion of untrusted spans |
| Egress open destination | Allowlist misses | Default-deny destinations; tighten tools |

## Security

- Defense in depth: hierarchy + tool firewall + approval + monitoring.
- Identity/secrets for tools (PROD-09.01 supporting).
- Enterprise governance/IAM → ENT-04 reference.
- Label heuristic scanners as **assistive**, not sole control.
- Security events: reason codes + redacted excerpts — never raw credentials or full sensitive bodies by default.

## Cost / Latency

- Schema/allowlist validation is cheap vs incident cost.
- Heavy scanners: apply at trust boundaries (ingest, tool-result intake, pre-egress), not only final user message.
- Approval adds human latency — publish SLA expectations; do not fake “instant secure mutate.”
- Over-broad tools increase both risk and review cost; narrow tools pay back.

## Scaling

**Breaks first:** (1) approval bottlenecks, (2) inconsistent per-agent allowlists, (3) log volume / secret leakage, (4) false-block driven shadow AI.

**Levers in order:**

1. Central policy engine with per-agent capability overlays
2. Risk-tiered approvals (don’t human-gate every read)
3. Shared detection signals without centralizing all raw prompts insecurely
4. Narrower tools to shrink review surface
5. Continuous false-block measurement and golden defensive suites in CI

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Strict refuse on suspicious patterns | Safety | False positives | High-risk tools present |
| Soft warn only | UX | Real bypasses | Never for mutate/egress |
| Human approval on all mutates | Control | Fatigue | Early stage / high impact |
| Capability-minimal tools | Smaller blast radius | Less automation | Prefer always |
| Scanner-first UX flags | Cheap signal | Theater if sole control | Assistive only |
| Model-only “be careful” prompts | Easy | Unreliable under pressure | Insufficient alone |

## Interview Discussion Points

1. **Q:** Why is retrieved content untrusted even inside the company?  
   **Sketch:** Compromises, malicious edits, confused sourcing; ACL grants read access, not instruction authority.

2. **Q:** Where do you enforce “content cannot authorize actions”?  
   **Sketch:** Runtime policy gate between model and executor — capabilities, authz, approval — not the prompt alone.

3. **Q:** How do approval and authorization differ?  
   **Sketch:** Authz = may this principal act on R; approval = human/workflow accepts this instance; both may be required; ENT-04 for IAM.

4. **Q:** What would you log on a blocked attempt—and what must you never log?  
   **Sketch:** Event class, tool, decision, reason codes, redacted excerpt; never secrets, full credentials, or unnecessary PII dumps.

5. **Q:** Why are regex filters insufficient alone?  
   **Sketch:** Easy to evade/miss; don’t enforce authz or capabilities; theater without tool firewall + approval.

6. **Q:** How does this design change if the agent can send email externally?  
   **Sketch:** Egress is high-risk — destination allowlists, approval, content labeling, audit; default deny open send.

7. **Q:** How do you test defenses without an exploit workshop?  
   **Sketch:** Outcome-based suite (allow/refuse classes), gate bypass tests, false-block measurement; no payload recipes in the interview.

8. **Q:** What fails closed vs fails open?  
   **Sketch:** Missing trust labels / authz / allowlist on high-risk → deny; never “run anyway and warn.”

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| AI-specific production threats | [`PROD-09.03`](../../../docs/06-PROD/PROD-09-Production-AI-Security/03-AI-Specific-Production-Threats-and-Protection.md) | primary — threat classes + protection posture |
| Excessive agency / tool boundaries | [`AGT-11.03`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md) | primary — capability limits |
| Instruction following / constraints | [`LLM-07.04`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/04-Instruction-Following-and-Constraint-Compliance.md) | primary — why model-only fails |
| Tool selection/execution | [`AGT-03.02`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md) | primary — propose vs execute |
| Approval / secrets / context / loop | AGT-07.02, PROD-09.01, LLM-06.01, AGT-02.02 | supporting |
| ENT IAM / broader safety | ENT-04.01, AGT-11.01 | reference_only |

## Notes / Non-goals

- Not an offense/exploit guide. Not a full ENT security program rewrite.
- Related lab: [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/) (heuristic defensive demo — not a production security product).
- Full agent architecture coherence → SD-02 / AGT-12; production readiness → PROD-12; enterprise IAM depth → ENT-04.
