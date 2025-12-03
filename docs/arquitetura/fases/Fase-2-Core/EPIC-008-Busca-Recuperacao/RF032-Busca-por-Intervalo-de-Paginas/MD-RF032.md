# Modelo de Dados - RF032

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF032 - Busca por Intervalo de Paginas
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │  document_pages     │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ document_id (FK)    │  │
└─────────────────┘       │ page_number         │  │
                          │ sheet_number        │  │
                          │ side               │  │
                          │ is_blank            │  │
                          │ is_digitized        │  │
                          │ image_path          │  │
                          └─────────────────────┘  │
                                        │          │
                                        │          │
                              ┌─────────┴──────┐   │
                              │ page_bookmarks │   │
                              ├────────────────┤   │
                              │ id (PK)        │   │
                              │ tenant_id (FK) │<──┘
                              │ book_id (FK)   │
                              │ page_number    │
                              │ user_id (FK)   │
                              │ description    │
                              └────────────────┘
                                        │
                              ┌─────────┴──────────┐
                              │ page_navigation    │
                              ├────────────────────┤
                              │ id (PK)            │
                              │ tenant_id (FK)     │
                              │ user_id (FK)       │
                              │ book_id (FK)       │
                              │ page_number        │
                              │ viewed_at          │
                              └────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: document_pages

**Descricao:** Indexacao de todas as paginas de documentos nos livros, permitindo busca e navegacao por numero de pagina, folha e face (frente/verso).

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents |
| book_id | UUID | NAO | - | FK para books |
| page_number | INTEGER | NAO | - | Numero sequencial da pagina no livro |
| sheet_number | INTEGER | NAO | - | Numero da folha fisica |
| side | VARCHAR(10) | NAO | - | Face da folha (FRENTE, VERSO) |
| is_blank | BOOLEAN | NAO | false | Indica se pagina esta em branco |
| is_digitized | BOOLEAN | NAO | false | Indica se pagina foi digitalizada |
| image_path | VARCHAR(500) | SIM | NULL | Caminho da imagem digitalizada |
| image_size_bytes | BIGINT | SIM | NULL | Tamanho da imagem em bytes |
| ocr_text | TEXT | SIM | NULL | Texto extraido por OCR |
| ocr_confidence | DECIMAL(5,2) | SIM | NULL | Nivel de confianca do OCR (0-100) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_docpages_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_docpages_document | document_id | BTREE | Busca por documento |
| idx_docpages_book | book_id | BTREE | Busca por livro |
| idx_docpages_page_number | (book_id, page_number) | BTREE | Busca por numero de pagina |
| idx_docpages_sheet | (book_id, sheet_number) | BTREE | Busca por folha |
| idx_docpages_blank | is_blank | BTREE | Filtro de paginas em branco |
| idx_docpages_digitized | is_digitized | BTREE | Filtro de paginas digitalizadas |
| idx_docpages_ocr_text | ocr_text | GIN | Busca full-text em OCR |
| idx_docpages_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_document_pages | PRIMARY KEY | id | Chave primaria |
| fk_docpages_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_docpages_document | FOREIGN KEY | document_id REFERENCES documents(id) | Relacionamento com documento |
| fk_docpages_book | FOREIGN KEY | book_id REFERENCES books(id) | Relacionamento com livro |
| fk_docpages_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_docpages_page | UNIQUE | (tenant_id, book_id, page_number) | Numero de pagina unico por livro |
| uq_docpages_sheet_side | UNIQUE | (tenant_id, book_id, sheet_number, side) | Face unica por folha |
| chk_docpages_page_num | CHECK | page_number > 0 | Numero de pagina positivo |
| chk_docpages_sheet_num | CHECK | sheet_number > 0 | Numero de folha positivo |
| chk_docpages_side | CHECK | side IN ('FRENTE', 'VERSO') | Face valida |
| chk_docpages_ocr_conf | CHECK | ocr_confidence >= 0 AND ocr_confidence <= 100 | Confianca valida |

---

### 2.2 Tabela: page_bookmarks

**Descricao:** Marcadores personalizados de paginas criados pelos usuarios para facilitar navegacao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| book_id | UUID | NAO | - | FK para books |
| page_number | INTEGER | NAO | - | Numero da pagina marcada |
| user_id | UUID | NAO | - | FK para users - usuario que criou |
| description | VARCHAR(200) | NAO | - | Descricao do marcador |
| color | VARCHAR(20) | SIM | 'yellow' | Cor do marcador |
| icon | VARCHAR(50) | SIM | 'star' | Icone do marcador |
| is_shared | BOOLEAN | NAO | false | Marcador compartilhado com equipe |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_bookmarks_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_bookmarks_book | book_id | BTREE | Marcadores por livro |
| idx_bookmarks_user | user_id | BTREE | Marcadores por usuario |
| idx_bookmarks_page | (book_id, page_number) | BTREE | Busca por pagina |
| idx_bookmarks_shared | is_shared | BTREE | Filtro de marcadores compartilhados |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_page_bookmarks | PRIMARY KEY | id | Chave primaria |
| fk_bookmarks_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_bookmarks_book | FOREIGN KEY | book_id REFERENCES books(id) | Relacionamento com livro |
| fk_bookmarks_user | FOREIGN KEY | user_id REFERENCES users(id) | Relacionamento com usuario |
| fk_bookmarks_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_bookmarks_user_page | UNIQUE | (tenant_id, user_id, book_id, page_number, description) | Marcador unico |
| chk_bookmarks_page_num | CHECK | page_number > 0 | Numero de pagina positivo |

---

### 2.3 Tabela: page_navigation_history

**Descricao:** Historico de navegacao de paginas pelos usuarios para analytics e facilitar retorno a paginas visitadas.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para users |
| book_id | UUID | NAO | - | FK para books |
| page_number | INTEGER | NAO | - | Numero da pagina visualizada |
| document_id | UUID | SIM | NULL | FK para documents (se aplicavel) |
| navigation_type | VARCHAR(20) | NAO | - | Tipo de navegacao (SEARCH, SEQUENTIAL, JUMP, BOOKMARK) |
| viewed_at | TIMESTAMP | NAO | NOW() | Data/hora da visualizacao |
| duration_seconds | INTEGER | SIM | NULL | Tempo de permanencia na pagina |
| session_id | VARCHAR(100) | SIM | NULL | ID da sessao do usuario |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_navhist_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_navhist_user | user_id | BTREE | Historico por usuario |
| idx_navhist_book | book_id | BTREE | Historico por livro |
| idx_navhist_page | (book_id, page_number) | BTREE | Historico por pagina |
| idx_navhist_viewed | viewed_at | BTREE | Ordenacao temporal |
| idx_navhist_session | session_id | BTREE | Agrupamento por sessao |
| idx_navhist_type | navigation_type | BTREE | Filtro por tipo |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_page_navigation_history | PRIMARY KEY | id | Chave primaria |
| fk_navhist_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_navhist_user | FOREIGN KEY | user_id REFERENCES users(id) | Relacionamento com usuario |
| fk_navhist_book | FOREIGN KEY | book_id REFERENCES books(id) | Relacionamento com livro |
| fk_navhist_document | FOREIGN KEY | document_id REFERENCES documents(id) | Relacionamento com documento |
| fk_navhist_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_navhist_page_num | CHECK | page_number > 0 | Numero de pagina positivo |
| chk_navhist_duration | CHECK | duration_seconds >= 0 | Duracao valida |
| chk_navhist_type | CHECK | navigation_type IN ('SEARCH', 'SEQUENTIAL', 'JUMP', 'BOOKMARK') | Tipo valido |

---

### 2.4 Tabela: page_range_searches

**Descricao:** Cache de buscas por intervalo de paginas para otimizar consultas repetidas.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| book_id | UUID | NAO | - | FK para books |
| page_start | INTEGER | NAO | - | Pagina inicial do intervalo |
| page_end | INTEGER | NAO | - | Pagina final do intervalo |
| total_pages | INTEGER | NAO | - | Total de paginas no intervalo |
| total_documents | INTEGER | NAO | - | Total de documentos encontrados |
| total_blank_pages | INTEGER | NAO | 0 | Total de paginas em branco |
| search_hash | VARCHAR(64) | NAO | - | Hash MD5 dos parametros de busca |
| result_json | JSONB | SIM | NULL | Resultado serializado da busca |
| hits | INTEGER | NAO | 0 | Numero de vezes que cache foi usado |
| last_hit_at | TIMESTAMP | SIM | NULL | Ultima vez que cache foi usado |
| expires_at | TIMESTAMP | SIM | NULL | Data de expiracao do cache |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_rangesearch_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_rangesearch_book | book_id | BTREE | Busca por livro |
| idx_rangesearch_hash | search_hash | HASH | Busca rapida por hash |
| idx_rangesearch_range | (book_id, page_start, page_end) | BTREE | Busca por intervalo |
| idx_rangesearch_expires | expires_at | BTREE | Limpeza de cache expirado |
| idx_rangesearch_result | result_json | GIN | Busca em JSON |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_page_range_searches | PRIMARY KEY | id | Chave primaria |
| fk_rangesearch_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_rangesearch_book | FOREIGN KEY | book_id REFERENCES books(id) | Relacionamento com livro |
| fk_rangesearch_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_rangesearch_hash | UNIQUE | (tenant_id, search_hash) | Hash unico por tenant |
| chk_rangesearch_pages | CHECK | page_start <= page_end | Intervalo valido |
| chk_rangesearch_total | CHECK | total_pages > 0 | Total positivo |
| chk_rangesearch_hits | CHECK | hits >= 0 | Hits valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | document_pages | Tenant possui muitas paginas |
| books | 1:N | document_pages | Livro possui muitas paginas |
| documents | 1:N | document_pages | Documento pode ter multiplas paginas |
| users | 1:N | document_pages | Usuario cria/atualiza paginas |
| tenants | 1:N | page_bookmarks | Tenant possui muitos marcadores |
| books | 1:N | page_bookmarks | Livro possui muitos marcadores |
| users | 1:N | page_bookmarks | Usuario cria marcadores |
| tenants | 1:N | page_navigation_history | Tenant possui muitos historicos |
| users | 1:N | page_navigation_history | Usuario possui historico de navegacao |
| books | 1:N | page_navigation_history | Livro possui historico de acessos |
| tenants | 1:N | page_range_searches | Tenant possui cache de buscas |
| books | 1:N | page_range_searches | Livro possui cache de buscas |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF032 - Busca por Intervalo de Paginas
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: document_pages
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS document_pages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    book_id UUID NOT NULL,
    page_number INTEGER NOT NULL,
    sheet_number INTEGER NOT NULL,
    side VARCHAR(10) NOT NULL,
    is_blank BOOLEAN NOT NULL DEFAULT false,
    is_digitized BOOLEAN NOT NULL DEFAULT false,
    image_path VARCHAR(500),
    image_size_bytes BIGINT,
    ocr_text TEXT,
    ocr_confidence DECIMAL(5,2),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_docpages_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_docpages_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_docpages_book
        FOREIGN KEY (book_id) REFERENCES books(id),
    CONSTRAINT fk_docpages_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_docpages_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_docpages_page
        UNIQUE (tenant_id, book_id, page_number),
    CONSTRAINT uq_docpages_sheet_side
        UNIQUE (tenant_id, book_id, sheet_number, side),

    -- Check Constraints
    CONSTRAINT chk_docpages_page_num
        CHECK (page_number > 0),
    CONSTRAINT chk_docpages_sheet_num
        CHECK (sheet_number > 0),
    CONSTRAINT chk_docpages_side
        CHECK (side IN ('FRENTE', 'VERSO')),
    CONSTRAINT chk_docpages_ocr_conf
        CHECK (ocr_confidence >= 0 AND ocr_confidence <= 100)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_docpages_tenant
    ON document_pages(tenant_id);
CREATE INDEX IF NOT EXISTS idx_docpages_document
    ON document_pages(document_id);
CREATE INDEX IF NOT EXISTS idx_docpages_book
    ON document_pages(book_id);
CREATE INDEX IF NOT EXISTS idx_docpages_page_number
    ON document_pages(book_id, page_number);
CREATE INDEX IF NOT EXISTS idx_docpages_sheet
    ON document_pages(book_id, sheet_number);
CREATE INDEX IF NOT EXISTS idx_docpages_blank
    ON document_pages(is_blank);
CREATE INDEX IF NOT EXISTS idx_docpages_digitized
    ON document_pages(is_digitized);
CREATE INDEX IF NOT EXISTS idx_docpages_ocr_text
    ON document_pages USING GIN(to_tsvector('portuguese', ocr_text));
CREATE INDEX IF NOT EXISTS idx_docpages_created
    ON document_pages(created_at);
CREATE INDEX IF NOT EXISTS idx_docpages_ativo
    ON document_pages(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE document_pages IS 'Indexacao de todas as paginas de documentos nos livros';
COMMENT ON COLUMN document_pages.id IS 'Identificador unico';
COMMENT ON COLUMN document_pages.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN document_pages.document_id IS 'Documento associado a pagina';
COMMENT ON COLUMN document_pages.book_id IS 'Livro que contem a pagina';
COMMENT ON COLUMN document_pages.page_number IS 'Numero sequencial da pagina no livro';
COMMENT ON COLUMN document_pages.sheet_number IS 'Numero da folha fisica';
COMMENT ON COLUMN document_pages.side IS 'Face da folha (FRENTE, VERSO)';
COMMENT ON COLUMN document_pages.is_blank IS 'Indica se pagina esta em branco';
COMMENT ON COLUMN document_pages.is_digitized IS 'Indica se pagina foi digitalizada';
COMMENT ON COLUMN document_pages.ocr_text IS 'Texto extraido por OCR para busca';


-- ---------------------------------------------
-- Tabela: page_bookmarks
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS page_bookmarks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    book_id UUID NOT NULL,
    page_number INTEGER NOT NULL,
    user_id UUID NOT NULL,
    description VARCHAR(200) NOT NULL,
    color VARCHAR(20) DEFAULT 'yellow',
    icon VARCHAR(50) DEFAULT 'star',
    is_shared BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_bookmarks_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_bookmarks_book
        FOREIGN KEY (book_id) REFERENCES books(id),
    CONSTRAINT fk_bookmarks_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_bookmarks_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_bookmarks_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_bookmarks_user_page
        UNIQUE (tenant_id, user_id, book_id, page_number, description),

    -- Check Constraints
    CONSTRAINT chk_bookmarks_page_num
        CHECK (page_number > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_bookmarks_tenant
    ON page_bookmarks(tenant_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_book
    ON page_bookmarks(book_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_user
    ON page_bookmarks(user_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_page
    ON page_bookmarks(book_id, page_number);
CREATE INDEX IF NOT EXISTS idx_bookmarks_shared
    ON page_bookmarks(is_shared);
CREATE INDEX IF NOT EXISTS idx_bookmarks_ativo
    ON page_bookmarks(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE page_bookmarks IS 'Marcadores personalizados de paginas criados pelos usuarios';
COMMENT ON COLUMN page_bookmarks.id IS 'Identificador unico';
COMMENT ON COLUMN page_bookmarks.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN page_bookmarks.page_number IS 'Numero da pagina marcada';
COMMENT ON COLUMN page_bookmarks.description IS 'Descricao do marcador';
COMMENT ON COLUMN page_bookmarks.is_shared IS 'Marcador compartilhado com equipe';


-- ---------------------------------------------
-- Tabela: page_navigation_history
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS page_navigation_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    book_id UUID NOT NULL,
    page_number INTEGER NOT NULL,
    document_id UUID,
    navigation_type VARCHAR(20) NOT NULL,
    viewed_at TIMESTAMP NOT NULL DEFAULT NOW(),
    duration_seconds INTEGER,
    session_id VARCHAR(100),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_navhist_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_navhist_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_navhist_book
        FOREIGN KEY (book_id) REFERENCES books(id),
    CONSTRAINT fk_navhist_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_navhist_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_navhist_page_num
        CHECK (page_number > 0),
    CONSTRAINT chk_navhist_duration
        CHECK (duration_seconds >= 0),
    CONSTRAINT chk_navhist_type
        CHECK (navigation_type IN ('SEARCH', 'SEQUENTIAL', 'JUMP', 'BOOKMARK'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_navhist_tenant
    ON page_navigation_history(tenant_id);
CREATE INDEX IF NOT EXISTS idx_navhist_user
    ON page_navigation_history(user_id);
CREATE INDEX IF NOT EXISTS idx_navhist_book
    ON page_navigation_history(book_id);
CREATE INDEX IF NOT EXISTS idx_navhist_page
    ON page_navigation_history(book_id, page_number);
CREATE INDEX IF NOT EXISTS idx_navhist_viewed
    ON page_navigation_history(viewed_at);
CREATE INDEX IF NOT EXISTS idx_navhist_session
    ON page_navigation_history(session_id);
CREATE INDEX IF NOT EXISTS idx_navhist_type
    ON page_navigation_history(navigation_type);
CREATE INDEX IF NOT EXISTS idx_navhist_ativo
    ON page_navigation_history(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE page_navigation_history IS 'Historico de navegacao de paginas pelos usuarios';
COMMENT ON COLUMN page_navigation_history.id IS 'Identificador unico';
COMMENT ON COLUMN page_navigation_history.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN page_navigation_history.navigation_type IS 'Tipo de navegacao (SEARCH, SEQUENTIAL, JUMP, BOOKMARK)';
COMMENT ON COLUMN page_navigation_history.viewed_at IS 'Data/hora da visualizacao';
COMMENT ON COLUMN page_navigation_history.duration_seconds IS 'Tempo de permanencia na pagina';


-- ---------------------------------------------
-- Tabela: page_range_searches
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS page_range_searches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    book_id UUID NOT NULL,
    page_start INTEGER NOT NULL,
    page_end INTEGER NOT NULL,
    total_pages INTEGER NOT NULL,
    total_documents INTEGER NOT NULL,
    total_blank_pages INTEGER NOT NULL DEFAULT 0,
    search_hash VARCHAR(64) NOT NULL,
    result_json JSONB,
    hits INTEGER NOT NULL DEFAULT 0,
    last_hit_at TIMESTAMP,
    expires_at TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_rangesearch_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_rangesearch_book
        FOREIGN KEY (book_id) REFERENCES books(id),
    CONSTRAINT fk_rangesearch_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_rangesearch_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_rangesearch_hash
        UNIQUE (tenant_id, search_hash),

    -- Check Constraints
    CONSTRAINT chk_rangesearch_pages
        CHECK (page_start <= page_end),
    CONSTRAINT chk_rangesearch_total
        CHECK (total_pages > 0),
    CONSTRAINT chk_rangesearch_hits
        CHECK (hits >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_rangesearch_tenant
    ON page_range_searches(tenant_id);
CREATE INDEX IF NOT EXISTS idx_rangesearch_book
    ON page_range_searches(book_id);
CREATE INDEX IF NOT EXISTS idx_rangesearch_hash
    ON page_range_searches USING HASH(search_hash);
CREATE INDEX IF NOT EXISTS idx_rangesearch_range
    ON page_range_searches(book_id, page_start, page_end);
CREATE INDEX IF NOT EXISTS idx_rangesearch_expires
    ON page_range_searches(expires_at);
CREATE INDEX IF NOT EXISTS idx_rangesearch_result
    ON page_range_searches USING GIN(result_json);
CREATE INDEX IF NOT EXISTS idx_rangesearch_ativo
    ON page_range_searches(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE page_range_searches IS 'Cache de buscas por intervalo de paginas para otimizar consultas repetidas';
COMMENT ON COLUMN page_range_searches.id IS 'Identificador unico';
COMMENT ON COLUMN page_range_searches.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN page_range_searches.search_hash IS 'Hash MD5 dos parametros de busca';
COMMENT ON COLUMN page_range_searches.result_json IS 'Resultado serializado da busca';
COMMENT ON COLUMN page_range_searches.hits IS 'Numero de vezes que cache foi usado';
COMMENT ON COLUMN page_range_searches.expires_at IS 'Data de expiracao do cache';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para estas tabelas.
-- Os dados serao criados dinamicamente conforme:
-- - Digitalizacao de documentos (document_pages)
-- - Criacao de marcadores pelos usuarios (page_bookmarks)
-- - Navegacao pelos usuarios (page_navigation_history)
-- - Execucao de buscas (page_range_searches)
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **document_pages**: Indexacao completa de paginas permitindo busca por numero, folha e face (frente/verso). Suporta modo duplex e identifica paginas em branco.

- **OCR Integration**: Campo `ocr_text` com indice GIN para busca full-text, permitindo busca por conteudo dentro das paginas digitalizadas.

- **page_bookmarks**: Marcadores personalizados por usuario com suporte a compartilhamento de equipe, cores e icones para melhor organizacao visual.

- **page_navigation_history**: Historico completo de navegacao para analytics e facilitar retorno a paginas visitadas. Inclui tipo de navegacao para entender comportamento do usuario.

- **page_range_searches**: Cache de resultados de buscas por intervalo com hash para identificacao rapida e mecanismo de expiracao.

### Consideracoes de Performance

- Indices compostos em (book_id, page_number) e (book_id, sheet_number) para otimizar buscas frequentes
- Indice GIN em ocr_text para busca full-text eficiente
- Cache de buscas por intervalo com hash para evitar reprocessamento
- Indice HASH em search_hash para lookup O(1) em cache
- Indices parciais em campos booleanos (ativo = true) para reduzir tamanho
- JSONB para armazenamento flexivel de resultados de busca com indice GIN

### Notas sobre Migracao de Dados

- Ao migrar documentos existentes, sera necessario criar registros em document_pages para cada pagina digitalizada
- Calcular sheet_number e side baseado no modo do livro (simplex/duplex)
- Popular is_digitized baseado na existencia de image_path
- Executar OCR em batch para popular ocr_text de documentos ja digitalizados
- Historico de navegacao pode ser importado de logs de acesso se disponivel

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
