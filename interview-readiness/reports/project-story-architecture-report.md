# Project Stories — Phase 0 Architecture Report

**Date:** 2026-12-01  
**Mode:** architecture + scaffolding only (generation follows)  
**Layer:** `project-stories/` · mode **narrate**

---

## 1. Why this layer exists

Interview loops ask both:

| Ask | Existing layer |
|---|---|
| “Explain RAG chunking” | cheatsheets / interview banks |
| “Build a mini RAG” | labs |
| “Design a RAG system in 45 min” | system-design |
| **“Walk me through a GenAI project you owned”** | **project stories (new)** |

Project stories turn flagged labs into **spoken, honest narratives** — not a second textbook and not a timed design pack.

---

## 2. Ownership rules

```text
docs/              LEARN
cheatsheets/       COMPRESS
interview/         TEST
labs/              APPLY
system-design/     DESIGN
project-stories/   NARRATE   ← this layer
```

- Source of experience: **labs** (`source_lab`)
- Timed architecture practice: **system-design** (`related_system_design`)
- Concept ownership: still **`docs/`**
- `honesty_ceiling`: `lab-scale` | `design-only` | `production-shaped` — no fabricated prod metrics

---

## 3. Curated portfolio (8)

From `lab-map.yaml` `project_story_candidate: true`:

| ID | Source lab | Title angle | Ceiling |
|---|---|---|---|
| PS-01 | LAB-01 | Grounded internal policy Q&A (RAG) | lab-scale |
| PS-02 | LAB-02 | Retrieval eval before generation blame | lab-scale |
| PS-03 | LAB-03 | Bounded tool-using agent runtime | lab-scale |
| PS-04 | LAB-05 | Human approval + checkpointed state | lab-scale |
| PS-05 | LAB-06 | Agent behavior evaluation harness | lab-scale |
| PS-06 | LAB-07 | Production LLM API service boundary | production-shaped |
| PS-07 | LAB-13 | Enterprise AI capability decision package | design-only |
| PS-08 | LAB-09 | Prompt-injection guardrails on tool paths | lab-scale |

**Deferred (not missing):** LAB-04 MCP, LAB-08 judge calibration, LAB-10 LoRA, LAB-11 platform, LAB-12 AIF debug — weak ROI as full spoken stories vs drills.

---

## 4. Contract

Template: [`templates/project-story.md`](../templates/project-story.md)

Required H2s: Pitch · Situation · Scope · Approach · Decisions · What Broke · Evidence · Production Hardening · Follow-ups · Canonical Lessons · Related Artifacts · Notes

Spoken budget: **~8–12 minutes** + follow-ups.

---

## 5. Artifacts created in Phase 0

| Artifact | Path |
|---|---|
| Map | `manifest/project-story-map.yaml` |
| Template | `templates/project-story.md` |
| Validator | `scripts/validate-project-stories.py` |
| This report | `reports/project-story-architecture-report.md` |

**Generation:** complete — see `project-story-generation-report.md`.

---

## 6. Generation plan

Quality-first waves (executed):

1. PS-01…03 — RAG / eval / agent runtime  
2. PS-04…06 — approvals / agent eval / serving  
3. PS-07…08 — enterprise decision / guardrails  

---

## 7. Validation

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-project-stories.py
```

Post-generation: packs `implemented`, READMEs required and checked.

---

## 8. Verdict

```text
PROJECT STORY LAYER — PHASE 0 + GENERATION COMPLETE
```

Handoff: `reports/project-story-generation-report.md`.
