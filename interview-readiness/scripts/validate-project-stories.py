#!/usr/bin/env python3
"""Validate project-story-map.yaml and any generated project-story packs."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST, REPO_ROOT, load_yaml  # noqa: E402

REQUIRED_PACK_KEYS = [
    "ps_id",
    "title",
    "status",
    "source_lab",
    "related_system_design",
    "domains",
    "honesty_ceiling",
    "difficulty",
    "estimated_time",
    "narrative_targets",
    "path",
]

ALLOWED_DIFFICULTY = {"intermediate", "advanced"}
ALLOWED_STATUS = {"planned", "optional", "deferred", "implemented", "proposal"}
ALLOWED_CEILING = {"lab-scale", "design-only", "production-shaped"}
DOMAINS = {"ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"}

PS_SECTION_PATTERNS = [
    r"(?i)^##\s+Pitch",
    r"(?i)^##\s+Situation",
    r"(?i)^##\s+Scope",
    r"(?i)^##\s+Approach",
    r"(?i)^##\s+Decisions",
    r"(?i)^##\s+What\s+Broke",
    r"(?i)^##\s+Evidence",
    r"(?i)^##\s+Production\s+Hardening",
    r"(?i)^##\s+Interview\s+Follow-?ups",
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


def load_lab_ids() -> set[str]:
    lab_map = MANIFEST / "lab-map.yaml"
    if not lab_map.is_file():
        return set()
    data = load_yaml(lab_map)
    ids: set[str] = set()
    for key in ("labs", "portfolio", "entries"):
        for lab in data.get(key) or []:
            if isinstance(lab, dict) and lab.get("lab_id"):
                ids.add(str(lab["lab_id"]))
    # lab-map uses top-level lists under multiple keys — also scan any list of dicts with lab_id
    for v in data.values():
        if isinstance(v, list):
            for item in v:
                if isinstance(item, dict) and item.get("lab_id"):
                    ids.add(str(item["lab_id"]))
    return ids


def check_pack_entry(
    pack: dict[str, Any],
    errors: list[str],
    warnings: list[str],
    lab_ids: set[str],
) -> None:
    pid = pack.get("ps_id") or "<unknown>"
    for key in REQUIRED_PACK_KEYS:
        if key not in pack:
            errors.append(f"{pid}: missing key `{key}`")
    if pack.get("difficulty") not in ALLOWED_DIFFICULTY:
        errors.append(f"{pid}: invalid difficulty `{pack.get('difficulty')}`")
    if pack.get("status") not in ALLOWED_STATUS:
        errors.append(f"{pid}: invalid status `{pack.get('status')}`")
    if pack.get("honesty_ceiling") not in ALLOWED_CEILING:
        errors.append(f"{pid}: invalid honesty_ceiling `{pack.get('honesty_ceiling')}`")
    for d in pack.get("domains") or []:
        if d not in DOMAINS:
            errors.append(f"{pid}: unknown domain `{d}`")
    lab = pack.get("source_lab")
    if lab and lab_ids and lab not in lab_ids:
        errors.append(f"{pid}: source_lab `{lab}` not in lab-map.yaml")
    if not (pack.get("narrative_targets") or []):
        warnings.append(f"{pid}: empty narrative_targets")


def validate_pack_file(path: Path, errors: list[str], lesson_ids: set[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(IR_ROOT).as_posix()
    if "artifact_type: project-story" not in text:
        errors.append(f"{rel}: missing artifact_type: project-story")
    if "mode: narrate" not in text and "Mode:** narrate" not in text:
        errors.append(f"{rel}: should declare mode: narrate")
    for pat in PS_SECTION_PATTERNS:
        if not re.search(pat, text, re.M):
            errors.append(f"{rel}: missing section pattern /{pat}/")
    if re.search(r"(?i)fabricated\s+(prod|production)|fake\s+(a/?b|benchmark|metric)", text):
        errors.append(f"{rel}: contains fabricated-metric marker")
    # lesson ids in frontmatter primary list if present
    fm = text.split("---", 2)
    if len(fm) >= 3:
        for lid in re.findall(r"(ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2}(?:\.\d{2}|\.README)?", fm[1]):
            pass  # shape already constrained by regex
        for m in re.finditer(
            r"(ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2}(?:\.\d{2}|\.README)?", fm[1]
        ):
            lid = m.group(0)
            if lesson_ids and lid not in lesson_ids and not lid.endswith(".README"):
                # README-style ids may be chapter proxies; warn via missing only for dotted lessons
                if re.search(r"\.\d{2}$", lid) and lid not in lesson_ids:
                    errors.append(f"{rel}: lesson id `{lid}` not in curriculum.json")


def main() -> int:
    map_path = MANIFEST / "project-story-map.yaml"
    errors: list[str] = []
    warnings: list[str] = []
    if not map_path.is_file():
        print(f"validate-project-stories: missing {map_path}", file=sys.stderr)
        return 1

    data = load_yaml(map_path)
    packs = data.get("packs") or []
    lesson_ids = load_curriculum_lesson_ids()
    lab_ids = load_lab_ids()

    if not packs:
        errors.append("project-story-map.yaml has no packs")

    seen: set[str] = set()
    for pack in packs:
        pid = str(pack.get("ps_id"))
        if pid in seen:
            errors.append(f"duplicate ps_id `{pid}`")
        seen.add(pid)
        check_pack_entry(pack, errors, warnings, lab_ids)
        rel = pack.get("path")
        if not rel:
            continue
        pack_dir = REPO_ROOT / rel
        readme = pack_dir / "README.md"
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
        print("validate-project-stories: FAIL", file=sys.stderr)
        for e in errors:
            print(f"  ERROR: {e}", file=sys.stderr)
        for w in warnings:
            print(f"  WARN: {w}", file=sys.stderr)
        return 1

    print(
        "validate-project-stories: OK "
        f"(packs_in_map={len(packs)} domains_represented={domains} "
        f"status={data.get('status')})"
    )
    for w in warnings:
        print(f"  WARN: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
