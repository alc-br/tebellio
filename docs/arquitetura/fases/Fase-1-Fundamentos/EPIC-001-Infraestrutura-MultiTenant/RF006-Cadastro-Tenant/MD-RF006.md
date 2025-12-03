# Modelo de Dados - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────┐       ┌─────────────────┐
│      tenants        │       │      users      │
├─────────────────────┤       ├─────────────────┤
│ id (PK)             │<──┐   │ id (PK)         │
│ cnpj (UK)           │   │   │ tenant_id (FK)  │──┐
│ cns (UK)            │   │   │ email           │  │
│ razao_social        │   │   │ ...             │  │
│ nome_fantasia       │   │   └─────────────────┘  │
│ email               │   │                        │
│ telefone            │   │                        │
│ endereco (JSON)     │   └────────────────────────┘
│ plano               │
│ status              │
│ limite_storage      │
│ limite_usuarios     │
│ created_at          │
│ updated_at          │
└─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: tenants

**Descricao:** Armazena informacoes dos cartorios cadastrados na plataforma SaaS. Cada tenant representa um cliente (cartorio) com isolamento completo de dados.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| cnpj | VARCHAR(14) | NAO | - | CNPJ do cartorio (somente numeros) |
| cns | VARCHAR(20) | NAO | - | Codigo Nacional da Serventia |
| razao_social | VARCHAR(200) | NAO | - | Razao social do cartorio |
| nome_fantasia | VARCHAR(200) | SIM | NULL | Nome fantasia do cartorio |
| email | VARCHAR(100) | NAO | - | Email principal do cartorio |
| telefone | VARCHAR(20) | SIM | NULL | Telefone de contato |
| endereco | JSONB | NAO | - | Endereco completo (logradouro, numero, complemento, bairro, cidade, uf, cep) |
| plano | VARCHAR(20) | NAO | - | Plano contratado (BASIC, PROFESSIONAL, ENTERPRISE) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status do tenant (PENDING, ACTIVE, SUSPENDED, CANCELLED) |
| limite_storage | BIGINT | NAO | - | Limite de storage em bytes |
| limite_usuarios | INTEGER | NAO | - | Limite de usuarios ativos |
| observacoes | TEXT | SIM | NULL | Observacoes internas sobre o tenant |
| activation_token | VARCHAR(255) | SIM | NULL | Token para ativacao da conta |
| activation_sent_at | TIMESTAMP | SIM | NULL | Data/hora de envio do email de ativacao |
| activated_at | TIMESTAMP | SIM | NULL | Data/hora de ativacao da conta |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_tenants_cnpj | cnpj | BTREE | Performance em buscas por CNPJ |
| idx_tenants_cns | cns | BTREE | Performance em buscas por CNS |
| idx_tenants_email | email | BTREE | Performance em buscas por email |
| idx_tenants_status | status | BTREE | Performance em filtros por status |
| idx_tenants_plano | plano | BTREE | Performance em filtros por plano |
| idx_tenants_created | created_at | BTREE | Performance em ordenacao |
| idx_tenants_activation_token | activation_token | BTREE | Performance em validacao de token |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_tenants | PRIMARY KEY | id | Chave primaria |
| uq_tenants_cnpj | UNIQUE | cnpj | CNPJ unico na plataforma |
| uq_tenants_cns | UNIQUE | cns | CNS unico na plataforma |
| chk_tenants_plano | CHECK | plano IN ('BASIC', 'PROFESSIONAL', 'ENTERPRISE') | Valores validos de plano |
| chk_tenants_status | CHECK | status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED') | Valores validos de status |
| chk_tenants_cnpj_length | CHECK | length(cnpj) = 14 | CNPJ deve ter 14 digitos |
| chk_tenants_limite_storage | CHECK | limite_storage >= 0 | Limite de storage nao negativo |
| chk_tenants_limite_usuarios | CHECK | limite_usuarios >= 0 | Limite de usuarios nao negativo |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | users | Tenant possui muitos usuarios |
| tenants | 1:N | documentos | Tenant possui muitos documentos |
| tenants | 1:N | competencias | Tenant possui muitas competencias |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF006 - Cadastro de Tenant
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: tenants
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cnpj VARCHAR(14) NOT NULL,
    cns VARCHAR(20) NOT NULL,
    razao_social VARCHAR(200) NOT NULL,
    nome_fantasia VARCHAR(200),
    email VARCHAR(100) NOT NULL,
    telefone VARCHAR(20),
    endereco JSONB NOT NULL,
    plano VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    limite_storage BIGINT NOT NULL,
    limite_usuarios INTEGER NOT NULL,
    observacoes TEXT,
    activation_token VARCHAR(255),
    activation_sent_at TIMESTAMP,
    activated_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP,

    -- Unique Constraints
    CONSTRAINT uq_tenants_cnpj
        UNIQUE (cnpj),
    CONSTRAINT uq_tenants_cns
        UNIQUE (cns),

    -- Check Constraints
    CONSTRAINT chk_tenants_plano
        CHECK (plano IN ('BASIC', 'PROFESSIONAL', 'ENTERPRISE')),
    CONSTRAINT chk_tenants_status
        CHECK (status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED')),
    CONSTRAINT chk_tenants_cnpj_length
        CHECK (length(cnpj) = 14),
    CONSTRAINT chk_tenants_limite_storage
        CHECK (limite_storage >= 0),
    CONSTRAINT chk_tenants_limite_usuarios
        CHECK (limite_usuarios >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_tenants_cnpj
    ON tenants(cnpj);
CREATE INDEX IF NOT EXISTS idx_tenants_cns
    ON tenants(cns);
CREATE INDEX IF NOT EXISTS idx_tenants_email
    ON tenants(email);
CREATE INDEX IF NOT EXISTS idx_tenants_status
    ON tenants(status);
CREATE INDEX IF NOT EXISTS idx_tenants_plano
    ON tenants(plano);
CREATE INDEX IF NOT EXISTS idx_tenants_created
    ON tenants(created_at);
CREATE INDEX IF NOT EXISTS idx_tenants_activation_token
    ON tenants(activation_token) WHERE activation_token IS NOT NULL;

-- Comentarios
COMMENT ON TABLE tenants IS 'Armazena informacoes dos cartorios cadastrados na plataforma SaaS';
COMMENT ON COLUMN tenants.id IS 'Identificador unico do tenant';
COMMENT ON COLUMN tenants.cnpj IS 'CNPJ do cartorio (somente numeros, sem formatacao)';
COMMENT ON COLUMN tenants.cns IS 'Codigo Nacional da Serventia (unico por cartorio)';
COMMENT ON COLUMN tenants.razao_social IS 'Razao social oficial do cartorio';
COMMENT ON COLUMN tenants.nome_fantasia IS 'Nome fantasia do cartorio';
COMMENT ON COLUMN tenants.email IS 'Email principal para contato e ativacao';
COMMENT ON COLUMN tenants.telefone IS 'Telefone de contato';
COMMENT ON COLUMN tenants.endereco IS 'Endereco completo em formato JSON (logradouro, numero, complemento, bairro, cidade, uf, cep)';
COMMENT ON COLUMN tenants.plano IS 'Plano contratado (BASIC, PROFESSIONAL, ENTERPRISE)';
COMMENT ON COLUMN tenants.status IS 'Status atual (PENDING: aguardando ativacao, ACTIVE: ativo, SUSPENDED: suspenso, CANCELLED: cancelado)';
COMMENT ON COLUMN tenants.limite_storage IS 'Limite de armazenamento em bytes (0 = ilimitado)';
COMMENT ON COLUMN tenants.limite_usuarios IS 'Limite de usuarios ativos (0 = ilimitado)';
COMMENT ON COLUMN tenants.observacoes IS 'Observacoes internas sobre o tenant';
COMMENT ON COLUMN tenants.activation_token IS 'Token para ativacao da conta (valido por 48h)';
COMMENT ON COLUMN tenants.activation_sent_at IS 'Data/hora de envio do email de ativacao';
COMMENT ON COLUMN tenants.activated_at IS 'Data/hora de ativacao da conta';
COMMENT ON COLUMN tenants.created_at IS 'Data de criacao do registro';
COMMENT ON COLUMN tenants.updated_at IS 'Data de ultima atualizacao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais para tenants
-- Cada tenant e criado via interface administrativa pelo Super Admin
```

---

## 6. Observacoes

### 6.1 Estrutura JSON do Campo endereco

```json
{
  "logradouro": "Rua Exemplo",
  "numero": "123",
  "complemento": "Sala 4",
  "bairro": "Centro",
  "cidade": "Sao Paulo",
  "uf": "SP",
  "cep": "01234567"
}
```

### 6.2 Limites por Plano

- **BASIC:** 100GB storage (107374182400 bytes), 5 usuarios
- **PROFESSIONAL:** 500GB storage (536870912000 bytes), 20 usuarios
- **ENTERPRISE:** Ilimitado (0 = ilimitado)

### 6.3 Validacao de CNPJ

- CNPJ armazenado sem formatacao (somente 14 digitos)
- Validacao do algoritmo dos digitos verificadores realizada na camada de aplicacao
- Constraint CHECK garante exatamente 14 caracteres

### 6.4 Token de Ativacao

- Token gerado automaticamente ao criar tenant
- Validade de 48 horas
- Armazenado em `activation_token`
- Enviado por email ao endereco cadastrado
- Ao ser utilizado, campo `activated_at` e preenchido e status muda para ACTIVE

### 6.5 Status do Tenant

- **PENDING:** Tenant criado, aguardando ativacao via email
- **ACTIVE:** Tenant ativo e operacional
- **SUSPENDED:** Tenant temporariamente suspenso (RF007)
- **CANCELLED:** Tenant cancelado permanentemente

### 6.6 Consideracoes de Performance

- Indices criados em campos de busca frequente (CNPJ, CNS, email, status, plano)
- Indice parcial em `activation_token` (WHERE IS NOT NULL) para otimizar validacao
- Campo `endereco` em JSONB permite queries eficientes com operadores JSON do PostgreSQL
- Indices em `created_at` para ordenacao temporal

### 6.7 Multi-Tenancy

- Esta tabela e a origem do isolamento multi-tenant
- Todas as outras tabelas do sistema terao FK `tenant_id` referenciando `tenants.id`
- Garante segregacao completa de dados entre cartorios

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
