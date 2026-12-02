#!/usr/bin/env python3
"""Build interview-readiness manifests from the live docs/ tree."""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curriculum_lib import (  # noqa: E402
    DOMAIN_DIRS,
    MANIFEST,
    dump_yaml,
    scan_all,
    scan_tools,
    write_json,
)

# Proposed labs (evaluation only — not generated content)
PROPOSED_CORE_LABS = [
    {
        "id": "LAB-01",
        "name": "End-to-End RAG",
        "status": "proposal",
        "candidate_domains": ["LLM", "RET", "PROD"],
        "preferred_chapters": ["LLM-06", "RET-06", "RET-08", "RET-10", "RET-12", "PROD-03", "PROD-05"],
    },
    {
        "id": "LAB-02",
        "name": "Retrieval Evaluation",
        "status": "proposal",
        "candidate_domains": ["RET"],
        "preferred_chapters": ["RET-10", "RET-11", "RET-05", "RET-06"],
    },
    {
        "id": "LAB-03",
        "name": "Agent Loop From Scratch",
        "status": "proposal",
        "candidate_domains": ["AGT", "LLM"],
        "preferred_chapters": ["AGT-01", "AGT-02", "AGT-03", "LLM-05"],
    },
    {
        "id": "LAB-04",
        "name": "MCP Server + Client",
        "status": "proposal",
        "candidate_domains": ["AGT"],
        "preferred_chapters": ["AGT-08", "AGT-03"],
    },
    {
        "id": "LAB-05",
        "name": "Stateful Agent + Human Approval",
        "status": "proposal",
        "candidate_domains": ["AGT"],
        "preferred_chapters": ["AGT-04", "AGT-06", "AGT-07"],
    },
    {
        "id": "LAB-06",
        "name": "Agent Evaluation Harness",
        "status": "proposal",
        "candidate_domains": ["AGT", "PROD"],
        "preferred_chapters": ["AGT-10", "AGT-11", "PROD-11"],
    },
    {
        "id": "LAB-07",
        "name": "Production LLM Service",
        "status": "proposal",
        "candidate_domains": ["LLM", "PROD"],
        "preferred_chapters": ["PROD-02", "PROD-03", "PROD-04", "PROD-05", "PROD-06", "LLM-05"],
    },
    {
        "id": "LAB-08",
        "name": "LLM-as-Judge Calibration",
        "status": "proposal",
        "candidate_domains": ["LLM", "AGT"],
        "preferred_chapters": ["LLM-08", "AGT-10"],
    },
]

PROPOSED_OPTIONAL_LABS = [
    {
        "id": "LAB-09",
        "name": "Prompt Injection / Guardrails Test Suite",
        "status": "proposal-optional",
        "candidate_domains": ["PROD", "AGT", "LLM"],
        "preferred_chapters": ["PROD-09", "AGT-11", "LLM-07"],
    },
    {
        "id": "LAB-10",
        "name": "LoRA Fine-Tuning",
        "status": "proposal-optional",
        "candidate_domains": ["LLM", "AIF"],
        "preferred_chapters": ["LLM-09", "AIF-04"],
    },
    {
        "id": "LAB-11",
        "name": "Docker + Kubernetes + CI Evaluation Gate",
        "status": "proposal-optional",
        "candidate_domains": ["PROD", "ENG"],
        "preferred_chapters": ["PROD-02", "PROD-04", "PROD-11", "ENG-09"],
    },
]


def lesson_rows(scan: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for a in scan["lessons"]:
        if a.get("is_domain_overview"):
            continue
        rows.append(
            {
                "id": a.get("id"),
                "domain": a.get("domain"),
                "chapter": a.get("chapter"),
                "chapter_title": a.get("chapter_title"),
                "lesson_title": a.get("lesson_title"),
                "path": a.get("path"),
                "is_readme": a.get("is_readme"),
                "word_count": a.get("word_count"),
                "headings": a.get("headings"),
                "learning_objectives": a.get("learning_objectives"),
                "prerequisites": a.get("prerequisites"),
                "owns": a.get("owns"),
                "does_not_own": a.get("does_not_own"),
                "references": a.get("references"),
                "referenced_by": a.get("referenced_by"),
                "code_examples": a.get("code_examples"),
                "python_examples": a.get("python_examples"),
                "mermaid_examples": a.get("mermaid_examples"),
                "interview_question_count": a.get("interview_question_count"),
                "interview_heading_variants": a.get("interview_heading_variants"),
                "has_expected_answers": a.get("has_expected_answers"),
                "has_failure_modes": a.get("has_failure_modes"),
                "has_tradeoffs": a.get("has_tradeoffs"),
                "has_production_considerations": a.get("has_production_considerations"),
                "has_exercise": a.get("has_exercise"),
                "practical_tags": a.get("practical_tags"),
                "ownership_confidence": a.get("ownership_confidence"),
                "ownership_notes": a.get("ownership_notes"),
            }
        )
    return rows


def build_concept_map(scan: dict[str, Any]) -> dict[str, Any]:
    """Concept map from chapter ownership statements + lesson titles (conservative)."""
    concepts: list[dict[str, Any]] = []
    ambiguous: list[dict[str, Any]] = []

    # Chapter README owns/does_not_own → concepts
    for a in scan["lessons"]:
        if not a.get("is_readme") or a.get("is_domain_overview"):
            continue
        chapter = a.get("chapter")
        domain = a.get("domain")
        for item in a.get("owns") or []:
            # skip long narrative owns statements that are chapter-to-chapter pointers
            if re.search(r"\bowns\b", item, re.I) and re.match(r"^[A-Z]{2,4}(-\d{2})?\b", item):
                continue
            concept = re.sub(r"^[\-\*\d\.\)\s]+", "", item)
            concept = re.sub(r"\*\*", "", concept).strip()
            if len(concept) < 4 or len(concept) > 120:
                continue
            concepts.append(
                {
                    "concept": concept,
                    "primary_owner": {
                        "domain": domain,
                        "chapter": chapter,
                        "lesson": a.get("id"),
                    },
                    "prerequisites": a.get("prerequisites") or [],
                    "referenced_by": a.get("referenced_by") or [],
                    "related_concepts": [],
                    "practical_relevance": None,
                    "interview_relevance": None,
                    "ownership_status": "explicit" if a.get("ownership_confidence") in {"high", "medium"} else "ambiguous",
                    "source_path": a.get("path"),
                }
            )
            if a.get("ownership_confidence") == "low":
                ambiguous.append({"concept": concept, "reason": "low ownership confidence", "path": a.get("path")})

    # Lesson-title concepts for non-readme lessons without inventing ownership
    for a in scan["lessons"]:
        if a.get("is_readme") or a.get("is_domain_overview"):
            continue
        title = a.get("lesson_title") or ""
        title = re.sub(r"^\d+\s*[—\-.:)]\s*", "", title).strip()
        if not title or title == "(untitled)":
            continue
        concepts.append(
            {
                "concept": title,
                "primary_owner": {
                    "domain": a.get("domain"),
                    "chapter": a.get("chapter"),
                    "lesson": a.get("id"),
                },
                "prerequisites": a.get("prerequisites"),
                "referenced_by": a.get("referenced_by") or [],
                "related_concepts": [],
                "practical_relevance": None,
                "interview_relevance": None,
                "ownership_status": "lesson-title-proxy",
                "source_path": a.get("path"),
                "note": "Proxy concept from lesson title; not an explicit ownership statement",
            }
        )

    # Chapters with no explicit owns section
    for a in scan["lessons"]:
        if a.get("is_readme") and not a.get("is_domain_overview"):
            if a.get("ownership_confidence") in {"low", "inherited"} or not a.get("owns"):
                ambiguous.append(
                    {
                        "chapter": a.get("chapter"),
                        "path": a.get("path"),
                        "reason": "chapter README lacks clear Owns / Does Not Own extraction",
                        "ownership_confidence": a.get("ownership_confidence"),
                    }
                )

    return {
        "concepts": concepts,
        "ambiguous_ownership": ambiguous,
        "notes": [
            "Explicit ownership preferred from chapter README Owns/Does-Not-Own sections and 'X owns Y' statements.",
            "Lesson-title-proxy entries are NOT canonical ownership — they locate teaching surfaces only.",
            "practical_relevance and interview_relevance left null in Phase 0 (no fabrication).",
        ],
    }


def lessons_for_chapters(scan: dict[str, Any], chapters: list[str]) -> list[str]:
    ids = []
    for a in scan["lessons"]:
        if a.get("chapter") in chapters and not a.get("is_domain_overview"):
            if a.get("id"):
                ids.append(a["id"])
    return ids


def evaluate_lab(scan: dict[str, Any], lab: dict[str, Any]) -> dict[str, Any]:
    chapters = lab["preferred_chapters"]
    lesson_ids = lessons_for_chapters(scan, chapters)
    by_id = {a["id"]: a for a in scan["lessons"] if a.get("id")}
    words = sum(by_id[i]["word_count"] for i in lesson_ids if i in by_id)
    py = sum(by_id[i]["python_examples"] for i in lesson_ids if i in by_id)
    code = sum(by_id[i]["code_examples"] for i in lesson_ids if i in by_id)
    hands = sum(
        1
        for i in lesson_ids
        if i in by_id and "hands-on candidate" in (by_id[i].get("practical_tags") or [])
    )

    # Duplication risk: high if target chapters already contain large end-to-end labs
    dup_risk = "medium"
    rationale = []
    if any(c.endswith("12") or "Lab" in (by_id.get(i, {}).get("lesson_title") or "") for c in chapters for i in lesson_ids):
        rationale.append("Curriculum already includes advanced/integration or lab-oriented chapters in this area")
        dup_risk = "medium-high"
    if py >= 5 or code >= 20:
        rationale.append(f"Strong code surface in mapped lessons (python_examples={py}, code_examples={code})")
        complexity = "medium"
    elif code >= 5:
        rationale.append("Some code examples present; lab would need additional runnable scaffolding")
        complexity = "medium-high"
    else:
        rationale.append("Limited runnable code in mapped lessons; lab would introduce substantial new implementation")
        complexity = "high"
        dup_risk = "low" if dup_risk == "medium" else dup_risk

    supported = words >= 5000 and len(lesson_ids) >= 3
    if not supported:
        rationale.append("Weak textual coverage in preferred chapters — lab may be poorly supported")

    return {
        **lab,
        "candidate_lessons": lesson_ids,
        "mapped_word_count": words,
        "mapped_python_examples": py,
        "mapped_code_examples": code,
        "hands_on_candidate_lessons": hands,
        "concepts_applied": [by_id[i]["lesson_title"] for i in lesson_ids if i in by_id][:20],
        "concepts_would_need_to_teach": [],  # filled only when clear gap; left empty rather than invent
        "duplication_risk": dup_risk,
        "implementation_complexity": complexity,
        "interview_value": "high" if supported else "medium",
        "local_runnable_feasible": bool(py >= 1 or "PROD" in lab["candidate_domains"] or "AGT" in lab["candidate_domains"]),
        "curriculum_support": "strong" if supported and (py >= 3 or code >= 15) else ("adequate" if supported else "weak"),
        "rationale": rationale,
        "note": "Proposal only — not an approved or generated lab",
    }


def build_lab_map(scan: dict[str, Any]) -> dict[str, Any]:
    core = [evaluate_lab(scan, lab) for lab in PROPOSED_CORE_LABS]
    optional = [evaluate_lab(scan, lab) for lab in PROPOSED_OPTIONAL_LABS]
    return {
        "version": 1,
        "status": "proposals-only",
        "ownership_rule": (
            "Labs may APPLY concepts from canonical lessons but must not become a second "
            "canonical teaching location for those concepts."
        ),
        "cross_domain_guidance": [
            "Prefer cross-domain labs that mirror real systems (e.g., LLM+RET+PROD for RAG).",
            "Keep concept ownership pointers to existing lessons in every lab header.",
        ],
        "core_labs": core,
        "optional_labs": optional,
    }


def build_cheatsheet_map(scan: dict[str, Any]) -> dict[str, Any]:
    by_chapter: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for a in scan["lessons"]:
        if a.get("is_domain_overview") or not a.get("chapter"):
            continue
        by_chapter[a["chapter"]].append(a)

    chapters_out = []
    for chapter, items in sorted(by_chapter.items()):
        readme = next((x for x in items if x.get("is_readme")), None)
        lessons = [x for x in items if not x.get("is_readme")]
        words = sum(x["word_count"] for x in items)
        nuance_risk = words > 12000 or len(lessons) >= 6
        priority = "high" if any(
            t in (x.get("practical_tags") or [])
            for x in lessons
            for t in ("hands-on candidate", "system-design", "evaluation", "production")
        ) else "medium"
        if chapter.startswith("ENG-0") and int(chapter.split("-")[1]) <= 2:
            priority = "low"  # foundations; compress carefully
        chapters_out.append(
            {
                "chapter": chapter,
                "domain": items[0]["domain"],
                "chapter_title": (readme or items[0]).get("chapter_title") or (readme or items[0]).get("lesson_title"),
                "lesson_count": len(lessons),
                "word_count": words,
                "cheatsheet_priority": priority,
                "nuance_risk_at_500_words": nuance_risk,
                "canonical_lesson_ids": [x["id"] for x in items if x.get("id")],
                "suggested_slots": [
                    "key_definitions",
                    "key_mental_models",
                    "top_tradeoffs",
                    "top_failure_modes",
                    "top_interview_questions",
                    "canonical_lesson_links",
                ],
                "notes": (
                    "500-word cheatsheet likely loses nuance; prefer pointers + ultra-dense bullets"
                    if nuance_risk
                    else "Compressible if ownership boundaries preserved"
                ),
            }
        )

    return {
        "version": 1,
        "status": "mapping-only",
        "target_tree": {
            "cheatsheets": ["ENG", "AIF", "LLM", "RET", "AGT", "PROD", "ENT"],
        },
        "max_words_target": 500,
        "chapters": chapters_out,
    }


def build_interview_map(scan: dict[str, Any]) -> dict[str, Any]:
    non_readme = [
        a for a in scan["lessons"] if not a.get("is_readme") and not a.get("is_domain_overview")
    ]
    by_domain: dict[str, dict[str, Any]] = {}
    for domain, _ in [(d, d) for _, d in DOMAIN_DIRS]:
        items = [a for a in non_readme if a["domain"] == domain]
        with_iq = [a for a in items if a.get("interview_heading_variants")]
        by_domain[domain] = {
            "lessons": len(items),
            "with_interview_heading": len(with_iq),
            "without_interview_heading": len(items) - len(with_iq),
            "question_count_total": sum(a.get("interview_question_count") or 0 for a in items),
            "avg_questions_when_present": (
                round(
                    sum(a.get("interview_question_count") or 0 for a in with_iq) / len(with_iq),
                    2,
                )
                if with_iq
                else 0
            ),
            "heading_variants_seen": sorted(
                {v for a in items for v in (a.get("interview_heading_variants") or [])}
            ),
        }

    proposed_structure = {
        "interview": [
            "README.md",
            "ENG.md",
            "AIF.md",
            "LLM.md",
            "RET.md",
            "AGT.md",
            "PROD.md",
            "ENT.md",
            "system-design/",
            "debugging/",
            "scenario-based/",
            "project-stories/",
        ],
        "sufficient": True,
        "notes": [
            "Domain files good for breadth.",
            "system-design/debugging/scenario-based/project-stories folders needed for cross-domain interview modes.",
            "Do not normalize Knowledge Check vs Interview Questions in Phase 0 — treat as audit variants.",
        ],
    }

    return {
        "version": 1,
        "status": "audit-mapping-only",
        "proposed_future_structure": proposed_structure,
        "by_domain": by_domain,
        "lessons_missing_interview_heading": [
            {"id": a.get("id"), "path": a.get("path"), "title": a.get("lesson_title")}
            for a in non_readme
            if not a.get("interview_heading_variants")
        ],
    }


def main() -> int:
    print("Building manifests from docs/ ...")
    scan = scan_all()
    tools = scan_tools()

    curriculum = {
        "version": 1,
        "source": "docs/",
        "domains": [d for _, d in DOMAIN_DIRS],
        "counts": scan["counts"],
        "lessons": lesson_rows(scan),
        "limitations": [
            "owns/does_not_own extracted only when headings or explicit 'owns' statements exist",
            "learning_objectives/prerequisites null when no matching section heading found",
            "referenced_by only for resolvable relative markdown links",
            "practical_tags are heuristic keyword classifications, not curriculum authority",
        ],
    }
    write_json(MANIFEST / "curriculum.json", curriculum)
    print(f"  wrote {MANIFEST / 'curriculum.json'}")

    concept_map = build_concept_map(scan)
    write_json(MANIFEST / "concept-map.json", concept_map)
    print(f"  wrote {MANIFEST / 'concept-map.json'}")

    # Phase 0+: curated lab-map.yaml (version>=2, curated:true) is source of truth.
    # Do not overwrite it with heuristic proposals.
    lab_map_path = MANIFEST / "lab-map.yaml"
    lab_map_text = lab_map_path.read_text(encoding="utf-8") if lab_map_path.is_file() else ""
    curated = (
        "curated: true" in lab_map_text
        and re.search(r"(?m)^version:\s*([2-9]|\d{2,})\s*$", lab_map_text) is not None
    )
    if curated:
        print(f"  skipped {lab_map_path.name} (curated source of truth)")
        heuristic = build_lab_map(scan)
        (MANIFEST / "lab-map.heuristic.yaml").write_text(dump_yaml(heuristic), encoding="utf-8")
        print(f"  wrote {MANIFEST / 'lab-map.heuristic.yaml'} (non-authoritative)")
    else:
        lab_map = build_lab_map(scan)
        lab_map_path.write_text(dump_yaml(lab_map), encoding="utf-8")
        print(f"  wrote {lab_map_path}")

    cheatsheet_map = build_cheatsheet_map(scan)
    (MANIFEST / "cheatsheet-map.yaml").write_text(dump_yaml(cheatsheet_map), encoding="utf-8")
    print(f"  wrote {MANIFEST / 'cheatsheet-map.yaml'}")

    interview_map = build_interview_map(scan)
    (MANIFEST / "interview-map.yaml").write_text(dump_yaml(interview_map), encoding="utf-8")
    print(f"  wrote {MANIFEST / 'interview-map.yaml'}")

    # Side artifact for report generation (not required by prompt but useful)
    write_json(MANIFEST / "_scan-cache.json", {"counts": scan["counts"], "tools": tools})
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
