#!/usr/bin/env python3
"""Validate system-design-map.yaml and any generated system-design packs (Phase 0+)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST, REPO_ROOT, load_yaml  # noqa: E402

REQUIRED_PACK_KEYS = [
    "sd_id",
    "title",
    "status",
    "domains",
    "capability_clusters",
    "canonical_lessons",
    "related_labs",
    "prerequisites",
    "difficulty",
    "estimated_time",
    "primary_interview_targets",
    "path",
]

ALLOWED_DIFFICULTY = {"intermediate", "advanced"}
ALLOWED_STATUS = {
    "planned",
    "optional",
    "deferred",
    "implemented",
    "proposal",
}
DOMAINS = {"ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"}

SD_SECTION_PATTERNS = [
    r"(?i)^##\s+Problem",
    r"(?i)^##\s+Requirements",
    r"(?i)^##\s+Constraints",
    r"(?i)^##\s+Architecture",
    r"(?i)^##\s+Evaluation",
    r"(?i)^##\s+Failure\s+Modes",
    r"(?i)^##\s+Security",
    r"(?i)^##\s+Cost\s*/\s*Latency|^##\s+Cost",
    r"(?i)^##\s+Trade-?offs",
    r"(?i)^##\s+Interview\s+Discussion",
    r"(?i)^##\s+Canonical\s+Lessons",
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


def check_pack_entry(
    pack: dict[str, Any],
    errors: list[str],
    warnings: list[str],
    lesson_ids: set[str],
) -> None:
    sid = pack.get("sd_id") or "<unknown>"
    for key in REQUIRED_PACK_KEYS:
        if key not in pack:
            errors.append(f"{sid}: missing key `{key}`")
    diff = pack.get("difficulty")
    if diff and diff not in ALLOWED_DIFFICULTY:
        errors.append(f"{sid}: invalid difficulty `{diff}`")
    status = pack.get("status")
    if status and status not in ALLOWED_STATUS:
        errors.append(f"{sid}: invalid status `{status}`")
    for d in pack.get("domains") or []:
        if d not in DOMAINS:
            errors.append(f"{sid}: unknown domain `{d}`")
    cl = pack.get("canonical_lessons") or {}
    if isinstance(cl, dict):
        for bucket in ("primary", "supporting", "reference_only"):
            for lesson in cl.get(bucket) or []:
                lid = str(lesson)
                if not lesson_id_ok(lid):
                    errors.append(f"{sid}: bad lesson id `{lid}` in {bucket}")
                elif lesson_ids and lid not in lesson_ids:
                    errors.append(f"{sid}: lesson id `{lid}` not in curriculum.json ({bucket})")
        if not (cl.get("primary") or []):
            warnings.append(f"{sid}: no primary canonical lessons")
    else:
        errors.append(f"{sid}: canonical_lessons must be a mapping")
    if not (pack.get("capability_clusters") or []):
        warnings.append(f"{sid}: empty capability_clusters")
    if not (pack.get("primary_interview_targets") or []):
        warnings.append(f"{sid}: empty primary_interview_targets")


def validate_pack_file(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(IR_ROOT).as_posix()
    if "artifact_type: system-design" not in text:
        errors.append(f"{rel}: missing artifact_type: system-design")
    if "mode: design" not in text and "Mode:** design" not in text:
        errors.append(f"{rel}: should declare mode: design")
    for pat in SD_SECTION_PATTERNS:
        if not re.search(pat, text, re.M):
            errors.append(f"{rel}: missing section pattern /{pat}/")
    if re.search(r"(?i)fabricated\s+result|fake\s+benchmark", text):
        errors.append(f"{rel}: contains fabricated-result marker")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    map_path = MANIFEST / "system-design-map.yaml"
    if not map_path.is_file():
        print("FAILED: system-design-map.yaml missing")
        return 1
    data = load_yaml(map_path)
    if not isinstance(data, dict):
        print("FAILED: system-design-map.yaml is not a mapping")
        return 1
    if not data.get("curated"):
        warnings.append("system-design-map.yaml is not marked curated: true")

    packs: list[dict[str, Any]] = list(data.get("packs") or [])
    if not packs:
        errors.append("system-design-map.yaml has no packs")

    lesson_ids = load_curriculum_lesson_ids()
    seen: set[str] = set()
    domain_hits: set[str] = set()
    for pack in packs:
        sid = pack.get("sd_id")
        if not sid:
            errors.append("pack entry missing sd_id")
            continue
        if sid in seen:
            errors.append(f"duplicate sd_id: {sid}")
        seen.add(sid)
        check_pack_entry(pack, errors, warnings, lesson_ids)
        for d in pack.get("domains") or []:
            domain_hits.add(d)
        # Path existence is required only when status is implemented
        rel_path = pack.get("path")
        status = pack.get("status")
        if rel_path and status == "implemented":
            p = REPO_ROOT / rel_path
            if not p.exists():
                errors.append(f"{sid}: implemented but path missing on disk: {rel_path}")
            else:
                readme = p / "README.md" if p.is_dir() else p
                if readme.is_file():
                    validate_pack_file(readme, errors)
                else:
                    # allow single markdown file path
                    md_candidates = list(p.glob("*.md")) if p.is_dir() else []
                    if md_candidates:
                        validate_pack_file(md_candidates[0], errors)
                    else:
                        errors.append(f"{sid}: implemented path has no README.md / .md pack")

    for d in DOMAINS:
        if d not in domain_hits:
            warnings.append(f"domain `{d}` not represented in system-design pack domains")

    sd_root = IR_ROOT / "system-design"
    if sd_root.is_dir():
        for md in sd_root.rglob("*.md"):
            # Only validate packs that look like SD artifacts
            text = md.read_text(encoding="utf-8", errors="replace")
            if "artifact_type: system-design" in text:
                validate_pack_file(md, errors)

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print("FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"validate-system-design: OK (packs_in_map={len(packs)} "
        f"domains_represented={sorted(domain_hits)} "
        f"status_phase0={data.get('status')})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
