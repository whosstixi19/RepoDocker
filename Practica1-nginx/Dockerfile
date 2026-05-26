# Imagen base oficial de Nginx sobre Alpine Linux (ultraligera ~23MB)
FROM nginx:alpine

# Metadatos del mantenedor
LABEL maintainer="DevOps Student"
LABEL description="Practica 1 - Servidor estatico con Nginx"

# Copiar nuestro index.html al directorio por defecto de Nginx
COPY index.html /usr/share/nginx/html/index.html

# Nginx expone el puerto 80 por defecto (documentado)
EXPOSE 80

# CMD ya viene definido en la imagen base (nginx -g daemon off)
