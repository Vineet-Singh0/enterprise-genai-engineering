#!/usr/bin/env python3
"""Validate debugging-map.yaml and any generated debugging packs."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST, REPO_ROOT, load_yaml  # noqa: E402

REQUIRED_PACK_KEYS = [
    "dbg_id",
    "title",
    "status",
    "domains",
    "related_labs",
    "related_system_design",
    "related_project_stories",
    "difficulty",
    "estimated_time",
    "incident_honesty",
    "debug_targets",
    "path",
]

ALLOWED_DIFFICULTY = {"intermediate", "advanced"}
ALLOWED_STATUS = {"planned", "optional", "deferred", "implemented", "proposal"}
ALLOWED_HONESTY = {"synthetic", "lab-derived", "design-only"}
DOMAINS = {"ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"}

DBG_SECTION_PATTERNS = [
    r"(?i)^##\s+Incident",
    r"(?i)^##\s+Constraints",
    r"(?i)^##\s+Artifacts",
    r"(?i)^##\s+Hypotheses",
    r"(?i)^##\s+Localization",
    r"(?i)^##\s+Likely\s+Root\s+Causes",
    r"(?i)^##\s+Fix\s+and\s+Verify",
    r"(?i)^##\s+Anti-?Patterns",
    r"(?i)^##\s+Interview\s+Discussion",
    r"(?i)^##\s+Canonical\s+Lessons",
    r"(?i)^##\s+Related\s+Artifacts",
    r"(?i)^##\s+Notes",
]


def lesson_id_ok(lid: str) -> bool:
    return bool(re.match(r"^(ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2}(\.\d{2}|\.README)?$", lid))


def load_curriculum_lesson_ids() -> set[str]:
    path = MANIFEST / "curriculum.json"
    if not path.is_file():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return {str(x.get("id")) for x in data.get("lessons") or [] if x.get("id")}


def check_pack_entry(pack: dict[str, Any], errors: list[str], warnings: list[str]) -> None:
    pid = pack.get("dbg_id") or "<unknown>"
    for key in REQUIRED_PACK_KEYS:
        if key not in pack:
            errors.append(f"{pid}: missing key `{key}`")
    if pack.get("difficulty") not in ALLOWED_DIFFICULTY:
        errors.append(f"{pid}: invalid difficulty `{pack.get('difficulty')}`")
    if pack.get("status") not in ALLOWED_STATUS:
        errors.append(f"{pid}: invalid status `{pack.get('status')}`")
    if pack.get("incident_honesty") not in ALLOWED_HONESTY:
        errors.append(f"{pid}: invalid incident_honesty `{pack.get('incident_honesty')}`")
    for d in pack.get("domains") or []:
        if d not in DOMAINS:
            errors.append(f"{pid}: unknown domain `{d}`")
    if not (pack.get("debug_targets") or []):
        warnings.append(f"{pid}: empty debug_targets")


def validate_pack_file(path: Path, errors: list[str], lesson_ids: set[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(IR_ROOT).as_posix()
    if "artifact_type: debugging" not in text:
        errors.append(f"{rel}: missing artifact_type: debugging")
    if "mode: debug" not in text and "Mode:** debug" not in text:
        errors.append(f"{rel}: should declare mode: debug")
    for pat in DBG_SECTION_PATTERNS:
        if not re.search(pat, text, re.M):
            errors.append(f"{rel}: missing section pattern /{pat}/")
    # Flag actionable offensive content; allow defensive "no exploit…" phrasing.
    if re.search(
        r"(?i)(?<!no\s)(?<!not\s)(?<!without\s)exploit\s+poc|step-?by-?step\s+attack|"
        r"fabricated\s+production\s+(war\s+)?story",
        text,
    ):
        errors.append(f"{rel}: contains disallowed exploit/fabricated-incident marker")
    fm = text.split("---", 2)
    if len(fm) >= 3:
        for lid in re.findall(r"(?:ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2}\.\d{2}", fm[1]):
            if lesson_ids and lid not in lesson_ids:
                errors.append(f"{rel}: lesson id `{lid}` not in curriculum.json")


def main() -> int:
    map_path = MANIFEST / "debugging-map.yaml"
    errors: list[str] = []
    warnings: list[str] = []
    if not map_path.is_file():
        print(f"validate-debugging: missing {map_path}", file=sys.stderr)
        return 1

    data = load_yaml(map_path)
    packs = data.get("packs") or []
    lesson_ids = load_curriculum_lesson_ids()
    if not packs:
        errors.append("debugging-map.yaml has no packs")

    seen: set[str] = set()
    for pack in packs:
        pid = str(pack.get("dbg_id"))
        if pid in seen:
            errors.append(f"duplicate dbg_id `{pid}`")
        seen.add(pid)
        check_pack_entry(pack, errors, warnings)
        rel = pack.get("path")
        if not rel:
            continue
        readme = (REPO_ROOT / rel) / "README.md"
        status = pack.get("status")
        if status == "implemented":
            if not readme.is_file():
                errors.append(f"{pid}: status implemented but missing {readme}")
            else:
                validate_pack_file(readme, errors, lesson_ids)
        elif readme.is_file():
            validate_pack_file(readme, errors, lesson_ids)

    domains = sorted({d for p in packs for d in (p.get("domains") or [])})
    if errors:
        print("validate-debugging: FAIL", file=sys.stderr)
        for e in errors:
            print(f"  ERROR: {e}", file=sys.stderr)
        for w in warnings:
            print(f"  WARN: {w}", file=sys.stderr)
        return 1

    print(
        "validate-debugging: OK "
        f"(packs_in_map={len(packs)} domains_represented={domains} "
        f"status={data.get('status')})"
    )
    for w in warnings:
        print(f"  WARN: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
