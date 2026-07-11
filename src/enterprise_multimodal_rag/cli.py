from __future__ import annotations

import argparse
from pathlib import Path

from .core import MultimodalRAG


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple multimodal RAG demo")
    parser.add_argument("query", help="Search query")
    parser.add_argument("paths", nargs="*", help="Files to ingest before searching")
    args = parser.parse_args()

    rag = MultimodalRAG()
    for path in args.paths or []:
        rag.ingest_file(Path(path))

    results = rag.search(args.query, top_k=3)
    for index, result in enumerate(results, 1):
        print(f"{index}. {result.text}")


if __name__ == "__main__":
    main()
