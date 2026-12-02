from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from .provider import FailMode, MockLLMProvider
from .service import GenerateRequest, LLMService


class ChatBody(BaseModel):
    prompt: str = Field(..., min_length=1)
    max_tokens: int = Field(64, ge=1, le=512)
    stream: bool = False
    fail_mode: FailMode = "none"


def create_app() -> FastAPI:
    app = FastAPI(title="LAB-07 Production LLM Service Mini", version="0.1.0")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/v1/generate")
    def generate(body: ChatBody) -> dict:
        svc = LLMService(MockLLMProvider(fail_mode=body.fail_mode), timeout_ms=50.0, max_retries=2)
        if body.stream:
            try:
                chunks = list(svc.stream(GenerateRequest(body.prompt, body.max_tokens, True)))
            except ValueError as exc:
                raise HTTPException(status_code=400, detail=str(exc)) from exc
            except ConnectionError as exc:
                raise HTTPException(status_code=502, detail=f"stream_failure: {exc}") from exc
            return {"ok": True, "text": "".join(chunks).strip(), "streamed": True}

        result = svc.generate(GenerateRequest(body.prompt, body.max_tokens, False))
        status = 200 if result.ok else (400 if result.error_class == "validation" else 502)
        payload = {
            "ok": result.ok,
            "text": result.text,
            "error": result.error,
            "error_class": result.error_class,
            "attempts": result.attempts,
            "latency_ms": result.latency_ms,
            "tokens_in": result.tokens_in,
            "tokens_out": result.tokens_out,
            "cost_units": result.cost_units,
            "traces": result.traces,
        }
        if not result.ok and result.error_class == "validation":
            raise HTTPException(status_code=status, detail=payload)
        if not result.ok:
            raise HTTPException(status_code=status, detail=payload)
        return payload

    @app.post("/v1/generate/stream")
    def generate_stream(body: ChatBody) -> StreamingResponse:
        svc = LLMService(MockLLMProvider(fail_mode=body.fail_mode))

        def gen():
            try:
                for chunk in svc.stream(GenerateRequest(body.prompt, body.max_tokens, True)):
                    yield chunk
            except Exception as exc:  # noqa: BLE001
                yield f"\n[stream_error] {exc}"

        return StreamingResponse(gen(), media_type="text/plain")

    return app


app = create_app()
