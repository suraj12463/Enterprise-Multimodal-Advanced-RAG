# Enterprise-Multimodal-Advanced-RAG

A lightweight multimodal RAG starter that can ingest text documents from disk, search them by keyword, and expose a simple API plus browser UI.

It also includes a novel knowledge-graph layer that links related documents so retrieval can surface connected material beyond simple keyword overlap.

## Quick start

1. Install the package in editable mode:
   ```bash
   python -m pip install -e .
   ```
2. Run the CLI with one or more text files:
   ```bash
   enterprise-multimodal-rag "enterprise workflows" notes.txt docs/brief.txt
   ```

## Demo

Run the example script with:

```bash
PYTHONPATH=src python examples/demo.py
```

## API

Start the FastAPI server with:

```bash
PYTHONPATH=src uvicorn enterprise_multimodal_rag.api:app --reload
```

Then open http://127.0.0.1:8000/docs for the API docs, or http://127.0.0.1:8000/ for the simple search UI.

For a one-command local launch, you can also run:

```bash
bash start.sh
```

## Docker

Build and run the app in a container with:

```bash
docker build -t enterprise-multimodal-rag .
docker run -p 8000:8000 enterprise-multimodal-rag
```

Or use Docker Compose:

```bash
docker compose up --build
```

Then open http://127.0.0.1:8000/.

## Testing

Run the test suite with:

```bash
pytest -q
```

GitHub Actions also runs the same checks automatically for pushes and pull requests.

For release preparation, see [CHANGELOG.md](CHANGELOG.md) and [RELEASE.md](RELEASE.md).

For contribution guidelines, see [CONTRIBUTING.md](CONTRIBUTING.md).
