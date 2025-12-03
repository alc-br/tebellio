# Massa de Teste - RF050 Backend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** SQL Seeds & Test Data
**Status:** Em Desenvolvimento

---

## Índice

1. [Scripts SQL de Setup](#scripts-sql-de-setup)
2. [Seeds de Tenants e Usuários](#seeds-de-tenants-e-usuários)
3. [Seeds de Logs de Auditoria](#seeds-de-logs-de-auditoria)
4. [Massa para Testes de Hash Chain](#massa-para-testes-de-hash-chain)
5. [Massa para Testes de Retenção](#massa-para-testes-de-retenção)
6. [Massa para Testes de Performance](#massa-para-testes-de-performance)
7. [Scripts de Limpeza](#scripts-de-limpeza)

---

## Scripts SQL de Setup

### Criação de Tabela de Auditoria

```sql
-- migrations/001_create_audit_logs.sql

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Tabela principal de logs de auditoria
CREATE TABLE IF NOT EXISTS audit_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    tenant_id UUID,
    user_id UUID,
    session_id UUID,
    action VARCHAR(50) NOT NULL,
    resource_type VARCHAR(100),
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
    storage_tier VARCHAR(20) DEFAULT 'HOT',
    storage_location TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Índices para performance
CREATE INDEX idx_audit_logs_tenant ON audit_logs(tenant_id);
CREATE INDEX idx_audit_logs_user ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_resource ON audit_logs(resource_type, resource_id);
CREATE INDEX idx_audit_logs_timestamp ON audit_logs(timestamp DESC);
CREATE INDEX idx_audit_logs_action ON audit_logs(action);
CREATE INDEX idx_audit_logs_status ON audit_logs(status);
CREATE INDEX idx_audit_logs_hash ON audit_logs(hash);

-- Índice composto para queries comuns
CREATE INDEX idx_audit_logs_tenant_timestamp ON audit_logs(tenant_id, timestamp DESC);
CREATE INDEX idx_audit_logs_user_timestamp ON audit_logs(user_id, timestamp DESC);

-- Índice GIN para JSONB
CREATE INDEX idx_audit_logs_old_values ON audit_logs USING GIN(old_values);
CREATE INDEX idx_audit_logs_new_values ON audit_logs USING GIN(new_values);

COMMENT ON TABLE audit_logs IS 'Tabela de logs de auditoria imutável';
COMMENT ON COLUMN audit_logs.hash IS 'Hash SHA-256 do conteúdo do log';
COMMENT ON COLUMN audit_logs.previous_hash IS 'Hash do log anterior (blockchain-style)';
```

### Triggers de Imutabilidade

```sql
-- migrations/002_create_immutability_triggers.sql

-- Trigger para bloquear UPDATE
CREATE OR REPLACE FUNCTION prevent_audit_log_update()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'Operação não permitida: Logs de auditoria são imutáveis'
        USING HINT = 'Registros de auditoria não podem ser alterados',
              ERRCODE = 'integrity_constraint_violation';
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_prevent_audit_log_update
    BEFORE UPDATE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION prevent_audit_log_update();

-- Trigger para bloquear DELETE
CREATE OR REPLACE FUNCTION prevent_audit_log_delete()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'Operação não permitida: Logs de auditoria não podem ser excluídos'
        USING HINT = 'Use políticas de retenção para arquivamento',
              ERRCODE = 'integrity_constraint_violation';
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_prevent_audit_log_delete
    BEFORE DELETE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION prevent_audit_log_delete();

-- Trigger para registrar tentativas de adulteração
CREATE TABLE IF NOT EXISTS security_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    event_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    details JSONB,
    user_session TEXT,
    ip_address INET
);

CREATE OR REPLACE FUNCTION log_tampering_attempt()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO security_events (
        event_type,
        severity,
        details,
        user_session
    ) VALUES (
        'TAMPERING_ATTEMPT',
        'CRITICAL',
        jsonb_build_object(
            'table', TG_TABLE_NAME,
            'operation', TG_OP,
            'attempted_on', COALESCE(OLD.id, NEW.id)
        ),
        current_setting('application.user_id', true)
    );

    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_log_tampering_on_update
    BEFORE UPDATE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION log_tampering_attempt();

CREATE TRIGGER trigger_log_tampering_on_delete
    BEFORE DELETE ON audit_logs
    FOR EACH ROW
    EXECUTE FUNCTION log_tampering_attempt();
```

### Função para Calcular Hash

```sql
-- migrations/003_create_hash_functions.sql

-- Função para calcular hash de um log
CREATE OR REPLACE FUNCTION calculate_audit_log_hash(
    p_tenant_id UUID,
    p_user_id UUID,
    p_action VARCHAR,
    p_resource_type VARCHAR,
    p_resource_id UUID,
    p_old_values JSONB,
    p_new_values JSONB,
    p_timestamp TIMESTAMP WITH TIME ZONE
)
RETURNS VARCHAR AS $$
DECLARE
    v_content TEXT;
BEGIN
    -- Concatenar campos em ordem alfabética
    v_content := CONCAT(
        'action:', p_action,
        '|new_values:', COALESCE(p_new_values::TEXT, ''),
        '|old_values:', COALESCE(p_old_values::TEXT, ''),
        '|resource_id:', COALESCE(p_resource_id::TEXT, ''),
        '|resource_type:', COALESCE(p_resource_type, ''),
        '|tenant_id:', COALESCE(p_tenant_id::TEXT, ''),
        '|timestamp:', p_timestamp::TEXT,
        '|user_id:', COALESCE(p_user_id::TEXT, '')
    );

    RETURN encode(digest(v_content, 'sha256'), 'hex');
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- Função para validar hash de um log
CREATE OR REPLACE FUNCTION verify_audit_log_hash(p_log_id UUID)
RETURNS BOOLEAN AS $$
DECLARE
    v_log RECORD;
    v_calculated_hash VARCHAR;
BEGIN
    SELECT * INTO v_log
    FROM audit_logs
    WHERE id = p_log_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Log não encontrado: %', p_log_id;
    END IF;

    v_calculated_hash := calculate_audit_log_hash(
        v_log.tenant_id,
        v_log.user_id,
        v_log.action,
        v_log.resource_type,
        v_log.resource_id,
        v_log.old_values,
        v_log.new_values,
        v_log.timestamp
    );

    RETURN v_log.hash = v_calculated_hash;
END;
$$ LANGUAGE plpgsql;
```

---

## Seeds de Tenants e Usuários

```sql
-- seeds/001_tenants_and_users.sql

-- Limpar dados de teste
TRUNCATE TABLE tenants CASCADE;
TRUNCATE TABLE users CASCADE;

-- Inserir tenants de teste
INSERT INTO tenants (id, name, slug, status, created_at) VALUES
('123e4567-e89b-12d3-a456-426614174000', 'Tenant A - Prefeitura São Paulo', 'tenant-a', 'ACTIVE', NOW() - INTERVAL '2 years'),
('223e4567-e89b-12d3-a456-426614174000', 'Tenant B - Prefeitura Rio', 'tenant-b', 'ACTIVE', NOW() - INTERVAL '1 year'),
('323e4567-e89b-12d3-a456-426614174000', 'Tenant C - Prefeitura BH', 'tenant-c', 'ACTIVE', NOW() - INTERVAL '6 months');

-- Inserir usuários de teste
INSERT INTO users (id, tenant_id, email, name, password_hash, role, status, created_at) VALUES
-- Tenant A
('789e4567-e89b-12d3-a456-426614174111', '123e4567-e89b-12d3-a456-426614174000',
 'admin@tenanta.com', 'Admin Tenant A', '$2b$10$abc...', 'ADMIN', 'ACTIVE', NOW() - INTERVAL '2 years'),
('789e4567-e89b-12d3-a456-426614174112', '123e4567-e89b-12d3-a456-426614174000',
 'user@tenanta.com', 'User Tenant A', '$2b$10$def...', 'USER', 'ACTIVE', NOW() - INTERVAL '1 year'),

-- Tenant B
('789e4567-e89b-12d3-a456-426614174121', '223e4567-e89b-12d3-a456-426614174000',
 'admin@tenantb.com', 'Admin Tenant B', '$2b$10$ghi...', 'ADMIN', 'ACTIVE', NOW() - INTERVAL '1 year'),
('789e4567-e89b-12d3-a456-426614174122', '223e4567-e89b-12d3-a456-426614174000',
 'user@tenantb.com', 'User Tenant B', '$2b$10$jkl...', 'USER', 'ACTIVE', NOW() - INTERVAL '6 months'),

-- Tenant C
('789e4567-e89b-12d3-a456-426614174131', '323e4567-e89b-12d3-a456-426614174000',
 'admin@tenantc.com', 'Admin Tenant C', '$2b$10$mno...', 'ADMIN', 'ACTIVE', NOW() - INTERVAL '6 months'),

-- Usuário de sistema
('00000000-0000-0000-0000-000000000000', NULL,
 'system@ged.com', 'SYSTEM', NULL, 'SYSTEM', 'ACTIVE', NOW() - INTERVAL '2 years');
```

---

## Seeds de Logs de Auditoria

### Logs Básicos de Teste

```sql
-- seeds/002_basic_audit_logs.sql

-- Função helper para inserir log com hash calculado
CREATE OR REPLACE FUNCTION insert_audit_log_with_hash(
    p_tenant_id UUID,
    p_user_id UUID,
    p_action VARCHAR,
    p_resource_type VARCHAR,
    p_resource_id UUID,
    p_old_values JSONB DEFAULT NULL,
    p_new_values JSONB DEFAULT NULL,
    p_status VARCHAR DEFAULT 'SUCCESS',
    p_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    p_previous_hash VARCHAR DEFAULT 'genesis'
)
RETURNS UUID AS $$
DECLARE
    v_id UUID;
    v_hash VARCHAR;
BEGIN
    v_id := uuid_generate_v4();

    v_hash := calculate_audit_log_hash(
        p_tenant_id,
        p_user_id,
        p_action,
        p_resource_type,
        p_resource_id,
        p_old_values,
        p_new_values,
        p_timestamp
    );

    INSERT INTO audit_logs (
        id, timestamp, tenant_id, user_id, action,
        resource_type, resource_id, old_values, new_values,
        status, hash, previous_hash, ip_address, user_agent
    ) VALUES (
        v_id, p_timestamp, p_tenant_id, p_user_id, p_action,
        p_resource_type, p_resource_id, p_old_values, p_new_values,
        p_status, v_hash, p_previous_hash, '192.168.1.100', 'Test Agent'
    );

    RETURN v_id;
END;
$$ LANGUAGE plpgsql;

-- Logs de autenticação
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'LOGIN_SUCCESS',
    'auth',
    NULL,
    NULL,
    '{"auth_method": "password", "device_type": "desktop"}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '1 day'
);

SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'LOGOUT',
    'auth',
    NULL,
    NULL,
    '{"session_duration_minutes": 45}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '23 hours'
);

-- Logs de CRUD em livros
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'CREATE',
    'livro',
    '550e8400-e29b-41d4-a716-446655440001',
    NULL,
    '{"nome": "Livro de Notas 1", "numero": 1, "status": "ABERTO"}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '20 hours'
);

SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'UPDATE',
    'livro',
    '550e8400-e29b-41d4-a716-446655440001',
    '{"status": "ABERTO"}'::jsonb,
    '{"status": "ENCERRADO"}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '10 hours'
);

-- Logs de acesso negado
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174112',
    'READ',
    'livro',
    '550e8400-e29b-41d4-a716-446655440001',
    NULL,
    '{"denial_reason": "insufficient_permissions"}'::jsonb,
    'DENIED',
    NOW() - INTERVAL '5 hours'
);

-- Logs de tentativa cross-tenant
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'DELETE',
    'livro',
    '550e8400-e29b-41d4-a716-446655440099', -- Pertence a outro tenant
    NULL,
    '{"violation_type": "cross_tenant_access", "resource_tenant": "223e4567-e89b-12d3-a456-426614174000"}'::jsonb,
    'DENIED',
    NOW() - INTERVAL '2 hours'
);
```

### Logs com Dados Sensíveis Mascarados

```sql
-- seeds/003_sensitive_data_logs.sql

-- Log de alteração de senha
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'PASSWORD_CHANGE',
    'user',
    '789e4567-e89b-12d3-a456-426614174111',
    '{"password_hash": "***MASKED***"}'::jsonb,
    '{"password_hash": "***MASKED***"}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '3 days'
);

-- Log de atualização de dados pessoais
SELECT insert_audit_log_with_hash(
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'UPDATE',
    'user',
    '789e4567-e89b-12d3-a456-426614174111',
    '{"cpf": "***.***.789-00", "email": "old@example.com"}'::jsonb,
    '{"cpf": "***.***.321-00", "email": "new@example.com"}'::jsonb,
    'SUCCESS',
    NOW() - INTERVAL '2 days'
);
```

---

## Massa para Testes de Hash Chain

```sql
-- seeds/004_hash_chain_test_data.sql

-- Criar chain válida de 100 logs
DO $$
DECLARE
    v_previous_hash VARCHAR := 'genesis';
    v_log_id UUID;
    v_hash VARCHAR;
    i INTEGER;
BEGIN
    FOR i IN 1..100 LOOP
        v_log_id := uuid_generate_v4();

        -- Calcular hash
        v_hash := calculate_audit_log_hash(
            '123e4567-e89b-12d3-a456-426614174000',
            '789e4567-e89b-12d3-a456-426614174111',
            CASE WHEN i % 3 = 0 THEN 'CREATE'
                 WHEN i % 3 = 1 THEN 'UPDATE'
                 ELSE 'DELETE' END,
            'livro',
            uuid_generate_v4(),
            NULL,
            jsonb_build_object('iteration', i),
            NOW() - INTERVAL '1 second' * (100 - i)
        );

        -- Inserir log
        INSERT INTO audit_logs (
            id, timestamp, tenant_id, user_id, action,
            resource_type, resource_id, new_values,
            status, hash, previous_hash, ip_address, user_agent
        ) VALUES (
            v_log_id,
            NOW() - INTERVAL '1 second' * (100 - i),
            '123e4567-e89b-12d3-a456-426614174000',
            '789e4567-e89b-12d3-a456-426614174111',
            CASE WHEN i % 3 = 0 THEN 'CREATE'
                 WHEN i % 3 = 1 THEN 'UPDATE'
                 ELSE 'DELETE' END,
            'livro',
            uuid_generate_v4(),
            jsonb_build_object('iteration', i),
            'SUCCESS',
            v_hash,
            v_previous_hash,
            '192.168.1.100',
            'Hash Chain Test'
        );

        v_previous_hash := v_hash;
    END LOOP;
END $$;

-- Verificar chain criada
SELECT
    COUNT(*) as total_logs,
    MIN(timestamp) as first_log,
    MAX(timestamp) as last_log
FROM audit_logs
WHERE tenant_id = '123e4567-e89b-12d3-a456-426614174000';
```

### Chain com Quebra Intencional

```sql
-- seeds/005_broken_chain_test_data.sql

-- Criar chain com quebra no log 50
DO $$
DECLARE
    v_previous_hash VARCHAR := 'genesis';
    v_log_id UUID;
    v_hash VARCHAR;
    i INTEGER;
BEGIN
    FOR i IN 1..100 LOOP
        v_log_id := uuid_generate_v4();

        -- No log 50, quebrar a chain intencionalmente
        IF i = 50 THEN
            v_previous_hash := 'INTENTIONALLY_BROKEN';
        END IF;

        v_hash := calculate_audit_log_hash(
            '223e4567-e89b-12d3-a456-426614174000',
            '789e4567-e89b-12d3-a456-426614174121',
            'CREATE',
            'ato',
            uuid_generate_v4(),
            NULL,
            jsonb_build_object('chain_test', i),
            NOW() - INTERVAL '1 second' * (100 - i)
        );

        INSERT INTO audit_logs (
            id, timestamp, tenant_id, user_id, action,
            resource_type, resource_id, new_values,
            status, hash, previous_hash, ip_address, user_agent
        ) VALUES (
            v_log_id,
            NOW() - INTERVAL '1 second' * (100 - i),
            '223e4567-e89b-12d3-a456-426614174000',
            '789e4567-e89b-12d3-a456-426614174121',
            'CREATE',
            'ato',
            uuid_generate_v4(),
            jsonb_build_object('chain_test', i),
            'SUCCESS',
            v_hash,
            v_previous_hash,
            '192.168.1.200',
            'Broken Chain Test'
        );

        v_previous_hash := v_hash;
    END LOOP;
END $$;
```

---

## Massa para Testes de Retenção

```sql
-- seeds/006_retention_test_data.sql

-- Logs de diferentes períodos para testar retenção

-- Logs HOT (últimos 365 dias)
INSERT INTO audit_logs (
    id, timestamp, tenant_id, user_id, action,
    resource_type, status, hash, previous_hash,
    storage_tier, ip_address, user_agent
)
SELECT
    uuid_generate_v4(),
    NOW() - INTERVAL '1 day' * i,
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    CASE WHEN i % 4 = 0 THEN 'CREATE'
         WHEN i % 4 = 1 THEN 'READ'
         WHEN i % 4 = 2 THEN 'UPDATE'
         ELSE 'DELETE' END,
    'livro',
    'SUCCESS',
    md5(random()::text),
    'genesis',
    'HOT',
    '192.168.1.100',
    'Retention Test - Hot'
FROM generate_series(1, 365) as i;

-- Logs WARM (365-730 dias)
INSERT INTO audit_logs (
    id, timestamp, tenant_id, user_id, action,
    resource_type, status, hash, previous_hash,
    storage_tier, ip_address, user_agent
)
SELECT
    uuid_generate_v4(),
    NOW() - INTERVAL '1 day' * (365 + i),
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'UPDATE',
    'livro',
    'SUCCESS',
    md5(random()::text),
    'genesis',
    'WARM',
    '192.168.1.100',
    'Retention Test - Warm'
FROM generate_series(1, 365) as i;

-- Logs COLD (730-1825 dias)
INSERT INTO audit_logs (
    id, timestamp, tenant_id, user_id, action,
    resource_type, status, hash, previous_hash,
    storage_tier, storage_location, ip_address, user_agent
)
SELECT
    uuid_generate_v4(),
    NOW() - INTERVAL '1 day' * (730 + i),
    '123e4567-e89b-12d3-a456-426614174000',
    '789e4567-e89b-12d3-a456-426614174111',
    'READ',
    'livro',
    'SUCCESS',
    md5(random()::text),
    'genesis',
    'COLD',
    's3://audit-logs-cold/2023-01.json.gz',
    '192.168.1.100',
    'Retention Test - Cold'
FROM generate_series(1, 100) as i;

-- Resumo por storage tier
SELECT
    storage_tier,
    COUNT(*) as count,
    MIN(timestamp) as oldest,
    MAX(timestamp) as newest
FROM audit_logs
GROUP BY storage_tier
ORDER BY storage_tier;
```

---

## Massa para Testes de Performance

```sql
-- seeds/007_performance_test_data.sql

-- Gerar 100.000 logs para teste de performance
-- ATENÇÃO: Executar apenas em ambiente de teste!

DO $$
DECLARE
    v_batch_size INTEGER := 1000;
    v_total INTEGER := 100000;
    v_iterations INTEGER := v_total / v_batch_size;
    i INTEGER;
BEGIN
    FOR i IN 1..v_iterations LOOP
        INSERT INTO audit_logs (
            id, timestamp, tenant_id, user_id, action,
            resource_type, resource_id, status, hash, previous_hash,
            ip_address, user_agent
        )
        SELECT
            uuid_generate_v4(),
            NOW() - INTERVAL '1 minute' * (v_total - ((i-1) * v_batch_size + j)),
            CASE WHEN j % 3 = 0 THEN '123e4567-e89b-12d3-a456-426614174000'
                 WHEN j % 3 = 1 THEN '223e4567-e89b-12d3-a456-426614174000'
                 ELSE '323e4567-e89b-12d3-a456-426614174000' END,
            uuid_generate_v4(),
            (ARRAY['CREATE', 'READ', 'UPDATE', 'DELETE'])[1 + floor(random() * 4)],
            (ARRAY['livro', 'ato', 'documento'])[1 + floor(random() * 3)],
            uuid_generate_v4(),
            (ARRAY['SUCCESS', 'ERROR', 'DENIED'])[1 + floor(random() * 3)],
            md5(random()::text),
            'genesis',
            '192.168.1.' || (1 + floor(random() * 254))::text,
            'Performance Test Agent'
        FROM generate_series(1, v_batch_size) as j;

        IF i % 10 = 0 THEN
            RAISE NOTICE 'Inseridos % de % registros', i * v_batch_size, v_total;
        END IF;
    END LOOP;
END $$;

-- Analisar tabela após inserção
ANALYZE audit_logs;

-- Estatísticas
SELECT
    COUNT(*) as total_logs,
    COUNT(DISTINCT tenant_id) as tenants,
    COUNT(DISTINCT user_id) as users,
    COUNT(DISTINCT action) as actions,
    pg_size_pretty(pg_total_relation_size('audit_logs')) as table_size
FROM audit_logs;
```

---

## Queries de Validação

```sql
-- queries/validation_queries.sql

-- Verificar integridade de todos os logs
SELECT
    id,
    verify_audit_log_hash(id) as hash_valid
FROM audit_logs
WHERE NOT verify_audit_log_hash(id)
LIMIT 10;

-- Verificar continuidade da chain
WITH chain_check AS (
    SELECT
        id,
        hash,
        previous_hash,
        LAG(hash) OVER (ORDER BY timestamp) as expected_previous_hash
    FROM audit_logs
    WHERE tenant_id = '123e4567-e89b-12d3-a456-426614174000'
    ORDER BY timestamp
)
SELECT
    id,
    CASE
        WHEN previous_hash = expected_previous_hash THEN 'VALID'
        WHEN expected_previous_hash IS NULL AND previous_hash = 'genesis' THEN 'VALID'
        ELSE 'BROKEN'
    END as chain_status
FROM chain_check
WHERE CASE
        WHEN previous_hash = expected_previous_hash THEN 'VALID'
        WHEN expected_previous_hash IS NULL AND previous_hash = 'genesis' THEN 'VALID'
        ELSE 'BROKEN'
    END = 'BROKEN';

-- Estatísticas por tenant
SELECT
    t.name as tenant_name,
    COUNT(al.id) as total_logs,
    COUNT(DISTINCT al.action) as distinct_actions,
    MIN(al.timestamp) as first_log,
    MAX(al.timestamp) as last_log,
    COUNT(CASE WHEN al.status = 'SUCCESS' THEN 1 END) as success_count,
    COUNT(CASE WHEN al.status = 'ERROR' THEN 1 END) as error_count,
    COUNT(CASE WHEN al.status = 'DENIED' THEN 1 END) as denied_count
FROM tenants t
LEFT JOIN audit_logs al ON al.tenant_id = t.id
GROUP BY t.id, t.name
ORDER BY total_logs DESC;

-- Top usuários por atividade
SELECT
    u.name as user_name,
    u.email,
    COUNT(al.id) as total_actions,
    COUNT(DISTINCT DATE(al.timestamp)) as active_days,
    COUNT(CASE WHEN al.action = 'CREATE' THEN 1 END) as creates,
    COUNT(CASE WHEN al.action = 'UPDATE' THEN 1 END) as updates,
    COUNT(CASE WHEN al.action = 'DELETE' THEN 1 END) as deletes
FROM users u
LEFT JOIN audit_logs al ON al.user_id = u.id
GROUP BY u.id, u.name, u.email
ORDER BY total_actions DESC
LIMIT 10;
```

---

## Scripts de Limpeza

```sql
-- seeds/cleanup.sql

-- Limpar todos os logs de teste
-- ATENÇÃO: Use com cuidado!

-- Desabilitar triggers temporariamente (apenas para ambiente de teste)
ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_delete;
ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_update;

-- Limpar logs
TRUNCATE TABLE audit_logs RESTART IDENTITY CASCADE;

-- Limpar eventos de segurança
TRUNCATE TABLE security_events RESTART IDENTITY CASCADE;

-- Reabilitar triggers
ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_delete;
ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_update;

-- Resetar sequences
ALTER SEQUENCE IF EXISTS audit_logs_id_seq RESTART WITH 1;

-- Verificar limpeza
SELECT COUNT(*) as remaining_logs FROM audit_logs;
SELECT COUNT(*) as remaining_security_events FROM security_events;
```

### Limpeza Seletiva

```sql
-- Limpar apenas logs de um tenant específico
DO $$
BEGIN
    -- Desabilitar trigger
    ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_delete;

    -- Deletar logs do tenant
    DELETE FROM audit_logs
    WHERE tenant_id = '323e4567-e89b-12d3-a456-426614174000';

    -- Reabilitar trigger
    ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_delete;
END $$;

-- Limpar logs mais antigos que 3 anos
DO $$
BEGIN
    ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_delete;

    DELETE FROM audit_logs
    WHERE timestamp < NOW() - INTERVAL '3 years';

    ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_delete;
END $$;
```

---

## Fixtures em JSON

```json
// fixtures/audit-logs.json
{
  "audit_logs": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "timestamp": "2025-12-01T10:00:00Z",
      "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
      "user_id": "789e4567-e89b-12d3-a456-426614174111",
      "action": "CREATE",
      "resource_type": "livro",
      "resource_id": "550e8400-e29b-41d4-a716-446655440000",
      "new_values": {
        "nome": "Livro de Notas 1",
        "numero": 1,
        "status": "ABERTO"
      },
      "status": "SUCCESS",
      "ip_address": "192.168.1.100",
      "user_agent": "Mozilla/5.0"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440002",
      "timestamp": "2025-12-01T11:00:00Z",
      "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
      "user_id": "789e4567-e89b-12d3-a456-426614174111",
      "action": "UPDATE",
      "resource_type": "livro",
      "resource_id": "550e8400-e29b-41d4-a716-446655440000",
      "old_values": {
        "status": "ABERTO"
      },
      "new_values": {
        "status": "ENCERRADO"
      },
      "status": "SUCCESS",
      "ip_address": "192.168.1.100",
      "user_agent": "Mozilla/5.0"
    }
  ]
}
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial da massa de testes |
