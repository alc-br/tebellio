# Build stage
FROM node:20-alpine AS builder

WORKDIR /app

# Copiar arquivos de dependências
COPY package*.json ./
COPY prisma ./prisma/

# Remover package-lock.json para evitar conflitos e instalar dependências
RUN rm -f package-lock.json && npm install --legacy-peer-deps

# Copiar código fonte
COPY . .

# Gerar Prisma Client
RUN npx prisma generate

# Build da aplicação
RUN npm run build

# Production stage
FROM node:20-alpine

WORKDIR /app

# Instalar apenas dependências de produção
COPY package*.json ./
RUN rm -f package-lock.json && npm install --production --legacy-peer-deps

# Copiar Prisma
COPY --from=builder /app/prisma ./prisma
COPY --from=builder /app/node_modules/.prisma ./node_modules/.prisma

# Copiar build
COPY --from=builder /app/dist ./dist

# Expor porta
EXPOSE 3000

# Comando de inicialização
CMD ["node", "dist/src/main"]
