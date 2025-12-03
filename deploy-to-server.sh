#!/bin/bash
###############################################################################
# GED Notarial SaaS - Deploy Automatizado para Servidor
###############################################################################
# Este script faz o deploy completo do sistema no servidor VPS (31.220.80.40)
#
# Uso: ./deploy-to-server.sh
###############################################################################

set -e

# Configurações
SERVER_IP="31.220.80.40"
SERVER_USER="root"
SERVER_PATH="/var/www/ged-saas"
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_header() {
    echo ""
    echo -e "${BLUE}=================================================================${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}=================================================================${NC}"
    echo ""
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

# Banner
clear
echo -e "${BLUE}${BOLD}"
cat << "EOF"
   _____ ______ _____    _   _       _             _       _
  / ____|  ____|  __ \  | \ | |     | |           (_)     | |
 | |  __| |__  | |  | | |  \| | ___ | |_ __ _ _ __ _  __ _| |
 | | |_ |  __| | |  | | | . ` |/ _ \| __/ _` | '__| |/ _` | |
 | |__| | |____| |__| | | |\  | (_) | || (_| | |  | | (_| | |
  \_____|______|_____/  |_| \_|\___/ \__\__,_|_|  |_|\__,_|_|

              DEPLOY AUTOMATIZADO PARA PRODUÇÃO
EOF
echo -e "${NC}"

print_header "1. VERIFICAÇÕES PRÉ-DEPLOY"

# Verificar se estamos na pasta correta
if [ ! -f "$PROJECT_DIR/run.py" ]; then
    print_error "Execute este script da pasta raiz do projeto!"
    exit 1
fi
print_success "Pasta do projeto OK"

# Verificar se o servidor está acessível
print_info "Testando conexão com o servidor $SERVER_IP..."
if ! ssh -o ConnectTimeout=5 -o BatchMode=yes $SERVER_USER@$SERVER_IP exit 2>/dev/null; then
    print_error "Não foi possível conectar ao servidor!"
    print_info "Certifique-se de que:"
    print_info "  1. O servidor está ligado e acessível"
    print_info "  2. Você tem acesso SSH configurado"
    print_info "  3. A senha está correta (veja CLAUDE.md)"
    exit 1
fi
print_success "Conexão com servidor OK"

print_header "2. PREPARANDO ARQUIVOS"

# Criar arquivo temporário com lista de exclusões
cat > /tmp/rsync-exclude.txt << 'EOF'
.git/
.temp/
node_modules/
system/backend/node_modules/
system/frontend/node_modules/
system/backend/dist/
system/frontend/dist/
*.log
.DS_Store
.env
.env.local
EOF

print_info "Compactando projeto..."
print_info "Excluindo: node_modules, .git, .temp, dist/"

print_header "3. TRANSFERINDO PARA O SERVIDOR"

# Usar rsync para transferência eficiente
print_info "Sincronizando arquivos com o servidor..."
rsync -avz --progress \
    --exclude-from=/tmp/rsync-exclude.txt \
    "$PROJECT_DIR/" \
    $SERVER_USER@$SERVER_IP:$SERVER_PATH/

rm /tmp/rsync-exclude.txt

print_success "Arquivos transferidos!"

print_header "4. CONFIGURANDO SERVIDOR"

# Executar comandos no servidor via SSH
ssh $SERVER_USER@$SERVER_IP << 'ENDSSH'
set -e

echo "Verificando Docker..."
if ! command -v docker &> /dev/null; then
    echo "Instalando Docker..."
    curl -fsSL https://get.docker.com | sh
    systemctl enable docker
    systemctl start docker
fi

if ! command -v docker-compose &> /dev/null; then
    echo "Instalando Docker Compose..."
    curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    chmod +x /usr/local/bin/docker-compose
fi

cd /var/www/ged-saas

echo "Verificando .env.prod..."
if [ ! -f .env.prod ]; then
    echo "Criando .env.prod..."
    cat > .env.prod << 'EOF'
NODE_ENV=production
DB_USER=geduser
DB_PASS=CHANGE_ME_$(openssl rand -hex 16)
DB_HOST=postgres
DB_PORT=5432
DB_NAME=ged_prod
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=CHANGE_ME_$(openssl rand -hex 16)
JWT_SECRET=$(openssl rand -hex 32)
JWT_REFRESH_SECRET=$(openssl rand -hex 32)
PORT=3000
FRONTEND_URL=http://31.220.80.40
DATABASE_URL=postgresql://${DB_USER}:${DB_PASS}@${DB_HOST}:${DB_PORT}/${DB_NAME}?schema=public
EOF
    echo "ATENÇÃO: Configure as senhas em .env.prod!"
fi

echo "Configuração do servidor concluída!"
ENDSSH

print_success "Servidor configurado!"

print_header "5. FAZENDO DEPLOY"

print_info "Iniciando containers Docker no servidor..."

ssh $SERVER_USER@$SERVER_IP << 'ENDSSH'
set -e

cd /var/www/ged-saas

echo "Parando containers antigos..."
docker-compose -f .deploy/docker-compose.prod.yml down 2>/dev/null || true

echo "Fazendo build das imagens..."
docker-compose -f .deploy/docker-compose.prod.yml build

echo "Iniciando containers..."
docker-compose -f .deploy/docker-compose.prod.yml up -d

echo "Aguardando serviços iniciarem..."
sleep 10

echo ""
echo "Status dos containers:"
docker-compose -f .deploy/docker-compose.prod.yml ps

echo ""
echo "Logs recentes:"
docker-compose -f .deploy/docker-compose.prod.yml logs --tail=20
ENDSSH

print_success "Deploy concluído!"

print_header "✅ SISTEMA EM PRODUÇÃO!"

echo ""
echo -e "${GREEN}🚀 Serviços Disponíveis:${NC}"
echo ""
echo -e "  ${BLUE}Frontend:${NC}     http://$SERVER_IP"
echo -e "  ${BLUE}Backend API:${NC}  http://$SERVER_IP/api"
echo -e "  ${BLUE}Swagger Docs:${NC} http://$SERVER_IP/api/docs"
echo ""
echo -e "${YELLOW}📊 Comandos Úteis:${NC}"
echo ""
echo -e "  ${YELLOW}Ver logs:${NC}     ssh $SERVER_USER@$SERVER_IP 'cd $SERVER_PATH && docker-compose -f .deploy/docker-compose.prod.yml logs -f'"
echo -e "  ${YELLOW}Ver status:${NC}   ssh $SERVER_USER@$SERVER_IP 'cd $SERVER_PATH && docker-compose -f .deploy/docker-compose.prod.yml ps'"
echo -e "  ${YELLOW}Reiniciar:${NC}    ssh $SERVER_USER@$SERVER_IP 'cd $SERVER_PATH && docker-compose -f .deploy/docker-compose.prod.yml restart'"
echo -e "  ${YELLOW}Parar:${NC}        ssh $SERVER_USER@$SERVER_IP 'cd $SERVER_PATH && docker-compose -f .deploy/docker-compose.prod.yml down'"
echo ""
echo -e "${GREEN}✓ Deploy finalizado com sucesso!${NC}"
echo ""
