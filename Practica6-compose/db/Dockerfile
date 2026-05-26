FROM postgres:16-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 6 - Base de datos Postgres para Compose"

COPY init.sql /docker-entrypoint-initdb.d/init.sql

VOLUME ["/var/lib/postgresql/data"]
EXPOSE 5432
