# 🚀 QUICKSTART - GED Notarial SaaS

## Início Rápido em 2 Passos

### 1️⃣ Clone o Projeto
```bash
git clone [URL_DO_REPOSITORIO]
cd GED
```

### 2️⃣ Execute o Script Mágico ✨
```bash
python3 run.py
```

**Pronto!** O script irá:
- ✅ Verificar dependências
- ✅ Iniciar Docker (PostgreSQL + Redis + pgAdmin)
- ✅ Configurar backend (NestJS)
- ✅ Configurar frontend (Angular)
- ✅ Executar migrations
- ✅ Iniciar todos os serviços

## 📍 URLs Disponíveis

Após executar `run.py`, acesse:

| Serviço | URL | Descrição |
|---------|-----|-----------|
| **Frontend** | http://localhost:4200 | Interface Angular |
| **Backend API** | http://localhost:3000 | API NestJS |
| **Swagger Docs** | http://localhost:3000/api/docs | Documentação da API |
| **pgAdmin** | http://localhost:5050 | Gestão do PostgreSQL |
| **PostgreSQL** | localhost:5432 | Banco de dados |
| **Redis** | localhost:6379 | Cache e filas |

### Credenciais pgAdmin
- **Email:** admin@saas.com
- **Senha:** admin

## ⚠️ Primeira Execução

Na primeira execução, o script irá:
1. Criar o arquivo `.env` a partir do `.env.example`
2. Perguntar se deseja continuar sem configurar as variáveis

**Recomendação:** Configure as variáveis antes de prosseguir:
```bash
nano system/database/.env
```

Edite pelo menos:
- `DB_PASS` - Senha do PostgreSQL
- `JWT_SECRET` - Secret do JWT (use: `openssl rand -hex 32`)

## 🛑 Parar os Serviços

Para parar todos os serviços:
```bash
# Pressione Ctrl+C no terminal do run.py
```

O script irá automaticamente:
- Parar backend e frontend
- Parar containers Docker
- Limpar recursos

## 📦 Deploy em Produção

Para fazer deploy no servidor VPS (31.220.80.40):

### 1. Configure o Servidor (Apenas uma vez)
```bash
# SSH no servidor
ssh root@31.220.80.40

# Execute o script de setup
bash .deploy/setup-server.sh
```

### 2. Configure Variáveis de Produção
```bash
cd /var/www/ged-saas
nano .env.prod

# Configure valores seguros:
# - DB_PASS
# - REDIS_PASSWORD
# - JWT_SECRET
# - JWT_REFRESH_SECRET
```

### 3. Faça o Deploy
```bash
# Clone o projeto
git clone [URL_REPO] .

# Execute o deploy
docker-compose -f .deploy/docker-compose.prod.yml up -d
```

### 4. Configure SSL (HTTPS)
```bash
# Instale certbot
apt-get install -y certbot python3-certbot-nginx

# Obtenha certificado
certbot certonly --standalone -d gednotarial.com -d www.gednotarial.com

# Reinicie o nginx
docker-compose restart nginx
```

## 📚 Documentação Completa

Para mais detalhes, consulte:
- [README.md](README.md) - Documentação completa
- [.deploy/DEPLOY.md](.deploy/DEPLOY.md) - Guia de deploy em produção
- [CLAUDE.md](CLAUDE.md) - Guia para Claude Code
- [docs/manuais-para-ia/](docs/manuais-para-ia/) - Guias de desenvolvimento

## 🆘 Problemas Comuns

### Docker não está instalado
```bash
# Mac
brew install --cask docker

# Linux
curl -fsSL https://get.docker.com | sh

# Windows
# Baixe Docker Desktop: https://www.docker.com/products/docker-desktop
```

### Node.js desatualizado
```bash
# Instale Node.js 20+
# Mac
brew install node@20

# Linux (usando nvm)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 20
```

### Porta já em uso
```bash
# Verificar o que está usando a porta 3000
lsof -i :3000

# Matar o processo
kill -9 [PID]

# Ou altere a porta no .env:
PORT=3001
```

### Backend não inicia
```bash
# Verificar logs
cd system/backend
npm run start:dev

# Se houver erro de dependências:
rm -rf node_modules package-lock.json
npm install
```

## 🎯 Próximos Passos

Após iniciar o ambiente:

1. **Explore a API**
   - Acesse http://localhost:3000/api/docs
   - Teste os endpoints no Swagger

2. **Configure o Frontend**
   - Acesse http://localhost:4200
   - Login será implementado conforme RFs

3. **Leia a Documentação**
   - Requisitos: `docs/arquitetura/`
   - Guias: `docs/manuais-para-ia/`

4. **Comece a Desenvolver**
   - Siga o `GUIA-DEVELOPER.md`
   - Implemente os RFs da Fase 1

## 📞 Suporte

- **Documentação:** Consulte os arquivos em `docs/`
- **Servidor:** root@31.220.80.40
- **Autor:** Anderson Luiz Chipak

---

**Última Atualização:** 2025-12-02
**Versão:** 1.0
**Status:** ✅ Pronto para Uso
