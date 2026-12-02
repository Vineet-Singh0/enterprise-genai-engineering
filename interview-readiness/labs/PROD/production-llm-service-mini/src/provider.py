from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Iterator, Literal


FailMode = Literal["none", "timeout", "retryable", "non_retryable", "stream_fail"]


@dataclass
class ProviderResult:
    text: str
    tokens_in: int
    tokens_out: int
    latency_ms: float
    cost_units: float


class MockLLMProvider:
    """
    Deterministic local provider — NOT a paid API.

    fail_mode controls educational failure injection for the service layer.
    """

    def __init__(self, *, fail_mode: FailMode = "none", base_latency_ms: float = 5.0) -> None:
        self.fail_mode = fail_mode
        self.base_latency_ms = base_latency_ms
        self.calls = 0

    def generate(self, prompt: str, *, max_tokens: int = 64) -> ProviderResult:
        self.calls += 1
        t0 = time.perf_counter()
        if self.fail_mode == "timeout":
            # Simulate work then signal timeout to caller via exception.
            time.sleep(0.01)
            raise TimeoutError("provider_timeout")
        if self.fail_mode == "retryable":
            if self.calls < 3:
                raise ConnectionError("transient_provider_error")
        if self.fail_mode == "non_retryable":
            raise ValueError("invalid_provider_request")

        text = f"MOCK:{prompt.strip()[:120]}"
        elapsed = (time.perf_counter() - t0) * 1000.0 + self.base_latency_ms
        tin = max(1, len(prompt.split()))
        tout = max(1, min(max_tokens, len(text.split())))
        # Artificial cost units for observability hooks — measured lab signal, not real $.
        cost = round(0.001 * (tin + tout), 6)
        return ProviderResult(text=text, tokens_in=tin, tokens_out=tout, latency_ms=elapsed, cost_units=cost)

    def stream(self, prompt: str, *, max_tokens: int = 64) -> Iterator[str]:
        self.calls += 1
        if self.fail_mode == "stream_fail":
            yield "MOCK-partial"
            raise ConnectionError("stream_broken")
        result = self.generate(prompt, max_tokens=max_tokens)
        # Reset call double-count from generate
        self.calls -= 1
        for tok in result.text.split():
            yield tok + " "
