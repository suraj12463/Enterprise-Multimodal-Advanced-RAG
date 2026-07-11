from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .core import Document, MultimodalRAG


def save_rag(rag: MultimodalRAG, path: str | Path) -> None:
    payload = {
        "documents": [
            {
                "id": document.id,
                "text": document.text,
                "media_path": document.media_path,
                "metadata": document.metadata,
                "concepts": document.concepts,
            }
            for document in rag._documents
        ],
        "graph": {document_id: sorted(linked_ids) for document_id, linked_ids in rag._graph.items()},
    }
    Path(path).write_text(json.dumps(payload, indent=2), encoding="utf-8")


def load_rag(path: str | Path) -> MultimodalRAG:
    file_path = Path(path)
    if not file_path.exists():
        return MultimodalRAG()

    payload = json.loads(file_path.read_text(encoding="utf-8"))
    rag = MultimodalRAG()
    for raw_document in payload.get("documents", []):
        document = Document(
            text=raw_document["text"],
            media_path=raw_document.get("media_path"),
            metadata=raw_document.get("metadata", {}),
            concepts=raw_document.get("concepts", []),
            id=raw_document.get("id", str(len(rag._documents))),
        )
        rag.ingest_document(document)

    for document_id, linked_ids in payload.get("graph", {}).items():
        document = next((item for item in rag._documents if item.id == document_id), None)
        if document is None:
            continue
        for linked_id in linked_ids:
            linked_document = next((item for item in rag._documents if item.id == linked_id), None)
            if linked_document is not None:
                rag.connect_documents(document, linked_document)
    return rag
