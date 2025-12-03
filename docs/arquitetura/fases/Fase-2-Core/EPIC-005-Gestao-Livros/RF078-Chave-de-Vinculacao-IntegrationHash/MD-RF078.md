# Modelo de Dados - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │     livros      │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ integration_hash│  │
└─────────────────┘       │ tipo_livro_id   │  │
                          │ serie_id        │  │
                          │ numero          │  │
                          │ ...             │  │
                          └─────────────────┘  │
                                    │          │
                                    │          │
                          ┌─────────┴──────────┘
                          │
                     ┌────┴─────────────────┐
                     │ livros_sync_log      │
                     ├──────────────────────┤
                     │ id (PK)              │
                     │ tenant_id (FK)       │
                     │ livro_id (FK)        │
                     │ integration_hash     │
                     │ evento               │
                     │ sistema_origem       │
                     │ status               │
                     │ payload              │
                     │ ...                  │
                     └──────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: livros (Alteracao)

**Descricao:** Adicao do campo integration_hash para vincular livros com sistemas externos (ERP). Este campo permite sincronismo bidirecional e identificacao unica entre sistemas.

#### Campos (Novos/Modificados)

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| integration_hash | UUID | SIM | NULL | Chave de vinculacao com sistema externo (ERP) |

#### Indices (Novos)

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_integration_hash | integration_hash | BTREE | Performance em busca por hash externo |
| idx_livros_tenant_hash | (tenant_id, integration_hash) | BTREE | Busca composta multi-tenant |

#### Constraints (Novas)

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| uq_livro_integration_hash | UNIQUE | (tenant_id, integration_hash) | Hash unico por tenant (permite NULL) |
| chk_livro_integration_hash_format | CHECK | integration_hash IS NULL OR integration_hash::text ~ '^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$' | Valida formato UUID v4 |

---

### 2.2 Tabela: livros_sync_log

**Descricao:** Log de sincronizacao com sistemas externos. Registra todas as operacoes de integracao via integration_hash para auditoria e troubleshooting.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| livro_id | UUID | NAO | - | FK para livros |
| integration_hash | UUID | NAO | - | Hash utilizado na operacao |
| evento | VARCHAR(50) | NAO | - | Tipo de evento (CREATE, UPDATE, SYNC_IN, SYNC_OUT) |
| sistema_origem | VARCHAR(100) | NAO | - | Sistema que originou a operacao (GED, ERP, etc) |
| status | VARCHAR(20) | NAO | - | Status da operacao (SUCCESS, ERROR, RETRY) |
| payload | JSONB | SIM | NULL | Payload da requisicao/resposta |
| erro_mensagem | TEXT | SIM | NULL | Mensagem de erro (se houver) |
| tempo_resposta_ms | INTEGER | SIM | NULL | Tempo de resposta em milissegundos |
| retry_count | INTEGER | NAO | 0 | Contador de tentativas |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_sync_log_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_sync_log_livro | livro_id | BTREE | Performance em busca por livro |
| idx_sync_log_hash | integration_hash | BTREE | Performance em busca por hash |
| idx_sync_log_created | created_at | BTREE | Performance em ordenacao temporal |
| idx_sync_log_status | status | BTREE | Performance em filtro por status |
| idx_sync_log_evento | evento | BTREE | Performance em filtro por evento |
| idx_sync_log_payload | payload | GIN | Busca em campos JSONB |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_sync_log | PRIMARY KEY | id | Chave primaria |
| fk_sync_log_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_sync_log_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_sync_log_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_sync_log_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| chk_sync_log_evento | CHECK | evento IN ('CREATE', 'UPDATE', 'SYNC_IN', 'SYNC_OUT', 'DELETE') | Eventos validos |
| chk_sync_log_status | CHECK | status IN ('SUCCESS', 'ERROR', 'RETRY', 'PENDING') | Status validos |
| chk_sync_log_retry | CHECK | retry_count >= 0 | Contador nao negativo |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | livros | Tenant possui muitos livros |
| livros | 1:N | livros_sync_log | Livro possui muitos logs de sincronizacao |
| users | 1:N | livros_sync_log | Usuario cria/atualiza logs |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF078 - Chave de Vinculacao (IntegrationHash)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Alteracao na Tabela: livros
-- Adiciona campo integration_hash
-- ---------------------------------------------
ALTER TABLE livros
ADD COLUMN IF NOT EXISTS integration_hash UUID;

-- Unique Constraint (permite NULL, mas se informado deve ser unico por tenant)
ALTER TABLE livros
ADD CONSTRAINT uq_livro_integration_hash
    UNIQUE (tenant_id, integration_hash);

-- Check Constraint para validar formato UUID v4
ALTER TABLE livros
ADD CONSTRAINT chk_livro_integration_hash_format
    CHECK (
        integration_hash IS NULL OR
        integration_hash::text ~ '^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$'
    );

-- Indices para performance
CREATE INDEX IF NOT EXISTS idx_livros_integration_hash
    ON livros(integration_hash)
    WHERE integration_hash IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_livros_tenant_hash
    ON livros(tenant_id, integration_hash)
    WHERE integration_hash IS NOT NULL;

-- Comentario
COMMENT ON COLUMN livros.integration_hash IS 'Chave UUID de vinculacao com sistema externo (ERP) para sincronismo';


-- ---------------------------------------------
-- Tabela: livros_sync_log
-- Log de sincronizacao com sistemas externos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_sync_log (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    integration_hash UUID NOT NULL,
    evento VARCHAR(50) NOT NULL,
    sistema_origem VARCHAR(100) NOT NULL,
    status VARCHAR(20) NOT NULL,
    payload JSONB,
    erro_mensagem TEXT,
    tempo_resposta_ms INTEGER,
    retry_count INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_sync_log_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_sync_log_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_sync_log_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_sync_log_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_sync_log_evento
        CHECK (evento IN ('CREATE', 'UPDATE', 'SYNC_IN', 'SYNC_OUT', 'DELETE')),
    CONSTRAINT chk_sync_log_status
        CHECK (status IN ('SUCCESS', 'ERROR', 'RETRY', 'PENDING')),
    CONSTRAINT chk_sync_log_retry
        CHECK (retry_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_sync_log_tenant
    ON livros_sync_log(tenant_id);
CREATE INDEX IF NOT EXISTS idx_sync_log_livro
    ON livros_sync_log(livro_id);
CREATE INDEX IF NOT EXISTS idx_sync_log_hash
    ON livros_sync_log(integration_hash);
CREATE INDEX IF NOT EXISTS idx_sync_log_created
    ON livros_sync_log(created_at);
CREATE INDEX IF NOT EXISTS idx_sync_log_status
    ON livros_sync_log(status);
CREATE INDEX IF NOT EXISTS idx_sync_log_evento
    ON livros_sync_log(evento);
CREATE INDEX IF NOT EXISTS idx_sync_log_payload
    ON livros_sync_log USING GIN(payload);
CREATE INDEX IF NOT EXISTS idx_sync_log_ativo
    ON livros_sync_log(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros_sync_log IS 'Log de sincronizacao de livros com sistemas externos via integration_hash';
COMMENT ON COLUMN livros_sync_log.id IS 'Identificador unico do log';
COMMENT ON COLUMN livros_sync_log.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_sync_log.livro_id IS 'Livro vinculado a operacao';
COMMENT ON COLUMN livros_sync_log.integration_hash IS 'Hash utilizado na operacao de sincronizacao';
COMMENT ON COLUMN livros_sync_log.evento IS 'Tipo de evento: CREATE, UPDATE, SYNC_IN, SYNC_OUT, DELETE';
COMMENT ON COLUMN livros_sync_log.sistema_origem IS 'Sistema que originou a operacao (GED, ERP, etc)';
COMMENT ON COLUMN livros_sync_log.status IS 'Status da operacao: SUCCESS, ERROR, RETRY, PENDING';
COMMENT ON COLUMN livros_sync_log.payload IS 'Payload JSON da requisicao/resposta';
COMMENT ON COLUMN livros_sync_log.erro_mensagem IS 'Mensagem de erro detalhada (se houver)';
COMMENT ON COLUMN livros_sync_log.tempo_resposta_ms IS 'Tempo de resposta da operacao em milissegundos';
COMMENT ON COLUMN livros_sync_log.retry_count IS 'Numero de tentativas realizadas';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais para RF078
-- integration_hash e opcional e sera preenchido conforme integracao com ERP
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Campo Opcional:** O campo `integration_hash` na tabela `livros` e opcional (NULL permitido) pois nem todos os livros precisam estar vinculados a sistemas externos
- **Unicidade por Tenant:** A constraint UNIQUE considera (tenant_id, integration_hash) para garantir isolamento multi-tenant
- **UUID v4:** Formato validado por CHECK constraint usando regex para garantir padrao UUID v4
- **Indices Parciais:** Indices criados apenas onde integration_hash IS NOT NULL para otimizar espaco e performance

### 6.2 Consideracoes de Performance

- **Indice Composto:** idx_livros_tenant_hash otimiza busca por hash dentro do tenant
- **GIN Index:** Payload JSONB indexado com GIN para permitir buscas complexas em logs
- **Indice Parcial em Ativo:** Filtra apenas registros ativos para melhor performance

### 6.3 Integracao e Sincronismo

- **Log Completo:** Tabela livros_sync_log registra todas operacoes de sincronizacao para auditoria
- **Retry Mechanism:** Campo retry_count permite implementar retry automatico em caso de falha
- **Tempo de Resposta:** Metrica tempo_resposta_ms permite monitoramento de performance da integracao
- **Payload JSONB:** Permite armazenar qualquer estrutura de dados enviada/recebida pelos sistemas externos

### 6.4 Seguranca e Isolamento

- **Multi-tenancy:** Todas as tabelas incluem tenant_id para garantir isolamento de dados
- **Auditoria:** Campos created_by/updated_by rastreiam usuarios responsaveis pelas operacoes
- **Soft Delete:** Campo ativo permite soft delete em logs mantendo historico

### 6.5 Migracao de Dados

- **Sem Impacto:** A adicao do campo integration_hash e nao obrigatoria, nao impacta livros existentes
- **Retroativo:** Livros existentes podem receber integration_hash posteriormente via UPDATE
- **Validacao:** Constraint de formato garante que apenas UUIDs v4 validos sejam aceitos

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
