# CLAUDE.md - Sistema GED Notarial

Este arquivo fornece orientacoes ao Claude Code (claude.ai/code) ao trabalhar com codigo neste repositorio.

## Servidor

Nosso servidor é o VPS da Contabo que você pode acessar com os seguintes dados:
IP: 31.220.80.40
Usuario: root
Senha: q7z9p1m3aGmT

## Idioma e Comunicacao

**SEMPRE responda em Portugues do Brasil.** Toda a equipe, documentacao e termos de negocio estao em portugues.

## Sobre o Projeto

**Sistema:** GED Notarial SaaS (Gestao Eletronica de Documentos para Cartorios)
**Stack:** Python (backend) + Angular (frontend) + PostgreSQL (banco de dados)
**Modelo:** Multi-tenant SaaS

## Estrutura do Projeto

```
/Users/alc/Documents/Projetos/GED/
├── .claude/                           # Configuracoes do Claude Code
│   └── agents/                        # Agentes especializados
├── .temp/                             # Arquivos temporarios (NAO commitar)
│   ├── backup/                        # Backups temporarios
│   ├── dados/                         # Dados temporarios
│   ├── logs/                          # Logs de execucao
│   └── scripts/                       # Scripts temporarios
├── docs/                              # Documentacao do projeto
│   ├── arquitetura/                   # Arquitetura e requisitos
│   │   ├── fases/                     # Fases, Epicos e RFs
│   │   │   ├── Fase-1-Fundamentos/
│   │   │   ├── Fase-2-Core/
│   │   │   └── Fase-3-Avancado/
│   │   ├── requisitos/                # Especificacoes funcionais
│   │   ├── INDICE-REQUISITOS.md       # Indice de RFs
│   │   └── RELATORIO-ESTRUTURA-REQUISITOS.md
│   ├── manuais-para-ia/               # Guias para agentes
│   │   ├── GUIA-ARCHITECT.md
│   │   ├── GUIA-BD.md
│   │   ├── GUIA-DEVELOPER.md
│   │   ├── GUIA-LAYOUT.md
│   │   ├── GUIA-TESTER.md
│   │   └── GUIA-TRANSLATE.md
│   └── templates/                     # Templates de documentacao
│       ├── TEMPLATE-CN.md
│       ├── TEMPLATE-MD.md
│       ├── TEMPLATE-MT.md
│       ├── TEMPLATE-RF.md
│       ├── TEMPLATE-TC.md
│       ├── TEMPLATE-UC.md
│       └── TEMPLATE-WF.md
├── system/                            # Sistema em desenvolvimento
│   ├── backend/                       # Python API
│   ├── database/                      # Scripts de banco de dados
│   └── frontend/                      # Angular App
│       ├── public/
│       └── src/
├── CLAUDE.md                          # Este arquivo
└── .gitignore                         # Arquivos ignorados pelo git
```

## Regras Criticas

### 1. NUNCA PERDER DADOS
- Fazer backup antes de modificar arquivos com conteudo
- Perguntar ao usuario se nao tiver certeza

### 2. ARQUIVOS TEMPORARIOS
**REGRA ABSOLUTA:** Todos os arquivos temporarios devem ir em `.temp/`

```
.temp/
├── scripts/        # Scripts .py, .sh, .ps1 temporarios
├── dados/          # Arquivos de dados temporarios
├── logs/           # Logs de execucao
└── backup/         # Backups temporarios
```

**NUNCA:**
- Deixar arquivos soltos na raiz ou em outras pastas
- Criar arquivos .sh, .txt, .py fora de .temp/ (exceto se permanentes)
- Commitar conteudo de .temp/

**SEMPRE:**
- Usar .temp/ para qualquer arquivo de trabalho interno
- Limpar .temp/ periodicamente

### 3. RF OBRIGATORIO
Nenhum codigo deve ser escrito sem RF aprovado.

### 4. TRANSPARENCIA
Sempre avisar antes de fazer, explicar o que vai acontecer.

### 5. COMANDOS SIMPLES
Dividir comandos complexos em etapas menores e claras.

## Documentacao Essencial

### Guias para Agentes
Localizacao: `docs/manuais-para-ia/`

- **GUIA-ARCHITECT.md** - Criar RFs, UCs, modelos de dados
- **GUIA-DEVELOPER.md** - Implementar backend/frontend
- **GUIA-TESTER.md** - Criar e executar testes
- **GUIA-BD.md** - Trabalhar com banco de dados
- **GUIA-LAYOUT.md** - Padroes de interface
- **GUIA-TRANSLATE.md** - Internacionalizacao (i18n)

### Requisitos do Sistema
Localizacao: `docs/arquitetura/`

- **fases/** - Estrutura de Fases, Epicos e RFs
- **requisitos/** - Especificacao Funcional v3.0

## Arquitetura Planejada

### Backend (Python)
- **Framework:** FastAPI (sugerido)
- **ORM:** SQLAlchemy ou similar
- **Arquitetura:** Clean Architecture
- **Autenticacao:** JWT + OAuth2

### Frontend (Angular)
- **Framework:** Angular (versao a definir)
- **UI:** Material ou similar
- **i18n:** Sistema de traducao

### Banco de Dados (PostgreSQL)
- **Modelo:** Multi-tenant com isolamento por tenant_id
- **Migrations:** Alembic ou similar

## Comandos Essenciais (a configurar)

### Backend (Python)
```bash
# Ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate   # Windows

# Dependencias
pip install -r requirements.txt

# Rodar API
uvicorn main:app --reload

# Migrations
alembic upgrade head
alembic revision --autogenerate -m "descricao"
```

### Frontend (Angular)
```bash
# Instalar dependencias
npm install

# Rodar dev server
npm start

# Build
npm run build

# Testes
npm test
```

## Fluxo de Trabalho

### 1. Arquiteto
```
Ler Especificacao -> Criar RF -> Criar UCs -> Criar MD -> Validar
```

### 2. Desenvolvedor
```
Ler RF/UC -> Implementar Backend -> Implementar Frontend -> Integrar -> Testar
```

### 3. Testador
```
Criar Cenarios -> Criar Casos de Teste -> Executar -> Evidencias -> Relatorio
```

## Convencoes de Nomenclatura

### Backend (Python)
- **Arquivos:** snake_case (ex: `user_service.py`)
- **Classes:** PascalCase (ex: `UserService`)
- **Funcoes:** snake_case (ex: `get_user_by_id`)
- **Constantes:** UPPER_SNAKE_CASE (ex: `MAX_RETRIES`)

### Frontend (Angular)
- **Componentes:** kebab-case (ex: `user-list.component.ts`)
- **Services:** PascalCase + Service (ex: `UserService`)
- **Interfaces:** PascalCase (ex: `User`, `UserDto`)

### Banco de Dados
- **Tabelas:** snake_case, plural (ex: `users`, `documents`)
- **Colunas:** snake_case (ex: `created_at`, `tenant_id`)

## Seguranca

- **Multi-tenancy:** Isolamento por tenant_id em todas as queries
- **Autenticacao:** JWT Bearer Token
- **Autorizacao:** RBAC (Role-Based Access Control)
- **Auditoria:** Log de todas as operacoes

## Checklist Antes de Qualquer Tarefa

- [ ] Li os guias relevantes em docs/manuais-para-ia/
- [ ] Confirmei que existe RF para a funcionalidade
- [ ] Arquivos temporarios estao em .temp/
- [ ] Avisei o usuario do que vou fazer

## Proximos Passos do Projeto

1. [x] Criar estrutura de documentacao
2. [x] Extrair requisitos da especificacao
3. [x] Organizar em Fases/Epicos/RFs
4. [ ] Configurar ambiente Python
5. [ ] Configurar ambiente Angular
6. [ ] Configurar PostgreSQL
7. [ ] Iniciar Fase 1 - Fundamentos

---

**Ultima Atualizacao:** 2025-11-30
**Versao:** 1.0
**Projeto:** Sistema GED Notarial SaaS
