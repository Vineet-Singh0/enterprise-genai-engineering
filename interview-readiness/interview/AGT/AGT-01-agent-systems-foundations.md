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
An agent is a goal-directed system responsibility that determines actions within its authority and uses observations from an environment to guide behavior. “LLM with tools” names two components but omits the goal, the decision responsibility, the feedback from observations, and the authority/boundary that make behavior agentic.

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
The boundary separates what the agent system owns from what external systems own. It determines who is responsible for side effects, external failures, and data, and prevents the agent from being blamed or trusted for operations it does not control.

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
Capability is what the system can technically do; authorization is what it is permitted to do within defined scope and authority. Having access to an operation does not grant permission to perform it. Foundations name the distinction; enforcement is AGT-11 and approval is AGT-07.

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
Ask who determines what happens next and on what basis. LLM app: model interaction is primary. RAG: retrieval supplies external information. Workflow: designed orchestration fixes execution paths. Agent: the system selects actions and responds to observations toward a goal. They are not mutually exclusive and can be combined.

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
No. Retrieval supplies information; tools expose capabilities; state records condition. None alone implies goal-directed action selection and adaptation to observations. A RAG system that retrieves, generates, and stops is typically not an agent, though an agent may use RAG.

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
Yes to both. A workflow can delegate a bounded step to an agent; an agent can invoke a workflow as a structured capability. The patterns are composable, so classify by responsibility for next-step decisions at each layer, not by a single label. Detailed workflow mechanics are AGT-06.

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
When the execution path is known, predictability and testability matter, and dynamic action selection adds complexity without benefit. Add agentic decision-making only when the problem needs runtime action selection and adaptation that the added autonomy and cost justify.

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
Autonomy is a degree, not a binary, and more is not inherently better. It trades flexibility against predictability and control, so it should be chosen deliberately per risk and requirement, and bounded explicitly. Foundations introduce the idea; runtime bounds belong to AGT-02.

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
Model (reasoning/generation), runtime (execution coordination), context (information for the current decision), state (current execution condition), memory (retained information), planning (intended action structure), tools (interfaces to capabilities), workflows (designed orchestration), human control, evaluation, and reliability/safety—plus external systems outside the boundary. Not every system needs each as a separate component.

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
No. Context is information available for the current decision; state is current or accumulated execution condition; memory is information retained for possible future use. They interact but have different lifecycles. Deep treatment is AGT-04.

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
Check responsibility: does the system choose among actions toward a goal and adapt based on observations, or does a fixed path retrieve then call? If next steps are predetermined, it is closer to a RAG-plus-workflow application. The label matters less than being clear about decision responsibility, authority, and boundaries.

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
No. More components add coordination and failure surface. Choose architecture to reflect risk and need; responsibilities can be combined when they stay distinguishable and testable. Architecture is a composition problem, not a component checklist.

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
