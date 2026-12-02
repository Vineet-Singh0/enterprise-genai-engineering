#!/usr/bin/env python3
"""Re-inventory chapter-level IR coverage after bulk generation."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
IR = ROOT / "interview-readiness"
CS = IR / "cheatsheets"
IV = IR / "interview"
OUT = IR / "reports" / "_bulk_inventory.json"
COV = IR / "reports" / "interview-readiness-coverage.md"

CHAPTER_RE = re.compile(r"^(ENG|AIF|LLM|RET|AGT|PROD|ENT)-(\d{2})\b")
DOMAIN_ORDER = ["ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"]


def chapter_files(root: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    if not root.is_dir():
        return found
    for path in root.rglob("*.md"):
        if path.name.lower() == "readme.md":
            continue
        m = CHAPTER_RE.match(path.name)
        if m:
            cid = f"{m.group(1)}-{m.group(2)}"
            found.setdefault(cid, []).append(str(path.relative_to(IR)).replace("\\", "/"))
            continue
        # Legacy aliases used as coverage for completed chapters
        text = path.read_text(encoding="utf-8", errors="replace")[:2000]
        for cid in re.findall(r"\b((?:ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2})\b", text):
            # Only count legacy file if chapter id appears in frontmatter/title region
            if cid in path.name.upper() or f"`{cid}`" in text or f"# {cid}" in text or f"chapter: {cid}" in text.lower():
                found.setdefault(cid, []).append(str(path.relative_to(IR)).replace("\\", "/"))
    return found


def discover_chapters() -> list[dict]:
    chapters = []
    for domain in DOMAIN_ORDER:
        matches = sorted(DOCS.glob(f"*-{domain}"))
        if not matches:
            continue
        domain_dir = matches[0]
        for chapter_dir in sorted(domain_dir.iterdir()):
            if not chapter_dir.is_dir():
                continue
            m = CHAPTER_RE.match(chapter_dir.name)
            if not m:
                continue
            cid = f"{m.group(1)}-{m.group(2)}"
            readme = None
            for cand in ("README.md", "Readme.md", "readme.md"):
                if (chapter_dir / cand).exists():
                    readme = chapter_dir / cand
                    break
            title = chapter_dir.name
            if readme:
                first = readme.read_text(encoding="utf-8", errors="replace").splitlines()
                for line in first[:30]:
                    if line.startswith("# "):
                        title = line[2:].strip()
                        break
            lessons = sorted(
                p.name
                for p in chapter_dir.glob("*.md")
                if p.name.lower() not in {"readme.md"}
            )
            chapters.append(
                {
                    "id": cid,
                    "domain": m.group(1),
                    "title": title,
                    "path": str(chapter_dir.relative_to(ROOT)).replace("\\", "/"),
                    "lessons": lessons,
                }
            )
    return chapters


def main() -> None:
    chapters = discover_chapters()
    cs_map = chapter_files(CS)
    iv_map = chapter_files(IV)

    # Explicit legacy coverage mapping for known non-prefixed interview files
    legacy_iv = {
        "PROD-05": ["interview/PROD/ai-observability-and-telemetry.md"],
        "RET-06": ["interview/RET/dense-retrieval-and-rag-retrieval.md"],
        "AGT-02": ["interview/AGT/agent-runtime-and-tool-execution.md"],
        "AGT-03": ["interview/AGT/agent-runtime-and-tool-execution.md"],
    }
    for cid, paths in legacy_iv.items():
        for p in paths:
            if (IR / p).exists():
                iv_map.setdefault(cid, [])
                if p not in iv_map[cid]:
                    iv_map[cid].append(p)

    rows = []
    complete, need_cs, need_iv, need_both = [], [], [], []
    for ch in chapters:
        cid = ch["id"]
        has_cs = cid in cs_map and bool(cs_map[cid])
        has_iv = cid in iv_map and bool(iv_map[cid])
        if has_cs and has_iv:
            status = "COMPLETE"
            complete.append(cid)
        elif not has_cs and not has_iv:
            status = "NEED_BOTH"
            need_both.append(cid)
            need_cs.append(cid)
            need_iv.append(cid)
        elif not has_cs:
            status = "NEED_CHEATSHEET"
            need_cs.append(cid)
        else:
            status = "NEED_INTERVIEW"
            need_iv.append(cid)
        rows.append(
            {
                **ch,
                "cheatsheet": cs_map.get(cid, []),
                "interview": iv_map.get(cid, []),
                "status": status,
            }
        )

    payload = {
        "total_chapters": len(chapters),
        "complete": complete,
        "missing_cheatsheet": need_cs,
        "missing_interview": need_iv,
        "need_both": need_both,
        "rows": rows,
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    lines = [
        "# Interview-Readiness Coverage",
        "",
        "Filesystem-derived chapter coverage for cheatsheet + interview artifacts.",
        "",
        f"- Eligible chapters: **{len(chapters)}**",
        f"- Complete (CS + IV): **{len(complete)}**",
        f"- Missing cheatsheet: **{len(need_cs)}**",
        f"- Missing interview: **{len(need_iv)}**",
        f"- Labs: out of scope for this pass (marked —)",
        "",
        "| Domain | Chapter | Cheatsheet | Interview | Lab | Status |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        cs = "✓" if row["cheatsheet"] else "missing"
        iv = "✓" if row["interview"] else "missing"
        lines.append(
            f"| {row['domain']} | {row['id']} | {cs} | {iv} | — | {row['status']} |"
        )
    lines.append("")
    COV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"chapters={len(chapters)} complete={len(complete)} "
        f"missing_cs={len(need_cs)} missing_iv={len(need_iv)}"
    )
    print(f"wrote {OUT.relative_to(ROOT)}")
    print(f"wrote {COV.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
