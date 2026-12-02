from __future__ import annotations

import argparse
import json

from fastapi.testclient import TestClient

from .app import create_app
from .provider import MockLLMProvider
from .service import GenerateRequest, LLMService


def main() -> None:
    parser = argparse.ArgumentParser(description="LAB-07 Production LLM Service")
    parser.add_argument("--demo", choices=["core", "http", "all"], default="all")
    args = parser.parse_args()

    if args.demo in {"core", "all"}:
        print("=== CORE service scenarios (measured lab output) ===")
        scenarios = [
            ("success", "none", "Explain MFA briefly"),
            ("validation", "none", ""),
            ("timeout", "timeout", "x"),
            ("retry_then_ok", "retryable", "hello"),
            ("non_retryable", "non_retryable", "hello"),
        ]
        for name, mode, prompt in scenarios:
            if name == "validation":
                res = LLMService(MockLLMProvider()).generate(GenerateRequest(prompt="", max_tokens=32))
            elif name == "retry_then_ok":
                res = LLMService(MockLLMProvider(fail_mode="retryable"), max_retries=2).generate(
                    GenerateRequest(prompt=prompt, max_tokens=32)
                )
            else:
                class AlwaysFail(MockLLMProvider):
                    def generate(self, prompt: str, *, max_tokens: int = 64):
                        self.calls += 1
                        raise ConnectionError("transient_provider_error")

                if name == "retry_exhausted_extra":
                    prov: MockLLMProvider = AlwaysFail(fail_mode="retryable")
                else:
                    prov = MockLLMProvider(fail_mode=mode)  # type: ignore[arg-type]
                svc = LLMService(
                    prov,
                    timeout_ms=0.001 if mode == "timeout" else 50.0,
                    max_retries=1 if mode != "retryable" else 2,
                )
                res = svc.generate(GenerateRequest(prompt=prompt or " ", max_tokens=32))
            print(
                json.dumps(
                    {
                        "scenario": name,
                        "ok": res.ok,
                        "error_class": res.error_class,
                        "attempts": res.attempts,
                        "latency_ms": res.latency_ms,
                        "cost_units": res.cost_units,
                        "text": res.text,
                        "error": res.error,
                    },
                    sort_keys=True,
                )
            )
        # Explicit retry exhaustion demo
        class AlwaysFail2(MockLLMProvider):
            def generate(self, prompt: str, *, max_tokens: int = 64):
                self.calls += 1
                raise ConnectionError("transient_provider_error")

        exhausted = LLMService(AlwaysFail2(fail_mode="retryable"), max_retries=2).generate(
            GenerateRequest("hello", 32)
        )
        print(
            json.dumps(
                {
                    "scenario": "retry_exhausted",
                    "ok": exhausted.ok,
                    "error_class": exhausted.error_class,
                    "attempts": exhausted.attempts,
                },
                sort_keys=True,
            )
        )
        # streaming failure
        svc = LLMService(MockLLMProvider(fail_mode="stream_fail"))
        try:
            list(svc.stream(GenerateRequest("hi", 16, True)))
            stream_status = "unexpected_success"
        except ConnectionError as exc:
            stream_status = f"stream_failure:{exc}"
        print(json.dumps({"scenario": "stream_fail", "result": stream_status}, sort_keys=True))
        print()

    if args.demo in {"http", "all"}:
        print("=== HTTP via FastAPI TestClient (measured lab output) ===")
        client = TestClient(create_app())
        r = client.get("/health")
        print(json.dumps({"health": r.status_code, "body": r.json()}, sort_keys=True))
        ok = client.post("/v1/generate", json={"prompt": "ping", "fail_mode": "none"})
        print(json.dumps({"generate_ok": ok.status_code, "body": ok.json()}, sort_keys=True))
        bad = client.post("/v1/generate", json={"prompt": "x", "fail_mode": "non_retryable"})
        print(json.dumps({"generate_fail": bad.status_code, "detail_keys": list((bad.json().get('detail') or {}).keys()) if isinstance(bad.json().get('detail'), dict) else bad.json()}, sort_keys=True))


if __name__ == "__main__":
    main()
