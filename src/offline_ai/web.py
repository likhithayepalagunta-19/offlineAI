import os
import sqlite3
from contextlib import asynccontextmanager, closing
from pathlib import Path
from urllib.error import URLError

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from offline_ai.answers import answer_question
from offline_ai.eligibility import exam_attendance
from offline_ai.inference import embed
from offline_ai.ingest import INDEX, PDF, verify_source
from offline_ai.retrieval import build, build_embeddings

HYBRID = os.getenv("OFFLINE_AI_HYBRID") == "1"


@asynccontextmanager
async def lifespan(app):
    verify_source()
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(INDEX)) as db:
        if db.execute("PRAGMA user_version").fetchone()[0] != 1:
            build(db)
            db.execute("PRAGMA user_version = 1")
        has_embeddings = db.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'embeddings'"
        ).fetchone()
        if HYBRID and not has_embeddings:
            build_embeddings(db, embed)
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


class Attendance(BaseModel):
    attendance: float | None = Field(default=None, ge=0, le=100)
    condonation: str = Field(default="unknown", pattern="^(granted|denied|unknown)$")


@app.post("/eligibility")
def eligibility(body: Attendance):
    return exam_attendance(body.attendance, body.condonation)


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("static") / "index.html")


@app.get("/source.pdf")
def source():
    return FileResponse(PDF, media_type="application/pdf")


@app.post("/answer")
def answer(body: Question):
    if not body.question.strip():
        raise HTTPException(422, "Enter a question.")
    try:
        return answer_question(body.question, HYBRID)
    except (URLError, TimeoutError) as error:
        raise HTTPException(503, "The local model is unavailable or timed out.") from error


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8080)
