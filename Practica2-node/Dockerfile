# Imagen base oficial de Node.js (version LTS sobre Alpine)
FROM node:20-alpine

LABEL maintainer="DevOps Student"
LABEL description="Practica 2 - Node.js con optimizacion de capas de cache"

WORKDIR /app

# PASO 1: Copiar SOLO package.json y hacer npm install
# → Esto aprovecha la cache: si solo cambias server.js, npm install se reusa
COPY package.json ./
RUN npm install

# PASO 2: Copiar el resto del codigo fuente
COPY . .

# Puerto donde escucha Express
EXPOSE 3000

# Usuario no-root para seguridad (node viene predefinido en node:alpine)
USER node

CMD ["node", "server.js"]
