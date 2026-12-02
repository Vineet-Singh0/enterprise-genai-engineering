#!/usr/bin/env python3
"""Validate curriculum.json / concept-map.json / YAML maps for internal consistency."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import DOCS, DOMAIN_DIRS, MANIFEST, collect_markdown_files  # noqa: E402


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        raise SystemExit(f"ERROR: invalid JSON at {path}: {e}") from e


def check_yaml_exists(path: Path) -> list[str]:
    errs = []
    if not path.is_file():
        errs.append(f"missing {path}")
        return errs
    text = path.read_text(encoding="utf-8")
    if "version:" not in text:
        errs.append(f"{path.name}: missing version key")
    if len(text.strip()) < 20:
        errs.append(f"{path.name}: file too small")
    return errs


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    cur_path = MANIFEST / "curriculum.json"
    cmap_path = MANIFEST / "concept-map.json"
    if not cur_path.is_file():
        print("ERROR: curriculum.json missing — run build-manifest.py first", file=sys.stderr)
        return 1

    curriculum = load_json(cur_path)
    concept_map = load_json(cmap_path) if cmap_path.is_file() else {}

    lessons = curriculum.get("lessons") or []
    counts = curriculum.get("counts") or {}

    # Repo file count consistency (chapter+lesson md under domains, excluding nothing)
    repo_files = collect_markdown_files()
    # curriculum.json excludes domain overviews from lessons array
    domain_overviews = sum(1 for d, ch, _ in repo_files if ch is None)
    expected_in_manifest = len(repo_files) - domain_overviews
    if len(lessons) != expected_in_manifest:
        errors.append(
            f"lesson count mismatch: curriculum.json={len(lessons)} expected={expected_in_manifest} "
            f"(repo md={len(repo_files)}, domain_overviews={domain_overviews})"
        )

    # Paths exist
    for a in lessons:
        path = REPO_JOIN(a.get("path"))
        if not path.is_file():
            errors.append(f"missing path: {a.get('path')}")

    # Domain/chapter consistency
    domains = {d for _, d in DOMAIN_DIRS}
    for a in lessons:
        if a.get("domain") not in domains:
            errors.append(f"unknown domain: {a.get('domain')} in {a.get('path')}")
        if not a.get("is_readme") and not a.get("chapter"):
            errors.append(f"non-readme without chapter: {a.get('path')}")

    # IDs unique among non-null
    ids = [a.get("id") for a in lessons if a.get("id")]
    if len(ids) != len(set(ids)):
        errors.append("duplicate lesson ids detected")

    # Counts block present
    for key in ("markdown_files", "chapters", "lessons_non_readme", "total_words"):
        if key not in counts:
            errors.append(f"counts missing key: {key}")

    for name in ("lab-map.yaml", "cheatsheet-map.yaml", "interview-map.yaml"):
        errors.extend(check_yaml_exists(MANIFEST / name))

    # Concept map sanity
    concepts = concept_map.get("concepts") or []
    if not concepts:
        warnings.append("concept-map.json has zero concepts")
    amb = concept_map.get("ambiguous_ownership") or []
    print(f"concepts={len(concepts)} ambiguous_ownership_entries={len(amb)}")

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("validate-manifest: OK")
    print(
        f"  curriculum_content_rows={len(lessons)} "
        f"(354 lessons + 72 chapter READMEs expected when complete)"
    )
    print(f"  repo_domain_markdown={len(repo_files)}")
    print(f"  chapters={counts.get('chapters')}")
    return 0


def REPO_JOIN(rel: str | None) -> Path:
    from curriculum_lib import REPO_ROOT

    return REPO_ROOT / (rel or "")


if __name__ == "__main__":
    raise SystemExit(main())
