#!/usr/bin/env python3
"""
Ownership safety checks for interview-readiness artifacts.

Hard rule:
  Only ownership_status in {explicit, reviewed} may be used for enforcement.
  lesson-title-proxy must NEVER be treated as canonical ownership.

Artifacts may APPLY concepts; they must not claim to own them.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST  # noqa: E402

CANONICAL_STATUSES = {"explicit", "reviewed"}
OWNS_CLAIM_RE = re.compile(
    r"(?i)\b(this\s+(lab|cheatsheet|guide|document|artifact)\s+owns|"
    r"canonical\s+source\s+for|this\s+is\s+the\s+canonical\s+teaching)\b"
)
PROXY_AS_OWNER_RE = re.compile(r"(?i)lesson-title-proxy")


def load_overrides() -> dict:
    path = MANIFEST / "ownership-overrides.yaml"
    if not path.is_file():
        return {"overrides": [], "summary": {}}
    # Minimal YAML subset reader for this file's shape
    text = path.read_text(encoding="utf-8")
    overrides = []
    current = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("  - chapter_id:"):
            if current:
                overrides.append(current)
            current = {"chapter_id": line.split(":", 1)[1].strip()}
        elif current is None:
            continue
        elif line.startswith("    ownership_status:"):
            current["ownership_status"] = line.split(":", 1)[1].strip()
        elif line.startswith("    review_reason:"):
            current["review_reason"] = line.split(":", 1)[1].strip().strip('"')
    if current:
        overrides.append(current)
    return {"overrides": overrides}


def load_canonical_owners() -> tuple[dict[str, str], dict[str, str], list[str]]:
    """Returns (concept->owner_lesson, chapter->status, warnings)."""
    warnings: list[str] = []
    owners: dict[str, str] = {}
    chapter_status: dict[str, str] = {}

    overrides = load_overrides().get("overrides") or []
    for o in overrides:
        cid = o.get("chapter_id")
        status = o.get("ownership_status")
        if cid and status:
            chapter_status[cid] = status
            if status not in CANONICAL_STATUSES | {"ambiguous", "blocked"}:
                warnings.append(f"unknown ownership_status for {cid}: {status}")
            if status in {"ambiguous", "blocked"}:
                warnings.append(f"{cid} is {status} — generation must not rely on it")

    path = MANIFEST / "concept-map.json"
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        for c in data.get("concepts") or []:
            status = c.get("ownership_status")
            if status == "lesson-title-proxy":
                continue  # discovery only
            if status not in CANONICAL_STATUSES and status != "explicit":
                # Phase 0 used "explicit"; also allow reviewed if ever present
                if status != "reviewed":
                    continue
            concept = (c.get("concept") or "").strip().lower()
            owner = (c.get("primary_owner") or {}).get("lesson")
            if concept and owner:
                owners[concept] = owner

    # Index reviewed chapter primary concepts from overrides file text
    ov_path = MANIFEST / "ownership-overrides.yaml"
    if ov_path.is_file():
        text = ov_path.read_text(encoding="utf-8")
        blocks = re.split(r"\n  - chapter_id:", text)
        for block in blocks[1:]:
            cid = block.split("\n", 1)[0].strip()
            m = re.search(r"ownership_status:\s*(\w+)", block)
            status = m.group(1) if m else ""
            chapter_status[cid] = status
            if status not in CANONICAL_STATUSES:
                continue
            for cm in re.finditer(r"^\s+- (.+)$", block, re.M):
                # skip non-concept lists by crude filter: only under primary_concepts
                pass
            # parse primary_concepts section
            pcm = re.search(r"primary_concepts:\n((?:    - .+\n)+)", block)
            if pcm:
                for line in pcm.group(1).splitlines():
                    concept = line.strip()[2:].strip().lower()
                    if concept:
                        owners[concept] = f"{cid}.README"

    return owners, chapter_status, warnings


def iter_artifact_files() -> list[Path]:
    roots = [
        IR_ROOT / "tests" / "fixtures",
        IR_ROOT / "labs",
        IR_ROOT / "cheatsheets",
        IR_ROOT / "interview",
    ]
    files: list[Path] = []
    for root in roots:
        if root.is_dir():
            files.extend(p for p in root.rglob("*.md") if p.is_file())
    return files


def main() -> int:
    owners, chapter_status, warnings = load_canonical_owners()
    files = iter_artifact_files()
    errors: list[str] = []

    print(f"canonical_owner_concepts={len(owners)}")
    print(f"override_chapters={len(chapter_status)}")
    reviewed = sum(1 for s in chapter_status.values() if s == "reviewed")
    ambiguous = sum(1 for s in chapter_status.values() if s == "ambiguous")
    blocked = sum(1 for s in chapter_status.values() if s == "blocked")
    print(f"overrides reviewed={reviewed} ambiguous={ambiguous} blocked={blocked}")

    for w in warnings:
        print(f"WARNING: {w}")

    real_files = [p for p in files if "tests/fixtures/" not in p.as_posix().replace("\\", "/")]
    if not real_files:
        print("validate-ownership: no non-fixture artifacts yet")
        # still OK if overrides exist
        if ambiguous or blocked:
            return 0
        print("validate-ownership: OK")
        return 0

    for path in real_files:
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(IR_ROOT).as_posix()
        if OWNS_CLAIM_RE.search(text):
            errors.append(f"{rel}: claims canonical ownership (forbidden)")
        if PROXY_AS_OWNER_RE.search(text) and re.search(r"(?i)canonical|primary_owner|owns", text):
            errors.append(f"{rel}: appears to treat lesson-title-proxy as ownership")
        if not re.search(r"(?i)canonical\s+lessons?", text):
            errors.append(f"{rel}: missing Canonical Lessons section")
        # Prefer explicit mode metadata
        if not re.search(r"(?i)(?:^|\n)---[\s\S]*?mode:\s*(apply|compress|test|connect|operationalize)", text):
            # allow if mode mentioned in body
            if not re.search(r"(?i)\bmode:\s*(apply|compress|test|connect|operationalize)\b", text):
                errors.append(f"{rel}: missing artifact mode (apply|compress|test|connect|operationalize)")

    if errors:
        print("FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("validate-ownership: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
