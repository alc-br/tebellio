# Modelo de Dados - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────┐       ┌──────────────────────────┐
│      tenants        │       │  document_metadata       │
├─────────────────────┤       ├──────────────────────────┤
│ id (PK)             │──┐    │ id (PK)                  │
│ nome                │  │    │ tenant_id (FK)           │──┐
│ ...                 │  └───>│ document_id (FK)         │  │
└─────────────────────┘       │ metadata_schema_id (FK)  │  │
                              │ metadata_values (JSONB)  │  │
                              │ extraction_confidence    │  │
                              │ ...                      │  │
                              └──────────────────────────┘  │
                                           │                │
                                           │                │
                              ┌────────────┴─────────────┐  │
                              │ metadata_schemas         │  │
                              ├──────────────────────────┤  │
                              │ id (PK)                  │  │
                              │ tenant_id (FK)           │<─┘
                              │ document_type            │
                              │ schema_definition (JSONB)│
                              │ ...                      │
                              └──────────────────────────┘
                                           │
                                           │
                              ┌────────────┴─────────────┐
                              │ metadata_field_config    │
                              ├──────────────────────────┤
                              │ id (PK)                  │
                              │ tenant_id (FK)           │
                              │ metadata_schema_id (FK)  │
                              │ field_name               │
                              │ field_type               │
                              │ extractor_type           │
                              │ ...                      │
                              └──────────────────────────┘
                                           │
                                           │
                              ┌────────────┴─────────────┐
                              │ metadata_extraction_log  │
                              ├──────────────────────────┤
                              │ id (PK)                  │
                              │ tenant_id (FK)           │
                              │ document_id (FK)         │
                              │ extraction_type          │
                              │ confidence_score         │
                              │ extracted_fields (JSONB) │
                              │ ...                      │
                              └──────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: document_metadata

**Descricao:** Armazena metadados extraidos e indexados dos documentos. Utiliza JSONB para flexibilidade no armazenamento de diferentes tipos de metadados.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents |
| metadata_schema_id | UUID | NAO | - | FK para metadata_schemas |
| metadata_values | JSONB | NAO | '{}' | Valores dos metadados em formato JSONB |
| extraction_confidence | DECIMAL(3,2) | SIM | NULL | Score de confianca da extracao (0.00-1.00) |
| extraction_method | VARCHAR(50) | NAO | 'MANUAL' | AUTOMATIC, MANUAL, HYBRID |
| requires_review | BOOLEAN | NAO | false | Indica se requer revisao manual |
| reviewed_at | TIMESTAMP | SIM | NULL | Data da revisao manual |
| reviewed_by | UUID | SIM | NULL | Usuario que revisou |
| indexed_at | TIMESTAMP | SIM | NULL | Data da indexacao no Elasticsearch |
| index_status | VARCHAR(20) | NAO | 'PENDING' | PENDING, INDEXED, FAILED |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_doc_metadata_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_doc_metadata_document | document_id | BTREE | Performance em buscas por documento |
| idx_doc_metadata_schema | metadata_schema_id | BTREE | Performance em buscas por schema |
| idx_doc_metadata_values | metadata_values | GIN | Indexacao JSONB para buscas rapidas |
| idx_doc_metadata_status | index_status | BTREE | Performance em filtros por status |
| idx_doc_metadata_review | requires_review | BTREE | Performance em filtros de revisao pendente |
| idx_doc_metadata_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_doc_metadata | PRIMARY KEY | id | Chave primaria |
| fk_doc_metadata_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_doc_metadata_document | FOREIGN KEY | document_id REFERENCES documents(id) ON DELETE CASCADE | Relacionamento com documento |
| fk_doc_metadata_schema | FOREIGN KEY | metadata_schema_id REFERENCES metadata_schemas(id) | Relacionamento com schema |
| fk_doc_metadata_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_doc_metadata_reviewed_by | FOREIGN KEY | reviewed_by REFERENCES users(id) | Auditoria de revisao |
| uq_doc_metadata_document | UNIQUE | (tenant_id, document_id) | Um registro de metadata por documento por tenant |
| chk_doc_metadata_confidence | CHECK | extraction_confidence BETWEEN 0 AND 1 | Score de confianca entre 0 e 1 |
| chk_doc_metadata_method | CHECK | extraction_method IN ('AUTOMATIC', 'MANUAL', 'HYBRID') | Metodo de extracao valido |
| chk_doc_metadata_status | CHECK | index_status IN ('PENDING', 'INDEXED', 'FAILED') | Status de indexacao valido |

---

### 2.2 Tabela: metadata_schemas

**Descricao:** Define os schemas de metadados por tipo de documento. Permite configuracao flexivel de campos e validacoes por tipo documental.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_type | VARCHAR(100) | NAO | - | Tipo de documento (CERTIDAO_NASCIMENTO, ESCRITURA, etc) |
| schema_name | VARCHAR(200) | NAO | - | Nome do schema |
| schema_description | TEXT | SIM | NULL | Descricao do schema |
| schema_definition | JSONB | NAO | '{}' | Definicao completa do schema em JSONB |
| version | INTEGER | NAO | 1 | Versao do schema |
| is_default | BOOLEAN | NAO | false | Schema padrao para o tipo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_metadata_schema_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_metadata_schema_type | document_type | BTREE | Performance em buscas por tipo |
| idx_metadata_schema_definition | schema_definition | GIN | Indexacao JSONB |
| idx_metadata_schema_default | is_default | BTREE | Performance em filtros de schema padrao |
| idx_metadata_schema_version | version | BTREE | Performance em buscas por versao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_metadata_schema | PRIMARY KEY | id | Chave primaria |
| fk_metadata_schema_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_metadata_schema_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_metadata_schema_type_version | UNIQUE | (tenant_id, document_type, version) | Versao unica por tipo por tenant |
| uq_metadata_schema_name | UNIQUE | (tenant_id, schema_name) | Nome unico por tenant |
| chk_metadata_schema_version | CHECK | version > 0 | Versao deve ser positiva |

---

### 2.3 Tabela: metadata_field_config

**Descricao:** Configuracao detalhada de cada campo de metadados, incluindo tipo, validacao e extratores.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| metadata_schema_id | UUID | NAO | - | FK para metadata_schemas |
| field_name | VARCHAR(100) | NAO | - | Nome do campo |
| field_label | VARCHAR(200) | NAO | - | Label exibido ao usuario |
| field_type | VARCHAR(50) | NAO | - | text, number, date, cpf, cnpj, email, phone, select |
| field_order | INTEGER | NAO | 0 | Ordem de exibicao |
| is_required | BOOLEAN | NAO | false | Campo obrigatorio |
| is_searchable | BOOLEAN | NAO | true | Campo indexado para busca |
| extractor_type | VARCHAR(50) | SIM | NULL | REGEX, NER, MANUAL, ML |
| extractor_config | JSONB | SIM | NULL | Configuracao do extrator (regex pattern, etc) |
| validation_rules | JSONB | SIM | NULL | Regras de validacao |
| default_value | TEXT | SIM | NULL | Valor padrao |
| help_text | TEXT | SIM | NULL | Texto de ajuda |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_field_config_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_field_config_schema | metadata_schema_id | BTREE | Performance em joins |
| idx_field_config_name | field_name | BTREE | Performance em buscas por nome |
| idx_field_config_type | field_type | BTREE | Performance em filtros por tipo |
| idx_field_config_order | field_order | BTREE | Performance em ordenacao |
| idx_field_config_extractor | extractor_config | GIN | Indexacao JSONB |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_field_config | PRIMARY KEY | id | Chave primaria |
| fk_field_config_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_field_config_schema | FOREIGN KEY | metadata_schema_id REFERENCES metadata_schemas(id) ON DELETE CASCADE | Relacionamento |
| fk_field_config_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_field_config_name | UNIQUE | (metadata_schema_id, field_name) | Nome unico por schema |
| chk_field_config_type | CHECK | field_type IN ('text', 'number', 'date', 'cpf', 'cnpj', 'email', 'phone', 'select', 'time') | Tipo valido |
| chk_field_config_extractor | CHECK | extractor_type IN ('REGEX', 'NER', 'MANUAL', 'ML') OR extractor_type IS NULL | Tipo de extrator valido |
| chk_field_config_order | CHECK | field_order >= 0 | Ordem nao negativa |

---

### 2.4 Tabela: metadata_extraction_log

**Descricao:** Log de todas as tentativas de extracao de metadados, para auditoria e melhoria do processo.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_id | UUID | NAO | - | FK para documents |
| extraction_type | VARCHAR(50) | NAO | - | AUTOMATIC, MANUAL |
| confidence_score | DECIMAL(3,2) | SIM | NULL | Score geral de confianca (0.00-1.00) |
| extracted_fields | JSONB | NAO | '{}' | Campos extraidos com scores individuais |
| extraction_duration_ms | INTEGER | SIM | NULL | Tempo de extracao em milissegundos |
| extraction_status | VARCHAR(20) | NAO | 'SUCCESS' | SUCCESS, PARTIAL, FAILED |
| error_message | TEXT | SIM | NULL | Mensagem de erro se aplicavel |
| ocr_quality_score | DECIMAL(3,2) | SIM | NULL | Qualidade do OCR (0.00-1.00) |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que executou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_extraction_log_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_extraction_log_document | document_id | BTREE | Performance em buscas por documento |
| idx_extraction_log_status | extraction_status | BTREE | Performance em filtros por status |
| idx_extraction_log_created | created_at | BTREE | Performance em ordenacao temporal |
| idx_extraction_log_fields | extracted_fields | GIN | Indexacao JSONB |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_extraction_log | PRIMARY KEY | id | Chave primaria |
| fk_extraction_log_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_extraction_log_document | FOREIGN KEY | document_id REFERENCES documents(id) ON DELETE CASCADE | Relacionamento |
| fk_extraction_log_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_extraction_log_type | CHECK | extraction_type IN ('AUTOMATIC', 'MANUAL') | Tipo de extracao valido |
| chk_extraction_log_status | CHECK | extraction_status IN ('SUCCESS', 'PARTIAL', 'FAILED') | Status valido |
| chk_extraction_log_confidence | CHECK | confidence_score BETWEEN 0 AND 1 OR confidence_score IS NULL | Score entre 0 e 1 |
| chk_extraction_log_ocr | CHECK | ocr_quality_score BETWEEN 0 AND 1 OR ocr_quality_score IS NULL | Score OCR entre 0 e 1 |

---

### 2.5 Tabela: document_search_index

**Descricao:** Tabela auxiliar para sincronizacao com Elasticsearch. Rastreia status de indexacao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_id | UUID | NAO | - | FK para documents |
| elasticsearch_index | VARCHAR(100) | NAO | - | Nome do indice no Elasticsearch |
| elasticsearch_id | VARCHAR(255) | SIM | NULL | ID do documento no Elasticsearch |
| last_indexed_at | TIMESTAMP | SIM | NULL | Ultima indexacao bem-sucedida |
| last_sync_attempt | TIMESTAMP | SIM | NULL | Ultima tentativa de sincronizacao |
| sync_status | VARCHAR(20) | NAO | 'PENDING' | PENDING, SYNCED, FAILED |
| sync_error | TEXT | SIM | NULL | Mensagem de erro na sincronizacao |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas de reindexacao |
| needs_reindex | BOOLEAN | NAO | false | Flag para reindexacao necessaria |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_search_index_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_search_index_document | document_id | BTREE | Performance em buscas por documento |
| idx_search_index_status | sync_status | BTREE | Performance em filtros por status |
| idx_search_index_reindex | needs_reindex | BTREE | Performance em filtros de reindexacao |
| idx_search_index_es_id | elasticsearch_id | BTREE | Performance em buscas por ID do ES |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_search_index | PRIMARY KEY | id | Chave primaria |
| fk_search_index_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_search_index_document | FOREIGN KEY | document_id REFERENCES documents(id) ON DELETE CASCADE | Relacionamento |
| uq_search_index_document | UNIQUE | (tenant_id, document_id) | Um indice por documento por tenant |
| chk_search_index_status | CHECK | sync_status IN ('PENDING', 'SYNCED', 'FAILED') | Status de sincronizacao valido |
| chk_search_index_retry | CHECK | retry_count >= 0 | Contador de tentativas nao negativo |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | document_metadata | Tenant possui muitos registros de metadados |
| tenants | 1:N | metadata_schemas | Tenant possui muitos schemas |
| tenants | 1:N | metadata_field_config | Tenant possui muitas configuracoes de campo |
| tenants | 1:N | metadata_extraction_log | Tenant possui muitos logs de extracao |
| tenants | 1:N | document_search_index | Tenant possui muitos indices de busca |
| documents | 1:1 | document_metadata | Documento possui um registro de metadados |
| documents | 1:N | metadata_extraction_log | Documento possui multiplos logs de extracao |
| documents | 1:1 | document_search_index | Documento possui um indice de busca |
| metadata_schemas | 1:N | document_metadata | Schema usado em multiplos documentos |
| metadata_schemas | 1:N | metadata_field_config | Schema define multiplos campos |
| users | 1:N | document_metadata | Usuario cria/atualiza metadados |
| users | 1:N | metadata_schemas | Usuario cria/atualiza schemas |
| users | 1:N | metadata_extraction_log | Usuario executa extracoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF021 - Indexacao com Metadados
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: metadata_schemas
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS metadata_schemas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_type VARCHAR(100) NOT NULL,
    schema_name VARCHAR(200) NOT NULL,
    schema_description TEXT,
    schema_definition JSONB NOT NULL DEFAULT '{}',
    version INTEGER NOT NULL DEFAULT 1,
    is_default BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_metadata_schema_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_metadata_schema_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_metadata_schema_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_metadata_schema_type_version
        UNIQUE (tenant_id, document_type, version),
    CONSTRAINT uq_metadata_schema_name
        UNIQUE (tenant_id, schema_name),

    -- Check Constraints
    CONSTRAINT chk_metadata_schema_version
        CHECK (version > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_metadata_schema_tenant
    ON metadata_schemas(tenant_id);
CREATE INDEX IF NOT EXISTS idx_metadata_schema_type
    ON metadata_schemas(document_type);
CREATE INDEX IF NOT EXISTS idx_metadata_schema_definition
    ON metadata_schemas USING GIN(schema_definition);
CREATE INDEX IF NOT EXISTS idx_metadata_schema_default
    ON metadata_schemas(is_default) WHERE is_default = true;
CREATE INDEX IF NOT EXISTS idx_metadata_schema_version
    ON metadata_schemas(version);
CREATE INDEX IF NOT EXISTS idx_metadata_schema_ativo
    ON metadata_schemas(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE metadata_schemas IS 'Schemas de metadados por tipo de documento';
COMMENT ON COLUMN metadata_schemas.id IS 'Identificador unico';
COMMENT ON COLUMN metadata_schemas.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN metadata_schemas.document_type IS 'Tipo de documento (CERTIDAO_NASCIMENTO, ESCRITURA, etc)';
COMMENT ON COLUMN metadata_schemas.schema_definition IS 'Definicao completa do schema em JSONB';
COMMENT ON COLUMN metadata_schemas.version IS 'Versao do schema para controle de mudancas';
COMMENT ON COLUMN metadata_schemas.is_default IS 'Schema padrao para o tipo de documento';


-- ---------------------------------------------
-- Tabela: metadata_field_config
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS metadata_field_config (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    metadata_schema_id UUID NOT NULL,
    field_name VARCHAR(100) NOT NULL,
    field_label VARCHAR(200) NOT NULL,
    field_type VARCHAR(50) NOT NULL,
    field_order INTEGER NOT NULL DEFAULT 0,
    is_required BOOLEAN NOT NULL DEFAULT false,
    is_searchable BOOLEAN NOT NULL DEFAULT true,
    extractor_type VARCHAR(50),
    extractor_config JSONB,
    validation_rules JSONB,
    default_value TEXT,
    help_text TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_field_config_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_field_config_schema
        FOREIGN KEY (metadata_schema_id) REFERENCES metadata_schemas(id) ON DELETE CASCADE,
    CONSTRAINT fk_field_config_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_field_config_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_field_config_name
        UNIQUE (metadata_schema_id, field_name),

    -- Check Constraints
    CONSTRAINT chk_field_config_type
        CHECK (field_type IN ('text', 'number', 'date', 'cpf', 'cnpj', 'email', 'phone', 'select', 'time')),
    CONSTRAINT chk_field_config_extractor
        CHECK (extractor_type IN ('REGEX', 'NER', 'MANUAL', 'ML') OR extractor_type IS NULL),
    CONSTRAINT chk_field_config_order
        CHECK (field_order >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_field_config_tenant
    ON metadata_field_config(tenant_id);
CREATE INDEX IF NOT EXISTS idx_field_config_schema
    ON metadata_field_config(metadata_schema_id);
CREATE INDEX IF NOT EXISTS idx_field_config_name
    ON metadata_field_config(field_name);
CREATE INDEX IF NOT EXISTS idx_field_config_type
    ON metadata_field_config(field_type);
CREATE INDEX IF NOT EXISTS idx_field_config_order
    ON metadata_field_config(field_order);
CREATE INDEX IF NOT EXISTS idx_field_config_extractor
    ON metadata_field_config USING GIN(extractor_config);
CREATE INDEX IF NOT EXISTS idx_field_config_ativo
    ON metadata_field_config(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE metadata_field_config IS 'Configuracao detalhada de campos de metadados';
COMMENT ON COLUMN metadata_field_config.field_type IS 'Tipo do campo: text, number, date, cpf, cnpj, email, phone, select, time';
COMMENT ON COLUMN metadata_field_config.extractor_type IS 'Tipo de extrator: REGEX, NER, MANUAL, ML';
COMMENT ON COLUMN metadata_field_config.extractor_config IS 'Configuracao do extrator (regex pattern, etc)';


-- ---------------------------------------------
-- Tabela: document_metadata
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS document_metadata (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    metadata_schema_id UUID NOT NULL,
    metadata_values JSONB NOT NULL DEFAULT '{}',
    extraction_confidence DECIMAL(3,2),
    extraction_method VARCHAR(50) NOT NULL DEFAULT 'MANUAL',
    requires_review BOOLEAN NOT NULL DEFAULT false,
    reviewed_at TIMESTAMP,
    reviewed_by UUID,
    indexed_at TIMESTAMP,
    index_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_doc_metadata_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_doc_metadata_document
        FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE,
    CONSTRAINT fk_doc_metadata_schema
        FOREIGN KEY (metadata_schema_id) REFERENCES metadata_schemas(id),
    CONSTRAINT fk_doc_metadata_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_doc_metadata_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_doc_metadata_reviewed_by
        FOREIGN KEY (reviewed_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_doc_metadata_document
        UNIQUE (tenant_id, document_id),

    -- Check Constraints
    CONSTRAINT chk_doc_metadata_confidence
        CHECK (extraction_confidence BETWEEN 0 AND 1 OR extraction_confidence IS NULL),
    CONSTRAINT chk_doc_metadata_method
        CHECK (extraction_method IN ('AUTOMATIC', 'MANUAL', 'HYBRID')),
    CONSTRAINT chk_doc_metadata_status
        CHECK (index_status IN ('PENDING', 'INDEXED', 'FAILED'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_doc_metadata_tenant
    ON document_metadata(tenant_id);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_document
    ON document_metadata(document_id);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_schema
    ON document_metadata(metadata_schema_id);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_values
    ON document_metadata USING GIN(metadata_values);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_status
    ON document_metadata(index_status);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_review
    ON document_metadata(requires_review) WHERE requires_review = true;
CREATE INDEX IF NOT EXISTS idx_doc_metadata_created
    ON document_metadata(created_at);
CREATE INDEX IF NOT EXISTS idx_doc_metadata_ativo
    ON document_metadata(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE document_metadata IS 'Metadados extraidos e indexados dos documentos';
COMMENT ON COLUMN document_metadata.metadata_values IS 'Valores dos metadados em formato JSONB para flexibilidade';
COMMENT ON COLUMN document_metadata.extraction_confidence IS 'Score de confianca da extracao automatica (0.00-1.00)';
COMMENT ON COLUMN document_metadata.extraction_method IS 'Metodo de extracao: AUTOMATIC, MANUAL, HYBRID';
COMMENT ON COLUMN document_metadata.index_status IS 'Status de indexacao: PENDING, INDEXED, FAILED';


-- ---------------------------------------------
-- Tabela: metadata_extraction_log
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS metadata_extraction_log (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    extraction_type VARCHAR(50) NOT NULL,
    confidence_score DECIMAL(3,2),
    extracted_fields JSONB NOT NULL DEFAULT '{}',
    extraction_duration_ms INTEGER,
    extraction_status VARCHAR(20) NOT NULL DEFAULT 'SUCCESS',
    error_message TEXT,
    ocr_quality_score DECIMAL(3,2),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_extraction_log_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_extraction_log_document
        FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE,
    CONSTRAINT fk_extraction_log_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_extraction_log_type
        CHECK (extraction_type IN ('AUTOMATIC', 'MANUAL')),
    CONSTRAINT chk_extraction_log_status
        CHECK (extraction_status IN ('SUCCESS', 'PARTIAL', 'FAILED')),
    CONSTRAINT chk_extraction_log_confidence
        CHECK (confidence_score BETWEEN 0 AND 1 OR confidence_score IS NULL),
    CONSTRAINT chk_extraction_log_ocr
        CHECK (ocr_quality_score BETWEEN 0 AND 1 OR ocr_quality_score IS NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_extraction_log_tenant
    ON metadata_extraction_log(tenant_id);
CREATE INDEX IF NOT EXISTS idx_extraction_log_document
    ON metadata_extraction_log(document_id);
CREATE INDEX IF NOT EXISTS idx_extraction_log_status
    ON metadata_extraction_log(extraction_status);
CREATE INDEX IF NOT EXISTS idx_extraction_log_created
    ON metadata_extraction_log(created_at);
CREATE INDEX IF NOT EXISTS idx_extraction_log_fields
    ON metadata_extraction_log USING GIN(extracted_fields);

-- Comentarios
COMMENT ON TABLE metadata_extraction_log IS 'Log de tentativas de extracao de metadados para auditoria';
COMMENT ON COLUMN metadata_extraction_log.extracted_fields IS 'Campos extraidos com scores individuais em JSONB';
COMMENT ON COLUMN metadata_extraction_log.extraction_status IS 'Status: SUCCESS, PARTIAL, FAILED';


-- ---------------------------------------------
-- Tabela: document_search_index
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS document_search_index (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    elasticsearch_index VARCHAR(100) NOT NULL,
    elasticsearch_id VARCHAR(255),
    last_indexed_at TIMESTAMP,
    last_sync_attempt TIMESTAMP,
    sync_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    sync_error TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    needs_reindex BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP,

    -- Foreign Keys
    CONSTRAINT fk_search_index_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_search_index_document
        FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE,

    -- Unique Constraints
    CONSTRAINT uq_search_index_document
        UNIQUE (tenant_id, document_id),

    -- Check Constraints
    CONSTRAINT chk_search_index_status
        CHECK (sync_status IN ('PENDING', 'SYNCED', 'FAILED')),
    CONSTRAINT chk_search_index_retry
        CHECK (retry_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_search_index_tenant
    ON document_search_index(tenant_id);
CREATE INDEX IF NOT EXISTS idx_search_index_document
    ON document_search_index(document_id);
CREATE INDEX IF NOT EXISTS idx_search_index_status
    ON document_search_index(sync_status);
CREATE INDEX IF NOT EXISTS idx_search_index_reindex
    ON document_search_index(needs_reindex) WHERE needs_reindex = true;
CREATE INDEX IF NOT EXISTS idx_search_index_es_id
    ON document_search_index(elasticsearch_id);
CREATE INDEX IF NOT EXISTS idx_search_index_ativo
    ON document_search_index(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE document_search_index IS 'Rastreamento de sincronizacao com Elasticsearch';
COMMENT ON COLUMN document_search_index.elasticsearch_id IS 'ID do documento no Elasticsearch';
COMMENT ON COLUMN document_search_index.sync_status IS 'Status de sincronizacao: PENDING, SYNCED, FAILED';
COMMENT ON COLUMN document_search_index.needs_reindex IS 'Flag para reindexacao necessaria';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Schemas de Metadados Padroes
-- =============================================

-- Schema para Certidao de Nascimento
-- Nota: Substituir 'tenant-uuid' e 'user-uuid' pelos IDs reais
/*
INSERT INTO metadata_schemas (tenant_id, document_type, schema_name, schema_description, schema_definition, version, is_default, created_by)
VALUES (
    'tenant-uuid',
    'CERTIDAO_NASCIMENTO',
    'Certidao de Nascimento v1',
    'Schema padrao para certidoes de nascimento',
    '{
        "tipo": "CERTIDAO_NASCIMENTO",
        "campos": [
            {"nome": "nome_registrado", "tipo": "text", "obrigatorio": true},
            {"nome": "data_nascimento", "tipo": "date", "obrigatorio": true},
            {"nome": "hora_nascimento", "tipo": "time", "obrigatorio": false},
            {"nome": "nome_pai", "tipo": "text", "obrigatorio": false},
            {"nome": "nome_mae", "tipo": "text", "obrigatorio": true},
            {"nome": "local_nascimento", "tipo": "text", "obrigatorio": true},
            {"nome": "matricula", "tipo": "text", "obrigatorio": true},
            {"nome": "livro", "tipo": "text", "obrigatorio": true},
            {"nome": "pagina", "tipo": "number", "obrigatorio": true}
        ]
    }'::jsonb,
    1,
    true,
    'user-uuid'
);

-- Schema para Certidao de Casamento
INSERT INTO metadata_schemas (tenant_id, document_type, schema_name, schema_description, schema_definition, version, is_default, created_by)
VALUES (
    'tenant-uuid',
    'CERTIDAO_CASAMENTO',
    'Certidao de Casamento v1',
    'Schema padrao para certidoes de casamento',
    '{
        "tipo": "CERTIDAO_CASAMENTO",
        "campos": [
            {"nome": "nome_conjuge_1", "tipo": "text", "obrigatorio": true},
            {"nome": "nome_conjuge_2", "tipo": "text", "obrigatorio": true},
            {"nome": "data_casamento", "tipo": "date", "obrigatorio": true},
            {"nome": "regime_bens", "tipo": "text", "obrigatorio": true},
            {"nome": "matricula", "tipo": "text", "obrigatorio": true},
            {"nome": "livro", "tipo": "text", "obrigatorio": true},
            {"nome": "pagina", "tipo": "number", "obrigatorio": true}
        ]
    }'::jsonb,
    1,
    true,
    'user-uuid'
);

-- Schema para Escritura
INSERT INTO metadata_schemas (tenant_id, document_type, schema_name, schema_description, schema_definition, version, is_default, created_by)
VALUES (
    'tenant-uuid',
    'ESCRITURA',
    'Escritura Publica v1',
    'Schema padrao para escrituras publicas',
    '{
        "tipo": "ESCRITURA",
        "campos": [
            {"nome": "partes", "tipo": "text", "obrigatorio": true},
            {"nome": "tipo_escritura", "tipo": "select", "obrigatorio": true},
            {"nome": "data_escritura", "tipo": "date", "obrigatorio": true},
            {"nome": "valor", "tipo": "number", "obrigatorio": false},
            {"nome": "descricao_imovel", "tipo": "text", "obrigatorio": false},
            {"nome": "matricula", "tipo": "text", "obrigatorio": true},
            {"nome": "livro", "tipo": "text", "obrigatorio": true}
        ]
    }'::jsonb,
    1,
    true,
    'user-uuid'
);

-- Schema para Procuracao
INSERT INTO metadata_schemas (tenant_id, document_type, schema_name, schema_description, schema_definition, version, is_default, created_by)
VALUES (
    'tenant-uuid',
    'PROCURACAO',
    'Procuracao v1',
    'Schema padrao para procuracoes',
    '{
        "tipo": "PROCURACAO",
        "campos": [
            {"nome": "outorgante", "tipo": "text", "obrigatorio": true},
            {"nome": "outorgado", "tipo": "text", "obrigatorio": true},
            {"nome": "cpf_outorgante", "tipo": "cpf", "obrigatorio": true},
            {"nome": "cpf_outorgado", "tipo": "cpf", "obrigatorio": true},
            {"nome": "poderes", "tipo": "text", "obrigatorio": true},
            {"nome": "data_procuracao", "tipo": "date", "obrigatorio": true},
            {"nome": "validade", "tipo": "date", "obrigatorio": false},
            {"nome": "livro", "tipo": "text", "obrigatorio": true}
        ]
    }'::jsonb,
    1,
    true,
    'user-uuid'
);
*/
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **JSONB para Metadados**: Utilizado `metadata_values` em JSONB para permitir flexibilidade na estrutura de metadados por tipo de documento, evitando criacao de multiplas tabelas EAV.

- **Schema Configuravel**: A tabela `metadata_schemas` permite que cada tenant defina seus proprios schemas de metadados por tipo de documento, com versionamento.

- **Extratores Configuráveis**: Cada campo pode ter seu proprio tipo de extrator (REGEX, NER, ML) configurado em `metadata_field_config`.

- **Log de Auditoria**: A tabela `metadata_extraction_log` mantem historico completo de todas as tentativas de extracao para analise e melhoria do processo.

- **Sincronizacao com Elasticsearch**: A tabela `document_search_index` gerencia a sincronizacao entre PostgreSQL e Elasticsearch, com controle de status e retry.

### 6.2 Consideracoes de Performance

- **Indices GIN**: Utilizados para campos JSONB (`metadata_values`, `extracted_fields`, `schema_definition`) para permitir buscas eficientes dentro do JSON.

- **Indices Parciais**: Criados indices parciais para campos booleanos (`ativo`, `requires_review`, `needs_reindex`) para melhor performance em queries filtradas.

- **Indices Compostos**: Constraints UNIQUE compostas garantem integridade e performance em queries multi-tenant.

- **Particionamento Futuro**: Considerar particionar `metadata_extraction_log` por data para melhor performance em tabelas com grande volume de registros.

### 6.3 Integracao com Elasticsearch

- **Estrutura do Indice**:
```json
{
  "document_id": "uuid",
  "tenant_id": "uuid",
  "content": "texto completo do documento...",
  "metadata": {
    "tipo": "CERTIDAO_NASCIMENTO",
    "livro": "A-001",
    "pagina": 15,
    "data_registro": "2025-01-15",
    "nomes": ["Joao Silva", "Maria Santos"],
    "cpfs": ["123.456.789-00"]
  },
  "created_at": "2025-12-01T14:00:00Z",
  "indexed_at": "2025-12-01T14:00:05Z"
}
```

- **Analisadores**:
  - Texto: `brazilian` analyzer para stemming em portugues
  - Nomes: `name_analyzer` customizado para busca fuzzy
  - CPF/CNPJ/Datas: `keyword` para busca exata

### 6.4 Scores de Confianca

- **Alta (> 0.9)**: Aceita automaticamente
- **Media (0.7-0.9)**: Sugere para revisao (`requires_review = true`)
- **Baixa (< 0.7)**: Requer confirmacao manual obrigatoria

### 6.5 Migracao de Dados

- Para alteracoes em schemas existentes, criar nova versao e migrar documentos gradualmente
- Manter compatibilidade com versoes anteriores durante periodo de transicao
- Log de migracao em `metadata_extraction_log` com tipo 'MIGRATION'

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
