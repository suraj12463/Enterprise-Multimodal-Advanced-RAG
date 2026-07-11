from pathlib import Path
import sys

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from enterprise_multimodal_rag.api import app
from enterprise_multimodal_rag.core import Document, MultimodalRAG
from enterprise_multimodal_rag.persistence import load_rag, save_rag


def test_retrieval_returns_relevant_documents():
    rag = MultimodalRAG()
    rag.ingest_document(
        Document(
            text="Quarterly revenue grew by 18% in the enterprise segment.",
            media_path="assets/enterprise-report.png",
            metadata={"category": "finance"},
        )
    )
    rag.ingest_document(
        Document(
            text="The engineering team shipped a new multimodal search experience.",
            media_path="assets/architecture.png",
            metadata={"category": "product"},
        )
    )

    results = rag.search("enterprise revenue", top_k=1)

    assert len(results) == 1
    assert "enterprise" in results[0].text.lower()
    assert results[0].metadata["category"] == "finance"


def test_ingest_file_reads_content_from_disk(tmp_path):
    source = tmp_path / "notes.txt"
    source.write_text("AI assistants improve enterprise workflows", encoding="utf-8")

    rag = MultimodalRAG()
    rag.ingest_file(source, media_path="assets/notes.png", metadata={"source": "file"})

    results = rag.search("enterprise workflows", top_k=1)

    assert len(results) == 1
    assert results[0].text == "AI assistants improve enterprise workflows"
    assert results[0].metadata["source"] == "file"


def test_root_route_serves_frontend_page():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert "Enterprise Multimodal RAG" in response.text


def test_graph_structure_enriches_search_results():
    rag = MultimodalRAG()
    planning_doc = Document(text="Revenue planning is essential", concepts=["revenue", "planning"])
    operations_doc = Document(text="Operations for the quarter", concepts=["operations"])

    rag.ingest_document(planning_doc)
    rag.ingest_document(operations_doc)
    rag.connect_documents(planning_doc, operations_doc)

    results = rag.search("revenue", top_k=2)

    assert [result.id for result in results[:2]] == [planning_doc.id, operations_doc.id]


def test_persistence_round_trip(tmp_path):
    rag = MultimodalRAG()
    rag.ingest_document(Document(text="Persisted knowledge", metadata={"source": "test"}))

    state_path = tmp_path / "state.json"
    save_rag(rag, state_path)
    reloaded = load_rag(state_path)

    assert len(reloaded._documents) == 1
    assert reloaded._documents[0].text == "Persisted knowledge"
    assert reloaded._documents[0].metadata["source"] == "test"
