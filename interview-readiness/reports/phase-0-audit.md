# Phase 0 — Interview-Readiness Architecture Audit

**Date:** 2026-11-25  
**Scope:** Analysis + infrastructure only (no labs/cheatsheets/interview banks generated)  
**Source of truth:** `docs/` (untouched in this phase)  
**Handoff artifact:** this report + `interview-readiness/manifest/*`

---

## 1. Repository Snapshot

Measured mechanically via `interview-readiness/scripts/scan-curriculum.py` / `build-manifest.py` on the live tree.

| Metric | Value |
|---|---:|
| Domain folders under `docs/` | 7 (`01-ENG` … `07-ENT`) |
| Markdown files under domain folders | 433 |
| Additional `docs/readme.md` (repo docs hub) | 1 (not in domain scan) |
| Chapters | 72 |
| Non-README lessons | 354 |
| Chapter READMEs | 72 |
| Domain overview READMEs | 7 |
| Total words (fences excluded) | 1,630,149 |
| Fenced code blocks | 15,001 |
| Python fences | 2,085 |
| Mermaid fences | 253 |
| Non-README lessons with interview-equivalent heading | 298 / 354 |
| Numbered interview/knowledge-check items (all files) | 906 |

### Existing tooling / platform

| Area | Finding |
|---|---|
| Learning platform | Astro app in `learning-platform/`; discovers **only** `docs/` via `src/lib/curriculum/scan.ts` |
| Navigation | Generated from filesystem scan + `DOMAIN_ORDER` / `DOMAIN_META` — not a manual sidebar of every lesson |
| Search | Pagefind over build output |
| Deploy | `.github/workflows/pages.yml` |
| Repo scripts | `scripts/audit-export.py`, hygiene scripts; platform `check-links.mjs`, math tests |
| Interview-readiness | **New** top-level `interview-readiness/` (this phase) |

**Implication:** New `interview-readiness/` content is **not** auto-indexed by the learning platform. Future publication needs explicit routes/registration or a separate surface.

### Conventions observed

- Chapter folders: `{DOMAIN}-{NN}-{Title}/`
- Lessons: numbered `01-…md`, chapter hub `README.md` / `Readme.md` / `readme.md` (case inconsistent)
- Strong explicit ownership language in many AGT/PROD/RET/ENT chapter READMEs (`Owns` / `Does Not Own` / “X owns Y”)
- Interview headings are **not normalized**: `Interview Questions`, `Knowledge Check`, `Interview Preparation`, rare `Questions`
- Vendor-neutral posture; tools mentioned sparingly and usually as examples, not tutorials

---

## 2. Domain Coverage

| Domain | Chapters | Lessons (non-README) | Files (incl. README) | Words | Lessons w/ Python fences | Interview heading coverage |
|---|---:|---:|---:|---:|---:|---:|
| ENG | 10 | 107 | 117 | 431,099 | 66 | 90 / 107 |
| AIF | 7 | 35 | 42 | 166,693 | 8 | 34 / 35 |
| LLM | 10 | 76 | 86 | 322,303 | 18 | 59 / 76 |
| RET | 12 | 38 | 50 | 182,555 | 17 | 24 / 38 |
| AGT | 12 | 35 | 47 | 180,153 | 9 | 32 / 35 |
| PROD | 12 | 36 | 48 | 191,643 | 4 | 33 / 36 |
| ENT | 9 | 27 | 36 | 142,380 | 0 | 26 / 27 |
| **Total** | **72** | **354** | **426*** | **~1.63M** | **122** | **298 / 354** |

\*426 curriculum content rows in `curriculum.json` = 354 non-README lessons + 72 chapter READMEs (domain overviews excluded from these rows; present in scan counts).

---

## 3. Chapter Ownership Summary

Mechanical extraction from chapter READMEs:

| Ownership confidence (chapter READMEs) | Count |
|---|---:|
| high (Owns / Does Not Own sections and/or explicit owns statements) | 44 |
| low (no reliable owns extraction) | 28 |

| Domain | Pattern | Boundary confidence |
|---|---|---|
| ENG | Mostly topic chapters; fewer formal Owns matrices | Medium–low on many chapters |
| AIF | Foundations; ownership often implicit by chapter title | Medium |
| LLM | Clear separation from RET/AGT/PROD in domain README | High at domain level; mixed at chapter |
| RET | Strong pipeline ownership language (candidate gen vs ranking vs eval) | High on later chapters |
| AGT | Excellent explicit “X owns / does not own” cross-links | **Highest** |
| PROD | Clear ops vs capability boundaries vs ENT/AGT | High |
| ENT | Enterprise vs technical control boundaries stated | High |

**Ambiguous ownership entries in concept-map:** 28 (mostly chapter READMEs lacking extractable Owns blocks).

**Safety rule encoded:** labs/cheatsheets may **apply** concepts; canonical teaching stays in `docs/` lessons (`validate-ownership.py`).

---

## 4. Practical Readiness

| Domain | Strong practical areas | Weak areas | Candidate labs (proposals) |
|---|---|---|---|
| ENG | Python depth, quality, DB/network basics | Not GenAI-interview specific | Optional CI/K8s foundation only |
| AIF | Math/ML/transformer concepts | Few runnable Python drills | Support for LoRA optional lab only |
| LLM | Context eng, eval, adaptation theory | Limited serving code | Judge calibration; RAG context side |
| RET | Lexical/dense/hybrid, RET-12 integration lab | Early RET-01/02 thin | E2E RAG; Retrieval evaluation |
| AGT | MCP/A2A, workflows, evaluation methodology | Fewer python fences than ENG; many diagrams | Agent loop; MCP; HITL; eval harness |
| PROD | Reliability, observability, packaging concepts | Low Python fence count (concept-heavy) | Production LLM service; CI eval gate |
| ENT | Architecture/governance scenarios | No Python; not implementation lab home | Cross-domain architecture interviews |

---

## 5. Interview Coverage

### Heading variants (non-README lessons)

| Variant | Lessons using it (non-exclusive) |
|---|---:|
| Interview Questions | 247 |
| Knowledge Check | 39 |
| Interview Preparation | 12 |
| Questions | 1 |

### Coverage

- **With** any interview-equivalent heading: **298 / 354** (84%)
- **Without:** **56** lessons
- Total numbered items under those sections (all scanned files): **906**
- Strongest volume: **LLM** (254 numbered items), **ENG** (182), **RET** (178)
- Weakest numbered volume despite headings: **AGT** (28 items) — many sections exist but are light on numbered banks
- Expected-answer presence: heuristic only (`Expected answer` string); not uniformly structured

**Do not normalize headings in Phase 0** — treat variants as audit signal for Phase 1+ generation style guides.

---

## 6. Code / Hands-On Coverage

| Domain | Code blocks | Python fences | Notes |
|---|---:|---:|---|
| ENG | 6,988 | dominant share of 2,085 | Deep language/tooling practice |
| AIF | 133 | low | Concept/math first |
| LLM | 283 | moderate | Labs exist in places (e.g. context/eval/adaptation) |
| RET | 352 | strong relative to size | RET-12 is major integration surface |
| AGT | 2,817 | moderate | Heavy structured/`text`/mermaid; some code |
| PROD | 2,943 | low Python | Architecture + operational models |
| ENT | 1,436 | **0** Python lessons | Decision/governance artifacts |

**Already-present lab-like teaching:** RET-12, several LLM “Practical Lab” lessons, AGT design-review / evaluation chapters — future labs must **point back**, not rewrite.

---

## 7. Proposed Lab Mapping

From `manifest/lab-map.yaml` (proposals only):

| Lab | Domains | Curriculum support | Difficulty | Interview value | Duplication risk |
|---|---|---|---|---|---|
| LAB-01 End-to-End RAG | LLM+RET+PROD | strong | medium | high | medium-high (RET-12 overlap) |
| LAB-02 Retrieval Evaluation | RET | strong | medium | high | medium |
| LAB-03 Agent Loop From Scratch | AGT+LLM | adequate/strong | medium–high | high | medium |
| LAB-04 MCP Server + Client | AGT | adequate | medium | high | medium (AGT-08 owns MCP) |
| LAB-05 Stateful Agent + Human Approval | AGT | strong | medium | high | medium |
| LAB-06 Agent Evaluation Harness | AGT+PROD | strong | medium–high | high | medium |
| LAB-07 Production LLM Service | LLM+PROD | adequate | high | high | medium |
| LAB-08 LLM-as-Judge Calibration | LLM+AGT | adequate | medium | high | low–medium |
| LAB-09 Guardrails test suite (opt) | PROD+AGT+LLM | adequate | medium | high | low |
| LAB-10 LoRA Fine-Tuning (opt) | LLM+AIF | adequate (conceptual) | high | medium | low |
| LAB-11 Docker/K8s/CI gate (opt) | PROD+ENG | adequate | high | medium–high | low |

**Feasibility note:** Local runnable feasibility is plausible for AGT/RET/PROD-oriented labs, but many PROD lessons are concept-first — generators must add scaffolding without claiming new concept ownership.

---

## 8. Cheatsheet Mapping

Target tree (future): `cheatsheets/{ENG,AIF,LLM,RET,AGT,PROD,ENT}/`  
Mapping: `manifest/cheatsheet-map.yaml` (72 chapters).

| Domain | Chapters | Recommended priority | Notes |
|---|---:|---|---|
| ENG | 10 | low–medium | Huge word count; 500-word sheets lose nuance — pointer-heavy |
| AIF | 7 | medium | Definitions + mental models; keep math pointers |
| LLM | 10 | high | Interview density high |
| RET | 12 | high | Pipeline ownership must stay visible |
| AGT | 12 | high | Ownership matrices are the value |
| PROD | 12 | high | SLOs/observability/security compress well with links |
| ENT | 9 | medium–high | Scenario/decision cheatsheets |

Chapters with `nuance_risk_at_500_words: true` are flagged in the YAML whenever chapter word mass or lesson count is high.

---

## 9. Tool Coverage

Mechanical mention scan (capabilities **not** inferred):

| Tool | Found? | Example locations | Concept represented? |
|---|---|---|---|
| RAGAS | No | — | null |
| DeepEval | No | — | null |
| Promptfoo | No | — | null |
| LangSmith | No | — | null |
| Langfuse | No | — | null |
| OpenTelemetry | Yes | PROD-05 lessons, PROD readme | Telemetry/observability (concept in PROD) |
| FAISS | Yes | RET-06 | ANN / vector search example |
| Qdrant | Yes | sparse mentions (incl. RET-10, some ENG) | Vector DB example |
| Pinecone | No | — | null |
| Weaviate | No | — | null |
| Milvus | No | — | null |
| pgvector | No | — | null |
| vLLM | Yes | PROD-08 | Serving/performance example |
| TGI | No | — | null |
| Triton | No | — | null |
| Bedrock | No | — | null |
| Azure OpenAI | No | — | null |
| Vertex AI | No | — | null |
| LangGraph | Yes | AGT-06/08 | Orchestration mention |
| LlamaIndex | Yes | AGT-08 | Interop/ecosystem mention |
| Celery | No | — | null |
| LangChain | Yes | AGT-06/08 | Ecosystem mention |
| Docker | Yes | PROD-02, docs hub | Packaging |
| Kubernetes | Yes | PROD/ENT readmes | Orchestration at platform level |

**Interpretation:** Curriculum is concept-first. Missing vendor tools are **reference gaps**, not necessarily knowledge gaps.

---

## 10. Cross-Domain Opportunities

| Combination | Why useful for interviews |
|---|---|
| LLM + RET | Classic RAG design: context vs retrieval failure separation |
| LLM + AGT | Tool-calling, loops, judge/eval overlap without merging ownership |
| LLM + PROD | Serving, latency/cost, release gates |
| RET + PROD | Index freshness, eval in CI, retrieval SLOs |
| AGT + PROD | Durable execution vs platform ops; agent reliability vs infra |
| ENT + PROD | Governance/risk vs operational controls |
| LLM + RET + PROD | Full RAG service story (LAB-01) |
| LLM + AGT + PROD | Production agent (LAB-05/06/07 family) |

Cross-domain labs should remain **application artifacts** with mandatory Canonical Lessons tables.

---

## 11. Interview Gap Classification

### A. Knowledge gaps
- Few absolute concept holes in core GenAI engineer path.
- Vendor/tool landscape (RAGAS, cloud AI APIs, many vector DBs) largely absent by design.

### B. Practical gaps
- PROD/ENT low runnable Python.
- Early RET lessons thin on implementation.
- Optional LoRA lab would need more adaptation scaffolding than LLM-09 prose alone.

### C. Debugging gaps
- Failure-mode headings common in AGT/PROD/LLM; less consistent “debug this trace” drills as runnable exercises.

### D. Evaluation gaps
- Strong methodology chapters (LLM-08, RET-10, AGT-10, PROD-11).
- Missing concrete harnesses using modern eval tools (RAGAS/DeepEval/Promptfoo) — practical/tooling gap, not concept absence.

### E. Architecture gaps
- AGT-12 / PROD-12 / ENT provide design review; dedicated timed system-design packs not present as interview artifacts.

### F. Interview-expression gaps
- 56 lessons lack interview-equivalent headings.
- AGT has headings but thin numbered banks (28 items).
- Heading vocabulary inconsistent (Interview Questions vs Knowledge Check).

---

## 12. Generation Infrastructure Status

| Item | Status |
|---|---|
| `manifest/curriculum.json` | Generated (426 curriculum content rows = 354 lessons + 72 chapter READMEs, plus counts) |
| `manifest/concept-map.json` | Generated (591 concept entries; 28 ambiguous) |
| `manifest/lab-map.yaml` | Generated (proposals) |
| `manifest/cheatsheet-map.yaml` | Generated |
| `manifest/interview-map.yaml` | Generated |
| Templates (`lab`, `cheatsheet`, `interview-question`, `system-design`) | Created |
| Validators | Created + run |
| `docs/` modified? | **No** (`git status docs/` clean) |

### Validation commands and results

```text
python3 interview-readiness/scripts/scan-curriculum.py
python3 interview-readiness/scripts/build-manifest.py
python3 interview-readiness/scripts/validate-manifest.py   → OK
python3 interview-readiness/scripts/validate-links.py        → checked=2150 missing=0
python3 interview-readiness/scripts/validate-ownership.py    → OK (no real artifacts yet)
python3 interview-readiness/scripts/validate-generated-artifacts.py → OK (fixture only)
```

### Limitations
- Ownership extraction is regex/section-based; narrative ownership can be missed or over-captured.
- `lesson-title-proxy` concepts are **not** canonical ownership.
- `practical_tags` are heuristics.
- YAML maps use a minimal stdlib dumper (no PyYAML dependency).
- Anchor-level link validation not fully exhaustive (file targets verified).

---

## 13. Risks and Ambiguities

1. **28 chapter READMEs** without extractable Owns blocks → generators may mis-assign ownership.
2. **README filename case** inconsistency (`README`/`Readme`/`readme`).
3. **Interview heading drift** → duplicate or skipped question generation if not mapped carefully.
4. **RET-12 / LLM practical labs** → high duplication risk if new labs re-teach.
5. **Tool names** may false-positive in rare prose; always re-check locations before writing tool refs.
6. **Learning platform ignores** `interview-readiness/` until wired.
7. **AGT interview banks thin** despite strong conceptual content.
8. Concept-map size (591) mixes explicit owns + title proxies — consumers must filter `ownership_status`.

---

## 14. Recommended Generation Order

Evidence-based (not assumed):

1. **Style guide + ownership filter rules** (consume only `ownership_status=explicit` + chapter READMEs)
2. **Cheatsheets for RET → AGT → PROD → LLM** (high interview leverage; strong boundaries)
3. **Interview banks** filling the 56 missing-heading lessons + expanding AGT numbered sets (expression gap)
4. **LAB-02 Retrieval Evaluation** then **LAB-01 RAG** (RET-12 aware; apply-not-own)
5. **LAB-03/04/05** agent application labs pointing at AGT-02/03/07/08
6. **LAB-06/08** evaluation harnesses (methodology already owned)
7. **LAB-07** production service (expects more scaffolding)
8. **Optional** LAB-09/10/11
9. **System-design / debugging / project-story** packs under future `interview/`
10. **Tool reference** appendix last (explicitly non-canonical)

---

## 15. Phase 1 Readiness

```text
READY WITH MINOR FIXES
```

**Why READY**
- Curriculum is large, coherent, and boundary-aware.
- Manifests, templates, validators, and this audit exist.
- `docs/` untouched; link scan clean.
- Proposed labs are grounded in real chapters with support ratings.

**Why MINOR FIXES (before bulk generation)**
- Resolve/document the 28 low-confidence ownership chapters (report-only fixes or human tags — still no `docs/` edits required if captured in manifest overlays).
- Define heading normalization policy for generation (map Knowledge Check ↔ Interview Questions).
- Filter concept-map consumers to ignore `lesson-title-proxy` for ownership enforcement.
- Decide learning-platform integration approach (separate site section vs deferred).

**Not NOT READY:** infrastructure and audit are sufficient to start controlled Phase 1 generation under human review.

---

## Appendix — Key paths

| Path | Role |
|---|---|
| `interview-readiness/README.md` | Operator guide |
| `interview-readiness/manifest/curriculum.json` | Lesson manifest |
| `interview-readiness/manifest/concept-map.json` | Concepts + ambiguity |
| `interview-readiness/manifest/lab-map.yaml` | Lab proposals |
| `interview-readiness/manifest/cheatsheet-map.yaml` | Cheatsheet plan |
| `interview-readiness/manifest/interview-map.yaml` | Interview coverage map |
| `interview-readiness/templates/` | Generation templates |
| `interview-readiness/scripts/` | Scan/build/validate |
| `interview-readiness/reports/phase-0-audit.md` | This handoff |
