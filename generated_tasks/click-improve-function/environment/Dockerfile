
FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir click==8.3.1 pytest==8.4.1

COPY examples/ /app/examples/

ENV PYTHONPATH=/app
