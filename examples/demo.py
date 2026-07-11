from pathlib import Path

from enterprise_multimodal_rag.core import Document, MultimodalRAG


def main() -> None:
    rag = MultimodalRAG()
    rag.ingest_document(
        Document(
            text="Enterprise teams use multimodal retrieval to ground AI responses in documents and images.",
            media_path="assets/enterprise.png",
            metadata={"category": "overview"},
        )
    )
    rag.ingest_document(
        Document(
            text="A retrieval pipeline can combine text and image signals for better search quality.",
            media_path="assets/pipeline.png",
            metadata={"category": "architecture"},
        )
    )

    results = rag.search("multimodal retrieval", top_k=1)
    print(results[0].text)


if __name__ == "__main__":
    main()
