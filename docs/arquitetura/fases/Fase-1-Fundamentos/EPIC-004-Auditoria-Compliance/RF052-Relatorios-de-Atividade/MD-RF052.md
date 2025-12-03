# Modelo de Dados - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF052 - Relatorios de Atividade]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐
│    tenants      │       │  report_configs      │
├─────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ report_type          │  │
└─────────────────┘       │ frequency            │  │
                          │ schedule_time        │  │
                          │ format               │  │
                          │ recipients           │  │
                          │ parameters           │  │
                          │ ativo                │  │
                          └──────────────────────┘  │
                                    │               │
                                    │               │
                          ┌─────────┴───────────┐   │
                          │  report_history     │   │
                          ├─────────────────────┤   │
                          │ id (PK)             │   │
                          │ tenant_id (FK)      │<──┘
                          │ report_config_id    │
                          │ report_type         │
                          │ period_start        │
                          │ period_end          │
                          │ format              │
                          │ file_path           │
                          │ file_size           │
                          │ generation_status   │
                          │ error_message       │
                          │ marked_important    │
                          └─────────────────────┘
                                    │
                                    │
                          ┌─────────┴───────────┐
                          │ report_deliveries   │
                          ├─────────────────────┤
                          │ id (PK)             │
                          │ tenant_id (FK)      │
                          │ report_history_id   │
                          │ recipient_email     │
                          │ sent_at             │
                          │ delivery_status     │
                          │ error_message       │
                          │ retry_count         │
                          └─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: report_configs

**Descricao:** Armazena configuracoes de relatorios automaticos e templates salvos

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| report_type | VARCHAR(50) | NAO | - | Tipo: ATIVIDADE, ACESSOS, UPLOADS, ERROS, USUARIOS, SEGURANCA |
| frequency | VARCHAR(20) | NAO | - | Periodicidade: DIARIO, SEMANAL, MENSAL, SOB_DEMANDA |
| schedule_time | TIME | SIM | NULL | Horario de execucao (ex: 06:00) |
| schedule_day | INTEGER | SIM | NULL | Dia do mes (mensal) ou dia da semana (semanal) |
| format | VARCHAR(20) | NAO | PDF | Formato: PDF, EXCEL, HTML, CSV |
| recipients | JSONB | NAO | [] | Lista de emails destinatarios |
| parameters | JSONB | SIM | NULL | Parametros especificos (competencia, filtros) |
| include_charts | BOOLEAN | NAO | true | Incluir graficos no relatorio |
| detail_level | VARCHAR(20) | NAO | RESUMIDO | Nivel: RESUMIDO, DETALHADO |
| last_execution | TIMESTAMP | SIM | NULL | Ultima execucao bem sucedida |
| next_execution | TIMESTAMP | SIM | NULL | Proxima execucao agendada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_report_configs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_report_configs_type | report_type | BTREE | Filtro por tipo de relatorio |
| idx_report_configs_next_exec | next_execution | BTREE | Job agendado busca proximas execucoes |
| idx_report_configs_active | ativo | BTREE | Filtro por relatorios ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_report_configs | PRIMARY KEY | id | Chave primaria |
| fk_report_configs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_report_configs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_report_configs_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| chk_report_configs_type | CHECK | report_type IN ('ATIVIDADE','ACESSOS','UPLOADS','ERROS','USUARIOS','SEGURANCA') | Tipos validos |
| chk_report_configs_freq | CHECK | frequency IN ('DIARIO','SEMANAL','MENSAL','SOB_DEMANDA') | Frequencias validas |
| chk_report_configs_format | CHECK | format IN ('PDF','EXCEL','HTML','CSV') | Formatos validos |
| chk_report_configs_detail | CHECK | detail_level IN ('RESUMIDO','DETALHADO') | Niveis validos |

---

### 2.2 Tabela: report_history

**Descricao:** Historico de relatorios gerados (automaticos e sob demanda)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| report_config_id | UUID | SIM | NULL | FK para report_configs (NULL se sob demanda) |
| report_type | VARCHAR(50) | NAO | - | Tipo do relatorio gerado |
| period_start | DATE | NAO | - | Data inicio do periodo |
| period_end | DATE | NAO | - | Data fim do periodo |
| format | VARCHAR(20) | NAO | - | Formato do arquivo gerado |
| file_path | VARCHAR(500) | SIM | NULL | Caminho do arquivo no storage |
| file_size | BIGINT | SIM | NULL | Tamanho do arquivo em bytes |
| generation_status | VARCHAR(20) | NAO | PENDING | Status: PENDING, PROCESSING, SUCCESS, FAILED |
| error_message | TEXT | SIM | NULL | Mensagem de erro (se falhou) |
| generation_started_at | TIMESTAMP | SIM | NULL | Inicio da geracao |
| generation_completed_at | TIMESTAMP | SIM | NULL | Fim da geracao |
| marked_important | BOOLEAN | NAO | false | Marcado para retencao indefinida |
| retention_until | DATE | SIM | NULL | Data de expiracao automatica |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_report_history_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_report_history_config | report_config_id | BTREE | Busca por configuracao |
| idx_report_history_type | report_type | BTREE | Filtro por tipo |
| idx_report_history_period | period_start, period_end | BTREE | Busca por periodo |
| idx_report_history_status | generation_status | BTREE | Filtro por status |
| idx_report_history_created | created_at | BTREE | Ordenacao por data |
| idx_report_history_retention | retention_until | BTREE | Job de limpeza |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_report_history | PRIMARY KEY | id | Chave primaria |
| fk_report_history_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_report_history_config | FOREIGN KEY | report_config_id REFERENCES report_configs(id) | Configuracao origem |
| fk_report_history_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_report_history_status | CHECK | generation_status IN ('PENDING','PROCESSING','SUCCESS','FAILED') | Status validos |
| chk_report_history_period | CHECK | period_end >= period_start | Periodo valido |

---

### 2.3 Tabela: report_deliveries

**Descricao:** Registro de entregas de relatorios por email

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| report_history_id | UUID | NAO | - | FK para report_history |
| recipient_email | VARCHAR(255) | NAO | - | Email do destinatario |
| sent_at | TIMESTAMP | SIM | NULL | Data/hora do envio |
| delivery_status | VARCHAR(20) | NAO | PENDING | Status: PENDING, SENT, FAILED |
| error_message | TEXT | SIM | NULL | Mensagem de erro (se falhou) |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas de reenvio |
| next_retry | TIMESTAMP | SIM | NULL | Proxima tentativa de reenvio |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_report_deliveries_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_report_deliveries_report | report_history_id | BTREE | Busca por relatorio |
| idx_report_deliveries_status | delivery_status | BTREE | Filtro por status |
| idx_report_deliveries_next_retry | next_retry | BTREE | Job de reenvio |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_report_deliveries | PRIMARY KEY | id | Chave primaria |
| fk_report_deliveries_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_report_deliveries_report | FOREIGN KEY | report_history_id REFERENCES report_history(id) | Relatorio enviado |
| fk_report_deliveries_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_report_deliveries_status | CHECK | delivery_status IN ('PENDING','SENT','FAILED') | Status validos |
| chk_report_deliveries_retry | CHECK | retry_count >= 0 AND retry_count <= 3 | Maximo 3 tentativas |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | report_configs | Tenant possui muitas configuracoes de relatorio |
| tenants | 1:N | report_history | Tenant possui muitos relatorios gerados |
| tenants | 1:N | report_deliveries | Tenant possui muitas entregas |
| report_configs | 1:N | report_history | Configuracao gera muitos relatorios |
| report_history | 1:N | report_deliveries | Relatorio pode ter multiplas entregas |
| users | 1:N | report_configs | Usuario cria/atualiza configuracoes |
| users | 1:N | report_history | Usuario gera relatorios sob demanda |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF052 - Relatorios de Atividade
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: report_configs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS report_configs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    report_type VARCHAR(50) NOT NULL,
    frequency VARCHAR(20) NOT NULL,
    schedule_time TIME,
    schedule_day INTEGER,
    format VARCHAR(20) NOT NULL DEFAULT 'PDF',
    recipients JSONB NOT NULL DEFAULT '[]'::jsonb,
    parameters JSONB,
    include_charts BOOLEAN NOT NULL DEFAULT true,
    detail_level VARCHAR(20) NOT NULL DEFAULT 'RESUMIDO',
    last_execution TIMESTAMP,
    next_execution TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_report_configs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_report_configs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_report_configs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_report_configs_type
        CHECK (report_type IN ('ATIVIDADE','ACESSOS','UPLOADS','ERROS','USUARIOS','SEGURANCA')),
    CONSTRAINT chk_report_configs_freq
        CHECK (frequency IN ('DIARIO','SEMANAL','MENSAL','SOB_DEMANDA')),
    CONSTRAINT chk_report_configs_format
        CHECK (format IN ('PDF','EXCEL','HTML','CSV')),
    CONSTRAINT chk_report_configs_detail
        CHECK (detail_level IN ('RESUMIDO','DETALHADO')),
    CONSTRAINT chk_report_configs_schedule_day
        CHECK (schedule_day IS NULL OR (schedule_day >= 0 AND schedule_day <= 31))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_report_configs_tenant
    ON report_configs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_report_configs_type
    ON report_configs(report_type);
CREATE INDEX IF NOT EXISTS idx_report_configs_next_exec
    ON report_configs(next_execution) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_report_configs_active
    ON report_configs(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE report_configs IS 'Configuracoes de relatorios automaticos e templates salvos';
COMMENT ON COLUMN report_configs.id IS 'Identificador unico';
COMMENT ON COLUMN report_configs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN report_configs.report_type IS 'Tipo do relatorio: ATIVIDADE, ACESSOS, UPLOADS, ERROS, USUARIOS, SEGURANCA';
COMMENT ON COLUMN report_configs.frequency IS 'Periodicidade: DIARIO, SEMANAL, MENSAL, SOB_DEMANDA';
COMMENT ON COLUMN report_configs.schedule_time IS 'Horario de execucao automatica';
COMMENT ON COLUMN report_configs.schedule_day IS 'Dia do mes (1-31) ou dia da semana (0-6)';
COMMENT ON COLUMN report_configs.recipients IS 'Array JSON de emails destinatarios';
COMMENT ON COLUMN report_configs.parameters IS 'Parametros especificos do relatorio (competencia, filtros)';


-- ---------------------------------------------
-- Tabela: report_history
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS report_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    report_config_id UUID,
    report_type VARCHAR(50) NOT NULL,
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,
    format VARCHAR(20) NOT NULL,
    file_path VARCHAR(500),
    file_size BIGINT,
    generation_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    error_message TEXT,
    generation_started_at TIMESTAMP,
    generation_completed_at TIMESTAMP,
    marked_important BOOLEAN NOT NULL DEFAULT false,
    retention_until DATE,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_report_history_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_report_history_config
        FOREIGN KEY (report_config_id) REFERENCES report_configs(id),
    CONSTRAINT fk_report_history_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_report_history_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_report_history_status
        CHECK (generation_status IN ('PENDING','PROCESSING','SUCCESS','FAILED')),
    CONSTRAINT chk_report_history_period
        CHECK (period_end >= period_start)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_report_history_tenant
    ON report_history(tenant_id);
CREATE INDEX IF NOT EXISTS idx_report_history_config
    ON report_history(report_config_id);
CREATE INDEX IF NOT EXISTS idx_report_history_type
    ON report_history(report_type);
CREATE INDEX IF NOT EXISTS idx_report_history_period
    ON report_history(period_start, period_end);
CREATE INDEX IF NOT EXISTS idx_report_history_status
    ON report_history(generation_status);
CREATE INDEX IF NOT EXISTS idx_report_history_created
    ON report_history(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_report_history_retention
    ON report_history(retention_until) WHERE marked_important = false;

-- Comentarios
COMMENT ON TABLE report_history IS 'Historico de relatorios gerados (automaticos e sob demanda)';
COMMENT ON COLUMN report_history.report_config_id IS 'Configuracao origem (NULL se relatorio sob demanda)';
COMMENT ON COLUMN report_history.generation_status IS 'Status: PENDING, PROCESSING, SUCCESS, FAILED';
COMMENT ON COLUMN report_history.marked_important IS 'Marcado para retencao indefinida';
COMMENT ON COLUMN report_history.retention_until IS 'Data de expiracao automatica';


-- ---------------------------------------------
-- Tabela: report_deliveries
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS report_deliveries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    report_history_id UUID NOT NULL,
    recipient_email VARCHAR(255) NOT NULL,
    sent_at TIMESTAMP,
    delivery_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    error_message TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    next_retry TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_report_deliveries_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_report_deliveries_report
        FOREIGN KEY (report_history_id) REFERENCES report_history(id),
    CONSTRAINT fk_report_deliveries_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_report_deliveries_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_report_deliveries_status
        CHECK (delivery_status IN ('PENDING','SENT','FAILED')),
    CONSTRAINT chk_report_deliveries_retry
        CHECK (retry_count >= 0 AND retry_count <= 3)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_report_deliveries_tenant
    ON report_deliveries(tenant_id);
CREATE INDEX IF NOT EXISTS idx_report_deliveries_report
    ON report_deliveries(report_history_id);
CREATE INDEX IF NOT EXISTS idx_report_deliveries_status
    ON report_deliveries(delivery_status);
CREATE INDEX IF NOT EXISTS idx_report_deliveries_next_retry
    ON report_deliveries(next_retry) WHERE delivery_status = 'FAILED' AND retry_count < 3;

-- Comentarios
COMMENT ON TABLE report_deliveries IS 'Registro de entregas de relatorios por email';
COMMENT ON COLUMN report_deliveries.delivery_status IS 'Status: PENDING, SENT, FAILED';
COMMENT ON COLUMN report_deliveries.retry_count IS 'Numero de tentativas (maximo 3)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nenhum dado inicial necessario
-- Configuracoes serao criadas pelos usuarios
```

---

## 6. Observacoes

- **Retencao de Relatorios:**
  - Relatorios automaticos: 90 dias (configurable)
  - Relatorios sob demanda: 30 dias (configurable)
  - Relatorios marcados como importantes: retencao indefinida
  - Job de limpeza deve executar diariamente

- **Performance:**
  - Indices otimizados para queries de dashboard (tempo real)
  - Campo `next_execution` indexado para job scheduler
  - Particionamento de `report_history` por mes pode ser considerado em producao

- **Storage:**
  - Arquivos gerados devem ser armazenados em storage externo (S3, MinIO)
  - Campo `file_path` armazena referencia, nao o arquivo
  - Considerar compressao de relatorios antigos

- **Jobs Agendados:**
  - Job de geracao de relatorios: executar a cada 5 minutos
  - Job de envio de emails: executar a cada 1 minuto
  - Job de reenvio: executar a cada 15 minutos
  - Job de limpeza: executar diariamente as 02:00

- **Escalabilidade:**
  - Relatorios grandes devem ser processados em background (queue)
  - Considerar cache de metricas para dashboard
  - Usar views materializadas para dados agregados

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
