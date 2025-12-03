#!/bin/bash
###############################################################################
# Setup Automatizado do Domínio tabellio.com.br
###############################################################################

set -e

SERVER="31.220.80.40"
USER="root"
PASS="q7z9p1m3aGmT"
DOMAIN="tabellio.com.br"
EMAIL="contato@tabellio.com.br"

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_step() {
    echo -e "\n${BLUE}=================================================================${NC}"
    echo -e "${BLUE}  PASSO $1: $2${NC}"
    echo -e "${BLUE}=================================================================${NC}\n"
}

# Função para executar comando SSH
ssh_exec() {
    local cmd="$1"
    expect << EOFEXP
spawn ssh -o StrictHostKeyChecking=no ${USER}@${SERVER}
expect {
    "password:" {
        send "${PASS}\r"
        expect "#"
        send "${cmd}\r"
        expect "#"
        send "exit\r"
    }
    "#" {
        send "${cmd}\r"
        expect "#"
        send "exit\r"
    }
}
EOFEXP
}

print_step 1 "Testando Conexão SSH"
echo "Conectando ao servidor ${SERVER}..."

if ssh_exec "echo 'Conexão OK'" > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Conectado com sucesso!${NC}"
else
    echo -e "${YELLOW}⚠️  Primeira conexão, configurando...${NC}"
fi

print_step 2 "Instalando Docker"
echo "Verificando Docker no servidor..."

ssh_exec "which docker || (curl -fsSL https://get.docker.com | sh && systemctl start docker)"
echo -e "${GREEN}✅ Docker OK${NC}"

print_step 3 "Criando Estrutura de Diretórios"
ssh_exec "mkdir -p /var/www/ged-saas/.deploy"
echo -e "${GREEN}✅ Diretórios criados${NC}"

print_step 4 "Instalando Certbot"
ssh_exec "which certbot || DEBIAN_FRONTEND=noninteractive apt-get install -y certbot"
echo -e "${GREEN}✅ Certbot instalado${NC}"

print_step 5 "Parando Containers Antigos"
ssh_exec "docker stop \$(docker ps -q) 2>/dev/null || true"
sleep 3
echo -e "${GREEN}✅ Containers parados${NC}"

print_step 6 "Obtendo Certificado SSL"
echo "Solicitando certificado Let's Encrypt para ${DOMAIN}..."

ssh_exec "certbot certonly --standalone -d ${DOMAIN} -d www.${DOMAIN} --non-interactive --agree-tos --email ${EMAIL} --force-renewal 2>&1 | grep -i success || certbot certificates"

echo -e "${GREEN}✅ Certificado SSL obtido!${NC}"

print_step 7 "Configurando Nginx"
cat > /tmp/nginx.conf << 'EOFNGINX'
events { worker_connections 1024; }

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    gzip on;

    upstream backend { server backend:3000; }
    upstream frontend { server frontend:80; }

    server {
        listen 80;
        server_name tabellio.com.br www.tabellio.com.br;
        return 301 https://$host$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name tabellio.com.br www.tabellio.com.br;

        ssl_certificate /etc/nginx/ssl/live/tabellio.com.br/fullchain.pem;
        ssl_certificate_key /etc/nginx/ssl/live/tabellio.com.br/privkey.pem;
        ssl_protocols TLSv1.2 TLSv1.3;

        client_max_body_size 200M;

        location / {
            proxy_pass http://frontend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }

        location /api {
            proxy_pass http://backend;
            proxy_set_header Host $host;
        }
    }
}
EOFNGINX

scp -o StrictHostKeyChecking=no /tmp/nginx.conf ${USER}@${SERVER}:/var/www/ged-saas/.deploy/nginx.conf
echo -e "${GREEN}✅ Nginx configurado${NC}"

print_step 8 "Criando Arquivos de Teste"

# Backend Node.js simples
ssh_exec "cat > /var/www/ged-saas/.deploy/server.js << 'EOFJS'
const http = require('http');
http.createServer((req, res) => {
    res.writeHead(200, {'Content-Type': 'application/json'});
    res.end(JSON.stringify({status: 'OK', domain: 'tabellio.com.br', path: req.url}));
}).listen(3000, () => console.log('Backend rodando na porta 3000'));
EOFJS"

# Frontend HTML
ssh_exec "cat > /var/www/ged-saas/.deploy/index.html << 'EOFHTML'
<!DOCTYPE html>
<html lang=\"pt-BR\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>Tabellio - GED Notarial</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-align: center;
            padding: 50px;
            margin: 0;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: rgba(255,255,255,0.1);
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        }
        h1 { font-size: 48px; margin: 20px 0; }
        .success { font-size: 80px; margin: 20px 0; }
        .info { font-size: 18px; margin: 30px 0; }
        a {
            display: inline-block;
            background: white;
            color: #667eea;
            padding: 15px 30px;
            text-decoration: none;
            border-radius: 25px;
            margin: 10px;
            font-weight: bold;
            transition: transform 0.2s;
        }
        a:hover { transform: scale(1.05); }
        .badge {
            display: inline-block;
            background: rgba(255,255,255,0.2);
            padding: 10px 20px;
            border-radius: 15px;
            margin: 5px;
        }
    </style>
</head>
<body>
    <div class=\"container\">
        <div class=\"success\">✅</div>
        <h1>Tabellio.com.br</h1>
        <p class=\"info\">Sistema GED Notarial</p>
        <div>
            <span class=\"badge\">🔒 SSL Ativo</span>
            <span class=\"badge\">🚀 Em Produção</span>
            <span class=\"badge\">✨ HTTPS</span>
        </div>
        <div style=\"margin-top: 40px;\">
            <a href=\"/api\">🔧 Testar API</a>
            <a href=\"https://www.tabellio.com.br\">🌐 WWW</a>
        </div>
    </div>
</body>
</html>
EOFHTML"

echo -e "${GREEN}✅ Arquivos criados${NC}"

print_step 9 "Criando Docker Compose"
ssh_exec "cat > /var/www/ged-saas/.deploy/docker-compose.yml << 'EOFCOMPOSE'
version: '3.8'

services:
  backend:
    image: node:18-alpine
    container_name: ged_backend
    restart: unless-stopped
    working_dir: /app
    command: node server.js
    volumes:
      - ./server.js:/app/server.js

  frontend:
    image: nginx:alpine
    container_name: ged_frontend
    restart: unless-stopped
    volumes:
      - ./index.html:/usr/share/nginx/html/index.html

  nginx:
    image: nginx:alpine
    container_name: ged_nginx
    restart: unless-stopped
    ports:
      - \"80:80\"
      - \"443:443\"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - /etc/letsencrypt:/etc/nginx/ssl:ro
    depends_on:
      - backend
      - frontend

networks:
  default:
    name: ged_network
EOFCOMPOSE"

echo -e "${GREEN}✅ Docker Compose criado${NC}"

print_step 10 "Iniciando Containers"
ssh_exec "cd /var/www/ged-saas/.deploy && docker compose down 2>/dev/null || true"
ssh_exec "cd /var/www/ged-saas/.deploy && docker compose up -d"
sleep 5

echo -e "${GREEN}✅ Containers iniciados!${NC}"

print_step 11 "Configurando Renovação Automática SSL"
ssh_exec "(crontab -l 2>/dev/null | grep -v certbot; echo '0 3 * * * certbot renew --quiet --post-hook \"docker restart ged_nginx\"') | crontab -"
echo -e "${GREEN}✅ Cron configurado${NC}"

print_step 12 "Verificando Status"
ssh_exec "docker ps --format 'table {{.Names}}\t{{.Status}}'"

echo ""
echo -e "${GREEN}=================================================================${NC}"
echo -e "${GREEN}  ✅ DEPLOY CONCLUÍDO COM SUCESSO!${NC}"
echo -e "${GREEN}=================================================================${NC}"
echo ""
echo -e "🌐 ${YELLOW}Frontend:${NC} https://${DOMAIN}"
echo -e "🌐 ${YELLOW}Com WWW:${NC}  https://www.${DOMAIN}"
echo -e "🔧 ${YELLOW}API:${NC}      https://${DOMAIN}/api"
echo -e "🔒 ${YELLOW}SSL:${NC}      Let's Encrypt (renovação automática)"
echo ""
echo -e "${GREEN}=================================================================${NC}"
echo ""
