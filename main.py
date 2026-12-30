from typing import List, Optional
from uuid import uuid4

from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel, Field

from app.analytics import analyze_text, batch_analyze
from app.config import settings
from app.evaluation import evaluate_sentiment
from app.logging_config import configure_logging

configure_logging(level=settings.log_level)

app = FastAPI(title=settings.app_name, version=settings.version)
_REQUEST_COUNTER = 0


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1)
    include_tokens: bool = True
    use_hf: bool = False


class BatchAnalyzeRequest(BaseModel):
    texts: List[str] = Field(..., min_length=1)
    include_tokens: bool = False


class EvalSample(BaseModel):
    text: str = Field(..., min_length=1)
    expected_label: str = Field(..., pattern="^(positive|negative|neutral)$")


class EvaluateRequest(BaseModel):
    samples: List[EvalSample] = Field(..., min_length=1)


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    global _REQUEST_COUNTER
    _REQUEST_COUNTER += 1
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.version,
        "env": settings.env,
    }


@app.get("/metrics")
def metrics() -> dict:
    return {
        "requests_total": _REQUEST_COUNTER,
        "max_text_length": settings.max_text_length,
        "max_batch_size": settings.max_batch_size,
        "hf_enabled": settings.use_hf,
    }


@app.post("/analyze")
def analyze(payload: AnalyzeRequest) -> dict:
    if len(payload.text) > settings.max_text_length:
        raise HTTPException(status_code=413, detail="Text exceeds max length.")
    return analyze_text(payload.text, include_tokens=payload.include_tokens)


@app.post("/batch-analyze")
def analyze_batch(payload: BatchAnalyzeRequest) -> dict:
    if len(payload.texts) > settings.max_batch_size:
        raise HTTPException(status_code=413, detail="Batch size exceeds max limit.")
    for item in payload.texts:
        if len(item) > settings.max_text_length:
            raise HTTPException(status_code=413, detail="An item exceeds max length.")
    return batch_analyze(payload.texts, include_tokens=payload.include_tokens)


@app.post("/evaluate")
def evaluate(
    payload: EvaluateRequest,
    x_api_key: Optional[str] = Header(default=None),
) -> dict:
    if not settings.allow_unauth_eval:
        if not settings.eval_api_key or x_api_key != settings.eval_api_key:
            raise HTTPException(status_code=401, detail="Unauthorized evaluation request.")
    rows = [{"text": s.text, "expected_label": s.expected_label} for s in payload.samples]
    return evaluate_sentiment(rows)
