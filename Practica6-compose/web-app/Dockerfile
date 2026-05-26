FROM python:3.11-slim

LABEL maintainer="DevOps Student"
LABEL description="Practica 6 - Web App que se conecta a Postgres"

ENV PYTHONUNBUFFERED=1
ENV PORT=5000

WORKDIR /app

RUN groupadd -g 10001 webgroup && \
    useradd -u 10001 -g webgroup -m -s /bin/bash webuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R webuser:webgroup /app

# Instalar cliente psql para debug (opcional)
RUN apt-get update && apt-get install -y --no-install-recommends postgresql-client && \
    rm -rf /var/lib/apt/lists/*

EXPOSE 5000

USER webuser

CMD ["python", "app.py"]
