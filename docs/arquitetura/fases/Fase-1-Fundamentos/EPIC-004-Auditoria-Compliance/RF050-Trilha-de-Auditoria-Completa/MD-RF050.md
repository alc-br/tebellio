# Modelo de Dados - RF050

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF050 - Trilha de Auditoria Completa]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │    audit_logs       │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ user_id (FK)        │  │
└─────────────────┘       │ session_id (FK)     │  │
                          │ action              │  │
                          │ resource_type       │  │
┌─────────────────┐       │ resource_id         │  │
│     users       │       │ old_values          │  │
├─────────────────┤       │ new_values          │  │
│ id (PK)         │──────>│ ip_address          │  │
│ tenant_id (FK)  │<──┐   │ user_agent          │  │
│ ...             │   │   │ timestamp           │  │
└─────────────────┘   │   │ hash                │  │
                      │   │ previous_hash       │  │
                      │   │ ...                 │  │
                      │   └─────────────────────┘  │
                      │              │             │
                      │              │             │
                      │   ┌──────────┴──────────┐  │
                      │   │ audit_retention     │  │
                      │   ├─────────────────────┤  │
                      │   │ id (PK)             │  │
                      │   │ tenant_id (FK)      │<─┘
                      │   │ log_type            │
                      │   │ hot_days            │
                      │   │ cold_days           │
                      │   │ ...                 │
                      │   └─────────────────────┘
                      │
                      │   ┌─────────────────────┐
                      │   │ user_sessions       │
                      │   ├─────────────────────┤
                      │   │ id (PK)             │
                      │   │ tenant_id (FK)      │<─┘
                      └──>│ user_id (FK)        │
                          │ login_at            │
                          │ logout_at           │
                          │ ...                 │
                          └─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: audit_logs

**Descricao:** Tabela principal de auditoria que armazena de forma imutavel todos os eventos do sistema, incluindo acoes de usuarios, acessos, alteracoes de dados e eventos de sistema.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| timestamp | TIMESTAMP | NAO | NOW() | Data/hora UTC do evento |
| user_id | UUID | SIM | NULL | Usuario que executou a acao (NULL para eventos de sistema) |
| session_id | UUID | SIM | NULL | Sessao do usuario |
| action | VARCHAR(50) | NAO | - | Acao executada (CREATE, READ, UPDATE, DELETE, LOGIN, etc) |
| resource_type | VARCHAR(100) | NAO | - | Tipo do recurso afetado (livro, ato, documento, user, etc) |
| resource_id | UUID | SIM | NULL | ID do recurso afetado |
| old_values | JSONB | SIM | NULL | Valores antes da alteracao (para UPDATE/DELETE) |
| new_values | JSONB | SIM | NULL | Valores apos alteracao (para CREATE/UPDATE) |
| ip_address | INET | SIM | NULL | Endereco IP de origem |
| user_agent | TEXT | SIM | NULL | Browser/cliente utilizado |
| request_id | UUID | SIM | NULL | ID da requisicao HTTP |
| duration_ms | INTEGER | SIM | NULL | Tempo de execucao em milissegundos |
| status | VARCHAR(20) | NAO | 'SUCCESS' | Status da operacao (SUCCESS, ERROR, DENIED) |
| error_message | TEXT | SIM | NULL | Mensagem de erro (se houver) |
| hash | VARCHAR(64) | NAO | - | Hash SHA-256 de integridade do registro |
| previous_hash | VARCHAR(64) | SIM | NULL | Hash do registro anterior (blockchain chain) |
| signature | TEXT | SIM | NULL | Assinatura digital do registro |
| metadata | JSONB | SIM | NULL | Metadados adicionais especificos do evento |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_audit_logs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_audit_logs_timestamp | timestamp DESC | BTREE | Performance em ordenacao temporal |
| idx_audit_logs_user | user_id | BTREE | Busca por usuario |
| idx_audit_logs_action | action | BTREE | Filtro por tipo de acao |
| idx_audit_logs_resource | (resource_type, resource_id) | BTREE | Busca por recurso especifico |
| idx_audit_logs_status | status | BTREE | Filtro por status |
| idx_audit_logs_session | session_id | BTREE | Busca por sessao |
| idx_audit_logs_ip | ip_address | BTREE | Analise de acesso por IP |
| idx_audit_logs_tenant_timestamp | (tenant_id, timestamp DESC) | BTREE | Query otimizada tenant+data |
| idx_audit_logs_metadata | metadata | GIN | Busca em campos JSONB |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_audit_logs | PRIMARY KEY | id | Chave primaria |
| fk_audit_logs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_audit_logs_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario executor |
| fk_audit_logs_session | FOREIGN KEY | session_id REFERENCES user_sessions(id) | Sessao relacionada |
| chk_audit_logs_status | CHECK | status IN ('SUCCESS', 'ERROR', 'DENIED') | Status valido |
| chk_audit_logs_hash | CHECK | LENGTH(hash) = 64 | Hash SHA-256 valido |
| chk_audit_logs_duration | CHECK | duration_ms >= 0 | Duracao nao negativa |

---

### 2.2 Tabela: audit_retention

**Descricao:** Configuracao de politicas de retencao de logs por tipo e tenant, definindo ciclo de vida em hot/warm/cold storage.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| log_type | VARCHAR(50) | NAO | - | Tipo de log (ACCESS, CRUD, SECURITY, FINANCIAL, LEGAL) |
| hot_days | INTEGER | NAO | 365 | Dias em hot storage (SSD) |
| warm_days | INTEGER | NAO | 730 | Dias em warm storage (HDD) |
| cold_days | INTEGER | NAO | 1825 | Dias em cold storage (S3 IA) - 5 anos padrao |
| archive_days | INTEGER | NAO | 0 | Dias em arquivo morto (0=permanente) |
| compress | BOOLEAN | NAO | true | Compactar ao mover para cold storage |
| encrypt | BOOLEAN | NAO | true | Criptografar em repouso |
| legal_hold | BOOLEAN | NAO | false | Flag de retencao legal (ignora politica) |
| ativo | BOOLEAN | NAO | true | Politica ativa |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_audit_retention_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_audit_retention_type | log_type | BTREE | Busca por tipo de log |
| idx_audit_retention_active | ativo | BTREE | Filtro de politicas ativas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_audit_retention | PRIMARY KEY | id | Chave primaria |
| fk_audit_retention_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_audit_retention_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_audit_retention_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_audit_retention_type | UNIQUE | (tenant_id, log_type) | Tipo unico por tenant |
| chk_audit_retention_hot | CHECK | hot_days > 0 | Hot storage minimo |
| chk_audit_retention_cold | CHECK | cold_days >= 1825 | Cold storage minimo 5 anos |

---

### 2.3 Tabela: user_sessions

**Descricao:** Registro de sessoes de usuarios para rastreamento de login/logout e duracao de acesso.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para users |
| login_at | TIMESTAMP | NAO | NOW() | Timestamp de login |
| logout_at | TIMESTAMP | SIM | NULL | Timestamp de logout (NULL se ativa) |
| ip_address | INET | NAO | - | IP de origem do login |
| user_agent | TEXT | NAO | - | Browser/cliente do login |
| device_fingerprint | VARCHAR(255) | SIM | NULL | Identificacao unica do dispositivo |
| auth_method | VARCHAR(50) | NAO | 'PASSWORD' | Metodo de autenticacao (PASSWORD, MFA, API_TOKEN, SSO) |
| duration_seconds | INTEGER | SIM | NULL | Duracao da sessao em segundos |
| is_active | BOOLEAN | NAO | true | Sessao ativa |
| logout_reason | VARCHAR(50) | SIM | NULL | Motivo do logout (EXPLICIT, TIMEOUT, FORCED, ERROR) |
| mfa_validated | BOOLEAN | NAO | false | MFA foi validado nesta sessao |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_user_sessions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_user_sessions_user | user_id | BTREE | Busca por usuario |
| idx_user_sessions_active | is_active | BTREE | Filtro de sessoes ativas |
| idx_user_sessions_login | login_at DESC | BTREE | Ordenacao por data login |
| idx_user_sessions_ip | ip_address | BTREE | Analise por IP |
| idx_user_sessions_device | device_fingerprint | BTREE | Deteccao de dispositivos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_user_sessions | PRIMARY KEY | id | Chave primaria |
| fk_user_sessions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_user_sessions_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario da sessao |
| chk_user_sessions_logout | CHECK | logout_at IS NULL OR logout_at >= login_at | Logout apos login |
| chk_user_sessions_duration | CHECK | duration_seconds IS NULL OR duration_seconds >= 0 | Duracao valida |

---

### 2.4 Tabela: audit_integrity_check

**Descricao:** Registro de verificacoes de integridade da cadeia de hash dos logs de auditoria.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| check_at | TIMESTAMP | NAO | NOW() | Data/hora da verificacao |
| check_type | VARCHAR(50) | NAO | - | Tipo (HASH_CHAIN, SIGNATURE, COUNT) |
| start_log_id | UUID | NAO | - | Primeiro log verificado |
| end_log_id | UUID | NAO | - | Ultimo log verificado |
| total_checked | INTEGER | NAO | 0 | Total de logs verificados |
| total_failed | INTEGER | NAO | 0 | Total de falhas detectadas |
| status | VARCHAR(20) | NAO | 'SUCCESS' | Status (SUCCESS, FAILED, WARNING) |
| error_details | JSONB | SIM | NULL | Detalhes de erros encontrados |
| execution_time_ms | INTEGER | NAO | 0 | Tempo de execucao |
| performed_by | UUID | SIM | NULL | Usuario que solicitou (NULL=automatico) |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_audit_integrity_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_audit_integrity_check_at | check_at DESC | BTREE | Ordenacao por data |
| idx_audit_integrity_status | status | BTREE | Filtro por status |
| idx_audit_integrity_type | check_type | BTREE | Filtro por tipo |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_audit_integrity | PRIMARY KEY | id | Chave primaria |
| fk_audit_integrity_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_audit_integrity_user | FOREIGN KEY | performed_by REFERENCES users(id) | Usuario solicitante |
| chk_audit_integrity_total | CHECK | total_checked >= total_failed | Total checked >= failed |
| chk_audit_integrity_status | CHECK | status IN ('SUCCESS', 'FAILED', 'WARNING') | Status valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | audit_logs | Tenant possui muitos logs de auditoria |
| users | 1:N | audit_logs | Usuario executa multiplas acoes auditadas |
| user_sessions | 1:N | audit_logs | Sessao pode gerar multiplos eventos |
| tenants | 1:N | audit_retention | Tenant possui politicas de retencao |
| tenants | 1:N | user_sessions | Tenant possui multiplas sessoes de usuarios |
| users | 1:N | user_sessions | Usuario pode ter multiplas sessoes |
| tenants | 1:N | audit_integrity_check | Tenant possui verificacoes de integridade |
| users | 1:N | audit_retention | Usuario cria/atualiza politicas |
| users | 1:N | audit_integrity_check | Usuario pode solicitar verificacoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF050 - Trilha de Auditoria Completa
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: audit_logs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    timestamp TIMESTAMP NOT NULL DEFAULT NOW(),
    user_id UUID,
    session_id UUID,
    action VARCHAR(50) NOT NULL,
    resource_type VARCHAR(100) NOT NULL,
    resource_id UUID,
    old_values JSONB,
    new_values JSONB,
    ip_address INET,
    user_agent TEXT,
    request_id UUID,
    duration_ms INTEGER,
    status VARCHAR(20) NOT NULL DEFAULT 'SUCCESS',
    error_message TEXT,
    hash VARCHAR(64) NOT NULL,
    previous_hash VARCHAR(64),
    signature TEXT,
    metadata JSONB,

    -- Foreign Keys
    CONSTRAINT fk_audit_logs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_audit_logs_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_audit_logs_session
        FOREIGN KEY (session_id) REFERENCES user_sessions(id),

    -- Check Constraints
    CONSTRAINT chk_audit_logs_status
        CHECK (status IN ('SUCCESS', 'ERROR', 'DENIED')),
    CONSTRAINT chk_audit_logs_hash
        CHECK (LENGTH(hash) = 64),
    CONSTRAINT chk_audit_logs_duration
        CHECK (duration_ms IS NULL OR duration_ms >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_audit_logs_tenant
    ON audit_logs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_timestamp
    ON audit_logs(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_audit_logs_user
    ON audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_action
    ON audit_logs(action);
CREATE INDEX IF NOT EXISTS idx_audit_logs_resource
    ON audit_logs(resource_type, resource_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_status
    ON audit_logs(status);
CREATE INDEX IF NOT EXISTS idx_audit_logs_session
    ON audit_logs(session_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_ip
    ON audit_logs(ip_address);
CREATE INDEX IF NOT EXISTS idx_audit_logs_tenant_timestamp
    ON audit_logs(tenant_id, timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_audit_logs_metadata
    ON audit_logs USING GIN(metadata);

-- Comentarios
COMMENT ON TABLE audit_logs IS 'Registro imutavel de todos os eventos do sistema para auditoria completa';
COMMENT ON COLUMN audit_logs.id IS 'Identificador unico do evento de auditoria';
COMMENT ON COLUMN audit_logs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN audit_logs.timestamp IS 'Data/hora UTC do evento';
COMMENT ON COLUMN audit_logs.action IS 'Tipo de acao executada (CREATE, UPDATE, DELETE, LOGIN, etc)';
COMMENT ON COLUMN audit_logs.resource_type IS 'Tipo do recurso afetado (livro, ato, documento, etc)';
COMMENT ON COLUMN audit_logs.old_values IS 'Estado anterior do recurso (UPDATE/DELETE)';
COMMENT ON COLUMN audit_logs.new_values IS 'Estado posterior do recurso (CREATE/UPDATE)';
COMMENT ON COLUMN audit_logs.hash IS 'Hash SHA-256 para integridade do registro';
COMMENT ON COLUMN audit_logs.previous_hash IS 'Hash do registro anterior para chain de integridade';

-- Trigger para prevenir UPDATE/DELETE (imutabilidade)
CREATE OR REPLACE FUNCTION prevent_audit_logs_modification()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'audit_logs e uma tabela append-only. Modificacoes nao sao permitidas.';
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_audit_logs_prevent_update
    BEFORE UPDATE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION prevent_audit_logs_modification();

CREATE TRIGGER trg_audit_logs_prevent_delete
    BEFORE DELETE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION prevent_audit_logs_modification();


-- ---------------------------------------------
-- Tabela: audit_retention
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS audit_retention (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    log_type VARCHAR(50) NOT NULL,
    hot_days INTEGER NOT NULL DEFAULT 365,
    warm_days INTEGER NOT NULL DEFAULT 730,
    cold_days INTEGER NOT NULL DEFAULT 1825,
    archive_days INTEGER NOT NULL DEFAULT 0,
    compress BOOLEAN NOT NULL DEFAULT true,
    encrypt BOOLEAN NOT NULL DEFAULT true,
    legal_hold BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_audit_retention_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_audit_retention_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_audit_retention_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_audit_retention_type
        UNIQUE (tenant_id, log_type),

    -- Check Constraints
    CONSTRAINT chk_audit_retention_hot
        CHECK (hot_days > 0),
    CONSTRAINT chk_audit_retention_cold
        CHECK (cold_days >= 1825)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_audit_retention_tenant
    ON audit_retention(tenant_id);
CREATE INDEX IF NOT EXISTS idx_audit_retention_type
    ON audit_retention(log_type);
CREATE INDEX IF NOT EXISTS idx_audit_retention_active
    ON audit_retention(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE audit_retention IS 'Politicas de retencao de logs por tipo e tenant';
COMMENT ON COLUMN audit_retention.log_type IS 'Tipo de log (ACCESS, CRUD, SECURITY, FINANCIAL, LEGAL)';
COMMENT ON COLUMN audit_retention.hot_days IS 'Dias em hot storage (SSD)';
COMMENT ON COLUMN audit_retention.cold_days IS 'Dias em cold storage - minimo 5 anos (1825 dias)';
COMMENT ON COLUMN audit_retention.legal_hold IS 'Flag de retencao legal - ignora politica automatica';


-- ---------------------------------------------
-- Tabela: user_sessions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS user_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    login_at TIMESTAMP NOT NULL DEFAULT NOW(),
    logout_at TIMESTAMP,
    ip_address INET NOT NULL,
    user_agent TEXT NOT NULL,
    device_fingerprint VARCHAR(255),
    auth_method VARCHAR(50) NOT NULL DEFAULT 'PASSWORD',
    duration_seconds INTEGER,
    is_active BOOLEAN NOT NULL DEFAULT true,
    logout_reason VARCHAR(50),
    mfa_validated BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_user_sessions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_user_sessions_user
        FOREIGN KEY (user_id) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_user_sessions_logout
        CHECK (logout_at IS NULL OR logout_at >= login_at),
    CONSTRAINT chk_user_sessions_duration
        CHECK (duration_seconds IS NULL OR duration_seconds >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_user_sessions_tenant
    ON user_sessions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_user_sessions_user
    ON user_sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_user_sessions_active
    ON user_sessions(is_active) WHERE is_active = true;
CREATE INDEX IF NOT EXISTS idx_user_sessions_login
    ON user_sessions(login_at DESC);
CREATE INDEX IF NOT EXISTS idx_user_sessions_ip
    ON user_sessions(ip_address);
CREATE INDEX IF NOT EXISTS idx_user_sessions_device
    ON user_sessions(device_fingerprint);

-- Comentarios
COMMENT ON TABLE user_sessions IS 'Registro de sessoes de usuarios para rastreamento de acesso';
COMMENT ON COLUMN user_sessions.device_fingerprint IS 'Identificacao unica do dispositivo para deteccao de anomalias';
COMMENT ON COLUMN user_sessions.auth_method IS 'Metodo de autenticacao (PASSWORD, MFA, API_TOKEN, SSO)';
COMMENT ON COLUMN user_sessions.logout_reason IS 'Motivo do logout (EXPLICIT, TIMEOUT, FORCED, ERROR)';


-- ---------------------------------------------
-- Tabela: audit_integrity_check
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS audit_integrity_check (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    check_at TIMESTAMP NOT NULL DEFAULT NOW(),
    check_type VARCHAR(50) NOT NULL,
    start_log_id UUID NOT NULL,
    end_log_id UUID NOT NULL,
    total_checked INTEGER NOT NULL DEFAULT 0,
    total_failed INTEGER NOT NULL DEFAULT 0,
    status VARCHAR(20) NOT NULL DEFAULT 'SUCCESS',
    error_details JSONB,
    execution_time_ms INTEGER NOT NULL DEFAULT 0,
    performed_by UUID,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_audit_integrity_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_audit_integrity_user
        FOREIGN KEY (performed_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_audit_integrity_total
        CHECK (total_checked >= total_failed),
    CONSTRAINT chk_audit_integrity_status
        CHECK (status IN ('SUCCESS', 'FAILED', 'WARNING'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_audit_integrity_tenant
    ON audit_integrity_check(tenant_id);
CREATE INDEX IF NOT EXISTS idx_audit_integrity_check_at
    ON audit_integrity_check(check_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_integrity_status
    ON audit_integrity_check(status);
CREATE INDEX IF NOT EXISTS idx_audit_integrity_type
    ON audit_integrity_check(check_type);

-- Comentarios
COMMENT ON TABLE audit_integrity_check IS 'Registro de verificacoes de integridade da cadeia de auditoria';
COMMENT ON COLUMN audit_integrity_check.check_type IS 'Tipo de verificacao (HASH_CHAIN, SIGNATURE, COUNT)';
COMMENT ON COLUMN audit_integrity_check.error_details IS 'JSON com detalhes de falhas detectadas';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Dados Iniciais - Politicas de Retencao Padrao
-- =============================================

-- Inserir politicas de retencao padrao para o tenant de sistema
-- Nota: Executar apos criacao do tenant e usuario admin

/*
INSERT INTO audit_retention (tenant_id, log_type, hot_days, warm_days, cold_days, archive_days, created_by)
VALUES
    -- Logs de acesso: 1 ano hot, 4 anos cold
    ('tenant-system-uuid', 'ACCESS', 365, 0, 1825, 0, 'admin-user-uuid'),

    -- Logs de CRUD: 2 anos hot, 3 anos cold
    ('tenant-system-uuid', 'CRUD', 730, 0, 1825, 0, 'admin-user-uuid'),

    -- Logs de seguranca: 2 anos hot, 5 anos cold (total 7 anos)
    ('tenant-system-uuid', 'SECURITY', 730, 0, 2555, 0, 'admin-user-uuid'),

    -- Logs financeiros: 2 anos hot, 8 anos cold (total 10 anos)
    ('tenant-system-uuid', 'FINANCIAL', 730, 0, 3650, 0, 'admin-user-uuid'),

    -- Logs legais: permanente (archive_days=0)
    ('tenant-system-uuid', 'LEGAL', 730, 0, 1825, 0, 'admin-user-uuid');
*/
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Imutabilidade**: A tabela `audit_logs` possui triggers que previnem UPDATE e DELETE, garantindo que registros nunca sejam modificados ou removidos
- **Hash Chain**: Implementacao de blockchain-like hash chain usando os campos `hash` e `previous_hash` para deteccao de adulteracao
- **Particionamento**: Recomenda-se particionar `audit_logs` por timestamp (mensal ou trimestral) para melhor performance em grandes volumes
- **JSONB para Flexibilidade**: Campos `old_values`, `new_values` e `metadata` em JSONB permitem armazenar estruturas diversas sem alterar schema
- **Multi-tenancy**: Todos os indices incluem `tenant_id` para performance otimizada em ambientes multi-tenant

### 6.2 Consideracoes de Performance

- **Indices Compostos**: Indice `idx_audit_logs_tenant_timestamp` otimiza queries comuns de listagem por tenant e periodo
- **GIN Index**: Indice GIN em `metadata` permite buscas eficientes em campos JSON
- **Partial Index**: Indice parcial em `is_active` de `user_sessions` otimiza queries de sessoes ativas
- **Write Performance**: Considerar uso de batch inserts assincronos para nao impactar performance de operacoes principais
- **Arquivamento**: Implementar processo de arquivamento automatico para mover logs antigos para cold storage (S3, Glacier)

### 6.3 Seguranca e Compliance

- **Retencao Minima**: Constraints garantem minimo de 5 anos em `cold_days` conforme requisito RN-050.3
- **Legal Hold**: Flag `legal_hold` permite preservacao indefinida de logs sob investigacao legal
- **Mascaramento**: Implementar funcao de mascaramento para dados sensiveis antes de persistir em `old_values`/`new_values`
- **Criptografia**: Logs em cold storage devem ser criptografados (flag `encrypt` em `audit_retention`)

### 6.4 Notas sobre Implementacao

- **Trigger de Hash**: Criar trigger para calcular automaticamente `hash` e `previous_hash` no INSERT
- **Job de Integridade**: Implementar job diario para executar verificacao de hash chain
- **Job de Retencao**: Implementar job diario (03:00) para mover logs conforme politica de retencao
- **Alertas**: Configurar alertas criticos para falhas na verificacao de integridade
- **Replicacao**: Considerar replicacao sIncrona para replica read-only de audit_logs

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
