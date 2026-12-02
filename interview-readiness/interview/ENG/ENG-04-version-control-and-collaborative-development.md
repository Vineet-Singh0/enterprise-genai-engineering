---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Git model and repository structure
  - Branching merge and rebase
  - Pull requests and code review
  - Semantic versioning releases and issue tracking
  - Collaborative development workflow
---

# Interview Set — Version Control & Collaborative Development (ENG-04)

> **Mode:** test · Canonical teaching remains in ENG-04  
> CI/CD, deployment, and production release automation are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-04 lesson interview sections.
- **New IR framing** for workflow scenarios and history-safety failure analysis.

---

## Q1 — Why

### Question
What problem does version control solve beyond “backing up files”?

### Expected Answer
Version control records who changed what and why, enables comparing and restoring past states, supports parallel work via branches, and makes integrating multiple contributors’ changes manageable through merges and reviews. A backup stores opaque copies; VCS preserves navigable, attributable history as an engineering tool. Trade-off: disciplined commits and branching cost process overhead versus ad-hoc copies. Misconception: “it’s just cloud backup for code.” Decision: treat history as a product—atomic commits, clear messages, and protected shared branches—so later bisect, blame, and rollback work. CI/CD automation of that history is out of ENG-04 ownership.

### What the Interviewer Is Testing
Purpose of version control.

### Common Weak Answer
“It’s a place to store code in case my laptop dies.”

### Canonical Lesson
- ID: `ENG-04.01`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/01-Git-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q2 — Definition

### Question
Explain the working directory, staging area, and repository, and why staging exists.

### Expected Answer
The working directory holds editable files on disk; the staging area (index) collects the exact snapshot intended for the next commit; the repository stores committed objects and history. Staging exists so you can carve focused commits from a messy working tree—include some hunks, leave others out—rather than dumping every local change into one blob. Misconception: “staging is a pointless extra step.” Boundary: GUI tools may hide the index, but the three-area model still underlies Git. Decision: stage deliberately and review the staged diff before commit so each commit tells one story for reviewers and bisect later.

### What the Interviewer Is Testing
Git’s three-area model.

### Common Weak Answer
“Staging is just an extra step before commit.”

### Canonical Lesson
- ID: `ENG-04.02`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/02-Repository-Structure.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
Git versus GitHub: what is each, and why does the distinction matter?

### Expected Answer
Git is the distributed version-control system: local repositories, commits, branches, and history mechanics that work offline. GitHub (like GitLab or Bitbucket) is a hosting and collaboration platform layered on Git—remote hosting, pull/merge requests, issues, access control, and UI. Conflating them ties concepts to one vendor and confuses “how history works” with “how our host implements reviews.” Misconception: “GitHub is where Git runs.” Decision: learn Git primitives first; treat host features as workflow policy on top. Choose host-specific steps only after the underlying Git operation is clear.

### What the Interviewer Is Testing
Tool vs platform clarity; vendor neutrality.

### Common Weak Answer
“GitHub is where Git runs.”

### Canonical Lesson
- ID: `ENG-04.01` / `ENG-04.05`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/01-Git-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
What are the trade-offs between long-lived feature branches and short-lived branches with frequent integration?

### Expected Answer
Long-lived feature branches isolate incomplete work but diverge from the mainline, yielding large conflicts, stale assumptions, and delayed feedback. Short-lived branches integrate often, keep diffs small and reviewable, but require slicing work thinly and a way to land incomplete features safely (flags, incremental merges). Choose based on team size, release cadence, and review capacity—not dogma. Misconception: “always use long feature branches.” Decision: default to short-lived branches and frequent integration unless isolation is mandated; if a branch ages, rebase/merge early and shrink scope rather than letting divergence compound.

### What the Interviewer Is Testing
Branching strategy reasoning.

### Common Weak Answer
“Always use feature branches for everything, as long as you like.”

### Canonical Lesson
- ID: `ENG-04.03`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/03-Branching-Strategies.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Comparison

### Question
Compare merge and rebase, and state when each is appropriate.

### Expected Answer
Merge joins two histories with a merge commit, preserving the real branching topology and shared commit identities. Rebase replays commits onto a new base, yielding a linear story but rewriting commit hashes. Rebase private, unshared work to tidy before sharing; merge (or carefully coordinated policy) when history is already public or when preserving branch context matters. Misconception: “rebase is cleaner, so always rebase”—that ignores rewrite hazards on shared branches. Decision: never rewrite published history others depend on; prefer merge for integration of shared branches, rebase for local cleanup before the first push of a personal branch.

### What the Interviewer Is Testing
Understanding history effects and safety.

### Common Weak Answer
“Rebase is cleaner so always rebase.”

### Canonical Lesson
- ID: `ENG-04.04`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/04-Merge-and-Rebase.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
A teammate rebased and force-pushed a shared branch; others now have diverged histories and duplicate commits. What happened and how do you prevent it?

### Expected Answer
Rebase created replacement commits; force-push replaced the remote tip others had already based work on, so their locals still contain the old commits and appear to diverge or duplicate after pull. Recovery needs coordination: communicate the rewrite, have others reset or rebase carefully onto the new tip, and avoid further blind force-pushes. Prevention: do not rewrite shared history; protect main/shared branches; agree team rules. Misconception: “force-push again and tell everyone to re-clone.” Decision: treat force-push to shared branches as an incident; restore a known-good tip and document policy so it does not recur.

### What the Interviewer Is Testing
History-rewrite risk and team safeguards.

### Common Weak Answer
“Just force-push again and tell everyone to re-clone.”

### Canonical Lesson
- ID: `ENG-04.04` / `ENG-04.09`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/04-Merge-and-Rebase.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Why

### Question
Why are small, focused pull requests easier to review and safer to merge?

### Expected Answer
Reviewers can hold a small change in working memory, reason about intent, and give precise feedback; defects are easier to spot than in a multi-concern dump. Small PRs merge faster, revert cleanly, and shrink merge conflict windows. Large mixed PRs invite rubber-stamping, bury regressions, and make blame/rollback ambiguous. Misconception: “fewer PRs means less overhead.” Decision: split by concern before opening the PR; if a PR grows unintentionally, pause and carve it rather than asking for heroic review. Pair with clear descriptions linking issues for traceability.

### What the Interviewer Is Testing
Change-size discipline.

### Common Weak Answer
“Fewer PRs means less overhead.”

### Canonical Lesson
- ID: `ENG-04.05`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/05-Pull-Request.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Definition

### Question
What is the purpose of code review beyond finding bugs?

### Expected Answer
Review spreads knowledge, checks design and maintainability, reinforces shared standards, and distributes ownership so no single person is the only expert. It asks whether the change is appropriate and safe for the team’s codebase, not only whether it compiles. Good reviews give specific, respectful, actionable comments and separate blocking defects from taste. Misconception: “reviews exist to catch typos.” Decision: as a reviewer, prioritize correctness, API contracts, and risk; as an author, make intent obvious so review time goes to judgment, not archaeology. Automated lint/test gates complement—but do not replace—human review (CI detail is outside ENG-04).

### What the Interviewer Is Testing
Review as a team practice.

### Common Weak Answer
“It’s for catching typos and bugs.”

### Canonical Lesson
- ID: `ENG-04.06`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/06-Code-Reviews.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
You are reviewing a large PR that mixes a refactor, a bug fix, and a new feature. What do you do?

### Expected Answer
Ask the author to split into focused changes—or, if unblockable now, review by concern and call out high-risk areas explicitly. Mixed PRs hide regressions, complicate bisect/revert, and overload reviewers. State concrete reasons (blast radius, test gaps) and propose a split order rather than approving on trust or only nitting style. Misconception: “approve; the author knows the code.” Decision: request separation of refactor vs behavior change at minimum; block merge if risk cannot be assessed. Prefer process correction over heroics—small PRs next time.

### What the Interviewer Is Testing
Practical review judgment and communication.

### Common Weak Answer
“Approve it; the author knows the code.”

### Canonical Lesson
- ID: `ENG-04.05` / `ENG-04.06`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/06-Code-Reviews.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q10 — How

### Question
How does semantic versioning communicate change, and when must the MAJOR version increase?

### Expected Answer
SemVer’s MAJOR.MINOR.PATCH signals consumer impact: PATCH for backward-compatible fixes, MINOR for backward-compatible features, MAJOR when you introduce incompatible API or behavior changes consumers must adapt to. The number is a contract only if teams classify changes honestly; a “release” is the published artifact and notes, not the integer alone. Misconception: “bump whatever number when you ship.” Decision: before tagging, ask whether existing clients can upgrade without code changes—if not, bump MAJOR and document migration. Automation of publishing pipelines is out of ENG-04 scope.

### What the Interviewer Is Testing
Versioning as a contract.

### Common Weak Answer
“Bump the number whenever you release.”

### Canonical Lesson
- ID: `ENG-04.07`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/07-Semantic-Versioning-and-Releases.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q11 — Architecture

### Question
Describe a safe collaborative workflow from a reported problem to a published release.

### Expected Answer
Capture the problem as a tracked issue; update from the agreed base branch; create a short-lived branch; make small, well-described commits; open a PR linked to the issue; obtain review and address feedback; integrate via merge or rebase per team policy; choose a SemVer bump matching impact; publish release notes/artifacts. Each step preserves traceability from symptom → change → version. Misconception: “push to main and tell the team.” Boundary: build/deploy automation and production rollout gates are not ENG-04-owned. Decision: never skip the review/link steps for “small” fixes that still ship to others.

### What the Interviewer Is Testing
Systems view of the workflow.

### Common Weak Answer
“Push to main and tell the team.”

### Canonical Lesson
- ID: `ENG-04.08` / `ENG-04.09`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/09-Collaborative-Development.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Debugging

### Question
A feature broke sometime in the last 50 commits. How do you use version control to locate the cause, and why does commit hygiene matter?

### Expected Answer
Use bisection: identify a known-good and known-bad revision, then binary-search with automated or manual tests until the first bad commit; inspect that diff and its linked issue/PR. Focused, well-messaged commits make the culprit obvious and often revertable in isolation; giant mixed commits make the “first bad” result a vague blob. Misconception: reading all 50 commits linearly or rewriting history to “find” the bug. Decision: invest in atomic commits continuously so future bisects are cheap; when bisect lands on a mixed commit, split future work and consider targeted revert plus re-apply of the safe parts.

### What the Interviewer Is Testing
Using history as an engineering tool.

### Common Weak Answer
“Read all 50 commits by hand” or “check out the old version and rewrite.”

### Canonical Lesson
- ID: `ENG-04.01` / `ENG-04.09`
- Path: `docs/01-ENG/ENG-04-Version-Control-and-Collaborative-Development/01-Git-Fundamentals.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`
