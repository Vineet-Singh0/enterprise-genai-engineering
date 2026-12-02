# Interview-Readiness Infrastructure

Application / revision / interview layer over the Enterprise GenAI Engineering curriculum.

## Source of truth

`docs/` remains the **canonical** curriculum.

```text
docs/
    ↓
Canonical Knowledge
    ↓
Interview-Readiness Layer
    ├── Cheatsheets   (compress)
    ├── Labs          (apply / operationalize)
    ├── Interview     (test)
    ├── System Design (connect / test)
    ├── Debugging     (apply / test)
    └── Project Stories (connect)
```

## Core generation rule

> **Interview-readiness artifacts apply, compress, test, connect, or operationalize concepts already taught in `docs/`. They do not become a second canonical teaching location for those concepts.**

| Artifact | Mode | Must not |
|---|---|---|
| Lesson in `docs/` | canonical-teaching | be replaced by IR content |
| Lab | apply / operationalize | re-teach full theory |
| Cheatsheet | compress | become a mini-textbook |
| Interview set | test | invent new canonical doctrine |

Every artifact must declare **Canonical Lessons** and only use **explicit** or **reviewed** ownership for enforcement.

`lesson-title-proxy` entries in `concept-map.json` are discovery aids only — **never** canonical ownership.

## Ownership overlay

Low-confidence automated extraction is handled in:

```text
manifest/ownership-overrides.yaml
```

Statuses: `explicit` | `reviewed` | `ambiguous` | `blocked`.

## Layout

```text
interview-readiness/
├── manifest/          # curriculum.json, concept-map, maps, ownership-overrides
├── templates/
├── scripts/
├── cheatsheets/       # compress artifacts
├── interview/         # test artifacts
├── labs/              # apply artifacts
├── reports/
└── tests/fixtures/
```

## Counts terminology

`curriculum.json` contains **426 curriculum content rows (354 lessons + 72 chapter READMEs)**.  
Domain overview READMEs are separate (7) and appear in scan counts, not those 426 rows.

## Commands

From repo root (Python 3.10+):

```bash
python interview-readiness/scripts/scan-curriculum.py
python interview-readiness/scripts/build-manifest.py
python interview-readiness/scripts/validate-manifest.py
python interview-readiness/scripts/validate-links.py
python interview-readiness/scripts/validate-ownership.py
python interview-readiness/scripts/validate-generated-artifacts.py
```

## Generation policy

```text
Existing Curriculum
        ↓
Manifest + Ownership Overrides
        ↓
Controlled Artifact Mapping
        ↓
Templates + Validators
        ↓
Human Review
        ↓
Generation (never bulk-blind)
```

## Phase status

- Phase 0: infrastructure + audit
- Phase 1A: ownership hardening + **three** representative artifacts only
