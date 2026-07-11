#!/bin/bash
set -e

PYTHONPATH=src uvicorn enterprise_multimodal_rag.api:app --host 0.0.0.0 --port 8000
