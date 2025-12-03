# Modelo de Dados - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**Banco de Dados:** PostgreSQL + Elasticsearch

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │  search_indices     │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ document_id (FK)    │  │
└─────────────────┘       │ content_vector      │  │
                          │ indexed_at          │  │
                          └─────────────────────┘  │
                                    │               │
                                    │               │
                          ┌─────────┴───────────┐  │
                          │ search_history      │  │
                          ├─────────────────────┤  │
                          │ id (PK)             │  │
                          │ tenant_id (FK)      │<─┘
                          │ user_id (FK)        │
                          │ query_text          │
                          │ results_count       │
                          │ execution_time_ms   │
                          └─────────────────────┘
                                    │
                                    │
                          ┌─────────┴───────────┐
                          │ saved_searches      │
                          ├─────────────────────┤
                          │ id (PK)             │
                          │ tenant_id (FK)      │
                          │ user_id (FK)        │
                          │ name                │
                          │ query_text          │
                          │ notify_enabled      │
                          │ notify_frequency    │
                          └─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: search_indices

**Descricao:** Armazena metadados dos documentos indexados no Elasticsearch para controle e sincronizacao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para o documento indexado |
| document_type | VARCHAR(50) | NAO | - | Tipo do documento (ATO, DOCUMENTO, LIVRO) |
| elasticsearch_id | VARCHAR(255) | NAO | - | ID do documento no Elasticsearch |
| index_name | VARCHAR(100) | NAO | - | Nome do indice no Elasticsearch |
| content_hash | VARCHAR(64) | NAO | - | Hash SHA-256 do conteudo para detectar mudancas |
| fields_indexed | JSONB | NAO | '{}' | Campos que foram indexados |
| indexing_status | VARCHAR(20) | NAO | 'PENDING' | Status: PENDING, INDEXING, INDEXED, FAILED |
| error_message | TEXT | SIM | NULL | Mensagem de erro se indexacao falhou |
| last_sync_at | TIMESTAMP | SIM | NULL | Ultima sincronizacao bem-sucedida |
| indexed_at | TIMESTAMP | SIM | NULL | Data da indexacao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_search_indices_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_search_indices_document | document_id | BTREE | Busca por documento |
| idx_search_indices_elastic_id | elasticsearch_id | BTREE | Busca por ID do Elasticsearch |
| idx_search_indices_status | indexing_status | BTREE | Filtro por status |
| idx_search_indices_type | (tenant_id, document_type) | BTREE | Filtro por tipo de documento |
| idx_search_indices_sync | last_sync_at | BTREE | Identifica docs desatualizados |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_search_indices | PRIMARY KEY | id | Chave primaria |
| fk_search_indices_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_search_indices_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_search_indices_document | UNIQUE | (tenant_id, document_id) | Um documento indexado uma vez por tenant |
| uq_search_indices_elastic | UNIQUE | (elasticsearch_id) | ID unico no Elasticsearch |
| chk_search_indices_status | CHECK | indexing_status IN ('PENDING', 'INDEXING', 'INDEXED', 'FAILED') | Status validos |
| chk_search_indices_type | CHECK | document_type IN ('ATO', 'DOCUMENTO', 'LIVRO', 'PESSOA') | Tipos validos |

---

### 2.2 Tabela: search_history

**Descricao:** Registra historico de buscas realizadas para analytics, sugestoes e auditoria

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para usuario que realizou busca |
| query_text | TEXT | NAO | - | Texto da query digitada |
| query_parsed | JSONB | SIM | NULL | Query parseada (operadores, campos) |
| filters_applied | JSONB | SIM | NULL | Filtros aplicados (tipo, data, etc) |
| results_count | INTEGER | NAO | 0 | Numero de resultados encontrados |
| execution_time_ms | INTEGER | NAO | 0 | Tempo de execucao em milissegundos |
| top_result_id | UUID | SIM | NULL | ID do primeiro resultado |
| result_clicked | BOOLEAN | NAO | false | Usuario clicou em algum resultado |
| clicked_result_id | UUID | SIM | NULL | ID do resultado clicado |
| clicked_position | INTEGER | SIM | NULL | Posicao do resultado clicado (1-N) |
| search_source | VARCHAR(50) | NAO | 'MANUAL' | Origem: MANUAL, AUTOCOMPLETE, SAVED_SEARCH |
| ip_address | VARCHAR(45) | SIM | NULL | IP do cliente (IPv4/IPv6) |
| user_agent | TEXT | SIM | NULL | User agent do navegador |
| session_id | VARCHAR(100) | SIM | NULL | ID da sessao |
| created_at | TIMESTAMP | NAO | NOW() | Data/hora da busca |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_search_history_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_search_history_user | user_id | BTREE | Historico por usuario |
| idx_search_history_created | created_at | BTREE | Ordenacao temporal |
| idx_search_history_query | query_text | GIN | Busca full-text em queries (PostgreSQL FTS) |
| idx_search_history_session | session_id | BTREE | Agregacao por sessao |
| idx_search_history_source | search_source | BTREE | Analytics por origem |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_search_history | PRIMARY KEY | id | Chave primaria |
| fk_search_history_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_search_history_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario |
| chk_search_history_results | CHECK | results_count >= 0 | Resultados nao negativo |
| chk_search_history_time | CHECK | execution_time_ms >= 0 | Tempo nao negativo |
| chk_search_history_position | CHECK | clicked_position > 0 | Posicao valida |
| chk_search_history_source | CHECK | search_source IN ('MANUAL', 'AUTOCOMPLETE', 'SAVED_SEARCH', 'API') | Origem valida |

---

### 2.3 Tabela: saved_searches

**Descricao:** Armazena buscas favoritas dos usuarios para reutilizacao rapida

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para usuario dono da busca |
| name | VARCHAR(200) | NAO | - | Nome amigavel da busca |
| description | TEXT | SIM | NULL | Descricao opcional |
| query_text | TEXT | NAO | - | Query original |
| query_parsed | JSONB | SIM | NULL | Query parseada |
| filters | JSONB | SIM | NULL | Filtros salvos |
| notify_enabled | BOOLEAN | NAO | false | Notificar novos resultados |
| notify_frequency | VARCHAR(20) | SIM | NULL | DIARIA, SEMANAL, MENSAL |
| last_result_count | INTEGER | NAO | 0 | Ultimo numero de resultados |
| last_executed_at | TIMESTAMP | SIM | NULL | Ultima execucao |
| last_notified_at | TIMESTAMP | SIM | NULL | Ultima notificacao enviada |
| execution_count | INTEGER | NAO | 0 | Numero de vezes executada |
| is_shared | BOOLEAN | NAO | false | Compartilhada com outros usuarios |
| shared_with_users | JSONB | SIM | NULL | IDs dos usuarios com acesso |
| display_order | INTEGER | NAO | 0 | Ordem de exibicao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_saved_searches_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_saved_searches_user | user_id | BTREE | Buscas por usuario |
| idx_saved_searches_notify | (notify_enabled, notify_frequency) | BTREE | Job de notificacoes |
| idx_saved_searches_order | (user_id, display_order) | BTREE | Ordenacao customizada |
| idx_saved_searches_name | name | BTREE | Busca por nome |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_saved_searches | PRIMARY KEY | id | Chave primaria |
| fk_saved_searches_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_saved_searches_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario |
| fk_saved_searches_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_saved_searches_name | UNIQUE | (tenant_id, user_id, name) | Nome unico por usuario |
| chk_saved_searches_frequency | CHECK | notify_frequency IN ('DIARIA', 'SEMANAL', 'MENSAL') OR notify_frequency IS NULL | Frequencia valida |
| chk_saved_searches_execution | CHECK | execution_count >= 0 | Contador nao negativo |

---

### 2.4 Tabela: search_suggestions

**Descricao:** Cache de sugestoes populares para autocomplete rapido

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| suggestion_text | VARCHAR(255) | NAO | - | Texto da sugestao |
| suggestion_type | VARCHAR(50) | NAO | 'TERM' | TERM, PHRASE, NAME, FIELD |
| source_field | VARCHAR(100) | SIM | NULL | Campo de origem (nome, numero_registro, etc) |
| frequency | INTEGER | NAO | 1 | Frequencia de uso |
| last_used_at | TIMESTAMP | NAO | NOW() | Ultima vez usado |
| popularity_score | DECIMAL(10,4) | NAO | 0.0 | Score de popularidade (calculado) |
| metadata | JSONB | SIM | NULL | Metadados adicionais |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_search_suggestions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_search_suggestions_text | suggestion_text | BTREE | Busca de prefixo |
| idx_search_suggestions_trigram | suggestion_text | GIN | Busca fuzzy com trigrams |
| idx_search_suggestions_type | (tenant_id, suggestion_type) | BTREE | Filtro por tipo |
| idx_search_suggestions_popularity | popularity_score | BTREE | Ordenacao por popularidade |
| idx_search_suggestions_frequency | frequency | BTREE | Top sugestoes |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_search_suggestions | PRIMARY KEY | id | Chave primaria |
| fk_search_suggestions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| uq_search_suggestions_text | UNIQUE | (tenant_id, suggestion_text, suggestion_type) | Sugestao unica |
| chk_search_suggestions_type | CHECK | suggestion_type IN ('TERM', 'PHRASE', 'NAME', 'FIELD', 'OPERATOR') | Tipo valido |
| chk_search_suggestions_frequency | CHECK | frequency > 0 | Frequencia positiva |

---

### 2.5 Tabela: search_analytics

**Descricao:** Metricas agregadas de busca para dashboard e otimizacao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| date | DATE | NAO | - | Data da metrica |
| metric_type | VARCHAR(50) | NAO | - | Tipo de metrica |
| metric_key | VARCHAR(255) | NAO | - | Chave da metrica (query, termo, etc) |
| metric_value | DECIMAL(15,4) | NAO | 0 | Valor da metrica |
| count | INTEGER | NAO | 0 | Contador de ocorrencias |
| metadata | JSONB | SIM | NULL | Dados adicionais |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_search_analytics_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_search_analytics_date | date | BTREE | Agregacao temporal |
| idx_search_analytics_type | (tenant_id, metric_type) | BTREE | Filtro por tipo |
| idx_search_analytics_key | (tenant_id, metric_type, metric_key) | BTREE | Busca especifica |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_search_analytics | PRIMARY KEY | id | Chave primaria |
| fk_search_analytics_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| uq_search_analytics_daily | UNIQUE | (tenant_id, date, metric_type, metric_key) | Uma metrica por dia |
| chk_search_analytics_type | CHECK | metric_type IN ('QUERY_VOLUME', 'NO_RESULTS', 'SLOW_QUERY', 'TOP_TERM', 'CLICK_THROUGH') | Tipo valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | search_indices | Tenant possui muitos indices |
| tenants | 1:N | search_history | Tenant possui muitos historicos |
| tenants | 1:N | saved_searches | Tenant possui muitas buscas salvas |
| tenants | 1:N | search_suggestions | Tenant possui muitas sugestoes |
| tenants | 1:N | search_analytics | Tenant possui muitas metricas |
| users | 1:N | search_history | Usuario realiza muitas buscas |
| users | 1:N | saved_searches | Usuario salva muitas buscas |
| documents | 1:1 | search_indices | Documento possui um indice |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF030 - Busca Unificada (Google-like)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- Extensoes necessarias
CREATE EXTENSION IF NOT EXISTS pg_trgm;  -- Para busca fuzzy/trigrams
CREATE EXTENSION IF NOT EXISTS btree_gin;  -- Para indices GIN compostos

-- ---------------------------------------------
-- Tabela: search_indices
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_indices (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    document_type VARCHAR(50) NOT NULL,
    elasticsearch_id VARCHAR(255) NOT NULL,
    index_name VARCHAR(100) NOT NULL,
    content_hash VARCHAR(64) NOT NULL,
    fields_indexed JSONB NOT NULL DEFAULT '{}',
    indexing_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    error_message TEXT,
    last_sync_at TIMESTAMP,
    indexed_at TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_search_indices_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_search_indices_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_search_indices_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_search_indices_document
        UNIQUE (tenant_id, document_id),
    CONSTRAINT uq_search_indices_elastic
        UNIQUE (elasticsearch_id),

    -- Check Constraints
    CONSTRAINT chk_search_indices_status
        CHECK (indexing_status IN ('PENDING', 'INDEXING', 'INDEXED', 'FAILED')),
    CONSTRAINT chk_search_indices_type
        CHECK (document_type IN ('ATO', 'DOCUMENTO', 'LIVRO', 'PESSOA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_search_indices_tenant
    ON search_indices(tenant_id);
CREATE INDEX IF NOT EXISTS idx_search_indices_document
    ON search_indices(document_id);
CREATE INDEX IF NOT EXISTS idx_search_indices_elastic_id
    ON search_indices(elasticsearch_id);
CREATE INDEX IF NOT EXISTS idx_search_indices_status
    ON search_indices(indexing_status);
CREATE INDEX IF NOT EXISTS idx_search_indices_type
    ON search_indices(tenant_id, document_type);
CREATE INDEX IF NOT EXISTS idx_search_indices_sync
    ON search_indices(last_sync_at);

-- Comentarios
COMMENT ON TABLE search_indices IS 'Controle de documentos indexados no Elasticsearch';
COMMENT ON COLUMN search_indices.elasticsearch_id IS 'ID do documento no Elasticsearch';
COMMENT ON COLUMN search_indices.content_hash IS 'Hash SHA-256 para detectar alteracoes';
COMMENT ON COLUMN search_indices.fields_indexed IS 'JSON com campos indexados';


-- ---------------------------------------------
-- Tabela: search_history
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    query_text TEXT NOT NULL,
    query_parsed JSONB,
    filters_applied JSONB,
    results_count INTEGER NOT NULL DEFAULT 0,
    execution_time_ms INTEGER NOT NULL DEFAULT 0,
    top_result_id UUID,
    result_clicked BOOLEAN NOT NULL DEFAULT false,
    clicked_result_id UUID,
    clicked_position INTEGER,
    search_source VARCHAR(50) NOT NULL DEFAULT 'MANUAL',
    ip_address VARCHAR(45),
    user_agent TEXT,
    session_id VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_search_history_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_search_history_user
        FOREIGN KEY (user_id) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_search_history_results
        CHECK (results_count >= 0),
    CONSTRAINT chk_search_history_time
        CHECK (execution_time_ms >= 0),
    CONSTRAINT chk_search_history_position
        CHECK (clicked_position > 0),
    CONSTRAINT chk_search_history_source
        CHECK (search_source IN ('MANUAL', 'AUTOCOMPLETE', 'SAVED_SEARCH', 'API'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_search_history_tenant
    ON search_history(tenant_id);
CREATE INDEX IF NOT EXISTS idx_search_history_user
    ON search_history(user_id);
CREATE INDEX IF NOT EXISTS idx_search_history_created
    ON search_history(created_at);
CREATE INDEX IF NOT EXISTS idx_search_history_session
    ON search_history(session_id);
CREATE INDEX IF NOT EXISTS idx_search_history_source
    ON search_history(search_source);

-- Indice GIN para busca full-text em queries
CREATE INDEX IF NOT EXISTS idx_search_history_query
    ON search_history USING GIN (to_tsvector('portuguese', query_text));

-- Comentarios
COMMENT ON TABLE search_history IS 'Historico de buscas realizadas para analytics e auditoria';
COMMENT ON COLUMN search_history.query_parsed IS 'Query parseada com operadores e campos identificados';
COMMENT ON COLUMN search_history.execution_time_ms IS 'Tempo de execucao para monitoramento de performance';


-- ---------------------------------------------
-- Tabela: saved_searches
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS saved_searches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    query_text TEXT NOT NULL,
    query_parsed JSONB,
    filters JSONB,
    notify_enabled BOOLEAN NOT NULL DEFAULT false,
    notify_frequency VARCHAR(20),
    last_result_count INTEGER NOT NULL DEFAULT 0,
    last_executed_at TIMESTAMP,
    last_notified_at TIMESTAMP,
    execution_count INTEGER NOT NULL DEFAULT 0,
    is_shared BOOLEAN NOT NULL DEFAULT false,
    shared_with_users JSONB,
    display_order INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_saved_searches_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_saved_searches_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_saved_searches_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_saved_searches_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_saved_searches_name
        UNIQUE (tenant_id, user_id, name),

    -- Check Constraints
    CONSTRAINT chk_saved_searches_frequency
        CHECK (notify_frequency IN ('DIARIA', 'SEMANAL', 'MENSAL') OR notify_frequency IS NULL),
    CONSTRAINT chk_saved_searches_execution
        CHECK (execution_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_saved_searches_tenant
    ON saved_searches(tenant_id);
CREATE INDEX IF NOT EXISTS idx_saved_searches_user
    ON saved_searches(user_id);
CREATE INDEX IF NOT EXISTS idx_saved_searches_notify
    ON saved_searches(notify_enabled, notify_frequency)
    WHERE notify_enabled = true;
CREATE INDEX IF NOT EXISTS idx_saved_searches_order
    ON saved_searches(user_id, display_order);
CREATE INDEX IF NOT EXISTS idx_saved_searches_name
    ON saved_searches(name);

-- Comentarios
COMMENT ON TABLE saved_searches IS 'Buscas favoritas dos usuarios para reutilizacao';
COMMENT ON COLUMN saved_searches.notify_enabled IS 'Usuario quer ser notificado de novos resultados';
COMMENT ON COLUMN saved_searches.shared_with_users IS 'Array JSON de user_ids com acesso compartilhado';


-- ---------------------------------------------
-- Tabela: search_suggestions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_suggestions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    suggestion_text VARCHAR(255) NOT NULL,
    suggestion_type VARCHAR(50) NOT NULL DEFAULT 'TERM',
    source_field VARCHAR(100),
    frequency INTEGER NOT NULL DEFAULT 1,
    last_used_at TIMESTAMP NOT NULL DEFAULT NOW(),
    popularity_score DECIMAL(10,4) NOT NULL DEFAULT 0.0,
    metadata JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP,

    -- Foreign Keys
    CONSTRAINT fk_search_suggestions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),

    -- Unique Constraints
    CONSTRAINT uq_search_suggestions_text
        UNIQUE (tenant_id, suggestion_text, suggestion_type),

    -- Check Constraints
    CONSTRAINT chk_search_suggestions_type
        CHECK (suggestion_type IN ('TERM', 'PHRASE', 'NAME', 'FIELD', 'OPERATOR')),
    CONSTRAINT chk_search_suggestions_frequency
        CHECK (frequency > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_search_suggestions_tenant
    ON search_suggestions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_search_suggestions_text
    ON search_suggestions(suggestion_text);
CREATE INDEX IF NOT EXISTS idx_search_suggestions_type
    ON search_suggestions(tenant_id, suggestion_type);
CREATE INDEX IF NOT EXISTS idx_search_suggestions_popularity
    ON search_suggestions(popularity_score DESC);
CREATE INDEX IF NOT EXISTS idx_search_suggestions_frequency
    ON search_suggestions(frequency DESC);

-- Indice trigram para busca fuzzy
CREATE INDEX IF NOT EXISTS idx_search_suggestions_trigram
    ON search_suggestions USING GIN (suggestion_text gin_trgm_ops);

-- Comentarios
COMMENT ON TABLE search_suggestions IS 'Cache de sugestoes para autocomplete';
COMMENT ON COLUMN search_suggestions.popularity_score IS 'Score calculado baseado em frequencia e recencia';


-- ---------------------------------------------
-- Tabela: search_analytics
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_analytics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    date DATE NOT NULL,
    metric_type VARCHAR(50) NOT NULL,
    metric_key VARCHAR(255) NOT NULL,
    metric_value DECIMAL(15,4) NOT NULL DEFAULT 0,
    count INTEGER NOT NULL DEFAULT 0,
    metadata JSONB,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_search_analytics_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),

    -- Unique Constraints
    CONSTRAINT uq_search_analytics_daily
        UNIQUE (tenant_id, date, metric_type, metric_key),

    -- Check Constraints
    CONSTRAINT chk_search_analytics_type
        CHECK (metric_type IN ('QUERY_VOLUME', 'NO_RESULTS', 'SLOW_QUERY', 'TOP_TERM', 'CLICK_THROUGH'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_search_analytics_tenant
    ON search_analytics(tenant_id);
CREATE INDEX IF NOT EXISTS idx_search_analytics_date
    ON search_analytics(date);
CREATE INDEX IF NOT EXISTS idx_search_analytics_type
    ON search_analytics(tenant_id, metric_type);
CREATE INDEX IF NOT EXISTS idx_search_analytics_key
    ON search_analytics(tenant_id, metric_type, metric_key);

-- Comentarios
COMMENT ON TABLE search_analytics IS 'Metricas agregadas de busca para dashboard e otimizacao';
COMMENT ON COLUMN search_analytics.metric_type IS 'Tipo de metrica: volume, sem resultados, lentidao, termos populares, etc';
```

---

## 5. Configuracao Elasticsearch

### 5.1 Mapeamento do Indice Principal

```json
{
  "settings": {
    "number_of_shards": 3,
    "number_of_replicas": 1,
    "analysis": {
      "analyzer": {
        "nome_analyzer": {
          "type": "custom",
          "tokenizer": "standard",
          "filter": ["lowercase", "asciifolding", "nome_edge_ngram"]
        },
        "conteudo_analyzer": {
          "type": "custom",
          "tokenizer": "standard",
          "filter": ["lowercase", "asciifolding", "brazilian_stemmer"]
        }
      },
      "filter": {
        "nome_edge_ngram": {
          "type": "edge_ngram",
          "min_gram": 3,
          "max_gram": 20
        },
        "brazilian_stemmer": {
          "type": "stemmer",
          "language": "brazilian"
        }
      }
    }
  },
  "mappings": {
    "properties": {
      "tenant_id": {
        "type": "keyword"
      },
      "document_id": {
        "type": "keyword"
      },
      "document_type": {
        "type": "keyword"
      },
      "nome": {
        "type": "text",
        "analyzer": "nome_analyzer",
        "fields": {
          "keyword": {
            "type": "keyword"
          }
        },
        "boost": 5.0
      },
      "numero_registro": {
        "type": "text",
        "fields": {
          "keyword": {
            "type": "keyword"
          }
        },
        "boost": 4.0
      },
      "conteudo_ocr": {
        "type": "text",
        "analyzer": "conteudo_analyzer",
        "boost": 3.0
      },
      "livro": {
        "type": "text",
        "fields": {
          "keyword": {
            "type": "keyword"
          }
        },
        "boost": 3.0
      },
      "metadados": {
        "type": "object",
        "enabled": true,
        "boost": 2.0
      },
      "tipo_ato": {
        "type": "keyword"
      },
      "data_registro": {
        "type": "date"
      },
      "pagina_inicial": {
        "type": "integer"
      },
      "pagina_final": {
        "type": "integer"
      },
      "cpf": {
        "type": "keyword"
      },
      "cnpj": {
        "type": "keyword"
      },
      "indexed_at": {
        "type": "date"
      }
    }
  }
}
```

---

## 6. Dados Iniciais (Seed)

```sql
-- Metricas iniciais para dashboard vazio
INSERT INTO search_analytics (tenant_id, date, metric_type, metric_key, metric_value, count, created_by)
SELECT
    t.id,
    CURRENT_DATE,
    'QUERY_VOLUME',
    'total',
    0,
    0,
    (SELECT id FROM users WHERE email = 'system@ged.notarial' LIMIT 1)
FROM tenants t
WHERE NOT EXISTS (
    SELECT 1 FROM search_analytics sa
    WHERE sa.tenant_id = t.id
    AND sa.date = CURRENT_DATE
    AND sa.metric_type = 'QUERY_VOLUME'
);
```

---

## 7. Views Analiticas

```sql
-- View para top queries sem resultados (para otimizacao)
CREATE OR REPLACE VIEW v_search_no_results AS
SELECT
    tenant_id,
    query_text,
    COUNT(*) as occurrence_count,
    AVG(execution_time_ms) as avg_time_ms,
    MAX(created_at) as last_occurrence
FROM search_history
WHERE results_count = 0
    AND created_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY tenant_id, query_text
HAVING COUNT(*) >= 3
ORDER BY occurrence_count DESC;

-- View para queries lentas (performance)
CREATE OR REPLACE VIEW v_search_slow_queries AS
SELECT
    tenant_id,
    query_text,
    execution_time_ms,
    results_count,
    created_at,
    user_id
FROM search_history
WHERE execution_time_ms > 3000  -- > 3 segundos
    AND created_at >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY execution_time_ms DESC;

-- View para sugestoes populares
CREATE OR REPLACE VIEW v_search_top_suggestions AS
SELECT
    tenant_id,
    suggestion_text,
    suggestion_type,
    frequency,
    popularity_score,
    last_used_at
FROM search_suggestions
WHERE ativo = true
ORDER BY popularity_score DESC, frequency DESC
LIMIT 100;

-- View para click-through rate
CREATE OR REPLACE VIEW v_search_ctr AS
SELECT
    tenant_id,
    DATE_TRUNC('day', created_at) as date,
    COUNT(*) as total_searches,
    SUM(CASE WHEN result_clicked THEN 1 ELSE 0 END) as clicked_searches,
    ROUND(
        100.0 * SUM(CASE WHEN result_clicked THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) as ctr_percentage
FROM search_history
WHERE created_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY tenant_id, DATE_TRUNC('day', created_at)
ORDER BY date DESC;
```

---

## 8. Funcoes e Triggers

```sql
-- Funcao para atualizar popularity_score de sugestoes
CREATE OR REPLACE FUNCTION update_suggestion_popularity()
RETURNS TRIGGER AS $$
BEGIN
    -- Score = (frequency * 0.7) + (days_since_last_use * -0.3)
    NEW.popularity_score :=
        (NEW.frequency * 0.7) +
        (EXTRACT(EPOCH FROM (NOW() - NEW.last_used_at)) / 86400 * -0.3);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_suggestion_popularity
BEFORE UPDATE ON search_suggestions
FOR EACH ROW
WHEN (OLD.frequency IS DISTINCT FROM NEW.frequency OR OLD.last_used_at IS DISTINCT FROM NEW.last_used_at)
EXECUTE FUNCTION update_suggestion_popularity();

-- Funcao para registrar metricas diarias automaticamente
CREATE OR REPLACE FUNCTION aggregate_daily_search_metrics()
RETURNS void AS $$
BEGIN
    -- Volume de queries
    INSERT INTO search_analytics (tenant_id, date, metric_type, metric_key, metric_value, count)
    SELECT
        tenant_id,
        CURRENT_DATE - INTERVAL '1 day',
        'QUERY_VOLUME',
        'total',
        COUNT(*),
        COUNT(*)
    FROM search_history
    WHERE DATE(created_at) = CURRENT_DATE - INTERVAL '1 day'
    GROUP BY tenant_id
    ON CONFLICT (tenant_id, date, metric_type, metric_key)
    DO UPDATE SET
        metric_value = EXCLUDED.metric_value,
        count = EXCLUDED.count;

    -- Queries sem resultados
    INSERT INTO search_analytics (tenant_id, date, metric_type, metric_key, metric_value, count)
    SELECT
        tenant_id,
        CURRENT_DATE - INTERVAL '1 day',
        'NO_RESULTS',
        'total',
        COUNT(*),
        COUNT(*)
    FROM search_history
    WHERE DATE(created_at) = CURRENT_DATE - INTERVAL '1 day'
        AND results_count = 0
    GROUP BY tenant_id
    ON CONFLICT (tenant_id, date, metric_type, metric_key)
    DO UPDATE SET
        metric_value = EXCLUDED.metric_value,
        count = EXCLUDED.count;
END;
$$ LANGUAGE plpgsql;

-- Executar diariamente via cron job ou scheduler
-- SELECT aggregate_daily_search_metrics();
```

---

## 9. Observacoes

### 9.1 Decisoes de Modelagem

- **Elasticsearch + PostgreSQL Hibrido:** Elasticsearch para busca full-text de alta performance, PostgreSQL para controle, historico e analytics
- **Tabela search_indices:** Rastreia sincronizacao entre PostgreSQL e Elasticsearch, permite identificar documentos desatualizados
- **JSONB para Queries Parseadas:** Flexibilidade para armazenar estruturas complexas de queries com operadores
- **Trigrams (pg_trgm):** Habilita busca fuzzy e autocomplete diretamente no PostgreSQL para sugestoes
- **Multi-tenancy:** Todas as tabelas possuem tenant_id com indices para isolamento e performance

### 9.2 Performance

- **Indices GIN:** Para busca full-text em queries (search_history) e trigrams (search_suggestions)
- **Indices Parciais:** Em saved_searches.notify_enabled para otimizar job de notificacoes
- **Particionamento Futuro:** search_history pode ser particionada por mes/ano quando crescer muito
- **Cache de Sugestoes:** search_suggestions atua como cache pre-calculado para autocomplete rapido

### 9.3 Analytics

- **search_analytics:** Pre-agrega metricas diarias para dashboards performaticos
- **Views Materializadas (futuro):** Podem ser criadas para relatorios pesados
- **Click-through Rate:** Rastreamento de cliques para medir relevancia dos resultados

### 9.4 Elasticsearch

- **Sharding:** 3 shards para distribuir carga
- **Replicacao:** 1 replica para alta disponibilidade
- **Analyzers Customizados:** nome_analyzer com edge ngrams para autocomplete, conteudo_analyzer com stemming portugues
- **Boosting:** Campos priorizados (nome 5x, numero_registro 4x, conteudo 3x)

### 9.5 Seguranca e LGPD

- **Anonimizacao:** IP e user_agent podem ser mascarados ou removidos apos periodo de retencao
- **Retencao:** search_history pode ter politica de retencao (ex: 90 dias) com purge automatico
- **Auditoria:** created_by e updated_by em todas as tabelas modificaveis

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial com PostgreSQL + Elasticsearch |
