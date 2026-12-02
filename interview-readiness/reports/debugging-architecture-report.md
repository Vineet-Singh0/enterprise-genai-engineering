# Debugging Packs — Phase 0 Architecture Report

**Date:** 2026-12-01  
**Mode:** architecture + scaffolding (generation follows immediately)  
**Layer:** `debugging/` · mode **debug**

---

## 1. Why this layer exists

Chapter interview banks already include `type: debugging` questions. Labs have Debugging sections. That is not enough for the live interview ask:

> “Users say the RAG/agent/API is broken — walk the failure.”

Debugging packs are **timed localization drills**: symptom → hypotheses → evidence → root cause → minimal fix → verify.

| Layer | Mode | Job |
|---|---|---|
| interview/ | TEST | chapter concept Qs (incl. small debug items) |
| labs/ | APPLY | build + observe |
| system-design/ | DESIGN | architecture judgment |
| project-stories/ | NARRATE | project walkthrough |
| **debugging/** | **DEBUG** | **failure localization under time** |

---

## 2. Ownership rules

```text
docs/            LEARN
cheatsheets/     COMPRESS   (frozen)
interview/       TEST       (chapter banks — not replaced)
labs/            APPLY      (frozen)
system-design/   DESIGN     (frozen)
project-stories/ NARRATE    (frozen)
debugging/       DEBUG      ← this layer
```

- Incidents: `synthetic` | `lab-derived` | `design-only`
- Security packs: **defensive only** (no exploit PoCs)
- No fabricated production heroics

---

## 3. Curated portfolio (8)

| ID | Failure interview | Primary domains |
|---|---|---|
| DBG-01 | Wrong RAG answer — stage localization | RET, LLM, PROD |
| DBG-02 | Sudden retrieval collapse — embedding compat | RET, ENG, PROD |
| DBG-03 | Agent loop thrash — no progress | AGT, LLM, ENG |
| DBG-04 | Double side effect after approval resume | AGT, PROD, ENG |
| DBG-05 | Untrusted text steered a tool call | LLM, AGT, PROD |
| DBG-06 | LLM edge p99 + retry storm | PROD, LLM, ENG |
| DBG-07 | Eval green, users unhappy | RET, AGT, LLM, PROD |
| DBG-08 | ML metrics fine — leakage/shift/threshold | AIF, ENG |

Deferred: multi-agent org debug, K8s deep dive (LAB-11), standalone cache-stampede micro-pack.

---

## 4. Contract

Template: [`templates/debugging.md`](../templates/debugging.md)

Required H2s: Incident · Constraints · Artifacts · Hypotheses · Localization · Likely Root Causes · Fix and Verify · Anti-Patterns · Discussion · Canonical Lessons · Related · Notes

Time box: **~25–40 minutes**.

---

## 5. Phase 0 artifacts

| Artifact | Path |
|---|---|
| Map | `manifest/debugging-map.yaml` |
| Template | `templates/debugging.md` |
| Validator | `scripts/validate-debugging.py` |
| This report | `reports/debugging-architecture-report.md` |

---

## 6. Validation

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-debugging.py
```

---

## 7. Verdict

```text
DEBUGGING LAYER — PHASE 0 + GENERATION COMPLETE
```

Handoff: `reports/debugging-generation-report.md`.
