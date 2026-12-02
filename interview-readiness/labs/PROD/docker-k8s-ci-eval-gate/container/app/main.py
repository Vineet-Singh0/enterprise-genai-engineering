"""Minimal stand-in app for packaging demos (not a full LAB-07 copy)."""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(title="lab11-serving-edge-stub")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readyz")
def readyz() -> dict[str, str]:
    return {"status": "ready"}
