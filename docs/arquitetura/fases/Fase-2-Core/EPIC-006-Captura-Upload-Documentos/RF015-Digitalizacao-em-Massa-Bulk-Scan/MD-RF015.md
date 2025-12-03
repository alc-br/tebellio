# Modelo de Dados - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐       ┌──────────────────────┐
│    tenants      │       │  bulk_scan_batches   │       │ bulk_scan_pages      │
├─────────────────┤       ├──────────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)       │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ livro_id (FK)        │  │    │ batch_id (FK)        │<─┘
└─────────────────┘       │ status               │  │    │ page_number          │
                          │ total_pages          │  │    │ status               │
                          │ processed_pages      │  │    │ original_order       │
                          │ file_name            │  │    │ file_path            │
                          │ file_size            │  │    │ thumbnail_path       │
                          │ upload_config        │  │    │ corrections_applied  │
                          │ started_at           │  │    │ hash                 │
                          │ completed_at         │  │    └──────────────────────┘
                          │ error_message        │  │
                          │ ...                  │  │
                          └──────────────────────┘  │
                                                    │
                          ┌──────────────────────┐  │
                          │ bulk_scan_jobs       │  │
                          ├──────────────────────┤  │
                          │ id (PK)              │  │
                          │ tenant_id (FK)       │<─┘
                          │ batch_id (FK)        │
                          │ job_type             │
                          │ status               │
                          │ progress             │
                          │ total_steps          │
                          │ current_step         │
                          │ estimated_time       │
                          │ error_details        │
                          │ ...                  │
                          └──────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: bulk_scan_batches

**Descricao:** Armazena informacoes sobre lotes de digitalizacao em massa. Cada lote representa um upload de PDF completo que sera processado e dividido em paginas individuais.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| livro_id | UUID | NAO | - | FK para livros (destino das paginas) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status do lote: PENDING, PROCESSING, SPLITTING, REVIEWING, COMPLETED, FAILED |
| total_pages | INTEGER | NAO | 0 | Total de paginas detectadas no PDF |
| processed_pages | INTEGER | NAO | 0 | Paginas ja processadas |
| file_name | VARCHAR(500) | NAO | - | Nome original do arquivo PDF |
| file_size | BIGINT | NAO | - | Tamanho do arquivo em bytes |
| file_path | TEXT | NAO | - | Caminho do arquivo original no storage |
| upload_config | JSONB | NAO | '{}' | Configuracoes do upload (modo paginacao, OCR, etc) |
| page_start_number | INTEGER | SIM | NULL | Numero da primeira pagina a ser atribuida |
| mode_pagination | VARCHAR(10) | NAO | 'SIMPLEX' | Modo de paginacao: SIMPLEX ou DUPLEX |
| auto_rotate | BOOLEAN | NAO | false | Se deve aplicar rotacao automatica |
| remove_blank_pages | BOOLEAN | NAO | false | Se deve remover paginas em branco |
| ocr_quality | VARCHAR(10) | NAO | 'NORMAL' | Qualidade OCR: NORMAL, ALTA, ULTRA |
| started_at | TIMESTAMP | SIM | NULL | Data/hora de inicio do processamento |
| completed_at | TIMESTAMP | SIM | NULL | Data/hora de conclusao |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_bulk_batches_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_bulk_batches_livro | livro_id | BTREE | Performance em busca por livro |
| idx_bulk_batches_status | status | BTREE | Performance em busca por status |
| idx_bulk_batches_created | created_at | BTREE | Performance em ordenacao |
| idx_bulk_batches_created_by | created_by | BTREE | Performance em busca por usuario |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_bulk_batches | PRIMARY KEY | id | Chave primaria |
| fk_bulk_batches_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_bulk_batches_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Livro destino |
| fk_bulk_batches_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_bulk_batches_status | CHECK | status IN ('PENDING', 'PROCESSING', 'SPLITTING', 'REVIEWING', 'COMPLETED', 'FAILED') | Status valido |
| chk_bulk_batches_pages | CHECK | total_pages >= 0 AND processed_pages >= 0 AND processed_pages <= total_pages | Paginas validas |
| chk_bulk_batches_file_size | CHECK | file_size > 0 AND file_size <= 524288000 | Tamanho entre 0 e 500MB |
| chk_bulk_batches_pagination | CHECK | mode_pagination IN ('SIMPLEX', 'DUPLEX') | Modo valido |
| chk_bulk_batches_ocr | CHECK | ocr_quality IN ('NORMAL', 'ALTA', 'ULTRA') | Qualidade OCR valida |

---

### 2.2 Tabela: bulk_scan_pages

**Descricao:** Armazena informacoes sobre cada pagina individual extraida de um lote de digitalizacao. Permite revisao e manipulacao antes da confirmacao final.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| batch_id | UUID | NAO | - | FK para bulk_scan_batches |
| page_number | INTEGER | SIM | NULL | Numero da pagina final atribuida |
| original_order | INTEGER | NAO | - | Ordem original no PDF (1, 2, 3...) |
| current_order | INTEGER | NAO | - | Ordem atual apos reordenacoes |
| status | VARCHAR(20) | NAO | 'PENDING' | Status: PENDING, EXTRACTED, REVIEWED, CONFIRMED, FAILED |
| file_path | TEXT | NAO | - | Caminho do arquivo da pagina |
| thumbnail_path | TEXT | SIM | NULL | Caminho do thumbnail |
| file_format | VARCHAR(10) | NAO | 'PNG' | Formato do arquivo: PNG, TIFF, JPEG |
| file_size | INTEGER | NAO | - | Tamanho do arquivo em bytes |
| width | INTEGER | SIM | NULL | Largura da imagem em pixels |
| height | INTEGER | SIM | NULL | Altura da imagem em pixels |
| rotation | INTEGER | NAO | 0 | Rotacao aplicada (0, 90, 180, 270) |
| corrections_applied | JSONB | NAO | '{}' | Correcoes aplicadas (deskew, crop, etc) |
| hash | VARCHAR(64) | SIM | NULL | Hash SHA256 da pagina |
| is_blank | BOOLEAN | NAO | false | Se foi detectada como pagina em branco |
| is_excluded | BOOLEAN | NAO | false | Se foi excluida pelo usuario |
| side | VARCHAR(10) | SIM | NULL | Lado da folha: FRONT ou BACK (para duplex) |
| sheet_number | INTEGER | SIM | NULL | Numero da folha fisica (para duplex) |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_bulk_pages_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_bulk_pages_batch | batch_id | BTREE | Performance em joins com batch |
| idx_bulk_pages_status | status | BTREE | Performance em busca por status |
| idx_bulk_pages_order | (batch_id, current_order) | BTREE | Performance em ordenacao |
| idx_bulk_pages_page_number | page_number | BTREE | Performance em busca por numero |
| idx_bulk_pages_hash | hash | BTREE | Performance em deduplicacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_bulk_pages | PRIMARY KEY | id | Chave primaria |
| fk_bulk_pages_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_bulk_pages_batch | FOREIGN KEY | batch_id REFERENCES bulk_scan_batches(id) ON DELETE CASCADE | Relacionamento com lote |
| fk_bulk_pages_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_bulk_pages_batch_original | UNIQUE | (batch_id, original_order) | Ordem original unica por lote |
| chk_bulk_pages_status | CHECK | status IN ('PENDING', 'EXTRACTED', 'REVIEWED', 'CONFIRMED', 'FAILED') | Status valido |
| chk_bulk_pages_rotation | CHECK | rotation IN (0, 90, 180, 270) | Rotacao valida |
| chk_bulk_pages_format | CHECK | file_format IN ('PNG', 'TIFF', 'JPEG') | Formato valido |
| chk_bulk_pages_side | CHECK | side IS NULL OR side IN ('FRONT', 'BACK') | Lado valido |
| chk_bulk_pages_order | CHECK | original_order > 0 AND current_order > 0 | Ordem valida |

---

### 2.3 Tabela: bulk_scan_jobs

**Descricao:** Armazena informacoes sobre jobs de processamento em background para digitalizacao em massa. Permite monitoramento de progresso e notificacoes.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| batch_id | UUID | NAO | - | FK para bulk_scan_batches |
| job_type | VARCHAR(20) | NAO | - | Tipo: UPLOAD, SPLIT, OCR, NUMBERING |
| status | VARCHAR(20) | NAO | 'QUEUED' | Status: QUEUED, PROCESSING, COMPLETED, FAILED, CANCELLED |
| progress | INTEGER | NAO | 0 | Progresso em percentual (0-100) |
| total_steps | INTEGER | NAO | 0 | Total de passos do job |
| current_step | INTEGER | NAO | 0 | Passo atual |
| current_step_description | VARCHAR(200) | SIM | NULL | Descricao do passo atual |
| estimated_time_seconds | INTEGER | SIM | NULL | Tempo estimado em segundos |
| started_at | TIMESTAMP | SIM | NULL | Data/hora de inicio |
| completed_at | TIMESTAMP | SIM | NULL | Data/hora de conclusao |
| error_details | JSONB | SIM | NULL | Detalhes de erro em formato JSON |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas |
| max_retries | INTEGER | NAO | 3 | Maximo de tentativas |
| notification_sent | BOOLEAN | NAO | false | Se notificacao foi enviada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_bulk_jobs_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_bulk_jobs_batch | batch_id | BTREE | Performance em busca por lote |
| idx_bulk_jobs_status | status | BTREE | Performance em busca por status |
| idx_bulk_jobs_type | job_type | BTREE | Performance em busca por tipo |
| idx_bulk_jobs_created | created_at | BTREE | Performance em ordenacao |
| idx_bulk_jobs_notification | notification_sent | BTREE | Performance em notificacoes pendentes |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_bulk_jobs | PRIMARY KEY | id | Chave primaria |
| fk_bulk_jobs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_bulk_jobs_batch | FOREIGN KEY | batch_id REFERENCES bulk_scan_batches(id) ON DELETE CASCADE | Relacionamento com lote |
| fk_bulk_jobs_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_bulk_jobs_type | CHECK | job_type IN ('UPLOAD', 'SPLIT', 'OCR', 'NUMBERING') | Tipo valido |
| chk_bulk_jobs_status | CHECK | status IN ('QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED', 'CANCELLED') | Status valido |
| chk_bulk_jobs_progress | CHECK | progress >= 0 AND progress <= 100 | Progresso valido |
| chk_bulk_jobs_steps | CHECK | total_steps >= 0 AND current_step >= 0 AND current_step <= total_steps | Passos validos |
| chk_bulk_jobs_retry | CHECK | retry_count >= 0 AND retry_count <= max_retries | Tentativas validas |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | bulk_scan_batches | Tenant possui muitos lotes de digitalizacao |
| tenants | 1:N | bulk_scan_pages | Tenant possui muitas paginas |
| tenants | 1:N | bulk_scan_jobs | Tenant possui muitos jobs |
| livros | 1:N | bulk_scan_batches | Livro pode receber varios lotes |
| bulk_scan_batches | 1:N | bulk_scan_pages | Lote possui muitas paginas |
| bulk_scan_batches | 1:N | bulk_scan_jobs | Lote possui muitos jobs de processamento |
| users | 1:N | bulk_scan_batches | Usuario cria/atualiza lotes |
| users | 1:N | bulk_scan_pages | Usuario cria/atualiza paginas |
| users | 1:N | bulk_scan_jobs | Usuario cria/atualiza jobs |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF015 - Digitalizacao em Massa (Bulk Scan)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: bulk_scan_batches
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS bulk_scan_batches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    total_pages INTEGER NOT NULL DEFAULT 0,
    processed_pages INTEGER NOT NULL DEFAULT 0,
    file_name VARCHAR(500) NOT NULL,
    file_size BIGINT NOT NULL,
    file_path TEXT NOT NULL,
    upload_config JSONB NOT NULL DEFAULT '{}',
    page_start_number INTEGER,
    mode_pagination VARCHAR(10) NOT NULL DEFAULT 'SIMPLEX',
    auto_rotate BOOLEAN NOT NULL DEFAULT false,
    remove_blank_pages BOOLEAN NOT NULL DEFAULT false,
    ocr_quality VARCHAR(10) NOT NULL DEFAULT 'NORMAL',
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_message TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_bulk_batches_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_bulk_batches_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_bulk_batches_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_bulk_batches_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_bulk_batches_status
        CHECK (status IN ('PENDING', 'PROCESSING', 'SPLITTING', 'REVIEWING', 'COMPLETED', 'FAILED')),
    CONSTRAINT chk_bulk_batches_pages
        CHECK (total_pages >= 0 AND processed_pages >= 0 AND processed_pages <= total_pages),
    CONSTRAINT chk_bulk_batches_file_size
        CHECK (file_size > 0 AND file_size <= 524288000),
    CONSTRAINT chk_bulk_batches_pagination
        CHECK (mode_pagination IN ('SIMPLEX', 'DUPLEX')),
    CONSTRAINT chk_bulk_batches_ocr
        CHECK (ocr_quality IN ('NORMAL', 'ALTA', 'ULTRA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_bulk_batches_tenant
    ON bulk_scan_batches(tenant_id);
CREATE INDEX IF NOT EXISTS idx_bulk_batches_livro
    ON bulk_scan_batches(livro_id);
CREATE INDEX IF NOT EXISTS idx_bulk_batches_status
    ON bulk_scan_batches(status);
CREATE INDEX IF NOT EXISTS idx_bulk_batches_created
    ON bulk_scan_batches(created_at);
CREATE INDEX IF NOT EXISTS idx_bulk_batches_created_by
    ON bulk_scan_batches(created_by);
CREATE INDEX IF NOT EXISTS idx_bulk_batches_ativo
    ON bulk_scan_batches(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE bulk_scan_batches IS 'Lotes de digitalizacao em massa - PDF completo a ser processado';
COMMENT ON COLUMN bulk_scan_batches.id IS 'Identificador unico do lote';
COMMENT ON COLUMN bulk_scan_batches.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN bulk_scan_batches.livro_id IS 'Livro destino das paginas';
COMMENT ON COLUMN bulk_scan_batches.status IS 'Status do lote: PENDING, PROCESSING, SPLITTING, REVIEWING, COMPLETED, FAILED';
COMMENT ON COLUMN bulk_scan_batches.total_pages IS 'Total de paginas detectadas no PDF';
COMMENT ON COLUMN bulk_scan_batches.processed_pages IS 'Paginas ja processadas';
COMMENT ON COLUMN bulk_scan_batches.file_name IS 'Nome original do arquivo PDF';
COMMENT ON COLUMN bulk_scan_batches.file_size IS 'Tamanho do arquivo em bytes (max 500MB)';
COMMENT ON COLUMN bulk_scan_batches.upload_config IS 'Configuracoes do upload em formato JSON';
COMMENT ON COLUMN bulk_scan_batches.mode_pagination IS 'Modo de paginacao: SIMPLEX ou DUPLEX';


-- ---------------------------------------------
-- Tabela: bulk_scan_pages
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS bulk_scan_pages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    batch_id UUID NOT NULL,
    page_number INTEGER,
    original_order INTEGER NOT NULL,
    current_order INTEGER NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    file_path TEXT NOT NULL,
    thumbnail_path TEXT,
    file_format VARCHAR(10) NOT NULL DEFAULT 'PNG',
    file_size INTEGER NOT NULL,
    width INTEGER,
    height INTEGER,
    rotation INTEGER NOT NULL DEFAULT 0,
    corrections_applied JSONB NOT NULL DEFAULT '{}',
    hash VARCHAR(64),
    is_blank BOOLEAN NOT NULL DEFAULT false,
    is_excluded BOOLEAN NOT NULL DEFAULT false,
    side VARCHAR(10),
    sheet_number INTEGER,
    error_message TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_bulk_pages_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_bulk_pages_batch
        FOREIGN KEY (batch_id) REFERENCES bulk_scan_batches(id) ON DELETE CASCADE,
    CONSTRAINT fk_bulk_pages_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_bulk_pages_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_bulk_pages_batch_original
        UNIQUE (batch_id, original_order),

    -- Check Constraints
    CONSTRAINT chk_bulk_pages_status
        CHECK (status IN ('PENDING', 'EXTRACTED', 'REVIEWED', 'CONFIRMED', 'FAILED')),
    CONSTRAINT chk_bulk_pages_rotation
        CHECK (rotation IN (0, 90, 180, 270)),
    CONSTRAINT chk_bulk_pages_format
        CHECK (file_format IN ('PNG', 'TIFF', 'JPEG')),
    CONSTRAINT chk_bulk_pages_side
        CHECK (side IS NULL OR side IN ('FRONT', 'BACK')),
    CONSTRAINT chk_bulk_pages_order
        CHECK (original_order > 0 AND current_order > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_bulk_pages_tenant
    ON bulk_scan_pages(tenant_id);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_batch
    ON bulk_scan_pages(batch_id);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_status
    ON bulk_scan_pages(status);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_order
    ON bulk_scan_pages(batch_id, current_order);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_page_number
    ON bulk_scan_pages(page_number);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_hash
    ON bulk_scan_pages(hash);
CREATE INDEX IF NOT EXISTS idx_bulk_pages_ativo
    ON bulk_scan_pages(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE bulk_scan_pages IS 'Paginas individuais extraidas de lotes de digitalizacao';
COMMENT ON COLUMN bulk_scan_pages.id IS 'Identificador unico da pagina';
COMMENT ON COLUMN bulk_scan_pages.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN bulk_scan_pages.batch_id IS 'Lote ao qual a pagina pertence';
COMMENT ON COLUMN bulk_scan_pages.page_number IS 'Numero da pagina final atribuida';
COMMENT ON COLUMN bulk_scan_pages.original_order IS 'Ordem original no PDF';
COMMENT ON COLUMN bulk_scan_pages.current_order IS 'Ordem atual apos reordenacoes';
COMMENT ON COLUMN bulk_scan_pages.status IS 'Status: PENDING, EXTRACTED, REVIEWED, CONFIRMED, FAILED';
COMMENT ON COLUMN bulk_scan_pages.hash IS 'Hash SHA256 para deduplicacao';
COMMENT ON COLUMN bulk_scan_pages.side IS 'Lado da folha: FRONT ou BACK (para duplex)';


-- ---------------------------------------------
-- Tabela: bulk_scan_jobs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS bulk_scan_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    batch_id UUID NOT NULL,
    job_type VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'QUEUED',
    progress INTEGER NOT NULL DEFAULT 0,
    total_steps INTEGER NOT NULL DEFAULT 0,
    current_step INTEGER NOT NULL DEFAULT 0,
    current_step_description VARCHAR(200),
    estimated_time_seconds INTEGER,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_details JSONB,
    retry_count INTEGER NOT NULL DEFAULT 0,
    max_retries INTEGER NOT NULL DEFAULT 3,
    notification_sent BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_bulk_jobs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_bulk_jobs_batch
        FOREIGN KEY (batch_id) REFERENCES bulk_scan_batches(id) ON DELETE CASCADE,
    CONSTRAINT fk_bulk_jobs_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_bulk_jobs_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_bulk_jobs_type
        CHECK (job_type IN ('UPLOAD', 'SPLIT', 'OCR', 'NUMBERING')),
    CONSTRAINT chk_bulk_jobs_status
        CHECK (status IN ('QUEUED', 'PROCESSING', 'COMPLETED', 'FAILED', 'CANCELLED')),
    CONSTRAINT chk_bulk_jobs_progress
        CHECK (progress >= 0 AND progress <= 100),
    CONSTRAINT chk_bulk_jobs_steps
        CHECK (total_steps >= 0 AND current_step >= 0 AND current_step <= total_steps),
    CONSTRAINT chk_bulk_jobs_retry
        CHECK (retry_count >= 0 AND retry_count <= max_retries)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_tenant
    ON bulk_scan_jobs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_batch
    ON bulk_scan_jobs(batch_id);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_status
    ON bulk_scan_jobs(status);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_type
    ON bulk_scan_jobs(job_type);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_created
    ON bulk_scan_jobs(created_at);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_notification
    ON bulk_scan_jobs(notification_sent);
CREATE INDEX IF NOT EXISTS idx_bulk_jobs_ativo
    ON bulk_scan_jobs(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE bulk_scan_jobs IS 'Jobs de processamento em background para digitalizacao em massa';
COMMENT ON COLUMN bulk_scan_jobs.id IS 'Identificador unico do job';
COMMENT ON COLUMN bulk_scan_jobs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN bulk_scan_jobs.batch_id IS 'Lote sendo processado';
COMMENT ON COLUMN bulk_scan_jobs.job_type IS 'Tipo: UPLOAD, SPLIT, OCR, NUMBERING';
COMMENT ON COLUMN bulk_scan_jobs.status IS 'Status: QUEUED, PROCESSING, COMPLETED, FAILED, CANCELLED';
COMMENT ON COLUMN bulk_scan_jobs.progress IS 'Progresso em percentual (0-100)';
COMMENT ON COLUMN bulk_scan_jobs.notification_sent IS 'Se notificacao foi enviada ao usuario';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais para tabelas de bulk scan
-- Dados sao criados dinamicamente durante o upload
```

---

## 6. Observacoes

- **Multi-tenancy:** Todas as tabelas possuem tenant_id para isolamento de dados
- **Cascade Delete:** Paginas e jobs sao deletados automaticamente quando um lote e excluido
- **JSONB:** Campos upload_config, corrections_applied e error_details usam JSONB para flexibilidade
- **Hash SHA256:** Utilizado para deduplicacao de paginas e deteccao de duplicatas
- **Status Granular:** Cada entidade possui status especifico para controle detalhado do fluxo
- **Modo Duplex:** Campos side e sheet_number permitem rastreamento de frente/verso
- **Limite de Tamanho:** Check constraint garante que arquivo nao exceda 500MB (524288000 bytes)
- **Maximo de Paginas:** Limite de 2000 paginas deve ser validado na aplicacao
- **Timeout:** Timeout de 30 minutos deve ser implementado na aplicacao
- **Performance:** Indices otimizados para queries de busca por status, tenant e ordenacao
- **Auditoria:** Todos os registros possuem campos created_by e updated_by para rastreabilidade
- **Background Jobs:** Tabela bulk_scan_jobs permite processamento assincrono e monitoramento
- **Notificacoes:** Campo notification_sent permite controle de notificacoes enviadas
- **Retry Logic:** Campos retry_count e max_retries permitem tentativas de reprocessamento

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
