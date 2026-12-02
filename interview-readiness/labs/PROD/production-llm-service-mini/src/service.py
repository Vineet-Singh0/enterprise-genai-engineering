from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from typing import Any, Iterator

from .provider import MockLLMProvider, ProviderResult

log = logging.getLogger("lab07.service")


@dataclass
class GenerateRequest:
    prompt: str
    max_tokens: int = 64
    stream: bool = False


@dataclass
class GenerateResponse:
    ok: bool
    text: str | None = None
    error: str | None = None
    error_class: str | None = None
    attempts: int = 0
    latency_ms: float = 0.0
    tokens_in: int = 0
    tokens_out: int = 0
    cost_units: float = 0.0
    traces: list[dict[str, Any]] = field(default_factory=list)


def validate_request(req: GenerateRequest) -> str | None:
    if not req.prompt or not req.prompt.strip():
        return "validation_error: prompt required"
    if len(req.prompt) > 4000:
        return "validation_error: prompt too long"
    if req.max_tokens < 1 or req.max_tokens > 512:
        return "validation_error: max_tokens out of range"
    return None


class LLMService:
    """
    Production-shaped serving boundary over a mock provider.

    Owns timeouts/retries/observability hooks (PROD) — not generation math (LLM-05).
    """

    def __init__(
        self,
        provider: MockLLMProvider,
        *,
        timeout_ms: float = 50.0,
        max_retries: int = 2,
    ) -> None:
        self.provider = provider
        self.timeout_ms = timeout_ms
        self.max_retries = max_retries

    def generate(self, req: GenerateRequest) -> GenerateResponse:
        t0 = time.perf_counter()
        traces: list[dict[str, Any]] = []
        verr = validate_request(req)
        if verr:
            traces.append({"event": "validation_failed", "error": verr})
            log.info("validation_failed")
            return GenerateResponse(ok=False, error=verr, error_class="validation", traces=traces)

        attempts = 0
        last_err: Exception | None = None
        while attempts <= self.max_retries:
            attempts += 1
            try:
                # Educational timeout gate: if provider latency exceeds budget, treat as timeout.
                result = self.provider.generate(req.prompt, max_tokens=req.max_tokens)
                if result.latency_ms > self.timeout_ms and self.provider.fail_mode == "timeout":
                    raise TimeoutError("service_timeout_budget")
                elapsed = (time.perf_counter() - t0) * 1000.0
                traces.append(
                    {
                        "event": "success",
                        "attempt": attempts,
                        "provider_latency_ms": round(result.latency_ms, 3),
                    }
                )
                log.info("generate_ok attempts=%s", attempts)
                return GenerateResponse(
                    ok=True,
                    text=result.text,
                    attempts=attempts,
                    latency_ms=round(elapsed, 3),
                    tokens_in=result.tokens_in,
                    tokens_out=result.tokens_out,
                    cost_units=result.cost_units,
                    traces=traces,
                )
            except TimeoutError as exc:
                last_err = exc
                traces.append({"event": "timeout", "attempt": attempts, "error": str(exc)})
                break  # non-retryable in this lab policy for hard timeouts
            except ConnectionError as exc:
                last_err = exc
                traces.append({"event": "retryable_error", "attempt": attempts, "error": str(exc)})
                if attempts > self.max_retries:
                    break
                continue
            except ValueError as exc:
                last_err = exc
                traces.append({"event": "non_retryable_error", "attempt": attempts, "error": str(exc)})
                break

        elapsed = (time.perf_counter() - t0) * 1000.0
        err = str(last_err) if last_err else "unknown"
        klass = (
            "timeout"
            if isinstance(last_err, TimeoutError)
            else "retry_exhausted"
            if isinstance(last_err, ConnectionError)
            else "non_retryable"
        )
        log.info("generate_failed class=%s attempts=%s", klass, attempts)
        return GenerateResponse(
            ok=False,
            error=err,
            error_class=klass,
            attempts=attempts,
            latency_ms=round(elapsed, 3),
            traces=traces,
        )

    def stream(self, req: GenerateRequest) -> Iterator[str]:
        verr = validate_request(req)
        if verr:
            raise ValueError(verr)
        yield from self.provider.stream(req.prompt, max_tokens=req.max_tokens)
