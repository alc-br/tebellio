# Modelo de Dados - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │     series      │       │     livros      │
├─────────────────┤       ├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │       │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ competencia_id  │  │    │ serie_id (FK)   │<─┤
└─────────────────┘       │ codigo          │  │    │ tipo_livro_id   │  │
                          │ nome            │  │    │ numero          │  │
                          │ descricao       │  │    │ ...             │  │
                          │ padrao          │  │    └─────────────────┘  │
                          │ ativo           │  │                         │
                          │ ...             │  └─────────────────────────┘
                          └─────────────────┘

┌─────────────────────┐       ┌─────────────────────────┐
│   competencias      │       │ livros_series_historico │
├─────────────────────┤       ├─────────────────────────┤
│ id (PK)             │<──┐   │ id (PK)                 │
│ tenant_id (FK)      │   │   │ tenant_id (FK)          │
│ codigo              │   └───│ livro_id (FK)           │
│ ...                 │       │ serie_origem_id (FK)    │
└─────────────────────┘       │ serie_destino_id (FK)   │
                              │ justificativa           │
                              │ created_at              │
                              └─────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: series

**Descricao:** Define namespaces de armazenamento para livros. Series permitem organizacao logica (ex: SEDE, DISTRITO-01) e livros de series diferentes podem ter mesmo numero.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| competencia_id | UUID | NAO | - | FK para competencias |
| codigo | VARCHAR(50) | NAO | - | Codigo da serie (ex: SEDE, DISTRITO-01) |
| nome | VARCHAR(200) | NAO | - | Nome descritivo da serie |
| descricao | TEXT | SIM | NULL | Descricao detalhada da serie |
| padrao | BOOLEAN | NAO | false | Indica se e a serie padrao da competencia |
| ordem_exibicao | INTEGER | NAO | 0 | Ordem de exibicao na listagem |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_series_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_series_competencia | competencia_id | BTREE | Performance em filtros por competencia |
| idx_series_codigo | codigo | BTREE | Performance em buscas por codigo |
| idx_series_ativo | ativo | BTREE | Performance em filtros de series ativas |
| idx_series_padrao | padrao | BTREE | Identificacao rapida da serie padrao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_series | PRIMARY KEY | id | Chave primaria |
| fk_series_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_series_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Vinculo com competencia |
| fk_series_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_series_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_series_codigo | UNIQUE | (tenant_id, competencia_id, codigo) | Codigo unico por tenant e competencia |
| chk_series_ordem | CHECK | ordem_exibicao >= 0 | Ordem nao pode ser negativa |

---

### 2.2 Tabela: livros

**Descricao:** Livros obrigatoriamente vinculados a series. Serie define namespace de armazenamento e permite numeros duplicados em series diferentes.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| serie_id | UUID | NAO | - | FK para series (obrigatorio) |
| competencia_id | UUID | NAO | - | FK para competencias |
| tipo_livro_id | UUID | NAO | - | FK para tipos_livros |
| numero | INTEGER | NAO | - | Numero do livro (unico por serie) |
| titulo | VARCHAR(200) | NAO | - | Titulo do livro |
| status | VARCHAR(20) | NAO | 'ABERTO' | Status: ABERTO, FECHADO, ENCERRADO |
| data_abertura | DATE | NAO | - | Data de abertura do livro |
| data_fechamento | DATE | SIM | NULL | Data de fechamento do livro |
| namespace_storage | TEXT | NAO | - | Caminho completo do namespace |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_livros_serie | serie_id | BTREE | Performance em filtros por serie |
| idx_livros_competencia | competencia_id | BTREE | Performance em filtros por competencia |
| idx_livros_tipo | tipo_livro_id | BTREE | Performance em filtros por tipo |
| idx_livros_numero | numero | BTREE | Performance em buscas por numero |
| idx_livros_status | status | BTREE | Performance em filtros por status |
| idx_livros_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros | PRIMARY KEY | id | Chave primaria |
| fk_livros_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_serie | FOREIGN KEY | serie_id REFERENCES series(id) | Vinculo obrigatorio com serie |
| fk_livros_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Vinculo com competencia |
| fk_livros_tipo | FOREIGN KEY | tipo_livro_id REFERENCES tipos_livros(id) | Tipo do livro |
| fk_livros_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_livros_numero_serie | UNIQUE | (tenant_id, competencia_id, serie_id, tipo_livro_id, numero) | Numero unico por serie |
| chk_livros_numero | CHECK | numero > 0 | Numero deve ser positivo |
| chk_livros_status | CHECK | status IN ('ABERTO', 'FECHADO', 'ENCERRADO') | Status validos |

---

### 2.3 Tabela: livros_series_historico

**Descricao:** Historico de transferencias de livros entre series para rastreabilidade completa.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| serie_origem_id | UUID | NAO | - | FK para series (origem) |
| serie_destino_id | UUID | NAO | - | FK para series (destino) |
| numero_origem | INTEGER | NAO | - | Numero do livro na serie origem |
| numero_destino | INTEGER | NAO | - | Numero do livro na serie destino |
| namespace_origem | TEXT | NAO | - | Namespace de armazenamento origem |
| namespace_destino | TEXT | NAO | - | Namespace de armazenamento destino |
| justificativa | TEXT | NAO | - | Justificativa da transferencia |
| created_at | TIMESTAMP | NAO | NOW() | Data da transferencia |
| created_by | UUID | NAO | - | Usuario que transferiu |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_historico_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_historico_livro | livro_id | BTREE | Historico de um livro especifico |
| idx_historico_origem | serie_origem_id | BTREE | Transferencias de uma serie |
| idx_historico_destino | serie_destino_id | BTREE | Transferencias para uma serie |
| idx_historico_created | created_at | BTREE | Ordenacao cronologica |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_historico | PRIMARY KEY | id | Chave primaria |
| fk_historico_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_historico_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Livro transferido |
| fk_historico_origem | FOREIGN KEY | serie_origem_id REFERENCES series(id) | Serie origem |
| fk_historico_destino | FOREIGN KEY | serie_destino_id REFERENCES series(id) | Serie destino |
| fk_historico_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_historico_series | CHECK | serie_origem_id != serie_destino_id | Series devem ser diferentes |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | series | Tenant possui muitas series |
| competencias | 1:N | series | Competencia possui muitas series |
| series | 1:N | livros | Serie possui muitos livros |
| competencias | 1:N | livros | Competencia possui muitos livros |
| tipos_livros | 1:N | livros | Tipo possui muitos livros |
| users | 1:N | series | Usuario cria/atualiza series |
| users | 1:N | livros | Usuario cria/atualiza livros |
| livros | 1:N | livros_series_historico | Livro possui historico de transferencias |
| series | 1:N | livros_series_historico | Serie origem de transferencias |
| series | 1:N | livros_series_historico | Serie destino de transferencias |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF070 - Abertura com Serie
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: series
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS series (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_id UUID NOT NULL,
    codigo VARCHAR(50) NOT NULL,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    padrao BOOLEAN NOT NULL DEFAULT false,
    ordem_exibicao INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_series_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_series_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id),
    CONSTRAINT fk_series_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_series_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_series_codigo
        UNIQUE (tenant_id, competencia_id, codigo),

    -- Check Constraints
    CONSTRAINT chk_series_ordem
        CHECK (ordem_exibicao >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_series_tenant
    ON series(tenant_id);
CREATE INDEX IF NOT EXISTS idx_series_competencia
    ON series(competencia_id);
CREATE INDEX IF NOT EXISTS idx_series_codigo
    ON series(codigo);
CREATE INDEX IF NOT EXISTS idx_series_ativo
    ON series(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_series_padrao
    ON series(padrao) WHERE padrao = true;

-- Comentarios
COMMENT ON TABLE series IS 'Series definem namespaces de armazenamento para livros';
COMMENT ON COLUMN series.id IS 'Identificador unico';
COMMENT ON COLUMN series.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN series.competencia_id IS 'Competencia a qual a serie pertence';
COMMENT ON COLUMN series.codigo IS 'Codigo identificador da serie (ex: SEDE, DISTRITO-01)';
COMMENT ON COLUMN series.nome IS 'Nome descritivo da serie';
COMMENT ON COLUMN series.descricao IS 'Descricao detalhada da serie';
COMMENT ON COLUMN series.padrao IS 'Indica se e a serie padrao da competencia';
COMMENT ON COLUMN series.ordem_exibicao IS 'Ordem de exibicao na listagem';
COMMENT ON COLUMN series.namespace_storage IS 'Caminho base do namespace de armazenamento';


-- ---------------------------------------------
-- Tabela: livros
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    serie_id UUID NOT NULL,
    competencia_id UUID NOT NULL,
    tipo_livro_id UUID NOT NULL,
    numero INTEGER NOT NULL,
    titulo VARCHAR(200) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ABERTO',
    data_abertura DATE NOT NULL,
    data_fechamento DATE,
    namespace_storage TEXT NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_serie
        FOREIGN KEY (serie_id) REFERENCES series(id),
    CONSTRAINT fk_livros_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id),
    CONSTRAINT fk_livros_tipo
        FOREIGN KEY (tipo_livro_id) REFERENCES tipos_livros(id),
    CONSTRAINT fk_livros_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_numero_serie
        UNIQUE (tenant_id, competencia_id, serie_id, tipo_livro_id, numero),

    -- Check Constraints
    CONSTRAINT chk_livros_numero
        CHECK (numero > 0),
    CONSTRAINT chk_livros_status
        CHECK (status IN ('ABERTO', 'FECHADO', 'ENCERRADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_tenant
    ON livros(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_serie
    ON livros(serie_id);
CREATE INDEX IF NOT EXISTS idx_livros_competencia
    ON livros(competencia_id);
CREATE INDEX IF NOT EXISTS idx_livros_tipo
    ON livros(tipo_livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_numero
    ON livros(numero);
CREATE INDEX IF NOT EXISTS idx_livros_status
    ON livros(status);
CREATE INDEX IF NOT EXISTS idx_livros_created
    ON livros(created_at);

-- Comentarios
COMMENT ON TABLE livros IS 'Livros vinculados obrigatoriamente a series';
COMMENT ON COLUMN livros.id IS 'Identificador unico';
COMMENT ON COLUMN livros.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros.serie_id IS 'Serie a qual o livro pertence (obrigatorio)';
COMMENT ON COLUMN livros.competencia_id IS 'Competencia do livro';
COMMENT ON COLUMN livros.tipo_livro_id IS 'Tipo do livro (Livro A, B, C, etc)';
COMMENT ON COLUMN livros.numero IS 'Numero do livro (unico por serie)';
COMMENT ON COLUMN livros.titulo IS 'Titulo do livro';
COMMENT ON COLUMN livros.status IS 'Status do livro: ABERTO, FECHADO, ENCERRADO';
COMMENT ON COLUMN livros.data_abertura IS 'Data de abertura do livro';
COMMENT ON COLUMN livros.data_fechamento IS 'Data de fechamento do livro';
COMMENT ON COLUMN livros.namespace_storage IS 'Caminho completo do namespace de armazenamento';


-- ---------------------------------------------
-- Tabela: livros_series_historico
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_series_historico (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    serie_origem_id UUID NOT NULL,
    serie_destino_id UUID NOT NULL,
    numero_origem INTEGER NOT NULL,
    numero_destino INTEGER NOT NULL,
    namespace_origem TEXT NOT NULL,
    namespace_destino TEXT NOT NULL,
    justificativa TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_historico_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_historico_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_historico_origem
        FOREIGN KEY (serie_origem_id) REFERENCES series(id),
    CONSTRAINT fk_historico_destino
        FOREIGN KEY (serie_destino_id) REFERENCES series(id),
    CONSTRAINT fk_historico_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_historico_series
        CHECK (serie_origem_id != serie_destino_id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_historico_tenant
    ON livros_series_historico(tenant_id);
CREATE INDEX IF NOT EXISTS idx_historico_livro
    ON livros_series_historico(livro_id);
CREATE INDEX IF NOT EXISTS idx_historico_origem
    ON livros_series_historico(serie_origem_id);
CREATE INDEX IF NOT EXISTS idx_historico_destino
    ON livros_series_historico(serie_destino_id);
CREATE INDEX IF NOT EXISTS idx_historico_created
    ON livros_series_historico(created_at);

-- Comentarios
COMMENT ON TABLE livros_series_historico IS 'Historico de transferencias de livros entre series';
COMMENT ON COLUMN livros_series_historico.id IS 'Identificador unico';
COMMENT ON COLUMN livros_series_historico.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_series_historico.livro_id IS 'Livro que foi transferido';
COMMENT ON COLUMN livros_series_historico.serie_origem_id IS 'Serie de origem da transferencia';
COMMENT ON COLUMN livros_series_historico.serie_destino_id IS 'Serie de destino da transferencia';
COMMENT ON COLUMN livros_series_historico.numero_origem IS 'Numero do livro na serie origem';
COMMENT ON COLUMN livros_series_historico.numero_destino IS 'Numero do livro na serie destino';
COMMENT ON COLUMN livros_series_historico.namespace_origem IS 'Namespace de armazenamento origem';
COMMENT ON COLUMN livros_series_historico.namespace_destino IS 'Namespace de armazenamento destino';
COMMENT ON COLUMN livros_series_historico.justificativa IS 'Justificativa da transferencia';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Dados iniciais para series (exemplo - ajustar conforme necessidade)
-- Series padrao para competencia CIVIL

-- INSERT INTO series (tenant_id, competencia_id, codigo, nome, descricao, padrao, ordem_exibicao, created_by)
-- VALUES
--     ('tenant-uuid', 'competencia-civil-uuid', 'SEDE', 'Sede', 'Serie padrao da sede do cartorio', true, 1, 'user-uuid'),
--     ('tenant-uuid', 'competencia-civil-uuid', 'DISTRITO-01', 'Distrito 01', 'Serie do distrito 01', false, 2, 'user-uuid'),
--     ('tenant-uuid', 'competencia-civil-uuid', 'DISTRITO-02', 'Distrito 02', 'Serie do distrito 02', false, 3, 'user-uuid');

-- Series padrao para competencia NOTAS

-- INSERT INTO series (tenant_id, competencia_id, codigo, nome, descricao, padrao, ordem_exibicao, created_by)
-- VALUES
--     ('tenant-uuid', 'competencia-notas-uuid', 'SEDE', 'Sede', 'Serie padrao da sede do cartorio', true, 1, 'user-uuid');
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Vinculacao Obrigatoria**: Campo `serie_id` em `livros` e NOT NULL garantem que todo livro DEVE estar vinculado a uma serie (RN-070.1)
- **Unicidade por Serie**: Constraint `uq_livros_numero_serie` garante que o numero do livro e unico dentro da serie, mas permite numeros duplicados em series diferentes (RN-070.2)
- **Namespace de Armazenamento**: Campo `namespace_storage` armazena o caminho completo calculado a partir da hierarquia tenant/competencia/serie/tipo/numero
- **Serie Padrao**: Campo booleano `padrao` permite definir uma serie como padrao da competencia, facilitando a pre-selecao na abertura de livros
- **Rastreabilidade**: Tabela `livros_series_historico` garante auditoria completa de transferencias entre series (RN-005.4)

### Consideracoes de Performance

- Indices em `tenant_id` em todas as tabelas garantem isolamento eficiente multi-tenant
- Indice em `serie_id` otimiza filtros e listagens por serie (UC03)
- Indice composto na constraint de unicidade otimiza validacoes de numero duplicado (UC02)
- Indices parciais (`WHERE ativo = true`, `WHERE padrao = true`) reduzem tamanho e melhoram performance em filtros comuns

### Hierarquia de Namespace

O namespace de armazenamento segue a estrutura:
```
/tenant_id/competencia_codigo/serie_codigo/tipo_livro_codigo/numero/
```

Exemplo:
```
/uuid-tenant-123/CIVIL/SEDE/LIVRO_A/001/
/uuid-tenant-123/CIVIL/DISTRITO-01/LIVRO_A/001/  (mesmo numero, serie diferente)
```

### Migracao de Dados

- Para sistemas existentes sem series, criar serie padrao "SEDE" para cada competencia
- Migrar livros existentes para a serie padrao
- Validar integridade referencial apos migracao
- Atualizar campo `namespace_storage` de todos os livros existentes

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
