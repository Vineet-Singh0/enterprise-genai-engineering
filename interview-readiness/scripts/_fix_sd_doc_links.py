"""Fix system-design pack doc links to curriculum.json paths."""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CUR = json.loads((REPO / "interview-readiness/manifest/curriculum.json").read_text(encoding="utf-8"))
ID_TO_PATH = {
    str(x["id"]): str(x["path"]).replace("\\", "/")
    for x in CUR["lessons"]
    if x.get("id") and x.get("path")
}

LINK_RE = re.compile(
    r"\[(`?[A-Z]{2,4}-\d{2}(?:\.\d{2}|\.README)?`?)\]\((\.\./(?:\.\./){1,3}docs/[^)]+)\)"
)
HREF_RE = re.compile(r"\((?:\.\./)+docs/[^)]+\)")

SD_ROOT = REPO / "interview-readiness" / "system-design"
fixed_links = 0
files_touched: list[str] = []

for readme in sorted(SD_ROOT.glob("*/README.md")):
    text = readme.read_text(encoding="utf-8")
    original = text

    def repl(m: re.Match[str]) -> str:
        global fixed_links
        label = m.group(1)
        href = m.group(2).replace("\\", "/")
        lid = label.strip("`")
        canon = ID_TO_PATH.get(lid)
        if not canon:
            return m.group(0)
        new_href = "../../../" + canon
        if href != new_href:
            fixed_links += 1
            return f"[{label}]({new_href})"
        return m.group(0)

    text = LINK_RE.sub(repl, text)
    if text != original:
        readme.write_text(text, encoding="utf-8", newline="\n")
        files_touched.append(readme.parent.name)

print("files_touched", len(files_touched), files_touched)
print("links_rewritten", fixed_links)

broken: list[tuple[str, str]] = []
ok = 0
for readme in sorted(SD_ROOT.glob("*/README.md")):
    for m in HREF_RE.finditer(readme.read_text(encoding="utf-8")):
        href = m.group(0)[1:-1]
        target = (readme.parent / href).resolve()
        if target.is_file():
            ok += 1
        else:
            broken.append((readme.parent.name, href))
print("ok", ok, "broken", len(broken))
for b in broken:
    print("BROKEN", b[0], b[1])
