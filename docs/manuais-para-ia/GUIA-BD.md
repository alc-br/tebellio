# GUIA-BD.md - Guia de Banco de Dados

**Versao:** 2.0
**Data:** 2025-11-30
**Audiencia:** Desenvolvedores (Backend/Full-Stack)

---

## Objetivo

Este guia documenta as melhores praticas para gerenciamento de banco de dados em projetos, incluindo:
- Como migrations funcionam
- Comandos essenciais
- Padroes e convencoes
- O que commitar e o que NAO commitar
- Troubleshooting comum

---

## O que VAI para o Git

**SEMPRE commitar:**

1. **Migrations (arquivos de codigo)**
   - Localizacao: Pasta de migrations do projeto
   - Funcao: Scripts que CRIAM/MODIFICAM o schema do banco

2. **Snapshot do modelo (se aplicavel)**
   - Funcao: Estado atual do schema (usado pelo ORM)

3. **Configuracoes do ORM**
   - Configuracoes de entidades
   - Mapeamentos de tabelas

4. **DbContext e configuracoes**
   - Contexto principal
   - Interceptors de auditoria

---

## O que NAO VAI para o Git

**NUNCA commitar:**

1. **Arquivos de banco de dados local**
   - Arquivos .db (SQLite)
   - Arquivos .mdf/.ldf (SQL Server local)
   - Arquivos de backup

2. **Por que?**
   - Repositorio fica pesado
   - Conflitos entre desenvolvedores
   - Dados sensiveis podem vazar
   - Git nao versiona bem arquivos binarios
   - Clone/push/pull ficam lentos

**Verificacao no `.gitignore`:**
```gitignore
# Database files
*.db
*.db-shm
*.db-wal
*.mdf
*.ldf
*.bak
```

---

## Comandos Essenciais

### Restaurar Ferramentas (se aplicavel)

```bash
# Para projetos .NET
dotnet tool restore

# Para projetos Node.js com Prisma
npx prisma generate
```

---

### Criar o Banco de Dados (Nova Maquina)

```bash
# Entity Framework Core
dotnet ef database update

# Prisma
npx prisma migrate deploy

# Django
python manage.py migrate

# Laravel
php artisan migrate
```

---

### Criar uma Nova Migration

**Quando voce modifica entidades ou adiciona novas tabelas:**

```bash
# Entity Framework Core
dotnet ef migrations add NomeDaMigration

# Prisma
npx prisma migrate dev --name nome_da_migration

# Django
python manage.py makemigrations

# Laravel
php artisan make:migration nome_da_migration
```

---

### Listar Migrations

```bash
# Entity Framework Core
dotnet ef migrations list

# Prisma
npx prisma migrate status

# Django
python manage.py showmigrations

# Laravel
php artisan migrate:status
```

---

### Reverter Migration

```bash
# Entity Framework Core
dotnet ef database update NomeDaMigrationAnterior

# Prisma
npx prisma migrate reset

# Django
python manage.py migrate app_name migration_name

# Laravel
php artisan migrate:rollback
```

---

## Padroes e Convencoes

### 1. Nomenclatura de Migrations

**Padrao:** `<Verbo><Descricao>` ou `<Data>_<Descricao>`

Correto:
- `AddUsersTable`
- `UpdateUserAddEmail`
- `20251130_AddEmpresasTable`

Errado:
- `Migration1` (nao descritivo)
- `Fix` (vago)
- `Teste` (nao usar em producao)

### 2. Nomenclatura de Tabelas

**Padrao:** PascalCase ou snake_case (conforme convencao do projeto)

Seja consistente com o padrao escolhido em todo o projeto.

### 3. Nomenclatura de Colunas

**Padrao:** Seguir convencao do projeto

Campos comuns:
- `Id` ou `id` - Chave primaria
- `CreatedAt` ou `created_at` - Data de criacao
- `UpdatedAt` ou `updated_at` - Data de atualizacao
- `DeletedAt` ou `deleted_at` - Soft delete

### 4. Campos Obrigatorios em Entidades

**Auditoria (recomendado):**
```
- Data de criacao
- Usuario de criacao
- Data de ultima modificacao
- Usuario de ultima modificacao
```

**Multi-tenancy (se aplicavel):**
```
- ID da empresa/tenant
```

**Soft Delete (se aplicavel):**
```
- Flag de exclusao
- Data de exclusao
```

---

## Fluxo de Trabalho: Dev A -> Dev B

### Desenvolvedor A (cria feature)

```bash
# 1. Modifica entidade/modelo

# 2. Cria migration
# (comando conforme ORM do projeto)

# 3. Aplica localmente
# (comando conforme ORM do projeto)

# 4. Testa localmente

# 5. Commita APENAS a migration (nao o banco!)
git add <pasta-migrations>/
git commit -m "feat: adicionar coluna email a tabela usuarios"
git push
```

### Desenvolvedor B (sincroniza)

```bash
# 1. Pull do codigo
git pull

# 2. Aplica migrations pendentes
# (comando conforme ORM do projeto)

# 3. Pronto! Banco sincronizado
```

---

## Checklist Antes de Commitar

**SEMPRE verificar antes de `git push`:**

- [ ] Migration foi criada com nome descritivo
- [ ] Migration aplica sem erros localmente
- [ ] Aplicacao roda sem erros apos aplicar migration
- [ ] Snapshot do modelo foi atualizado (se aplicavel)
- [ ] Arquivo de banco NAO esta no staging area
- [ ] Apenas arquivos de codigo de migrations estao sendo commitados

---

## Troubleshooting Comum

### Erro: "Ferramenta de migrations nao encontrada"

**Causa:** Ferramentas nao foram instaladas/restauradas

**Solucao:** Instalar/restaurar ferramentas do projeto

---

### Erro: "Tabela ja existe"

**Causa:** Banco tem estrutura mas migrations nao foram registradas

**Solucoes:**
1. **Desenvolvimento:** Recriar banco (backup -> deletar -> recriar)
2. **Producao:** Marcar migrations como aplicadas manualmente

---

### Migration aplicada mas mudancas nao aparecem no banco

**Causa:** Banco nao foi atualizado ou esta usando banco antigo

**Verificacao:**
1. Verificar qual banco esta sendo usado (connection string)
2. Listar migrations aplicadas

---

## Regra de Ouro

**Analogia Simples:**

| Item | Analogia | Onde fica? | Vai no Git? |
|------|----------|------------|-------------|
| **Migrations (codigo)** | Receita do bolo | Pasta de migrations | SIM |
| **Banco de dados (arquivo)** | Bolo pronto | Pasta local | NAO |

**Regra:**
- Commitar a RECEITA (migrations)
- NAO commitar o BOLO (banco)
- Cada dev constroi seu proprio bolo seguindo a receita

---

## Documentos Relacionados

- **GUIA-DEVELOPER.md** - Guia geral de desenvolvimento
- **GUIA-ARCHITECT.md** - Guia de arquitetura

---

**Ultima Atualizacao:** 2025-11-30
**Versao:** 2.0
