FROM python:3.11-slim

LABEL maintainer="DevOps Student"
LABEL description="Practica 3 - Flask con variables de entorno y redes"

ENV PYTHONUNBUFFERED=1
ENV PORT=5000
ENV FLASK_DEBUG=0
ENV APP_NAME=Practica3-Flask
ENV APP_VERSION=1.0.0

WORKDIR /app

RUN groupadd -g 10001 flaskgroup && \
    useradd -u 10001 -g flaskgroup -m -s /bin/bash flaskuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R flaskuser:flaskgroup /app

EXPOSE 5000

USER flaskuser

CMD ["python", "app.py"]
