# No es obligatorio, pero creamos un Dockerfile
# para documentar/configurar la imagen Postgres
FROM postgres:16-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 5 - PostgreSQL con persistencia y datos iniciales"

# Copiar script de inicializacion
# Los scripts en /docker-entrypoint-initdb.d/ se ejecutan
# automaticamente la primera vez que se levanta el contenedor
COPY init.sql /docker-entrypoint-initdb.d/init.sql

# Variables de entorno obligatorias (se definen en tiempo de ejecucion)
# POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB

# Volumen para persistencia (datos fuera del contenedor)
VOLUME ["/var/lib/postgresql/data"]

# Puerto por defecto de PostgreSQL
EXPOSE 5432
