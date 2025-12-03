#!/bin/bash
###############################################################################
# GED Notarial SaaS - Server Setup Script
###############################################################################
# Este script configura o servidor VPS Contabo (31.220.80.40) para produção
#
# Execução:
# 1. Faça SSH no servidor: ssh root@31.220.80.40
# 2. Execute este script: bash setup-server.sh
###############################################################################

set -e  # Parar em caso de erro

echo "======================================================================"
echo "  GED NOTARIAL SaaS - SETUP DO SERVIDOR DE PRODUÇÃO"
echo "======================================================================"
echo ""

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

# 1. Atualizar sistema
print_info "Atualizando sistema operacional..."
apt-get update
apt-get upgrade -y
print_success "Sistema atualizado!"

# 2. Instalar dependências básicas
print_info "Instalando dependências básicas..."
apt-get install -y \
    curl \
    git \
    wget \
    vim \
    ufw \
    fail2ban \
    unzip
print_success "Dependências instaladas!"

# 3. Instalar Docker
if ! command -v docker &> /dev/null; then
    print_info "Instalando Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    rm get-docker.sh
    systemctl enable docker
    systemctl start docker
    print_success "Docker instalado!"
else
    print_success "Docker já está instalado!"
fi

# 4. Instalar Docker Compose
if ! command -v docker-compose &> /dev/null; then
    print_info "Instalando Docker Compose..."
    curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    chmod +x /usr/local/bin/docker-compose
    print_success "Docker Compose instalado!"
else
    print_success "Docker Compose já está instalado!"
fi

# 5. Configurar Firewall (UFW)
print_info "Configurando firewall..."
ufw --force enable
ufw default deny incoming
ufw default allow outgoing
ufw allow ssh
ufw allow 80/tcp
ufw allow 443/tcp
print_success "Firewall configurado!"

# 6. Configurar Fail2Ban
print_info "Configurando Fail2Ban..."
systemctl enable fail2ban
systemctl start fail2ban
print_success "Fail2Ban configurado!"

# 7. Criar diretório do projeto
print_info "Criando estrutura de diretórios..."
mkdir -p /var/www/ged-saas
cd /var/www/ged-saas
print_success "Diretórios criados!"

# 8. Configurar variáveis de ambiente
print_info "Configurando variáveis de ambiente..."
cat > .env.prod << 'EOF'
# ==============================================
# PRODUCTION ENVIRONMENT VARIABLES
# ==============================================
# IMPORTANTE: Preencha com valores de produção seguros!

NODE_ENV=production

# Database
DB_USER=geduser
DB_PASS=CHANGE_THIS_PASSWORD
DB_HOST=postgres
DB_PORT=5432
DB_NAME=ged_prod

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=CHANGE_THIS_PASSWORD

# JWT Secrets (gerar com: openssl rand -hex 32)
JWT_SECRET=CHANGE_THIS_SECRET
JWT_REFRESH_SECRET=CHANGE_THIS_SECRET

# Application
PORT=3000
FRONTEND_URL=https://gednotarial.com

# Database URL
DATABASE_URL=postgresql://${DB_USER}:${DB_PASS}@${DB_HOST}:${DB_PORT}/${DB_NAME}?schema=public
EOF

print_success "Arquivo .env.prod criado!"
print_error "ATENÇÃO: Edite /var/www/ged-saas/.env.prod e configure os valores de produção!"

# 9. Criar script de deploy
cat > deploy.sh << 'EOF'
#!/bin/bash
set -e

echo "Fazendo deploy do GED Notarial SaaS..."

# Pull do código
git pull origin main

# Build e deploy com Docker
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml build
docker-compose -f docker-compose.prod.yml up -d

# Aguardar containers iniciarem
sleep 10

# Verificar status
docker-compose -f docker-compose.prod.yml ps

echo "Deploy concluído!"
EOF

chmod +x deploy.sh
print_success "Script de deploy criado!"

# 10. Configurar SSL com Let's Encrypt (opcional)
print_info "Para configurar SSL com Let's Encrypt, execute:"
print_info "  apt-get install -y certbot python3-certbot-nginx"
print_info "  certbot --nginx -d gednotarial.com -d www.gednotarial.com"

echo ""
echo "======================================================================"
echo "  SETUP CONCLUÍDO!"
echo "======================================================================"
echo ""
echo "Próximos passos:"
echo "1. Edite /var/www/ged-saas/.env.prod com valores de produção"
echo "2. Configure o repositório Git: git clone [URL_REPO] ."
echo "3. Configure SSL: certbot --nginx -d gednotarial.com"
echo "4. Execute o deploy: ./deploy.sh"
echo ""
print_success "Servidor pronto para produção!"
