#!/usr/bin/env python3
"""Scan docs/ and print a deterministic curriculum snapshot (stdout + optional JSON)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import DOCS, REPO_ROOT, scan_all, scan_tools  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        help="Optional path to write full scan JSON",
    )
    args = parser.parse_args()

    if not DOCS.is_dir():
        print(f"ERROR: docs/ not found at {DOCS}", file=sys.stderr)
        return 1

    data = scan_all()
    data["tools"] = scan_tools()
    counts = data["counts"]

    print("Curriculum scan")
    print(f"  repo: {REPO_ROOT}")
    print(f"  markdown_files: {counts['markdown_files']}")
    print(f"  chapters: {counts['chapters']}")
    print(f"  lessons_non_readme: {counts['lessons_non_readme']}")
    print(f"  chapter_readmes: {counts['chapter_readmes']}")
    print(f"  domain_overviews: {counts['domain_overviews']}")
    print(f"  total_words: {counts['total_words']:,}")
    print(f"  code_examples: {counts['code_examples']}")
    print(f"  python_examples: {counts['python_examples']}")
    print(f"  mermaid_examples: {counts['mermaid_examples']}")
    print(f"  lessons_with_interview_heading: {counts['lessons_with_interview_heading']}")
    print(f"  interview_questions_total: {counts['interview_questions_total']}")

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  wrote: {args.out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
