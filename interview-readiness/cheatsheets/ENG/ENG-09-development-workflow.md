---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-09.01
  - ENG-09.02
  - ENG-09.03
  - ENG-09.04
  - ENG-09.05
  - ENG-09.06
  - ENG-09.07
  - ENG-09.08
  - ENG-09.README
concepts_recalled:
  - Lifecycle requirements and acceptance criteria
  - Task breakdown and incremental implementation
  - Working with existing codebases
  - Dependency and build workflow
  - Documentation traceability and workflow automation
---

# Cheatsheet — ENG-09 Development Workflow

> **Mode:** compress · Does **not** own design principles (ENG-03), Git/issue workflow (ENG-04), environment setup (ENG-05), testing/debugging (ENG-08), or full CI/CD, deployment, cloud, and IaC (PROD/ENT)

## Chapter

`ENG-09` — Development Workflow

## Core Definition

- **Software development lifecycle (SDLC):** understand → specify → plan → build → validate → deliver, with feedback loops back to earlier stages.
- **Requirements:** what the change must achieve; **acceptance criteria:** testable conditions for "done."
- **Task breakdown:** decompose work into small tasks with identified dependencies and order.
- **Incremental implementation:** small change → run/inspect → validate → continue.
- **Working with existing codebases:** explore, trace the relevant behavior, and find the right place to change before editing.
- **Dependency and build workflow:** resolve dependencies, run build steps, produce a runnable artifact.
- **Documentation and traceability:** keep docs and records aligned with what changed and why.
- **Workflow automation:** script repetitive development steps, with explicit failure handling.

## Mental Model

```text
Clarify requirement + acceptance criteria
  → break into tasks (with dependencies)
  → implement a small increment → run → validate
      ↳ explore existing code / resolve deps and build as needed
  → update docs and traceability
  → automate what is repetitive
Feedback at any step can send you back (new requirement, failed build, wrong assumption)
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Requirement vs acceptance criterion | Need vs measurable completion test |
| Task vs requirement | Unit of work vs outcome required |
| Incremental vs big-bang implementation | Early feedback vs late, tangled failure |
| Understanding code vs changing code | Explore/trace first, then edit |
| Build vs dependency resolution | Producing artifact vs obtaining/locking inputs |
| Documentation vs traceability | Describing the system vs linking change to reason |
| Workflow automation vs full CI/CD | Dev-step scripting vs pipeline/deployment engineering |
| ENG-09 workflow vs ENG-04 Git workflow | Doing the work vs managing history/collaboration |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Detailed up-front requirements | Fewer surprises | Staleness, delay |
| Small increments | Fast feedback, easy rollback | Overhead if too granular |
| Deep codebase exploration first | Safer, targeted change | Analysis paralysis |
| Strict dependency pinning | Repeatable builds | Upgrade debt |
| Automating early | Saves repeated effort | Maintenance cost; automating a bad process |

## Common Failure Modes

- Starting to code with vague or untestable acceptance criteria
- Task estimates that ignore dependencies, so work blocks
- One large unvalidated change that fails in unknowable ways
- Editing code without tracing existing behavior, causing side effects
- "Works locally" builds due to undeclared or drifting dependencies
- Docs/ADRs not updated, so intent is lost
- Automation that fails silently or is unrunnable by teammates
- Scope creep absorbed without updating requirements

## Interview Traps

- "Agile means no requirements/documentation"
- "A task list is the same as requirements"
- "Just read the whole codebase before changing it"
- Describing CI/CD pipelines when asked about dev workflow (out of scope)
- Treating workflow as ceremony instead of risk-reduction

## High-Value Interview Questions

1. How do you turn a vague request into testable acceptance criteria?
2. How do you approach changing a codebase you've never seen?
3. What does incremental implementation buy you over one big change?
4. What should you check before automating a development task?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| SDLC / requirements | [`docs/01-ENG/ENG-09-Development-Workflow/01-Software-Development-Lifecycle.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/01-Software-Development-Lifecycle.md) · [`02-Requirements-and-Acceptance-Criteria.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/02-Requirements-and-Acceptance-Criteria.md) | Compressed |
| Planning / incremental work | [`03-Task-Breakdown-and-Work-Planning.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/03-Task-Breakdown-and-Work-Planning.md) · [`04-Incremental-Implementation-Workflow.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/04-Incremental-Implementation-Workflow.md) | Compressed |
| Existing codebases | [`05-Working-with-Existing-Codebases.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/05-Working-with-Existing-Codebases.md) | Compressed |
| Dependencies / build | [`06-Dependency-and-Build-Workflow.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/06-Dependency-and-Build-Workflow.md) | Compressed |
| Documentation / automation | [`07-Documentation-and-Change-Traceability.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/07-Documentation-and-Change-Traceability.md) · [`08-Development-Workflow-Automation.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/08-Development-Workflow-Automation.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-09-Development-Workflow/Readme.md`](../../../docs/01-ENG/ENG-09-Development-Workflow/Readme.md) | Boundaries |

## Notes

- Boundaries: design → ENG-03, Git/issues/collaboration → ENG-04, environment setup → ENG-05, testing/debugging → ENG-08, concurrency → ENG-10; full CI/CD, deployment, cloud, IaC → later domains. IDE usage is an example, not a chapter.
