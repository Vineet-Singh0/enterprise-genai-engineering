# Lab Phase 3 Report — LAB-05 + LAB-06

**Mode:** Controlled Lab Generation — Phase 3  
**Scope:** LAB-05 Stateful Agent + Human Approval · LAB-06 Agent Evaluation Harness  
**Stop condition:** met (no LAB-07+)

---

## LAB-05

### Identity / path

| Field | Value |
|---|---|
| lab_id | LAB-05 |
| title | Stateful Agent and Human Approval |
| type | build |
| difficulty | advanced |
| path | `interview-readiness/labs/AGT/stateful-approval-mini/` |

### Files created

```text
src/state.py, tools.py, policy.py, checkpoint.py, runtime.py, __main__.py, __init__.py
run_tests.py, requirements.txt, README.md
```

No prior seed (new lab).

### Canonical mapping

```yaml
primary: [AGT-04.01, AGT-04.02, AGT-06.02, AGT-06.03, AGT-07.01, AGT-07.02]
supporting: [AGT-02.01, PROD-06.01]
reference_only: [AGT-11.01, ENT-04.README]
```

### Domains

AGT (primary), LLM (map domain; policy is teaching substitute), PROD (supporting continuity pointer).

### State model

- `AgentState` — execution condition  
- `StepContext` — per-step assembled view  
- `MemoryStore` — retained profile/draft (tiny; not production memory)

### Approval boundary

`send_refund` is high-risk. Runtime pauses at `awaiting_approval`, checkpoints JSON state, and executes send **only** after `approved`. Reject/timeout never execute send.

### Checkpoint / resume

Local JSON checkpoint (`checkpoint.py`). Resume preserves `completed_tools` and memory; does not cold-restart.

### Tests

```text
uv run --python 3.12 python run_tests.py
→ 7 passed, 0 failed
```

### Measured demos

```text
uv run --python 3.12 python -m src --demo all

approve:  pause → completed; completed_tools includes send_refund
reject:   pause → terminated_rejected; send_refund NOT executed
timeout:  pause → terminated_approval_timeout; send_refund NOT executed
```

### Failure scenarios

A approved · B rejected · C resume continuity · D timeout — all implemented.

### Limitations

- CLI-simulated human (not a UI)
- JSON checkpoint ≠ production durable workflow platform
- Minimal continuity on reject (discard pending send), not full compensation saga
- No ENT IAM / AGT-11 containment

---

## LAB-06

### Identity / path

| Field | Value |
|---|---|
| lab_id | LAB-06 |
| title | Agent Evaluation Harness |
| type | evaluate |
| difficulty | intermediate |
| path | `interview-readiness/labs/AGT/agent-evaluation-harness-mini/` |

### Files created

```text
src/agent_fixture.py, cases.py, scorers.py, harness.py, __main__.py, __init__.py
run_tests.py, requirements.txt, README.md
```

### Canonical mapping

```yaml
primary: [AGT-10.01, AGT-10.02, AGT-10.03]
supporting: [AGT-02.02, AGT-03.02, LLM-08.01]
reference_only: [PROD-11.02, RET-10.02]
```

### Domains

AGT (primary), LLM (supporting boundary — no LLM judge).

### Evaluation dataset

10 deterministic cases (`case-01`…`case-10`) covering success, wrong tool, unknown tool, tool failure, no-progress, over-budget, edge no-op.

### Evaluation dimensions

`task_success` · `tool_call_accuracy` · `trajectory_ok` · `termination_ok` · `failure_behavior_ok`

### Trajectory capture

Observable steps only (`tool`, `ok`, `error`, status, termination). No hidden CoT.

### Scoring methodology

Per-case mean of 5 booleans; **overall** = mean across cases. Documented as lab-scale, not a validated production score.

### Tests

```text
uv run --python 3.12 python run_tests.py
→ 9 passed, 0 failed
```

### Measured results

```text
Cases: 10
Task success: 9/10
Tool-call accuracy: 9/10
Trajectory ok: 8/10
Termination correctness: 9/10
Failure behavior ok: 10/10
Overall: 0.900

Failures:
  case-04 → wrong_tool / missing_required_tool / …
  case-08 → exceeded_step_budget
```

### Failure analysis

Harness emits labels + reasons so learners can separate agent vs tool vs trajectory vs termination vs case-spec issues.

### Limitations

- Tiny case set; deterministic fixture; no LLM-as-judge; no eval SaaS

---

## Cross-Lab Validation

| Check | Result |
|---|---|
| Ownership | Apply-only; docs untouched |
| Boundary | LAB-05 builds state/approval; LAB-06 measures behavior |
| Duplication | LAB-06 uses independent `agent_fixture` (no LAB-03/05 imports) |
| Reproducibility | stdlib, local, deterministic |
| Framework discipline | No LangGraph/LangChain/RAGAS/etc. |
| Multi-domain | LAB-05 AGT/LLM/PROD; LAB-06 AGT/LLM |
| LAB-03 relationship | Prerequisite intuition only; not rebuilt |

---

## Validation

```text
validate-labs: OK (labs_in_map=13 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'])
validate-generated-artifacts: OK (155 files)
validate-links: checked=2150 missing=0
validate-ownership: OK
```

---

## Manifest updates

- LAB-05 / LAB-06 → `status: implemented` + `seed_path` + `existing_seeds` entries  
- LAB-07+ unchanged

---

## Regression

```text
docs/: unchanged
LAB-01: unchanged
LAB-02: unchanged
LAB-03: unchanged
LAB-04: unchanged
cheatsheets/: unchanged (73)
interview/: unchanged (75)
LAB-07+: not generated
```

---

## Verdict

```text
READY FOR PHASE 4
```

**STOP.**
