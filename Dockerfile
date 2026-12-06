FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml server.py ./
RUN pip install --no-cache-dir httpx>=0.27.0

ENTRYPOINT ["python3", "server.py"]
