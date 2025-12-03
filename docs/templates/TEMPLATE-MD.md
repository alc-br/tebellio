# Modelo de Dados - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │  [entidade_1]   │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ ...             │  │
└─────────────────┘       └─────────────────┘  │
                                    │          │
                                    │          │
                          ┌─────────┴──────┐   │
                          │ [entidade_2]   │   │
                          ├────────────────┤   │
                          │ id (PK)        │   │
                          │ tenant_id (FK) │<──┘
                          │ entidade_1_id  │
                          │ ...            │
                          └────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: [nome_da_tabela]

**Descricao:** [Descricao da tabela e seu proposito]

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| [campo_1] | VARCHAR(200) | NAO | - | [Descricao] |
| [campo_2] | TEXT | SIM | NULL | [Descricao] |
| [campo_3] | INTEGER | NAO | 0 | [Descricao] |
| [campo_4] | BOOLEAN | NAO | true | [Descricao] |
| [campo_5] | TIMESTAMP | SIM | NULL | [Descricao] |
| [campo_6] | DECIMAL(10,2) | SIM | NULL | [Descricao] |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_[tabela]_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_[tabela]_[campo] | [campo] | BTREE | [Descricao] |
| idx_[tabela]_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_[tabela] | PRIMARY KEY | id | Chave primaria |
| fk_[tabela]_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_[tabela]_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_[tabela]_[campo] | UNIQUE | (tenant_id, [campo]) | [Campo] unico por tenant |
| chk_[tabela]_[campo] | CHECK | [campo] > 0 | [Descricao] |

---

### 2.2 Tabela: [outra_tabela]

**Descricao:** [Descricao da tabela e seu proposito]

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| [tabela_pai]_id | UUID | NAO | - | FK para [tabela_pai] |
| [campo_1] | VARCHAR(100) | NAO | - | [Descricao] |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_[tabela]_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_[tabela]_pai | [tabela_pai]_id | BTREE | Performance em joins |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_[tabela] | PRIMARY KEY | id | Chave primaria |
| fk_[tabela]_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_[tabela]_pai | FOREIGN KEY | [tabela_pai]_id REFERENCES [tabela_pai](id) | Relacionamento |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | [entidade_1] | Tenant possui muitas [entidades] |
| [entidade_1] | 1:N | [entidade_2] | [Descricao do relacionamento] |
| users | 1:N | [entidade_1] | Usuario cria/atualiza [entidades] |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF### - [Nome do Requisito]
-- Modelo de Dados
-- Data: YYYY-MM-DD
-- =============================================

-- ---------------------------------------------
-- Tabela: [nome_da_tabela]
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS [nome_da_tabela] (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    [campo_1] VARCHAR(200) NOT NULL,
    [campo_2] TEXT,
    [campo_3] INTEGER NOT NULL DEFAULT 0,
    [campo_4] BOOLEAN NOT NULL DEFAULT true,
    [campo_5] TIMESTAMP,
    [campo_6] DECIMAL(10,2),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_[tabela]_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_[tabela]_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_[tabela]_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_[tabela]_[campo]
        UNIQUE (tenant_id, [campo_1]),

    -- Check Constraints
    CONSTRAINT chk_[tabela]_[campo]
        CHECK ([campo_3] >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_[tabela]_tenant
    ON [nome_da_tabela](tenant_id);
CREATE INDEX IF NOT EXISTS idx_[tabela]_[campo]
    ON [nome_da_tabela]([campo_1]);
CREATE INDEX IF NOT EXISTS idx_[tabela]_created
    ON [nome_da_tabela](created_at);
CREATE INDEX IF NOT EXISTS idx_[tabela]_ativo
    ON [nome_da_tabela](ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE [nome_da_tabela] IS '[Descricao da tabela]';
COMMENT ON COLUMN [nome_da_tabela].id IS 'Identificador unico';
COMMENT ON COLUMN [nome_da_tabela].tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN [nome_da_tabela].[campo_1] IS '[Descricao do campo]';


-- ---------------------------------------------
-- Tabela: [outra_tabela]
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS [outra_tabela] (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    [tabela_pai]_id UUID NOT NULL,
    [campo_1] VARCHAR(100) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_[tabela]_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_[tabela]_pai
        FOREIGN KEY ([tabela_pai]_id) REFERENCES [nome_da_tabela](id),
    CONSTRAINT fk_[tabela]_created_by
        FOREIGN KEY (created_by) REFERENCES users(id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_[tabela]_tenant
    ON [outra_tabela](tenant_id);
CREATE INDEX IF NOT EXISTS idx_[tabela]_pai
    ON [outra_tabela]([tabela_pai]_id);
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Dados iniciais para [tabela] (se necessario)
-- INSERT INTO [tabela] (tenant_id, [campo_1], created_by)
-- VALUES
--     ('tenant-uuid', 'valor1', 'user-uuid'),
--     ('tenant-uuid', 'valor2', 'user-uuid');
```

---

## 6. Observacoes

- [Observacoes sobre decisoes de modelagem]
- [Consideracoes de performance]
- [Notas sobre migracao de dados]

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versao inicial |
