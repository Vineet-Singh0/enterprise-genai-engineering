#!/usr/bin/env python3
"""Validate lab-map.yaml and existing lab seeds (Phase 0+)."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST, REPO_ROOT, load_yaml  # noqa: E402

REQUIRED_LAB_KEYS = [
    "lab_id",
    "title",
    "status",
    "type",
    "domains",
    "capability_clusters",
    "canonical_lessons",
    "prerequisites",
    "difficulty",
    "estimated_time",
    "primary_interview_targets",
    "execution_modes",
]

ALLOWED_TYPES = {
    "build",
    "debug",
    "evaluate",
    "integrate",
    "design-and-build",
    "design",
}
ALLOWED_DIFFICULTY = {"beginner", "intermediate", "advanced"}
ALLOWED_STATUS = {
    "planned",
    "optional",
    "deferred",
    "seed-implemented",
    "implemented",
    "proposal",
    "proposal-optional",
}
DOMAINS = {"ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"}

LAB_README_PATTERNS = [
    r"(?i)goal|objective",
    r"(?i)canonical\s+lessons?",
    r"(?i)prerequisites?",
    r"(?i)difficulty",
    r"(?i)estimated\s+time",
    r"(?i)architecture|mental\s+model",
    r"(?i)how\s+to\s+run|implementation\s+steps|setup",
    r"(?i)expected\s+(behavior|output)|tests?",
    r"(?i)failure|debugging",
    r"(?i)trade[-\s]?offs?",
    r"(?i)interview\s+questions?",
]


def lesson_id_ok(lid: str) -> bool:
    return bool(re.match(r"^(ENG|AIF|LLM|RET|AGT|PROD|ENT)-\d{2}(\.\d{2}|\.README)?$", lid))


def check_lab_entry(lab: dict[str, Any], errors: list[str], warnings: list[str]) -> None:
    lid = lab.get("lab_id") or lab.get("id") or "<unknown>"
    for key in REQUIRED_LAB_KEYS:
        if key not in lab:
            # tolerate legacy proposal shape partially
            if key in {"lab_id"} and lab.get("id"):
                continue
            errors.append(f"{lid}: missing key `{key}`")
    lab_type = lab.get("type")
    if lab_type and lab_type not in ALLOWED_TYPES:
        errors.append(f"{lid}: invalid type `{lab_type}`")
    diff = lab.get("difficulty")
    if diff and diff not in ALLOWED_DIFFICULTY:
        errors.append(f"{lid}: invalid difficulty `{diff}`")
    status = lab.get("status")
    if status and status not in ALLOWED_STATUS:
        errors.append(f"{lid}: invalid status `{status}`")
    for d in lab.get("domains") or lab.get("candidate_domains") or []:
        if d not in DOMAINS:
            errors.append(f"{lid}: unknown domain `{d}`")
    cl = lab.get("canonical_lessons") or {}
    if isinstance(cl, dict):
        for bucket in ("primary", "supporting", "reference_only"):
            for lesson in cl.get(bucket) or []:
                if not lesson_id_ok(str(lesson)):
                    errors.append(f"{lid}: bad lesson id `{lesson}` in {bucket}")
        if not (cl.get("primary") or []):
            warnings.append(f"{lid}: no primary canonical lessons")
    seed = lab.get("seed_path")
    if seed:
        p = REPO_ROOT / seed
        if not p.exists():
            errors.append(f"{lid}: seed_path missing on disk: {seed}")


def validate_lab_readme(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(IR_ROOT).as_posix()
    for pat in LAB_README_PATTERNS:
        if not re.search(pat, text, re.M):
            errors.append(f"{rel}: lab README missing pattern /{pat}/")
    if "mode: apply" not in text and "Mode:** apply" not in text and "apply" not in text.lower():
        errors.append(f"{rel}: lab should declare apply mode / non-ownership")
    # fabricated metrics guard: soft warning style as error only for explicit fake markers
    if re.search(r"(?i)fabricated\s+result|fake\s+benchmark", text):
        errors.append(f"{rel}: contains fabricated-result marker")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    lab_map_path = MANIFEST / "lab-map.yaml"
    if not lab_map_path.is_file():
        print("FAILED: lab-map.yaml missing")
        return 1
    data = load_yaml(lab_map_path)
    if not isinstance(data, dict):
        print("FAILED: lab-map.yaml is not a mapping")
        return 1

    if data.get("version", 1) < 2:
        warnings.append("lab-map.yaml version < 2 (legacy proposal shape)")

    labs: list[dict[str, Any]] = []
    labs.extend(data.get("core_labs") or [])
    labs.extend(data.get("optional_labs") or [])
    labs.extend(data.get("deferred_labs") or [])

    seen: set[str] = set()
    domain_hits: set[str] = set()
    for lab in labs:
        lid = lab.get("lab_id") or lab.get("id")
        if not lid:
            errors.append("lab entry missing lab_id/id")
            continue
        if lid in seen:
            errors.append(f"duplicate lab_id: {lid}")
        seen.add(lid)
        check_lab_entry(lab, errors, warnings)
        for d in lab.get("domains") or lab.get("candidate_domains") or []:
            domain_hits.add(d)

    for d in DOMAINS:
        if d not in domain_hits:
            warnings.append(f"domain `{d}` not represented in lab portfolio domains lists")

    # Existing lab seeds on disk
    labs_root = IR_ROOT / "labs"
    if labs_root.is_dir():
        for readme in labs_root.rglob("README.md"):
            validate_lab_readme(readme, errors)
            # runnable labs should have python sources or requirements
            parent = readme.parent
            has_py = any(parent.rglob("*.py"))
            has_req = (parent / "requirements.txt").exists() or (parent / "pyproject.toml").exists()
            if has_py and not has_req:
                warnings.append(
                    f"{readme.relative_to(IR_ROOT).as_posix()}: python present but no requirements.txt/pyproject"
                )
            if has_py:
                # smoke: syntax-check via compile without executing
                for py in parent.rglob("*.py"):
                    if "__pycache__" in py.parts:
                        continue
                    try:
                        compile(py.read_text(encoding="utf-8"), str(py), "exec")
                    except SyntaxError as e:
                        errors.append(f"{py.relative_to(IR_ROOT).as_posix()}: syntax error: {e}")

    # docs immutability reminder (status only)
    # actual git check left to callers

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
        f"validate-labs: OK (labs_in_map={len(labs)} "
        f"domains_represented={sorted(domain_hits)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
