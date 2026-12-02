---
artifact_type: lab
mode: apply
lab_id: LAB-11
type: design-and-build
domains: [PROD, ENG]
canonical_lessons:
  primary: [PROD-02.01, PROD-02.02, PROD-04.01, PROD-04.03, PROD-11.03]
  supporting: [ENG-09.01, ENG-09.08, PROD-04.02, PROD-03.01]
  reference_only: [PROD-05.01, PROD-03.README]
concepts_applied:
  - Container packaging and runtime contracts
  - Kubernetes Deployment/Service shape
  - CI evaluation gates before promote
difficulty: advanced
estimated_time: 4-8 hours
execution_modes: [mock, docker-optional]
project_story_candidate: false
---

# LAB-11 — Docker, Kubernetes, and CI Evaluation Gate

> **Mode:** apply / design-and-build · Does **not** own PROD/ENG concepts · Canonical teaching remains in `docs/`  
> **Default:** mock — validate manifests + run eval gate **without** Docker daemon or cluster  
> **Optional:** `docker build` / kind|minikube apply for learners with local tooling

## Goal

Package a serving-edge stub, express it as Kubernetes manifests, and enforce a **CI evaluation gate** that blocks promote when quality/SLO signals are red — extending LAB-07’s service boundary into release engineering.

## Engineering Problem

Teams ship LLM edges with “it works on my laptop” Dockerfiles and dashboards that stay green while tickets burn. You must:

1. define a reproducible container contract;
2. declare Deployment/Service with probes;
3. fail CI when eval metrics regress — **before** promote.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| PROD | primary — packaging, release gates, eval gates |
| ENG | supporting — workflow automation / SDLC hygiene |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Packaging / reproducibility | [`PROD-02.01`](../../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/01-AI-Application-Packaging-and-Reproducibility.md) | primary |
| Containers / runtime contracts | [`PROD-02.02`](../../../../docs/06-PROD/PROD-02-AI-Application-Packaging-and-Runtime/02-Containers-Configuration-and-Runtime-Contracts.md) | primary |
| CI/CD + artifacts | [`PROD-04.01`](../../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/01-AI-CI-CD-Infrastructure-Provisioning-and-Artifact-Promotion.md) | primary |
| Release gates / rollback | [`PROD-04.03`](../../../../docs/06-PROD/PROD-04-Deployment-and-Release-Engineering/03-Release-Gates-Rollback-and-Change-Safety.md) | primary |
| Evaluation gates | [`PROD-11.03`](../../../../docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md) | primary |
| Workflow automation | ENG-09.01 · ENG-09.08 | supporting |

## Prerequisites

LAB-07 · PROD-02 · PROD-04 · basic YAML literacy. Docker/K8s tooling optional for default path.

## Difficulty

`advanced`

## Estimated Time

`4–8 hours` (mock path shorter; live cluster optional extension)

## Architecture / Mental Model

```text
code + Dockerfile
  → image (optional build)
  → k8s Deployment/Service (+ probes)
CI: tests → artifact validation → eval gate(metrics) → promote | block
```

## Project Structure

```text
docker-k8s-ci-eval-gate/
├── README.md
├── requirements.txt
├── run_tests.py
├── container/          # Dockerfile + stub app
├── k8s/                # Deployment + Service
├── ci/eval-gate.yml    # educational workflow sketch
├── fixtures/           # pass/fail eval reports
└── src/                # validate_artifacts.py + gate.py
```

## How to Run (mock — default)

```bash
cd interview-readiness/labs/PROD/docker-k8s-ci-eval-gate
uv run --with pyyaml --python 3.12 python run_tests.py
uv run --with pyyaml --python 3.12 python -m src --demo
uv run --with pyyaml --python 3.12 python -m src --gate fixtures/eval_report_fail.json  # expect block
```

## Optional live tooling

```bash
docker build -f container/Dockerfile -t lab11/llm-serving-edge:local container
# kind/minikube: kubectl apply -f k8s/
```

Not required to pass lab tests.

## Expected Behavior / Tests

- Dockerfile / k8s / CI YAML validate structurally
- Green fixture → gate PASS
- Red fixture (low hit_rate / high p95) → gate BLOCK
- Failed unit flag → gate BLOCK

## Failure / Debugging

| Symptom | Check |
|---|---|
| YAML parse errors | Indentation; `on:` in Actions is reserved-ish — keep educational file as-is |
| Gate always passes | Point `--gate` at `eval_report_fail.json` |
| Probe failures on live cluster | Port/path mismatch vs stub `/healthz` `/readyz` |

## Trade-offs

| Choice | Gain | Cost |
|---|---|---|
| Manifest validation without cluster | Reproducible CI in this repo | Doesn’t prove scheduler behavior |
| Eval gate on offline metrics | Cheap release brake | Needs trustworthy reports (see DBG-07) |
| Fat image with all deps | Simple | Larger attack/patch surface |

## Interview Questions

1. What belongs in a release gate vs a dashboard alert?
2. Why readiness ≠ liveness?
3. How do you prevent “green CI, red prod” (eval lie)?
4. What would you add next: HPA, NetworkPolicy, or progressive delivery — and why?
5. How does this extend LAB-07 without re-owning LLM generation?

## Notes / Non-goals

- Not a CKA course · Not multi-cluster service mesh  
- Stub app ≠ full LAB-07 FastAPI service — packaging/gate skills are the point  
- Previously deferred for infra ROI; included now as platform-track lab with **mock-first** path
