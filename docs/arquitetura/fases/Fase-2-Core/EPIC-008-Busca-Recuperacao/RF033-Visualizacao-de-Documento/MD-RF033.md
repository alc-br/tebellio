# Modelo de Dados - RF033

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF033 - Visualizacao de Documento
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────────┐
│    tenants      │       │  document_view_sessions  │
├─────────────────┤       ├──────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                  │
│ nome            │  │    │ tenant_id (FK)           │──┐
│ ...             │  └───>│ document_id (FK)         │  │
└─────────────────┘       │ user_id (FK)             │  │
                          │ session_token            │  │
                          │ started_at               │  │
                          │ ended_at                 │  │
                          │ total_duration_seconds   │  │
                          │ pages_viewed             │  │
                          │ zoom_level               │  │
                          │ view_mode                │  │
                          └──────────────────────────┘  │
                                       │                │
                                       │                │
                         ┌─────────────┴─────────┐      │
                         │  view_annotations     │      │
                         ├───────────────────────┤      │
                         │ id (PK)               │      │
                         │ tenant_id (FK)        │<─────┘
                         │ session_id (FK)       │
                         │ document_id (FK)      │
                         │ user_id (FK)          │
                         │ annotation_type       │
                         │ page_number           │
                         │ position_x            │
                         │ position_y            │
                         │ width                 │
                         │ height                │
                         │ content               │
                         │ color                 │
                         └───────────────────────┘
                                       │
                         ┌─────────────┴─────────┐
                         │  view_bookmarks       │
                         ├───────────────────────┤
                         │ id (PK)               │
                         │ tenant_id (FK)        │
                         │ document_id (FK)      │
                         │ user_id (FK)          │
                         │ page_number           │
                         │ label                 │
                         │ notes                 │
                         └───────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: document_view_sessions

**Descricao:** Registra sessoes de visualizacao de documentos para auditoria e analytics

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| document_id | UUID | NAO | - | FK para documents - documento visualizado |
| user_id | UUID | NAO | - | FK para users - usuario que visualizou |
| session_token | VARCHAR(100) | NAO | - | Token unico da sessao de visualizacao |
| started_at | TIMESTAMP | NAO | NOW() | Data/hora de inicio da visualizacao |
| ended_at | TIMESTAMP | SIM | NULL | Data/hora de fim da visualizacao |
| total_duration_seconds | INTEGER | SIM | NULL | Duracao total da sessao em segundos |
| pages_viewed | JSONB | SIM | NULL | Array de paginas visualizadas com timestamps |
| zoom_level | VARCHAR(20) | SIM | '100%' | Nivel de zoom utilizado |
| view_mode | VARCHAR(50) | SIM | 'single' | Modo de visualizacao (single, tela_cheia, comparacao) |
| device_info | JSONB | SIM | NULL | Informacoes do dispositivo/navegador |
| ip_address | VARCHAR(45) | SIM | NULL | Endereco IP da sessao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_view_sessions_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_view_sessions_document | document_id | BTREE | Busca por documento |
| idx_view_sessions_user | user_id | BTREE | Busca por usuario |
| idx_view_sessions_started | started_at | BTREE | Performance em ordenacao temporal |
| idx_view_sessions_token | session_token | BTREE | Busca rapida por token |
| idx_view_sessions_composite | (tenant_id, document_id, user_id) | BTREE | Queries combinadas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_view_sessions | PRIMARY KEY | id | Chave primaria |
| fk_view_sessions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_view_sessions_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento visualizado |
| fk_view_sessions_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario |
| fk_view_sessions_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_view_sessions_token | UNIQUE | (tenant_id, session_token) | Token unico por tenant |
| chk_view_sessions_duration | CHECK | total_duration_seconds >= 0 | Duracao nao negativa |
| chk_view_sessions_dates | CHECK | ended_at IS NULL OR ended_at >= started_at | Data fim maior que inicio |

---

### 2.2 Tabela: view_annotations

**Descricao:** Armazena anotacoes e marcacoes feitas pelo usuario durante visualizacao de documentos

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| session_id | UUID | SIM | NULL | FK para document_view_sessions - sessao onde foi criada |
| document_id | UUID | NAO | - | FK para documents - documento anotado |
| user_id | UUID | NAO | - | FK para users - usuario que criou anotacao |
| annotation_type | VARCHAR(50) | NAO | - | Tipo: highlight, note, drawing, text |
| page_number | INTEGER | NAO | - | Numero da pagina anotada |
| position_x | DECIMAL(10,4) | SIM | NULL | Posicao X (percentual) |
| position_y | DECIMAL(10,4) | SIM | NULL | Posicao Y (percentual) |
| width | DECIMAL(10,4) | SIM | NULL | Largura (percentual) |
| height | DECIMAL(10,4) | SIM | NULL | Altura (percentual) |
| content | TEXT | SIM | NULL | Conteudo da anotacao (texto ou dados) |
| color | VARCHAR(20) | SIM | '#FFFF00' | Cor da anotacao (hexadecimal) |
| is_private | BOOLEAN | NAO | true | Se anotacao e privada ou compartilhada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_annotations_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_annotations_document | document_id | BTREE | Busca por documento |
| idx_annotations_user | user_id | BTREE | Busca por usuario |
| idx_annotations_session | session_id | BTREE | Busca por sessao |
| idx_annotations_page | page_number | BTREE | Busca por pagina |
| idx_annotations_type | annotation_type | BTREE | Filtro por tipo |
| idx_annotations_composite | (tenant_id, document_id, user_id) | BTREE | Queries combinadas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_annotations | PRIMARY KEY | id | Chave primaria |
| fk_annotations_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_annotations_session | FOREIGN KEY | session_id REFERENCES document_view_sessions(id) | Sessao de visualizacao |
| fk_annotations_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento |
| fk_annotations_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario |
| fk_annotations_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_annotations_page | CHECK | page_number > 0 | Pagina positiva |
| chk_annotations_position_x | CHECK | position_x >= 0 AND position_x <= 100 | Posicao X valida |
| chk_annotations_position_y | CHECK | position_y >= 0 AND position_y <= 100 | Posicao Y valida |
| chk_annotations_type | CHECK | annotation_type IN ('highlight', 'note', 'drawing', 'text', 'marker') | Tipo valido |

---

### 2.3 Tabela: view_bookmarks

**Descricao:** Marcadores/favoritos de paginas de documentos criados pelos usuarios

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| document_id | UUID | NAO | - | FK para documents - documento marcado |
| user_id | UUID | NAO | - | FK para users - usuario dono do marcador |
| page_number | INTEGER | NAO | - | Numero da pagina marcada |
| label | VARCHAR(200) | NAO | - | Rotulo/nome do marcador |
| notes | TEXT | SIM | NULL | Anotacoes sobre o marcador |
| color | VARCHAR(20) | SIM | '#0066CC' | Cor do marcador |
| sort_order | INTEGER | SIM | 0 | Ordem de exibicao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_bookmarks_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_bookmarks_document | document_id | BTREE | Busca por documento |
| idx_bookmarks_user | user_id | BTREE | Busca por usuario |
| idx_bookmarks_page | page_number | BTREE | Busca por pagina |
| idx_bookmarks_composite | (tenant_id, document_id, user_id) | BTREE | Queries combinadas |
| idx_bookmarks_sort | (user_id, sort_order) | BTREE | Ordenacao personalizada |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_bookmarks | PRIMARY KEY | id | Chave primaria |
| fk_bookmarks_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_bookmarks_document | FOREIGN KEY | document_id REFERENCES documents(id) | Documento |
| fk_bookmarks_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario |
| fk_bookmarks_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_bookmarks_page | UNIQUE | (tenant_id, document_id, user_id, page_number) | Um marcador por usuario/documento/pagina |
| chk_bookmarks_page | CHECK | page_number > 0 | Pagina positiva |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | document_view_sessions | Tenant possui muitas sessoes de visualizacao |
| tenants | 1:N | view_annotations | Tenant possui muitas anotacoes |
| tenants | 1:N | view_bookmarks | Tenant possui muitos marcadores |
| documents | 1:N | document_view_sessions | Documento possui muitas sessoes de visualizacao |
| documents | 1:N | view_annotations | Documento possui muitas anotacoes |
| documents | 1:N | view_bookmarks | Documento possui muitos marcadores |
| users | 1:N | document_view_sessions | Usuario possui muitas sessoes de visualizacao |
| users | 1:N | view_annotations | Usuario cria muitas anotacoes |
| users | 1:N | view_bookmarks | Usuario cria muitos marcadores |
| document_view_sessions | 1:N | view_annotations | Sessao pode ter muitas anotacoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF033 - Visualizacao de Documento
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: document_view_sessions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS document_view_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    user_id UUID NOT NULL,
    session_token VARCHAR(100) NOT NULL,
    started_at TIMESTAMP NOT NULL DEFAULT NOW(),
    ended_at TIMESTAMP,
    total_duration_seconds INTEGER,
    pages_viewed JSONB,
    zoom_level VARCHAR(20) DEFAULT '100%',
    view_mode VARCHAR(50) DEFAULT 'single',
    device_info JSONB,
    ip_address VARCHAR(45),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_view_sessions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_view_sessions_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_view_sessions_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_view_sessions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_view_sessions_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_view_sessions_token
        UNIQUE (tenant_id, session_token),

    -- Check Constraints
    CONSTRAINT chk_view_sessions_duration
        CHECK (total_duration_seconds IS NULL OR total_duration_seconds >= 0),
    CONSTRAINT chk_view_sessions_dates
        CHECK (ended_at IS NULL OR ended_at >= started_at)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_view_sessions_tenant
    ON document_view_sessions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_view_sessions_document
    ON document_view_sessions(document_id);
CREATE INDEX IF NOT EXISTS idx_view_sessions_user
    ON document_view_sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_view_sessions_started
    ON document_view_sessions(started_at);
CREATE INDEX IF NOT EXISTS idx_view_sessions_token
    ON document_view_sessions(session_token);
CREATE INDEX IF NOT EXISTS idx_view_sessions_composite
    ON document_view_sessions(tenant_id, document_id, user_id);
CREATE INDEX IF NOT EXISTS idx_view_sessions_ativo
    ON document_view_sessions(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE document_view_sessions IS 'Sessoes de visualizacao de documentos para auditoria e analytics';
COMMENT ON COLUMN document_view_sessions.id IS 'Identificador unico da sessao';
COMMENT ON COLUMN document_view_sessions.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN document_view_sessions.document_id IS 'Documento visualizado';
COMMENT ON COLUMN document_view_sessions.user_id IS 'Usuario que visualizou';
COMMENT ON COLUMN document_view_sessions.session_token IS 'Token unico da sessao';
COMMENT ON COLUMN document_view_sessions.started_at IS 'Inicio da visualizacao';
COMMENT ON COLUMN document_view_sessions.ended_at IS 'Fim da visualizacao';
COMMENT ON COLUMN document_view_sessions.total_duration_seconds IS 'Duracao total em segundos';
COMMENT ON COLUMN document_view_sessions.pages_viewed IS 'Array JSON de paginas visualizadas';
COMMENT ON COLUMN document_view_sessions.zoom_level IS 'Nivel de zoom utilizado';
COMMENT ON COLUMN document_view_sessions.view_mode IS 'Modo de visualizacao (single, tela_cheia, comparacao)';


-- ---------------------------------------------
-- Tabela: view_annotations
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS view_annotations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    session_id UUID,
    document_id UUID NOT NULL,
    user_id UUID NOT NULL,
    annotation_type VARCHAR(50) NOT NULL,
    page_number INTEGER NOT NULL,
    position_x DECIMAL(10,4),
    position_y DECIMAL(10,4),
    width DECIMAL(10,4),
    height DECIMAL(10,4),
    content TEXT,
    color VARCHAR(20) DEFAULT '#FFFF00',
    is_private BOOLEAN NOT NULL DEFAULT true,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_annotations_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_annotations_session
        FOREIGN KEY (session_id) REFERENCES document_view_sessions(id),
    CONSTRAINT fk_annotations_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_annotations_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_annotations_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_annotations_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_annotations_page
        CHECK (page_number > 0),
    CONSTRAINT chk_annotations_position_x
        CHECK (position_x IS NULL OR (position_x >= 0 AND position_x <= 100)),
    CONSTRAINT chk_annotations_position_y
        CHECK (position_y IS NULL OR (position_y >= 0 AND position_y <= 100)),
    CONSTRAINT chk_annotations_type
        CHECK (annotation_type IN ('highlight', 'note', 'drawing', 'text', 'marker'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_annotations_tenant
    ON view_annotations(tenant_id);
CREATE INDEX IF NOT EXISTS idx_annotations_document
    ON view_annotations(document_id);
CREATE INDEX IF NOT EXISTS idx_annotations_user
    ON view_annotations(user_id);
CREATE INDEX IF NOT EXISTS idx_annotations_session
    ON view_annotations(session_id);
CREATE INDEX IF NOT EXISTS idx_annotations_page
    ON view_annotations(page_number);
CREATE INDEX IF NOT EXISTS idx_annotations_type
    ON view_annotations(annotation_type);
CREATE INDEX IF NOT EXISTS idx_annotations_composite
    ON view_annotations(tenant_id, document_id, user_id);
CREATE INDEX IF NOT EXISTS idx_annotations_ativo
    ON view_annotations(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE view_annotations IS 'Anotacoes e marcacoes em documentos durante visualizacao';
COMMENT ON COLUMN view_annotations.id IS 'Identificador unico da anotacao';
COMMENT ON COLUMN view_annotations.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN view_annotations.session_id IS 'Sessao onde a anotacao foi criada';
COMMENT ON COLUMN view_annotations.document_id IS 'Documento anotado';
COMMENT ON COLUMN view_annotations.user_id IS 'Usuario que criou a anotacao';
COMMENT ON COLUMN view_annotations.annotation_type IS 'Tipo: highlight, note, drawing, text, marker';
COMMENT ON COLUMN view_annotations.page_number IS 'Numero da pagina anotada';
COMMENT ON COLUMN view_annotations.position_x IS 'Posicao X em percentual (0-100)';
COMMENT ON COLUMN view_annotations.position_y IS 'Posicao Y em percentual (0-100)';
COMMENT ON COLUMN view_annotations.is_private IS 'Se a anotacao e privada ou compartilhada';


-- ---------------------------------------------
-- Tabela: view_bookmarks
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS view_bookmarks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    document_id UUID NOT NULL,
    user_id UUID NOT NULL,
    page_number INTEGER NOT NULL,
    label VARCHAR(200) NOT NULL,
    notes TEXT,
    color VARCHAR(20) DEFAULT '#0066CC',
    sort_order INTEGER DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_bookmarks_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_bookmarks_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_bookmarks_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_bookmarks_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_bookmarks_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_bookmarks_page
        UNIQUE (tenant_id, document_id, user_id, page_number),

    -- Check Constraints
    CONSTRAINT chk_bookmarks_page
        CHECK (page_number > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_bookmarks_tenant
    ON view_bookmarks(tenant_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_document
    ON view_bookmarks(document_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_user
    ON view_bookmarks(user_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_page
    ON view_bookmarks(page_number);
CREATE INDEX IF NOT EXISTS idx_bookmarks_composite
    ON view_bookmarks(tenant_id, document_id, user_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_sort
    ON view_bookmarks(user_id, sort_order);
CREATE INDEX IF NOT EXISTS idx_bookmarks_ativo
    ON view_bookmarks(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE view_bookmarks IS 'Marcadores/favoritos de paginas de documentos';
COMMENT ON COLUMN view_bookmarks.id IS 'Identificador unico do marcador';
COMMENT ON COLUMN view_bookmarks.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN view_bookmarks.document_id IS 'Documento marcado';
COMMENT ON COLUMN view_bookmarks.user_id IS 'Usuario dono do marcador';
COMMENT ON COLUMN view_bookmarks.page_number IS 'Numero da pagina marcada';
COMMENT ON COLUMN view_bookmarks.label IS 'Rotulo/nome do marcador';
COMMENT ON COLUMN view_bookmarks.notes IS 'Anotacoes sobre o marcador';
COMMENT ON COLUMN view_bookmarks.color IS 'Cor do marcador';
COMMENT ON COLUMN view_bookmarks.sort_order IS 'Ordem personalizada de exibicao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para as tabelas de visualizacao
-- Os dados serao criados dinamicamente durante o uso do sistema
```

---

## 6. Observacoes

- **Sessoes de Visualizacao:** A tabela `document_view_sessions` permite rastrear completamente o comportamento do usuario durante a visualizacao, incluindo tempo de permanencia, paginas visitadas e configuracoes utilizadas.

- **Anotacoes:** O campo `annotation_type` suporta diferentes tipos de marcacoes (highlight, note, drawing, text, marker), permitindo flexibilidade na forma como usuarios interagem com documentos.

- **Posicionamento:** Coordenadas `position_x` e `position_y` usam percentuais (0-100) em vez de pixels absolutos, garantindo que anotacoes permanecem validas independentemente da resolucao ou zoom.

- **Privacidade:** Anotacoes podem ser privadas ou compartilhadas atraves do campo `is_private`, permitindo colaboracao quando necessario.

- **Marcadores:** A tabela `view_bookmarks` permite que usuarios criem marcadores personalizados em paginas especificas, com suporte a ordenacao customizada.

- **JSONB para Flexibilidade:** O campo `pages_viewed` em `document_view_sessions` usa JSONB para armazenar estruturas complexas de dados de navegacao sem necessidade de tabelas adicionais.

- **Performance:** Indices compostos foram criados para queries comuns que filtram por tenant + documento + usuario, otimizando as consultas mais frequentes.

- **Auditoria:** Todas as tabelas incluem campos de auditoria completos (created_at, created_by, updated_at, updated_by) para rastreamento de alteracoes.

- **Multi-tenancy:** Todas as tabelas incluem `tenant_id` com indices apropriados para garantir isolamento e performance em ambiente multi-tenant.

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
