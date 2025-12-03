# Massa de Teste - Backend - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Banco de Dados:** PostgreSQL

---

## Indice

- [Schema do Banco](#schema-do-banco)
- [Scripts de Setup](#scripts-de-setup)
- [Massa Base](#massa-base)
- [Massa para Cenarios Especificos](#massa-para-cenarios-especificos)
- [Scripts de Limpeza](#scripts-de-limpeza)

---

## Schema do Banco

### Tabela audit_logs

```sql
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    -- Usuario e Sessao
    user_id UUID NOT NULL,
    user_name VARCHAR(255) NOT NULL,
    user_email VARCHAR(255) NOT NULL,
    user_profile VARCHAR(100),
    session_id UUID,
    ip_address INET NOT NULL,
    user_agent TEXT,

    -- Acao e Recurso
    action VARCHAR(50) NOT NULL,
    resource_type VARCHAR(100) NOT NULL,
    resource_id VARCHAR(255),
    resource_name VARCHAR(255),

    -- Status e Severidade
    status VARCHAR(20) NOT NULL,
    severity VARCHAR(20) NOT NULL DEFAULT 'INFO',

    -- Dados Alterados
    old_values JSONB,
    new_values JSONB,

    -- Metadados
    request_id UUID,
    duration_ms INTEGER,
    error_message TEXT,
    stack_trace TEXT,

    -- Integridade
    hash VARCHAR(64) NOT NULL,
    signature TEXT,

    -- Indices e Constraints
    CONSTRAINT chk_action CHECK (action IN (
        'CREATE', 'READ', 'UPDATE', 'DELETE',
        'LOGIN', 'LOGOUT', 'LOGIN_FAILED',
        'EXPORT', 'IMPORT',
        'CONFIG_CHANGE', 'ACCESS_DENIED'
    )),
    CONSTRAINT chk_status CHECK (status IN ('SUCCESS', 'ERROR', 'DENIED')),
    CONSTRAINT chk_severity CHECK (severity IN ('INFO', 'WARNING', 'ERROR', 'CRITICAL'))
);

-- Indices para Performance
CREATE INDEX idx_audit_logs_timestamp ON audit_logs(timestamp DESC);
CREATE INDEX idx_audit_logs_user_id ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_action ON audit_logs(action);
CREATE INDEX idx_audit_logs_resource ON audit_logs(resource_type, resource_id);
CREATE INDEX idx_audit_logs_status ON audit_logs(status);
CREATE INDEX idx_audit_logs_session ON audit_logs(session_id);

-- Indice Composto para Queries Frequentes
CREATE INDEX idx_audit_logs_composite ON audit_logs(
    timestamp DESC,
    user_id,
    action,
    resource_type
);

-- Indice para Busca Full-Text
CREATE INDEX idx_audit_logs_search ON audit_logs USING gin(
    to_tsvector('portuguese',
        COALESCE(user_name, '') || ' ' ||
        COALESCE(resource_name, '') || ' ' ||
        COALESCE(CAST(ip_address AS TEXT), '')
    )
);
```

### Tabela audit_exports

```sql
CREATE TABLE audit_exports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    status VARCHAR(20) NOT NULL,
    format VARCHAR(20) NOT NULL,

    -- Filtros Aplicados
    filters JSONB NOT NULL,
    fields TEXT[],
    include_changes BOOLEAN DEFAULT FALSE,
    compress BOOLEAN DEFAULT FALSE,

    -- Resultado
    total_records INTEGER,
    file_path TEXT,
    file_size_bytes BIGINT,

    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    expires_at TIMESTAMP WITH TIME ZONE,

    CONSTRAINT chk_export_status CHECK (status IN (
        'QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED', 'EXPIRED'
    )),
    CONSTRAINT chk_export_format CHECK (format IN ('csv', 'json', 'json_lines'))
);

CREATE INDEX idx_audit_exports_user_id ON audit_exports(user_id);
CREATE INDEX idx_audit_exports_status ON audit_exports(status);
CREATE INDEX idx_audit_exports_created_at ON audit_exports(created_at DESC);
```

### Tabela audit_saved_filters

```sql
CREATE TABLE audit_saved_filters (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    owner_id UUID NOT NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT,

    -- Filtros
    filters JSONB NOT NULL,

    -- Configuracoes
    shared BOOLEAN DEFAULT FALSE,
    is_default BOOLEAN DEFAULT FALSE,
    color VARCHAR(7),

    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    CONSTRAINT unq_user_filter_name UNIQUE (owner_id, name)
);

CREATE INDEX idx_saved_filters_owner ON audit_saved_filters(owner_id);
CREATE INDEX idx_saved_filters_shared ON audit_saved_filters(shared) WHERE shared = TRUE;
```

---

## Scripts de Setup

### Setup Completo

```sql
-- setup-test-db.sql

-- 1. Limpar dados existentes
TRUNCATE TABLE audit_logs CASCADE;
TRUNCATE TABLE audit_exports CASCADE;
TRUNCATE TABLE audit_saved_filters CASCADE;

-- 2. Resetar sequences (se houver)
-- N/A para UUID

-- 3. Executar seeds
\i seeds/users.sql
\i seeds/audit-logs-base.sql
\i seeds/audit-logs-scenarios.sql
\i seeds/saved-filters.sql
```

---

## Massa Base

### Usuarios

```sql
-- seeds/users.sql

-- Usuario Admin
INSERT INTO users (id, name, email, profile, active, created_at) VALUES
('11111111-1111-1111-1111-111111111111', 'Admin Sistema', 'admin@cartorio.com', 'Super Admin', TRUE, NOW() - INTERVAL '1 year'),
('22222222-2222-2222-2222-222222222222', 'Joao Silva', 'joao@cartorio.com', 'Tabeliao', TRUE, NOW() - INTERVAL '6 months'),
('33333333-3333-3333-3333-333333333333', 'Maria Santos', 'maria@cartorio.com', 'Escrevente', TRUE, NOW() - INTERVAL '6 months'),
('44444444-4444-4444-4444-444444444444', 'Pedro Costa', 'pedro@cartorio.com', 'Auxiliar', TRUE, NOW() - INTERVAL '3 months'),
('55555555-5555-5555-5555-555555555555', 'Ana Oliveira', 'ana@cartorio.com', 'Auditor', TRUE, NOW() - INTERVAL '2 months');
```

### Logs Base (Ultimas 24h)

```sql
-- seeds/audit-logs-base.sql

-- Funcao Helper para gerar hash
CREATE OR REPLACE FUNCTION generate_audit_hash(
    p_timestamp TIMESTAMP,
    p_user_id UUID,
    p_action VARCHAR,
    p_resource_type VARCHAR,
    p_resource_id VARCHAR
) RETURNS VARCHAR AS $$
BEGIN
    RETURN encode(
        digest(
            p_timestamp::TEXT || p_user_id::TEXT || p_action ||
            p_resource_type || COALESCE(p_resource_id, ''),
            'sha256'
        ),
        'hex'
    );
END;
$$ LANGUAGE plpgsql;

-- Logs das ultimas 24 horas (padrao de consulta)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email, user_profile,
    session_id, ip_address, action, resource_type, resource_id, resource_name,
    status, severity, old_values, new_values, request_id, duration_ms, hash
)
SELECT
    gen_random_uuid(),
    NOW() - (random() * INTERVAL '24 hours'),
    (ARRAY[
        '22222222-2222-2222-2222-222222222222',
        '33333333-3333-3333-3333-333333333333',
        '44444444-4444-4444-4444-444444444444'
    ])[floor(random() * 3 + 1)],
    (ARRAY['Joao Silva', 'Maria Santos', 'Pedro Costa'])[floor(random() * 3 + 1)],
    (ARRAY['joao@cartorio.com', 'maria@cartorio.com', 'pedro@cartorio.com'])[floor(random() * 3 + 1)],
    (ARRAY['Tabeliao', 'Escrevente', 'Auxiliar'])[floor(random() * 3 + 1)],
    gen_random_uuid(),
    ('192.168.1.' || floor(random() * 255))::INET,
    (ARRAY['CREATE', 'READ', 'UPDATE', 'DELETE'])[floor(random() * 4 + 1)],
    (ARRAY['livro', 'ato', 'usuario', 'documento'])[floor(random() * 4 + 1)],
    gen_random_uuid()::TEXT,
    'Recurso ' || floor(random() * 1000),
    'SUCCESS',
    'INFO',
    NULL,
    jsonb_build_object('campo', 'valor'),
    gen_random_uuid(),
    floor(random() * 500)::INTEGER,
    'hash-' || gen_random_uuid()::TEXT
FROM generate_series(1, 100);
```

### Logs Historicos (90 dias)

```sql
-- seeds/audit-logs-historical.sql

-- Logs dos ultimos 90 dias para testes de periodo
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email, user_profile,
    session_id, ip_address, action, resource_type, resource_id,
    status, severity, request_id, duration_ms, hash
)
SELECT
    gen_random_uuid(),
    NOW() - (random() * INTERVAL '90 days'),
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    'Tabeliao',
    gen_random_uuid(),
    '192.168.1.100'::INET,
    (ARRAY['CREATE', 'UPDATE', 'DELETE'])[floor(random() * 3 + 1)],
    'livro',
    'livro-' || floor(random() * 100),
    'SUCCESS',
    'INFO',
    gen_random_uuid(),
    floor(random() * 300)::INTEGER,
    'hash-' || gen_random_uuid()::TEXT
FROM generate_series(1, 1000);
```

---

## Massa para Cenarios Especificos

### CN-BACK-001: Consulta Simples

```sql
-- Massa ja coberta pelos logs base (ultimas 24h)
```

### CN-BACK-002 a CN-BACK-006: Filtros

```sql
-- Logs especificos para testes de filtros

-- Filtro por Usuario: Logs do Joao
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
) VALUES
('log-joao-1', NOW() - INTERVAL '1 hour', '22222222-2222-2222-2222-222222222222',
 'Joao Silva', 'joao@cartorio.com', '192.168.1.100', 'UPDATE', 'livro', 'livro-1',
 'SUCCESS', 'INFO', 'hash-joao-1'),
('log-joao-2', NOW() - INTERVAL '2 hours', '22222222-2222-2222-2222-222222222222',
 'Joao Silva', 'joao@cartorio.com', '192.168.1.100', 'CREATE', 'ato', 'ato-1',
 'SUCCESS', 'INFO', 'hash-joao-2');

-- Filtro por Acao: Logs de DELETE
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
) VALUES
('log-delete-1', NOW() - INTERVAL '3 hours', '33333333-3333-3333-3333-333333333333',
 'Maria Santos', 'maria@cartorio.com', '192.168.1.101', 'DELETE', 'documento', 'doc-1',
 'SUCCESS', 'WARNING', 'hash-delete-1'),
('log-delete-2', NOW() - INTERVAL '4 hours', '33333333-3333-3333-3333-333333333333',
 'Maria Santos', 'maria@cartorio.com', '192.168.1.101', 'DELETE', 'documento', 'doc-2',
 'SUCCESS', 'WARNING', 'hash-delete-2');

-- Filtro por Status: Logs com ERROR
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, error_message, hash
) VALUES
('log-error-1', NOW() - INTERVAL '1 hour', '44444444-4444-4444-4444-444444444444',
 'Pedro Costa', 'pedro@cartorio.com', '192.168.1.102', 'UPDATE', 'livro', 'livro-2',
 'ERROR', 'ERROR', 'Falha ao atualizar livro', 'hash-error-1'),
('log-error-2', NOW() - INTERVAL '2 hours', '44444444-4444-4444-4444-444444444444',
 'Pedro Costa', 'pedro@cartorio.com', '192.168.1.102', 'CREATE', 'ato', 'ato-2',
 'ERROR', 'ERROR', 'Validacao falhou', 'hash-error-2');

-- Filtro por Tipo de Recurso: Logs de 'livro'
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
) VALUES
('log-livro-1', NOW() - INTERVAL '30 minutes', '22222222-2222-2222-2222-222222222222',
 'Joao Silva', 'joao@cartorio.com', '192.168.1.100', 'READ', 'livro', 'livro-10',
 'SUCCESS', 'INFO', 'hash-livro-1'),
('log-livro-2', NOW() - INTERVAL '45 minutes', '33333333-3333-3333-3333-333333333333',
 'Maria Santos', 'maria@cartorio.com', '192.168.1.101', 'UPDATE', 'livro', 'livro-10',
 'SUCCESS', 'INFO', 'hash-livro-2');
```

### CN-BACK-010: Periodo Muito Amplo

```sql
-- Logs espalhados por mais de 90 dias
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
)
SELECT
    gen_random_uuid(),
    NOW() - (random() * INTERVAL '365 days'),
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100'::INET,
    'UPDATE',
    'livro',
    'livro-old-' || generate_series,
    'SUCCESS',
    'INFO',
    'hash-old-' || generate_series
FROM generate_series(1, 500);
```

### CN-BACK-011: Muitos Resultados

```sql
-- 15.000 logs para testar limite de 10.000
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
)
SELECT
    gen_random_uuid(),
    NOW() - INTERVAL '12 hours',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100'::INET,
    'READ',
    'documento',
    'doc-' || generate_series,
    'SUCCESS',
    'INFO',
    'hash-many-' || generate_series
FROM generate_series(1, 15000);
```

### CN-BACK-021 a CN-BACK-023: Detalhe de Log

```sql
-- Log com todos os campos preenchidos
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email, user_profile,
    session_id, ip_address, user_agent,
    action, resource_type, resource_id, resource_name,
    status, severity,
    old_values, new_values,
    request_id, duration_ms, hash
) VALUES (
    'log-detail-complete',
    '2025-12-01 10:00:00+00',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    'Tabeliao',
    'session-123',
    '192.168.1.100',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0',
    'UPDATE',
    'livro',
    'livro-detail-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    jsonb_build_object(
        'status', 'ABERTO',
        'folhas_usadas', 150,
        'nome', 'Livro de Notas 1'
    ),
    jsonb_build_object(
        'status', 'ENCERRADO',
        'folhas_usadas', 200,
        'nome', 'Livro de Notas 001'
    ),
    'request-123',
    120,
    encode(digest('log-detail-complete', 'sha256'), 'hex')
);

-- Log com hash invalido (para teste de integridade)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, hash
) VALUES (
    'log-invalid-hash',
    NOW() - INTERVAL '1 hour',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-tampered',
    'SUCCESS',
    'INFO',
    'invalid-hash-for-testing'
);
```

### CN-BACK-034 a CN-BACK-037: Historico de Recurso

```sql
-- Historico completo de um recurso (livro-history-1)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id, resource_name,
    status, severity, old_values, new_values, hash
) VALUES
-- 1. Criacao
(
    'history-1-create',
    '2025-11-01 09:00:00+00',
    '11111111-1111-1111-1111-111111111111',
    'Admin Sistema',
    'admin@cartorio.com',
    '192.168.1.1',
    'CREATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 1',
    'SUCCESS',
    'INFO',
    NULL,
    jsonb_build_object(
        'nome', 'Livro de Notas 1',
        'status', 'ABERTO',
        'folhas_usadas', 0
    ),
    'hash-h1-create'
),
-- 2. Primeira atualizacao
(
    'history-1-update-1',
    '2025-11-15 14:30:00+00',
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'maria@cartorio.com',
    '192.168.1.101',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    jsonb_build_object('nome', 'Livro de Notas 1', 'folhas_usadas', 0),
    jsonb_build_object('nome', 'Livro de Notas 001', 'folhas_usadas', 50),
    'hash-h1-update-1'
),
-- 3. Segunda atualizacao
(
    'history-1-update-2',
    '2025-11-25 10:00:00+00',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    jsonb_build_object('folhas_usadas', 50),
    jsonb_build_object('folhas_usadas', 150),
    'hash-h1-update-2'
),
-- 4. Encerramento
(
    'history-1-update-3',
    '2025-12-01 10:00:00+00',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    jsonb_build_object('status', 'ABERTO', 'folhas_usadas', 150),
    jsonb_build_object('status', 'ENCERRADO', 'folhas_usadas', 200),
    'hash-h1-update-3'
);

-- Recurso deletado (livro-deleted-1)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id,
    status, severity, old_values, hash
) VALUES
(
    'history-2-create',
    '2025-11-01 10:00:00+00',
    '11111111-1111-1111-1111-111111111111',
    'Admin Sistema',
    'admin@cartorio.com',
    '192.168.1.1',
    'CREATE',
    'livro',
    'livro-deleted-1',
    'SUCCESS',
    'INFO',
    NULL,
    'hash-h2-create'
),
(
    'history-2-delete',
    '2025-11-30 15:00:00+00',
    '11111111-1111-1111-1111-111111111111',
    'Admin Sistema',
    'admin@cartorio.com',
    '192.168.1.1',
    'DELETE',
    'livro',
    'livro-deleted-1',
    'SUCCESS',
    'WARNING',
    jsonb_build_object('nome', 'Livro Temporario', 'status', 'ABERTO'),
    'hash-h2-delete'
);
```

### CN-BACK-038 a CN-BACK-044: Filtros Salvos

```sql
-- seeds/saved-filters.sql

INSERT INTO audit_saved_filters (
    id, owner_id, name, description, filters, shared, color, created_at
) VALUES
-- Filtro privado do Joao
(
    'filter-joao-1',
    '22222222-2222-2222-2222-222222222222',
    'Meus Erros',
    'Logs de erro das minhas acoes',
    jsonb_build_object(
        'user_id', '22222222-2222-2222-2222-222222222222',
        'status', 'ERROR'
    ),
    FALSE,
    '#FF0000',
    NOW() - INTERVAL '1 month'
),
-- Filtro compartilhado do Admin
(
    'filter-shared-1',
    '11111111-1111-1111-1111-111111111111',
    'Alteracoes Criticas',
    'Updates em configuracoes do sistema',
    jsonb_build_object(
        'action', ARRAY['UPDATE', 'DELETE'],
        'resource_type', 'configuracao',
        'severity', 'WARNING'
    ),
    TRUE,
    '#FFA500',
    NOW() - INTERVAL '2 weeks'
),
-- Filtro de erros de hoje
(
    'filter-errors-today',
    '22222222-2222-2222-2222-222222222222',
    'Erros de Hoje',
    'Logs com status ERROR das ultimas 24h',
    jsonb_build_object(
        'status', 'ERROR',
        'date_from', '{{today-24h}}',
        'date_to', '{{now}}'
    ),
    FALSE,
    '#DC143C',
    NOW() - INTERVAL '1 week'
);
```

### CN-BACK-026 a CN-BACK-033: Exportacoes

```sql
-- Exportacao completa
INSERT INTO audit_exports (
    id, user_id, status, format, filters, fields,
    include_changes, compress, total_records, file_path, file_size_bytes,
    created_at, completed_at, expires_at
) VALUES
(
    'export-completed-1',
    '22222222-2222-2222-2222-222222222222',
    'COMPLETED',
    'csv',
    jsonb_build_object('date_from', '2025-11-01', 'date_to', '2025-11-30'),
    ARRAY['timestamp', 'user_name', 'action', 'resource_type', 'status'],
    FALSE,
    FALSE,
    1500,
    '/exports/logs-export-completed-1.csv',
    245000,
    NOW() - INTERVAL '1 hour',
    NOW() - INTERVAL '30 minutes',
    NOW() + INTERVAL '23 hours'
);

-- Exportacao em processamento
INSERT INTO audit_exports (
    id, user_id, status, format, filters,
    created_at, started_at
) VALUES
(
    'export-processing-1',
    '22222222-2222-2222-2222-222222222222',
    'PROCESSING',
    'json',
    jsonb_build_object('date_from', '2025-11-01', 'date_to', '2025-11-30'),
    NOW() - INTERVAL '5 minutes',
    NOW() - INTERVAL '3 minutes'
);

-- Exportacao expirada
INSERT INTO audit_exports (
    id, user_id, status, format, filters,
    total_records, file_path, created_at, completed_at, expires_at
) VALUES
(
    'export-expired-1',
    '22222222-2222-2222-2222-222222222222',
    'EXPIRED',
    'csv',
    jsonb_build_object('date_from', '2025-10-01', 'date_to', '2025-10-31'),
    500,
    '/exports/logs-export-expired-1.csv',
    NOW() - INTERVAL '2 days',
    NOW() - INTERVAL '2 days' + INTERVAL '10 minutes',
    NOW() - INTERVAL '1 day'
);
```

---

## Scripts de Limpeza

### Limpar Dados de Teste

```sql
-- cleanup-test-data.sql

-- Limpar logs de teste (manter apenas ultimos 7 dias de producao)
DELETE FROM audit_logs
WHERE timestamp < NOW() - INTERVAL '7 days';

-- Limpar exportacoes antigas
DELETE FROM audit_exports
WHERE created_at < NOW() - INTERVAL '30 days';

-- Limpar filtros de usuarios de teste
DELETE FROM audit_saved_filters
WHERE owner_id IN (
    SELECT id FROM users WHERE email LIKE '%@test.com'
);
```

### Reset Completo

```sql
-- reset-all.sql

TRUNCATE TABLE audit_logs CASCADE;
TRUNCATE TABLE audit_exports CASCADE;
TRUNCATE TABLE audit_saved_filters CASCADE;

-- Resetar usuarios de teste
DELETE FROM users WHERE email LIKE '%@test.com';
```

---

## Queries Uteis para Validacao

### Contar Logs por Status

```sql
SELECT status, COUNT(*) as total
FROM audit_logs
GROUP BY status
ORDER BY total DESC;
```

### Logs das Ultimas 24h

```sql
SELECT COUNT(*) as logs_24h
FROM audit_logs
WHERE timestamp >= NOW() - INTERVAL '24 hours';
```

### Top 10 Usuarios com Mais Acoes

```sql
SELECT user_name, COUNT(*) as total_actions
FROM audit_logs
GROUP BY user_name
ORDER BY total_actions DESC
LIMIT 10;
```

### Distribuicao de Acoes

```sql
SELECT action, COUNT(*) as total
FROM audit_logs
GROUP BY action
ORDER BY total DESC;
```

### Logs com Erro

```sql
SELECT
    timestamp,
    user_name,
    action,
    resource_type,
    error_message
FROM audit_logs
WHERE status = 'ERROR'
ORDER BY timestamp DESC
LIMIT 50;
```

### Performance de Queries (EXPLAIN ANALYZE)

```sql
EXPLAIN ANALYZE
SELECT *
FROM audit_logs
WHERE timestamp >= NOW() - INTERVAL '24 hours'
  AND user_id = '22222222-2222-2222-2222-222222222222'
  AND action IN ('CREATE', 'UPDATE', 'DELETE')
ORDER BY timestamp DESC
LIMIT 20;
```

---

## Funcoes Helper

### Gerar Massa em Lote

```sql
CREATE OR REPLACE FUNCTION generate_test_logs(
    p_user_id UUID,
    p_count INTEGER,
    p_days_back INTEGER DEFAULT 1
) RETURNS VOID AS $$
BEGIN
    INSERT INTO audit_logs (
        id, timestamp, user_id, user_name, user_email,
        ip_address, action, resource_type, resource_id,
        status, severity, hash
    )
    SELECT
        gen_random_uuid(),
        NOW() - (random() * (p_days_back || ' days')::INTERVAL),
        p_user_id,
        u.name,
        u.email,
        ('192.168.1.' || floor(random() * 255))::INET,
        (ARRAY['CREATE', 'READ', 'UPDATE', 'DELETE'])[floor(random() * 4 + 1)],
        (ARRAY['livro', 'ato', 'documento'])[floor(random() * 3 + 1)],
        gen_random_uuid()::TEXT,
        (ARRAY['SUCCESS', 'ERROR'])[floor(random() * 2 + 1)],
        (ARRAY['INFO', 'WARNING', 'ERROR'])[floor(random() * 3 + 1)],
        'hash-' || gen_random_uuid()::TEXT
    FROM generate_series(1, p_count), users u
    WHERE u.id = p_user_id;
END;
$$ LANGUAGE plpgsql;

-- Uso:
-- SELECT generate_test_logs('22222222-2222-2222-2222-222222222222', 1000, 30);
```

### Verificar Integridade dos Logs

```sql
CREATE OR REPLACE FUNCTION verify_log_integrity(p_log_id UUID)
RETURNS BOOLEAN AS $$
DECLARE
    v_log RECORD;
    v_calculated_hash TEXT;
BEGIN
    SELECT * INTO v_log FROM audit_logs WHERE id = p_log_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Log nao encontrado: %', p_log_id;
    END IF;

    v_calculated_hash := generate_audit_hash(
        v_log.timestamp,
        v_log.user_id,
        v_log.action,
        v_log.resource_type,
        v_log.resource_id
    );

    RETURN v_calculated_hash = v_log.hash;
END;
$$ LANGUAGE plpgsql;
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Massa de Teste Backend |
