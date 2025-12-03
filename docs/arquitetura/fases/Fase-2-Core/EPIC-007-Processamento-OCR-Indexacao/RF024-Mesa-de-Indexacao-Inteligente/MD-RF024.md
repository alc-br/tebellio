# Modelo de Dados - RF024

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF024 - Mesa de Indexacao Inteligente
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐
│    tenants      │       │  indexing_queues     │
├─────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ document_id (FK)     │  │
└─────────────────┘       │ assigned_to (FK)     │  │
                          │ status               │  │
                          │ priority             │  │
                          │ ...                  │  │
                          └──────────────────────┘  │
                                    │               │
                                    │               │
                          ┌─────────┴───────────┐   │
                          │ indexing_metadata   │   │
                          ├─────────────────────┤   │
                          │ id (PK)             │   │
                          │ tenant_id (FK)      │<──┘
                          │ queue_id (FK)       │
                          │ field_name          │
                          │ field_value         │
                          │ confidence_score    │
                          │ ...                 │
                          └─────────────────────┘
                                    │
                          ┌─────────┴───────────┐
                          │ indexing_reviews    │
                          ├─────────────────────┤
                          │ id (PK)             │
                          │ tenant_id (FK)      │
                          │ queue_id (FK)       │
                          │ reviewer_id (FK)    │
                          │ status              │
                          │ ...                 │
                          └─────────────────────┘

┌─────────────────────────┐       ┌──────────────────────────┐
│ indexing_assignments    │       │ indexing_productivity    │
├─────────────────────────┤       ├──────────────────────────┤
│ id (PK)                 │       │ id (PK)                  │
│ tenant_id (FK)          │       │ tenant_id (FK)           │
│ indexer_id (FK)         │       │ indexer_id (FK)          │
│ document_type           │       │ date                     │
│ specialties             │       │ documents_indexed        │
│ max_queue_size          │       │ avg_time_per_doc         │
│ ...                     │       │ approval_rate            │
└─────────────────────────┘       │ ...                      │
                                  └──────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: indexing_queues

**Descricao:** Fila de documentos para indexacao, gerenciando distribuicao e status de processamento

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents |
| assigned_to | UUID | SIM | NULL | FK para users (indexador atribuido) |
| status | VARCHAR(20) | NAO | 'PENDING' | Status: PENDING, IN_PROGRESS, COMPLETED, REJECTED |
| priority | VARCHAR(20) | NAO | 'NORMAL' | Prioridade: URGENT, HIGH, NORMAL, LOW |
| document_type | VARCHAR(50) | SIM | NULL | Tipo do documento (NASCIMENTO, CASAMENTO, OBITO, etc) |
| ocr_data | JSONB | SIM | NULL | Dados extraidos por OCR/IA |
| assigned_at | TIMESTAMP | SIM | NULL | Data de atribuicao ao indexador |
| started_at | TIMESTAMP | SIM | NULL | Momento que iniciou indexacao |
| completed_at | TIMESTAMP | SIM | NULL | Momento que finalizou indexacao |
| time_spent_seconds | INTEGER | SIM | NULL | Tempo gasto na indexacao (segundos) |
| skip_reason | TEXT | SIM | NULL | Motivo de pular o documento |
| problem_description | TEXT | SIM | NULL | Descricao de problema reportado |
| sla_deadline | TIMESTAMP | SIM | NULL | Deadline de SLA |
| complexity_score | INTEGER | SIM | NULL | Score de complexidade (1-10) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_indexing_queues_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_indexing_queues_document | document_id | BTREE | Busca rapida por documento |
| idx_indexing_queues_assigned | assigned_to | BTREE | Fila por indexador |
| idx_indexing_queues_status | status | BTREE | Filtragem por status |
| idx_indexing_queues_priority | priority | BTREE | Ordenacao por prioridade |
| idx_indexing_queues_sla | sla_deadline | BTREE | Monitoramento de SLA |
| idx_indexing_queues_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_indexing_queues | PRIMARY KEY | id | Chave primaria |
| fk_indexing_queues_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_indexing_queues_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento a indexar |
| fk_indexing_queues_assigned | FOREIGN KEY | assigned_to REFERENCES users(id) | Indexador |
| fk_indexing_queues_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_indexing_queues_status | CHECK | status IN ('PENDING', 'IN_PROGRESS', 'COMPLETED', 'REJECTED') | Status validos |
| chk_indexing_queues_priority | CHECK | priority IN ('URGENT', 'HIGH', 'NORMAL', 'LOW') | Prioridades validas |
| chk_indexing_queues_complexity | CHECK | complexity_score BETWEEN 1 AND 10 | Score entre 1-10 |

---

### 2.2 Tabela: indexing_metadata

**Descricao:** Metadados extraidos e indexados do documento

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| queue_id | UUID | NAO | - | FK para indexing_queues |
| field_name | VARCHAR(100) | NAO | - | Nome do campo (nome, data_nascimento, etc) |
| field_value | TEXT | SIM | NULL | Valor do campo |
| field_type | VARCHAR(50) | NAO | - | Tipo: TEXT, DATE, NUMBER, CPF, etc |
| is_required | BOOLEAN | NAO | false | Campo obrigatorio |
| confidence_score | DECIMAL(5,2) | SIM | NULL | Score de confianca da IA (0-100) |
| ai_suggested | BOOLEAN | NAO | false | Valor sugerido pela IA |
| manually_corrected | BOOLEAN | NAO | false | Corrigido manualmente pelo indexador |
| validation_status | VARCHAR(20) | SIM | NULL | Status validacao: VALID, INVALID, PENDING |
| validation_message | TEXT | SIM | NULL | Mensagem de validacao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_indexing_metadata_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_indexing_metadata_queue | queue_id | BTREE | Performance em joins |
| idx_indexing_metadata_field | field_name | BTREE | Busca por campo |
| idx_indexing_metadata_confidence | confidence_score | BTREE | Filtragem por confianca |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_indexing_metadata | PRIMARY KEY | id | Chave primaria |
| fk_indexing_metadata_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_indexing_metadata_queue | FOREIGN KEY | queue_id REFERENCES indexing_queues(id) | Relacionamento |
| uq_indexing_metadata_field | UNIQUE | (queue_id, field_name) | Campo unico por documento |
| chk_indexing_metadata_confidence | CHECK | confidence_score BETWEEN 0 AND 100 | Score 0-100 |
| chk_indexing_metadata_validation | CHECK | validation_status IN ('VALID', 'INVALID', 'PENDING') | Status validos |

---

### 2.3 Tabela: indexing_reviews

**Descricao:** Revisoes de qualidade da indexacao realizada

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| queue_id | UUID | NAO | - | FK para indexing_queues |
| reviewer_id | UUID | NAO | - | FK para users (revisor) |
| review_status | VARCHAR(30) | NAO | - | APPROVED, APPROVED_WITH_NOTES, REJECTED |
| quality_score | INTEGER | SIM | NULL | Score de qualidade (0-100) |
| comments | TEXT | SIM | NULL | Comentarios do revisor |
| field_errors | JSONB | SIM | NULL | Erros por campo: [{field, error, suggestion}] |
| reviewed_at | TIMESTAMP | NAO | NOW() | Data da revisao |
| returned_to_indexer | BOOLEAN | NAO | false | Devolvido para correcao |
| feedback_sent | BOOLEAN | NAO | false | Feedback enviado ao indexador |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_indexing_reviews_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_indexing_reviews_queue | queue_id | BTREE | Performance em joins |
| idx_indexing_reviews_reviewer | reviewer_id | BTREE | Revisoes por revisor |
| idx_indexing_reviews_status | review_status | BTREE | Filtragem por status |
| idx_indexing_reviews_date | reviewed_at | BTREE | Ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_indexing_reviews | PRIMARY KEY | id | Chave primaria |
| fk_indexing_reviews_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_indexing_reviews_queue | FOREIGN KEY | queue_id REFERENCES indexing_queues(id) | Documento revisado |
| fk_indexing_reviews_reviewer | FOREIGN KEY | reviewer_id REFERENCES users(id) | Revisor |
| chk_indexing_reviews_status | CHECK | review_status IN ('APPROVED', 'APPROVED_WITH_NOTES', 'REJECTED') | Status validos |
| chk_indexing_reviews_quality | CHECK | quality_score BETWEEN 0 AND 100 | Score 0-100 |

---

### 2.4 Tabela: indexing_assignments

**Descricao:** Configuracao de atribuicao e distribuicao de documentos aos indexadores

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| indexer_id | UUID | NAO | - | FK para users (indexador) |
| document_types | JSONB | SIM | NULL | Tipos de documento que pode indexar |
| specialties | JSONB | SIM | NULL | Especialidades: [CIVIL, NOTAS, IMOVEIS, etc] |
| max_queue_size | INTEGER | NAO | 30 | Maximo de docs na fila |
| max_per_hour | INTEGER | NAO | 20 | Maximo de docs por hora |
| is_active | BOOLEAN | NAO | true | Indexador ativo para distribuicao |
| distribution_algorithm | VARCHAR(30) | NAO | 'LOAD_BALANCED' | Algoritmo: ROUND_ROBIN, LOAD_BALANCED, SPECIALTY, PRODUCTIVITY |
| priority_weight | DECIMAL(3,2) | NAO | 1.00 | Peso para distribuicao (0.5-2.0) |
| last_assigned_at | TIMESTAMP | SIM | NULL | Ultima atribuicao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_indexing_assignments_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_indexing_assignments_indexer | indexer_id | BTREE | Performance em joins |
| idx_indexing_assignments_active | is_active | BTREE | Filtragem por ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_indexing_assignments | PRIMARY KEY | id | Chave primaria |
| fk_indexing_assignments_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_indexing_assignments_indexer | FOREIGN KEY | indexer_id REFERENCES users(id) | Indexador |
| uq_indexing_assignments_indexer | UNIQUE | (tenant_id, indexer_id) | Um registro por indexador |
| chk_indexing_assignments_queue | CHECK | max_queue_size > 0 | Tamanho minimo |
| chk_indexing_assignments_weight | CHECK | priority_weight BETWEEN 0.5 AND 2.0 | Peso valido |

---

### 2.5 Tabela: indexing_productivity

**Descricao:** Metricas de produtividade dos indexadores

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| indexer_id | UUID | NAO | - | FK para users |
| date | DATE | NAO | - | Data das metricas |
| documents_indexed | INTEGER | NAO | 0 | Total de documentos indexados |
| documents_skipped | INTEGER | NAO | 0 | Documentos pulados |
| documents_with_problems | INTEGER | NAO | 0 | Documentos com problemas |
| total_time_seconds | INTEGER | NAO | 0 | Tempo total trabalhado |
| avg_time_per_doc_seconds | INTEGER | SIM | NULL | Tempo medio por documento |
| reviews_received | INTEGER | NAO | 0 | Revisoes recebidas |
| reviews_approved | INTEGER | NAO | 0 | Revisoes aprovadas |
| reviews_rejected | INTEGER | NAO | 0 | Revisoes reprovadas |
| approval_rate | DECIMAL(5,2) | SIM | NULL | Taxa de aprovacao (%) |
| error_rate | DECIMAL(5,2) | SIM | NULL | Taxa de erro (%) |
| efficiency_score | DECIMAL(5,2) | SIM | NULL | Score de eficiencia vs media equipe (%) |
| daily_goal | INTEGER | SIM | NULL | Meta diaria de documentos |
| goal_achievement_rate | DECIMAL(5,2) | SIM | NULL | Taxa de atingimento da meta (%) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_indexing_productivity_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_indexing_productivity_indexer | indexer_id | BTREE | Metricas por indexador |
| idx_indexing_productivity_date | date | BTREE | Ordenacao temporal |
| idx_indexing_productivity_composite | (tenant_id, indexer_id, date) | BTREE | Busca composta |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_indexing_productivity | PRIMARY KEY | id | Chave primaria |
| fk_indexing_productivity_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_indexing_productivity_indexer | FOREIGN KEY | indexer_id REFERENCES users(id) | Indexador |
| uq_indexing_productivity_date | UNIQUE | (tenant_id, indexer_id, date) | Uma metrica por dia |
| chk_indexing_productivity_counts | CHECK | documents_indexed >= 0 AND documents_skipped >= 0 | Contadores positivos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | indexing_queues | Tenant possui muitas filas de indexacao |
| documents | 1:1 | indexing_queues | Documento tem uma entrada na fila |
| users | 1:N | indexing_queues | Usuario (indexador) possui muitos documentos atribuidos |
| indexing_queues | 1:N | indexing_metadata | Documento possui multiplos metadados |
| indexing_queues | 1:N | indexing_reviews | Documento pode ter multiplas revisoes |
| users | 1:N | indexing_reviews | Usuario (revisor) realiza multiplas revisoes |
| users | 1:1 | indexing_assignments | Usuario (indexador) possui uma configuracao de atribuicao |
| users | 1:N | indexing_productivity | Usuario possui metricas por dia |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF024 - Mesa de Indexacao Inteligente
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: indexing_queues
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS indexing_queues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    assigned_to UUID,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    priority VARCHAR(20) NOT NULL DEFAULT 'NORMAL',
    document_type VARCHAR(50),
    ocr_data JSONB,
    assigned_at TIMESTAMP,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    time_spent_seconds INTEGER,
    skip_reason TEXT,
    problem_description TEXT,
    sla_deadline TIMESTAMP,
    complexity_score INTEGER,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_indexing_queues_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_indexing_queues_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_indexing_queues_assigned
        FOREIGN KEY (assigned_to) REFERENCES users(id),
    CONSTRAINT fk_indexing_queues_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_indexing_queues_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_indexing_queues_status
        CHECK (status IN ('PENDING', 'IN_PROGRESS', 'COMPLETED', 'REJECTED')),
    CONSTRAINT chk_indexing_queues_priority
        CHECK (priority IN ('URGENT', 'HIGH', 'NORMAL', 'LOW')),
    CONSTRAINT chk_indexing_queues_complexity
        CHECK (complexity_score BETWEEN 1 AND 10)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_indexing_queues_tenant
    ON indexing_queues(tenant_id);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_document
    ON indexing_queues(document_id);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_assigned
    ON indexing_queues(assigned_to);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_status
    ON indexing_queues(status);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_priority
    ON indexing_queues(priority);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_sla
    ON indexing_queues(sla_deadline);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_created
    ON indexing_queues(created_at);
CREATE INDEX IF NOT EXISTS idx_indexing_queues_ativo
    ON indexing_queues(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE indexing_queues IS 'Fila de documentos para indexacao com distribuicao e controle de status';
COMMENT ON COLUMN indexing_queues.id IS 'Identificador unico da entrada na fila';
COMMENT ON COLUMN indexing_queues.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN indexing_queues.document_id IS 'Documento a ser indexado';
COMMENT ON COLUMN indexing_queues.assigned_to IS 'Indexador atribuido para este documento';
COMMENT ON COLUMN indexing_queues.status IS 'Status: PENDING, IN_PROGRESS, COMPLETED, REJECTED';
COMMENT ON COLUMN indexing_queues.priority IS 'Prioridade: URGENT, HIGH, NORMAL, LOW';
COMMENT ON COLUMN indexing_queues.ocr_data IS 'Dados extraidos por OCR/IA em formato JSON';
COMMENT ON COLUMN indexing_queues.time_spent_seconds IS 'Tempo gasto na indexacao em segundos';


-- ---------------------------------------------
-- Tabela: indexing_metadata
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS indexing_metadata (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    queue_id UUID NOT NULL,
    field_name VARCHAR(100) NOT NULL,
    field_value TEXT,
    field_type VARCHAR(50) NOT NULL,
    is_required BOOLEAN NOT NULL DEFAULT false,
    confidence_score DECIMAL(5,2),
    ai_suggested BOOLEAN NOT NULL DEFAULT false,
    manually_corrected BOOLEAN NOT NULL DEFAULT false,
    validation_status VARCHAR(20),
    validation_message TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_indexing_metadata_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_indexing_metadata_queue
        FOREIGN KEY (queue_id) REFERENCES indexing_queues(id),
    CONSTRAINT fk_indexing_metadata_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_indexing_metadata_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_indexing_metadata_field
        UNIQUE (queue_id, field_name),

    -- Check Constraints
    CONSTRAINT chk_indexing_metadata_confidence
        CHECK (confidence_score BETWEEN 0 AND 100),
    CONSTRAINT chk_indexing_metadata_validation
        CHECK (validation_status IN ('VALID', 'INVALID', 'PENDING'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_indexing_metadata_tenant
    ON indexing_metadata(tenant_id);
CREATE INDEX IF NOT EXISTS idx_indexing_metadata_queue
    ON indexing_metadata(queue_id);
CREATE INDEX IF NOT EXISTS idx_indexing_metadata_field
    ON indexing_metadata(field_name);
CREATE INDEX IF NOT EXISTS idx_indexing_metadata_confidence
    ON indexing_metadata(confidence_score);

-- Comentarios
COMMENT ON TABLE indexing_metadata IS 'Metadados extraidos e indexados do documento';
COMMENT ON COLUMN indexing_metadata.field_name IS 'Nome do campo (nome, data_nascimento, etc)';
COMMENT ON COLUMN indexing_metadata.confidence_score IS 'Score de confianca da IA (0-100)';
COMMENT ON COLUMN indexing_metadata.ai_suggested IS 'Indica se valor foi sugerido pela IA';
COMMENT ON COLUMN indexing_metadata.manually_corrected IS 'Indica se foi corrigido manualmente';


-- ---------------------------------------------
-- Tabela: indexing_reviews
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS indexing_reviews (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    queue_id UUID NOT NULL,
    reviewer_id UUID NOT NULL,
    review_status VARCHAR(30) NOT NULL,
    quality_score INTEGER,
    comments TEXT,
    field_errors JSONB,
    reviewed_at TIMESTAMP NOT NULL DEFAULT NOW(),
    returned_to_indexer BOOLEAN NOT NULL DEFAULT false,
    feedback_sent BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_indexing_reviews_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_indexing_reviews_queue
        FOREIGN KEY (queue_id) REFERENCES indexing_queues(id),
    CONSTRAINT fk_indexing_reviews_reviewer
        FOREIGN KEY (reviewer_id) REFERENCES users(id),
    CONSTRAINT fk_indexing_reviews_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_indexing_reviews_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_indexing_reviews_status
        CHECK (review_status IN ('APPROVED', 'APPROVED_WITH_NOTES', 'REJECTED')),
    CONSTRAINT chk_indexing_reviews_quality
        CHECK (quality_score BETWEEN 0 AND 100)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_indexing_reviews_tenant
    ON indexing_reviews(tenant_id);
CREATE INDEX IF NOT EXISTS idx_indexing_reviews_queue
    ON indexing_reviews(queue_id);
CREATE INDEX IF NOT EXISTS idx_indexing_reviews_reviewer
    ON indexing_reviews(reviewer_id);
CREATE INDEX IF NOT EXISTS idx_indexing_reviews_status
    ON indexing_reviews(review_status);
CREATE INDEX IF NOT EXISTS idx_indexing_reviews_date
    ON indexing_reviews(reviewed_at);

-- Comentarios
COMMENT ON TABLE indexing_reviews IS 'Revisoes de qualidade da indexacao realizada';
COMMENT ON COLUMN indexing_reviews.review_status IS 'Status: APPROVED, APPROVED_WITH_NOTES, REJECTED';
COMMENT ON COLUMN indexing_reviews.quality_score IS 'Score de qualidade atribuido (0-100)';
COMMENT ON COLUMN indexing_reviews.field_errors IS 'Erros por campo em formato JSON';


-- ---------------------------------------------
-- Tabela: indexing_assignments
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS indexing_assignments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    indexer_id UUID NOT NULL,
    document_types JSONB,
    specialties JSONB,
    max_queue_size INTEGER NOT NULL DEFAULT 30,
    max_per_hour INTEGER NOT NULL DEFAULT 20,
    is_active BOOLEAN NOT NULL DEFAULT true,
    distribution_algorithm VARCHAR(30) NOT NULL DEFAULT 'LOAD_BALANCED',
    priority_weight DECIMAL(3,2) NOT NULL DEFAULT 1.00,
    last_assigned_at TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_indexing_assignments_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_indexing_assignments_indexer
        FOREIGN KEY (indexer_id) REFERENCES users(id),
    CONSTRAINT fk_indexing_assignments_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_indexing_assignments_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_indexing_assignments_indexer
        UNIQUE (tenant_id, indexer_id),

    -- Check Constraints
    CONSTRAINT chk_indexing_assignments_queue
        CHECK (max_queue_size > 0),
    CONSTRAINT chk_indexing_assignments_weight
        CHECK (priority_weight BETWEEN 0.5 AND 2.0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_indexing_assignments_tenant
    ON indexing_assignments(tenant_id);
CREATE INDEX IF NOT EXISTS idx_indexing_assignments_indexer
    ON indexing_assignments(indexer_id);
CREATE INDEX IF NOT EXISTS idx_indexing_assignments_active
    ON indexing_assignments(is_active);

-- Comentarios
COMMENT ON TABLE indexing_assignments IS 'Configuracao de atribuicao e distribuicao de documentos aos indexadores';
COMMENT ON COLUMN indexing_assignments.specialties IS 'Especialidades do indexador em formato JSON';
COMMENT ON COLUMN indexing_assignments.distribution_algorithm IS 'Algoritmo: ROUND_ROBIN, LOAD_BALANCED, SPECIALTY, PRODUCTIVITY';
COMMENT ON COLUMN indexing_assignments.priority_weight IS 'Peso para distribuicao (0.5-2.0)';


-- ---------------------------------------------
-- Tabela: indexing_productivity
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS indexing_productivity (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    indexer_id UUID NOT NULL,
    date DATE NOT NULL,
    documents_indexed INTEGER NOT NULL DEFAULT 0,
    documents_skipped INTEGER NOT NULL DEFAULT 0,
    documents_with_problems INTEGER NOT NULL DEFAULT 0,
    total_time_seconds INTEGER NOT NULL DEFAULT 0,
    avg_time_per_doc_seconds INTEGER,
    reviews_received INTEGER NOT NULL DEFAULT 0,
    reviews_approved INTEGER NOT NULL DEFAULT 0,
    reviews_rejected INTEGER NOT NULL DEFAULT 0,
    approval_rate DECIMAL(5,2),
    error_rate DECIMAL(5,2),
    efficiency_score DECIMAL(5,2),
    daily_goal INTEGER,
    goal_achievement_rate DECIMAL(5,2),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_indexing_productivity_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_indexing_productivity_indexer
        FOREIGN KEY (indexer_id) REFERENCES users(id),
    CONSTRAINT fk_indexing_productivity_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_indexing_productivity_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_indexing_productivity_date
        UNIQUE (tenant_id, indexer_id, date),

    -- Check Constraints
    CONSTRAINT chk_indexing_productivity_counts
        CHECK (documents_indexed >= 0 AND documents_skipped >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_indexing_productivity_tenant
    ON indexing_productivity(tenant_id);
CREATE INDEX IF NOT EXISTS idx_indexing_productivity_indexer
    ON indexing_productivity(indexer_id);
CREATE INDEX IF NOT EXISTS idx_indexing_productivity_date
    ON indexing_productivity(date);
CREATE INDEX IF NOT EXISTS idx_indexing_productivity_composite
    ON indexing_productivity(tenant_id, indexer_id, date);

-- Comentarios
COMMENT ON TABLE indexing_productivity IS 'Metricas de produtividade dos indexadores por dia';
COMMENT ON COLUMN indexing_productivity.efficiency_score IS 'Score de eficiencia vs media da equipe (%)';
COMMENT ON COLUMN indexing_productivity.approval_rate IS 'Taxa de aprovacao nas revisoes (%)';
COMMENT ON COLUMN indexing_productivity.goal_achievement_rate IS 'Taxa de atingimento da meta diaria (%)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nenhum dado inicial necessario
-- As configuracoes de indexadores serao criadas via interface administrativa
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Status da Fila**: Estados claros (PENDING, IN_PROGRESS, COMPLETED, REJECTED) para controle de fluxo
- **Prioridades**: Sistema de 4 niveis (URGENT, HIGH, NORMAL, LOW) para ordenacao da fila
- **Metadados Separados**: Tabela separada para metadados permite flexibilidade de campos por tipo de documento
- **Confianca IA**: Campo confidence_score permite identificar sugestoes que precisam validacao
- **Revisao de Qualidade**: Sistema de revisao separado com feedback estruturado

### Performance

- **Indices Compostos**: idx_indexing_productivity_composite otimiza consultas de metricas por tenant/indexador/data
- **Indices Parciais**: idx_indexing_queues_ativo usa WHERE clause para filtrar apenas registros ativos
- **JSONB**: Uso de JSONB para dados semi-estruturados (OCR, especialidades) permite queries eficientes
- **Particionamento Futuro**: indexing_productivity pode ser particionada por data se crescer muito

### Integracao

- **OCR/IA**: Campo ocr_data em JSONB armazena dados brutos da extracao
- **Auditoria**: Todos os campos created_by/updated_by rastreiam acoes
- **Multi-tenancy**: Todas as tabelas possuem tenant_id com indices

### Migracao

- Documentos existentes podem ser importados para indexing_queues com status PENDING
- Historico de indexacoes anteriores pode ser migrado para indexing_metadata
- Metricas podem ser calculadas retroativamente se houver logs de tempo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
