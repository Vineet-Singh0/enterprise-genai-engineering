#!/usr/bin/env python3
"""Shared mechanical curriculum scanning helpers (stdlib only)."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCS = REPO_ROOT / "docs"
IR_ROOT = REPO_ROOT / "interview-readiness"
MANIFEST = IR_ROOT / "manifest"

DOMAIN_DIRS = [
    ("01-ENG", "ENG"),
    ("02-AIF", "AIF"),
    ("03-LLM", "LLM"),
    ("04-RET", "RET"),
    ("05-AGT", "AGT"),
    ("06-PROD", "PROD"),
    ("07-ENT", "ENT"),
]

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^```([^\n`]*)\n([\s\S]*?)^```\s*$", re.M)
LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")
NUMBERED_RE = re.compile(r"^\s*\d+[\.\)]\s+\S")
BULLET_RE = re.compile(r"^\s*[-*]\s+\S")
OWNS_LINE_RE = re.compile(
    r"\b([A-Z]{2,4}(?:-\d{2})?|PROD|ENT|ENG|AIF|LLM|RET|AGT)\b[^.]*?\bowns\b\s+(.+?)(?:\.|$)",
    re.I,
)
CHAPTER_CODE_RE = re.compile(r"^([A-Z]{2,4})-(\d{2})\b")

INTERVIEW_HEADING_PATTERNS = [
    (r"interview\s+questions?", "Interview Questions"),
    (r"interview\s+preparation", "Interview Preparation"),
    (r"interview\s+prep\b", "Interview Prep"),
    (r"knowledge\s+check", "Knowledge Check"),
    (r"^questions$", "Questions"),
]

SECTION_PATTERNS = {
    "failure_modes": [r"failure\s+modes?", r"common\s+mistakes?"],
    "tradeoffs": [r"trade[-\s]?offs?"],
    "production": [r"\bproduction\b"],
    "exercise": [r"practical\s+exercises?", r"\blabs?\b", r"hands[-\s]?on"],
    "learning_objectives": [r"learning\s+objectives?", r"learning\s+outcomes?", r"by the end"],
    "prerequisites": [r"prerequisites?", r"required\s+knowledge"],
    "owns": [r"\bowns\b", r"chapter\s+owns", r"this\s+chapter\s+owns", r"does\s+not\s+own", r"out\s+of\s+scope", r"chapter\s+boundaries", r"scope\s+and\s+boundaries"],
}

TOOL_CHECKLIST = [
    "RAGAS", "DeepEval", "Promptfoo", "LangSmith", "Langfuse", "OpenTelemetry",
    "FAISS", "Qdrant", "Pinecone", "Weaviate", "Milvus", "pgvector",
    "vLLM", "TGI", "Triton", "Bedrock", "Azure OpenAI", "Vertex AI", "Vertex",
    "LangGraph", "LlamaIndex", "Celery", "LangChain", "Docker", "Kubernetes",
]


@dataclass
class LessonRecord:
    id: str | None
    domain: str
    chapter: str | None
    chapter_title: str | None
    lesson_title: str
    path: str
    is_readme: bool
    is_domain_overview: bool
    word_count: int
    headings: list[str]
    learning_objectives: list[str] | None
    prerequisites: list[str] | None
    owns: list[str] | None
    does_not_own: list[str] | None
    references: list[str]
    referenced_by: list[str]
    code_examples: int
    python_examples: int
    mermaid_examples: int
    interview_question_count: int
    interview_heading_variants: list[str]
    has_expected_answers: bool | None
    has_failure_modes: bool
    has_tradeoffs: bool
    has_production_considerations: bool
    has_exercise: bool
    practical_tags: list[str]
    ownership_confidence: str
    ownership_notes: list[str] = field(default_factory=list)


def is_readme(name: str) -> bool:
    return name.lower() == "readme.md"


def chapter_code_from_folder(folder: str) -> str | None:
    m = CHAPTER_CODE_RE.match(folder)
    if not m:
        return None
    return f"{m.group(1)}-{m.group(2)}"


def lesson_id(chapter_code: str | None, file_name: str, is_rm: bool) -> str | None:
    if not chapter_code:
        return None
    if is_rm:
        return f"{chapter_code}.README"
    m = re.match(r"^(\d+)", file_name)
    if not m:
        return None
    return f"{chapter_code}.{int(m.group(1)):02d}"


def word_count(text: str) -> int:
    cleaned = FENCE_RE.sub("", text)
    cleaned = re.sub(r"[#>*`\[\]\(\)!|]", " ", cleaned)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-']*", cleaned))


def extract_headings(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    in_fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            out.append((len(m.group(1)), m.group(2).strip()))
    return out


def extract_h1(text: str) -> str:
    for depth, title in extract_headings(text):
        if depth == 1:
            return title
    return "(untitled)"


def fences(text: str) -> list[tuple[str, str]]:
    out = []
    for m in FENCE_RE.finditer(text):
        info = (m.group(1) or "").strip()
        lang = info.split()[0].lower() if info else ""
        lang = re.split(r"[{\s]", lang, maxsplit=1)[0]
        out.append((lang, m.group(2) or ""))
    return out


def heading_match(title: str, patterns: list[str]) -> bool:
    return any(re.search(p, title, re.I) for p in patterns)


def section_body(text: str, patterns: list[str]) -> str | None:
    lines = text.splitlines()
    headings: list[tuple[int, int, str]] = []
    in_fence = False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            headings.append((i, len(m.group(1)), m.group(2).strip()))
    for i, depth, title in headings:
        if heading_match(title, patterns):
            end = len(lines)
            for j, d, _ in headings:
                if j > i and d <= depth:
                    end = j
                    break
            return "\n".join(lines[i + 1 : end])
    return None


def bullets_from(body: str | None, limit: int = 40) -> list[str] | None:
    if body is None:
        return None
    items = []
    for line in body.splitlines():
        if BULLET_RE.match(line) or NUMBERED_RE.match(line):
            item = re.sub(r"^\s*([-*]|\d+[\.\)])\s+", "", line).strip()
            item = re.sub(r"\*\*(.+?)\*\*", r"\1", item)
            if item:
                items.append(item)
        if len(items) >= limit:
            break
    return items


def extract_owns_does_not(text: str) -> tuple[list[str] | None, list[str] | None, str, list[str]]:
    notes: list[str] = []
    owns_body = section_body(
        text,
        [r"owns\b", r"this\s+chapter\s+owns", r"chapter\s+owns", r"scope\s+and\s+boundaries", r"chapter\s+boundaries"],
    )
    does_not_body = section_body(text, [r"does\s+not\s+own", r"out\s+of\s+scope", r"not\s+in\s+scope"])

    owns = bullets_from(owns_body) if owns_body else None
    does_not = bullets_from(does_not_body) if does_not_body else None

    # Line-level "X owns Y" statements (common in AGT/PROD/RET READMEs)
    line_owns: list[str] = []
    for m in OWNS_LINE_RE.finditer(text):
        stmt = f"{m.group(1)} owns {m.group(2).strip()}"
        if len(stmt) < 220:
            line_owns.append(stmt)
    if line_owns:
        notes.append(f"extracted {len(line_owns)} explicit 'owns' statements")
        if owns is None:
            owns = line_owns[:40]
        else:
            owns = owns + [s for s in line_owns if s not in owns][:40]

    confidence = "high" if (owns or does_not) and (owns_body or does_not_body or line_owns) else (
        "medium" if line_owns else "low"
    )
    if confidence == "low":
        notes.append("no explicit owns/does-not-own section found; ownership inferred only from chapter identity")
    return owns, does_not, confidence, notes


def count_interview_questions(text: str) -> tuple[int, list[str], bool | None]:
    variants = []
    headings = extract_headings(text)
    for _, title in headings:
        for pat, label in INTERVIEW_HEADING_PATTERNS:
            if re.search(pat, title, re.I):
                if label not in variants:
                    variants.append(label)
    if not variants:
        return 0, [], None

    lines = text.splitlines()
    heading_lines: list[tuple[int, int, str]] = []
    in_fence = False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            heading_lines.append((i, len(m.group(1)), m.group(2).strip()))

    total = 0
    for start, depth, title in heading_lines:
        if not any(re.search(p, title, re.I) for p, _ in INTERVIEW_HEADING_PATTERNS):
            continue
        end = len(lines)
        for ln, d, _ in heading_lines:
            if ln > start and d <= depth:
                end = ln
                break
        for i in range(start + 1, end):
            if NUMBERED_RE.match(lines[i]):
                total += 1

    # Expected answers heuristic: "Expected answer" nearby interview sections
    has_answers = bool(re.search(r"expected\s+answer", text, re.I)) if total else None
    return total, variants, has_answers


def practical_tags(text: str, headings: list[tuple[int, str]], code_n: int, py_n: int) -> list[str]:
    tags: list[str] = []
    blob = " ".join(h for _, h in headings) + "\n" + text[:8000]
    checks = [
        ("conceptual", [r"fundamentals?", r"overview", r"mental\s+model", r"definition"]),
        ("implementation", [r"implement", r"build", r"code", r"pipeline"]),
        ("debugging", [r"diagnos", r"debug", r"troubleshoot", r"failure\s+modes?"]),
        ("evaluation", [r"evaluat", r"metric", r"benchmark", r"experiment"]),
        ("architecture", [r"architecture", r"design\s+review", r"system\s+design"]),
        ("production", [r"production", r"deploy", r"operat", r"observab", r"slo", r"incident"]),
        ("trade-off", [r"trade[-\s]?off"]),
        ("system-design", [r"system\s+design", r"end[-\s]?to[-\s]?end", r"architecture\s+review"]),
    ]
    for tag, pats in checks:
        if any(re.search(p, blob, re.I) for p in pats):
            tags.append(tag)
    if code_n >= 3 or py_n >= 1:
        if "hands-on candidate" not in tags:
            tags.append("hands-on candidate")
    if not tags:
        tags.append("conceptual")
    return tags


def collect_markdown_files() -> list[tuple[str, str | None, Path]]:
    """(domain, chapter_folder_or_None, path)"""
    files: list[tuple[str, str | None, Path]] = []
    for folder, domain in DOMAIN_DIRS:
        base = DOCS / folder
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(base)
            if len(rel.parts) == 1:
                files.append((domain, None, path))
            else:
                files.append((domain, rel.parts[0], path))
    return files


def scan_all() -> dict[str, Any]:
    files = collect_markdown_files()
    chapter_titles: dict[str, str] = {}
    lessons: list[LessonRecord] = []
    path_to_id: dict[str, str] = {}

    # Pass 1: chapter README titles
    for domain, chapter_folder, path in files:
        if chapter_folder and is_readme(path.name):
            code = chapter_code_from_folder(chapter_folder)
            if code:
                chapter_titles[code] = extract_h1(path.read_text(encoding="utf-8", errors="replace"))

    # Pass 2: lessons
    for domain, chapter_folder, path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(REPO_ROOT).as_posix()
        rm = is_readme(path.name)
        domain_overview = chapter_folder is None
        code = chapter_code_from_folder(chapter_folder) if chapter_folder else None
        lid = lesson_id(code, path.name, rm) if not domain_overview else f"{domain}.OVERVIEW"
        headings = extract_headings(text)
        heading_titles = [h for _, h in headings]
        fs = fences(text)
        code_n = len(fs)
        py_n = sum(1 for lang, _ in fs if lang in {"python", "py"})
        mermaid_n = sum(1 for lang, _ in fs if lang.startswith("mermaid"))
        iq_count, iq_variants, has_answers = count_interview_questions(text)
        owns, does_not, conf, notes = extract_owns_does_not(text)
        # For non-readme lessons, ownership usually lives on chapter README — leave null unless local
        if not rm and not domain_overview and conf == "low":
            owns, does_not = None, None
            conf = "inherited"
            notes = ["ownership expected on chapter README; lesson-level explicit ownership not found"]

        lo = bullets_from(section_body(text, SECTION_PATTERNS["learning_objectives"]))
        prereq = bullets_from(section_body(text, SECTION_PATTERNS["prerequisites"]))

        refs = []
        for m in LINK_RE.finditer(text):
            href = m.group(2).split()[0].strip("<>\"'")
            if href.startswith(("http", "mailto", "#")):
                continue
            refs.append(href)

        rec = LessonRecord(
            id=lid,
            domain=domain,
            chapter=code,
            chapter_title=chapter_titles.get(code) if code else None,
            lesson_title=extract_h1(text),
            path=rel,
            is_readme=rm and not domain_overview,
            is_domain_overview=domain_overview,
            word_count=word_count(text),
            headings=heading_titles,
            learning_objectives=lo,
            prerequisites=prereq,
            owns=owns,
            does_not_own=does_not,
            references=refs[:100],
            referenced_by=[],
            code_examples=code_n,
            python_examples=py_n,
            mermaid_examples=mermaid_n,
            interview_question_count=iq_count,
            interview_heading_variants=iq_variants,
            has_expected_answers=has_answers,
            has_failure_modes=any(heading_match(h, SECTION_PATTERNS["failure_modes"]) for h in heading_titles),
            has_tradeoffs=any(heading_match(h, SECTION_PATTERNS["tradeoffs"]) for h in heading_titles),
            has_production_considerations=any(heading_match(h, SECTION_PATTERNS["production"]) for h in heading_titles),
            has_exercise=any(heading_match(h, SECTION_PATTERNS["exercise"]) for h in heading_titles),
            practical_tags=practical_tags(text, headings, code_n, py_n),
            ownership_confidence=conf,
            ownership_notes=notes,
        )
        lessons.append(rec)
        if lid:
            path_to_id[rel] = lid

    # referenced_by: reverse map of relative links that resolve to known paths
    by_path = {a.path: a for a in lessons}
    for a in lessons:
        for href in a.references:
            path_part = href.split("#", 1)[0].strip()
            if not path_part:
                continue
            try:
                target = (REPO_ROOT / a.path).parent.joinpath(path_part).resolve()
                target_rel = target.relative_to(REPO_ROOT).as_posix()
            except Exception:
                continue
            if target_rel in by_path and a.id:
                other = by_path[target_rel]
                if a.id not in other.referenced_by:
                    other.referenced_by.append(a.id)

    return {
        "repo_root": str(REPO_ROOT),
        "generated_by": "interview-readiness/scripts",
        "domains": [d for _, d in DOMAIN_DIRS],
        "lessons": [asdict(x) for x in lessons],
        "counts": summarize_counts(lessons),
    }


def summarize_counts(lessons: list[LessonRecord]) -> dict[str, Any]:
    chapters = sorted({a.chapter for a in lessons if a.chapter})
    non_readme = [a for a in lessons if not a.is_readme and not a.is_domain_overview]
    readmes = [a for a in lessons if a.is_readme]
    domain_overviews = [a for a in lessons if a.is_domain_overview]
    return {
        "markdown_files": len(lessons),
        "chapters": len(chapters),
        "lessons_non_readme": len(non_readme),
        "chapter_readmes": len(readmes),
        "domain_overviews": len(domain_overviews),
        "total_words": sum(a.word_count for a in lessons),
        "code_examples": sum(a.code_examples for a in lessons),
        "python_examples": sum(a.python_examples for a in lessons),
        "mermaid_examples": sum(a.mermaid_examples for a in lessons),
        "lessons_with_interview_heading": sum(
            1 for a in non_readme if a.interview_heading_variants
        ),
        "interview_questions_total": sum(a.interview_question_count for a in lessons),
    }


def find_tools(text: str) -> list[str]:
    found = []
    for tool in TOOL_CHECKLIST:
        if " " in tool:
            if re.search(re.escape(tool), text, re.I):
                found.append(tool)
        else:
            if re.search(rf"(?<![A-Za-z0-9]){re.escape(tool)}(?![A-Za-z0-9])", text, re.I):
                found.append(tool)
    return found


def scan_tools() -> list[dict[str, Any]]:
    # aggregate mentions across docs
    hits: dict[str, list[str]] = defaultdict(list)
    for path in DOCS.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(REPO_ROOT).as_posix()
        for tool in find_tools(text):
            if rel not in hits[tool] and len(hits[tool]) < 8:
                hits[tool].append(rel)
    rows = []
    for tool in TOOL_CHECKLIST:
        # Vertex AI subsumes Vertex for reporting
        if tool == "Vertex":
            continue
        locs = hits.get(tool, [])
        if tool == "Vertex AI" and not locs:
            locs = hits.get("Vertex", [])
        rows.append({
            "tool": tool,
            "found": bool(locs),
            "locations": locs,
            "concept": None,  # unknown without fabricating
        })
    return rows


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_yaml(path: Path) -> Any:
    """Load YAML via PyYAML when available; otherwise raise with install hint."""
    try:
        import yaml  # type: ignore
    except ImportError as e:  # pragma: no cover
        raise ImportError(
            "PyYAML is required to load lab-map.yaml. "
            "Run: uv run --python 3.12 --with pyyaml python ..."
        ) from e
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump_yaml(data: Any, indent: int = 0) -> str:
    """Minimal deterministic YAML dumper for dict/list/str/num/bool/None."""

    def dump(obj: Any, level: int) -> str:
        pad = "  " * level
        if obj is None:
            return "null"
        if isinstance(obj, bool):
            return "true" if obj else "false"
        if isinstance(obj, (int, float)):
            return str(obj)
        if isinstance(obj, str):
            if obj == "" or any(c in obj for c in ":#{}[]&*!|>%@`'\"\n") or obj.strip() != obj:
                escaped = obj.replace("\\", "\\\\").replace('"', '\\"')
                return f'"{escaped}"'
            return obj
        if isinstance(obj, list):
            if not obj:
                return "[]"
            lines: list[str] = []
            for item in obj:
                if isinstance(item, dict):
                    keys = list(item.items())
                    if not keys:
                        lines.append(f"{pad}- {{}}")
                        continue
                    first_k, first_v = keys[0]
                    if isinstance(first_v, (dict, list)) and first_v:
                        lines.append(f"{pad}- {first_k}:")
                        nested = dump(first_v, level + 2)
                        lines.extend(nested.splitlines())
                    else:
                        lines.append(f"{pad}- {first_k}: {dump(first_v, 0)}")
                    for k, v in keys[1:]:
                        key = str(k)
                        if isinstance(v, (dict, list)) and v:
                            lines.append(f"{pad}  {key}:")
                            lines.extend(dump(v, level + 2).splitlines())
                        else:
                            lines.append(f"{pad}  {key}: {dump(v, 0)}")
                elif isinstance(item, list):
                    lines.append(f"{pad}-")
                    lines.extend(dump(item, level + 1).splitlines())
                else:
                    lines.append(f"{pad}- {dump(item, 0)}")
            return "\n".join(lines)
        if isinstance(obj, dict):
            if not obj:
                return "{}"
            lines = []
            for k, v in obj.items():
                key = str(k)
                if isinstance(v, (dict, list)) and v:
                    lines.append(f"{pad}{key}:")
                    lines.append(dump(v, level + 1))
                else:
                    lines.append(f"{pad}{key}: {dump(v, 0)}")
            return "\n".join(lines)
        return dump(str(obj), level)

    return dump(data, indent) + "\n"
