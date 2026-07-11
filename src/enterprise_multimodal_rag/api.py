from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import MultimodalRAG
from .persistence import load_rag, save_rag

app = FastAPI(title="Enterprise Multimodal Advanced RAG")
rag = load_rag("data/rag_state.json")


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


class SearchResult(BaseModel):
    text: str
    media_path: str | None = None
    metadata: dict


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(Path(__file__).resolve().parents[2] / "static" / "index.html")


@app.post("/search", response_model=list[SearchResult])
def search(request: SearchRequest) -> list[SearchResult]:
    results = rag.search(request.query, top_k=request.top_k)
    save_rag(rag, "data/rag_state.json")
    return [
        SearchResult(
            text=result.text,
            media_path=result.media_path,
            metadata=result.metadata,
        )
        for result in results
    ]
