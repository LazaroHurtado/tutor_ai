# syntax=docker/dockerfile:1.7
FROM python:3.10-slim AS base

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates build-essential \
 && rm -rf /var/lib/apt/lists/*

ARG APP_USER=app
RUN useradd -m ${APP_USER}
WORKDIR /app

COPY pyproject.toml config.yml /app/
COPY app /app/app
RUN pip install --upgrade pip \
    && pip install .

USER ${APP_USER}

ENV CONFIG_YAML=/app/config.yml

EXPOSE 6465

CMD ["uvicorn", "app.main:app", "--port", "6465"]