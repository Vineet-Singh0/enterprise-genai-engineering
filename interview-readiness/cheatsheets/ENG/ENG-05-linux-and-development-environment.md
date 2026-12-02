---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Linux filesystem shell and file operations
  - Users permissions and processes
  - Packages environment variables and dependency isolation
  - Shell scripting networking basics and troubleshooting
  - Reproducible development environments
---

# Cheatsheet — ENG-05 Linux & Development Environment

> **Mode:** compress · Does **not** own kernel internals, advanced sysadmin, Docker internals, Kubernetes, CI/CD, cloud/IaC, or security hardening (PROD/ENT); OS theory is ENG-01, Git is ENG-04

## Chapter

`ENG-05` — Linux & Development Environment

## Core Definition

- **Linux as dev environment:** the common platform for development and servers; engineering usage, not administration.
- **Filesystem hierarchy:** a single rooted tree; absolute vs relative paths.
- **Shell:** command interpreter; composes tools via pipes, redirection, and exit codes.
- **Permissions:** owner/group/other with read/write/execute bits; least privilege.
- **Process management:** inspect, signal, and terminate running programs (PID, state, signals).
- **Package manager:** installs software and dependencies from repositories with version tracking.
- **Environment variables:** key–value runtime configuration inherited by child processes.
- **Virtual environment:** per-project dependency isolation.
- **Shell script:** automates repeatable command sequences.
- **Reproducible environment:** same setup reconstructible from declared inputs, on any machine.

## Mental Model

```text
Shell command → process (inherits env vars, user, working dir)
  → resolves paths in filesystem tree → permission check by user/group
  → uses packages/interpreters found via PATH
  → writes outputs/logs; exit code reports success
Troubleshoot: logs → process state → files/permissions → config/env → network
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Shell vs terminal vs OS | Interpreter vs window vs kernel services |
| Absolute vs relative path | Behavior changes with working directory |
| Environment variable vs config file | Process-inherited runtime value vs persisted file |
| OS package manager vs language package manager | System-wide vs project/language dependencies |
| Virtual environment vs container/VM | Dependency isolation vs broader isolation (out of scope) |
| `chmod` vs `chown` | Change access bits vs change ownership |
| Reproducible vs "works on my machine" | Declared, rebuildable setup vs tribal state |
| Linux networking basics vs ENG-06 | Developer diagnostics vs networking concepts |

**CLI productivity (`.14`):** Prefer a small composable toolbox (pipes, `grep`/`find`, history search, aliases) over memorizing flags—workflows beat command trivia.

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Env vars for config | Simple, per-environment | Leaks in logs/shell history; no structure |
| Shell scripts | Fast automation | Fragile, hard to test beyond small size |
| Running as root | Avoids permission errors | Security and accidental-damage risk |
| Pinning dependencies | Reproducibility | Staleness, upgrade effort |
| Global installs | Convenience | Version conflicts across projects |

## Common Failure Modes

- "Permission denied" fixed by `chmod 777` or `sudo` instead of understanding ownership
- Wrong PATH/interpreter: commands run a different version than expected
- Unquoted variables or paths with spaces breaking scripts
- Secrets committed or echoed via environment/logs
- Dependencies installed globally, colliding between projects
- Scripts ignoring exit codes (failures silently continue)
- Troubleshooting by guessing instead of reading logs first
- Destructive commands (`rm -rf`) with wrong working directory

## Interview Traps

- "`sudo` fixes permission problems"
- "Environment variables are secure storage"
- "A virtual environment is the same as Docker"
- Command memorization with no explanation of why it works
- Drifting into containers/K8s/CI answers (later domains)

## High-Value Interview Questions

1. How do you diagnose a "permission denied" error without using `chmod 777`?
2. Why does the same command behave differently across shells or machines (PATH, env, versions)?
3. How would you troubleshoot a service that fails to start?
4. What makes a development environment reproducible?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Linux / filesystem / shell | [`docs/01-ENG/ENG-05-Linux-and-Development-Environment/01-Linux-Fundamentals.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/01-Linux-Fundamentals.md) · [`02-Linux-Filesystem.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/02-Linux-Filesystem.md) · [`03-Shell-and-Command-Line.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/03-Shell-and-Command-Line.md) | Compressed |
| File operations / permissions | [`04-Files-Directories-and-File-Operations.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/04-Files-Directories-and-File-Operations.md) · [`05-Users-Groups-and-Permissions.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/05-Users-Groups-and-Permissions.md) | Compressed |
| Processes / packages / config | [`06-Processes-and-Process-Management.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/06-Processes-and-Process-Management.md) · [`07-Package-Management.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/07-Package-Management.md) · [`08-Environment-Variables-and-Configuration.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/08-Environment-Variables-and-Configuration.md) | Compressed |
| Dev environment / isolation | [`09-Development-Environment-Setup.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/09-Development-Environment-Setup.md) · [`10-Virtual-Environments-and-Dependency-Isolation.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/10-Virtual-Environments-and-Dependency-Isolation.md) | Compressed |
| Scripting / networking / troubleshooting | [`11-Shell-Scripting-Fundamentals.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/11-Shell-Scripting-Fundamentals.md) · [`12-Linux-Networking-Basics.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/12-Linux-Networking-Basics.md) · [`13-Logs-and-System-Troubleshooting.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/13-Logs-and-System-Troubleshooting.md) | Compressed |
| CLI productivity / reproducibility | [`14-Development-Tools-and-CLI-Productivity.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/14-Development-Tools-and-CLI-Productivity.md) · [`15-Reproducible-Development-Environments.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/15-Reproducible-Development-Environments.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-05-Linux-and-Development-Environment/Readme.md`](../../../docs/01-ENG/ENG-05-Linux-and-Development-Environment/Readme.md) | Boundaries |

## Notes

- Containers, CI/CD, model serving, cloud, and K8s → PROD/ENT. Process theory → ENG-01; networking concepts → ENG-06; Git → ENG-04. ENG-05 supplies practical Linux usage only.
