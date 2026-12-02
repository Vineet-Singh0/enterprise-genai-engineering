# Lab Full Generation Report — Remaining Portfolio (LAB-07 → LAB-13)

**Mode:** Full remaining-lab generation pass (no mid-lab checkpoints)  
**Frozen:** LAB-01…LAB-06, `docs/`, cheatsheets/, interview/  
**Deferred (not generated):** LAB-11 (`status: deferred`)

---

## Portfolio Summary

| Lab | Status | Type | Primary Domain(s) | Path |
|---|---|---|---|---|
| LAB-01 | implemented (frozen) | build | RET/LLM | `labs/RET-LLM/end-to-end-rag-mini/` |
| LAB-02 | implemented (frozen) | evaluate | RET | `labs/RET/retrieval-evaluation-mini/` |
| LAB-03 | implemented (frozen) | build | AGT | `labs/AGT/agent-runtime-tool-loop-mini/` |
| LAB-04 | implemented (frozen) | integrate | AGT | `labs/AGT/mcp-server-client-mini/` |
| LAB-05 | implemented (frozen) | build | AGT | `labs/AGT/stateful-approval-mini/` |
| LAB-06 | implemented (frozen) | evaluate | AGT | `labs/AGT/agent-evaluation-harness-mini/` |
| LAB-07 | **implemented** | design-and-build | PROD | `labs/PROD/production-llm-service-mini/` |
| LAB-08 | **implemented** | evaluate | LLM | `labs/LLM/llm-judge-calibration-mini/` |
| LAB-09 | **implemented** (optional) | evaluate | LLM/AGT/PROD | `labs/AGT/prompt-injection-guardrails-mini/` |
| LAB-10 | **implemented** (optional) | build | LLM/AIF | `labs/LLM/lora-finetuning-mini/` |
| LAB-11 | **deferred** (not generated) | design-and-build | PROD/ENG | — |
| LAB-12 | **implemented** | debug | AIF | `labs/AIF/ml-failure-analysis-mini/` |
| LAB-13 | **implemented** | design | ENT | `labs/ENT/enterprise-ai-architecture-design/` |

Seven-domain coverage retained via portfolio (ENG/AIF/LLM/RET/AGT/PROD/ENT).

---

## LAB-07 — Production LLM Service

- **Path:** `interview-readiness/labs/PROD/production-llm-service-mini/`
- **Deps:** FastAPI 0.165.0 + httpx 0.28.1 (verified); mock provider default
- **Mapping:** primary PROD-03.01/02, PROD-05.01/02, PROD-06.01, LLM-05.07
- **Tests:** 8/8 — validation, success, timeout, retry success, retry exhaustion, non-retryable, streaming fail, HTTP
- **Measured:** mock success returns `MOCK:…` with `latency_ms`/`cost_units` lab signals; timeout/retry classes observed
- **Limitations:** mock provider; TestClient demos; not K8s/deploy

---

## LAB-08 — LLM-as-a-Judge Calibration

- **Path:** `labs/LLM/llm-judge-calibration-mini/`
- **Deps:** stdlib mock judge
- **Mapping:** primary LLM-08.04/05/08
- **Tests:** 6/6
- **Measured:** unbiased agreement **1.0** on 10 binary cases; biased mode introduces confidence/anti-hedge tags
- **Limitations:** not LAB-06; no real LLM judge by default; tiny set

---

## LAB-09 — Prompt Injection and Agent Guardrails

- **Eligible:** optional + mock + prereq LAB-03 exists → generated
- **Path:** `labs/AGT/prompt-injection-guardrails-mini/`
- **Mapping:** primary PROD-09.03, AGT-11.03, LLM-07.04
- **Tests:** 6/6
- **Measured:** trusted allow; retrieved/tool injection refuse; high-risk without approval refuse; approved small transfer allow
- **Limitations:** heuristic/regex defensive demo — not a security product; not an exploit tutorial

---

## LAB-10 — LoRA Fine-Tuning Mini

- **Eligible:** optional with CPU/mock preference → generated as **stdlib educational LoRA simulation**
- **Path:** `labs/LLM/lora-finetuning-mini/`
- **Mapping:** primary LLM-09.03/04/08
- **Tests:** 4/4
- **Measured (CPU):** `baseline_acc=1.0`, `adapted_acc=1.0`, `delta_acc=0.0` on tiny saturated toy set — lab-scale only; explicitly **not** HuggingFace PEFT/GPU
- **Limitations:** toy linear model; metrics pedagogical; real PEFT optional extension only

---

## LAB-11 — Docker/K8s/CI Gate

```text
NOT GENERATED — curated status: deferred
```

Reason preserved from `lab-map.yaml`: infra overhead vs GenAI interview ROI; revisit for platform-engineering track.

---

## LAB-12 — ML Model Failure Analysis

- **Path:** `labs/AIF/ml-failure-analysis-mini/`
- **Deps:** stdlib synthetic data
- **Mapping:** primary AIF-03.01/03/04, AIF-04.04/06, AIF-05.01
- **Tests:** 5/5
- **Measured:** leakage / shift / threshold_error scenarios emit root_cause + before/after metrics
- **Limitations:** synthetic; not an algorithm zoo

---

## LAB-13 — Enterprise AI Architecture Design

- **Path:** `labs/ENT/enterprise-ai-architecture-design/`
- **Type:** design-scenario (lab-design contract)
- **Deliverables:** example `decision-record.json` + `architecture-sketch.txt` + rubric helper
- **Tests:** 3/3 schema/rubric/sketch
- **Limitations:** judgment lab; no single correct architecture

---

## Cross-Lab Validation

| Check | Result |
|---|---|
| Ownership | Labs apply `docs/`; no curriculum edits |
| Duplication | LAB-08 ≠ LAB-06; LAB-09 ≠ AGT-11 textbook; LAB-10 ≠ real PEFT platform |
| Boundaries | PROD serving vs LLM generation; ENT design vs PROD deploy; AIF diagnosis vs LLM eval |
| Reproducibility | Deterministic/mock defaults; uv commands documented |
| Dependencies | Minimal; FastAPI only where map requires; no LangChain/etc. |
| Seven domains | Covered across portfolio |
| Progression | RAG→eval→runtime→MCP→state/HITL→agent eval→prod serve→judge→guardrails→LoRA→ML debug→ENT design |

---

## Validation Results

```text
validate-labs: OK (labs_in_map=13 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'])
validate-generated-artifacts: OK (161 files)
validate-links: checked=2150 missing=0
validate-ownership: OK
```

`git status --short -- docs/` → clean

---

## Regression

```text
docs/: unchanged
LAB-01..LAB-06: unchanged (not edited this pass)
cheatsheets/: unchanged
interview/: unchanged
LAB-11: still deferred (intentionally)
```

---

## Remaining Issues

| Severity | Item |
|---|---|
| P2 | LAB-10 toy task saturates at 1.0 accuracy — pedagogical ceiling; real PEFT still optional |
| P2 | FastAPI TestClient emits Starlette/httpx deprecation warning (environment) — non-blocking |
| — | LAB-11 deferred — **not a defect** |

No P0 blockers.

---

## Final Verdict

```text
READY FOR LAB LAYER REVIEW
```

Eligible remaining labs generated and validated. LAB-11 correctly left deferred.
