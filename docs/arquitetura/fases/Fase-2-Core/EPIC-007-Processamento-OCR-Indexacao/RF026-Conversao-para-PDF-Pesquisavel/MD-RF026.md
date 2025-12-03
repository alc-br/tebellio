# Modelo de Dados - RF026

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF026 - Conversao para PDF Pesquisavel
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────────┐
│    tenants      │       │  pdf_conversion_jobs     │
├─────────────────┤       ├──────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                  │
│ nome            │  │    │ tenant_id (FK)           │──┐
│ ...             │  └───>│ document_id (FK)         │  │
└─────────────────┘       │ status                   │  │
                          │ format_type              │  │
                          │ quality_settings         │  │
                          │ started_at               │  │
                          │ completed_at             │  │
                          │ error_message            │  │
                          └──────────────────────────┘  │
                                    │                   │
                                    │                   │
                          ┌─────────┴──────────────┐    │
                          │  document_versions     │    │
                          ├────────────────────────┤    │
                          │ id (PK)                │    │
                          │ tenant_id (FK)         │<───┘
                          │ document_id (FK)       │
                          │ version_number         │
                          │ version_type           │
                          │ file_path              │
                          │ file_size              │
                          │ format                 │
                          │ is_searchable          │
                          │ is_pdfa_compliant      │
                          │ generation_method      │
                          └────────────────────────┘
                                    │
                                    │
                          ┌─────────┴──────────────┐
                          │  pdf_metadata          │
                          ├────────────────────────┤
                          │ id (PK)                │
                          │ tenant_id (FK)         │
                          │ document_version_id    │
                          │ pdf_version            │
                          │ pdfa_conformance       │
                          │ page_count             │
                          │ has_text_layer         │
                          │ compression_type       │
                          │ dpi                    │
                          │ color_mode             │
                          │ fonts_embedded         │
                          │ xmp_metadata           │
                          └────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: pdf_conversion_jobs

**Descricao:** Armazena jobs de conversao de documentos para PDF pesquisavel, controlando o processamento em lote e individual.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents |
| batch_id | UUID | SIM | NULL | ID do lote (se conversao em lote) |
| status | VARCHAR(50) | NAO | 'pending' | Status: pending, in_progress, completed, failed, cancelled |
| format_type | VARCHAR(50) | NAO | 'searchable_pdf' | Tipo: searchable_pdf, pdf_a_1b, pdf_a_2u, pdf_a_3, simple_pdf |
| quality_settings | JSONB | SIM | NULL | Configuracoes de qualidade (DPI, compressao, cor) |
| priority | INTEGER | NAO | 5 | Prioridade (1-10, maior = mais urgente) |
| started_at | TIMESTAMP | SIM | NULL | Inicio do processamento |
| completed_at | TIMESTAMP | SIM | NULL | Fim do processamento |
| processing_time_ms | INTEGER | SIM | NULL | Tempo de processamento em milissegundos |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas |
| max_retries | INTEGER | NAO | 3 | Maximo de tentativas |
| scheduled_for | TIMESTAMP | SIM | NULL | Data/hora agendada (para jobs agendados) |
| result_version_id | UUID | SIM | NULL | FK para document_versions (resultado) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_pdf_jobs_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_pdf_jobs_document | document_id | BTREE | Busca por documento |
| idx_pdf_jobs_batch | batch_id | BTREE | Busca jobs de um lote |
| idx_pdf_jobs_status | status | BTREE | Filtro por status |
| idx_pdf_jobs_scheduled | scheduled_for | BTREE | Jobs agendados |
| idx_pdf_jobs_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_pdf_conversion_jobs | PRIMARY KEY | id | Chave primaria |
| fk_pdf_jobs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_pdf_jobs_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento fonte |
| fk_pdf_jobs_result | FOREIGN KEY | result_version_id REFERENCES document_versions(id) | Versao gerada |
| fk_pdf_jobs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_pdf_jobs_status | CHECK | status IN ('pending', 'in_progress', 'completed', 'failed', 'cancelled') | Status valido |
| chk_pdf_jobs_format | CHECK | format_type IN ('searchable_pdf', 'pdf_a_1b', 'pdf_a_2u', 'pdf_a_3', 'simple_pdf') | Formato valido |
| chk_pdf_jobs_priority | CHECK | priority BETWEEN 1 AND 10 | Prioridade valida |
| chk_pdf_jobs_retry | CHECK | retry_count <= max_retries | Limite de tentativas |

---

### 2.2 Tabela: document_versions

**Descricao:** Armazena diferentes versoes de um documento (original, PDF pesquisavel, PDF/A, etc).

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_id | UUID | NAO | - | FK para documents |
| version_number | INTEGER | NAO | 1 | Numero da versao |
| version_type | VARCHAR(50) | NAO | - | Tipo: original, searchable_pdf, pdf_a, watermarked, etc |
| file_path | VARCHAR(500) | NAO | - | Caminho do arquivo no storage |
| file_size | BIGINT | NAO | - | Tamanho do arquivo em bytes |
| file_hash | VARCHAR(64) | NAO | - | Hash SHA-256 do arquivo |
| format | VARCHAR(20) | NAO | - | Extensao: pdf, tiff, jpeg, png |
| mime_type | VARCHAR(100) | NAO | - | Tipo MIME do arquivo |
| is_searchable | BOOLEAN | NAO | false | Possui camada de texto pesquisavel |
| is_pdfa_compliant | BOOLEAN | NAO | false | Conforme com PDF/A |
| pdfa_level | VARCHAR(20) | SIM | NULL | Nivel PDF/A: pdf_a_1b, pdf_a_2u, etc |
| generation_method | VARCHAR(50) | NAO | - | Metodo: scanned, converted, generated |
| source_version_id | UUID | SIM | NULL | FK para version que originou esta |
| watermark_applied | BOOLEAN | NAO | false | Possui marca d'agua |
| is_current | BOOLEAN | NAO | true | Versao atual do tipo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_doc_versions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_doc_versions_document | document_id | BTREE | Versoes de um documento |
| idx_doc_versions_type | version_type | BTREE | Filtro por tipo |
| idx_doc_versions_current | is_current | BTREE | Versoes atuais |
| idx_doc_versions_searchable | is_searchable | BTREE | PDFs pesquisaveis |
| idx_doc_versions_pdfa | is_pdfa_compliant | BTREE | PDFs conformes |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_document_versions | PRIMARY KEY | id | Chave primaria |
| fk_doc_versions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_doc_versions_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento pai |
| fk_doc_versions_source | FOREIGN KEY | source_version_id REFERENCES document_versions(id) | Versao fonte |
| fk_doc_versions_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_doc_versions_number | UNIQUE | (tenant_id, document_id, version_number) | Numero unico por documento |
| chk_doc_versions_size | CHECK | file_size > 0 | Tamanho valido |
| chk_doc_versions_number | CHECK | version_number > 0 | Numero de versao positivo |

---

### 2.3 Tabela: pdf_metadata

**Descricao:** Metadados especificos de arquivos PDF, incluindo informacoes de conformidade PDF/A.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_version_id | UUID | NAO | - | FK para document_versions |
| pdf_version | VARCHAR(10) | NAO | - | Versao do PDF: 1.4, 1.5, 1.7, etc |
| pdfa_conformance | VARCHAR(20) | SIM | NULL | Conformidade: pdf_a_1b, pdf_a_2u, etc |
| page_count | INTEGER | NAO | - | Numero de paginas |
| has_text_layer | BOOLEAN | NAO | false | Possui camada de texto |
| text_coverage_percent | DECIMAL(5,2) | SIM | NULL | Porcentagem de cobertura do texto |
| compression_type | VARCHAR(20) | NAO | - | Tipo: jpeg, lzw, zip, none |
| dpi | INTEGER | NAO | 200 | Resolucao em DPI |
| color_mode | VARCHAR(20) | NAO | - | Modo: color, grayscale, monochrome |
| fonts_embedded | BOOLEAN | NAO | false | Todas as fontes embutidas |
| fonts_list | TEXT[] | SIM | NULL | Lista de fontes usadas |
| encryption_enabled | BOOLEAN | NAO | false | PDF criptografado |
| permissions | JSONB | SIM | NULL | Permissoes do PDF |
| xmp_metadata | JSONB | SIM | NULL | Metadados XMP completos |
| producer | VARCHAR(200) | SIM | NULL | Software que gerou o PDF |
| creator | VARCHAR(200) | SIM | NULL | Aplicacao original |
| validation_status | VARCHAR(50) | NAO | 'not_validated' | Status: not_validated, valid, invalid |
| validation_errors | TEXT[] | SIM | NULL | Erros de validacao |
| validation_date | TIMESTAMP | SIM | NULL | Data da validacao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_pdf_metadata_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_pdf_metadata_version | document_version_id | BTREE | Metadados de uma versao |
| idx_pdf_metadata_pdfa | pdfa_conformance | BTREE | Filtro por conformidade |
| idx_pdf_metadata_validation | validation_status | BTREE | Status de validacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_pdf_metadata | PRIMARY KEY | id | Chave primaria |
| fk_pdf_metadata_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_pdf_metadata_version | FOREIGN KEY | document_version_id REFERENCES document_versions(id) | Versao do documento |
| fk_pdf_metadata_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_pdf_metadata_version | UNIQUE | (tenant_id, document_version_id) | Metadados unicos por versao |
| chk_pdf_metadata_pages | CHECK | page_count > 0 | Numero de paginas valido |
| chk_pdf_metadata_dpi | CHECK | dpi >= 72 AND dpi <= 1200 | DPI valido |
| chk_pdf_metadata_coverage | CHECK | text_coverage_percent >= 0 AND text_coverage_percent <= 100 | Porcentagem valida |

---

### 2.4 Tabela: conversion_batch_jobs

**Descricao:** Controla conversoes em lote de multiplos documentos.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| batch_name | VARCHAR(200) | NAO | - | Nome do lote |
| batch_type | VARCHAR(50) | NAO | 'conversion' | Tipo do lote |
| status | VARCHAR(50) | NAO | 'pending' | Status: pending, running, completed, failed, cancelled, paused |
| format_type | VARCHAR(50) | NAO | - | Formato destino |
| quality_settings | JSONB | SIM | NULL | Configuracoes de qualidade |
| filter_criteria | JSONB | SIM | NULL | Criterios de selecao dos documentos |
| total_documents | INTEGER | NAO | 0 | Total de documentos no lote |
| processed_count | INTEGER | NAO | 0 | Documentos processados |
| success_count | INTEGER | NAO | 0 | Conversoes bem-sucedidas |
| failed_count | INTEGER | NAO | 0 | Conversoes falhadas |
| skipped_count | INTEGER | NAO | 0 | Documentos ignorados |
| progress_percent | DECIMAL(5,2) | NAO | 0 | Percentual de progresso |
| estimated_completion | TIMESTAMP | SIM | NULL | Previsao de termino |
| total_size_bytes | BIGINT | NAO | 0 | Tamanho total gerado |
| average_time_ms | INTEGER | SIM | NULL | Tempo medio por documento |
| started_at | TIMESTAMP | SIM | NULL | Inicio do processamento |
| completed_at | TIMESTAMP | SIM | NULL | Fim do processamento |
| scheduled_for | TIMESTAMP | SIM | NULL | Data/hora agendada |
| notify_on_completion | BOOLEAN | NAO | true | Notificar ao concluir |
| notification_sent | BOOLEAN | NAO | false | Notificacao enviada |
| error_summary | TEXT | SIM | NULL | Resumo de erros |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_batch_jobs_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_batch_jobs_status | status | BTREE | Filtro por status |
| idx_batch_jobs_scheduled | scheduled_for | BTREE | Jobs agendados |
| idx_batch_jobs_created | created_at | BTREE | Ordenacao por data |
| idx_batch_jobs_creator | created_by | BTREE | Jobs por usuario |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_conversion_batch_jobs | PRIMARY KEY | id | Chave primaria |
| fk_batch_jobs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_batch_jobs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_batch_jobs_status | CHECK | status IN ('pending', 'running', 'completed', 'failed', 'cancelled', 'paused') | Status valido |
| chk_batch_jobs_counts | CHECK | processed_count = success_count + failed_count + skipped_count | Contagens consistentes |
| chk_batch_jobs_progress | CHECK | progress_percent >= 0 AND progress_percent <= 100 | Progresso valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | pdf_conversion_jobs | Tenant possui muitos jobs de conversao |
| tenants | 1:N | document_versions | Tenant possui muitas versoes de documentos |
| tenants | 1:N | pdf_metadata | Tenant possui muitos metadados PDF |
| tenants | 1:N | conversion_batch_jobs | Tenant possui muitos lotes de conversao |
| documents | 1:N | pdf_conversion_jobs | Documento pode ter multiplos jobs |
| documents | 1:N | document_versions | Documento possui multiplas versoes |
| document_versions | 1:1 | pdf_metadata | Versao PDF possui metadados |
| document_versions | 1:N | document_versions | Versao pode originar outras versoes |
| conversion_batch_jobs | 1:N | pdf_conversion_jobs | Lote contem multiplos jobs |
| users | 1:N | pdf_conversion_jobs | Usuario cria jobs |
| users | 1:N | document_versions | Usuario cria versoes |
| users | 1:N | conversion_batch_jobs | Usuario cria lotes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF026 - Conversao para PDF Pesquisavel
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: conversion_batch_jobs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS conversion_batch_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    batch_name VARCHAR(200) NOT NULL,
    batch_type VARCHAR(50) NOT NULL DEFAULT 'conversion',
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    format_type VARCHAR(50) NOT NULL,
    quality_settings JSONB,
    filter_criteria JSONB,
    total_documents INTEGER NOT NULL DEFAULT 0,
    processed_count INTEGER NOT NULL DEFAULT 0,
    success_count INTEGER NOT NULL DEFAULT 0,
    failed_count INTEGER NOT NULL DEFAULT 0,
    skipped_count INTEGER NOT NULL DEFAULT 0,
    progress_percent DECIMAL(5,2) NOT NULL DEFAULT 0,
    estimated_completion TIMESTAMP,
    total_size_bytes BIGINT NOT NULL DEFAULT 0,
    average_time_ms INTEGER,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    scheduled_for TIMESTAMP,
    notify_on_completion BOOLEAN NOT NULL DEFAULT true,
    notification_sent BOOLEAN NOT NULL DEFAULT false,
    error_summary TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_batch_jobs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_batch_jobs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_batch_jobs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_batch_jobs_status
        CHECK (status IN ('pending', 'running', 'completed', 'failed', 'cancelled', 'paused')),
    CONSTRAINT chk_batch_jobs_counts
        CHECK (processed_count = success_count + failed_count + skipped_count),
    CONSTRAINT chk_batch_jobs_progress
        CHECK (progress_percent >= 0 AND progress_percent <= 100)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_batch_jobs_tenant
    ON conversion_batch_jobs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_batch_jobs_status
    ON conversion_batch_jobs(status);
CREATE INDEX IF NOT EXISTS idx_batch_jobs_scheduled
    ON conversion_batch_jobs(scheduled_for) WHERE scheduled_for IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_batch_jobs_created
    ON conversion_batch_jobs(created_at);
CREATE INDEX IF NOT EXISTS idx_batch_jobs_creator
    ON conversion_batch_jobs(created_by);

-- Comentarios
COMMENT ON TABLE conversion_batch_jobs IS 'Controla conversoes em lote de multiplos documentos';
COMMENT ON COLUMN conversion_batch_jobs.id IS 'Identificador unico do lote';
COMMENT ON COLUMN conversion_batch_jobs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN conversion_batch_jobs.batch_name IS 'Nome identificador do lote';
COMMENT ON COLUMN conversion_batch_jobs.format_type IS 'Formato de destino da conversao';
COMMENT ON COLUMN conversion_batch_jobs.progress_percent IS 'Percentual de conclusao do lote';


-- ---------------------------------------------
-- Tabela: pdf_conversion_jobs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS pdf_conversion_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    batch_id UUID,
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    format_type VARCHAR(50) NOT NULL DEFAULT 'searchable_pdf',
    quality_settings JSONB,
    priority INTEGER NOT NULL DEFAULT 5,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    processing_time_ms INTEGER,
    error_message TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    max_retries INTEGER NOT NULL DEFAULT 3,
    scheduled_for TIMESTAMP,
    result_version_id UUID,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_pdf_jobs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_pdf_jobs_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_pdf_jobs_batch
        FOREIGN KEY (batch_id) REFERENCES conversion_batch_jobs(id),
    CONSTRAINT fk_pdf_jobs_result
        FOREIGN KEY (result_version_id) REFERENCES document_versions(id),
    CONSTRAINT fk_pdf_jobs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_pdf_jobs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_pdf_jobs_status
        CHECK (status IN ('pending', 'in_progress', 'completed', 'failed', 'cancelled')),
    CONSTRAINT chk_pdf_jobs_format
        CHECK (format_type IN ('searchable_pdf', 'pdf_a_1b', 'pdf_a_2u', 'pdf_a_3', 'simple_pdf')),
    CONSTRAINT chk_pdf_jobs_priority
        CHECK (priority BETWEEN 1 AND 10),
    CONSTRAINT chk_pdf_jobs_retry
        CHECK (retry_count <= max_retries)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_tenant
    ON pdf_conversion_jobs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_document
    ON pdf_conversion_jobs(document_id);
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_batch
    ON pdf_conversion_jobs(batch_id) WHERE batch_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_status
    ON pdf_conversion_jobs(status);
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_scheduled
    ON pdf_conversion_jobs(scheduled_for) WHERE scheduled_for IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_pdf_jobs_created
    ON pdf_conversion_jobs(created_at);

-- Comentarios
COMMENT ON TABLE pdf_conversion_jobs IS 'Jobs de conversao de documentos para PDF pesquisavel';
COMMENT ON COLUMN pdf_conversion_jobs.id IS 'Identificador unico do job';
COMMENT ON COLUMN pdf_conversion_jobs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN pdf_conversion_jobs.document_id IS 'Documento a ser convertido';
COMMENT ON COLUMN pdf_conversion_jobs.batch_id IS 'Lote ao qual pertence (se aplicavel)';
COMMENT ON COLUMN pdf_conversion_jobs.format_type IS 'Tipo de formato PDF a gerar';


-- ---------------------------------------------
-- Tabela: document_versions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS document_versions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    version_number INTEGER NOT NULL DEFAULT 1,
    version_type VARCHAR(50) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    file_size BIGINT NOT NULL,
    file_hash VARCHAR(64) NOT NULL,
    format VARCHAR(20) NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    is_searchable BOOLEAN NOT NULL DEFAULT false,
    is_pdfa_compliant BOOLEAN NOT NULL DEFAULT false,
    pdfa_level VARCHAR(20),
    generation_method VARCHAR(50) NOT NULL,
    source_version_id UUID,
    watermark_applied BOOLEAN NOT NULL DEFAULT false,
    is_current BOOLEAN NOT NULL DEFAULT true,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_doc_versions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_doc_versions_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_doc_versions_source
        FOREIGN KEY (source_version_id) REFERENCES document_versions(id),
    CONSTRAINT fk_doc_versions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_doc_versions_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_doc_versions_number
        UNIQUE (tenant_id, document_id, version_number),

    -- Check Constraints
    CONSTRAINT chk_doc_versions_size
        CHECK (file_size > 0),
    CONSTRAINT chk_doc_versions_number
        CHECK (version_number > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_doc_versions_tenant
    ON document_versions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_doc_versions_document
    ON document_versions(document_id);
CREATE INDEX IF NOT EXISTS idx_doc_versions_type
    ON document_versions(version_type);
CREATE INDEX IF NOT EXISTS idx_doc_versions_current
    ON document_versions(is_current) WHERE is_current = true;
CREATE INDEX IF NOT EXISTS idx_doc_versions_searchable
    ON document_versions(is_searchable) WHERE is_searchable = true;
CREATE INDEX IF NOT EXISTS idx_doc_versions_pdfa
    ON document_versions(is_pdfa_compliant) WHERE is_pdfa_compliant = true;

-- Comentarios
COMMENT ON TABLE document_versions IS 'Versoes de documentos (original, PDF pesquisavel, PDF/A, etc)';
COMMENT ON COLUMN document_versions.id IS 'Identificador unico da versao';
COMMENT ON COLUMN document_versions.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN document_versions.document_id IS 'Documento pai';
COMMENT ON COLUMN document_versions.version_type IS 'Tipo da versao: original, searchable_pdf, pdf_a, watermarked';
COMMENT ON COLUMN document_versions.is_searchable IS 'Possui camada de texto pesquisavel';
COMMENT ON COLUMN document_versions.is_pdfa_compliant IS 'Conforme com padrao PDF/A';


-- ---------------------------------------------
-- Tabela: pdf_metadata
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS pdf_metadata (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_version_id UUID NOT NULL,
    pdf_version VARCHAR(10) NOT NULL,
    pdfa_conformance VARCHAR(20),
    page_count INTEGER NOT NULL,
    has_text_layer BOOLEAN NOT NULL DEFAULT false,
    text_coverage_percent DECIMAL(5,2),
    compression_type VARCHAR(20) NOT NULL,
    dpi INTEGER NOT NULL DEFAULT 200,
    color_mode VARCHAR(20) NOT NULL,
    fonts_embedded BOOLEAN NOT NULL DEFAULT false,
    fonts_list TEXT[],
    encryption_enabled BOOLEAN NOT NULL DEFAULT false,
    permissions JSONB,
    xmp_metadata JSONB,
    producer VARCHAR(200),
    creator VARCHAR(200),
    validation_status VARCHAR(50) NOT NULL DEFAULT 'not_validated',
    validation_errors TEXT[],
    validation_date TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_pdf_metadata_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_pdf_metadata_version
        FOREIGN KEY (document_version_id) REFERENCES document_versions(id),
    CONSTRAINT fk_pdf_metadata_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_pdf_metadata_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_pdf_metadata_version
        UNIQUE (tenant_id, document_version_id),

    -- Check Constraints
    CONSTRAINT chk_pdf_metadata_pages
        CHECK (page_count > 0),
    CONSTRAINT chk_pdf_metadata_dpi
        CHECK (dpi >= 72 AND dpi <= 1200),
    CONSTRAINT chk_pdf_metadata_coverage
        CHECK (text_coverage_percent IS NULL OR (text_coverage_percent >= 0 AND text_coverage_percent <= 100))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_pdf_metadata_tenant
    ON pdf_metadata(tenant_id);
CREATE INDEX IF NOT EXISTS idx_pdf_metadata_version
    ON pdf_metadata(document_version_id);
CREATE INDEX IF NOT EXISTS idx_pdf_metadata_pdfa
    ON pdf_metadata(pdfa_conformance) WHERE pdfa_conformance IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_pdf_metadata_validation
    ON pdf_metadata(validation_status);

-- Comentarios
COMMENT ON TABLE pdf_metadata IS 'Metadados especificos de arquivos PDF';
COMMENT ON COLUMN pdf_metadata.id IS 'Identificador unico';
COMMENT ON COLUMN pdf_metadata.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN pdf_metadata.document_version_id IS 'Versao do documento PDF';
COMMENT ON COLUMN pdf_metadata.pdfa_conformance IS 'Nivel de conformidade PDF/A';
COMMENT ON COLUMN pdf_metadata.xmp_metadata IS 'Metadados XMP completos em JSON';
COMMENT ON COLUMN pdf_metadata.validation_status IS 'Status de validacao: not_validated, valid, invalid';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para este modulo
-- As tabelas serao populadas durante a operacao do sistema
```

---

## 6. Observacoes

- **Multi-tenancy:** Todas as tabelas incluem tenant_id para garantir isolamento de dados entre cartorios
- **Versionamento:** document_versions permite manter multiplas versoes de um documento (original, PDF pesquisavel, PDF/A, etc)
- **Rastreabilidade:** source_version_id permite rastrear a origem de cada versao gerada
- **Performance:** Indices criados para queries frequentes (status, tipo, tenant, data)
- **Integridade:** Constraints garantem dados consistentes (status validos, contadores corretos, etc)
- **Auditoria:** Campos created_by/updated_by/created_at/updated_at em todas as tabelas
- **Jobs em Lote:** conversion_batch_jobs e pdf_conversion_jobs permitem processamento individual ou em massa
- **Metadados PDF:** pdf_metadata armazena informacoes tecnicas detalhadas para validacao e conformidade
- **Flexibilidade:** JSONB usado para quality_settings, xmp_metadata e permissions permite configuracoes customizadas
- **Monitoramento:** Campos de progresso, tempo e contadores permitem tracking em tempo real
- **Agendamento:** Campo scheduled_for permite jobs programados para execucao futura
- **Retry Logic:** retry_count e max_retries implementam politica de reprocessamento automatico

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
