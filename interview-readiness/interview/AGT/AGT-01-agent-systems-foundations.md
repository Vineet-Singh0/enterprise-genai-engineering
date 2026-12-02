---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-01.01
  - AGT-01.02
  - AGT-01.03
  - AGT-01.README
concepts_tested:
  - Agent definition and system boundaries
  - Agent vs LLM application, workflow, and RAG
  - Agent system composition and responsibility boundaries
---

# Interview Set — Agent Systems Foundations (AGT-01)

> **Mode:** test · Canonical teaching remains in AGT-01  
> Runtime, tools, memory, planning, workflows, safety are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-01 lesson interview sections.
- **New IR framing** for boundary and composition questions.

---

## Q1 — Definition

### Question
What is an agent, and why is “an LLM with tools” an inadequate definition?

### Expected Answer
An agent is a goal-directed system responsibility that selects actions within defined authority and uses environmental observations to guide subsequent behavior. The mechanism is not “model plus APIs,” but a closed loop of intent, decision, action, and feedback under an explicit boundary of what the system may own. The trade-off is that labeling every tool-using LLM an agent inflates the term and hides missing controls. A common misconception is that tools alone create agency; they only expose capability. Decision cue: if you cannot name the goal, who chooses the next step, what observations update that choice, and what authority bounds it, you do not yet have an agent definition—you have a component list.

### What the Interviewer Is Testing
Responsibility-based definition over component lists.

### Common Weak Answer
“An agent is an LLM that can call APIs.”

### Canonical Lesson
- ID: `AGT-01.01`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why does the agent system boundary matter?

### Expected Answer
The agent system boundary separates responsibilities the agent owns from those external systems own—data stores, human operators, downstream services, and side-effecting platforms. Mechanically, it defines where failures, permissions, and observability attach: an outage outside the boundary is not an “agent bug,” and an action inside the boundary cannot be treated as someone else’s problem. The trade-off of a fuzzy boundary is blame diffusion and unsafe trust (assuming the agent “handles” retries, auth, or correctness it does not control). A misconception is treating the boundary as a diagram nicety rather than an operational contract. Decision cue: for every critical effect, ask who owns success criteria, failure handling, and authorization—then draw the boundary there.

### What the Interviewer Is Testing
Boundary reasoning and responsibility assignment.

### Common Weak Answer
“It’s just a diagram boundary.”

### Canonical Lesson
- ID: `AGT-01.01`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
Distinguish capability from authorization in an agent system.

### Expected Answer
Capability is what the system can technically perform—reachable tools, APIs, and operations. Authorization is what it is permitted to perform under identity, policy, scope, and risk rules. The mechanism that matters is separating “possible” from “allowed”: a connected tool is not a grant. The boundary is ownership: foundations (AGT-01) name the distinction; enforcement and containment live in AGT-11, and human gates for high-risk actions live in AGT-07. A frequent failure mode is equating presence of a tool with permission to use it. Decision cue: design catalogs so discoverable capability is always filtered by authorization before selection, and treat unauthorized-but-available operations as defects in the control plane, not cleverness.

### What the Interviewer Is Testing
Early recognition of authority as a separate axis.

### Common Weak Answer
“If it has the tool, it can use it.”

### Canonical Lesson
- ID: `AGT-01.01` / `AGT-01.03`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
How do you distinguish an LLM application, a RAG application, a workflow, and an agent?

### Expected Answer
Distinguish by who determines what happens next and on what basis. An LLM application centers model interaction; RAG adds retrieval so generation is grounded in external information; a workflow uses designed orchestration with largely fixed paths; an agent selects actions and adapts from observations toward a goal. These patterns are composable—an agent may call RAG, and a workflow may embed a bounded agent step—so mutual exclusivity is the wrong framing. The misconception is reducing the distinction to “dynamic vs static” slogans. Decision cue: if next-step choice is predetermined by a designed path, prefer workflow/LLM/RAG labels; if the system must choose among actions under a goal and feedback, treat it as agentic and design authority accordingly.

### What the Interviewer Is Testing
Responsibility-based comparison.

### Common Weak Answer
“Agents are dynamic, workflows are static.”

### Canonical Lesson
- ID: `AGT-01.02`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Misconception

### Question
Does RAG, tool use, or maintaining state make an application an agent?

### Expected Answer
No. Retrieval supplies information, tools expose capabilities, and state records condition—each is useful infrastructure, none alone creates goal-directed action selection that adapts to observations. Mechanically, a retrieve-then-generate-then-stop path remains a RAG (or RAG-plus-workflow) application even if it calls an API once. The boundary: agents may *use* RAG, tools, and state, but ownership of next-step decisions is the classifying signal. The misconception is label inflation—“we have tools, so we’re agentic.” Decision cue: ask whether the system can choose a different action based on observations toward a goal within authority; if not, keep the accurate non-agent label and avoid overbuilding runtime autonomy.

### What the Interviewer Is Testing
Resistance to label inflation.

### Common Weak Answer
“Yes, it uses external data/tools so it’s agentic.”

### Canonical Lesson
- ID: `AGT-01.02`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`

### Difficulty
`mid`

### Tags
- type: `misconception`
- origin: `adapted-curriculum`

---

## Q6 — Architecture

### Question
Can a workflow contain an agent, and can an agent use a workflow?

### Expected Answer
Yes to both: patterns compose by responsibility, not by exclusive taxonomy. A workflow can delegate a bounded step to an agent when that step needs runtime action selection; an agent can invoke a workflow as a structured, predictable capability when a known procedure is safer than free-form planning. The trade-off is nested complexity—each layer needs clear ownership of decisions, failures, and authority. A misconception is forcing a single global label (“this product is an agent” or “this product is a workflow”). Decision cue: classify *at each layer* who chooses the next step; keep detailed orchestration mechanics in AGT-06 and keep foundations focused on composition and boundaries.

### What the Interviewer Is Testing
Non-exclusive architecture thinking.

### Common Weak Answer
“They’re opposites; you pick one.”

### Canonical Lesson
- ID: `AGT-01.02`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q7 — Trade-off

### Question
When would you prefer a fixed workflow over an agent?

### Expected Answer
Prefer a fixed workflow when the execution path is largely known, predictability and testability dominate, and dynamic action selection would add cost, risk, and failure modes without commensurate benefit. The mechanism is designed control flow with explicit branches rather than open-ended decision loops. The trade-off: agents buy flexibility under uncertainty; workflows buy auditability and narrower blast radius when uncertainty is low. A common misconception is treating agents as the default “modern” choice. Decision cue: introduce agentic decision-making only when runtime adaptation to observations is required for the goal *and* you can afford the autonomy, evaluation, and safety overhead that comes with it.

### What the Interviewer Is Testing
Judgment against unnecessary agents.

### Common Weak Answer
“Agents are the modern approach, so use agents.”

### Canonical Lesson
- ID: `AGT-01.02`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why is autonomy described as an engineering property rather than a design goal?

### Expected Answer
Autonomy is a calibrated degree of independent action selection, not a binary badge and not an inherent good. Mechanically, more autonomy expands the space of reachable behaviors and therefore the surface for surprise, cost, and harm. The trade-off is flexibility versus predictability and control: you raise autonomy where uncertainty demands it and constrain it where risk demands it. Foundations introduce this idea; concrete stop/continue budgets and loop bounds belong to AGT-02. The misconception is maximizing autonomy as success. Decision cue: choose the minimum autonomy that still achieves the goal under stated risk, then make those bounds explicit and testable rather than aspirational.

### What the Interviewer Is Testing
Autonomy as a calibrated decision.

### Common Weak Answer
“Maximum autonomy is the goal of agent design.”

### Canonical Lesson
- ID: `AGT-01.01` / `AGT-01.03`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — Architecture

### Question
Name the major components of an agent system and what each is responsible for at a high level.

### Expected Answer
At foundation level, an agent system may compose: model (reasoning/generation), runtime (execution coordination), context (information for the current decision), state (current execution condition), memory (retained information for later use), planning (intended action structure), tools (capability interfaces), workflows (designed orchestration), human control, evaluation, and reliability/safety—plus external systems outside the boundary. Mechanism: each name marks a responsibility, not a mandatory microservice. The trade-off of treating the list as a checklist is over-architecture and blurred ownership. Misconception: “model, prompt, and tools” is a complete enterprise map. Decision cue: include a component only when its responsibility is distinguishable and needed; deepen each topic in its owning chapter rather than re-teaching it inside AGT-01.

### What the Interviewer Is Testing
Composition map without re-teaching each chapter.

### Common Weak Answer
“Model, prompt, and tools.”

### Canonical Lesson
- ID: `AGT-01.03`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/03-Agent-Architecture-and-System-Composition.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q10 — Misconception

### Question
Are context, state, and memory the same thing?

### Expected Answer
No. Context is the information available for the *current* decision; state is the current or accumulated execution condition of the run; memory is information retained for possible *future* use across steps or sessions. They interact—memory may be retrieved into context, and state transitions may be recorded—but they have different lifecycles and failure modes. The boundary of deep treatment is AGT-04; foundations only require the vocabulary split. The misconception is collapsing everything into “the prompt/history.” Decision cue: when debugging wrong behavior, ask whether the decision lacked the right context, the run’s state was wrong, or retained memory was stale/incorrect—then route the fix accordingly.

### What the Interviewer Is Testing
Vocabulary precision across the architecture.

### Common Weak Answer
“It’s all just the prompt/history.”

### Canonical Lesson
- ID: `AGT-01.03`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/03-Agent-Architecture-and-System-Composition.md`

### Difficulty
`mid`

### Tags
- type: `misconception`
- origin: `adapted-curriculum`

---

## Q11 — Scenario

### Question
A team calls their chatbot an agent because it retrieves documents and calls one internal API when asked. How do you assess that claim?

### Expected Answer
Assess responsibility, not branding: does the system choose among actions toward a goal and adapt based on observations, or does a fixed path retrieve then optionally call one API? If next steps are predetermined, it is closer to a RAG-plus-workflow application than an agent. The mechanism of assessment is mapping decision points, authority, and observation feedback. The trade-off of accepting the agent label casually is under-investing in bounds, evaluation, and safety that true agency requires—or overbuilding them unnecessarily. Misconception: “tools plus retrieval equals agent.” Decision cue: keep or change the label only after clarifying decision ownership; design controls to match actual autonomy, not marketing language.

### What the Interviewer Is Testing
Diagnostic framework over naming.

### Common Weak Answer
“Yes—tools plus retrieval equals agent.”

### Canonical Lesson
- ID: `AGT-01.01` / `AGT-01.02`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
Does adding more components make an agent architecture better?

### Expected Answer
No. Additional components increase coordination cost, failure surface, and ownership ambiguity unless each earns a clear responsibility. The mechanism of good architecture is composing just enough distinguishable, testable parts for the risk and need—not mirroring a chapter list. The trade-off: under-composition can bury concerns; over-composition creates distributed complexity without better behavior. A common misconception is that “enterprise” requires every named component as a separate service. Decision cue: add a component when a responsibility must be isolated for safety, scale, or clarity; otherwise keep responsibilities combined but distinguishable, and measure whether the composition improves diagnosability rather than diagram prestige.

### What the Interviewer Is Testing
Restraint in composition.

### Common Weak Answer
“Enterprise systems need every component.”

### Canonical Lesson
- ID: `AGT-01.03`
- Path: `docs/05-AGT/AGT-01-Agent-Systems-Foundations/03-Agent-Architecture-and-System-Composition.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`
