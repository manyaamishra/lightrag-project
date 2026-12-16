from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.rag_engine import insert_text, query_text, close_rag

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await close_rag()

app = FastAPI(title="Local LightRAG API", lifespan=lifespan)

class IngestRequest(BaseModel):
    text: str = Field(min_length=1)

class QueryRequest(BaseModel):
    question: str = Field(min_length=1)
    mode: str = "hybrid"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ingest")
async def ingest(body: IngestRequest):
    try:
        await insert_text(body.text)
        return {"status": "ingested"}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/query")
async def query(body: QueryRequest):
    if body.mode not in {"naive", "local", "global", "hybrid"}:
        raise HTTPException(status_code=400, detail="Unsupported query mode")
    try:
        answer = await query_text(body.question, body.mode)
        return {"answer": answer, "mode": body.mode}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
