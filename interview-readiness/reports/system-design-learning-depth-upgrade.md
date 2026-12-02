# System Design — Learning-Depth Upgrade

**Date:** 2026-12-02  
**Trigger:** Packs felt like overviews; product intent is **learning to design systems**, not checklist outlines.  
**Scope:** Template + all 16 packs (GenAI SD-01…08 + Classic CSD-01…08)

---

## Intent change

| Before (freeze contract) | After (learning bar) |
|---|---|
| Timed interview *scaffold* | Timed interview *study pack* |
| ~600–1500 words | **~2200–3100 words** |
| Sections named, thin bullets | Capacity math, API, hot path, deep dives, Q+**Sketch** |
| Classic GenAI H2s often `N/A` | Classic-native headings (no LLM filler) |
| `estimated_time: 45-60 min` | `60-90 min` study / ~45–60 min mock |

Canonical theory still lives in `docs/`. Packs now **own scenario design depth**.

---

## Template

Updated: `interview-readiness/templates/system-design.md`

Author checklist requires: clarify → requirements with numbers → capacity → API → architecture → hot path → data model → 2–3 deep dives → failures → trade-offs → interview prompts with answer sketches.

---

## Portfolio word counts (post-upgrade)

| Pack | Words |
|---|---:|
| CSD-01 URL Shortener | 2267 |
| CSD-02 Distributed Rate Limiter | 2838 |
| CSD-03 News Feed Home Timeline | 2850 |
| CSD-04 Real-time Chat Messaging | 2658 |
| CSD-05 Notification System | 2642 |
| CSD-06 Search Autocomplete | 2392 |
| CSD-07 Distributed Cache | 2238 |
| CSD-08 Async Job Queue | 2234 |
| SD-01 Internal RAG Knowledge Assistant | 3123 |
| SD-02 Tool-Using Support Agent | 2505 |
| SD-03 Production LLM API Serving Edge | 2537 |
| SD-04 Retrieval/Generation Evaluation | 2840 |
| SD-05 Prompt-Injection Defenses | 2662 |
| SD-06 Enterprise Capability/Control | 2685 |
| SD-07 Hybrid Multimodal Retrieval | 3008 |
| SD-08 Cost/Latency/Reliability Load | 2544 |

```text
Before classic avg ~740 → after ~2500
Before genai avg ~1070 → after ~2700
```

---

## Validation

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-system-design.py
```

```text
validate-system-design: OK (packs_in_map=16 ...)
```

Spot-check: Capacity / Hot path / Clarify / `**Sketch:**` present on all 16.

---

## Verdict

```text
SYSTEM DESIGN LAYER — LEARNING-DEPTH UPGRADE LANDED (content)
```

Deploy still requires commit + push to `main` for GitHub Pages. Prior “FROZEN” stamp referred to overview-era packs; treat this upgrade as the new content baseline.
