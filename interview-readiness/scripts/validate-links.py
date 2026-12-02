#!/usr/bin/env python3
"""Scan docs/ for broken relative markdown links (diagnostic; does not modify docs/)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import DOCS, REPO_ROOT  # noqa: E402

LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")


def main() -> int:
    if not DOCS.is_dir():
        print(f"ERROR: docs missing at {DOCS}", file=sys.stderr)
        return 1

    missing: list[tuple[str, str]] = []
    checked = 0
    for path in DOCS.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="replace")
        for m in LINK_RE.finditer(text):
            href = m.group(2).split()[0].strip("<>\"'")
            if re.match(r"^(https?:|mailto:|tel:|#|/)", href, re.I):
                continue
            if re.search(r"\.(png|jpg|jpeg|gif|svg|webp|pdf)(\b|$)", href, re.I):
                continue
            path_part = href.split("#", 1)[0].strip()
            if not path_part:
                continue
            checked += 1
            cand = (path.parent / path_part)
            ok = (
                cand.is_file()
                or cand.with_suffix(".md").is_file()
                or (
                    cand.is_dir()
                    and any((cand / n).is_file() for n in ("README.md", "Readme.md", "readme.md"))
                )
            )
            if not ok:
                missing.append((path.relative_to(REPO_ROOT).as_posix(), href))

    print(f"validate-links: checked={checked} missing={len(missing)}")
    for src, href in missing[:50]:
        print(f"  - {src} -> {href}")
    if len(missing) > 50:
        print(f"  ... +{len(missing) - 50} more")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
