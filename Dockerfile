FROM python:3.12-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:0.11.15 /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./
ENV UV_NO_DEV=1
RUN uv sync --locked

COPY . .

CMD ["uv", "run", "fastapi", "run", "main.py", "--port", "8000"]
