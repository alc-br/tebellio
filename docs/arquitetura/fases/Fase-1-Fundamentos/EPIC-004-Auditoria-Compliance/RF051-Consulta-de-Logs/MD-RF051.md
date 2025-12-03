# Modelo de Dados - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF051 - Consulta de Logs](RF051.md)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │  audit_logs     │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ user_id (FK)    │  │
└─────────────────┘       │ session_id      │  │
                          │ action          │  │
┌─────────────────┐       │ resource_type   │  │
│     users       │       │ resource_id     │  │
├─────────────────┤       │ old_values      │  │
│ id (PK)         │<──────│ new_values      │  │
│ tenant_id (FK)  │       │ ip_address      │  │
│ nome            │       │ user_agent      │  │
│ email           │       │ status          │  │
│ ...             │       │ hash            │  │
└─────────────────┘       │ previous_hash   │  │
                          │ timestamp       │  │
                          │ ...             │  │
                          └─────────────────┘  │
                                    │          │
                                    │          │
                          ┌─────────┴──────┐   │
                          │ saved_filters  │   │
                          ├────────────────┤   │
                          │ id (PK)        │   │
                          │ tenant_id (FK) │<──┘
                          │ user_id (FK)   │
                          │ nome           │
                          │ filters        │
                          │ is_shared      │
                          │ ...            │
                          └────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: audit_logs

**Descricao:** Tabela principal de auditoria compartilhada entre RF050 e RF051. Armazena todos os eventos do sistema com hash chain para garantir imutabilidade e integridade.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | SIM | NULL | FK para tenants (NULL para eventos globais) |
| user_id | UUID | NAO | - | FK para users (usuario que executou acao) |
| session_id | UUID | SIM | NULL | ID da sessao de autenticacao |
| action | VARCHAR(50) | NAO | - | Tipo de acao (CREATE, READ, UPDATE, DELETE, LOGIN, etc) |
| resource_type | VARCHAR(100) | SIM | NULL | Tipo de recurso afetado (livro, ato, usuario, etc) |
| resource_id | UUID | SIM | NULL | ID do recurso afetado |
| old_values | JSONB | SIM | NULL | Estado anterior do recurso (para UPDATE) |
| new_values | JSONB | SIM | NULL | Novo estado do recurso ou dados adicionais |
| ip_address | INET | SIM | NULL | Endereco IP de origem |
| user_agent | TEXT | SIM | NULL | User agent do cliente |
| request_id | VARCHAR(100) | SIM | NULL | ID da requisicao HTTP para rastreamento |
| duration_ms | INTEGER | SIM | NULL | Duracao da operacao em milissegundos |
| status | VARCHAR(20) | NAO | 'SUCCESS' | Status da operacao (SUCCESS, ERROR, DENIED) |
| error_message | TEXT | SIM | NULL | Mensagem de erro se status = ERROR ou DENIED |
| hash | VARCHAR(64) | NAO | - | Hash SHA-256 do log para integridade |
| previous_hash | VARCHAR(64) | SIM | NULL | Hash do log anterior (blockchain chain) |
| storage_tier | VARCHAR(20) | NAO | 'HOT' | Nivel de armazenamento (HOT, WARM, COLD) |
| storage_location | TEXT | SIM | NULL | Localizacao se em cold storage |
| timestamp | TIMESTAMP | NAO | NOW() | Data e hora do evento (UTC) |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao do registro |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_audit_logs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_audit_logs_user | user_id | BTREE | Consulta por usuario |
| idx_audit_logs_timestamp | timestamp | BTREE | Consulta por periodo (DESC) |
| idx_audit_logs_action | action | BTREE | Filtro por tipo de acao |
| idx_audit_logs_resource | (resource_type, resource_id) | BTREE | Historico de entidade especifica |
| idx_audit_logs_status | status | BTREE | Filtro por status (erros, negacoes) |
| idx_audit_logs_session | session_id | BTREE | Rastreamento de sessao |
| idx_audit_logs_compound | (tenant_id, timestamp, action) | BTREE | Query otimizada para consultas combinadas |
| idx_audit_logs_ip | ip_address | BTREE | Rastreamento de IPs suspeitos |
| idx_audit_logs_storage | storage_tier | BTREE | Gestao de retenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_audit_logs | PRIMARY KEY | id | Chave primaria |
| fk_audit_logs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) ON DELETE SET NULL | Multi-tenancy |
| fk_audit_logs_user | FOREIGN KEY | user_id REFERENCES users(id) ON DELETE SET NULL | Usuario auditor |
| chk_audit_logs_action | CHECK | action IN ('CREATE', 'READ', 'UPDATE', 'DELETE', 'LOGIN', 'LOGIN_FAILED', 'LOGOUT', 'ACCESS_DENIED', 'BACKUP', 'BULK_UPDATE', ...) | Acoes validas |
| chk_audit_logs_status | CHECK | status IN ('SUCCESS', 'ERROR', 'DENIED') | Status validos |
| chk_audit_logs_hash | CHECK | LENGTH(hash) = 64 | Hash SHA-256 tem 64 caracteres |
| chk_audit_logs_storage | CHECK | storage_tier IN ('HOT', 'WARM', 'COLD') | Tiers validos |

---

### 2.2 Tabela: saved_filters

**Descricao:** Armazena filtros de consulta salvos pelos usuarios para reutilizacao (UC05). Permite criar filtros personalizados ou compartilhados entre admins do tenant.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para users (dono do filtro) |
| nome | VARCHAR(200) | NAO | - | Nome do filtro |
| descricao | TEXT | SIM | NULL | Descricao opcional do filtro |
| filters | JSONB | NAO | - | Objeto JSON com filtros configurados |
| is_shared | BOOLEAN | NAO | false | Se o filtro e compartilhado no tenant |
| is_default | BOOLEAN | NAO | false | Se e o filtro padrao do usuario |
| color | VARCHAR(7) | SIM | NULL | Cor em hexadecimal para UI (#FF5733) |
| usage_count | INTEGER | NAO | 0 | Contador de vezes que foi usado |
| last_used_at | TIMESTAMP | SIM | NULL | Ultima vez que foi aplicado |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_saved_filters_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_saved_filters_user | user_id | BTREE | Filtros do usuario |
| idx_saved_filters_shared | (tenant_id, is_shared) | BTREE | Filtros compartilhados |
| idx_saved_filters_default | (user_id, is_default) | BTREE | Filtro padrao do usuario |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_saved_filters | PRIMARY KEY | id | Chave primaria |
| fk_saved_filters_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_saved_filters_user | FOREIGN KEY | user_id REFERENCES users(id) | Dono do filtro |
| fk_saved_filters_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_saved_filters_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_saved_filters_nome | UNIQUE | (tenant_id, user_id, nome) | Nome unico por usuario |
| chk_saved_filters_color | CHECK | color ~ '^#[0-9A-Fa-f]{6}$' | Formato hexadecimal |

---

### 2.3 View: audit_logs_recent

**Descricao:** View materializada para consultas rapidas de logs recentes (ultimas 24 horas). Otimiza performance para consultas frequentes sem filtros complexos.

#### Definicao

```sql
CREATE MATERIALIZED VIEW audit_logs_recent AS
SELECT
    id,
    tenant_id,
    user_id,
    session_id,
    action,
    resource_type,
    resource_id,
    status,
    ip_address,
    timestamp,
    error_message
FROM audit_logs
WHERE timestamp >= NOW() - INTERVAL '24 hours'
  AND storage_tier = 'HOT'
ORDER BY timestamp DESC;

CREATE UNIQUE INDEX idx_audit_logs_recent_id ON audit_logs_recent(id);
CREATE INDEX idx_audit_logs_recent_tenant ON audit_logs_recent(tenant_id);
CREATE INDEX idx_audit_logs_recent_timestamp ON audit_logs_recent(timestamp DESC);
```

#### Atualizacao

```sql
-- Atualizar view a cada 5 minutos via job agendado
REFRESH MATERIALIZED VIEW CONCURRENTLY audit_logs_recent;
```

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | audit_logs | Tenant possui muitos logs de auditoria |
| users | 1:N | audit_logs | Usuario executa muitas acoes auditadas |
| tenants | 1:N | saved_filters | Tenant possui muitos filtros salvos |
| users | 1:N | saved_filters | Usuario cria muitos filtros salvos |
| audit_logs | 1:1 | audit_logs | Log referencia log anterior via previous_hash |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF051 - Consulta de Logs
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- NOTA: A tabela audit_logs e compartilhada com RF050
-- Apenas indices adicionais e views sao criados aqui

-- ---------------------------------------------
-- Indices Adicionais para Consultas (RF051)
-- ---------------------------------------------

-- Indice composto para consultas complexas
CREATE INDEX IF NOT EXISTS idx_audit_logs_compound
    ON audit_logs(tenant_id, timestamp DESC, action)
    WHERE storage_tier = 'HOT';

-- Indice para filtro por IP (deteccao de ataques)
CREATE INDEX IF NOT EXISTS idx_audit_logs_ip
    ON audit_logs(ip_address)
    WHERE status IN ('ERROR', 'DENIED');

-- Indice para gestao de storage tiers
CREATE INDEX IF NOT EXISTS idx_audit_logs_storage
    ON audit_logs(storage_tier, timestamp)
    WHERE storage_tier != 'HOT';

-- Comentarios
COMMENT ON INDEX idx_audit_logs_compound IS 'Indice otimizado para consultas combinadas de logs';
COMMENT ON INDEX idx_audit_logs_ip IS 'Rastreamento de IPs com tentativas de acesso negadas';
COMMENT ON INDEX idx_audit_logs_storage IS 'Gestao de politica de retencao e storage tiers';


-- ---------------------------------------------
-- Tabela: saved_filters
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS saved_filters (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    filters JSONB NOT NULL,
    is_shared BOOLEAN NOT NULL DEFAULT false,
    is_default BOOLEAN NOT NULL DEFAULT false,
    color VARCHAR(7),
    usage_count INTEGER NOT NULL DEFAULT 0,
    last_used_at TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_saved_filters_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_saved_filters_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_saved_filters_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_saved_filters_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_saved_filters_nome
        UNIQUE (tenant_id, user_id, nome),

    -- Check Constraints
    CONSTRAINT chk_saved_filters_color
        CHECK (color IS NULL OR color ~ '^#[0-9A-Fa-f]{6}$'),
    CONSTRAINT chk_saved_filters_usage
        CHECK (usage_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_saved_filters_tenant
    ON saved_filters(tenant_id);
CREATE INDEX IF NOT EXISTS idx_saved_filters_user
    ON saved_filters(user_id);
CREATE INDEX IF NOT EXISTS idx_saved_filters_shared
    ON saved_filters(tenant_id, is_shared)
    WHERE is_shared = true;
CREATE INDEX IF NOT EXISTS idx_saved_filters_default
    ON saved_filters(user_id, is_default)
    WHERE is_default = true;
CREATE INDEX IF NOT EXISTS idx_saved_filters_active
    ON saved_filters(ativo, tenant_id)
    WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE saved_filters IS 'Filtros de consulta salvos pelos usuarios para reutilizacao';
COMMENT ON COLUMN saved_filters.id IS 'Identificador unico';
COMMENT ON COLUMN saved_filters.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN saved_filters.user_id IS 'Usuario dono do filtro';
COMMENT ON COLUMN saved_filters.nome IS 'Nome do filtro';
COMMENT ON COLUMN saved_filters.descricao IS 'Descricao opcional do filtro';
COMMENT ON COLUMN saved_filters.filters IS 'Objeto JSON com configuracao dos filtros';
COMMENT ON COLUMN saved_filters.is_shared IS 'Se o filtro e compartilhado com outros admins';
COMMENT ON COLUMN saved_filters.is_default IS 'Se e o filtro padrao aplicado automaticamente';
COMMENT ON COLUMN saved_filters.color IS 'Cor em hexadecimal para visualizacao (#FF5733)';
COMMENT ON COLUMN saved_filters.usage_count IS 'Contador de utilizacoes do filtro';
COMMENT ON COLUMN saved_filters.last_used_at IS 'Data/hora da ultima utilizacao';


-- ---------------------------------------------
-- View Materializada: audit_logs_recent
-- ---------------------------------------------
CREATE MATERIALIZED VIEW IF NOT EXISTS audit_logs_recent AS
SELECT
    id,
    tenant_id,
    user_id,
    session_id,
    action,
    resource_type,
    resource_id,
    status,
    ip_address,
    user_agent,
    error_message,
    timestamp
FROM audit_logs
WHERE timestamp >= NOW() - INTERVAL '24 hours'
  AND storage_tier = 'HOT'
ORDER BY timestamp DESC;

-- Indices na view materializada
CREATE UNIQUE INDEX IF NOT EXISTS idx_audit_logs_recent_id
    ON audit_logs_recent(id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_recent_tenant
    ON audit_logs_recent(tenant_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_recent_timestamp
    ON audit_logs_recent(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_audit_logs_recent_action
    ON audit_logs_recent(action);
CREATE INDEX IF NOT EXISTS idx_audit_logs_recent_status
    ON audit_logs_recent(status);

-- Comentarios
COMMENT ON MATERIALIZED VIEW audit_logs_recent IS 'View otimizada para consultas rapidas de logs das ultimas 24 horas';


-- ---------------------------------------------
-- Funcao: refresh_audit_logs_recent
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION refresh_audit_logs_recent()
RETURNS void AS $$
BEGIN
    REFRESH MATERIALIZED VIEW CONCURRENTLY audit_logs_recent;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION refresh_audit_logs_recent IS 'Atualiza view materializada de logs recentes (executar a cada 5 minutos)';


-- ---------------------------------------------
-- Trigger: increment_filter_usage
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION increment_filter_usage()
RETURNS TRIGGER AS $$
BEGIN
    -- Este trigger seria disparado pela aplicacao
    -- ao aplicar um filtro salvo
    NEW.usage_count := COALESCE(NEW.usage_count, 0) + 1;
    NEW.last_used_at := NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION increment_filter_usage IS 'Incrementa contador de uso do filtro quando aplicado';


-- ---------------------------------------------
-- Trigger: ensure_single_default_filter
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION ensure_single_default_filter()
RETURNS TRIGGER AS $$
BEGIN
    -- Se marcando como default, desmarcar outros
    IF NEW.is_default = true THEN
        UPDATE saved_filters
        SET is_default = false
        WHERE user_id = NEW.user_id
          AND id != NEW.id
          AND is_default = true;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_ensure_single_default_filter
    BEFORE INSERT OR UPDATE ON saved_filters
    FOR EACH ROW
    WHEN (NEW.is_default = true)
    EXECUTE FUNCTION ensure_single_default_filter();

COMMENT ON FUNCTION ensure_single_default_filter IS 'Garante que usuario tenha apenas um filtro padrao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- ---------------------------------------------
-- Filtros Sugeridos pelo Sistema
-- ---------------------------------------------
-- Estes filtros sao criados automaticamente
-- para todos os admins na primeira utilizacao

-- Filtro: Erros Hoje
INSERT INTO saved_filters (tenant_id, user_id, nome, descricao, filters, is_shared, color, created_by)
VALUES
    (
        :tenant_id,
        :user_id,
        'Erros Hoje',
        'Logs com status ERROR das ultimas 24h',
        '{
            "period": "24h",
            "status": ["ERROR"],
            "order_by": "timestamp",
            "order": "desc"
        }'::jsonb,
        true,
        '#FF5733',
        :user_id
    );

-- Filtro: Acessos Negados
INSERT INTO saved_filters (tenant_id, user_id, nome, descricao, filters, is_shared, color, created_by)
VALUES
    (
        :tenant_id,
        :user_id,
        'Acessos Negados',
        'Logs de tentativas de acesso negadas',
        '{
            "status": ["DENIED"],
            "action": ["ACCESS_DENIED", "LOGIN_FAILED"],
            "order_by": "timestamp",
            "order": "desc"
        }'::jsonb,
        true,
        '#C70039',
        :user_id
    );

-- Filtro: Alteracoes Criticas
INSERT INTO saved_filters (tenant_id, user_id, nome, descricao, filters, is_shared, color, created_by)
VALUES
    (
        :tenant_id,
        :user_id,
        'Alteracoes Criticas',
        'Updates em configuracoes e dados sensiveis',
        '{
            "action": ["UPDATE", "DELETE"],
            "resource_type": ["tenant", "user", "permission", "config"],
            "status": ["SUCCESS"],
            "order_by": "timestamp",
            "order": "desc"
        }'::jsonb,
        true,
        '#FFC300',
        :user_id
    );

-- Filtro: Logins Suspeitos
INSERT INTO saved_filters (tenant_id, user_id, nome, descricao, filters, is_shared, color, created_by)
VALUES
    (
        :tenant_id,
        :user_id,
        'Logins Suspeitos',
        'Logins de IPs desconhecidos ou multiplas tentativas falhas',
        '{
            "action": ["LOGIN_SUCCESS", "LOGIN_FAILED"],
            "period": "7d",
            "order_by": "timestamp",
            "order": "desc"
        }'::jsonb,
        true,
        '#DAF7A6',
        :user_id
    );
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Tabela audit_logs Compartilhada:** RF051 reutiliza a tabela audit_logs criada pelo RF050, adicionando apenas indices especificos para otimizar consultas complexas.

- **View Materializada:** A view `audit_logs_recent` oferece performance superior para consultas frequentes de logs recentes (dashboard, monitoramento em tempo real).

- **Tabela saved_filters:** Permite que admins salvem combinacoes de filtros complexos, melhorando UX e produtividade.

- **Indices Compostos:** O indice `idx_audit_logs_compound` otimiza a query mais comum: filtrar por tenant, ordenar por timestamp e filtrar por acao.

### Consideracoes de Performance

- **Hot/Warm/Cold Storage:** Sistema de tiers permite mover logs antigos para storage mais barato, mantendo consultas recentes rapidas.

- **Materialized View:** Atualizada a cada 5 minutos via job, oferece consultas instantaneas para dashboard.

- **Indices Parciais:** Varios indices usam clausula WHERE para indexar apenas subconjunto relevante (ex: apenas logs com status ERROR/DENIED).

- **JSONB para Filtros:** Permite armazenar configuracoes complexas de filtros sem criar multiplas colunas.

### Notas sobre Retencao

- **Logs Recentes (0-90 dias):** HOT storage, queries rapidas via indices BTREE
- **Logs Intermediarios (90-365 dias):** WARM storage, ainda consultaveis mas com latencia maior
- **Logs Antigos (1-5 anos):** COLD storage (S3 Glacier), requer restauracao para consulta

### Seguranca e Integridade

- **Imutabilidade:** Triggers do RF050 impedem UPDATE/DELETE em audit_logs
- **Hash Chain:** Cada log referencia hash do anterior, formando cadeia imutavel
- **Isolamento Multi-tenant:** Todos os indices incluem tenant_id para performance

### Exportacao de Dados

- **Formatos Suportados:** CSV, JSON, JSON Lines
- **Limite de Exportacao:** 100.000 registros por exportacao
- **Background Jobs:** Exportacoes grandes processadas em background com notificacao

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Versao inicial |
