from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _load_yaml_docs(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    docs = list(yaml.safe_load_all(text))
    return [d for d in docs if isinstance(d, dict)]


def validate_dockerfile(path: Path | None = None) -> list[str]:
    path = path or (ROOT / "container" / "Dockerfile")
    errors: list[str] = []
    if not path.is_file():
        return [f"missing Dockerfile: {path}"]
    text = path.read_text(encoding="utf-8")
    if not re.search(r"(?im)^FROM\s+\S+", text):
        errors.append("Dockerfile missing FROM")
    if "EXPOSE" not in text.upper():
        errors.append("Dockerfile missing EXPOSE (document the service port)")
    if "CMD" not in text.upper() and "ENTRYPOINT" not in text.upper():
        errors.append("Dockerfile missing CMD/ENTRYPOINT")
    # Discourage baking secrets
    if re.search(r"(?i)API_KEY\s*=\s*\S+", text) and "ARG" not in text:
        errors.append("Dockerfile appears to hardcode a secret-like assignment")
    return errors


def validate_k8s_dir(path: Path | None = None) -> list[str]:
    path = path or (ROOT / "k8s")
    errors: list[str] = []
    if not path.is_dir():
        return [f"missing k8s dir: {path}"]
    files = sorted(path.glob("*.yaml")) + sorted(path.glob("*.yml"))
    if not files:
        return ["k8s/ has no YAML manifests"]
    kinds: set[str] = set()
    for f in files:
        for doc in _load_yaml_docs(f):
            kind = str(doc.get("kind") or "")
            if not kind:
                errors.append(f"{f.name}: missing kind")
                continue
            kinds.add(kind)
            meta = doc.get("metadata") or {}
            if not meta.get("name"):
                errors.append(f"{f.name}: metadata.name required")
            if kind == "Deployment":
                spec = ((doc.get("spec") or {}).get("template") or {}).get("spec") or {}
                containers = spec.get("containers") or []
                if not containers:
                    errors.append(f"{f.name}: Deployment has no containers")
                else:
                    c0 = containers[0]
                    if not c0.get("image"):
                        errors.append(f"{f.name}: container.image required")
                    probes = [c0.get("readinessProbe"), c0.get("livenessProbe")]
                    if not any(probes):
                        errors.append(f"{f.name}: prefer readiness or liveness probe")
            if kind == "Service":
                ports = (doc.get("spec") or {}).get("ports") or []
                if not ports:
                    errors.append(f"{f.name}: Service has no ports")
    if "Deployment" not in kinds:
        errors.append("k8s manifests missing Deployment")
    if "Service" not in kinds:
        errors.append("k8s manifests missing Service")
    return errors


def validate_ci_workflow(path: Path | None = None) -> list[str]:
    path = path or (ROOT / "ci" / "eval-gate.yml")
    errors: list[str] = []
    if not path.is_file():
        return [f"missing CI workflow: {path}"]
    text = path.read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    if not isinstance(data, dict):
        return ["CI workflow is not a YAML mapping"]
    # GitHub Actions style keys
    if "jobs" not in data:
        errors.append("CI workflow missing jobs")
    else:
        blob = yaml.safe_dump(data)
        if "eval" not in blob.lower() and "gate" not in blob.lower() and "test" not in blob.lower():
            errors.append("CI jobs should mention test/eval/gate")
    if "on" not in data and True not in data:
        # PyYAML may parse `on:` as boolean True
        errors.append("CI workflow missing on: trigger")
    return errors


def validate_all() -> list[str]:
    errs: list[str] = []
    errs.extend(validate_dockerfile())
    errs.extend(validate_k8s_dir())
    errs.extend(validate_ci_workflow())
    return errs
