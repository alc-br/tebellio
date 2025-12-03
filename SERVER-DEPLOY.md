# 🚀 Como Rodar no Servidor (VPS 31.220.80.40)

## Guia Rápido - 3 Passos

### 📋 Pré-requisitos

- ✅ Acesso SSH ao servidor: `ssh root@31.220.80.40`
- ✅ Senha: (conforme CLAUDE.md)

---

## 🎯 OPÇÃO 1: Deploy Automatizado (Recomendado)

Use o script `deploy-to-server.sh` para fazer tudo automaticamente:

```bash
# No seu Mac (pasta do projeto)
./deploy-to-server.sh
```

Este script irá:
1. Fazer SSH no servidor
2. Criar estrutura de diretórios
3. Transferir todos os arquivos
4. Executar o setup automático
5. Iniciar o sistema

**Pronto!** Seu sistema estará rodando em http://31.220.80.40

---

## 🛠️ OPÇÃO 2: Deploy Manual

### Passo 1: Preparar o Servidor (Apenas primeira vez)

```bash
# 1. Fazer SSH no servidor
ssh root@31.220.80.40

# 2. Instalar dependências
curl -fsSL https://get.docker.com | sh
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# 3. Configurar firewall
apt-get update
apt-get install -y ufw
ufw allow ssh
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

# 4. Criar diretório do projeto
mkdir -p /var/www/ged-saas
cd /var/www/ged-saas
```

### Passo 2: Transferir Arquivos

**No seu Mac:**

```bash
# Comprimir projeto (excluindo node_modules e .git)
cd /Users/alc/Documents/Projetos/GED
tar --exclude='node_modules' \
    --exclude='.git' \
    --exclude='.temp' \
    --exclude='system/backend/node_modules' \
    --exclude='system/frontend/node_modules' \
    -czf ged-saas.tar.gz .

# Transferir para o servidor
scp ged-saas.tar.gz root@31.220.80.40:/var/www/ged-saas/

# Limpar arquivo local
rm ged-saas.tar.gz
```

**No servidor:**

```bash
# Extrair arquivos
cd /var/www/ged-saas
tar -xzf ged-saas.tar.gz
rm ged-saas.tar.gz
```

### Passo 3: Configurar e Iniciar

```bash
# 1. Criar .env.prod
cd /var/www/ged-saas
cat > .env.prod << 'EOF'
NODE_ENV=production

# Database
DB_USER=geduser
DB_PASS=$(openssl rand -base64 32)
DB_HOST=postgres
DB_PORT=5432
DB_NAME=ged_prod

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=$(openssl rand -base64 32)

# JWT (gerar com: openssl rand -hex 32)
JWT_SECRET=$(openssl rand -hex 32)
JWT_REFRESH_SECRET=$(openssl rand -hex 32)

# Application
PORT=3000
FRONTEND_URL=http://31.220.80.40

# Database URL
DATABASE_URL=postgresql://${DB_USER}:${DB_PASS}@${DB_HOST}:${DB_PORT}/${DB_NAME}?schema=public
EOF

# 2. IMPORTANTE: Editar .env.prod e substituir $(openssl...) por valores reais
nano .env.prod

# 3. Executar script de produção
python3 run-server.py
```

---

## 📍 URLs do Sistema em Produção

Após o deploy, acesse:

| Serviço | URL |
|---------|-----|
| **Frontend** | http://31.220.80.40 |
| **Backend API** | http://31.220.80.40/api |
| **Swagger Docs** | http://31.220.80.40/api/docs |

---

## 🔧 Comandos Úteis no Servidor

### Ver Status dos Containers

```bash
cd /var/www/ged-saas
docker-compose -f .deploy/docker-compose.prod.yml ps
```

### Ver Logs

```bash
# Todos os logs
docker-compose -f .deploy/docker-compose.prod.yml logs -f

# Apenas backend
docker-compose -f .deploy/docker-compose.prod.yml logs -f backend

# Apenas frontend
docker-compose -f .deploy/docker-compose.prod.yml logs -f frontend

# Últimas 100 linhas
docker-compose -f .deploy/docker-compose.prod.yml logs --tail=100
```

### Reiniciar Serviços

```bash
# Reiniciar tudo
docker-compose -f .deploy/docker-compose.prod.yml restart

# Reiniciar apenas backend
docker-compose -f .deploy/docker-compose.prod.yml restart backend

# Reiniciar apenas nginx
docker-compose -f .deploy/docker-compose.prod.yml restart nginx
```

### Parar Sistema

```bash
docker-compose -f .deploy/docker-compose.prod.yml down
```

### Atualizar Sistema (novo deploy)

```bash
# Opção 1: Usar script
python3 run-server.py

# Opção 2: Manual
git pull origin main
docker-compose -f .deploy/docker-compose.prod.yml down
docker-compose -f .deploy/docker-compose.prod.yml build
docker-compose -f .deploy/docker-compose.prod.yml up -d
```

---

## 🔒 Configurar HTTPS (SSL)

### Instalar Certbot

```bash
apt-get install -y certbot python3-certbot-nginx
```

### Obter Certificado SSL

```bash
# Parar nginx temporariamente
docker-compose -f .deploy/docker-compose.prod.yml stop nginx

# Obter certificado (substitua pelo seu domínio)
certbot certonly --standalone -d gednotarial.com -d www.gednotarial.com

# Os certificados estarão em:
# /etc/letsencrypt/live/gednotarial.com/fullchain.pem
# /etc/letsencrypt/live/gednotarial.com/privkey.pem
```

### Configurar Nginx para usar SSL

Edite `.deploy/nginx.conf` e descomente as linhas SSL:

```nginx
ssl_certificate /etc/nginx/ssl/live/gednotarial.com/fullchain.pem;
ssl_certificate_key /etc/nginx/ssl/live/gednotarial.com/privkey.pem;
```

Depois atualize o docker-compose para montar os certificados:

```yaml
nginx:
  volumes:
    - /etc/letsencrypt:/etc/nginx/ssl:ro
```

Reinicie o nginx:

```bash
docker-compose -f .deploy/docker-compose.prod.yml restart nginx
```

### Renovação Automática

```bash
# Testar renovação
certbot renew --dry-run

# Adicionar ao cron
echo "0 0 * * 0 certbot renew --quiet && docker-compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml restart nginx" | crontab -
```

---

## 💾 Backup do Banco de Dados

### Criar Backup

```bash
# Backup manual
docker exec ged_db_prod pg_dump -U geduser ged_prod > backup_$(date +%Y%m%d_%H%M%S).sql

# Compactar
gzip backup_*.sql
```

### Restaurar Backup

```bash
# Descompactar
gunzip backup_20250102_120000.sql.gz

# Restaurar
docker exec -i ged_db_prod psql -U geduser ged_prod < backup_20250102_120000.sql
```

### Backup Automático (Cron)

```bash
# Criar script de backup
cat > /usr/local/bin/backup-ged.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/var/backups/ged-saas"
mkdir -p $BACKUP_DIR
docker exec ged_db_prod pg_dump -U geduser ged_prod | gzip > $BACKUP_DIR/backup_$(date +%Y%m%d_%H%M%S).sql.gz
# Manter apenas últimos 7 dias
find $BACKUP_DIR -name "backup_*.sql.gz" -mtime +7 -delete
EOF

chmod +x /usr/local/bin/backup-ged.sh

# Adicionar ao cron (todo dia às 2h da manhã)
echo "0 2 * * * /usr/local/bin/backup-ged.sh" | crontab -
```

---

## 🐛 Troubleshooting

### Container não inicia

```bash
# Ver erro específico
docker-compose -f .deploy/docker-compose.prod.yml logs [nome-container]

# Verificar se porta está em uso
netstat -tulpn | grep :80
netstat -tulpn | grep :3000
```

### Erro de permissão

```bash
# Dar permissão ao Docker
chmod 755 /var/www/ged-saas
chown -R root:root /var/www/ged-saas
```

### Limpar tudo e recomeçar

```bash
# CUIDADO: Isso apaga TUDO (incluindo banco de dados)
docker-compose -f .deploy/docker-compose.prod.yml down -v
docker system prune -a --volumes
```

### Banco de dados não conecta

```bash
# Verificar se PostgreSQL está rodando
docker-compose -f .deploy/docker-compose.prod.yml ps postgres

# Verificar variáveis de ambiente
docker-compose -f .deploy/docker-compose.prod.yml exec backend env | grep DB_

# Testar conexão manualmente
docker exec -it ged_db_prod psql -U geduser -d ged_prod
```

---

## 📊 Monitoramento

### Uso de Recursos

```bash
# CPU e Memória dos containers
docker stats

# Espaço em disco
df -h

# Uso de disco por container
docker system df
```

### Health Check

```bash
# Verificar saúde do backend
curl http://localhost:3000/health

# Verificar frontend
curl http://localhost
```

---

## 🆘 Suporte

**Se algo der errado:**

1. Verifique os logs: `docker-compose logs -f`
2. Verifique o status: `docker-compose ps`
3. Consulte este guia
4. Consulte `.deploy/DEPLOY.md` para mais detalhes

**Contato:**
- Servidor: root@31.220.80.40
- Autor: Anderson Luiz Chipak

---

**Última Atualização:** 2025-12-02
**Versão:** 1.0
**Status:** ✅ Pronto para Produção
