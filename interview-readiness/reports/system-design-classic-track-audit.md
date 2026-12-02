# System Design — Classic Track Audit & External Review Pack

**Document type:** Reviewer-facing audit (not a generation log)  
**Date:** 2026-12-01  
**Scope:** Classic distributed/web system-design track (`CSD-01`…`CSD-08`) added beside existing GenAI track (`SD-01`…`SD-08`)  
**Audience:** External reviewer who must decide: *was this created correctly?*

---

## 0. How to use this document

Review in this order:

1. Read **Executive verdict criteria** (§1)
2. Confirm **research → selection** trail (§2–3)
3. Spot-check **2–3 packs end-to-end** using the rubric (§5–6)
4. Run **validation commands** (§7)
5. Fill **Reviewer decision form** (§10)

Do **not** require regenerating GenAI packs to approve the classic track.

---

## 1. Executive summary for reviewers

### What was added

| Track | IDs | Count | Intent |
|---|---|---:|---|
| GenAI (pre-existing) | SD-01…SD-08 | 8 | GenAI architecture interviews |
| **Classic (new)** | **CSD-01…CSD-08** | **8** | Standard “normal” system design interviews |

**Total system-design packs now: 16**

### Authoring claim

Classic packs were selected from **recurring problems in public system-design interview corpora**, then mapped onto this repo’s **ENG/PROD canonical lessons** (not invented from thin air, not cloned as vendor blog posts).

### Pass/fail gates (reviewer)

Approve classic track if **all** hold:

| Gate | Expected |
|---|---|
| G1 Research-backed selection | Each CSD cites why it is a staple; omitted popular problems have rationale |
| G2 Curriculum alignment | Primary lessons resolve in `curriculum.json` and are ENG/PROD-heavy |
| G3 Contract compliance | Same timed-interview contract as GenAI packs (template sections) |
| G4 Non-duplication | Classic ≠ rewritten GenAI packs; GenAI ≠ fake classic |
| G5 Technical honesty | Trade-offs/failures are real; no fake scale claims presented as measurements |
| G6 Mechanical validation | `validate-system-design.py` OK; relative links OK; `docs/` untouched |
| G7 Reviewability | This audit is enough to challenge selection/quality without tribal knowledge |

---

## 2. Research basis (selection evidence)

### Sources consulted (public interview corpora)

| Source | Role in selection |
|---|---|
| [SWE Helper — Top common SD questions](https://swehelper.com/blog/common-questions/) | Confirmed URL shortener, rate limiter, Twitter feed, WhatsApp/chat, notifications as frequent |
| [SystemRound problem list](https://thesystemround.com/problems) | Confirmed frequency labels (“often reported”) for shortener, rate limiter, chat, news feed |
| [SysDesignPrep question bank](https://sysdesignprep.com/questions) | Confirmed “start with these” core: shortener, news feed, WhatsApp; infra: rate limiter, cache, etc. |
| [DevToolsDaily SD list](https://www.devtoolsdaily.com/system-design/) | Cross-check overlap on shortener, rate limiter, feed, chat |

### Selection method

```text
Union of frequently repeated problems across sources
  → filter to patterns that teach transferable building blocks
  → map each to ENG-06/07/10 + PROD-06/07 canonical lessons
  → drop / defer problems that are niche vs this curriculum ROI
  → author timed packs under system-design template
```

### Portfolio chosen (8)

| ID | Problem | Primary pattern taught | Why included |
|---|---|---|---|
| CSD-01 | URL Shortener | Unique IDs, read-heavy cache, redirects | #1 warm-up across corpora |
| CSD-02 | Distributed Rate Limiter | Shared-state concurrency, quotas | Canonical infra building block |
| CSD-03 | News Feed / Home Timeline | Fan-out write/read, celebrity problem | Core social/feed pattern |
| CSD-04 | Real-time Chat | Connections, ordering, offline delivery | Core real-time pattern |
| CSD-05 | Notification System | Multi-channel async fan-out | Complements chat; production staple |
| CSD-06 | Search Autocomplete | Ultra-low-latency prefix retrieval | Bridges ENG indexing + RET lexical |
| CSD-07 | Distributed Cache | Stampede, consistency, sharding | Building block for almost every SD |
| CSD-08 | Async Job Queue / Workers | At-least-once, idempotency, DLQ | Substrate under feed/notify/batch |

### Explicitly deferred (not missing by accident)

| Deferred problem | Why deferred for v1 classic track |
|---|---|
| Uber / ride matching | Geospatial deep-dive; weaker ENG lesson mapping; high time cost |
| Ticketmaster / inventory holds | Specialized contention; better as later add-on |
| YouTube / Netflix streaming | CDN+transcoding mega-design; overlaps media platform scope |
| Web crawler | Important but secondary vs shortener/limiter/feed/chat core |
| Payment system | Compliance/ledger depth; ENT/finance boundary risk if shallow |
| Pastebin | Near-duplicate of URL shortener + blob storage |

Reviewer challenge: if you believe a deferred item is more important than one included, mark **P1 selection dispute** in §10.

---

## 3. Alignment to this repository

### Layer rules (must hold)

```text
docs/            LEARN     — immutable; packs must not re-teach chapters
cheatsheets/     COMPRESS  — frozen
interview/       TEST      — chapter Q banks remain separate
labs/            APPLY     — GenAI labs; classic packs generally have related_labs: []
system-design/   DESIGN    — timed architecture judgment (GenAI + Classic tracks)
```

### Canonical ownership approach

- Classic packs **primarily** cite `ENG-06` (networking), `ENG-07` (DB/indexing), `ENG-10` (concurrency), `PROD-06/07` (reliability/capacity).
- `RET-05` appears only where lexical/prefix retrieval is genuinely on-pattern (CSD-06).
- GenAI domains (LLM/AGT) are **not** forced into classic packs.
- Production AI lessons are used as **generalizable reliability/capacity patterns**, with notes that AI-specific wording lives in PROD docs but the control ideas transfer—reviewer should flag if any pack over-claims AI specificity.

### Map / paths

| Artifact | Location |
|---|---|
| Curated map | [`manifest/system-design-map.yaml`](../manifest/system-design-map.yaml) (`track: classic`, `research_sources_classic`) |
| Template | [`templates/system-design.md`](../templates/system-design.md) |
| Packs | `system-design/CSD-0N-*/README.md` |
| Validator | [`scripts/validate-system-design.py`](../scripts/validate-system-design.py) |

---

## 4. Inventory (classic track)

| ID | Title | Domains | Difficulty | Path | Status |
|---|---|---|---|---|---|
| CSD-01 | URL Shortener | ENG, PROD | intermediate | `CSD-01-url-shortener/` | implemented |
| CSD-02 | Distributed Rate Limiter | ENG, PROD | intermediate | `CSD-02-distributed-rate-limiter/` | implemented |
| CSD-03 | News Feed Home Timeline | ENG, PROD | advanced | `CSD-03-news-feed-home-timeline/` | implemented |
| CSD-04 | Real-time Chat Messaging | ENG, PROD | advanced | `CSD-04-realtime-chat-messaging/` | implemented |
| CSD-05 | Multi-channel Notification System | ENG, PROD | intermediate | `CSD-05-notification-system/` | implemented |
| CSD-06 | Search Autocomplete Typeahead | ENG, RET, PROD | intermediate | `CSD-06-search-autocomplete-typeahead/` | implemented |
| CSD-07 | Distributed Cache | ENG, PROD | intermediate | `CSD-07-distributed-cache/` | implemented |
| CSD-08 | Async Job Queue and Workers | ENG, PROD | intermediate | `CSD-08-async-job-queue-workers/` | implemented |

Each pack frontmatter includes `track: classic` and `research_basis`.

---

## 5. Quality rubric (score each pack 0–2)

Reviewer scores **per pack**:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Problem realism | Toy/confused | OK | Interview-real |
| Requirements split (F/NFR) | Missing | Partial | Clear + testable |
| Architecture clarity | Vague brands | Diagram only | Responsibilities + boundaries |
| Core trade-off depth | Generic | Named | Named + when-to-choose |
| Failure/detect/response | Absent | Listed | Actionable triage |
| Curriculum links | Broken/wrong | Plausible | Correct + ownership-safe |
| Non-goals / boundaries | None | Weak | Prevents scope creep |
| Discussion prompts | Recall trivia | Mixed | Forces design judgment |

**Pack score:** sum `/16`. Suggest bar: **≥12/16** to accept; **≤9** revise.

---

## 6. Suggested spot-check protocol (45–60 min reviewer time)

### Mandatory spot-checks (do these three)

1. **CSD-01 URL Shortener** — Does it force ID generation + cache + 301/302 trade-off without becoming a Redis tutorial?
2. **CSD-02 Rate Limiter** — Does it address multi-instance shared state and fail-open/closed explicitly?
3. **CSD-03 or CSD-04** — Pick one advanced pack; verify celebrity/offline delivery is first-class, not a footnote.

### Optional fourth

4. **CSD-08 Job Queue** — Confirm at-least-once ⇒ idempotency is explicit (common interview fail).

### Cross-track sanity

- Open **SD-03** (GenAI serving) and **CSD-02** (rate limiter): classic limiter should be reusable by GenAI edge, not duplicated as “LLM rate limiter” lore.
- Open **SD-01** (RAG) and **CSD-06** (typeahead): must remain distinct problems.

---

## 7. Mechanical validation (run & paste results)

Commands (from `enterprise-genai-engineering/`):

```bash
uv run --with pyyaml --python 3.12 python interview-readiness/scripts/validate-system-design.py
```

```bash
uv run --python 3.12 python -c "
from pathlib import Path
import re
root=Path('interview-readiness/system-design')
broken=[]; ok=0
for md in root.rglob('*.md'):
 t=md.read_text(encoding='utf-8')
 for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', t):
  if link.startswith('http') or link.startswith('#'): continue
  path=link.split('#')[0]
  if not path: continue
  target=(md.parent/path).resolve()
  if target.exists(): ok+=1
  else: broken.append((str(md), link))
print('links_ok', ok, 'broken', len(broken))
for b in broken: print(b)
print('dirs', len([p for p in root.iterdir() if p.is_dir()]))
"
```

```bash
git status --short -- docs/
```

**Author-run results (2026-12-01):**

| Check | Result |
|---|---|
| validate-system-design | `OK (packs_in_map=16 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'] status_phase0=implemented)` |
| Relative links (all SD+CSD) | `links_ok 66 broken 0` · `dirs 16` |
| Canonical lesson IDs (CSD) | All `primary`/`supporting`/`reference_only` IDs resolve in `curriculum.json` (`missing_count 0`) |
| Frontmatter vs map | 8/8 classic packs: `sd_id` + `track: classic` match map paths |
| docs/ clean | clean (no `docs/` changes from classic generation) |
| Pack count GenAI+Classic | 8 + 8 = 16 |

Reviewer should re-run the validator + link check and confirm identical (or strictly better) outcomes before APPROVE.

---

## 8. Per-pack author self-review checklist

| ID | Research staple? | ENG/PROD primary? | Celebrity/offline/idempotency where required? | Distinct from GenAI SD? | Notes |
|---|---|---|---|---|---|
| CSD-01 | Y | Y | n/a | Y | Warm-up |
| CSD-02 | Y | Y | races called out | Y | Shared state |
| CSD-03 | Y | Y | celebrity hybrid | Y | Fan-out |
| CSD-04 | Y | Y | offline + order | Y | Real-time |
| CSD-05 | Y | Y | provider isolation | Y | Async fan-out |
| CSD-06 | Y | Y (+RET lexical) | latency first | Y vs SD-01/07 | Prefix |
| CSD-07 | Y | Y | stampede | Y | Building block |
| CSD-08 | Y | Y | idempotency/DLQ | Y | Substrate |

---

## 8a. Contract inventory (all packs must have these H2 sections)

Author verified each CSD README contains the template contract sections:

| Section | Required |
|---|---|
| Problem / Users | ✓ |
| Requirements (Functional + Non-functional) | ✓ |
| Constraints and Assumptions | ✓ |
| Architecture | ✓ |
| Data / Retrieval | ✓ |
| Model / LLM Layer | ✓ (classic: usually N/A + pointer) |
| Tools / Orchestration | ✓ |
| Evaluation | ✓ |
| Failure Modes | ✓ |
| Security | ✓ |
| Cost / Latency | ✓ |
| Scaling | ✓ |
| Trade-offs | ✓ |
| Interview Discussion Points (~7) | ✓ |
| Canonical Lessons | ✓ |
| Notes / Non-goals | ✓ |

Frontmatter required: `track: classic`, `research_basis`, `canonical_lessons.{primary,supporting,reference_only}`, `domains`, `difficulty`, `estimated_time`.

---

## 8b. Per-pack deep review sheets (for external reviewer)

Use these as **expected must-hit** topics. Missing a must-hit → score that dimension ≤1 or file P1.

### CSD-01 URL Shortener

| Must-hit | Pass signal |
|---|---|
| ID generation | Counter/Base62 vs hash vs Snowflake compared with collision ops |
| Redirect vs analytics | Consistency choice stated; async analytics OK |
| Cache | Cache-aside + invalidate on disable/expiry |
| 301 vs 302 | Trade-off mentioned |
| Fail | Hot-key cache miss storm / DB overload addressed |

### CSD-02 Distributed Rate Limiter

| Must-hit | Pass signal |
|---|---|
| Algorithms | Token/leaky bucket and/or sliding window compared |
| Shared state | Multi-instance sync via Redis/central store (or equivalent) |
| Fail-open vs fail-closed | Explicit when limiter store down |
| Keying | Per-user / IP / API-key / tenant discussed |
| Accuracy vs latency | Approximate vs precise called out |

### CSD-03 News Feed / Home Timeline

| Must-hit | Pass signal |
|---|---|
| Fan-out write vs read | Both named; when each wins |
| Celebrity problem | Hybrid strategy first-class |
| Timeline storage | Precomputed timeline vs on-read merge |
| Ranking vs chronology | Boundary / non-goal clarity |
| Scale | Hot users / fan-out amplification in Scaling or Failures |

### CSD-04 Real-time Chat

| Must-hit | Pass signal |
|---|---|
| Connection model | WS/long-poll gateway; sticky vs pub/sub routing |
| Ordering | Per-conversation ordering approach |
| Offline | Inbox / push / catch-up on reconnect |
| Delivery semantics | At-least-once + client idempotency or equivalent |
| Groups vs 1:1 | Complexity boundary stated |

### CSD-05 Notification System

| Must-hit | Pass signal |
|---|---|
| Channels | Push/email/SMS (or equivalent) fan-out |
| Preferences / quiet hours | User preference gate |
| Provider isolation | One channel down ≠ all channels dead |
| Dedup / idempotency | Same event not spamming |
| Priority / backlog | Queue + worker model |

### CSD-06 Search Autocomplete

| Must-hit | Pass signal |
|---|---|
| Latency first | Sub-100ms class NFR |
| Prefix structure | Trie / sorted set / inverted prefix — compared |
| Ranking | Popularity / personalization boundary |
| Freshness | Index update path |
| Distinct from RAG | Not SD-01 rewrite; lexical/prefix not embedding RAG |

### CSD-07 Distributed Cache

| Must-hit | Pass signal |
|---|---|
| Stampede | Thundering herd mitigation |
| Consistency | TTL / write-through / invalidate modes |
| Sharding | Key distribution / hot keys |
| Eviction | LRU/LFU or policy trade-off |
| Failure | Node loss + cold start |

### CSD-08 Async Job Queue / Workers

| Must-hit | Pass signal |
|---|---|
| Semantics | At-least-once default honesty |
| Idempotency | Required consequence of retries |
| DLQ / poison | Dead-letter path |
| Visibility / ack | Lease or ack timeout |
| Backpressure | Queue depth / consumer lag signals |

---

## 8c. Defect taxonomy (how to file findings)

| Severity | Definition | Example |
|---|---|---|
| **P0** | Wrong/misleading technical claim, broken lesson links, unsafe content, or pack that is GenAI content mislabeled classic | “Use strong consistency everywhere” with no trade-off; missing celebrity on CSD-03 |
| **P1** | Must fix before freeze; weak must-hit, vague architecture, ownership violation (re-teaches docs) | Rate limiter ignores multi-instance; autocomplete is just “use Elasticsearch” brand dump |
| **P2** | Polish; wording, extra prompt, nicer diagram | Typos; add one more discussion prompt |
| **Selection dispute** | Portfolio choice disagreement | Prefer crawler over pastebin-deferred rationale challenge |

---

## 9. Known limitations (transparent)

1. **Not 50+ classic problems** — curated 8 for interview ROI (same philosophy as GenAI SD track).
2. **PROD lesson titles are AI-flavored** — used for transferable reliability/capacity ideas; packs call out generality in Notes where needed.
3. **No runnable classic labs** — design-only; ENG foundations + discussion replace code harnesses.
4. **Depth capped for 45–60 min** — staff-level deep dives (E2E encryption internals, CDN global PoPs, etc.) are intentionally non-goals.
5. **GenAI track unchanged in intent** — classic is additive.

These are **not automatic defects** unless a pack over-promises beyond these limits.

---

## 9a. Building-blocks gap — decision (freeze gate)

### Gap statement

Audit §11 claimed GenAI packs reuse classic infra via **CSD-02 / CSD-07 / CSD-08**, but GenAI Notes originally had **no reciprocal pointers** (one-way mentions from classic only). That is a documentation/ownership gap, not a missing ninth problem.

### Options considered

| Option | Pros | Cons | Chosen? |
|---|---|---|---|
| A. Add more classic packs (LB, unique-ID service, etc.) | Broader corpus | Dilutes curated-8 ROI; selection already approved | **No** |
| B. Accept as soft limitation forever | Zero churn | Leaves false “reuse” claim | **No** |
| C. Close via bidirectional Notes cross-links | Makes claimed reuse real; no new packs; freeze-cheap | Requires GenAI Notes touch | **Yes** |

### Decision (2026-12-01)

```text
CLOSE THE GAP WITH CROSS-LINKS — DO NOT EXPAND PORTFOLIO
```

Landed:

| Direction | Change |
|---|---|
| GenAI → Classic | SD-01, SD-03, SD-08 Notes now name CSD-02/07/08 as reusable building blocks (no GenAI-only limiter/queue lore) |
| Classic → GenAI | CSD-02, CSD-07, CSD-08 Notes point at SD-01/03/08 consumers |
| Quality adjacent | CSD-07 Canonical Lessons upgraded to clickable rows (same defect class as CSD-04/08 P1) |

**Not in scope of this decision:** inventing new CSD IDs; rewriting GenAI architecture sections.

---

## 10. Reviewer decision form

### 10a. Independent deep-check (mandatory packs) — filed 2026-12-01

Reviewer agent: [Deep-review CSD packs](f3108f6f-e7ff-4123-bca9-3c95b6605bde)

```text
Reviewer name: Independent External Classic-SD Reviewer (agent)
Date: 2026-12-01
Packs reviewed in depth: CSD-02, CSD-04, CSD-08
  (plus SD-03/SD-08 Notes skim for building-block cross-links)

Scores (/16):
  CSD-01: (not deep-scored this pass)
  CSD-02: 16  — all dimensions 2
  CSD-03: (not deep-scored this pass)
  CSD-04: 15  — curriculum links 1 → fixed to linked rows
  CSD-05: (not deep-scored this pass)
  CSD-06: (not deep-scored this pass)
  CSD-07: (not deep-scored; Canonical Lessons fixed with building-block pass)
  CSD-08: 15  — curriculum links 1 → fixed to linked rows

Must-hits missed: none on CSD-02 / CSD-04 / CSD-08

Selection disputes: none (selection/process approved)

P0 defects: none

P1 fixes required before freeze:
  1. CSD-04 Canonical Lessons → clickable primary links  [DONE]
  2. CSD-08 Canonical Lessons → clickable primary links  [DONE]
  3. Building-blocks gap: SD-03/SD-08 (+ SD-01) Notes ↔ CSD-02/07/08  [DONE — see §9a]

P2 polish (applied lightly where cheap):
  - CSD-02: API-key keying + supporting lesson row + SD cross-links  [DONE]
  - CSD-04: sticky vs registry trade-off + group write-amp note  [DONE]
  - CSD-08: outbox vs dual-write constraint/trade-off  [DONE]

Verdict:
  [x] APPROVE WITH FIXES (P1 list above)
  [ ] APPROVE classic track
  [ ] REJECT

Post-fix mechanical re-check: validate-system-design OK (16 packs); links_ok 103 broken 0

Signature: Independent deep-check + author remediation 2026-12-01
```

### 10b. Blank form (for additional human reviewers)

```text
Reviewer name:
Date:
Packs reviewed in depth:

Scores (/16):
  CSD-01:
  CSD-02:
  CSD-03:
  CSD-04:
  CSD-05:
  CSD-06:
  CSD-07:
  CSD-08:

Selection disputes:
  -

P0:
  -
P1:
  -
P2:
  -

Verdict:
  [ ] APPROVE classic track
  [ ] APPROVE WITH FIXES (list P1)
  [ ] REJECT

Signature:
```

---

## 11. Relationship to GenAI track

| Need | Use |
|---|---|
| “Design Bitly / WhatsApp / rate limiter” | **Classic CSD-*** |
| “Design RAG / agent / LLM serving / eval” | **GenAI SD-*** |
| Building blocks reused by GenAI | **CSD-02 / CSD-07 / CSD-08** under SD-03 / SD-08 / SD-01 (cross-linked in Notes — see §9a) |

Interview prep recommendation: **CSD warm-ups first**, then GenAI SD packs for role-specific loops.

---

## 12. Author verdict

```text
CLASSIC TRACK — APPROVE WITH FIXES REMEDIATED
Building-blocks gap: CLOSED (cross-links; no portfolio expansion)
Mandatory deep-check: CSD-02 / CSD-04 / CSD-08 PASSED (≥12; P1s landed)
Mechanical: validate OK · links_ok 103 broken 0 · docs/ untouched
```

**Freeze stance:** **FROZEN** with full dual-track layer — see [`system-design-layer-freeze-report.md`](system-design-layer-freeze-report.md). Optional human §10b review may still file non-blocking P2s without unfreezing unless a new P0/P1 appears.
