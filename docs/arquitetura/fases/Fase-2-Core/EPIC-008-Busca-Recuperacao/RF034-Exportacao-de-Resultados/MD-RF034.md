# Modelo de Dados - RF034

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF034 - Exportacao de Resultados
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────────┐
│    tenants      │       │  export_jobs            │
├─────────────────┤       ├─────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                 │
│ nome            │  │    │ tenant_id (FK)          │──┐
│ ...             │  └───>│ user_id (FK)            │  │
└─────────────────┘       │ query_params            │  │
                          │ export_format           │  │
                          │ status                  │  │
                          │ total_records           │  │
                          │ file_path               │  │
                          │ file_size               │  │
                          │ expires_at              │  │
                          │ ...                     │  │
                          └─────────────────────────┘  │
                                    │                  │
                                    │                  │
                          ┌─────────┴──────────────┐   │
                          │ export_schedules       │   │
                          ├────────────────────────┤   │
                          │ id (PK)                │   │
                          │ tenant_id (FK)         │<──┘
                          │ user_id (FK)           │
                          │ name                   │
                          │ query_params           │
                          │ export_format          │
                          │ cron_expression        │
                          │ destination_type       │
                          │ destination_config     │
                          │ is_active              │
                          │ last_run_at            │
                          │ next_run_at            │
                          │ ...                    │
                          └────────────────────────┘
                                    │
                                    │
                          ┌─────────┴──────────────┐
                          │ export_executions      │
                          ├────────────────────────┤
                          │ id (PK)                │
                          │ tenant_id (FK)         │
                          │ schedule_id (FK)       │
                          │ export_job_id (FK)     │
                          │ status                 │
                          │ started_at             │
                          │ finished_at            │
                          │ error_message          │
                          │ ...                    │
                          └────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: export_jobs

**Descricao:** Armazena jobs de exportacao de resultados de buscas em diversos formatos (PDF, CSV, XLSX, JSON)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| user_id | UUID | NAO | - | Usuario que solicitou a exportacao |
| export_type | VARCHAR(50) | NAO | - | Tipo: SEARCH_RESULTS, DOCUMENTS_BATCH, REPORT |
| export_format | VARCHAR(20) | NAO | - | Formato: PDF, CSV, XLSX, JSON |
| query_params | JSONB | NAO | - | Parametros da busca/filtros aplicados |
| export_options | JSONB | SIM | NULL | Opcoes de exportacao (colunas, layout, etc) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status: PENDING, PROCESSING, COMPLETED, FAILED |
| total_records | INTEGER | SIM | NULL | Total de registros a exportar |
| processed_records | INTEGER | NAO | 0 | Registros ja processados |
| file_path | TEXT | SIM | NULL | Caminho do arquivo gerado |
| file_name | VARCHAR(500) | SIM | NULL | Nome do arquivo gerado |
| file_size | BIGINT | SIM | NULL | Tamanho em bytes |
| download_url | TEXT | SIM | NULL | URL temporaria para download |
| expires_at | TIMESTAMP | SIM | NULL | Data de expiracao do arquivo |
| started_at | TIMESTAMP | SIM | NULL | Inicio do processamento |
| finished_at | TIMESTAMP | SIM | NULL | Fim do processamento |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_export_jobs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_export_jobs_user | user_id | BTREE | Buscar jobs do usuario |
| idx_export_jobs_status | status | BTREE | Filtrar por status |
| idx_export_jobs_created | created_at | BTREE | Performance em ordenacao |
| idx_export_jobs_expires | expires_at | BTREE | Limpeza de arquivos expirados |
| idx_export_jobs_tenant_status | (tenant_id, status) | BTREE | Query comum: jobs por tenant e status |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_export_jobs | PRIMARY KEY | id | Chave primaria |
| fk_export_jobs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_export_jobs_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario solicitante |
| fk_export_jobs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_export_jobs_status | CHECK | status IN ('PENDING', 'PROCESSING', 'COMPLETED', 'FAILED') | Status validos |
| chk_export_jobs_format | CHECK | export_format IN ('PDF', 'CSV', 'XLSX', 'JSON') | Formatos validos |
| chk_export_jobs_type | CHECK | export_type IN ('SEARCH_RESULTS', 'DOCUMENTS_BATCH', 'REPORT') | Tipos validos |
| chk_export_jobs_records | CHECK | processed_records <= total_records | Processados <= total |

---

### 2.2 Tabela: export_schedules

**Descricao:** Armazena agendamentos de exportacoes periodicas automaticas

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | Usuario proprietario do agendamento |
| name | VARCHAR(200) | NAO | - | Nome descritivo do agendamento |
| description | TEXT | SIM | NULL | Descricao detalhada |
| export_type | VARCHAR(50) | NAO | - | Tipo: SEARCH_RESULTS, DOCUMENTS_BATCH, REPORT |
| export_format | VARCHAR(20) | NAO | - | Formato: PDF, CSV, XLSX, JSON |
| query_params | JSONB | NAO | - | Parametros da busca/filtros |
| export_options | JSONB | SIM | NULL | Opcoes de exportacao |
| cron_expression | VARCHAR(100) | NAO | - | Expressao cron para agendamento |
| timezone | VARCHAR(50) | NAO | 'America/Sao_Paulo' | Fuso horario para execucao |
| destination_type | VARCHAR(50) | NAO | - | Destino: EMAIL, FOLDER, WEBHOOK, FTP, S3 |
| destination_config | JSONB | NAO | - | Configuracao do destino (email, path, url, etc) |
| is_active | BOOLEAN | NAO | true | Agendamento ativo/pausado |
| last_run_at | TIMESTAMP | SIM | NULL | Ultima execucao |
| next_run_at | TIMESTAMP | SIM | NULL | Proxima execucao planejada |
| execution_count | INTEGER | NAO | 0 | Numero total de execucoes |
| success_count | INTEGER | NAO | 0 | Execucoes bem-sucedidas |
| failure_count | INTEGER | NAO | 0 | Execucoes com falha |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_export_schedules_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_export_schedules_user | user_id | BTREE | Agendamentos do usuario |
| idx_export_schedules_active | is_active | BTREE | Filtrar agendamentos ativos |
| idx_export_schedules_next_run | next_run_at | BTREE | Buscar proximas execucoes |
| idx_export_schedules_tenant_active | (tenant_id, is_active) | BTREE | Query comum |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_export_schedules | PRIMARY KEY | id | Chave primaria |
| fk_export_schedules_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_export_schedules_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario proprietario |
| fk_export_schedules_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_export_schedules_name | UNIQUE | (tenant_id, name) | Nome unico por tenant |
| chk_export_schedules_format | CHECK | export_format IN ('PDF', 'CSV', 'XLSX', 'JSON') | Formatos validos |
| chk_export_schedules_destination | CHECK | destination_type IN ('EMAIL', 'FOLDER', 'WEBHOOK', 'FTP', 'S3') | Destinos validos |

---

### 2.3 Tabela: export_executions

**Descricao:** Historico de execucoes de agendamentos de exportacao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| schedule_id | UUID | NAO | - | FK para export_schedules |
| export_job_id | UUID | SIM | NULL | FK para export_jobs (job gerado) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status: PENDING, RUNNING, SUCCESS, FAILED |
| started_at | TIMESTAMP | SIM | NULL | Inicio da execucao |
| finished_at | TIMESTAMP | SIM | NULL | Fim da execucao |
| duration_ms | INTEGER | SIM | NULL | Duracao em milissegundos |
| records_exported | INTEGER | SIM | NULL | Registros exportados |
| file_size | BIGINT | SIM | NULL | Tamanho do arquivo gerado |
| delivery_status | VARCHAR(20) | SIM | NULL | Status da entrega: SENT, DELIVERED, FAILED |
| error_message | TEXT | SIM | NULL | Mensagem de erro |
| error_stack | TEXT | SIM | NULL | Stack trace do erro |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_export_executions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_export_executions_schedule | schedule_id | BTREE | Execucoes de um agendamento |
| idx_export_executions_job | export_job_id | BTREE | Relacionar com job |
| idx_export_executions_status | status | BTREE | Filtrar por status |
| idx_export_executions_created | created_at | BTREE | Ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_export_executions | PRIMARY KEY | id | Chave primaria |
| fk_export_executions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_export_executions_schedule | FOREIGN KEY | schedule_id REFERENCES export_schedules(id) | Agendamento |
| fk_export_executions_job | FOREIGN KEY | export_job_id REFERENCES export_jobs(id) | Job gerado |
| fk_export_executions_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_export_executions_status | CHECK | status IN ('PENDING', 'RUNNING', 'SUCCESS', 'FAILED') | Status validos |
| chk_export_executions_delivery | CHECK | delivery_status IN ('SENT', 'DELIVERED', 'FAILED') OR delivery_status IS NULL | Status de entrega validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | export_jobs | Tenant possui muitos jobs de exportacao |
| tenants | 1:N | export_schedules | Tenant possui muitos agendamentos |
| tenants | 1:N | export_executions | Tenant possui muitas execucoes |
| users | 1:N | export_jobs | Usuario cria jobs de exportacao |
| users | 1:N | export_schedules | Usuario cria agendamentos |
| export_schedules | 1:N | export_executions | Agendamento possui muitas execucoes |
| export_jobs | 1:1 | export_executions | Execucao pode gerar um job |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF034 - Exportacao de Resultados
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: export_jobs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS export_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    export_type VARCHAR(50) NOT NULL,
    export_format VARCHAR(20) NOT NULL,
    query_params JSONB NOT NULL,
    export_options JSONB,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    total_records INTEGER,
    processed_records INTEGER NOT NULL DEFAULT 0,
    file_path TEXT,
    file_name VARCHAR(500),
    file_size BIGINT,
    download_url TEXT,
    expires_at TIMESTAMP,
    started_at TIMESTAMP,
    finished_at TIMESTAMP,
    error_message TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_export_jobs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_export_jobs_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_export_jobs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_export_jobs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_export_jobs_status
        CHECK (status IN ('PENDING', 'PROCESSING', 'COMPLETED', 'FAILED')),
    CONSTRAINT chk_export_jobs_format
        CHECK (export_format IN ('PDF', 'CSV', 'XLSX', 'JSON')),
    CONSTRAINT chk_export_jobs_type
        CHECK (export_type IN ('SEARCH_RESULTS', 'DOCUMENTS_BATCH', 'REPORT')),
    CONSTRAINT chk_export_jobs_records
        CHECK (total_records IS NULL OR processed_records <= total_records)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_export_jobs_tenant
    ON export_jobs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_export_jobs_user
    ON export_jobs(user_id);
CREATE INDEX IF NOT EXISTS idx_export_jobs_status
    ON export_jobs(status);
CREATE INDEX IF NOT EXISTS idx_export_jobs_created
    ON export_jobs(created_at);
CREATE INDEX IF NOT EXISTS idx_export_jobs_expires
    ON export_jobs(expires_at);
CREATE INDEX IF NOT EXISTS idx_export_jobs_tenant_status
    ON export_jobs(tenant_id, status);
CREATE INDEX IF NOT EXISTS idx_export_jobs_ativo
    ON export_jobs(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE export_jobs IS 'Jobs de exportacao de resultados em diversos formatos';
COMMENT ON COLUMN export_jobs.id IS 'Identificador unico do job';
COMMENT ON COLUMN export_jobs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN export_jobs.user_id IS 'Usuario que solicitou a exportacao';
COMMENT ON COLUMN export_jobs.export_type IS 'Tipo de exportacao: SEARCH_RESULTS, DOCUMENTS_BATCH, REPORT';
COMMENT ON COLUMN export_jobs.export_format IS 'Formato de exportacao: PDF, CSV, XLSX, JSON';
COMMENT ON COLUMN export_jobs.query_params IS 'Parametros da busca ou filtros aplicados';
COMMENT ON COLUMN export_jobs.export_options IS 'Opcoes de exportacao (colunas, layout, etc)';
COMMENT ON COLUMN export_jobs.status IS 'Status do job: PENDING, PROCESSING, COMPLETED, FAILED';
COMMENT ON COLUMN export_jobs.download_url IS 'URL temporaria para download do arquivo';
COMMENT ON COLUMN export_jobs.expires_at IS 'Data de expiracao do arquivo gerado';


-- ---------------------------------------------
-- Tabela: export_schedules
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS export_schedules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    export_type VARCHAR(50) NOT NULL,
    export_format VARCHAR(20) NOT NULL,
    query_params JSONB NOT NULL,
    export_options JSONB,
    cron_expression VARCHAR(100) NOT NULL,
    timezone VARCHAR(50) NOT NULL DEFAULT 'America/Sao_Paulo',
    destination_type VARCHAR(50) NOT NULL,
    destination_config JSONB NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT true,
    last_run_at TIMESTAMP,
    next_run_at TIMESTAMP,
    execution_count INTEGER NOT NULL DEFAULT 0,
    success_count INTEGER NOT NULL DEFAULT 0,
    failure_count INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_export_schedules_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_export_schedules_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_export_schedules_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_export_schedules_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_export_schedules_name
        UNIQUE (tenant_id, name),

    -- Check Constraints
    CONSTRAINT chk_export_schedules_format
        CHECK (export_format IN ('PDF', 'CSV', 'XLSX', 'JSON')),
    CONSTRAINT chk_export_schedules_destination
        CHECK (destination_type IN ('EMAIL', 'FOLDER', 'WEBHOOK', 'FTP', 'S3'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_export_schedules_tenant
    ON export_schedules(tenant_id);
CREATE INDEX IF NOT EXISTS idx_export_schedules_user
    ON export_schedules(user_id);
CREATE INDEX IF NOT EXISTS idx_export_schedules_active
    ON export_schedules(is_active);
CREATE INDEX IF NOT EXISTS idx_export_schedules_next_run
    ON export_schedules(next_run_at);
CREATE INDEX IF NOT EXISTS idx_export_schedules_tenant_active
    ON export_schedules(tenant_id, is_active);

-- Comentarios
COMMENT ON TABLE export_schedules IS 'Agendamentos de exportacoes periodicas automaticas';
COMMENT ON COLUMN export_schedules.id IS 'Identificador unico do agendamento';
COMMENT ON COLUMN export_schedules.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN export_schedules.name IS 'Nome descritivo do agendamento';
COMMENT ON COLUMN export_schedules.cron_expression IS 'Expressao cron para agendamento (ex: 0 6 * * 1)';
COMMENT ON COLUMN export_schedules.destination_type IS 'Tipo de destino: EMAIL, FOLDER, WEBHOOK, FTP, S3';
COMMENT ON COLUMN export_schedules.destination_config IS 'Configuracao do destino (email, path, url, credentials)';
COMMENT ON COLUMN export_schedules.is_active IS 'Agendamento ativo ou pausado';
COMMENT ON COLUMN export_schedules.next_run_at IS 'Proxima execucao planejada';


-- ---------------------------------------------
-- Tabela: export_executions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS export_executions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    schedule_id UUID NOT NULL,
    export_job_id UUID,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    started_at TIMESTAMP,
    finished_at TIMESTAMP,
    duration_ms INTEGER,
    records_exported INTEGER,
    file_size BIGINT,
    delivery_status VARCHAR(20),
    error_message TEXT,
    error_stack TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_export_executions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_export_executions_schedule
        FOREIGN KEY (schedule_id) REFERENCES export_schedules(id),
    CONSTRAINT fk_export_executions_job
        FOREIGN KEY (export_job_id) REFERENCES export_jobs(id),
    CONSTRAINT fk_export_executions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_export_executions_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_export_executions_status
        CHECK (status IN ('PENDING', 'RUNNING', 'SUCCESS', 'FAILED')),
    CONSTRAINT chk_export_executions_delivery
        CHECK (delivery_status IN ('SENT', 'DELIVERED', 'FAILED') OR delivery_status IS NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_export_executions_tenant
    ON export_executions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_export_executions_schedule
    ON export_executions(schedule_id);
CREATE INDEX IF NOT EXISTS idx_export_executions_job
    ON export_executions(export_job_id);
CREATE INDEX IF NOT EXISTS idx_export_executions_status
    ON export_executions(status);
CREATE INDEX IF NOT EXISTS idx_export_executions_created
    ON export_executions(created_at);

-- Comentarios
COMMENT ON TABLE export_executions IS 'Historico de execucoes de agendamentos de exportacao';
COMMENT ON COLUMN export_executions.id IS 'Identificador unico da execucao';
COMMENT ON COLUMN export_executions.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN export_executions.schedule_id IS 'Agendamento que originou esta execucao';
COMMENT ON COLUMN export_executions.export_job_id IS 'Job de exportacao gerado por esta execucao';
COMMENT ON COLUMN export_executions.status IS 'Status da execucao: PENDING, RUNNING, SUCCESS, FAILED';
COMMENT ON COLUMN export_executions.delivery_status IS 'Status da entrega: SENT, DELIVERED, FAILED';
COMMENT ON COLUMN export_executions.duration_ms IS 'Duracao da execucao em milissegundos';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para export_jobs
-- Os registros serao criados dinamicamente pelos usuarios
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Multi-tenancy:** Todas as tabelas incluem `tenant_id` para isolamento de dados
- **Status de Jobs:** O campo `status` permite rastrear o ciclo de vida completo da exportacao
- **Expiracao de Arquivos:** Campo `expires_at` permite limpeza automatica de arquivos temporarios
- **JSONB para Flexibilidade:** `query_params` e `export_options` em JSONB permitem diferentes tipos de exportacao sem alterar schema
- **Retry Logic:** Campo `retry_count` permite implementar tentativas automaticas em caso de falha
- **Auditoria Completa:** Campos `created_by`, `updated_by`, `created_at`, `updated_at` em todas as tabelas

### 6.2 Consideracoes de Performance

- **Indices Compostos:** Indices em `(tenant_id, status)` otimizam queries comuns
- **Particionamento:** Considerar particionamento de `export_jobs` por data para grandes volumes
- **Limpeza Automatica:** Job agendado deve limpar registros expirados baseado em `expires_at`
- **Limite de Arquivos:** Implementar politica de retencao (ex: 7 dias para arquivos temporarios)

### 6.3 Integracao com Sistema

- **Queue System:** Jobs devem ser processados em background usando Celery ou similar
- **Storage:** Arquivos gerados devem ser armazenados em S3 ou storage compartilhado
- **Notificacoes:** Sistema deve notificar usuarios quando exportacao estiver pronta
- **Seguranca:** URLs de download devem ser temporarias e assinadas

### 6.4 Limites e Restricoes

- **Max Registros por Job:** 10.000 (conforme UC-RF034)
- **Max Tamanho de Arquivo:** 50 MB para download direto (UC01)
- **Max Tamanho ZIP:** 500 MB para download em lote (UC03)
- **Timeout de Processamento:** 5-10 minutos
- **Retencao de Arquivos:** 24 horas para links temporarios, 7 dias para historico

### 6.5 Formatos Suportados

- **PDF:** Relatorios formatados, listas com thumbnails, fichas individuais
- **CSV:** Exportacao simples para planilhas
- **XLSX:** Excel com formatacao, multiplas abas, graficos
- **JSON:** Dados estruturados para integracao com APIs

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
