# System Design — Accuracy Audit (Learning-Depth Packs)

**Date:** 2026-12-02  
**Intent:** Packs must be **learnable and correct** — not overview fluff, not wrong facts.  
**Scope:** All 16 packs after learning-depth upgrade

---

## Summary

| Severity | Count | Status |
|---|---:|---|
| **P0** (factually broken) | **0** remaining | — |
| **P1** (seriously misleading) | **2** found → **fixed** | birthday math; wrong lesson IDs for “Synchronization” |
| **P2** (imprecise / learner trap) | **2** found → **fixed** | 301 cache nuance; ENG-07.06 mislabeled “replication” |
| Broken `docs/` hrefs | **24** → **0** | rewritten from `curriculum.json` paths |

```text
validate-system-design: OK
docs href spot-check: ok 84 broken 0
```

---

## What was checked

- Classic: ID space math, 301/302, rate-limit algorithms, fan-out/celebrity, chat delivery semantics, notifications isolation, autocomplete≠RAG, cache stampede/consistency, at-least-once/idempotency/visibility
- GenAI: ACL-before-LLM, embedding `space_id`, ANN vs exact, cite-or-abstain, approvals, serving admission/streaming, eval unanswerable holdouts, SD-05 defensive-only posture, hybrid/multimodal boundaries, load/cost honesty
- Mechanical: every `docs/` markdown link resolves to a real file via curriculum paths

---

## Findings → fixes

### P1 — CSD-01 birthday bound (misleading)

**Was:** Suggested collisions for `62^6` hash-trim become material mainly at “billions,” with a muddled √ note.  
**Truth:** Birthday ~50% near `~1.2√space` → for `62^6` that is **~3e5 inserts**, not billions.  
**Fix:** Rewrote capacity note with correct birthday intuition + “DB unique + retry early.”

### P1 — Wrong canonical lesson IDs for synchronization

**Was:** CSD-02 / CSD-07 labeled “Synchronization” but pointed at `ENG-10.03` (Race Conditions) with invented filenames.  
**Fix:** Primary → `ENG-10.04` (Synchronization Fundamentals); hrefs corrected; map YAML updated.

### P2 — CSD-01 301 vs 302 oversimplified

**Was:** “301 = cacheable / 302 = flexible” without `Cache-Control`.  
**Fix:** Document bare-301 sticky browser cache risk; prefer 302 or 301+short explicit `Cache-Control`; update trade-offs + sketch.

### P2 — ENG-07.06 labeled “replication”

**Was:** CSD-08 / CSD-03 supporting text said replication; curriculum `ENG-07.06` is **Transactions**.  
**Fix:** Labels → transactions / durable commit (ID kept; path already correct).

### Mechanical — 24 broken doc hrefs

Invented filenames (`01-Concurrency-and-Parallelism.md`, `02-Request-Path-and-Runtime-Patterns.md`, etc.) did not exist.  
**Fix:** Script `interview-readiness/scripts/_fix_sd_doc_links.py` rewrote links from `curriculum.json` (`broken 0`).

---

## GenAI packs (SD-01…08)

No P0 factual inversions found in spot-check. Core claims that matter for learners look **directionally correct**:

- ACL before pack / not “trust the model”
- `space_id` pin; ANN ≠ exact quality reference
- Cite-or-abstain; unanswerables held out of answerable means
- Approvals before irreversible tools (SD-02)
- Bounded queues / classified retries / streaming terminal events (SD-03)
- SD-05 stays defensive (gates, trust labels, no exploit recipe)
- Hybrid/multimodal treated as separate product slice (SD-07)
- Load pack assumes serving edge (SD-08) and emphasizes degradation honesty

---

## Honesty bar going forward

1. Numbers in capacity sections are **interview assumptions**, labeled as such — not measured production facts.  
2. Algorithms/trade-offs must match standard systems semantics (birthday, fixed-window burst, at-least-once, 301 cache).  
3. Canonical lesson links must resolve via `curriculum.json` paths.  
4. If unsure, prefer “state the assumption / trade-off” over a fake certainty.

---

## Verdict

```text
ACCURACY PASS after fixes — safe to learn from as interview system-design study packs
```

Still recommended before treating as exam gospel: human spot-check of 2–3 packs you care about most (e.g. CSD-01, SD-01, SD-03) while studying.
