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
It records who changed what and why, enables comparison and restoration of past states, supports parallel work through branches, and makes integrating multiple contributors’ changes manageable. A backup stores copies; version control preserves meaningful, navigable history.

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
The working directory holds your editable files; the staging area collects the exact changes intended for the next commit; the repository stores committed history. Staging lets you compose focused commits from a messy working state instead of committing everything.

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
Git is the distributed version-control system and history model; GitHub (like GitLab or Bitbucket) is a hosting platform adding pull requests, issues, and access control around Git repositories. Knowing the difference avoids tying workflow concepts to one vendor’s features.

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
Long-lived branches isolate work but diverge, producing larger conflicts and delayed feedback. Short-lived branches integrate often and keep conflicts small but need small changes and a way to land incomplete work safely. Choose by team size, release needs, and review capacity.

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
Merge combines histories with a merge commit, preserving the real branching record. Rebase replays commits on a new base, producing linear history but new commit identities. Rebase local, unshared work to tidy it; merge when history is shared or preserving context matters.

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
Rebase rewrote commits others already built on, so their local history no longer matches the remote. Recovery means coordinating, resetting or rebasing local work onto the new history carefully. Prevention: do not rewrite shared history, protect shared branches, and agree on team rules.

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
Reviewers can hold the whole change in their head, give accurate feedback, and spot defects. Small PRs are quicker to approve, easier to revert, and reduce conflict. Large mixed PRs get superficial review and make blame and rollback harder.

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
Review shares knowledge, checks design and maintainability, enforces shared standards, and distributes ownership. It evaluates whether a change is appropriate and safe. Good reviews give specific, respectful, actionable feedback and distinguish blocking issues from preferences.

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
Ask the author to split it into focused changes, or at minimum review by concern and flag risk areas. Mixed changes hide regressions and complicate revert. State specific reasons and propose a split rather than rubber-stamping or only commenting on style.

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
MAJOR.MINOR.PATCH signals impact: PATCH for backward-compatible fixes, MINOR for backward-compatible features, MAJOR for incompatible changes consumers must adapt to. Versions only help if teams honestly classify changes; a release is the published version, not the number itself.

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
Track the problem as an issue; branch from the up-to-date base; make small, well-described commits; open a PR linked to the issue; get review and address feedback; integrate via merge or rebase per team policy; assign a version reflecting impact and publish a release. Each step preserves traceability and quality control.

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
Bisect the history—test a known-good and known-bad commit and binary-search to the first bad one—then inspect that diff and linked issue/PR. Focused commits with clear messages make the culprit identifiable and revertable; giant mixed commits make the result ambiguous.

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
