# GED Notarial SaaS - Guia de Deploy em Produção

## 📋 Índice

- [Pré-requisitos](#pré-requisitos)
- [Setup Inicial do Servidor](#setup-inicial-do-servidor)
- [Deploy da Aplicação](#deploy-da-aplicação)
- [Configuração SSL](#configuração-ssl)
- [Manutenção](#manutenção)
- [Troubleshooting](#troubleshooting)

## 🔧 Pré-requisitos

### Servidor VPS
- **Provedor:** Contabo
- **IP:** 31.220.80.40
- **OS:** Ubuntu 20.04+ / Debian 11+
- **RAM:** Mínimo 4GB
- **Disco:** Mínimo 50GB SSD
- **Usuário:** root
- **Senha:** (conforme CLAUDE.md)

### Domínio
- Domínio configurado apontando para 31.220.80.40
- Exemplo: gednotarial.com

## 🚀 Setup Inicial do Servidor

### 1. Acesse o Servidor via SSH

```bash
ssh root@31.220.80.40
```

### 2. Execute o Script de Setup

```bash
# Download do script
curl -o setup-server.sh https://[SEU_REPO]/setup-server.sh

# Ou copie manualmente o arquivo .deploy/setup-server.sh

# Torne executável e execute
chmod +x setup-server.sh
./setup-server.sh
```

Este script irá:
- ✅ Atualizar o sistema operacional
- ✅ Instalar Docker e Docker Compose
- ✅ Configurar firewall (UFW)
- ✅ Instalar Fail2Ban
- ✅ Criar estrutura de diretórios
- ✅ Criar arquivo .env.prod

### 3. Configure as Variáveis de Ambiente

```bash
cd /var/www/ged-saas
nano .env.prod
```

**Variáveis CRÍTICAS que DEVEM ser alteradas:**

```env
# Database
DB_USER=geduser
DB_PASS=GERE_PASSWORD_SEGURO_AQUI
DB_NAME=ged_prod

# Redis
REDIS_PASSWORD=GERE_PASSWORD_SEGURO_AQUI

# JWT Secrets (gerar com: openssl rand -hex 32)
JWT_SECRET=GERE_JWT_SECRET_AQUI
JWT_REFRESH_SECRET=GERE_REFRESH_SECRET_AQUI

# Application
FRONTEND_URL=https://gednotarial.com
```

**Para gerar senhas seguras:**
```bash
# Gerar password aleatório
openssl rand -base64 32

# Gerar JWT secret
openssl rand -hex 32
```

## 📦 Deploy da Aplicação

### 1. Clone o Repositório

```bash
cd /var/www/ged-saas
git clone [URL_DO_SEU_REPOSITORIO] .
```

### 2. Copie os Arquivos de Deploy

```bash
# Copiar docker-compose de produção
cp .deploy/docker-compose.prod.yml docker-compose.yml

# Copiar configuração do Nginx
cp .deploy/nginx.conf nginx.conf

# Copiar variáveis de ambiente
cp .env.prod .env
```

### 3. Faça o Build e Deploy

```bash
# Build das imagens Docker
docker-compose build

# Inicie os containers
docker-compose up -d

# Verifique o status
docker-compose ps
```

### 4. Aguarde e Verifique os Logs

```bash
# Logs do backend
docker-compose logs -f backend

# Logs do frontend
docker-compose logs -f frontend

# Logs de todos os serviços
docker-compose logs -f
```

### 5. Teste a Aplicação

```bash
# Teste o backend
curl http://localhost:3000

# Teste o frontend
curl http://localhost
```

## 🔒 Configuração SSL (HTTPS)

### 1. Instale o Certbot

```bash
apt-get install -y certbot python3-certbot-nginx
```

### 2. Obtenha o Certificado SSL

```bash
# Pare o nginx temporariamente
docker-compose stop nginx

# Obtenha o certificado
certbot certonly --standalone -d gednotarial.com -d www.gednotarial.com

# Certificados estarão em:
# /etc/letsencrypt/live/gednotarial.com/fullchain.pem
# /etc/letsencrypt/live/gednotarial.com/privkey.pem
```

### 3. Configure o Docker Compose para usar SSL

Edite `docker-compose.yml` e adicione os volumes do SSL:

```yaml
nginx:
  image: nginx:alpine
  container_name: ged_nginx
  ports:
    - "80:80"
    - "443:443"
  volumes:
    - ./nginx.conf:/etc/nginx/nginx.conf:ro
    - /etc/letsencrypt:/etc/nginx/ssl:ro  # ← Adicione esta linha
  # ...resto da configuração
```

### 4. Atualize o Nginx.conf

Descomente as linhas de SSL em `.deploy/nginx.conf`:

```nginx
# Descomente estas linhas:
ssl_certificate /etc/nginx/ssl/live/gednotarial.com/fullchain.pem;
ssl_certificate_key /etc/nginx/ssl/live/gednotarial.com/privkey.pem;
```

### 5. Reinicie o Nginx

```bash
docker-compose restart nginx
```

### 6. Configure Renovação Automática

```bash
# Teste a renovação
certbot renew --dry-run

# Adicione ao cron para renovação automática
echo "0 0 * * 0 certbot renew --quiet && docker-compose restart nginx" | crontab -
```

## 🔄 Manutenção

### Deploy de Atualizações

Crie um script `deploy.sh`:

```bash
#!/bin/bash
set -e

echo "🚀 Fazendo deploy do GED Notarial SaaS..."

# Pull do código atualizado
git pull origin main

# Rebuild e restart dos containers
docker-compose down
docker-compose build
docker-compose up -d

# Aguardar containers iniciarem
sleep 10

# Verificar status
docker-compose ps

echo "✅ Deploy concluído!"
```

```bash
chmod +x deploy.sh
./deploy.sh
```

### Backup do Banco de Dados

```bash
# Criar backup
docker exec ged_db_prod pg_dump -U geduser ged_prod > backup_$(date +%Y%m%d).sql

# Restaurar backup
docker exec -i ged_db_prod psql -U geduser ged_prod < backup_20250101.sql
```

### Visualizar Logs

```bash
# Logs em tempo real
docker-compose logs -f

# Últimas 100 linhas
docker-compose logs --tail=100

# Logs de um serviço específico
docker-compose logs -f backend
docker-compose logs -f postgres
```

### Monitorar Recursos

```bash
# Status dos containers
docker-compose ps

# Uso de recursos
docker stats

# Espaço em disco
df -h
```

## 🐛 Troubleshooting

### Container não inicia

```bash
# Verificar logs do container
docker-compose logs [nome-do-servico]

# Verificar se as portas estão em uso
netstat -tulpn | grep LISTEN

# Reiniciar um serviço específico
docker-compose restart [nome-do-servico]
```

### Erro de conexão com banco de dados

```bash
# Verificar se o PostgreSQL está rodando
docker-compose ps postgres

# Testar conexão
docker exec -it ged_db_prod psql -U geduser -d ged_prod

# Verificar logs do PostgreSQL
docker-compose logs postgres
```

### Frontend não carrega

```bash
# Verificar se o Nginx está rodando
docker-compose ps nginx

# Testar configuração do Nginx
docker-compose exec nginx nginx -t

# Recarregar configuração do Nginx
docker-compose exec nginx nginx -s reload
```

### Migrations não rodaram

```bash
# Rodar migrations manualmente
docker-compose exec backend npx prisma migrate deploy

# Verificar status das migrations
docker-compose exec backend npx prisma migrate status
```

### Espaço em disco cheio

```bash
# Limpar imagens Docker antigas
docker system prune -a

# Limpar volumes não utilizados
docker volume prune

# Verificar espaço
df -h
```

## 📊 Monitoramento

### Health Checks

A aplicação expõe um endpoint de health check:

```bash
curl http://localhost:3000/health
```

### Logs Estruturados

Os logs estão em formato JSON estruturado. Para visualizar:

```bash
# Ver logs formatados
docker-compose logs backend | jq '.'
```

## 🔐 Segurança

### Checklist de Segurança

- [ ] Firewall (UFW) configurado
- [ ] Fail2Ban ativo
- [ ] SSL/TLS configurado (HTTPS)
- [ ] Senhas fortes nas variáveis de ambiente
- [ ] JWT secrets únicos
- [ ] Backups automáticos configurados
- [ ] Atualizações de segurança do sistema
- [ ] Redis protegido com senha
- [ ] PostgreSQL sem acesso externo

### Atualizar Sistema Operacional

```bash
# Atualizar pacotes
apt-get update
apt-get upgrade -y

# Reiniciar se necessário
reboot
```

## 📞 Suporte

Para problemas ou dúvidas:
- **Email:** anderson@gednotarial.com
- **Servidor:** root@31.220.80.40

---

**Última Atualização:** 2025-12-02
**Versão:** 1.0
**Autor:** Anderson Luiz Chipak
