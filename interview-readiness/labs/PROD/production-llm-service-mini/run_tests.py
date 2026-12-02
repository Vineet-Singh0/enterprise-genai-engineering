#!/usr/bin/uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["fastapi>=0.115,<1", "httpx>=0.27"]
# ///
from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient

from src.app import create_app
from src.provider import MockLLMProvider
from src.service import GenerateRequest, LLMService, validate_request


def test_valid_request_succeeds() -> None:
    svc = LLMService(MockLLMProvider())
    res = svc.generate(GenerateRequest("hello world", 32))
    assert res.ok is True
    assert res.text and res.text.startswith("MOCK:")
    assert res.attempts == 1
    assert res.latency_ms >= 0
    assert res.cost_units >= 0


def test_validation_failure() -> None:
    assert validate_request(GenerateRequest("")) is not None
    svc = LLMService(MockLLMProvider())
    res = svc.generate(GenerateRequest("", 32))
    assert res.ok is False
    assert res.error_class == "validation"


def test_timeout() -> None:
    svc = LLMService(MockLLMProvider(fail_mode="timeout"), timeout_ms=0.001, max_retries=1)
    res = svc.generate(GenerateRequest("x", 8))
    assert res.ok is False
    assert res.error_class == "timeout"


def test_retry_then_success() -> None:
    svc = LLMService(MockLLMProvider(fail_mode="retryable"), max_retries=2)
    res = svc.generate(GenerateRequest("hi", 8))
    assert res.ok is True
    assert res.attempts == 3


def test_retry_exhausted() -> None:
    class AlwaysFail(MockLLMProvider):
        def generate(self, prompt: str, *, max_tokens: int = 64):
            self.calls += 1
            raise ConnectionError("transient")

    svc = LLMService(AlwaysFail(fail_mode="retryable"), max_retries=2)
    res = svc.generate(GenerateRequest("hi", 8))
    assert res.ok is False
    assert res.error_class == "retry_exhausted"
    assert res.attempts == 3


def test_non_retryable() -> None:
    svc = LLMService(MockLLMProvider(fail_mode="non_retryable"), max_retries=3)
    res = svc.generate(GenerateRequest("hi", 8))
    assert res.ok is False
    assert res.error_class == "non_retryable"
    assert res.attempts == 1


def test_streaming_path_and_failure() -> None:
    ok_chunks = list(LLMService(MockLLMProvider()).stream(GenerateRequest("stream me", 16, True)))
    assert ok_chunks
    try:
        list(LLMService(MockLLMProvider(fail_mode="stream_fail")).stream(GenerateRequest("x", 8, True)))
        raise AssertionError("expected stream failure")
    except ConnectionError:
        pass


def test_http_endpoints() -> None:
    client = TestClient(create_app())
    assert client.get("/health").status_code == 200
    ok = client.post("/v1/generate", json={"prompt": "ping"})
    assert ok.status_code == 200
    assert ok.json()["ok"] is True


def main() -> int:
    tests = [
        test_valid_request_succeeds,
        test_validation_failure,
        test_timeout,
        test_retry_then_success,
        test_retry_exhausted,
        test_non_retryable,
        test_streaming_path_and_failure,
        test_http_endpoints,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
