FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src
COPY examples ./examples
COPY static ./static
COPY tests ./tests

RUN pip install --no-cache-dir -e .

EXPOSE 8000

CMD ["bash", "start.sh"]
