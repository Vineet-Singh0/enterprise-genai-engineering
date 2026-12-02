# System Design Layer — Phase 0 Architecture Report

**Mode:** Phase 0 architecture only (no pack generation)  
**Date:** 2026-12-01  
**Status:** Awaiting review before Phase 1 generation

---

## 1. Decision Summary

| Decision | Choice |
|---|---|
| Portfolio shape | Curated **8** packs (SD-01…SD-08) |
| Format | Timed interview packs (**45–60 min**) |
| Chapter clones | **No** — not 72 system-design wraps |
| `docs/` | Immutable |
| Frozen layers | cheatsheets / interview chapter sets / labs untouched |
| Generation this phase | **None** — map + template + validator only |

---

## 2. Layer Placement

```text
docs/            → LEARN
cheatsheets/     → COMPRESS   (FROZEN)
interview/       → TEST       (chapter sets frozen)
labs/            → APPLY runnable (FROZEN)
system-design/   → APPLY architecture judgment (NEW — empty until generation)
```

System design is a **cross-domain interview mode**, consistent with [interview-map.yaml](../manifest/interview-map.yaml) proposed `system-design/` folder. It complements labs (runnable apply) with timed design judgment.

---

## 3. Curated Portfolio

| ID | Title | Domains | Related labs | Status |
|---|---|---|---|---|
| SD-01 | Internal RAG Knowledge Assistant | RET, LLM, PROD | LAB-01, LAB-02 | planned |
| SD-02 | Tool-Using Support Agent with Human Approval | AGT, LLM, PROD | LAB-03, LAB-05, LAB-09 | planned |
| SD-03 | Production LLM API Serving Edge | PROD, LLM, ENG | LAB-07 | planned |
| SD-04 | Retrieval and Generation Evaluation System | RET, LLM, AGT | LAB-02, LAB-06, LAB-08 | planned |
| SD-05 | Untrusted Content and Prompt-Injection Defenses | AGT, PROD, LLM | LAB-09 | planned |
| SD-06 | Enterprise AI Capability and Control Architecture | ENT, PROD, AGT | LAB-13 | planned |
| SD-07 | Hybrid and Multimodal Retrieval Product Slice | RET, LLM, AIF | LAB-01 | planned |
| SD-08 | Cost Latency and Reliability under Load | PROD, LLM, ENT | LAB-07 | planned |

**Source of truth:** [manifest/system-design-map.yaml](../manifest/system-design-map.yaml) (`curated: true`, `status: phase-0-architecture`).

All declared `canonical_lessons` IDs were checked against `curriculum.json` (validator enforces presence).

---

## 4. Domain Coverage

Seven-domain representation via pack `domains` lists:

```text
ENG ✓  AIF ✓  LLM ✓  RET ✓  AGT ✓  PROD ✓  ENT ✓
```

Coverage is capability-driven, not equal pack counts per domain.

---

## 5. Artifact Contract

Expanded template: [templates/system-design.md](../templates/system-design.md)

Frontmatter requires:

- `artifact_type: system-design`
- `mode: design`
- `sd_id`, `domains`, `canonical_lessons` (primary / supporting / reference_only)
- `difficulty`, `estimated_time`, `related_labs`

Body sections: Problem/Users, Requirements, Constraints, Architecture, Data/Retrieval, Model/LLM, Tools/Orchestration (as relevant), Evaluation, Failure Modes, Security, Cost/Latency, Scaling, Trade-offs, Interview Discussion Points (5–8), Canonical Lessons, Notes/Non-goals.

**Principles:**

- Framework-free architecture first
- Neighbor domains as boundaries, not re-teaching
- No fabricated benchmarks
- Defensive security design only (SD-05) — not an exploit tutorial

---

## 6. Infrastructure Created

| Path | Action |
|---|---|
| `templates/system-design.md` | Expanded IR contract |
| `manifest/system-design-map.yaml` | Curated v1 map — 8 planned packs |
| `scripts/validate-system-design.py` | **New** validator |
| `system-design/.gitkeep` | Empty root for future packs |
| `reports/system-design-architecture-report.md` | This report |

**Not created:** any SD-0N pack content, project stories, debugging packs, LAB-11.

---

## 7. Validation

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-system-design.py
```

**Result (Phase 0 smoke):**

```text
validate-system-design: OK (packs_in_map=8 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'] status_phase0=phase-0-architecture)
```

Also re-checked:

```text
validate-labs: OK
docs/: clean
```

Validator behavior:

- Required map keys / domains / difficulty / status
- Lesson ID shape **and** membership in `curriculum.json`
- `path` existence enforced only when `status: implemented`
- Generated pack markdown section/frontmatter checks when artifacts appear later

---

## 8. Generation Order (after review)

```text
Phase 1  SD-01 RAG + SD-03 Serving
Phase 2  SD-02 Agent + SD-05 Guardrails
Phase 3  SD-04 Eval + SD-08 Cost/reliability
Phase 4  SD-06 Enterprise + SD-07 Hybrid/multimodal
```

Do **not** start Phase 1 until this Phase 0 report is reviewed.

---

## 9. Ownership / Non-goals

| Must | Must not |
|---|---|
| Apply multi-domain design judgment | Re-teach `docs/` chapters |
| Point to canonical lessons + related labs | Become a second interview bank |
| Stay vendor-neutral by default | Ship LangChain-first “architecture” |
| Keep `docs/` / CS / IV / labs frozen | Regenerate cheatsheets or labs |
| Label assumptions | Invent production metrics |

---

## 10. Stop Condition

```text
PHASE 0 COMPLETE — AWAITING REVIEW
```

Next step after approval: **Phase 1 generation** (`SD-01` + `SD-03` only).
