# Modelo de Dados - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │   ocr_jobs          │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ document_id (FK)    │  │
└─────────────────┘       │ engine              │  │
                          │ status              │  │
                          │ ...                 │  │
                          └─────────────────────┘  │
                                    │              │
                                    │              │
                          ┌─────────┴──────────┐   │
                          │ ocr_extracted_text │   │
                          ├────────────────────┤   │
                          │ id (PK)            │   │
                          │ tenant_id (FK)     │<──┘
                          │ ocr_job_id (FK)    │
                          │ page_number        │
                          │ text_content       │
                          │ confidence         │
                          │ ...                │
                          └────────────────────┘
                                    │
                                    │
                          ┌─────────┴──────────┐
                          │ ocr_engine_configs │
                          ├────────────────────┤
                          │ id (PK)            │
                          │ tenant_id (FK)     │
                          │ engine_name        │
                          │ config_json        │
                          │ ...                │
                          └────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: ocr_jobs

**Descricao:** Armazena os jobs de processamento OCR para documentos, controlando o status e configuracoes de cada processamento.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents (documento sendo processado) |
| engine | VARCHAR(50) | NAO | 'tesseract' | Motor OCR utilizado (tesseract, azure, google, aws) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status do job (PENDING, PROCESSING, COMPLETED, FAILED, RETRY) |
| priority | INTEGER | NAO | 0 | Prioridade do job (0=normal, 1=alta) |
| language | VARCHAR(10) | NAO | 'pt-BR' | Idioma para reconhecimento |
| preprocessing_level | VARCHAR(20) | NAO | 'medium' | Nivel de pre-processamento (low, medium, high, maximum) |
| total_pages | INTEGER | SIM | NULL | Total de paginas a processar |
| processed_pages | INTEGER | NAO | 0 | Paginas ja processadas |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas de reprocessamento |
| max_retries | INTEGER | NAO | 5 | Maximo de tentativas permitidas |
| started_at | TIMESTAMP | SIM | NULL | Quando o processamento iniciou |
| completed_at | TIMESTAMP | SIM | NULL | Quando o processamento concluiu |
| error_message | TEXT | SIM | NULL | Mensagem de erro (se houver) |
| error_type | VARCHAR(50) | SIM | NULL | Tipo do erro (TIMEOUT, LOW_QUALITY, ENGINE_ERROR, etc) |
| processing_time_ms | INTEGER | SIM | NULL | Tempo total de processamento em milissegundos |
| average_confidence | DECIMAL(5,2) | SIM | NULL | Confianca media do OCR (0-100) |
| config_snapshot | JSONB | SIM | NULL | Snapshot da configuracao utilizada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_jobs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_ocr_jobs_document | document_id | BTREE | Busca rapida por documento |
| idx_ocr_jobs_status | status | BTREE | Monitoramento de fila por status |
| idx_ocr_jobs_priority | priority, created_at | BTREE | Ordenacao por prioridade e data |
| idx_ocr_jobs_created | created_at | BTREE | Performance em ordenacao temporal |
| idx_ocr_jobs_engine | engine | BTREE | Metricas por motor |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_jobs | PRIMARY KEY | id | Chave primaria |
| fk_ocr_jobs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_jobs_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento processado |
| fk_ocr_jobs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_ocr_jobs_status | CHECK | status IN ('PENDING','PROCESSING','COMPLETED','FAILED','RETRY') | Status validos |
| chk_ocr_jobs_engine | CHECK | engine IN ('tesseract','azure','google','aws') | Motores validos |
| chk_ocr_jobs_priority | CHECK | priority >= 0 | Prioridade nao negativa |
| chk_ocr_jobs_retry | CHECK | retry_count <= max_retries | Retries dentro do limite |
| chk_ocr_jobs_confidence | CHECK | average_confidence BETWEEN 0 AND 100 | Confianca valida |

---

### 2.2 Tabela: ocr_extracted_text

**Descricao:** Armazena o texto extraido por OCR de cada pagina de documento, incluindo metricas de confianca e coordenadas.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| ocr_job_id | UUID | NAO | - | FK para ocr_jobs |
| document_id | UUID | NAO | - | FK para documents (desnormalizacao para performance) |
| page_number | INTEGER | NAO | - | Numero da pagina no documento |
| text_content | TEXT | NAO | - | Texto extraido da pagina |
| text_content_tsv | TSVECTOR | SIM | NULL | Vetor de busca full-text |
| confidence | DECIMAL(5,2) | SIM | NULL | Confianca do OCR para esta pagina (0-100) |
| word_count | INTEGER | SIM | NULL | Numero de palavras reconhecidas |
| low_confidence_words | INTEGER | SIM | NULL | Palavras com baixa confianca |
| bounding_boxes | JSONB | SIM | NULL | Coordenadas de texto na imagem |
| language_detected | VARCHAR(10) | SIM | NULL | Idioma detectado automaticamente |
| has_handwriting | BOOLEAN | NAO | false | Indica se possui texto manuscrito |
| processing_time_ms | INTEGER | SIM | NULL | Tempo de processamento desta pagina |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_text_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_text_job | ocr_job_id | BTREE | Performance em joins |
| idx_ocr_text_document | document_id | BTREE | Busca por documento |
| idx_ocr_text_page | document_id, page_number | BTREE | Busca por pagina especifica |
| idx_ocr_text_tsv | text_content_tsv | GIN | Busca full-text |
| idx_ocr_text_confidence | confidence | BTREE | Busca por confianca |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_extracted_text | PRIMARY KEY | id | Chave primaria |
| fk_ocr_text_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_text_job | FOREIGN KEY | ocr_job_id REFERENCES ocr_jobs(id) | Job que gerou o texto |
| fk_ocr_text_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento origem |
| uq_ocr_text_page | UNIQUE | (ocr_job_id, page_number) | Pagina unica por job |
| chk_ocr_text_page | CHECK | page_number > 0 | Numero de pagina valido |
| chk_ocr_text_confidence | CHECK | confidence BETWEEN 0 AND 100 | Confianca valida |

---

### 2.3 Tabela: ocr_engine_configs

**Descricao:** Armazena configuracoes dos motores de OCR por tenant e tipo de documento.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| engine_name | VARCHAR(50) | NAO | - | Nome do motor (tesseract, azure, google, aws) |
| document_type | VARCHAR(100) | SIM | NULL | Tipo de documento (NULL = padrao) |
| is_default | BOOLEAN | NAO | false | Se e a configuracao padrao do tenant |
| enabled | BOOLEAN | NAO | true | Se o motor esta habilitado |
| api_endpoint | VARCHAR(500) | SIM | NULL | Endpoint da API (para motores cloud) |
| api_key_encrypted | TEXT | SIM | NULL | Chave de API criptografada |
| language | VARCHAR(10) | NAO | 'pt-BR' | Idioma padrao |
| preprocessing_level | VARCHAR(20) | NAO | 'medium' | Nivel de pre-processamento padrao |
| dpi_minimum | INTEGER | NAO | 150 | DPI minimo aceito |
| timeout_seconds | INTEGER | NAO | 30 | Timeout por pagina |
| max_retries | INTEGER | NAO | 5 | Tentativas maximas em falha |
| parallel_workers | INTEGER | NAO | 4 | Workers simultaneos |
| config_json | JSONB | SIM | NULL | Configuracoes adicionais especificas do motor |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_configs_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_configs_engine | engine_name | BTREE | Busca por motor |
| idx_ocr_configs_default | tenant_id, is_default | BTREE | Busca config padrao |
| idx_ocr_configs_type | tenant_id, document_type | BTREE | Busca por tipo de documento |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_engine_configs | PRIMARY KEY | id | Chave primaria |
| fk_ocr_configs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_configs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_ocr_configs_engine_type | UNIQUE | (tenant_id, engine_name, document_type) | Config unica por motor/tipo |
| chk_ocr_configs_engine | CHECK | engine_name IN ('tesseract','azure','google','aws') | Motor valido |
| chk_ocr_configs_dpi | CHECK | dpi_minimum >= 72 | DPI minimo valido |
| chk_ocr_configs_timeout | CHECK | timeout_seconds > 0 | Timeout positivo |
| chk_ocr_configs_workers | CHECK | parallel_workers > 0 | Workers positivo |

---

### 2.4 Tabela: ocr_metrics

**Descricao:** Armazena metricas agregadas de processamento OCR para monitoramento e analise.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| metric_date | DATE | NAO | - | Data da metrica |
| metric_hour | INTEGER | SIM | NULL | Hora da metrica (0-23, NULL = dia inteiro) |
| engine | VARCHAR(50) | NAO | - | Motor OCR |
| total_jobs | INTEGER | NAO | 0 | Total de jobs processados |
| completed_jobs | INTEGER | NAO | 0 | Jobs concluidos com sucesso |
| failed_jobs | INTEGER | NAO | 0 | Jobs que falharam |
| total_pages | INTEGER | NAO | 0 | Total de paginas processadas |
| average_processing_time_ms | INTEGER | SIM | NULL | Tempo medio de processamento |
| average_confidence | DECIMAL(5,2) | SIM | NULL | Confianca media |
| total_processing_time_ms | BIGINT | NAO | 0 | Tempo total de processamento |
| peak_queue_size | INTEGER | SIM | NULL | Tamanho maximo da fila |
| error_types | JSONB | SIM | NULL | Contagem de tipos de erro |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_metrics_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_metrics_date | metric_date | BTREE | Busca por periodo |
| idx_ocr_metrics_engine | engine | BTREE | Metricas por motor |
| idx_ocr_metrics_tenant_date | tenant_id, metric_date, engine | BTREE | Busca composta |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_metrics | PRIMARY KEY | id | Chave primaria |
| fk_ocr_metrics_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| uq_ocr_metrics_unique | UNIQUE | (tenant_id, metric_date, metric_hour, engine) | Metrica unica |
| chk_ocr_metrics_hour | CHECK | metric_hour IS NULL OR metric_hour BETWEEN 0 AND 23 | Hora valida |
| chk_ocr_metrics_jobs | CHECK | completed_jobs + failed_jobs <= total_jobs | Jobs consistentes |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | ocr_jobs | Tenant possui muitos jobs de OCR |
| tenants | 1:N | ocr_extracted_text | Tenant possui muitos textos extraidos |
| tenants | 1:N | ocr_engine_configs | Tenant possui muitas configuracoes de motor |
| tenants | 1:N | ocr_metrics | Tenant possui muitas metricas |
| documents | 1:N | ocr_jobs | Documento pode ter multiplos jobs (reprocessamento) |
| ocr_jobs | 1:N | ocr_extracted_text | Job gera texto de multiplas paginas |
| users | 1:N | ocr_jobs | Usuario cria/atualiza jobs |
| users | 1:N | ocr_engine_configs | Usuario cria/atualiza configuracoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF020 - OCR Automatico na Ingestao
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: ocr_jobs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    engine VARCHAR(50) NOT NULL DEFAULT 'tesseract',
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    priority INTEGER NOT NULL DEFAULT 0,
    language VARCHAR(10) NOT NULL DEFAULT 'pt-BR',
    preprocessing_level VARCHAR(20) NOT NULL DEFAULT 'medium',
    total_pages INTEGER,
    processed_pages INTEGER NOT NULL DEFAULT 0,
    retry_count INTEGER NOT NULL DEFAULT 0,
    max_retries INTEGER NOT NULL DEFAULT 5,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_message TEXT,
    error_type VARCHAR(50),
    processing_time_ms INTEGER,
    average_confidence DECIMAL(5,2),
    config_snapshot JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_jobs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_jobs_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_ocr_jobs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_jobs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ocr_jobs_status
        CHECK (status IN ('PENDING','PROCESSING','COMPLETED','FAILED','RETRY')),
    CONSTRAINT chk_ocr_jobs_engine
        CHECK (engine IN ('tesseract','azure','google','aws')),
    CONSTRAINT chk_ocr_jobs_priority
        CHECK (priority >= 0),
    CONSTRAINT chk_ocr_jobs_retry
        CHECK (retry_count <= max_retries),
    CONSTRAINT chk_ocr_jobs_confidence
        CHECK (average_confidence IS NULL OR average_confidence BETWEEN 0 AND 100)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_tenant
    ON ocr_jobs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_document
    ON ocr_jobs(document_id);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_status
    ON ocr_jobs(status);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_priority
    ON ocr_jobs(priority, created_at);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_created
    ON ocr_jobs(created_at);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_engine
    ON ocr_jobs(engine);
CREATE INDEX IF NOT EXISTS idx_ocr_jobs_ativo
    ON ocr_jobs(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE ocr_jobs IS 'Jobs de processamento OCR para documentos';
COMMENT ON COLUMN ocr_jobs.id IS 'Identificador unico do job';
COMMENT ON COLUMN ocr_jobs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ocr_jobs.document_id IS 'Documento sendo processado';
COMMENT ON COLUMN ocr_jobs.engine IS 'Motor OCR utilizado (tesseract, azure, google, aws)';
COMMENT ON COLUMN ocr_jobs.status IS 'Status do job (PENDING, PROCESSING, COMPLETED, FAILED, RETRY)';
COMMENT ON COLUMN ocr_jobs.priority IS 'Prioridade do job (0=normal, 1=alta)';


-- ---------------------------------------------
-- Tabela: ocr_extracted_text
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_extracted_text (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    ocr_job_id UUID NOT NULL,
    document_id UUID NOT NULL,
    page_number INTEGER NOT NULL,
    text_content TEXT NOT NULL,
    text_content_tsv TSVECTOR,
    confidence DECIMAL(5,2),
    word_count INTEGER,
    low_confidence_words INTEGER,
    bounding_boxes JSONB,
    language_detected VARCHAR(10),
    has_handwriting BOOLEAN NOT NULL DEFAULT false,
    processing_time_ms INTEGER,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_text_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_text_job
        FOREIGN KEY (ocr_job_id) REFERENCES ocr_jobs(id),
    CONSTRAINT fk_ocr_text_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_ocr_text_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_text_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_ocr_text_page
        UNIQUE (ocr_job_id, page_number),

    -- Check Constraints
    CONSTRAINT chk_ocr_text_page
        CHECK (page_number > 0),
    CONSTRAINT chk_ocr_text_confidence
        CHECK (confidence IS NULL OR confidence BETWEEN 0 AND 100)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_text_tenant
    ON ocr_extracted_text(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_text_job
    ON ocr_extracted_text(ocr_job_id);
CREATE INDEX IF NOT EXISTS idx_ocr_text_document
    ON ocr_extracted_text(document_id);
CREATE INDEX IF NOT EXISTS idx_ocr_text_page
    ON ocr_extracted_text(document_id, page_number);
CREATE INDEX IF NOT EXISTS idx_ocr_text_tsv
    ON ocr_extracted_text USING GIN(text_content_tsv);
CREATE INDEX IF NOT EXISTS idx_ocr_text_confidence
    ON ocr_extracted_text(confidence);

-- Trigger para atualizar tsvector automaticamente
CREATE OR REPLACE FUNCTION update_ocr_text_tsv() RETURNS trigger AS $$
BEGIN
    NEW.text_content_tsv := to_tsvector('portuguese', COALESCE(NEW.text_content, ''));
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trig_update_ocr_text_tsv
    BEFORE INSERT OR UPDATE OF text_content ON ocr_extracted_text
    FOR EACH ROW
    EXECUTE FUNCTION update_ocr_text_tsv();

-- Comentarios
COMMENT ON TABLE ocr_extracted_text IS 'Texto extraido por OCR de cada pagina';
COMMENT ON COLUMN ocr_extracted_text.id IS 'Identificador unico';
COMMENT ON COLUMN ocr_extracted_text.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ocr_extracted_text.text_content IS 'Texto extraido da pagina';
COMMENT ON COLUMN ocr_extracted_text.text_content_tsv IS 'Vetor de busca full-text';
COMMENT ON COLUMN ocr_extracted_text.confidence IS 'Confianca do OCR (0-100)';


-- ---------------------------------------------
-- Tabela: ocr_engine_configs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_engine_configs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    engine_name VARCHAR(50) NOT NULL,
    document_type VARCHAR(100),
    is_default BOOLEAN NOT NULL DEFAULT false,
    enabled BOOLEAN NOT NULL DEFAULT true,
    api_endpoint VARCHAR(500),
    api_key_encrypted TEXT,
    language VARCHAR(10) NOT NULL DEFAULT 'pt-BR',
    preprocessing_level VARCHAR(20) NOT NULL DEFAULT 'medium',
    dpi_minimum INTEGER NOT NULL DEFAULT 150,
    timeout_seconds INTEGER NOT NULL DEFAULT 30,
    max_retries INTEGER NOT NULL DEFAULT 5,
    parallel_workers INTEGER NOT NULL DEFAULT 4,
    config_json JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_configs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_configs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_configs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_ocr_configs_engine_type
        UNIQUE (tenant_id, engine_name, document_type),

    -- Check Constraints
    CONSTRAINT chk_ocr_configs_engine
        CHECK (engine_name IN ('tesseract','azure','google','aws')),
    CONSTRAINT chk_ocr_configs_dpi
        CHECK (dpi_minimum >= 72),
    CONSTRAINT chk_ocr_configs_timeout
        CHECK (timeout_seconds > 0),
    CONSTRAINT chk_ocr_configs_workers
        CHECK (parallel_workers > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_configs_tenant
    ON ocr_engine_configs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_configs_engine
    ON ocr_engine_configs(engine_name);
CREATE INDEX IF NOT EXISTS idx_ocr_configs_default
    ON ocr_engine_configs(tenant_id, is_default);
CREATE INDEX IF NOT EXISTS idx_ocr_configs_type
    ON ocr_engine_configs(tenant_id, document_type);

-- Comentarios
COMMENT ON TABLE ocr_engine_configs IS 'Configuracoes dos motores de OCR';
COMMENT ON COLUMN ocr_engine_configs.id IS 'Identificador unico';
COMMENT ON COLUMN ocr_engine_configs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ocr_engine_configs.engine_name IS 'Nome do motor OCR';
COMMENT ON COLUMN ocr_engine_configs.is_default IS 'Se e a configuracao padrao';


-- ---------------------------------------------
-- Tabela: ocr_metrics
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_metrics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    metric_date DATE NOT NULL,
    metric_hour INTEGER,
    engine VARCHAR(50) NOT NULL,
    total_jobs INTEGER NOT NULL DEFAULT 0,
    completed_jobs INTEGER NOT NULL DEFAULT 0,
    failed_jobs INTEGER NOT NULL DEFAULT 0,
    total_pages INTEGER NOT NULL DEFAULT 0,
    average_processing_time_ms INTEGER,
    average_confidence DECIMAL(5,2),
    total_processing_time_ms BIGINT NOT NULL DEFAULT 0,
    peak_queue_size INTEGER,
    error_types JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_metrics_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),

    -- Unique Constraints
    CONSTRAINT uq_ocr_metrics_unique
        UNIQUE (tenant_id, metric_date, metric_hour, engine),

    -- Check Constraints
    CONSTRAINT chk_ocr_metrics_hour
        CHECK (metric_hour IS NULL OR metric_hour BETWEEN 0 AND 23),
    CONSTRAINT chk_ocr_metrics_jobs
        CHECK (completed_jobs + failed_jobs <= total_jobs)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_metrics_tenant
    ON ocr_metrics(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_metrics_date
    ON ocr_metrics(metric_date);
CREATE INDEX IF NOT EXISTS idx_ocr_metrics_engine
    ON ocr_metrics(engine);
CREATE INDEX IF NOT EXISTS idx_ocr_metrics_tenant_date
    ON ocr_metrics(tenant_id, metric_date, engine);

-- Comentarios
COMMENT ON TABLE ocr_metrics IS 'Metricas agregadas de processamento OCR';
COMMENT ON COLUMN ocr_metrics.id IS 'Identificador unico';
COMMENT ON COLUMN ocr_metrics.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ocr_metrics.metric_date IS 'Data da metrica';
COMMENT ON COLUMN ocr_metrics.metric_hour IS 'Hora da metrica (NULL = dia inteiro)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Configuracao padrao Tesseract para novos tenants
-- Nota: Este seed sera executado quando um novo tenant for criado
-- INSERT INTO ocr_engine_configs (tenant_id, engine_name, is_default, created_by)
-- VALUES
--     ('tenant-uuid', 'tesseract', true, 'system-user-uuid');
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **ocr_jobs.document_id**: Permite multiplos jobs por documento para suportar reprocessamento
- **ocr_extracted_text.document_id**: Desnormalizado para melhorar performance em buscas por documento
- **text_content_tsv**: TSVECTOR para busca full-text em portugues, atualizado automaticamente via trigger
- **config_snapshot**: JSONB armazena snapshot da configuracao usada para auditoria/reproducao
- **bounding_boxes**: JSONB permite armazenar coordenadas flexiveis de diferentes motores OCR
- **error_types**: JSONB em ocr_metrics permite agregar multiplos tipos de erro sem schema rigido

### Consideracoes de Performance

- Indices compostos em (tenant_id, status) e (priority, created_at) otimizam queries da fila
- Indice GIN em text_content_tsv permite busca full-text eficiente
- Particao futura recomendada para ocr_metrics por metric_date (mensal)
- Cache de configuracoes recomendado em aplicacao para evitar consultas repetidas

### Migracao e Integracao

- Requer tabelas pre-existentes: tenants, users, documents
- Trigger automatico mantem text_content_tsv sincronizado
- API key em ocr_engine_configs deve ser criptografada antes de armazenamento
- Metricas devem ser agregadas via job agendado (hourly/daily)

### Seguranca

- api_key_encrypted: NUNCA armazenar em texto plano, usar criptografia AES-256
- RLS (Row Level Security) recomendado para isolamento adicional por tenant
- Logs de auditoria via created_by/updated_by em todas as tabelas

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
