---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENG-05.01
  - ENG-05.02
  - ENG-05.03
  - ENG-05.04
  - ENG-05.05
  - ENG-05.06
  - ENG-05.07
  - ENG-05.08
  - ENG-05.09
  - ENG-05.10
  - ENG-05.11
  - ENG-05.12
  - ENG-05.13
  - ENG-05.14
  - ENG-05.15
  - ENG-05.README
concepts_tested:
  - Linux filesystem shell and file operations
  - Users permissions and processes
  - Packages environment variables and dependency isolation
  - Shell scripting networking basics and troubleshooting
  - Reproducible development environments
---

# Interview Set — Linux & Development Environment (ENG-05)

> **Mode:** test · Canonical teaching remains in ENG-05  
> Containers, CI/CD, cloud infrastructure, and advanced administration are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-05 lesson interview sections.
- **New IR framing** for systematic troubleshooting and reproducibility reasoning.

---

## Q1 — Definition

### Question
What actually makes up a development environment, and why is “I installed Python and an editor” an incomplete setup?

### Expected Answer
A development environment is the full stack needed to build and run the work: OS and shell, runtimes and CLIs, project dependencies, configuration and credentials/access, and a documented project layout. Installing a language plus an editor omits verified tooling versions, isolated dependencies, required env config, and setup steps—so teammates and future-you cannot reproduce “works on my machine.” Distinguish system-level tools from project-level packages and verify with a fresh shell or machine. Misconception: editor + runtime equals readiness. Boundary: containers and cloud provisioning are later domains, not the definition. Decision: write and test a setup checklist that another engineer can follow cold.

### What the Interviewer Is Testing
Development-environment composition and setup completeness.

### Common Weak Answer
“Install Python and VS Code and you’re done.”

### Canonical Lesson
- ID: `ENG-05.09`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/09-Development-Environment-Setup.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
When copying, moving, or removing project files from the shell, what safety practices matter—especially with recursive operations?

### Expected Answer
Confirm the current working directory and whether paths are absolute or relative before acting; inspect with `ls`/`find` (or equivalent) before destructive commands. Recursive remove/copy can wipe or overwrite far more than intended if a path is wrong or a variable expands empty. Quote paths, preview wildcards, and treat `rm -r` as high-risk. Distinguish “file not found” from permission or filesystem problems rather than escalating privileges to force success. Misconception: “just `rm -rf` from the project root.” Decision: prefer dry-run or rename-first for irreversible ops; never run recursive delete with untrusted expansions. Advanced admin recovery is out of ENG-05 scope.

### What the Interviewer Is Testing
Safe Linux file and directory operations.

### Common Weak Answer
“Just run `rm -rf` from the project root.”

### Canonical Lesson
- ID: `ENG-05.04`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/04-Files-Directories-and-File-Operations.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How do pipes and redirection let you compose commands, and why do exit codes matter?

### Expected Answer
A pipe connects one command’s standard output to the next command’s standard input; redirection binds streams to or from files so you can capture, append, or supply input without rewriting tools. Small utilities compose into workflows while each stays focused. Exit codes report success versus failure so scripts and callers can branch, stop, or alert—ignoring them lets partial failures look like success. Misconception: “pipes just chain commands” with no stream or failure model. Decision: check `$?` (or `set -e` / pipefail where appropriate) in scripts; never assume a piped pipeline succeeded because the last stage printed something.

### What the Interviewer Is Testing
Shell composition model.

### Common Weak Answer
“Pipes are for chaining commands” with no mention of streams or failure handling.

### Canonical Lesson
- ID: `ENG-05.03`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/03-Shell-and-Command-Line.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Debugging

### Question
A script fails with “permission denied.” How do you diagnose it without resorting to `chmod 777` or `sudo`?

### Expected Answer
Identify who runs the command (user and groups), which path is denied, and which access is required—read, write, execute, including directory traverse bits. Inspect ownership and mode, then grant the minimum change: correct owner/group or a specific bit for the right principal. Overly broad modes (`777`) and reflexive `sudo` create security risk and hide the real misconfiguration (wrong tree, wrong user, missing execute on a directory). Misconception: privilege escalation as first aid. Decision: fix identity and least privilege; only elevate when the operation truly requires admin rights and you understand why.

### What the Interviewer Is Testing
Least-privilege diagnostic discipline.

### Common Weak Answer
“Run it with sudo or make it 777.”

### Canonical Lesson
- ID: `ENG-05.05`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/05-Users-Groups-and-Permissions.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
How do you find and stop a runaway process, and what is the difference between a graceful and a forced termination?

### Expected Answer
Locate the process by name or resource usage, obtain its PID, and send a termination signal. A graceful signal (e.g., SIGTERM) lets the process flush buffers, close files, and release resources; a forced kill (SIGKILL) ends it immediately with no cleanup, risking corrupted temp state or orphaned locks. Prefer graceful first; escalate only if the process ignores soft signals. Misconception: “always `kill -9`.” Boundary: ENG-05 covers developer process control; deep kernel scheduling belongs elsewhere. Decision: confirm you have the right PID, try graceful stop, verify exit, then force only as last resort and check for leftover artifacts.

### What the Interviewer Is Testing
Process management and signals.

### Common Weak Answer
“Always use kill -9.”

### Canonical Lesson
- ID: `ENG-05.06`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/06-Processes-and-Process-Management.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Comparison

### Question
Compare an OS package manager with a language-level package manager. Why can mixing them cause problems?

### Expected Answer
OS package managers install and upgrade system-wide software and libraries under distro policy; language managers (pip, npm, etc.) install project-scoped dependencies into environments. Mixing them—e.g., `sudo pip` into system Python—can overwrite or conflict with distro-managed components, yield version clashes, and make setups unrepeatable across machines. Keep project deps in isolated environments; use OS packages for system tools. Misconception: “they both just install stuff.” Decision: never use language package managers to mutate the system interpreter; declare project deps separately and document which tool owns which layer.

### What the Interviewer Is Testing
Dependency-source awareness.

### Common Weak Answer
“They both just install stuff.”

### Canonical Lesson
- ID: `ENG-05.07` / `ENG-05.10`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/07-Package-Management.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q7 — Trade-off

### Question
What are the benefits and risks of using environment variables for configuration?

### Expected Answer
Environment variables separate config from code, vary easily per environment, and are inherited by child processes—convenient for ports, feature flags, and non-secret settings. Risks include no schema or validation, easy typos/omissions, and leakage via logs, process listings (`ps`), or shell history; they are not a secrets vault. Misconception: “env vars are the secure way to store secrets.” Decision: use env vars for low-sensitivity config with documented names and defaults; put secrets in a proper secret store or OS-backed mechanism, inject at runtime, and never commit them. Production secret platforms are outside ENG-05 depth.

### What the Interviewer Is Testing
Config management and secret-handling awareness.

### Common Weak Answer
“Env vars are the secure way to store secrets.”

### Canonical Lesson
- ID: `ENG-05.08`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/08-Environment-Variables-and-Configuration.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why do projects need isolated dependencies, and what does a virtual environment not isolate?

### Expected Answer
Projects pin different library versions; a shared global install lets one project’s upgrade break another and makes builds non-reproducible. A virtual environment isolates language-level packages (and usually the interpreter path) per project so installs do not collide. It does not isolate the OS, system libraries, kernel, or processes the way containers or VMs do—so it is not a full environment boundary. Misconception: “a venv is basically a container.” Decision: always use a per-project venv (or equivalent) for app deps; escalate to containers only when you need OS-level reproducibility—owned outside ENG-05 as a deeper topic.

### What the Interviewer Is Testing
Isolation scope and its limits.

### Common Weak Answer
“A venv is basically a container.”

### Canonical Lesson
- ID: `ENG-05.10`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/10-Virtual-Environments-and-Dependency-Isolation.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
A shell script deletes the wrong directory when a variable is unset. What went wrong, and how do you write the script defensively?

### Expected Answer
An unset or empty variable expanded into a dangerous path (e.g., `rm -rf /$DIR` becoming `rm -rf /`), and the script continued after failed checks. Defense: quote expansions, validate required inputs, enable nounset and exit-on-error (`set -u` / `set -e`, and `pipefail` when piping), check exit codes, and dry-run destructive paths. Keep shell scripts small; move complex logic to a real language. Misconception: “be careful when typing” as the only control. Decision: treat untrusted or optional variables as fatal until validated; never concatenate unquoted paths into recursive delete.

### What the Interviewer Is Testing
Scripting safety and failure handling.

### Common Weak Answer
“Be careful when typing.”

### Canonical Lesson
- ID: `ENG-05.11`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/11-Shell-Scripting-Fundamentals.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q10 — Debugging

### Question
A local service is running but a client cannot connect to it. Which Linux-level checks do you perform, in order?

### Expected Answer
Confirm the process is alive; verify it listens on the expected address and port (and interface—localhost vs all interfaces); check that the name resolves to the intended address; test reachability locally then from the client host; read service logs for bind/auth errors. Change one layer at a time so you know which check failed. Misconception: restarting blindly. Boundary: conceptual networking depth (TCP/TLS/HTTP) is ENG-06; ENG-05 owns the developer Linux checks. Decision: stop at the first failing layer and fix that before touching application business logic.

### What the Interviewer Is Testing
Ordered developer-level network diagnosis.

### Common Weak Answer
“Restart the server and see.”

### Canonical Lesson
- ID: `ENG-05.12`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/12-Linux-Networking-Basics.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
An application worked yesterday and fails to start today. Describe a systematic troubleshooting approach.

### Expected Answer
Read the error message and recent logs first; establish what changed—config, environment variables, dependencies, permissions, disk space, ports, credentials. Check process state and resource exhaustion. Form one hypothesis, test it, observe, then iterate; avoid changing many variables at once. Record findings so the next attempt is informed. Misconception: “reinstall everything.” Decision: prefer evidence over shotgun fixes; restore the last known-good config when a change is implicated. Broader production incident process is outside ENG-05; here the skill is local, methodical diagnosis.

### What the Interviewer Is Testing
Method over command trivia.

### Common Weak Answer
“Reinstall everything.”

### Canonical Lesson
- ID: `ENG-05.13`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/13-Logs-and-System-Troubleshooting.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Architecture

### Question
What makes a development environment reproducible, and what is the cost of “works on my machine” setups?

### Expected Answer
Reproducibility means every input needed to recreate the environment—tool and dependency versions, configuration, and setup steps—is declared in versioned files and scripts so any teammate can rebuild it. Undocumented “works on my machine” setups cause slow onboarding, heisenbugs that appear only on some laptops, and untraceable drift. Misconception: “just use Docker” as a substitute for declaring inputs—containers help but are not the definition, and deep container/CI ownership lies elsewhere. Decision: pin versions, automate setup, and verify on a clean machine before calling the environment done.

### What the Interviewer Is Testing
Reproducibility as an engineering property.

### Common Weak Answer
“Just use Docker.”

### Canonical Lesson
- ID: `ENG-05.15`
- Path: `docs/01-ENG/ENG-05-Linux-and-Development-Environment/15-Reproducible-Development-Environments.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`
