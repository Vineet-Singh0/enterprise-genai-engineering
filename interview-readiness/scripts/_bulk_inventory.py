from pathlib import Path
import re
import json

REPO = Path(__file__).resolve().parents[2]
DOCS = REPO / "docs"
IR = REPO / "interview-readiness"
domains = [
    ("01-ENG", "ENG"),
    ("02-AIF", "AIF"),
    ("03-LLM", "LLM"),
    ("04-RET", "RET"),
    ("05-AGT", "AGT"),
    ("06-PROD", "PROD"),
    ("07-ENT", "ENT"),
]

chapters = []
for folder, dom in domains:
    d = DOCS / folder
    if not d.is_dir():
        continue
    for ch in sorted(d.iterdir()):
        if not ch.is_dir():
            continue
        m = re.match(rf"({dom}-\d+)", ch.name)
        if not m:
            continue
        cid = m.group(1)
        lessons = sorted(
            [
                p.name
                for p in ch.glob("*.md")
                if p.name.lower() != "readme.md"
            ]
        )
        chapters.append(
            {
                "domain": dom,
                "id": cid,
                "dir": str(ch.relative_to(REPO)).replace("\\", "/"),
                "lessons": lessons,
                "n_lessons": len(lessons),
            }
        )

cheat: dict[str, list[str]] = {}
for p in (IR / "cheatsheets").rglob("*.md"):
    rel = str(p.relative_to(REPO)).replace("\\", "/")
    m = re.match(r"((?:ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d+)", p.name)
    if m:
        cheat.setdefault(m.group(1), []).append(rel)
    if "AGT-02-03" in p.name:
        cheat.setdefault("AGT-02", []).append(rel + "#combined")
        cheat.setdefault("AGT-03", []).append(rel + "#combined")

iv: dict[str, list[str]] = {}
for p in (IR / "interview").rglob("*.md"):
    rel = str(p.relative_to(REPO)).replace("\\", "/")
    m = re.match(r"((?:ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d+)", p.name)
    if m:
        iv.setdefault(m.group(1), []).append(rel)
    if p.name == "dense-retrieval-and-rag-retrieval.md":
        iv.setdefault("RET-06", []).append(rel + "#legacy")
    if p.name == "agent-runtime-and-tool-execution.md":
        iv.setdefault("AGT-02", []).append(rel + "#combined")
        iv.setdefault("AGT-03", []).append(rel + "#combined")
    if p.name == "ai-observability-and-telemetry.md":
        iv.setdefault("PROD-05", []).append(rel + "#legacy")

rows = []
missing_c = []
missing_i = []
complete = []
for c in chapters:
    cid = c["id"]
    has_c = cid in cheat
    has_i = cid in iv
    if has_c and has_i:
        status = "COMPLETE"
        complete.append(cid)
    elif has_i and not has_c:
        status = "NEED_CHEAT"
        missing_c.append(cid)
    elif has_c and not has_i:
        status = "NEED_INT"
        missing_i.append(cid)
    else:
        status = "NEED_BOTH"
        missing_c.append(cid)
        missing_i.append(cid)
    rows.append({**c, "has_cheat": has_c, "has_interview": has_i, "status": status})
    print(f"{cid}\tlessons={c['n_lessons']}\tcheat={has_c}\tint={has_i}\t{status}")

out = {
    "total_chapters": len(chapters),
    "complete": complete,
    "missing_cheatsheet": missing_c,
    "missing_interview": missing_i,
    "rows": rows,
}
(IR / "reports" / "_bulk_inventory.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print("---")
print("complete", len(complete))
print("missing_cheatsheet", len(missing_c))
print("missing_interview", len(missing_i))
print("need_any", len(set(missing_c) | set(missing_i)))
