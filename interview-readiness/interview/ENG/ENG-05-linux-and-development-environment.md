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
A development environment is the combination of OS, shell, runtimes, tools, project dependencies, configuration, credentials/access, and project layout needed to build and run the work. Installing a language and an editor omits verified tooling, isolated dependencies, required env config, and documented setup steps—so teammates and future-you cannot reproduce the environment. Distinguish system-level tools from project-level dependencies and verify the setup rather than assuming it.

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
Confirm the current working directory and whether paths are absolute or relative before acting; prefer inspecting with `ls`/`find` before destructive commands. Recursive remove/copy can wipe or overwrite far more than intended if a path is wrong or a variable expands empty. Quote paths, avoid wildcards you have not previewed, and treat `rm -r` as high-risk. Distinguish “file not found” from permission or filesystem problems rather than forcing with elevated privileges.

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
A pipe feeds one command’s standard output to another’s input; redirection sends streams to or from files. Small tools combine into larger workflows. Exit codes report success or failure so scripts and callers can react—ignoring them lets failures pass silently.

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
Identify who runs it (user/groups), the file or directory involved, and the needed access (read, write, execute, including directory traversal). Inspect ownership and mode bits, then grant the minimum required—correct owner/group or a specific bit. Overly broad permissions create security risk and mask the real misconfiguration.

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
Locate it by name or resource usage, get its PID, and send a termination signal. A graceful signal lets the process clean up (flush, close, release resources); a forced kill terminates immediately without cleanup and risks corrupted state. Try graceful first and escalate if needed.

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
OS package managers install system-wide software and libraries; language managers install project-level dependencies. Mixing them can overwrite or conflict with system-managed components, producing version clashes and unrepeatable setups. Keep project dependencies isolated from system packages.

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
They separate config from code and vary easily per environment, and child processes inherit them. Risks: no structure or validation, easy to misspell or omit, and exposure through logs, process listings, or shell history—so they are not a secure vault for secrets.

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
Different projects need different dependency versions; shared installs cause conflicts and unrepeatable builds. A virtual environment isolates language-level packages per project. It does not isolate the OS, system libraries, or processes the way containers or VMs do, so it is not a full environment boundary.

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
An unset or empty variable expanded into a broader path, and the script continued after the failure. Defensive practice: quote variables, validate inputs, fail on unset variables and command errors, check exit codes, and test destructive logic with dry runs. Keep scripts small; move complex logic to a real language.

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
Confirm the process is up, check it listens on the expected address and port (and on the right interface), verify the name resolves to the right address, test local then remote reachability, and read service logs. Isolate one layer at a time. Conceptual networking depth is owned by ENG-06.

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
Read the error and recent logs first; establish what changed (config, environment, dependencies, permissions, disk, ports); check process state and resources; form one hypothesis, test it, and verify. Avoid changing multiple things at once, and record findings. Evidence precedes fixes.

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
Reproducibility comes from declaring every input—tool and dependency versions, configuration, setup steps—in versioned files and scripts, so any teammate can rebuild it. Undocumented setups cause onboarding delays, inconsistent bugs, and untraceable differences between machines. Containers are a later-domain option, not the definition.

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
