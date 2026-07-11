from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional
from uuid import uuid4


@dataclass
class Document:
    text: str
    media_path: Optional[str] = None
    metadata: dict = field(default_factory=dict)
    concepts: List[str] = field(default_factory=list)
    id: str = field(default_factory=lambda: str(uuid4()))


class MultimodalRAG:
    def __init__(self) -> None:
        self._documents: List[Document] = []
        self._graph: dict[str, set[str]] = {}

    def ingest_document(self, document: Document) -> None:
        self._documents.append(document)
        self._graph.setdefault(document.id, set())

    def connect_documents(self, left: Document, right: Document) -> None:
        self._graph.setdefault(left.id, set()).add(right.id)
        self._graph.setdefault(right.id, set()).add(left.id)

    def ingest_file(self, path: str | Path, media_path: Optional[str] = None, metadata: Optional[dict] = None) -> Document:
        file_path = Path(path)
        text = file_path.read_text(encoding="utf-8")
        document = Document(
            text=text,
            media_path=str(media_path) if media_path else None,
            metadata=dict(metadata or {}),
        )
        self.ingest_document(document)
        return document

    def search(self, query: str, top_k: int = 3) -> List[Document]:
        query_terms = set(query.lower().split())
        document_lookup = {document.id: document for document in self._documents}
        scored: list[tuple[float, Document]] = []
        direct_scores: dict[str, float] = {}

        for document in self._documents:
            text = document.text.lower()
            text_terms = set(text.split())
            concept_terms = {concept.lower() for concept in document.concepts}
            overlap = len(query_terms & text_terms)
            concept_overlap = len(query_terms & concept_terms)
            if overlap == 0 and concept_overlap == 0:
                continue

            base_score = overlap + concept_overlap
            exact_phrase = 1.0 if query.lower() in text else 0.0
            score = base_score + exact_phrase
            direct_scores[document.id] = score
            scored.append((score, document))

        for document in self._documents:
            if document.id not in direct_scores:
                continue

            for linked_id in self._graph.get(document.id, set()):
                linked_document = document_lookup.get(linked_id)
                if linked_document is None or linked_document.id in direct_scores:
                    continue

                connected_score = direct_scores[document.id] - 0.1
                scored.append((connected_score, linked_document))
                direct_scores[linked_document.id] = connected_score

        scored.sort(key=lambda item: item[0], reverse=True)
        return [doc for _, doc in scored[:top_k]]
