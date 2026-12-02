# Audit — AIF (AIF-01 … AIF-07) Interview-Readiness Artifacts

**Date:** 2026-11-25  
**Mode:** AUDIT-ONLY (no artifact, doc, script, template or manifest modified; this file is the only write)  
**Canonical:** `docs/02-AIF/` (read-only)  
**Scope:** 7 cheatsheets (`cheatsheets/AIF/`) + 7 interview sets (`interview/AIF/`) = **87 interview questions**.

**Method:** Full read of all 14 learner-facing files; programmatic check of 7-field question completeness, difficulty/type mix, lesson-ID coverage, and path existence (case-sensitive); cross-check of Mode/Notes/boundary Qs against pillar READMEs and domain readme ownership. Watch seams reviewed explicitly: **AIF↔LLM (esp. AIF-07)**, **AIF-05↔RET**, **AIF-01↔AIF-03/04**.

---

## 1. Summary

| Metric | Result |
|---|---|
| Cheatsheets present | 7 / 7 |
| Dedicated interview sets | 7 / 7 |
| Questions | 87 (11–13 per chapter) |
| Missing structural fields (Question / Expected / Interviewer-testing / Weak / Canonical ID+Path / Difficulty / Tags.type) | 0 |
| Broken / case-mismatched canonical links (cheatsheet + interview) | 0 |
| ID ↔ path mismatches | 0 (multi-ID rows still map to a single Path — see P2) |
| Cheatsheet size | 556–658 words; uniform 10-section compress template |
| Vendor / GenAI inflation | None substantive |
| **Domain average** | **8.6 / 10** |
| P0 | 0 |
| P1 | 2 |
| P2 | 8 |

**Verdict:** AIF interview-readiness is complete, boundary-aware, and structurally clean. Highest quality at the later seams (AIF-05↔RET/LLM-04, AIF-07↔LLM-05/PROD). Main gap is the watched **AIF-01↔AIF-03** interview hand-off (CS/header only). Remaining issues are lesson-coverage skew and dual-ID path mapping.

---

## 2. 7-Row Matrix

| Chapter | CS | Interview file | Qs | Score /10 | Ownership | Boundaries | Links | Status | Top issue |
|---|---|---|---|---|---|---|---|---|---|
| AIF-01 Mathematics | ✅ | `AIF-01-mathematics-foundation.md` | 12 | **8.0** | Clean | Partial — **AIF-04/05 yes; AIF-03 missing in IV** | OK | OK-notes | Watch seam AIF-01↔AIF-03 untested |
| AIF-02 AI Fundamentals | ✅ | `AIF-02-ai-fundamentals.md` | 13 | **8.5** | Clean | Good (Q13 → 03/04/07; AGT/PROD in CS) | OK | OK | Q13 omits AIF-05 named in CS Mode |
| AIF-03 ML Foundations | ✅ | `AIF-03-machine-learning-foundations.md` | 13 | **8.5** | Clean | Strong RET-10 (Q11); **LLM-08 CS-only** | OK | OK-notes | Paradigms `.02` = 1 Q; LLM-08 IV gap |
| AIF-04 Deep Learning | ✅ | `AIF-04-deep-learning-foundations.md` | 12 | **8.5** | Clean | Strong (Q12 → 06/07; Q9 → 03) | OK | OK-notes | Lessons `.01` / `.05` thin (1 Q each) |
| AIF-05 Representation | ✅ | `AIF-05-representation-learning.md` | 13 | **9.0** | Clean | **Best-in-set** (Q8 RET-06, Q9 LLM-04) | OK | OK | RET-10 not named (AIF-03 owns eval) |
| AIF-06 Sequence Modeling | ✅ | `AIF-06-sequence-modeling.md` | 11 | **8.5** | Clean | Strong AIF-07 hand-off (Q8/Q11); no QKV leak | OK | OK | Smallest set (11); LLM/PROD only in CS Notes |
| AIF-07 Transformers | ✅ | `AIF-07-transformer-foundations.md` | 13 | **9.0** | Clean | **Strong LLM-05/PROD** (Q10/Q13) + AIF-05/RET (Q12) | OK | OK | Junior-light (1× junior); tokenization → generic “LLM” |

**Domain average: (8.0 + 8.5 + 8.5 + 8.5 + 9.0 + 8.5 + 9.0) / 7 = 60.0 / 7 ≈ 8.57 → 8.6/10**

Status key: **OK** = no action required; **OK-notes** = usable, P1/P2 items pending.

---

## 3. Watch Seams

| Seam | Where covered | Assessment |
|---|---|---|
| **AIF↔LLM (esp. AIF-07)** | AIF-07 CS Mode/Notes + Q10 (KV cache → LLM-05/PROD) + Q13 (serve/quant → PROD; APIs/tokenization/decoding → LLM); AIF-05 Q9 → LLM-04; AIF-03 CS → LLM-08 | **Strong at AIF-07 and AIF-05.** AIF-03 interview tests RET-10 but **not** LLM-08 (CS distinction only) → P1. AIF-07 Q13 uses unnumbered “LLM” for tokenization/APIs while Q10 names LLM-05 → P2 |
| **AIF-05↔RET** | AIF-05 CS (RET-06), Q8 (dense retrieval failure before RET-06 tuning), Q12/Notes; AIF-07 Q12 (internal states ≠ retrieval); AIF-03 Q11 (RET-10 eval) | **Strong.** Representation foundations cleanly separated from ANN/RAG. Optional RET-10 name under AIF-05 quality claims would tighten the seam → P2 |
| **AIF-01↔AIF-03/04** | AIF-01 CS Mode/traps/Notes name AIF-03 and AIF-04; IV Q12 → AIF-04 (backprop); IV Q10 → AIF-05 (dot product ≠ similarity) | **AIF-04 covered; AIF-03 not.** No interview boundary Q that redirects ML algorithms / evaluation / generalization away from math → **P1** |
| AIF internal (04↔06↔07, 06↔07) | AIF-04 Q12; AIF-06 Q8/Q11; AIF-07 Mode | **Strong** — motivation vs mechanism discipline held |

---

## 4. Per-Chapter Notes

### AIF-01 — Mathematics Foundation (8.0)
- Cheatsheet: complete 7-lesson compress; clear AIF-05 operation-vs-meaning distinction; traps correctly defer ML/backprop/similarity.
- Interview: 12 Qs (junior 3 / mid 7 / senior 2); all lessons `.01`–`.07` hit; strong base-rate (Q3), sampling bias (Q6), shape-vs-semantics (Q8).
- **P1:** AIF-01↔AIF-03 never tested as a boundary Q (header/CS only); watch requires it alongside AIF-04.
- **P2:** Lesson `.04` heavy (3 Qs); `.01`/`.02`/`.05`/`.06` thin (1 each) — acceptable given 7 lessons, but uneven.

### AIF-02 — AI Fundamentals (8.5)
- Hybrid policy design (Q4), formulation (Q5), demo≠evidence (Q12), “need AI?” restraint (Q11) are strong interview items.
- Q13 correctly defers overfitting → AIF-03, training → AIF-04, attention → AIF-07.
- **P2:** CS Mode also excludes AIF-05 embeddings; Q13 does not name AIF-05. AGT/PROD appear in CS Notes only (no numbered AGT-xx).

### AIF-03 — Machine Learning Foundations (8.5)
- Leakage, temporal splits, imbalance, metric–decision fit, and RET-10 redirect (Q11) remain high value; offline/online diagnosis before PROD (Q12) is correct ownership.
- **P1:** CS Key Distinctions row “AIF-03 vs LLM-08” has **no interview counterpart** (RET-10 does) — asymmetric cross-domain boundary.
- **P2:** Lesson `.02` (paradigms) = 1 Q; Q12 lists three lesson IDs but one Path (`.04` file).

### AIF-04 — Deep Learning Foundations (8.5)
- Backprop≠update (Q6), vanishing/exploding (Q7), opt-vs-overfit curves (Q9), diagnosis order (Q11) are solid; Q12 cleanly owns generic NN mechanics vs AIF-06/07.
- **P2:** Lessons `.01` (perceptron/XOR) and `.05` (optimization dynamics) covered by 1 Q each; `.06` has 3.

### AIF-05 — Representation Learning (9.0)
- Geometry≠truth, metric-as-system, dense-vs-sparse, and task-bounded quality claims are interview-grade.
- Q8 (RET-06) and Q9 (LLM-04) are the domain’s clearest cross-domain ownership questions.
- **P2:** Representation-quality vs retrieval-eval could cite RET-10 once (today deferred implicitly via AIF-03).

### AIF-06 — Sequence Modeling (8.5)
- Hidden-state honesty, LSTM limits, attention *motivation* without QKV teaching, and “measure before replace” (Q10) hold the AIF-06↔AIF-07 contract.
- 11 Qs is proportional to 3 lessons; coverage `.01`–`.03` balanced.
- **P2:** CS Notes say “LLM inference → LLM / Serving → PROD” with no interview pointer (low risk given chapter scope).

### AIF-07 — Transformer Foundations (9.0)
- QKV, scaling caution, heads≠layers, positional need, mask leakage (Q6), families (Q7), train vs generate (Q9), KV cache cost (Q10), scaling realism (Q11) form a complete foundations set.
- Boundary discipline matches docs README “Covered elsewhere” (LLM / RET / PROD): no tokenizer/decoding/serving deep-dive.
- **P2:** Only 1 junior Q; Q13 defers tokenization/APIs to generic “LLM” rather than a chapter ID (Q10 already names LLM-05).

---

## 5. Issue Register

### P0 — none

### P1 (2)

| # | Chapter | Issue |
|---|---|---|
| P1-1 | AIF-01 | Interview lacks a dedicated **AIF-01↔AIF-03** boundary question (ML algorithms / evaluation / generalization). CS Mode, traps, and Notes name AIF-03; IV only tests AIF-04 (Q12) and AIF-05 (Q10). Watch seam incomplete. |
| P1-2 | AIF-03 | **LLM-08** appears in CS Key Distinctions but not in any interview Q; RET-10 is tested (Q11). Interview/CS boundary asymmetry on the AIF↔LLM eval seam. |

### P2 (8)

| # | Scope | Issue |
|---|---|---|
| P2-1 | AIF-03 | Lesson `.02` (learning paradigms) covered by 1 Q. |
| P2-2 | AIF-04 | Lessons `.01` and `.05` covered by 1 Q each; `.06` has 3. |
| P2-3 | AIF-01 | Lesson `.04` heavy (3); several other lessons at 1 Q. |
| P2-4 | AIF-03 Q12; AIF-05 Q5/Q8/Q10; AIF-06 Q9 | Multi-ID Canonical Lesson rows map to a **single** Path — tooling/learners see only one file. |
| P2-5 | AIF-05 | No explicit RET-10 pointer when discussing representation quality vs retrieval claims (AIF-03 Q11 covers RET-10). |
| P2-6 | AIF-07 | Q13 uses unnumbered “LLM” for tokenization/APIs; junior difficulty sparse (1/13). |
| P2-7 | All | CS “High-Value Interview Questions” (3 each) are not cross-indexed to interview Q numbers. |
| P2-8 | Domain | Question counts uneven (11 / 12 / 13); front matter lacks `chapter` / `question_count` / review date (systemic with other domains). |

---

## 6. Systemic vs Local

### Systemic (apply across AIF)
1. **Front-matter minimalism** — `artifact_type`, `mode`, `canonical_lessons`, `concepts_*` only; status inferred.
2. **Uniform short expected answers** — strong for mid-level recall; limited follow-up / rubric tiers.
3. **CS ↔ interview not cross-indexed** (P2-7).
4. **Multi-ID → single Path** pattern (P2-4) appears in several chapters.
5. **Positives:** 0 broken links; exact-case `Readme.md` paths; complete field schema on 87/87 Qs; vendor-neutral; every chapter has Mode ownership line + at least one architecture/boundary Q; AIF-06 never teaches QKV; AIF-07 never owns embeddings/retrieval/serving.

### Local
- AIF-01 missing AIF-03 IV boundary (P1-1)
- AIF-03 LLM-08 IV gap (P1-2)
- Lesson skew in 01/03/04; AIF-07 junior-light; AIF-05 optional RET-10 name

---

## 7. Recommended Order of Remediation (not performed — audit only)

1. Add one AIF-01 interview boundary Q redirecting ML algorithms/eval/generalization to AIF-03 (P1-1).
2. Add or extend an AIF-03 boundary Q for LLM-08 (parallel to Q11 RET-10) (P1-2).
3. Rebalance thin lessons (AIF-03.02, AIF-04.01/05) and fix multi-ID Path rows (P2-1–P2-4).
4. Optional seam polish: RET-10 under AIF-05 quality; number LLM chapters in AIF-07 Q13; map CS high-value prompts to Q IDs (P2-5–P2-7).

---

## 8. Inventory Snapshot

| Artifact | Path | Words / Qs |
|---|---|---|
| CS AIF-01 | `cheatsheets/AIF/AIF-01-mathematics-foundation.md` | ~658 w |
| CS AIF-02 | `cheatsheets/AIF/AIF-02-ai-fundamentals.md` | ~575 w |
| CS AIF-03 | `cheatsheets/AIF/AIF-03-machine-learning-foundations.md` | ~575 w |
| CS AIF-04 | `cheatsheets/AIF/AIF-04-deep-learning-foundations.md` | ~571 w |
| CS AIF-05 | `cheatsheets/AIF/AIF-05-representation-learning.md` | ~560 w |
| CS AIF-06 | `cheatsheets/AIF/AIF-06-sequence-modeling.md` | ~556 w |
| CS AIF-07 | `cheatsheets/AIF/AIF-07-transformer-foundations.md` | ~592 w |
| IV AIF-01…07 | `interview/AIF/AIF-0{1–7}-*.md` | 12+13+13+12+13+11+13 = **87 Q** |
