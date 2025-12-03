# GED Notarial SaaS - Sistema de Gestão Eletrônica de Documentos

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Stack](https://img.shields.io/badge/stack-NestJS%20|%20Angular%20|%20PostgreSQL-blue)

Sistema SaaS multi-tenant para gestão eletrônica de documentos notariais e registrais.

## 📋 Índice

- [Stack Tecnológico](#stack-tecnológico)
- [Pré-requisitos](#pré-requisitos)
- [Configuração do Ambiente](#configuração-do-ambiente)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Documentação](#documentação)
- [Deploy](#deploy)

## 🚀 Stack Tecnológico

### Backend
- **Framework:** NestJS (Node.js + TypeScript)
- **ORM:** Prisma
- **Banco de Dados:** PostgreSQL 16+
- **Cache/Filas:** Redis 7+ com BullMQ
- **Autenticação:** JWT com Argon2
- **Documentação:** Swagger/OpenAPI

### Frontend
- **Framework:** Angular 17+
- **Template:** Fuse Admin Template
- **UI:** TailwindCSS
- **i18n:** Transloco

### Infraestrutura
- **Containerização:** Docker & Docker Compose
- **Proxy Reverso:** Nginx (produção)
- **Servidor:** VPS Contabo (31.220.80.40)

## 📦 Pré-requisitos

- Node.js 20+ (recomendado: 20.17.0 ou superior)
- npm 10+ ou yarn 1.22+
- Docker e Docker Compose
- Git

## ⚙️ Configuração do Ambiente

### 🚀 Início Rápido (Recomendado)

**Use o script automatizado `run.py` para iniciar todo o ambiente com um único comando:**

```bash
# 1. Clone o repositório
git clone [URL_DO_REPOSITORIO]
cd GED

# 2. Execute o script de inicialização
python3 run.py
```

O script `run.py` irá automaticamente:
- ✅ Verificar todas as dependências (Docker, Node, npm)
- ✅ Criar arquivo .env se não existir
- ✅ Iniciar containers Docker (PostgreSQL, Redis, pgAdmin)
- ✅ Instalar dependências do backend
- ✅ Gerar Prisma Client
- ✅ Executar migrations
- ✅ Iniciar backend (NestJS)
- ✅ Iniciar frontend (Angular)
- ✅ Exibir URLs de todos os serviços

**Para parar todos os serviços:**
```bash
# Pressione Ctrl+C no terminal onde run.py está executando
```

---

### 📝 Configuração Manual (Opcional)

Se preferir configurar manualmente ou entender cada etapa:

### 1. Clone o Repositório

```bash
git clone [URL_DO_REPOSITORIO]
cd GED
```

### 2. Configure as Variáveis de Ambiente

```bash
# Copie o arquivo de exemplo
cd system/database
cp .env.example .env

# Edite o arquivo .env com suas credenciais
nano .env
```

**Variáveis essenciais:**
```env
DB_USER=admin
DB_PASS=SEU_PASSWORD_SEGURO
JWT_SECRET=SEU_JWT_SECRET_AQUI
```

### 3. Inicie a Infraestrutura (Docker)

```bash
cd system/database
docker-compose up -d
```

Isso iniciará:
- **PostgreSQL** na porta 5432
- **Redis** na porta 6379
- **pgAdmin** na porta 5050 (http://localhost:5050)

### 4. Configure o Backend

```bash
cd ../backend

# Instale as dependências
npm install

# Configure o banco de dados
npx prisma generate
npx prisma migrate dev --name init

# Inicie o servidor de desenvolvimento
npm run start:dev
```

Backend rodando em: http://localhost:3000
Swagger docs em: http://localhost:3000/api/docs

### 5. Configure o Frontend

```bash
cd ../frontend

# Instale as dependências (se ainda não instalado)
npm install

# Inicie o servidor de desenvolvimento
npm start
```

Frontend rodando em: http://localhost:4200

## 📁 Estrutura do Projeto

```
/Users/alc/Documents/Projetos/GED/
├── .claude/                           # Configurações do Claude Code
├── .temp/                             # Arquivos temporários
│   ├── backup/
│   ├── dados/
│   ├── logs/
│   └── scripts/
├── docs/                              # Documentação do projeto
│   ├── arquitetura/                   # Requisitos Funcionais
│   │   ├── fases/                     # Fases, Épicos e RFs
│   │   ├── requisitos/
│   │   ├── INDICE-REQUISITOS.md
│   │   └── RELATORIO-ESTRUTURA-REQUISITOS.md
│   ├── manuais-para-ia/               # Guias para IA
│   │   ├── GUIA-ARCHITECT.md
│   │   ├── GUIA-BD.md
│   │   ├── GUIA-DEVELOPER.md
│   │   ├── GUIA-LAYOUT.md
│   │   ├── GUIA-TESTER.md
│   │   └── GUIA-TRANSLATE.md
│   └── templates/                     # Templates de documentação
├── system/                            # Código do sistema
│   ├── backend/                       # API NestJS
│   │   ├── src/
│   │   │   ├── common/               # Guards, Pipes, Decorators
│   │   │   ├── config/               # Configurações
│   │   │   ├── modules/              # Módulos de negócio
│   │   │   │   ├── auth/
│   │   │   │   └── health/
│   │   │   └── database/             # Prisma
│   │   └── prisma/
│   │       └── schema.prisma         # Modelo de dados
│   ├── database/                      # Infraestrutura
│   │   ├── docker-compose.yml
│   │   ├── .env.example
│   │   └── .env                       # (não commitar)
│   └── frontend/                      # Angular App
│       ├── src/
│       └── public/
├── CLAUDE.md                          # Guia para Claude Code
├── prompt-config.md                   # Manual de configuração
└── README.md                          # Este arquivo
```

## 📚 Documentação

### Requisitos Funcionais
Toda a documentação de requisitos está em [`docs/arquitetura/`](docs/arquitetura/):

- **INDICE-REQUISITOS.md**: Índice completo de todos os RFs
- **RELATORIO-ESTRUTURA-REQUISITOS.md**: Relatório executivo
- **fases/**: Organização em Fases, Épicos e RFs

### Guias para Desenvolvimento
Em [`docs/manuais-para-ia/`](docs/manuais-para-ia/):

- **GUIA-ARCHITECT.md**: Criação de RFs, UCs, Modelos de Dados
- **GUIA-DEVELOPER.md**: Padrões de implementação
- **GUIA-TESTER.md**: Criação e execução de testes
- **GUIA-BD.md**: Trabalho com banco de dados
- **GUIA-LAYOUT.md**: Padrões de interface
- **GUIA-TRANSLATE.md**: Internacionalização (i18n)

### API Documentation
Com o backend rodando, acesse:
- Swagger UI: http://localhost:3000/api/docs
- JSON Schema: http://localhost:3000/api/docs-json

## 🔒 Segurança

O sistema implementa as seguintes camadas de segurança conforme OWASP:

✅ **Proteção contra SQL Injection**: Prisma ORM com Prepared Statements
✅ **Proteção contra XSS**: Helmet + CSP + Angular Sanitization
✅ **Proteção contra CSRF**: Token-based authentication
✅ **Proteção contra DoS**: Rate Limiting + Payload size limits
✅ **Hash de Senhas**: Argon2
✅ **Exposição de Dados**: Class Serializer (remove campos sensíveis)
✅ **Multi-tenancy**: Isolamento por tenantId em todas as queries

## 🧪 Testes

```bash
# Backend
cd system/backend
npm run test            # Unit tests
npm run test:e2e        # E2E tests
npm run test:cov        # Coverage

# Frontend
cd system/frontend
npm run test            # Unit tests
npm run test:coverage   # Coverage
```

## 🚢 Deploy

### 🎯 Deploy no Servidor (VPS 31.220.80.40)

#### Opção 1: Deploy Automatizado (Recomendado) ⭐

Use o script `deploy-to-server.sh` para fazer deploy completo com um único comando:

```bash
# No seu Mac (pasta do projeto)
./deploy-to-server.sh
```

Este script irá automaticamente:
- ✅ Conectar ao servidor via SSH
- ✅ Transferir todos os arquivos (exceto node_modules e .git)
- ✅ Instalar Docker e Docker Compose (se necessário)
- ✅ Configurar variáveis de ambiente (.env.prod)
- ✅ Fazer build das imagens Docker
- ✅ Iniciar todos os containers
- ✅ Exibir status e logs

**Resultado:** Sistema rodando em http://31.220.80.40

#### Opção 2: Deploy Manual

Se preferir fazer manualmente ou entender cada passo:

**1. Transferir arquivos para o servidor:**
```bash
# Comprimir projeto
tar --exclude='node_modules' --exclude='.git' -czf ged-saas.tar.gz .

# Enviar para servidor
scp ged-saas.tar.gz root@31.220.80.40:/var/www/ged-saas/

# SSH no servidor
ssh root@31.220.80.40

# Extrair
cd /var/www/ged-saas
tar -xzf ged-saas.tar.gz
```

**2. Executar no servidor:**
```bash
# Configurar variáveis de produção
nano .env.prod

# Executar deploy
python3 run-server.py
```

**📖 Documentação Completa:** Consulte [SERVER-DEPLOY.md](SERVER-DEPLOY.md) para instruções detalhadas.

### 🔧 Comandos Úteis no Servidor

```bash
# Ver logs em tempo real
ssh root@31.220.80.40 'cd /var/www/ged-saas && docker-compose -f .deploy/docker-compose.prod.yml logs -f'

# Ver status dos containers
ssh root@31.220.80.40 'cd /var/www/ged-saas && docker-compose -f .deploy/docker-compose.prod.yml ps'

# Reiniciar sistema
ssh root@31.220.80.40 'cd /var/www/ged-saas && docker-compose -f .deploy/docker-compose.prod.yml restart'

# Parar sistema
ssh root@31.220.80.40 'cd /var/www/ged-saas && docker-compose -f .deploy/docker-compose.prod.yml down'

# Atualizar sistema (novo deploy)
./deploy-to-server.sh
```

### 🌐 URLs de Produção

Após o deploy, o sistema estará disponível em:

| Serviço | URL |
|---------|-----|
| Frontend | http://31.220.80.40 |
| Backend API | http://31.220.80.40/api |
| Swagger Docs | http://31.220.80.40/api/docs |

## 🤝 Contribuindo

1. Leia o [GUIA-DEVELOPER.md](docs/manuais-para-ia/GUIA-DEVELOPER.md)
2. Crie uma branch: `git checkout -b feat/nova-funcionalidade`
3. Commit com Conventional Commits: `feat: adicionar autenticação`
4. Push: `git push origin feat/nova-funcionalidade`
5. Abra um Pull Request

## 📝 Convenções

### Commits
Use [Conventional Commits](https://www.conventionalcommits.org/):
- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Documentação
- `chore`: Manutenção
- `test`: Testes

### Código
- **Backend**: snake_case para arquivos, PascalCase para classes
- **Frontend**: kebab-case para componentes, PascalCase para services
- **Database**: snake_case para tabelas e colunas

## 📧 Contato

**Projeto:** Sistema GED Notarial SaaS
**Autor:** Anderson Luiz Chipak
**VPS:** 31.220.80.40 (Contabo)

---

**Última Atualização:** 2025-12-02
**Versão:** 1.0
**Status:** Em Desenvolvimento
