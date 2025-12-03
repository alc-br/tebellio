# Modelo de Dados - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │  tipos_livro    │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ nome            │  │
└─────────────────┘       │ sigla           │  │
                          │ ...             │  │
                          └────────┬────────┘  │
                                   │           │
┌─────────────────┐                │           │
│     series      │                │           │
├─────────────────┤                │           │
│ id (PK)         │                │           │
│ tenant_id (FK)  │──┐             │           │
│ nome            │  │             │           │
│ sigla           │  │             │           │
│ ...             │  │             │           │
└────────┬────────┘  │             │           │
         │           │             │           │
         │           │   ┌─────────┴──────┐    │
         │           └──>│    livros      │    │
         │               ├────────────────┤    │
         └──────────────>│ id (PK)        │    │
                         │ tenant_id (FK) │<───┘
                         │ tipo_id (FK)   │
                         │ serie_id (FK)  │
                         │ numero         │
                         │ paginacao      │
                         │ limite_folhas  │
                         │ status         │
                         │ data_abertura  │
                         │ data_fechamento│
                         │ ...            │
                         └────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: livros

**Descricao:** Armazena os livros notariais abertos em cada serie, com controle de numeracao, paginacao e status.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| tipo_id | UUID | NAO | - | FK para tipos_livro (RF060) |
| serie_id | UUID | NAO | - | FK para series (RF005) |
| numero | VARCHAR(50) | NAO | - | Numero do livro (ex: A-001, 025) |
| paginacao | VARCHAR(20) | NAO | - | Modo de paginacao (SIMPLES, FRENTE_VERSO) |
| limite_folhas | INTEGER | SIM | NULL | Limite maximo de folhas para o livro |
| folhas_utilizadas | INTEGER | NAO | 0 | Contador de folhas ja utilizadas |
| paginas_utilizadas | INTEGER | NAO | 0 | Contador de paginas ja utilizadas |
| status | VARCHAR(20) | NAO | 'ABERTO' | Status do livro (ABERTO, FECHADO, ARQUIVADO) |
| data_abertura | DATE | NAO | CURRENT_DATE | Data de abertura do livro |
| data_fechamento | DATE | SIM | NULL | Data de fechamento (quando status = FECHADO) |
| data_primeiro_ato | DATE | SIM | NULL | Data do primeiro ato registrado |
| data_ultimo_ato | DATE | SIM | NULL | Data do ultimo ato registrado |
| numero_primeiro_ato | VARCHAR(50) | SIM | NULL | Numero do primeiro ato |
| numero_ultimo_ato | VARCHAR(50) | SIM | NULL | Numero do ultimo ato |
| total_atos | INTEGER | NAO | 0 | Total de atos registrados no livro |
| termo_abertura_id | UUID | SIM | NULL | FK para documento do termo de abertura |
| termo_encerramento_id | UUID | SIM | NULL | FK para documento do termo de encerramento |
| observacoes | TEXT | SIM | NULL | Observacoes sobre o livro |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_livros_tipo | tipo_id | BTREE | Performance em queries por tipo |
| idx_livros_serie | serie_id | BTREE | Performance em queries por serie |
| idx_livros_status | status | BTREE | Performance em filtros por status |
| idx_livros_numero | numero | BTREE | Performance em buscas por numero |
| idx_livros_data_abertura | data_abertura | BTREE | Performance em ordenacao por data |
| idx_livros_ativo | ativo | BTREE | Performance em queries de livros ativos |
| idx_livros_tenant_serie_tipo | (tenant_id, serie_id, tipo_id) | BTREE | Performance em listagem de livros |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros | PRIMARY KEY | id | Chave primaria |
| fk_livros_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_tipo | FOREIGN KEY | tipo_id REFERENCES tipos_livro(id) | Relacionamento com tipo de livro |
| fk_livros_serie | FOREIGN KEY | serie_id REFERENCES series(id) | Relacionamento com serie |
| fk_livros_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_livros_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_livros_numero | UNIQUE | (tenant_id, serie_id, tipo_id, numero) | Numero unico por serie e tipo |
| chk_livros_paginacao | CHECK | paginacao IN ('SIMPLES', 'FRENTE_VERSO') | Modos validos de paginacao |
| chk_livros_status | CHECK | status IN ('ABERTO', 'FECHADO', 'ARQUIVADO') | Status validos |
| chk_livros_limite_folhas | CHECK | limite_folhas IS NULL OR limite_folhas > 0 | Limite deve ser positivo |
| chk_livros_folhas_utilizadas | CHECK | folhas_utilizadas >= 0 | Folhas nao pode ser negativo |
| chk_livros_paginas_utilizadas | CHECK | paginas_utilizadas >= 0 | Paginas nao pode ser negativo |
| chk_livros_total_atos | CHECK | total_atos >= 0 | Total de atos nao pode ser negativo |
| chk_livros_data_fechamento | CHECK | data_fechamento IS NULL OR data_fechamento >= data_abertura | Data de fechamento deve ser posterior a abertura |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | livros | Tenant possui muitos livros |
| tipos_livro | 1:N | livros | Tipo de livro possui muitos livros |
| series | 1:N | livros | Serie possui muitos livros |
| users | 1:N | livros | Usuario cria/atualiza livros |
| livros | 1:N | atos | Livro possui muitos atos (RF062+) |
| livros | 1:1 | documentos | Livro possui termo de abertura |
| livros | 1:1 | documentos | Livro possui termo de encerramento |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF061 - Abertura de Livro
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: livros
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    tipo_id UUID NOT NULL,
    serie_id UUID NOT NULL,
    numero VARCHAR(50) NOT NULL,
    paginacao VARCHAR(20) NOT NULL,
    limite_folhas INTEGER,
    folhas_utilizadas INTEGER NOT NULL DEFAULT 0,
    paginas_utilizadas INTEGER NOT NULL DEFAULT 0,
    status VARCHAR(20) NOT NULL DEFAULT 'ABERTO',
    data_abertura DATE NOT NULL DEFAULT CURRENT_DATE,
    data_fechamento DATE,
    data_primeiro_ato DATE,
    data_ultimo_ato DATE,
    numero_primeiro_ato VARCHAR(50),
    numero_ultimo_ato VARCHAR(50),
    total_atos INTEGER NOT NULL DEFAULT 0,
    termo_abertura_id UUID,
    termo_encerramento_id UUID,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_tipo
        FOREIGN KEY (tipo_id) REFERENCES tipos_livro(id),
    CONSTRAINT fk_livros_serie
        FOREIGN KEY (serie_id) REFERENCES series(id),
    CONSTRAINT fk_livros_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_numero
        UNIQUE (tenant_id, serie_id, tipo_id, numero),

    -- Check Constraints
    CONSTRAINT chk_livros_paginacao
        CHECK (paginacao IN ('SIMPLES', 'FRENTE_VERSO')),
    CONSTRAINT chk_livros_status
        CHECK (status IN ('ABERTO', 'FECHADO', 'ARQUIVADO')),
    CONSTRAINT chk_livros_limite_folhas
        CHECK (limite_folhas IS NULL OR limite_folhas > 0),
    CONSTRAINT chk_livros_folhas_utilizadas
        CHECK (folhas_utilizadas >= 0),
    CONSTRAINT chk_livros_paginas_utilizadas
        CHECK (paginas_utilizadas >= 0),
    CONSTRAINT chk_livros_total_atos
        CHECK (total_atos >= 0),
    CONSTRAINT chk_livros_data_fechamento
        CHECK (data_fechamento IS NULL OR data_fechamento >= data_abertura)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_tenant
    ON livros(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_tipo
    ON livros(tipo_id);
CREATE INDEX IF NOT EXISTS idx_livros_serie
    ON livros(serie_id);
CREATE INDEX IF NOT EXISTS idx_livros_status
    ON livros(status);
CREATE INDEX IF NOT EXISTS idx_livros_numero
    ON livros(numero);
CREATE INDEX IF NOT EXISTS idx_livros_data_abertura
    ON livros(data_abertura);
CREATE INDEX IF NOT EXISTS idx_livros_ativo
    ON livros(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_livros_tenant_serie_tipo
    ON livros(tenant_id, serie_id, tipo_id);

-- Comentarios
COMMENT ON TABLE livros IS 'Livros notariais abertos em cada serie com controle de numeracao e status';
COMMENT ON COLUMN livros.id IS 'Identificador unico do livro';
COMMENT ON COLUMN livros.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros.tipo_id IS 'Tipo de livro (Livro A, B, C, etc)';
COMMENT ON COLUMN livros.serie_id IS 'Serie a qual o livro pertence';
COMMENT ON COLUMN livros.numero IS 'Numero sequencial do livro na serie';
COMMENT ON COLUMN livros.paginacao IS 'Modo de paginacao: SIMPLES (1 pag/folha) ou FRENTE_VERSO (2 pag/folha)';
COMMENT ON COLUMN livros.limite_folhas IS 'Limite maximo de folhas para o livro';
COMMENT ON COLUMN livros.folhas_utilizadas IS 'Total de folhas ja utilizadas no livro';
COMMENT ON COLUMN livros.paginas_utilizadas IS 'Total de paginas ja utilizadas no livro';
COMMENT ON COLUMN livros.status IS 'Status do livro: ABERTO, FECHADO, ARQUIVADO';
COMMENT ON COLUMN livros.data_abertura IS 'Data em que o livro foi aberto';
COMMENT ON COLUMN livros.data_fechamento IS 'Data em que o livro foi fechado';
COMMENT ON COLUMN livros.data_primeiro_ato IS 'Data do primeiro ato registrado no livro';
COMMENT ON COLUMN livros.data_ultimo_ato IS 'Data do ultimo ato registrado no livro';
COMMENT ON COLUMN livros.numero_primeiro_ato IS 'Numero do primeiro ato registrado';
COMMENT ON COLUMN livros.numero_ultimo_ato IS 'Numero do ultimo ato registrado';
COMMENT ON COLUMN livros.total_atos IS 'Total de atos registrados no livro';
COMMENT ON COLUMN livros.termo_abertura_id IS 'Referencia ao documento do termo de abertura';
COMMENT ON COLUMN livros.termo_encerramento_id IS 'Referencia ao documento do termo de encerramento';
COMMENT ON COLUMN livros.observacoes IS 'Observacoes gerais sobre o livro';
COMMENT ON COLUMN livros.ativo IS 'Indica se o livro esta ativo no sistema';
COMMENT ON COLUMN livros.created_at IS 'Data de criacao do registro';
COMMENT ON COLUMN livros.created_by IS 'Usuario que criou o registro';
COMMENT ON COLUMN livros.updated_at IS 'Data da ultima atualizacao';
COMMENT ON COLUMN livros.updated_by IS 'Usuario que fez a ultima atualizacao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para livros
-- Os livros sao criados sob demanda pelos usuarios
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Numeracao:** O campo `numero` e VARCHAR para suportar diferentes formatos (A-001, 025, etc)
- **Paginacao:** Define como as folhas serao contabilizadas (SIMPLES ou FRENTE_VERSO)
- **Contadores:** Os campos `folhas_utilizadas`, `paginas_utilizadas` e `total_atos` sao atualizados automaticamente via triggers quando atos sao registrados
- **Tenant_id:** Obrigatorio em todas as queries para garantir isolamento multi-tenant
- **Status:** ABERTO permite novos atos, FECHADO impede novos atos, ARQUIVADO e para livros historicos

### 6.2 Consideracoes de Performance

- Indice composto `idx_livros_tenant_serie_tipo` otimiza listagens de livros por serie
- Indice parcial em `ativo` otimiza queries de livros ativos
- Indices separados em `tipo_id` e `serie_id` para consultas de estatisticas

### 6.3 Notas sobre Integracao

- **RF060 (Tipos de Livro):** A tabela `tipos_livro` deve existir antes de criar livros
- **RF005 (Series):** A tabela `series` deve existir antes de criar livros
- **RF062+ (Atos):** Os atos registrados devem atualizar os contadores do livro via triggers
- **Termos:** Os campos `termo_abertura_id` e `termo_encerramento_id` referenciarao a tabela de documentos quando implementada

### 6.4 Regras de Negocio Implementadas via Constraints

- **RN-061.1:** FK para `serie_id` garante vinculacao obrigatoria
- **RN-061.2:** Constraint UNIQUE em `(tenant_id, serie_id, tipo_id, numero)` garante numeracao unica
- **RN-061.3:** Check constraint em `paginacao` garante modos validos
- **RN-061.4:** Restricoes de edicao devem ser implementadas na camada de aplicacao
- **RN-061.5:** Validacao de limite de folhas via check constraint

### 6.5 Triggers Necessarios

```sql
-- Trigger para atualizar contadores quando atos forem registrados
-- Sera implementado junto com RF062+ (Registro de Atos)
--
-- CREATE TRIGGER trg_atualizar_contadores_livro
--     AFTER INSERT OR UPDATE OR DELETE ON atos
--     FOR EACH ROW
--     EXECUTE FUNCTION atualizar_contadores_livro();
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
