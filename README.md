# Guia de Laboratorio: 6 Practicas Progresivas de Docker

Estructura de carpetas:

```
Practicas SD/
├── README.md                 ← Esta guia completa
├── Practica1-nginx/          ← Nivel: Basico
├── Practica2-node/           ← Nivel: Basico-Intermedio
├── Practica3-flask/          ← Nivel: Intermedio
├── Practica4-go/             ← Nivel: Intermedio-Avanzado
├── Practica5-postgres/       ← Nivel: Intermedio
└── Practica6-compose/        ← Nivel: Avanzado
```

---

## REFERENCIA: DESGLOSE DE COMANDOS DOCKER

Antes de empezar, entiende qué significa **cada parte** de los comandos que usaras. Asi no los memorizas, los entiendes.

---

### `docker build` — Construir una imagen

```
docker build -t <nombre>:<tag> <contexto>
```

```
Ejemplo:  docker build    -t    practica1-nginx:latest    .
          ─────────────   ───   ───────────────────────   ─
          comando         tag   nombre:version            contexto
                                                          (directorio actual)
```

| Parametro | Que es | Ejemplo |
|-----------|--------|---------|
| `-t` | **Tag**: nombre y version de la imagen | `-t mi-app:v2` |
| `contexto` | **Directorio** que Docker "empaqueta" para construir | `.` (el actual), `./subcarpeta` |
| `--no-cache` | Ignorar cache y reconstruir todo | `docker build --no-cache -t app .` |

> **Error comun**: olvidar el `.` al final. Sin el contexto, `docker build` falla.

---

### `docker run` — Crear y ejecutar un contenedor

```
docker run <opciones> <imagen>
```

```
Ejemplo:  docker run    -d    --name    nginx-p1    -p    8080:80    nginx:alpine
          ──────────   ───   ───────   ────────   ───   ────────   ────────────
          comando      detach  nombrar   nombre    puerto HOST:CONTENEDOR  imagen
```

**Opciones mas comunes:**

| Opcion | Significado | Ejemplo |
|--------|-------------|---------|
| `-d` | **Detach**: corre en segundo plano (no bloquea la terminal) | `-d` |
| `--name` | **Nombre** del contenedor (para referirte a el despues) | `--name mi-app` |
| `-p` | **Port**: mapea `puerto_host:puerto_contenedor` | `-p 8080:80` → accedes por puerto 8080 |
| `-e` | **Environment**: define variable de entorno | `-e PORT=5000` |
| `-v` | **Volume**: monta un volumen o carpeta | `-v mivol:/data` |
| `--rm` | Borra el contenedor automaticamente al detenerlo | `--rm` |

> **Regla de oro de `-p`**: el numero de la izquierda es el que pones en el navegador (`localhost:8080`), el de la derecha es el que usa la app dentro del contenedor.

---

### `docker exec` — Ejecutar comandos dentro de un contenedor VIVO

```
docker exec <opciones> <nombre_contenedor> <comando>
```

```
Ejemplo:  docker exec    -it    postgres-p5    psql -U admin -d practica5
          ──────────   ─────   ────────────   ───────────────────────────
          comando      interactivo  contenedor     comando dentro
                       + terminal
```

| Opcion | Significado |
|--------|-------------|
| `-i` | **Interactive**: mantiene STDIN abierto |
| `-t` | **TTY**: asigna una terminal virtual |
| `-it` | Ambas juntas → te permite escribir dentro del contenedor |

---

### `docker logs` — Ver salida del contenedor

```
docker logs <opciones> <nombre_contenedor>
```

```
Ejemplo:  docker logs    -f    nginx-p1
          ──────────   ────   ────────
          comando      follow (sigue en vivo)  contenedor
```

| Opcion | Significado |
|--------|-------------|
| (sin opcion) | Muestra todos los logs y termina |
| `-f` | **Follow**: mantiene la terminal abierta mostrando logs en tiempo real |
| `--tail N` | Muestra solo las ultimas N lineas |

---

### `docker compose` — Orquestar multiples contenedores

```yaml
# docker-compose.yml
services:
  web:           # ← nombre del servicio = nombre DNS para otros contenedores
    build: ./    # ← carpeta donde esta su Dockerfile
    ports:
      - "5000:5000"   # ← mismo formato que -p
    environment:       # ← mismo formato que -e
      DB_HOST: db
    depends_on:        # ← orden de inicio: db arranca antes que web
      - db
    networks:
      - mi-red
```

```
Ejemplo:  docker compose    up    -d    --build
          ─────────────   ────   ───   ───────
          comando          crear  detach  reconstruir
                           todo           imagenes
```

| Comando | Significado |
|---------|-------------|
| `up -d` | Levanta todos los servicios en segundo plano |
| `up -d --build` | Reconstruye imagenes y luego levanta todo |
| `down` | Detiene y elimina contenedores y red |
| `down -v` | Igual que down pero tambien borra volumenes |
| `logs -f` | Logs de todos los servicios en vivo |
| `ps` | Estado de todos los servicios |

---

### `docker stop / rm / rmi` — Limpiar

```
docker stop <nombre_contenedor>     → detiene un contenedor vivo
docker rm   <nombre_contenedor>     → borra un contenedor detenido
docker rmi  <nombre_imagen>         → borra una imagen
```

```
# Borrar TODO en 3 pasos:
docker stop node-p2
docker rm node-p2
docker rmi practica2-node
```

---

## PRACTICA 1: NGINX ESTATICO (Nivel: Basico)

Servir un archivo HTML estatico usando Nginx sobre Alpine.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica1-nginx/index.html`**
```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Practica 1 - Nginx</title>
</head>
<body>
    <h1>Practica 1: Nginx Estatico</h1>
    <p>Si ves esto, Nginx esta sirviendo contenido correctamente.</p>
</body>
</html>
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

Nginx es un servidor web que normalmente se instala en el sistema. Como es una practica Docker, no se prueba en local directamente. Solo verificamos que el HTML existe.

```powershell
Get-Content Practica1-nginx\index.html
```

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica1-nginx/Dockerfile`**
```dockerfile
# Imagen base oficial de Nginx sobre Alpine Linux (ultraligera ~23MB)
FROM nginx:alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 1 - Servidor estatico con Nginx"

# Copiar nuestro index.html al directorio por defecto de Nginx
COPY index.html /usr/share/nginx/html/index.html

# Nginx expone el puerto 80 por defecto (documentado)
EXPOSE 80

# CMD ya viene definido en la imagen base (nginx -g daemon off)
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica1-nginx"

# docker build -t <nombre-imagen> <contexto>
docker build -t practica1-nginx .

# docker run -d --name <nombre> -p <puerto-host>:<puerto-contenedor> <imagen>
docker run -d --name nginx-p1 -p 8080:80 practica1-nginx
#                ────────    ────────   ────────────────
#                nombre      host:8080  imagen que usamos
#                del cont.   → 80 nginx

# Probar
curl.exe http://localhost:8080

# Detener y limpiar
docker stop nginx-p1
docker rm nginx-p1
docker rmi practica1-nginx
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] Abrir `http://localhost:8080` en el navegador → debe mostrar el titulo "Practica 1: Nginx Estatico"
- [ ] Verificar logs: `docker logs nginx-p1` → debe mostrar el log de acceso de Nginx
- [ ] Verificar imagen: `docker images practica1-nginx` → el tamano debe ser ~45MB (nginx:alpine base)
- [ ] Nginx ya viene preconfigurado en la imagen base: no requiere configurar nada extra, solo copiar el HTML
- [ ] Comprobar que el contenedor esta vivo: `docker ps --filter name=nginx-p1`

---

## PRACTICA 2: NODE.JS & CAPAS DE CACHE (Nivel: Basico-Intermedio)

API Express que responde JSON, con Dockerfile optimizado para cache de capas.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica2-node/package.json`**
```json
{
  "name": "practica2-node",
  "version": "1.0.0",
  "main": "server.js",
  "dependencies": { "express": "^4.21.0" }
}
```

**`Practica2-node/server.js`**
```javascript
const express = require("express");
const app = express();
const PORT = process.env.PORT || 3000;

app.get("/", (req, res) => {
    res.json({ mensaje: "Practica 2: Node.js con Docker", status: "ok" });
});

app.get("/health", (req, res) => {
    res.json({ estado: "saludable", timestamp: new Date().toISOString() });
});

app.listen(PORT, () => {
    console.log(`Servidor corriendo en puerto ${PORT}`);
});
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica2-node"

npm install
node server.js

# En OTRA terminal:
curl.exe http://localhost:3000

# Detener con Ctrl+C
```

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica2-node/Dockerfile`**
```dockerfile
FROM node:20-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 2 - Node.js con optimizacion de capas de cache"

WORKDIR /app

# PASO 1: Copiar SOLO package.json y hacer npm install
# → Si solo cambias server.js, npm install se reusa (CACHED)
COPY package.json ./
RUN npm install

# PASO 2: Copiar el resto del codigo fuente
COPY . .

EXPOSE 3000

# Usuario no-root (node viene predefinido en node:alpine)
USER node

CMD ["node", "server.js"]
```

**`Practica2-node/.dockerignore`**
```
node_modules/
npm-debug.log
Dockerfile
.dockerignore
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica2-node"

docker build -t practica2-node .

docker run -d --name node-p2 -p 3000:3000 practica2-node
#                ────────    ────────
#                nombre      host:3000 → contenedor:3000

curl.exe http://localhost:3000
curl.exe http://localhost:3000/health

docker stop node-p2
docker rm node-p2
docker rmi practica2-node
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] `curl http://localhost:3000` → debe devolver `{"mensaje": "Practica 2: Node.js con Docker", "status": "ok"}`
- [ ] `curl http://localhost:3000/health` → debe devolver `{"estado": "saludable", "timestamp": "..."}`
- [ ] `docker logs node-p2` → debe mostrar "Servidor corriendo en puerto 3000"
- [ ] **Prueba de cache**: Modifica `server.js` (cambia el mensaje), reconstruye con `docker build -t practica2-node .` y observa que el paso `npm install` aparece como `CACHED` (no se reinstala)
- [ ] `docker images practica2-node` → ~180MB

---

## PRACTICA 3: PYTHON / FLASK & REDES INTERNAS (Nivel: Intermedio)

App Flask con variables de entorno, usuario no-root y bind a 0.0.0.0.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica3-flask/app.py`**
```python
from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_NAME = os.environ.get("APP_NAME", "Practica3-Flask")
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")

@app.route("/")
def home():
    return jsonify({
        "app": APP_NAME,
        "version": APP_VERSION,
        "mensaje": "Flask funcionando dentro de Docker"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
```

**`Practica3-flask/requirements.txt`**
```
Flask==3.0.3
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica3-flask"

python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py

# En OTRA terminal:
curl.exe http://localhost:5000

# Ctrl+C y luego: deactivate
```

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica3-flask/Dockerfile`**
```dockerfile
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
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica3-flask"

docker build -t practica3-flask .

# Basico
docker run -d --name flask-p3 -p 5000:5000 practica3-flask

# Con variables de entorno personalizadas (-e CLAVE=VALOR)
docker run -d --name flask-p3-custom -p 5001:5000 `
    -e APP_NAME="MiApp Personalizada" `
    -e APP_VERSION="2.0" `
    -e FLASK_DEBUG=1 `
    practica3-flask
#   ────────
#   La imagen que construimos arriba

curl.exe http://localhost:5000
curl.exe http://localhost:5001

docker stop flask-p3 flask-p3-custom
docker rm flask-p3 flask-p3-custom
docker rmi practica3-flask
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] `curl http://localhost:5000` → debe devolver JSON con app, version y mensaje
- [ ] `curl http://localhost:5000/health` → debe devolver `{"status": "healthy"}`
- [ ] Verificar que responde desde la IP del host (no solo localhost): `curl http://<IP-DEL-HOST>:5000` desde otro dispositivo en la misma red
- [ ] `docker logs flask-p3` → debe mostrar "Running on http://0.0.0.0:5000" (no 127.0.0.1)
- [ ] `docker inspect flask-p3 | Select-String "IPAddress"` → ver la IP interna del contenedor
- [ ] Verificar que NO ejecuta como root: `docker exec flask-p3 whoami` → debe decir `flaskuser`

---

## PRACTICA 4: MULTI-STAGE BUILD EN GO (Nivel: Intermedio-Avanzado)

Microservicio Go compilado con build multi-etapa: imagen final ultra-ligera.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica4-go/main.go`**
```go
package main

import (
	"fmt"
	"log"
	"net/http"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, `{"mensaje": "Practica 4: Multi-stage Build en Go", "status": "ok"}`)
	})
	http.HandleFunc("/health", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, `{"status": "healthy"}`)
	})
	port := ":8080"
	log.Printf("Servidor Go corriendo en puerto %s", port)
	log.Fatal(http.ListenAndServe(port, nil))
}
```

**`Practica4-go/go.mod`**
```
module practica4-go
go 1.22
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

Necesitas Go instalado en tu maquina.

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica4-go"

go run main.go

# En OTRA terminal:
curl.exe http://localhost:8080

# Ctrl+C
```

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica4-go/Dockerfile`**
```dockerfile
# ============================================
# ETAPA 1: BUILDER - Compila el binario Go
# ============================================
FROM golang:1.22-alpine AS builder

LABEL maintainer="DevOps Student"
LABEL description="Practica 4 - Multi-stage Build en Go (etapa builder)"

WORKDIR /build

COPY go.mod ./
RUN go mod download

COPY main.go ./
RUN CGO_ENABLED=0 GOOS=linux go build -o /build/server main.go

# ============================================
# ETAPA 2: IMAGEN FINAL (ultra-ligera)
# ============================================
FROM alpine:latest

LABEL maintainer="DevOps Student"
LABEL description="Practica 4 - Multi-stage Build en Go (imagen final)"

RUN apk add --no-cache ca-certificates

# Solo el binario compilado, sin Go ni compiladores
COPY --from=builder /build/server /server

EXPOSE 8080

RUN adduser -D -u 10001 appuser
USER appuser

CMD ["/server"]
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica4-go"

docker build -t practica4-go .

docker run -d --name go-p4 -p 8080:8080 practica4-go

curl.exe http://localhost:8080
curl.exe http://localhost:8080/health

docker stop go-p4
docker rm go-p4
docker rmi practica4-go
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] `curl http://localhost:8080` → debe devolver JSON con mensaje de Practica 4
- [ ] `curl http://localhost:8080/health` → debe devolver `{"status": "healthy"}`
- [ ] **Prueba reina**: `docker images practica4-go` → el tamano debe ser **menos de 30MB**. Esto demuestra la potencia del multi-stage: solo el binario compilado, sin Go ni compiladores
- [ ] Comparar con una imagen SIN multi-stage (que incluya Go): pesaria ~400MB
- [ ] `docker logs go-p4` → debe mostrar "Servidor Go corriendo en puerto :8080"
- [ ] `docker exec go-p4 whoami` → debe decir `appuser`

---

## PRACTICA 5: POSTGRESQL & VOLUMENES DE PERSISTENCIA (Nivel: Intermedio)

Base de datos Postgres con datos iniciales y persistencia.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica5-postgres/init.sql`**
```sql
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email) VALUES
    ('Alice', 'alice@example.com'),
    ('Bob', 'bob@example.com'),
    ('Charlie', 'charlie@example.com');
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

No se prueba en local. Postgres requiere instalacion completa en el sistema.

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica5-postgres/Dockerfile`**
```dockerfile
FROM postgres:16-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 5 - PostgreSQL con persistencia y datos iniciales"

# Los scripts en /docker-entrypoint-initdb.d/ se ejecutan
# automaticamente la primera vez que se levanta el contenedor
COPY init.sql /docker-entrypoint-initdb.d/init.sql

VOLUME ["/var/lib/postgresql/data"]
EXPOSE 5432
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica5-postgres"

docker build -t practica5-postgres .

# Crear volumen (se crea una sola vez y se reutiliza)
docker volume create pgdata-p5

# docker run -d --name <nombre> -e CLAVE=VALOR -v <volumen>:<ruta> -p <host>:<cont> <imagen>
docker run -d --name postgres-p5 `
    -e POSTGRES_DB=practica5 `
    -e POSTGRES_USER=admin `
    -e POSTGRES_PASSWORD=secret123 `
    -v pgdata-p5:/var/lib/postgresql/data `
    -p 5432:5432 `
    practica5-postgres

Start-Sleep -Seconds 5
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] **NO se usa navegador** (Postgres no tiene interfaz web)
- [ ] Verificar que el contenedor esta vivo: `docker ps --filter name=postgres-p5`

- [ ] **Entrar a psql dentro del contenedor**:
```powershell
# docker exec -it <contenedor> <comando>
docker exec -it postgres-p5 psql -U admin -d practica5
```
```sql
\dt              -- debe listar la tabla "usuarios"
SELECT * FROM usuarios;  -- debe mostrar Alice, Bob, Charlie
\q               -- salir de psql
```

- [ ] **PRUEBA DE FUEGO (persistencia)**:
```powershell
# 1. Insertar un dato nuevo
docker exec -it postgres-p5 psql -U admin -d practica5 -c "INSERT INTO usuarios (nombre, email) VALUES ('Diana', 'diana@example.com');"

# 2. Verificar que existe
docker exec -it postgres-p5 psql -U admin -d practica5 -c "SELECT * FROM usuarios;"

# 3. BORRAR el contenedor (los datos estan en el volumen, no en el contenedor)
docker stop postgres-p5
docker rm postgres-p5

# 4. Crear un NUEVO contenedor con el MISMO volumen
docker run -d --name postgres-p5-restaurado `
    -e POSTGRES_DB=practica5 `
    -e POSTGRES_USER=admin `
    -e POSTGRES_PASSWORD=secret123 `
    -v pgdata-p5:/var/lib/postgresql/data `
    -p 5432:5432 `
    practica5-postgres

Start-Sleep -Seconds 5

# 5. Verificar que Diana SIGUE ahi (el dato persistio en el volumen)
docker exec -it postgres-p5-restaurado psql -U admin -d practica5 -c "SELECT * FROM usuarios;"
```
→ Si ves a Diana, la persistencia funciona.

- [ ] Limpiar:
```powershell
docker stop postgres-p5-restaurado
docker rm postgres-p5-restaurado
docker volume rm pgdata-p5
docker rmi practica5-postgres
```

---

## PRACTICA 6: ORQUESTACION CON DOCKER COMPOSE (Nivel: Avanzado)

Unificar una web app (Flask) con Postgres usando docker-compose.yml.

### 1. ARCHIVOS DE CODIGO FUENTE

**`Practica6-compose/web-app/app.py`**
```python
from flask import Flask, jsonify
import psycopg2
import os, socket

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")  # "db" = nombre del servicio en compose
DB_NAME = os.environ.get("POSTGRES_DB", "practica6")
DB_USER = os.environ.get("POSTGRES_USER", "admin")
DB_PASS = os.environ.get("POSTGRES_PASSWORD", "secret123")

def get_db():
    return psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)

@app.route("/")
def home():
    return jsonify({"app": "Practica 6 - Docker Compose", "hostname": socket.gethostname(), "status": "corriendo"})

@app.route("/usuarios")
def usuarios():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, email FROM usuarios")
        rows = cur.fetchall()
        cur.close(); conn.close()
        return jsonify([{"id": r[0], "nombre": r[1], "email": r[2]} for r in rows])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health")
def health():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close(); conn.close()
        return jsonify({"status": "healthy", "db": "conectada"})
    except Exception as e:
        return jsonify({"status": "unhealthy", "db": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
```

**`Practica6-compose/web-app/requirements.txt`**
```
Flask==3.0.3
psycopg2-binary==2.9.9
```

**`Practica6-compose/db/init.sql`**
```sql
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email) VALUES
    ('Alice', 'alice@example.com'),
    ('Bob', 'bob@example.com'),
    ('Charlie', 'charlie@example.com');
```

### 2. PRUEBA EN LOCAL (PRE-DOCKER)

Se necesita Postgres instalado localmente.

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica6-compose\web-app"

python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

$env:DB_HOST="localhost"; $env:POSTGRES_DB="practica6"; $env:POSTGRES_USER="admin"; $env:POSTGRES_PASSWORD="secret123"
python app.py
```

### 3. ARCHIVOS DE CONFIGURACION DOCKER

**`Practica6-compose/docker-compose.yml`**
```yaml
services:

  web:                              # ← nombre DNS = "web" (otros servicios lo usan asi)
    build: ./web-app
    container_name: practica6-web
    ports:
      - "5000:5000"
    environment:
      DB_HOST: db                   # ← apunta al servicio "db" de abajo
      POSTGRES_DB: practica6
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: secret123
    depends_on:
      db:
        condition: service_healthy  # ← espera a que Postgres este listo
    networks:
      - practica6-net

  db:
    build: ./db
    container_name: practica6-db
    environment:
      POSTGRES_DB: practica6
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: secret123
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U admin -d practica6"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks:
      - practica6-net

volumes:
  pgdata:

networks:
  practica6-net:
    driver: bridge
```

**`Practica6-compose/db/Dockerfile`**
```dockerfile
FROM postgres:16-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 6 - Base de datos Postgres para Compose"

COPY init.sql /docker-entrypoint-initdb.d/init.sql
VOLUME ["/var/lib/postgresql/data"]
EXPOSE 5432
```

**`Practica6-compose/web-app/Dockerfile`**
```dockerfile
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

RUN apt-get update && apt-get install -y --no-install-recommends postgresql-client && \
    rm -rf /var/lib/apt/lists/*

EXPOSE 5000

USER webuser

CMD ["python", "app.py"]
```

### 4. COMANDOS DE EJECUCION DOCKER

```powershell
cd "C:\Users\tixi4\Documents\noticeboard\Practicas SD\Practica6-compose"

# Un solo comando construye las 2 imagenes y levanta los 2 contenedores
docker compose up -d --build

# Ver logs de AMBOS servicios simultaneamente
docker compose logs -f

# Probar
curl.exe http://localhost:5000
curl.exe http://localhost:5000/usuarios
curl.exe http://localhost:5000/health

docker compose ps

# Detener todo (sin borrar volumen)
docker compose down

# Detener todo y borrar volumen de datos
docker compose down -v
```

### 5. GUIA DE COMPROBACION (CHECKLIST)

- [ ] `docker compose ps` → debe mostrar dos servicios: `practica6-web` (Up) y `practica6-db` (Up)
- [ ] `curl http://localhost:5000` → debe devolver JSON con `"app": "Practica 6 - Docker Compose"`
- [ ] `curl http://localhost:5000/health` → debe devolver `{"status": "healthy", "db": "conectada"}`. Si dice `"unhealthy"`, la web no puede conectar a la BD
- [ ] `curl http://localhost:5000/usuarios` → debe devolver la lista de usuarios (Alice, Bob, Charlie) desde la BD
- [ ] **Logs en paralelo**: `docker compose logs -f` muestra logs de ambos servicios con prefijo de color
- [ ] Verificar conexion DNS: `docker exec practica6-web ping db -c 1` → debe resolver el nombre `db` a la IP del contenedor de Postgres
- [ ] Verificar `depends_on` funciona: si detienes `db` (`docker stop practica6-db`), la web debe fallar en `/health`. Al reiniciar `db`, debe recuperarse
- [ ] Limpiar: `docker compose down -v`

---

## Resumen de imagenes y puertos

| Practica | Imagen Base | Puerto | Tamano aprox |
|----------|-------------|--------|--------------|
| 1. Nginx | nginx:alpine | 8080 | ~45MB |
| 2. Node.js | node:20-alpine | 3000 | ~180MB |
| 3. Flask | python:3.11-slim | 5000 | ~130MB |
| 4. Go (multi-stage) | golang:alpine → alpine | 8080 | **~20MB** |
| 5. Postgres | postgres:16-alpine | 5432 | ~90MB |
| 6. Compose | python:3.11-slim + postgres:16-alpine | 5000 + 5432 | ~220MB total |

## Comandos utiles transversales

```powershell
# Ver contenedores corriendo
docker ps

# Ver tamano de imagenes
docker images

# Inspeccionar contenedor (IP, montajes, variables de entorno)
docker inspect <nombre-contenedor>

# Entrar a un contenedor por terminal
docker exec -it <nombre-contenedor> sh

# Ver logs en vivo
docker logs -f <nombre-contenedor>

# Ver uso de recursos (CPU, RAM, red)
docker stats

# Limpiar TODO (contenedores, imagenes, redes, volumenes)
docker system prune -a --volumes
```
"# RepoDocker" 
