# frontend/Dockerfile

# --- Fase 1: Construcción ---
# Usamos la imagen oficial de Node.js 22
FROM node:22 AS build

# Establecemos el directorio de trabajo
WORKDIR /app

# Copiamos los archivos de configuración del proyecto y ejecutamos la instalación
COPY package*.json ./
RUN npm install

# Copiamos el resto del código del frontend
COPY . .
RUN npm run build

# --- Fase 2: Producción ---
# Usamos un servidor web Nginx, que es muy eficiente para servir archivos estáticos
FROM nginx:stable-alpine

# Copiamos solo los archivos compilados de la fase anterior a la carpeta web de Nginx
COPY --from=build /app/dist /usr/share/nginx/html

# Copiar configuración de nginx SI EXISTE
COPY nginx.conf /etc/nginx/conf.d/default.conf 2>/dev/null || echo "server { listen 80; root /usr/share/nginx/html; index index.html; location / { try_files \$uri \$uri/ /index.html; } }" > /etc/nginx/conf.d/default.conf

# El puerto 80 es el puerto por defecto de Nginx
EXPOSE 80

# Health check
HEALTHCHECK --interval=30s --timeout=3s \
  CMD wget --quiet --tries=1 --spider http://localhost:80 || exit 1

# Comando para iniciar el servidor Nginx
CMD ["nginx", "-g", "daemon off;"]