# Batch 05 Audit — ENT-01 / ENT-02

**Date:** 2026-11-25  
**Prior:** Batch 04 `BATCH APPROVED` (untouched)  
**Contract:** compress / test · docs teach · IR revises/tests

---

## 1. Scope

- Domain: **ENT** (first compress/test batch for this domain)
- Chapters: ENT-01, ENT-02
- Artifacts: **2 cheatsheets** + **2 interview sets** (4 learner-facing)
- No labs, system-design, debugging, project stories, reference, or other chapters
- Batch 04 LLM artifacts not regenerated

---

## 2. Selected Chapters

| Chapter | Canonical title (folder) | Ownership |
|---|---|---|
| ENT-01 | Enterprise AI Capability Architecture and Operating Models | reviewed |
| ENT-02 | Enterprise AI Governance, Accountability and Lifecycle Control | reviewed |

Note: curriculum folder uses **Lifecycle Control** (not “Lifecycle Governance”).

---

## 3. Artifact Inventory

| Domain | Chapter | Artifact | Path | Mode | Size/Count | Validation |
|---|---|---|---|---|---:|---|
| ENT | ENT-01 | Cheatsheet | `interview-readiness/cheatsheets/ENT/ENT-01-enterprise-ai-capability-architecture-and-operating-models.md` | compress | 521 words | PASS |
| ENT | ENT-01 | Interview | `interview-readiness/interview/ENT/ENT-01-enterprise-ai-capability-architecture-and-operating-models.md` | test | 13 Q | PASS |
| ENT | ENT-02 | Cheatsheet | `interview-readiness/cheatsheets/ENT/ENT-02-enterprise-ai-governance-accountability-and-lifecycle-control.md` | compress | 522 words | PASS |
| ENT | ENT-02 | Interview | `interview-readiness/interview/ENT/ENT-02-enterprise-ai-governance-accountability-and-lifecycle-control.md` | test | 13 Q | PASS |

No prior ENT learner artifacts found (duplicate check clean).

---

## 4. Ownership Audit

| Chapter | Concept | Canonical Owner | Usage | Status |
|---|---|---|---|---|
| ENT-01 | Capabilities / architectural boundaries | ENT-01.01 | Compressed + tested | OK |
| ENT-01 | Centralized / federated / hybrid ops models | ENT-01.02 | Compressed + tested | OK |
| ENT-01 | Principles / trade-offs / decisions | ENT-01.03 | Compressed + tested | OK |
| ENT-02 | Accountability / decision rights | ENT-02.01 | Compressed + tested | OK |
| ENT-02 | Governance operating models / mechanisms | ENT-02.02 | Compressed + tested | OK |
| ENT-02 | Lifecycle / material change | ENT-02.03 | Compressed + tested | OK |
| — | Governance mechanisms depth | ENT-02 (from ENT-01) | Boundary only in ENT-01 | OK |
| — | Architecture structure | ENT-01 (from ENT-02) | Boundary only in ENT-02 | OK |
| — | Risk / assurance | ENT-03 | Referenced only | OK |
| — | Security / privacy | ENT-04 | Referenced only | OK |
| — | Data governance | ENT-05 | Referenced only | OK |
| — | Integration / Enterprise AI Control Architecture | ENT-06 | Referenced only | OK |
| — | Providers / economics / criticality | ENT-07/08/09 | Referenced only | OK |

Architecture vs governance distinction preserved per ENT-01/02 READMEs.

---

## 5. Cheatsheet Quality Audit

| Chapter | Words | Required sections | Style | Duplication |
|---|---:|---|---|---|
| ENT-01 | 521 | Complete | Decision-oriented trade-offs | Compress only |
| ENT-02 | 522 | Complete | WHO→HOW→WHEN mental model | Compress only |

No vendor inflation; no fabricated enterprise metrics.

---

## 6. Interview Quality Audit

### ENT-01 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | definition, why, comparison, trade-off, scenario, how, architecture, failure-analysis, engineering-judgment |
| Expected / weak answers | Complete |
| Emphasis | Capability grain, ops-model conditions, architecture defense, ENT-02/06 boundaries |

### ENT-02 (13)

| Dimension | Result |
|---|---|
| Difficulty | junior 2 / mid 7 / senior 4 |
| Types | definition, why, how, trade-off, scenario, comparison, failure-analysis, engineering-judgment, architecture |
| Expected / weak answers | Complete |
| Emphasis | Accountability vs rights, mechanisms, material change, provider/purpose scenarios, proportional governance |

---

## 7. Duplication Audit

| Check | Result |
|---|---|
| Existing ENT-01/02 IR artifacts | None |
| ENT-01 absorbing ENT-02 | No — boundary questions only |
| ENT-02 absorbing ENT-03/04/05 | No — substance deferred |
| Control Architecture re-teach | Deferred to ENT-06 references |
| Generic corp-gov / PM content | Avoided |

---

## 8. Cross-Domain Boundary Audit

| Boundary | Result |
|---|---|
| ENT-01 ↔ ENT-02 | Clean — structure vs authority |
| ENT-01 ↔ ENT-06 | Clean — shared capability need vs integration/control architecture |
| ENT-01 ↔ ENT-07/08 | Referenced lightly; not re-taught |
| ENT-02 ↔ ENT-03 | Clean — governance process vs risk methodology |
| ENT-02 ↔ ENT-04/05 | Clean — decision rights around those domains |
| ENT-02 ↔ ENT-06–09 | Referenced as neighboring decision contexts |
| ENT ↔ PROD/AGT/RET | Implementation ownership not absorbed |

---

## 9. Validation Results

| Validator | Result |
|---|---|
| `validate-manifest.py` | **OK** |
| `validate-links.py` | **OK** (2150 / 0) |
| `validate-ownership.py` | **OK** |
| `validate-generated-artifacts.py` | **OK** (37 files) |

Targeted 4-artifact checks: **PASS**.

---

## 10. Regression Results

| Prior work | Status |
|---|---|
| Phase 1A / 1B / 1C | **PASS** |
| Batch 01 / 02 / 03 / 04 | **PASS** |
| `docs/` untouched | **PASS** |

---

## 11. Coverage After Batch 05

| Domain | Compress/test chapters (approx.) | Notes |
|---|---|---|
| ENG | 2 | Batch 03 |
| AIF | 2 | Batch 03 |
| LLM | 2 | Batch 04 |
| RET | 4+ | Phase 1A + Batch 01 |
| AGT | 3+ | Phase 1B + Batch 02 |
| PROD | 1 | Phase 1C |
| ENT | **2 (new)** | ENT-03–09 still open |

All seven domains now have at least one IR compress/test foothold.

---

## 12. Problems

### P0

None.

### P1

None.

### P2

1. **ENT-02 title wording** — user prompt said “Lifecycle Governance”; canonical folder/title uses **Lifecycle Control**. Artifacts follow curriculum.
2. **Enterprise AI Control Architecture** — owned primarily under ENT-06; Batch 05 references only (correct).
3. **Host Python shim** — validators via `uv run --python 3.12`.

---

## 13. Batch Verdict

```text
BATCH APPROVED
```

---

## 14. Recommended Next Batch

**Smallest logical next batch:** cheatsheet + interview for **ENT-03** and **ENT-04** only (risk/oversight/assurance + security/privacy governance)—extends the ENT spine while keeping architecture/governance ownership from Batch 05 intact.

Do not auto-generate ENT-05–09 or LLM-03/08 in the same turn.
