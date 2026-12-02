# Lab Architecture Report — Phase 0

**Mode:** architecture + infrastructure only  
**Status:** STOP for review — no full lab catalog generation  
**docs/:** READ-ONLY (verified clean)

---

## Repository Assessment

### Curriculum (`docs/`)

| Domain | Chapters | Approx. markdown files |
|---|---:|---:|
| ENG | 10 | 118 |
| AIF | 7 | 43 |
| LLM | 10 | 87 |
| RET | 12 | 51 |
| AGT | 12 | 48 |
| PROD | 12 | 49 |
| ENT | 9 | 37 |
| **Total** | **72** | **433** domain markdown (+ READMEs/overviews) |

From `curriculum.json`:

- Lessons (non-README): **354**
- Chapter READMEs: **72**
- Interview headings in lessons: **298**
- Curriculum interview questions (lesson-embedded): **906**
- Python examples in curriculum: **2085**

Canonical IDs follow `DOMAIN-NN` / `DOMAIN-NN.MM` / `DOMAIN-NN.README`.

### Interview-readiness (chapter layer — frozen)

| Artifact | Count |
|---|---:|
| Cheatsheets | 73 files (72 chapters + 1 legacy combined) |
| Interview sets | 75 files (72 chapters + legacy aliases) |
| Status | 🟢 READY TO FREEZE (P0/P1 remediated; P2 polish open) |

Templates present: `templates/cheatsheet.md`, `interview-question.md`, `lab.md`, `system-design.md`  
Manifests: `curriculum.json`, `concept-map.json`, `ownership-overrides.yaml`, `cheatsheet-map.yaml`, `interview-map.yaml`, **`lab-map.yaml` (now curated v2)**  
Validators: `validate-manifest.py`, `validate-links.py`, `validate-ownership.py`, `validate-generated-artifacts.py`, **`validate-labs.py` (new)**

### Existing labs (seeds — do not delete)

| Path | Maps to | Nature |
|---|---|---|
| `labs/RET-LLM/end-to-end-rag-mini/` | LAB-01 seed | Mock dense RAG, deterministic |
| `labs/AGT/agent-runtime-tool-loop-mini/` | LAB-03 seed | Framework-free bounded runtime |

### Tooling

- Package runner: **`uv`** (repo uses `uv run --python 3.12`)
- No root `pyproject.toml` / `requirements.txt` at repo root
- Lab seeds carry local `requirements.txt` + `run_tests.py`
- Pages workflow: `.github/workflows/pages.yml`
- No `reference/` tree present

---

## Seven-Domain Coverage

| Lab | ENG | AIF | LLM | RET | AGT | PROD | ENT |
|---|---|---|---|---|---|---|---|
| LAB-01 RAG | ✓ | — | ✓ | ✓ | — | ✓ | — |
| LAB-02 Retrieval Eval | — | — | ✓ | ✓ | — | — | — |
| LAB-03 Agent Runtime | ✓ | — | ✓ | — | ✓ | — | — |
| LAB-04 MCP | ✓ | — | — | — | ✓ | — | — |
| LAB-05 Stateful + Approval | — | — | ✓ | — | ✓ | ✓ | — |
| LAB-06 Agent Eval | — | — | ✓ | — | ✓ | — | — |
| LAB-07 Production LLM | ✓ | — | ✓ | — | — | ✓ | — |
| LAB-08 LLM Judge | — | — | ✓ | — | ✓ | — | — |
| LAB-12 ML Failure Analysis | ✓ | ✓ | — | — | — | — | — |
| LAB-13 Enterprise Architecture | — | — | ✓ | ✓ | ✓ | ✓ | ✓ |
| LAB-09 Injection (optional) | — | — | ✓ | — | ✓ | ✓ | — |
| LAB-10 LoRA (optional) | — | ✓ | ✓ | — | — | — | — |

**All seven domains appear.** ENT and AIF are covered via design/diagnosis labs rather than forcing coding-shaped ENT labs or chapter-spam AIF labs.

---

## Existing Lab Inventory

- **2 seed implementations** (mini labs) already apply the contract (`mode: apply`, canonical lesson links, tests).
- Prior `lab-map.yaml` was **heuristic proposals-only** (v1) from `build-manifest.py`.
- Phase 0 replaces it with **curated v2** (`curated: true`) and protects it from overwrite.

---

## Proposed Lab Portfolio

### Core (generate in phases)

| ID | Title | Type | Difficulty | Time |
|---|---|---|---|---|
| LAB-01 | End-to-End RAG | build | intermediate | 3–5h |
| LAB-02 | Retrieval Evaluation and Failure Analysis | evaluate | intermediate | 2–4h |
| LAB-03 | Agent Runtime and Tool Loop | build | intermediate | 2–4h |
| LAB-04 | MCP Server and Client | integrate | intermediate | 3–5h |
| LAB-05 | Stateful Agent and Human Approval | build | advanced | 4–6h |
| LAB-06 | Agent Evaluation Harness | evaluate | intermediate | 3–5h |
| LAB-07 | Production LLM Service | design-and-build | advanced | 4–8h |
| LAB-08 | LLM-as-a-Judge Calibration | evaluate | intermediate | 2–4h |
| LAB-12 | ML Model Failure Analysis | debug | intermediate | 2–4h |
| LAB-13 | Enterprise AI Architecture Design | design | advanced | 1.5–3h |

### Optional

| ID | Title | Note |
|---|---|---|
| LAB-09 | Prompt Injection and Agent Guardrails | After LAB-03 + PROD-09 |
| LAB-10 | LoRA Fine-Tuning Mini | Only if reproducible tiny-model path |

### Deferred

| ID | Title | Reason |
|---|---|---|
| LAB-11 | Docker + Kubernetes + CI Evaluation Gate | Infra-heavy; weaker GenAI interview ROI vs LAB-07 extensions |

---

## Cross-Domain Mapping

- **RAG** = RET + LLM (+ ENG/PROD hooks)
- **Agent production path** = AGT + LLM + PROD
- **Enterprise wrap** = ENT design lab references RAG/agent/prod as system reality without re-teaching them
- **AIF** = failure-analysis lab (reasoning), not algorithm zoo

One canonical lab ID per problem — never duplicated under multiple domain folders as separate “chapter labs.”

---

## Canonical Lesson Mapping

Every planned lab declares:

```yaml
canonical_lessons:
  primary: [...]
  supporting: [...]
  reference_only: [...]
```

All **95** referenced lesson IDs in curated `lab-map.yaml` resolve against `curriculum.json` (verified).

---

## Lab Types

Supported: `build` · `debug` · `evaluate` · `integrate` · `design-and-build` · `design`

ENT uses `design`; AIF failure lab uses `debug`; MCP uses `integrate`.

---

## Difficulty Distribution

| Level | Labs |
|---|---|
| Beginner | (none in core — foundations absorbed into ENG support roles) |
| Intermediate | LAB-01,02,03,04,06,08,12 |
| Advanced | LAB-05,07,13 (+ optional 09/10) |

---

## Estimated Time

Core portfolio ≈ **28–47 hours** total learner time if all completed sequentially (not required).  
Design lab (LAB-13) stays short by design.

---

## Technology Dependencies

| Lab | Baseline deps | Notes |
|---|---|---|
| Most | Python ≥3.10, stdlib-first | mock mode preferred |
| LAB-07 | FastAPI | real provider mode optional |
| LAB-04 | MCP SDK | **verify current API before coding** |
| LAB-10 | optional ML stack | only if reproducible |

No vendor encyclopedia inside labs. No `reference/` tree exists yet — do not invent one in Phase 0.

---

## Framework-Free vs Framework Extensions

Default progression encoded in manifest notes:

```text
framework-free baseline → understand → optional framework extension → compare
```

LAB-03 explicitly forbids starting from LangGraph. Framework extensions are **Extensions**, not the lab core.

---

## Project Story Candidates

Flagged `project_story_candidate: true`:

- LAB-01, LAB-02, LAB-03, LAB-05, LAB-06, LAB-07, LAB-13  
- Optional: LAB-09

Project stories are **not** written in this phase.

---

## Validation Rules

### New: `scripts/validate-labs.py`

Checks:

- curated `lab-map.yaml` required keys / types / domains / lesson ID shape
- seven-domain representation warning
- existing lab README contract patterns
- Python syntax compile for seed labs
- seed_path existence when declared

### Protected curated map

`build-manifest.py` **skips overwriting** `lab-map.yaml` when `curated: true` and `version >= 2`; writes non-authoritative `lab-map.heuristic.yaml` instead.

### Existing

- `validate-generated-artifacts.py` already validates lab README contracts under `labs/`
- `validate-manifest.py` requires `lab-map.yaml` presence
- `git status -- docs/` must stay clean

### Phase 0 validation result

```text
validate-labs: OK
validate-manifest: OK
validate-generated-artifacts: OK
docs/: clean
```

---

## Risks / Open Questions

1. **MCP API churn (LAB-04)** — must verify SDK before generation.
2. **Seed vs full lab** — expand seeds carefully; avoid parallel duplicate labs.
3. **LAB-11 deferred** — confirm with stakeholders if platform track needs it later.
4. **ENT design grading** — needs clear deliverable rubric in generation phase.
5. **P2 IR polish** still open on chapter layer (non-blocking for labs).
6. **PyYAML** required for `validate-labs.py` (`uv run --with pyyaml`).

---

## Recommended Generation Order

```text
Phase 1  LAB-01 (expand RAG seed) + LAB-02
Phase 2  LAB-03 (expand agent seed) + LAB-04
Phase 3  LAB-05 + LAB-06
Phase 4  LAB-07 + LAB-08
Phase 5  LAB-12 + LAB-13   ← completes AIF + ENT coverage
Phase 6  LAB-09 / LAB-10 optional
```

**Do not start Lab 01 implementation until this Phase 0 report is reviewed.**

---

## Infrastructure Created / Updated (this phase)

| Path | Action |
|---|---|
| `manifest/lab-map.yaml` | Replaced with curated v2 portfolio |
| `templates/lab.md` | Expanded runnable lab contract |
| `templates/lab-design.md` | **New** ENT/scenario lab contract |
| `scripts/validate-labs.py` | **New** |
| `scripts/build-manifest.py` | Protect curated lab-map from overwrite |
| `scripts/curriculum_lib.py` | Added `load_yaml` helper |
| `reports/lab-architecture-report.md` | **This report** |

**Not created:** full lab implementations, system-design packs, project stories, new cheatsheets/interview sets, `docs/` changes.

---

## Stop Condition

Phase 0 complete. Awaiting review before any lab generation.
