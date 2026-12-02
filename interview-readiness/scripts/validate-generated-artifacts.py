#!/usr/bin/env python3
"""
Validate future generated labs/cheatsheets/interview artifacts against templates.

Phase 0: passes when no real artifacts exist; validates fixtures if present.
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import IR_ROOT, MANIFEST  # noqa: E402

LAB_REQUIRED = [
    r"(?i)^#\s+",
    r"(?i)goal",
    r"(?i)concepts?\s+applied",
    r"(?i)canonical\s+lessons?",
    r"(?i)prerequisites?",
    r"(?i)difficulty",
    r"(?i)estimated\s+time",
    r"(?i)implementation\s+steps|step[-\s]?by[-\s]?step",
    r"(?i)how\s+to\s+run",
    r"(?i)expected\s+(output|behavior)",
    r"(?i)what\s+can\s+go\s+wrong|debugging|failure\s+modes?",
    r"(?i)trade[-\s]?offs?",
    r"(?i)interview\s+questions?",
]

CHEATSHEET_REQUIRED = [
    r"(?i)chapter",
    r"(?i)core\s+definitions?",
    r"(?i)mental\s+model",
    r"(?i)trade[-\s]?offs?",
    r"(?i)failure\s+modes?",
    r"(?i)interview\s+(questions?|traps?)",
    r"(?i)canonical\s+lessons?",
]

INTERVIEW_Q_REQUIRED = [
    r"(?i)question",
    r"(?i)expected\s+answer",
    r"(?i)what\s+the\s+interviewer\s+is\s+testing",
    r"(?i)common\s+weak\s+answer",
    r"(?i)canonical\s+lesson",
    r"(?i)difficulty",
]

SYSTEM_DESIGN_REQUIRED = [
    r"(?i)problem",
    r"(?i)requirements?",
    r"(?i)constraints?",
    r"(?i)architecture",
    r"(?i)failure\s+modes?",
    r"(?i)trade[-\s]?offs?",
    r"(?i)canonical\s+lessons?",
]


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-']*", text))


def check_required(text: str, patterns: list[str], label: str, rel: str, errors: list[str]) -> None:
    for pat in patterns:
        if not re.search(pat, text, re.M):
            errors.append(f"{rel}: {label} missing pattern /{pat}/")


def validate_python_fences(text: str, rel: str, errors: list[str]) -> None:
    for m in re.finditer(r"^```(?:python|py)\n([\s\S]*?)^```", text, re.M):
        code = m.group(1)
        try:
            ast.parse(code)
        except SyntaxError as e:
            errors.append(f"{rel}: python fence syntax error: {e}")


def main() -> int:
    errors: list[str] = []
    checked = 0

    # Real content roots (may not exist yet)
    pairs = [
        (IR_ROOT / "labs", LAB_REQUIRED, "lab"),
        (IR_ROOT / "cheatsheets", CHEATSHEET_REQUIRED, "cheatsheet"),
        (IR_ROOT / "interview", INTERVIEW_Q_REQUIRED, "interview"),
    ]

    for root, patterns, kind in pairs:
        if not root.is_dir():
            continue
        for path in root.rglob("*.md"):
            if path.name.lower() == "readme.md" and kind != "lab":
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            rel = path.relative_to(IR_ROOT).as_posix()
            checked += 1
            if kind == "cheatsheet":
                check_required(text, patterns, kind, rel, errors)
                wc = word_count(text)
                if wc > 750:
                    errors.append(f"{rel}: cheatsheet word_count={wc} exceeds soft limit 750 (~400–700 target)")
            elif kind == "lab":
                # Lab README is the contract; skip nested non-README md if any
                if path.name.lower() != "readme.md":
                    continue
                check_required(text, patterns, kind, rel, errors)
                validate_python_fences(text, rel, errors)
                if not re.search(r"(?i)dependencies|requirements\.txt|pyproject", text):
                    errors.append(f"{rel}: missing dependency declaration hint")
            elif kind == "interview":
                if "/system-design/" in f"/{rel}/":
                    check_required(text, SYSTEM_DESIGN_REQUIRED, "system-design", rel, errors)
                else:
                    check_required(text, patterns, kind, rel, errors)
                # require multiple expected answers for a set
                if len(re.findall(r"(?i)expected\s+answer", text)) < 5:
                    errors.append(f"{rel}: interview set should include >=5 Expected Answer sections")

    # Fixtures optional
    fixtures = IR_ROOT / "tests" / "fixtures"
    if fixtures.is_dir():
        for path in fixtures.rglob("*.md"):
            text = path.read_text(encoding="utf-8", errors="replace")
            if "FIXTURE ONLY" not in text and "fixture only" not in text.lower():
                errors.append(f"{path.relative_to(IR_ROOT).as_posix()}: fixture missing 'FIXTURE ONLY' marker")
            checked += 1

    if not (MANIFEST / "curriculum.json").is_file():
        errors.append("curriculum.json missing — run build-manifest.py first")

    if checked == 0:
        print("validate-generated-artifacts: no artifacts yet (OK for Phase 0)")
        return 0 if not errors else 1

    if errors:
        print("FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"validate-generated-artifacts: OK ({checked} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
