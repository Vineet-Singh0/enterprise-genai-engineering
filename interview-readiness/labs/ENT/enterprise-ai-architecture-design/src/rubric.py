from __future__ import annotations

import json
from pathlib import Path
from typing import Any


REQUIRED_KEYS = [
    "requirements",
    "non_goals",
    "capability_boundaries",
    "architecture",
    "operating_model",
    "security_privacy",
    "data_governance",
    "model_provider_strategy",
    "integration",
    "reliability",
    "economics",
    "trade_offs",
    "risks",
    "residual_risks",
]


def load_decision_record(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def schema_ok(data: dict[str, Any]) -> list[str]:
    missing = [k for k in REQUIRED_KEYS if k not in data]
    return missing


def heuristic_scores(data: dict[str, Any]) -> dict[str, int]:
    """
    Lab-scale structural rubric helper (0-2). Not a substitute for human review.
    """
    scores = {
        "Requirements": 2 if data.get("requirements") and data.get("non_goals") else 1,
        "Architecture": 2
        if (data.get("architecture") or {}).get("components")
        and (data.get("architecture") or {}).get("trust_boundaries")
        else 0,
        "Ownership": 2
        if (data.get("capability_boundaries") or {}).get("owned_by_platform")
        and (data.get("capability_boundaries") or {}).get("owned_by_business")
        else 0,
        "Security/privacy": 2 if (data.get("security_privacy") or {}).get("controls") else 0,
        "Data": 2
        if (data.get("data_governance") or {}).get("systems_of_record")
        and (data.get("data_governance") or {}).get("retention")
        else 1,
        "Model/provider": 2
        if all(
            (data.get("model_provider_strategy") or {}).get(k)
            for k in ("primary", "fallback", "exit_plan")
        )
        else 0,
        "Integration": 2
        if all((data.get("integration") or {}).get(k) for k in ("idp", "ticket_system", "gateway"))
        else 1,
        "Reliability": 2 if (data.get("reliability") or {}).get("tiers") else 0,
        "Economics": 2
        if (data.get("economics") or {}).get("monthly_budget_usd")
        and (data.get("economics") or {}).get("cost_drivers")
        else 1,
        "Trade-offs": 2
        if data.get("trade_offs")
        and all(t.get("rationale") for t in data["trade_offs"])
        else 0,
        "Failure analysis": 2 if data.get("risks") else 0,
        "Governance": 2 if (data.get("operating_model") or {}).get("decision_rights") else 0,
    }
    return scores


def passes_lab_bar(scores: dict[str, int]) -> bool:
    total = sum(scores.values())
    critical = ["Architecture", "Ownership", "Security/privacy", "Trade-offs"]
    if any(scores.get(k, 0) == 0 for k in critical):
        return False
    return total >= 16
