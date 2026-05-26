# ============================================
# ETAPA 1: BUILDER - Compila el binario Go
# ============================================
FROM golang:1.22-alpine AS builder

LABEL maintainer="DevOps Student"
LABEL description="Practica 4 - Multi-stage Build en Go (etapa builder)"

WORKDIR /build

# Copiar modulos y descargar dependencias (cache)
COPY go.mod ./
RUN go mod download

# Copiar fuente y compilar binario estatico
COPY main.go ./
RUN CGO_ENABLED=0 GOOS=linux go build -o /build/server main.go

# ============================================
# ETAPA 2: IMAGEN FINAL (ultra-ligera)
# ============================================
FROM alpine:latest

LABEL maintainer="DevOps Student"
LABEL description="Practica 4 - Multi-stage Build en Go (imagen final)"

# Certificados CA para peticiones HTTPS (opcional pero recomendado)
RUN apk add --no-cache ca-certificates

# Copiar SOLO el binario compilado de la etapa builder
COPY --from=builder /build/server /server

# Puerto del microservicio
EXPOSE 8080

# Usuario no-root
RUN adduser -D -u 10001 appuser
USER appuser

CMD ["/server"]
