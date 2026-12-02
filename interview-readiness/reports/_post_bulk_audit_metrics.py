#!/usr/bin/env python3
"""Audit-only metrics extraction. Does not modify IR artifacts."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IR = ROOT / "interview-readiness"
CS = IR / "cheatsheets"
IV = IR / "interview"
INV = IR / "reports" / "_bulk_inventory.json"
OUT = IR / "reports" / "_post_bulk_audit_metrics.json"

CHAPTER_RE = re.compile(r"^(ENG|AIF|LLM|RET|AGT|PROD|ENT)-(\d{2})\b")
WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-']*")
DIFF_RE = re.compile(r"(?im)^###\s*Difficulty\s*\n+`?(junior|mid|senior)`?", re.M)
Q_RE = re.compile(r"(?m)^##\s+Q\d+")
WEAK_BAD = re.compile(r"(?i)i don't know|idk|no idea")


def words(text: str) -> int:
    return len(WORD_RE.findall(text))


def chapter_id(name: str) -> str | None:
    m = CHAPTER_RE.match(name)
    return f"{m.group(1)}-{m.group(2)}" if m else None


def classify_extra(path: Path, kind: str) -> dict:
    rel = str(path.relative_to(IR)).replace("\\", "/")
    name = path.name
    cid = chapter_id(name)
    if cid:
        return {"path": rel, "kind": kind, "class": "CANONICAL_CANDIDATE", "chapter": cid}
    text = path.read_text(encoding="utf-8", errors="replace")[:3000]
    if "AGT-02" in text and "AGT-03" in text or "02-03" in name:
        return {"path": rel, "kind": kind, "class": "LEGACY COMBINED", "chapter": "AGT-02/03"}
    if "dense-retrieval" in name:
        return {"path": rel, "kind": kind, "class": "LEGACY ALIAS", "chapter": "RET-06"}
    if "agent-runtime" in name:
        return {"path": rel, "kind": kind, "class": "LEGACY ALIAS", "chapter": "AGT-02/03"}
    if "observability" in name and "PROD" in rel:
        return {"path": rel, "kind": kind, "class": "LEGACY ALIAS", "chapter": "PROD-05"}
    return {"path": rel, "kind": kind, "class": "UNKNOWN", "chapter": None}


def analyze_cs(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    sections = {
        "chapter": bool(re.search(r"(?im)^##\s+Chapter\b", text)),
        "core_definition": bool(re.search(r"(?im)^##\s+Core\s+Definitions?\b", text)),
        "mental_model": bool(re.search(r"(?im)^##\s+Mental\s+Model\b", text)),
        "distinctions": bool(re.search(r"(?im)^##\s+Key\s+Distinctions\b", text)),
        "tradeoffs": bool(re.search(r"(?im)trade[-\s]?offs?", text)),
        "failure_modes": bool(re.search(r"(?im)failure\s+modes?", text)),
        "interview_traps": bool(re.search(r"(?im)interview\s+traps?", text)),
        "hv_questions": bool(re.search(r"(?im)high[-\s]?value\s+interview\s+questions?", text)),
        "canonical_lessons": bool(re.search(r"(?im)^##\s+Canonical\s+Lessons\b", text)),
        "notes": bool(re.search(r"(?im)^##\s+Notes\b", text)),
        "mode_compress": "mode: compress" in text,
        "artifact_cheatsheet": "artifact_type: cheatsheet" in text,
    }
    return {
        "path": str(path.relative_to(IR)).replace("\\", "/"),
        "words": words(text),
        "sections": sections,
        "missing_sections": [k for k, v in sections.items() if not v],
    }


def analyze_iv(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    q_blocks = re.split(r"(?m)^##\s+Q\d+[^\n]*\n", text)[1:]
    diffs = DIFF_RE.findall(text)
    weak_bad = []
    missing_fields = []
    for i, block in enumerate(q_blocks, 1):
        for field in [
            r"(?im)^###\s+Question\b",
            r"(?im)^###\s+Expected\s+Answer\b",
            r"(?im)^###\s+What\s+the\s+Interviewer\s+Is\s+Testing\b",
            r"(?im)^###\s+Common\s+Weak\s+Answer\b",
            r"(?im)^###\s+Canonical\s+Lesson\b",
            r"(?im)^###\s+Difficulty\b",
        ]:
            if not re.search(field, block):
                missing_fields.append(f"Q{i}:{field}")
        m = re.search(r"(?im)^###\s+Common\s+Weak\s+Answer\s*\n+(.+?)(?:\n###|\n##|\Z)", block, re.S)
        if m and WEAK_BAD.search(m.group(1)):
            weak_bad.append(i)
    # crude type tags from Tags sections
    types = re.findall(r"(?im)^-\s*type:\s*`?([a-z\-]+)`?", text)
    return {
        "path": str(path.relative_to(IR)).replace("\\", "/"),
        "words": words(text),
        "question_count": len(Q_RE.findall(text)),
        "difficulty_counts": {
            "junior": sum(1 for d in diffs if d.lower() == "junior"),
            "mid": sum(1 for d in diffs if d.lower() == "mid"),
            "senior": sum(1 for d in diffs if d.lower() == "senior"),
        },
        "type_tags": {t: types.count(t) for t in sorted(set(types))},
        "weak_answer_bad": weak_bad,
        "missing_fields": missing_fields[:20],
        "mode_test": "mode: test" in text,
        "artifact_iv": "artifact_type: interview" in text,
    }


def main() -> None:
    inv = json.loads(INV.read_text(encoding="utf-8"))
    rows = []
    all_cs = sorted(CS.rglob("*.md"))
    all_iv = sorted(IV.rglob("*.md"))
    extras = []
    for p in all_cs:
        if p.name.lower() == "readme.md":
            continue
        cid = chapter_id(p.name)
        if not cid:
            extras.append(classify_extra(p, "cheatsheet"))
    for p in all_iv:
        if p.name.lower() == "readme.md":
            continue
        cid = chapter_id(p.name)
        if not cid:
            extras.append(classify_extra(p, "interview"))

    # Detect multiple CS/IV per chapter
    from collections import defaultdict

    cs_by = defaultdict(list)
    iv_by = defaultdict(list)
    for p in all_cs:
        cid = chapter_id(p.name)
        if cid:
            cs_by[cid].append(p)
    for p in all_iv:
        cid = chapter_id(p.name)
        if cid:
            iv_by[cid].append(p)

    for row in inv["rows"]:
        cid = row["id"]
        cs_paths = cs_by.get(cid, [])
        iv_paths = iv_by.get(cid, [])
        # Prefer dedicated chapter-prefixed file; inventory may list legacy
        cs = cs_paths[0] if cs_paths else None
        iv = iv_paths[0] if iv_paths else None
        # Prefer longest dedicated if multiple
        if len(cs_paths) > 1:
            cs = sorted(cs_paths, key=lambda p: (0 if CHAPTER_RE.match(p.name) else 1, -len(p.name)))[0]
        if len(iv_paths) > 1:
            iv = sorted(iv_paths, key=lambda p: (0 if CHAPTER_RE.match(p.name) else 1, -len(p.name)))[0]
        entry = {
            "id": cid,
            "domain": row["domain"],
            "title": row["title"],
            "cs_files": [str(p.relative_to(IR)).replace("\\", "/") for p in cs_paths],
            "iv_files": [str(p.relative_to(IR)).replace("\\", "/") for p in iv_paths],
            "cheatsheet": analyze_cs(cs) if cs else None,
            "interview": analyze_iv(iv) if iv else None,
            "duplicate_cs": len(cs_paths) > 1,
            "duplicate_iv": len(iv_paths) > 1,
        }
        rows.append(entry)

    payload = {
        "eligible_chapters": len(inv["rows"]),
        "cs_files_total": len([p for p in all_cs if p.name.lower() != "readme.md"]),
        "iv_files_total": len([p for p in all_iv if p.name.lower() != "readme.md"]),
        "extras": extras,
        "rows": rows,
        "cs_word_stats": {},
        "iv_q_stats": {},
    }
    cs_words = [r["cheatsheet"]["words"] for r in rows if r["cheatsheet"]]
    iv_qs = [r["interview"]["question_count"] for r in rows if r["interview"]]
    if cs_words:
        payload["cs_word_stats"] = {
            "min": min(cs_words),
            "max": max(cs_words),
            "avg": round(sum(cs_words) / len(cs_words), 1),
            "below_400": sum(1 for w in cs_words if w < 400),
            "above_700": sum(1 for w in cs_words if w > 700),
            "above_900": sum(1 for w in cs_words if w > 900),
        }
    if iv_qs:
        payload["iv_q_stats"] = {
            "min": min(iv_qs),
            "max": max(iv_qs),
            "avg": round(sum(iv_qs) / len(iv_qs), 1),
            "below_10": sum(1 for q in iv_qs if q < 10),
            "above_15": sum(1 for q in iv_qs if q > 15),
        }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"chapters={payload['eligible_chapters']} cs_files={payload['cs_files_total']} iv_files={payload['iv_files_total']}")
    print(f"extras={len(extras)} cs_words={payload['cs_word_stats']} iv_q={payload['iv_q_stats']}")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
