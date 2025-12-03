# Modelo de Dados - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────┐       ┌─────────────────────┐
│      tenants        │       │       users         │
├─────────────────────┤       ├─────────────────────┤
│ id (PK)             │──┐    │ id (PK)             │
│ nome                │  │    │ tenant_id (FK)      │──┐
│ status              │  └───>│ email               │  │
│ created_at          │       │ password_hash       │  │
│ created_by          │       │ ativo               │  │
│ updated_at          │       │ created_at          │  │
│ updated_by          │       │ created_by          │  │
└─────────────────────┘       │ updated_at          │  │
                              │ updated_by          │  │
                              └─────────────────────┘  │
                                        │              │
                                        │              │
                              ┌─────────┴─────────┐    │
                              │ security_logs     │    │
                              ├───────────────────┤    │
                              │ id (PK)           │    │
                              │ tenant_id (FK)    │<───┘
                              │ user_id (FK)      │
                              │ event_type        │
                              │ severity          │
                              │ ip_address        │
                              │ user_agent        │
                              │ endpoint          │
                              │ request_data      │
                              │ details           │
                              │ timestamp         │
                              └───────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: tenants

**Descricao:** Tabela central para isolamento multi-tenant. Armazena informacoes de cada cartorio/organizacao no sistema.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| nome | VARCHAR(200) | NAO | - | Nome do cartorio/organizacao |
| cnpj | VARCHAR(18) | NAO | - | CNPJ do cartorio |
| status | VARCHAR(20) | NAO | 'ATIVO' | Status: ATIVO, SUSPENSO, INATIVO |
| email_contato | VARCHAR(255) | SIM | NULL | Email de contato do cartorio |
| telefone | VARCHAR(20) | SIM | NULL | Telefone de contato |
| endereco | TEXT | SIM | NULL | Endereco completo |
| configuracoes | JSONB | SIM | NULL | Configuracoes especificas do tenant |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou (sistema para primeiro tenant) |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_tenants_cnpj | cnpj | BTREE | Performance em busca por CNPJ |
| idx_tenants_status | status | BTREE | Performance em filtro por status |
| idx_tenants_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_tenants | PRIMARY KEY | id | Chave primaria |
| uq_tenants_cnpj | UNIQUE | cnpj | CNPJ unico no sistema |
| chk_tenants_status | CHECK | status IN ('ATIVO', 'SUSPENSO', 'INATIVO') | Status validos |

---

### 2.2 Tabela: users

**Descricao:** Usuarios do sistema vinculados a um tenant especifico. Todo usuario pertence a um cartorio.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| email | VARCHAR(255) | NAO | - | Email do usuario (login) |
| password_hash | VARCHAR(255) | NAO | - | Hash bcrypt da senha |
| nome_completo | VARCHAR(200) | NAO | - | Nome completo do usuario |
| roles | VARCHAR(50)[] | NAO | ARRAY['USER'] | Roles do usuario: ADMIN, USER, READONLY |
| ultimo_login | TIMESTAMP | SIM | NULL | Data/hora do ultimo login |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_users_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_users_email | email | BTREE | Performance em autenticacao |
| idx_users_tenant_email | (tenant_id, email) | BTREE | Performance em queries combinadas |
| idx_users_ativo | ativo | BTREE | Performance em filtro de usuarios ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_users | PRIMARY KEY | id | Chave primaria |
| fk_users_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_users_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_users_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_users_tenant_email | UNIQUE | (tenant_id, email) | Email unico por tenant |
| chk_users_email | CHECK | email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$' | Email valido |

---

### 2.3 Tabela: security_logs

**Descricao:** Registro de eventos de seguranca relacionados ao isolamento de tenant e tentativas de acesso.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | SIM | NULL | Tenant envolvido (null se cross-tenant) |
| user_id | UUID | SIM | NULL | Usuario envolvido |
| event_type | VARCHAR(50) | NAO | - | Tipo: CROSS_TENANT_ACCESS, TOKEN_MANIPULATION, etc |
| severity | VARCHAR(20) | NAO | - | Severidade: INFO, ALERTA, CRITICO |
| ip_address | VARCHAR(45) | SIM | NULL | IP de origem (suporta IPv6) |
| user_agent | TEXT | SIM | NULL | Browser/cliente usado |
| endpoint | VARCHAR(255) | SIM | NULL | Endpoint acessado |
| request_data | JSONB | SIM | NULL | Dados da requisicao (sanitizados) |
| tenant_id_token | UUID | SIM | NULL | Tenant do token (origem) |
| tenant_id_recurso | UUID | SIM | NULL | Tenant do recurso (destino) |
| recurso_tipo | VARCHAR(50) | SIM | NULL | Tipo do recurso tentado |
| recurso_id | UUID | SIM | NULL | ID do recurso tentado |
| details | TEXT | SIM | NULL | Detalhes adicionais do evento |
| timestamp | TIMESTAMP | NAO | NOW() | Data/hora do evento |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_security_logs_tenant | tenant_id | BTREE | Performance em queries por tenant |
| idx_security_logs_user | user_id | BTREE | Performance em queries por usuario |
| idx_security_logs_timestamp | timestamp | BTREE | Performance em ordenacao temporal |
| idx_security_logs_event_type | event_type | BTREE | Performance em filtro por tipo |
| idx_security_logs_severity | severity | BTREE | Performance em filtro por severidade |
| idx_security_logs_ip | ip_address | BTREE | Performance em busca por IP |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_security_logs | PRIMARY KEY | id | Chave primaria |
| fk_security_logs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_security_logs_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario envolvido |
| chk_security_logs_severity | CHECK | severity IN ('INFO', 'ALERTA', 'CRITICO') | Severidades validas |

---

### 2.4 Tabela: jwt_refresh_tokens

**Descricao:** Armazena refresh tokens para renovacao de tokens JWT sem necessidade de re-autenticacao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| user_id | UUID | NAO | - | FK para users |
| token_hash | VARCHAR(255) | NAO | - | Hash SHA256 do refresh token |
| expires_at | TIMESTAMP | NAO | - | Data/hora de expiracao |
| revoked | BOOLEAN | NAO | false | Token revogado |
| revoked_at | TIMESTAMP | SIM | NULL | Data/hora da revogacao |
| ip_address | VARCHAR(45) | SIM | NULL | IP que gerou o token |
| user_agent | TEXT | SIM | NULL | Cliente que gerou o token |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_refresh_tokens_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_refresh_tokens_user | user_id | BTREE | Performance por usuario |
| idx_refresh_tokens_hash | token_hash | BTREE | Performance em validacao |
| idx_refresh_tokens_expires | expires_at | BTREE | Performance em limpeza |
| idx_refresh_tokens_active | (user_id, revoked) | BTREE | Tokens ativos por usuario |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_refresh_tokens | PRIMARY KEY | id | Chave primaria |
| fk_refresh_tokens_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_refresh_tokens_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario dono do token |
| uq_refresh_tokens_hash | UNIQUE | token_hash | Hash unico |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | users | Tenant possui muitos usuarios |
| tenants | 1:N | security_logs | Tenant possui muitos logs de seguranca |
| tenants | 1:N | jwt_refresh_tokens | Tenant possui muitos refresh tokens |
| users | 1:N | security_logs | Usuario pode ter muitos logs de seguranca |
| users | 1:N | jwt_refresh_tokens | Usuario pode ter muitos refresh tokens |
| users | 1:N | users | Usuario cria/atualiza outros usuarios |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF001 - Isolamento de Tenant
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: tenants
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(200) NOT NULL,
    cnpj VARCHAR(18) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ATIVO',
    email_contato VARCHAR(255),
    telefone VARCHAR(20),
    endereco TEXT,
    configuracoes JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Unique Constraints
    CONSTRAINT uq_tenants_cnpj
        UNIQUE (cnpj),

    -- Check Constraints
    CONSTRAINT chk_tenants_status
        CHECK (status IN ('ATIVO', 'SUSPENSO', 'INATIVO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_tenants_cnpj
    ON tenants(cnpj);
CREATE INDEX IF NOT EXISTS idx_tenants_status
    ON tenants(status);
CREATE INDEX IF NOT EXISTS idx_tenants_created
    ON tenants(created_at);

-- Comentarios
COMMENT ON TABLE tenants IS 'Tabela central para isolamento multi-tenant. Armazena informacoes de cada cartorio/organizacao.';
COMMENT ON COLUMN tenants.id IS 'Identificador unico do tenant';
COMMENT ON COLUMN tenants.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN tenants.nome IS 'Nome do cartorio/organizacao';
COMMENT ON COLUMN tenants.cnpj IS 'CNPJ do cartorio (unico no sistema)';
COMMENT ON COLUMN tenants.status IS 'Status do tenant: ATIVO, SUSPENSO, INATIVO';


-- ---------------------------------------------
-- Tabela: users
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    email VARCHAR(255) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    nome_completo VARCHAR(200) NOT NULL,
    roles VARCHAR(50)[] NOT NULL DEFAULT ARRAY['USER'],
    ultimo_login TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_users_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_users_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_users_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_users_tenant_email
        UNIQUE (tenant_id, email),

    -- Check Constraints
    CONSTRAINT chk_users_email
        CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_users_tenant
    ON users(tenant_id);
CREATE INDEX IF NOT EXISTS idx_users_email
    ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_tenant_email
    ON users(tenant_id, email);
CREATE INDEX IF NOT EXISTS idx_users_ativo
    ON users(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE users IS 'Usuarios do sistema vinculados a um tenant especifico.';
COMMENT ON COLUMN users.id IS 'Identificador unico do usuario';
COMMENT ON COLUMN users.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN users.email IS 'Email do usuario (usado para login, unico por tenant)';
COMMENT ON COLUMN users.password_hash IS 'Hash bcrypt da senha do usuario';
COMMENT ON COLUMN users.roles IS 'Array de roles: ADMIN, USER, READONLY';


-- ---------------------------------------------
-- Tabela: security_logs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS security_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID,
    user_id UUID,
    event_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    ip_address VARCHAR(45),
    user_agent TEXT,
    endpoint VARCHAR(255),
    request_data JSONB,
    tenant_id_token UUID,
    tenant_id_recurso UUID,
    recurso_tipo VARCHAR(50),
    recurso_id UUID,
    details TEXT,
    timestamp TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_security_logs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_security_logs_user
        FOREIGN KEY (user_id) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_security_logs_severity
        CHECK (severity IN ('INFO', 'ALERTA', 'CRITICO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_security_logs_tenant
    ON security_logs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_security_logs_user
    ON security_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_security_logs_timestamp
    ON security_logs(timestamp);
CREATE INDEX IF NOT EXISTS idx_security_logs_event_type
    ON security_logs(event_type);
CREATE INDEX IF NOT EXISTS idx_security_logs_severity
    ON security_logs(severity);
CREATE INDEX IF NOT EXISTS idx_security_logs_ip
    ON security_logs(ip_address);

-- Comentarios
COMMENT ON TABLE security_logs IS 'Registro de eventos de seguranca relacionados ao isolamento de tenant.';
COMMENT ON COLUMN security_logs.id IS 'Identificador unico do log';
COMMENT ON COLUMN security_logs.event_type IS 'Tipo do evento: CROSS_TENANT_ACCESS, TOKEN_MANIPULATION, etc';
COMMENT ON COLUMN security_logs.severity IS 'Severidade: INFO, ALERTA, CRITICO';
COMMENT ON COLUMN security_logs.tenant_id_token IS 'Tenant do token JWT (origem da requisicao)';
COMMENT ON COLUMN security_logs.tenant_id_recurso IS 'Tenant do recurso tentado (destino)';


-- ---------------------------------------------
-- Tabela: jwt_refresh_tokens
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS jwt_refresh_tokens (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    token_hash VARCHAR(255) NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    revoked BOOLEAN NOT NULL DEFAULT false,
    revoked_at TIMESTAMP,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_refresh_tokens_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_refresh_tokens_user
        FOREIGN KEY (user_id) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_refresh_tokens_hash
        UNIQUE (token_hash)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_tenant
    ON jwt_refresh_tokens(tenant_id);
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_user
    ON jwt_refresh_tokens(user_id);
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_hash
    ON jwt_refresh_tokens(token_hash);
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_expires
    ON jwt_refresh_tokens(expires_at);
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_active
    ON jwt_refresh_tokens(user_id, revoked) WHERE revoked = false;

-- Comentarios
COMMENT ON TABLE jwt_refresh_tokens IS 'Armazena refresh tokens para renovacao de tokens JWT.';
COMMENT ON COLUMN jwt_refresh_tokens.token_hash IS 'Hash SHA256 do refresh token';
COMMENT ON COLUMN jwt_refresh_tokens.revoked IS 'Indica se o token foi revogado';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Tenant inicial (sistema)
INSERT INTO tenants (id, nome, cnpj, status, created_by)
VALUES (
    'c0000000-0000-0000-0000-000000000001',
    'Sistema',
    '00.000.000/0000-00',
    'ATIVO',
    'c0000000-0000-0000-0000-000000000001'
) ON CONFLICT (id) DO NOTHING;

-- Usuario administrador do sistema
INSERT INTO users (id, tenant_id, email, password_hash, nome_completo, roles, created_by)
VALUES (
    'c0000000-0000-0000-0000-000000000001',
    'c0000000-0000-0000-0000-000000000001',
    'admin@sistema.com',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYzO7o0IW8W', -- senha: admin123
    'Administrador do Sistema',
    ARRAY['ADMIN'],
    'c0000000-0000-0000-0000-000000000001'
) ON CONFLICT (id) DO NOTHING;
```

---

## 6. Observacoes

### Decisoes de Modelagem

1. **Tenant ID em todas as tabelas:** Todas as tabelas (exceto tenants) possuem tenant_id para garantir isolamento completo de dados.

2. **UUID como chave primaria:** Uso de UUID v4 para evitar colisao de IDs entre tenants e dificultar enumeracao.

3. **Indices compostos:** Indices em (tenant_id, campo) para otimizar queries multi-tenant frequentes.

4. **Security Logs sem tenant_id obrigatorio:** Permite registrar tentativas cross-tenant onde o tenant de origem e destino sao diferentes.

5. **Refresh Tokens com hash:** Armazena apenas hash SHA256 do token, nunca o token em texto plano.

6. **Roles como array:** Permite que usuarios tenham multiplas roles simultaneamente.

### Consideracoes de Performance

1. **Indice em tenant_id:** Todas as tabelas possuem indice BTREE em tenant_id para otimizar filtros.

2. **Indices parciais:** Indices WHERE ativo = true para melhorar performance em queries de registros ativos.

3. **JSONB para configuracoes:** Uso de JSONB permite queries eficientes e indexacao em campos especificos.

4. **Particionamento futuro:** Tabela security_logs e candidata a particionamento por timestamp para melhor performance.

### Notas sobre Migracao de Dados

1. **Bootstrap inicial:** Script seed cria tenant e usuario sistema para permitir criacao dos demais tenants.

2. **Foreign Key circular:** A constraint fk_users_created_by cria dependencia circular. Deve ser criada apos insercao do usuario sistema.

3. **Limpeza de tokens expirados:** Implementar job periodico para remover refresh tokens expirados (expires_at < NOW()).

4. **Retencao de logs:** Definir politica de retencao para security_logs (ex: 90 dias para INFO, 365 dias para CRITICO).

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
