---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-04.01
  - ENG-04.02
  - ENG-04.03
  - ENG-04.04
  - ENG-04.05
  - ENG-04.06
  - ENG-04.07
  - ENG-04.08
  - ENG-04.09
  - ENG-04.README
concepts_recalled:
  - Git model and repository structure
  - Branching merge and rebase
  - Pull requests and code review
  - Semantic versioning releases and issue tracking
  - Collaborative development workflow
---

# Cheatsheet — ENG-04 Version Control & Collaborative Development

> **Mode:** compress · Does **not** own CI/CD implementation, DevOps, deployment, IaC, Kubernetes, or production release automation (PROD/ENT)

## Chapter

`ENG-04` — Version Control & Collaborative Development

## Core Definition

- **Version control:** record changes over time so work can be compared, restored, and shared safely.
- **Git model:** commits are snapshots linked in a history graph; branches/tags are movable pointers.
- **Three areas:** working directory → staging area → repository.
- **Branch:** an independent line of development enabling parallel work.
- **Merge vs rebase:** merge joins histories (preserving them); rebase replays commits onto a new base (linear history, rewritten commits).
- **Pull request:** a proposal to integrate a branch, with discussion and checks.
- **Code review:** evaluating a change for correctness, clarity, risk, and maintainability — more than bug-hunting.
- **Semantic versioning:** MAJOR.MINOR.PATCH communicates change impact; a **release** is a published version.
- **Issue tracking:** links the reason for work to the changes that implement it.

## Mental Model

```text
Issue (why) → branch (where) → commits (what changed)
  → pull request (propose) → review (evaluate)
  → merge/rebase (integrate) → version → release
Underneath: working dir → staging → repository → history
Goal: change software without losing control of history, quality, or collaboration
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Git vs GitHub/GitLab | Tool/model vs hosting and collaboration platform |
| Commit vs push | Local record vs sharing it |
| Staging area vs repository | Selected next snapshot vs recorded history |
| Merge vs rebase | History preserved vs rewritten |
| `reset` vs `revert` | Move pointer/rewrite vs add an inverse commit |
| Version vs release | Number meaning vs published artifact |
| Pull request vs code review | Mechanism vs evaluation practice |
| ENG-04 workflow vs CI/CD | Collaboration practice vs automation/deployment (later domains) |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Long-lived branches | Isolation | Painful integration, drift |
| Trunk-based / short branches | Frequent integration | Needs discipline and incomplete-work handling |
| Rebase | Clean linear history | Rewrites shared history if misused |
| Merge commits | Preserves true history | Noisy graph |
| Large PRs | Fewer PRs | Shallow review, higher defect risk |
| Strict review gates | Quality, shared knowledge | Slower flow, bottlenecks |

## Common Failure Modes

- Rebasing or force-pushing a shared branch, breaking collaborators
- Giant, mixed-purpose commits/PRs that cannot be reviewed or reverted
- Committing secrets or large generated files
- Branches drifting for weeks, producing conflict-heavy merges
- Vague commit messages and unlinked changes (no traceability)
- Version numbers that don't reflect breaking changes
- Reviews that focus only on style or approve without reading

## Interview Traps

- "Git and GitHub are the same thing"
- "Rebase is better than merge" (or the reverse) with no context
- "Code review exists to catch bugs only"
- Treating branching strategy as a Git command question rather than a team-workflow trade-off
- Drifting into CI/CD pipelines or deployment design (outside ENG-04)

## High-Value Interview Questions

1. When would you merge and when would you rebase, and what is the risk of rebasing?
2. What does semantic versioning communicate, and when must MAJOR change?
3. What makes a pull request easy to review?
4. How do issues, branches, commits, PRs, and releases connect?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Git model / structure | [`docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/01-Git-Fundamentals.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/01-Git-Fundamentals.md) · [`02-Repository-Structure.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/02-Repository-Structure.md) | Compressed |
| Branching / merge / rebase | [`03-Branching-Strategies.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/03-Branching-Strategies.md) · [`04-Merge-and-Rebase.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/04-Merge-and-Rebase.md) | Compressed |
| PRs / reviews | [`05-Pull-Request.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/05-Pull-Request.md) · [`06-Code-Reviews.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/06-Code-Reviews.md) | Compressed |
| Versioning / issues | [`07-Semantic-Versioning-and-Releases.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/07-Semantic-Versioning-and-Releases.md) · [`08-Issue-Tracking.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/08-Issue-Tracking.md) | Compressed |
| Team workflow | [`09-Collaborative-Development.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/09-Collaborative-Development.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/readme.md`](../../../docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/readme.md) | Boundaries |

## Notes

- CI/CD, deployment, and production release automation → PROD/ENT. Other chapters reference ENG-04 for Git/PR/review/versioning rather than re-teaching it; Git is general engineering, not AI-specific.
