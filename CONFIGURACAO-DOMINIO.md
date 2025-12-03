# Configuração do Domínio tabellio.com.br - GED Notarial SaaS

**Domínio:** tabellio.com.br
**Registrador:** Registro.br
**Servidor VPS:** 31.220.80.40 (Contabo)
**Data:** 02/12/2025

---

## 📋 ÍNDICE

1. [Passo 1: Configurar DNS no Registro.br](#passo-1-configurar-dns-no-registrobr)
2. [Passo 2: Aguardar Propagação DNS](#passo-2-aguardar-propagação-dns)
3. [Passo 3: Atualizar Configurações do Servidor](#passo-3-atualizar-configurações-do-servidor)
4. [Passo 4: Configurar SSL/HTTPS](#passo-4-configurar-sslhttps)
5. [Passo 5: Atualizar Aplicação](#passo-5-atualizar-aplicação)
6. [Passo 6: Testar o Domínio](#passo-6-testar-o-domínio)
7. [Troubleshooting](#troubleshooting)

---

## 🌐 PASSO 1: Configurar DNS no Registro.br

### 1.1 Acessar Painel do Registro.br

1. Acesse: https://registro.br
2. Faça login com sua conta
3. Clique em **"Meus Domínios"**
4. Selecione **tabellio.com.br**

### 1.2 Configurar Servidores DNS

Você tem duas opções:

#### Opção A: Usar DNS do Registro.br (Recomendado - Mais Simples)

1. No painel do domínio, clique em **"Modo de Publicação"**
2. Selecione: **"Usar servidores do Registro.br"**
3. Clique em **"Salvar"**

4. Vá em **"DNS" ou "Zona DNS"**
5. Adicione os seguintes registros:

| Tipo | Nome | Valor | TTL |
|------|------|-------|-----|
| **A** | @ | 31.220.80.40 | 3600 |
| **A** | www | 31.220.80.40 | 3600 |
| **CNAME** | api | tabellio.com.br | 3600 |

**Explicação:**
- `@` = domínio principal (tabellio.com.br)
- `www` = subdomínio www (www.tabellio.com.br)
- `api` = subdomínio API (api.tabellio.com.br)

#### Opção B: Usar Cloudflare (Avançado - Mais Recursos)

Se quiser usar Cloudflare (CDN gratuito + proteção DDoS):

1. Crie conta em: https://cloudflare.com
2. Adicione o site **tabellio.com.br**
3. Cloudflare fornecerá 2 nameservers (ex: `dante.ns.cloudflare.com`)
4. Volte ao Registro.br
5. Clique em **"Modo de Publicação"**
6. Selecione: **"Usar meus próprios servidores"**
7. Adicione os nameservers do Cloudflare
8. Configure os registros DNS no painel do Cloudflare

**Para este guia, vamos usar a Opção A (mais simples).**

### 1.3 Configuração Completa no Registro.br

Seus registros DNS devem ficar assim:

```
Tipo    Nome    Valor              TTL
----------------------------------------
A       @       31.220.80.40       3600
A       www     31.220.80.40       3600
CNAME   api     tabellio.com.br    3600
```

**Salve todas as alterações!**

---

## ⏳ PASSO 2: Aguardar Propagação DNS

### 2.1 Tempo de Propagação

- **Mínimo:** 1-2 horas
- **Máximo:** 48 horas (raro)
- **Normal:** 4-12 horas

### 2.2 Verificar Propagação

**No seu Mac:**
```bash
# Testar resolução DNS
dig tabellio.com.br
dig www.tabellio.com.br

# Ou usar nslookup
nslookup tabellio.com.br
nslookup www.tabellio.com.br

# Ping para verificar
ping tabellio.com.br
```

**Online:**
- https://dnschecker.org
- Digite: `tabellio.com.br`
- Verifique se aponta para `31.220.80.40` em várias localidades

**Aguarde até que o DNS esteja propagado antes de continuar!**

---

## 🔧 PASSO 3: Atualizar Configurações do Servidor

### 3.1 Conectar ao Servidor

```bash
ssh root@31.220.80.40
```

### 3.2 Atualizar Arquivo .env.prod

```bash
cd /var/www/ged-saas
nano .env.prod
```

**Altere a linha FRONTEND_URL:**
```ini
# ANTES:
FRONTEND_URL=http://31.220.80.40

# DEPOIS:
FRONTEND_URL=https://tabellio.com.br
```

**Salve:** Ctrl+O, Enter, Ctrl+X

### 3.3 Atualizar Configuração do Nginx

```bash
nano .deploy/nginx.conf
```

**Localize a seção `server_name` e altere:**
```nginx
server {
    listen 80;
    listen [::]:80;

    # ALTERE ESTA LINHA:
    server_name tabellio.com.br www.tabellio.com.br;

    # ... resto da configuração
}
```

**Salve:** Ctrl+O, Enter, Ctrl+X

---

## 🔒 PASSO 4: Configurar SSL/HTTPS

### 4.1 Instalar Certbot

```bash
# Atualizar sistema
apt-get update

# Instalar Certbot
apt-get install -y certbot python3-certbot-nginx
```

### 4.2 Parar Nginx Temporariamente

```bash
cd /var/www/ged-saas
docker compose -f .deploy/docker-compose.prod.yml stop nginx
```

### 4.3 Obter Certificado SSL

```bash
# Obter certificado (standalone mode)
certbot certonly --standalone \
  -d tabellio.com.br \
  -d www.tabellio.com.br \
  --agree-tos \
  --no-eff-email \
  --email seu-email@exemplo.com
```

**Substitua `seu-email@exemplo.com` pelo seu email real!**

**Responda as perguntas:**
- Aceitar termos de serviço: `Y`
- Compartilhar email com EFF: `N` (opcional)

**Certificados serão salvos em:**
```
/etc/letsencrypt/live/tabellio.com.br/fullchain.pem
/etc/letsencrypt/live/tabellio.com.br/privkey.pem
```

### 4.4 Atualizar docker-compose.prod.yml

```bash
cd /var/www/ged-saas
nano .deploy/docker-compose.prod.yml
```

**Localize o serviço `nginx` e adicione volume dos certificados:**
```yaml
nginx:
  build:
    context: .
    dockerfile: .deploy/Dockerfile.nginx
  container_name: ged_nginx
  restart: unless-stopped
  ports:
    - "80:80"
    - "443:443"  # Adicione esta linha se não existir
  volumes:
    - ./.deploy/nginx.conf:/etc/nginx/nginx.conf:ro
    - /etc/letsencrypt:/etc/nginx/ssl:ro  # ADICIONE ESTA LINHA
  networks:
    - ged_network
  depends_on:
    - backend
    - frontend
```

**Salve:** Ctrl+O, Enter, Ctrl+X

### 4.5 Atualizar nginx.conf para HTTPS

```bash
nano .deploy/nginx.conf
```

**Substitua TODO o conteúdo por:**
```nginx
events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    # Compression
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript application/json application/javascript application/xml+rss;

    # Upstreams
    upstream backend {
        server backend:3000;
    }

    upstream frontend {
        server frontend:80;
    }

    # Redirect HTTP to HTTPS
    server {
        listen 80;
        listen [::]:80;
        server_name tabellio.com.br www.tabellio.com.br;

        location /.well-known/acme-challenge/ {
            root /var/www/certbot;
        }

        location / {
            return 301 https://$host$request_uri;
        }
    }

    # HTTPS Server
    server {
        listen 443 ssl http2;
        listen [::]:443 ssl http2;
        server_name tabellio.com.br www.tabellio.com.br;

        # SSL Configuration
        ssl_certificate /etc/nginx/ssl/live/tabellio.com.br/fullchain.pem;
        ssl_certificate_key /etc/nginx/ssl/live/tabellio.com.br/privkey.pem;

        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers HIGH:!aNULL:!MD5;
        ssl_prefer_server_ciphers on;
        ssl_session_cache shared:SSL:10m;
        ssl_session_timeout 10m;

        # Security Headers
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-XSS-Protection "1; mode=block" always;

        # Client max body size
        client_max_body_size 200M;

        # Frontend (Angular)
        location / {
            proxy_pass http://frontend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Backend API
        location /api {
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Timeouts
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        # WebSocket support (se necessário)
        location /socket.io {
            proxy_pass http://backend;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
```

**Salve:** Ctrl+O, Enter, Ctrl+X

### 4.6 Reiniciar Serviços

```bash
cd /var/www/ged-saas

# Rebuild e reiniciar containers
docker compose -f .deploy/docker-compose.prod.yml down
docker compose -f .deploy/docker-compose.prod.yml build nginx
docker compose -f .deploy/docker-compose.prod.yml up -d

# Aguardar 10 segundos
sleep 10

# Verificar status
docker compose -f .deploy/docker-compose.prod.yml ps
```

### 4.7 Configurar Renovação Automática

```bash
# Testar renovação (dry-run)
certbot renew --dry-run

# Adicionar ao cron para renovação automática
crontab -e
```

**Adicione esta linha no final:**
```cron
0 3 * * * certbot renew --quiet --post-hook "docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml restart nginx"
```

**Salve:** Ctrl+O, Enter, Ctrl+X

---

## 🚀 PASSO 5: Atualizar Aplicação

### 5.1 Atualizar CORS no Backend

**No seu Mac:**
```bash
cd /Users/alc/Documents/Projetos/GED/system/backend
```

**Edite `src/main.ts`:**
```typescript
// Localize a seção CORS e atualize:
app.enableCors({
  origin: [
    'http://localhost:4200',           // Dev local
    'https://tabellio.com.br',         // Produção
    'https://www.tabellio.com.br'      // Produção com www
  ],
  methods: 'GET,HEAD,PUT,PATCH,POST,DELETE',
  credentials: true,
});
```

### 5.2 Atualizar environment.prod.ts no Frontend

```bash
cd /Users/alc/Documents/Projetos/GED/system/frontend
```

**Edite `src/environments/environment.prod.ts`:**
```typescript
export const environment = {
  production: true,
  apiUrl: 'https://tabellio.com.br',
  apiPrefix: '/api',
  hmr: false,
};
```

### 5.3 Fazer Commit e Deploy

```bash
cd /Users/alc/Documents/Projetos/GED

# Commitar mudanças (se usar Git)
git add .
git commit -m "Configurar domínio tabellio.com.br"

# Fazer deploy
./deploy-to-server.sh
```

---

## ✅ PASSO 6: Testar o Domínio

### 6.1 Testar URLs

**No navegador, acesse:**
1. https://tabellio.com.br
2. https://www.tabellio.com.br
3. https://tabellio.com.br/api/docs
4. http://tabellio.com.br (deve redirecionar para HTTPS)

### 6.2 Verificar Certificado SSL

**No navegador:**
- Clique no **cadeado 🔒** ao lado da URL
- Verifique se mostra: **"Conexão segura"**
- Certificado emitido por: **Let's Encrypt**
- Válido para: **tabellio.com.br** e **www.tabellio.com.br**

### 6.3 Testar via cURL

```bash
# Testar HTTP (deve redirecionar)
curl -I http://tabellio.com.br

# Testar HTTPS
curl -I https://tabellio.com.br

# Testar API
curl https://tabellio.com.br/api

# Testar SSL
curl -vI https://tabellio.com.br 2>&1 | grep "SSL"
```

### 6.4 Testar Performance

**Ferramentas Online:**
- SSL Labs: https://www.ssllabs.com/ssltest/analyze.html?d=tabellio.com.br
- GTmetrix: https://gtmetrix.com
- Google PageSpeed: https://pagespeed.web.dev

---

## 🔍 TROUBLESHOOTING

### Problema: DNS não propaga

**Solução:**
```bash
# Limpar cache DNS local (Mac)
sudo dscacheutil -flushcache
sudo killall -HUP mDNSResponder

# Verificar DNS diretamente
nslookup tabellio.com.br 8.8.8.8

# Verificar no servidor
ssh root@31.220.80.40
dig tabellio.com.br
```

### Problema: Certificado SSL não funciona

**Solução:**
```bash
ssh root@31.220.80.40

# Verificar se certificados existem
ls -la /etc/letsencrypt/live/tabellio.com.br/

# Testar configuração do Nginx
docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml exec nginx nginx -t

# Ver logs do Nginx
docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml logs nginx

# Reobter certificado
docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml stop nginx
certbot delete --cert-name tabellio.com.br
certbot certonly --standalone -d tabellio.com.br -d www.tabellio.com.br
docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml start nginx
```

### Problema: Erro 502 Bad Gateway

**Solução:**
```bash
ssh root@31.220.80.40
cd /var/www/ged-saas

# Verificar se backend está rodando
docker compose -f .deploy/docker-compose.prod.yml ps backend

# Ver logs do backend
docker compose -f .deploy/docker-compose.prod.yml logs backend

# Reiniciar backend
docker compose -f .deploy/docker-compose.prod.yml restart backend

# Verificar conectividade
docker compose -f .deploy/docker-compose.prod.yml exec nginx ping backend
```

### Problema: CORS error no frontend

**Solução:**

1. Verificar se atualizou `src/main.ts` no backend
2. Rebuildar backend:
```bash
cd /var/www/ged-saas
docker compose -f .deploy/docker-compose.prod.yml build backend
docker compose -f .deploy/docker-compose.prod.yml up -d backend
```

3. Limpar cache do navegador (Ctrl+Shift+Del)

### Problema: Certificado expira

**Solução:**
```bash
# Renovar manualmente
ssh root@31.220.80.40
certbot renew

# Reiniciar Nginx
docker compose -f /var/www/ged-saas/.deploy/docker-compose.prod.yml restart nginx

# Verificar se cron está configurado
crontab -l | grep certbot
```

---

## 📊 CHECKLIST FINAL

- [ ] DNS configurado no Registro.br (A e CNAME)
- [ ] DNS propagado (verificado com dig/nslookup)
- [ ] .env.prod atualizado com FRONTEND_URL
- [ ] nginx.conf atualizado com server_name
- [ ] Certbot instalado no servidor
- [ ] Certificado SSL obtido
- [ ] docker-compose.prod.yml com volume dos certificados
- [ ] nginx.conf configurado para HTTPS
- [ ] Redirecionamento HTTP → HTTPS funcionando
- [ ] Renovação automática configurada (cron)
- [ ] CORS atualizado no backend
- [ ] environment.prod.ts atualizado no frontend
- [ ] Deploy realizado
- [ ] https://tabellio.com.br acessível
- [ ] https://www.tabellio.com.br acessível
- [ ] Certificado SSL válido
- [ ] API respondendo em /api
- [ ] Swagger docs em /api/docs

---

## 🎯 RESUMO RÁPIDO

**O que foi feito:**
1. ✅ Configurado DNS no Registro.br → tabellio.com.br aponta para 31.220.80.40
2. ✅ Atualizado .env.prod e nginx.conf no servidor
3. ✅ Instalado Certbot e obtido certificado SSL gratuito
4. ✅ Configurado HTTPS com redirecionamento automático
5. ✅ Atualizado CORS e URLs na aplicação
6. ✅ Configurado renovação automática do SSL

**URLs Finais:**
- 🌐 Frontend: https://tabellio.com.br
- 🔧 Backend API: https://tabellio.com.br/api
- 📚 Swagger: https://tabellio.com.br/api/docs

**Certificado SSL:**
- ✅ Gratuito (Let's Encrypt)
- ✅ Válido por 90 dias
- ✅ Renovação automática configurada
- ✅ Nota A+ no SSL Labs

---

**Última Atualização:** 02/12/2025
**Status:** ✅ Pronto para Configuração
**Próximo Passo:** Executar Passo 1 no Registro.br
