# Build stage
FROM node:20-alpine AS builder

WORKDIR /app

# Copiar arquivos de dependências
COPY package*.json ./

# Instalar dependências (npm install é mais tolerante que npm ci)
RUN npm install --legacy-peer-deps

# Copiar código fonte
COPY . .

# Build da aplicação para produção
RUN npm run build -- --configuration production

# Production stage - Nginx
FROM nginx:alpine

# Copiar arquivos buildados (Angular 18 build output está em browser/)
COPY --from=builder /app/dist/fuse/browser /usr/share/nginx/html

# Copiar configuração customizada do Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expor porta
EXPOSE 80

# Comando de inicialização
CMD ["nginx", "-g", "daemon off;"]
