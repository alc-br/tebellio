# Modelo de Dados - RF022

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF022 - Campos Dinamicos por Competencia
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐
│    tenants      │       │   competencias       │
├─────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ nome                 │  │
└─────────────────┘       │ codigo               │  │
                          │ competencia_pai_id   │  │
                          └──────────────────────┘  │
                                    │               │
                                    │               │
                          ┌─────────┴────────────┐  │
                          │  campos_dinamicos    │  │
                          ├──────────────────────┤  │
                          │ id (PK)              │  │
                          │ tenant_id (FK)       │<─┘
                          │ competencia_id (FK)  │
                          │ nome                 │
                          │ label                │
                          │ tipo                 │
                          │ obrigatorio          │
                          │ ordem                │
                          │ validacoes           │
                          └──────────────────────┘
                                    │
                                    │
                          ┌─────────┴────────────┐
                          │  opcoes_campo        │
                          ├──────────────────────┤
                          │ id (PK)              │
                          │ tenant_id (FK)       │
                          │ campo_dinamico_id    │
                          │ valor                │
                          │ label                │
                          │ ordem                │
                          └──────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: competencias

**Descricao:** Catalogo de competencias de cartorio com suporte a hierarquia (ex: CIVIL > NASCIMENTO)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| competencia_pai_id | UUID | SIM | NULL | FK para competencia pai (hierarquia) |
| codigo | VARCHAR(50) | NAO | - | Codigo da competencia (CIVIL, NOTAS, RTD, etc) |
| nome | VARCHAR(200) | NAO | - | Nome descritivo da competencia |
| descricao | TEXT | SIM | NULL | Descricao detalhada |
| nivel | INTEGER | NAO | 1 | Nivel na hierarquia (1=raiz, 2=filho, etc) |
| ordem | INTEGER | NAO | 0 | Ordem de exibicao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_competencias_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_competencias_codigo | (tenant_id, codigo) | BTREE | Busca rapida por codigo |
| idx_competencias_pai | competencia_pai_id | BTREE | Performance em hierarquia |
| idx_competencias_ativo | ativo | BTREE | Filtro de competencias ativas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_competencias | PRIMARY KEY | id | Chave primaria |
| fk_competencias_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_competencias_pai | FOREIGN KEY | competencia_pai_id REFERENCES competencias(id) | Hierarquia |
| fk_competencias_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_competencias_codigo | UNIQUE | (tenant_id, codigo) | Codigo unico por tenant |
| chk_competencias_nivel | CHECK | nivel > 0 AND nivel <= 5 | Limite de niveis de hierarquia |

---

### 2.2 Tabela: campos_dinamicos

**Descricao:** Definicao de campos customizados por competencia

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| competencia_id | UUID | NAO | - | FK para competencia |
| nome | VARCHAR(100) | NAO | - | Nome tecnico do campo (snake_case) |
| label | VARCHAR(200) | NAO | - | Label para exibicao |
| tipo | VARCHAR(20) | NAO | - | Tipo: TEXT, TEXTAREA, NUMBER, DATE, TIME, DATETIME, SELECT, RADIO, CHECKBOX, CPF, CNPJ, PHONE, MONEY, FILE |
| obrigatorio | BOOLEAN | NAO | false | Campo obrigatorio |
| ordem | INTEGER | NAO | 0 | Ordem de exibicao no formulario |
| mascara | VARCHAR(100) | SIM | NULL | Mascara de entrada (ex: 999.999.999-99) |
| validacoes | JSONB | SIM | NULL | Regras de validacao (minLength, maxLength, pattern, min, max, etc) |
| valor_padrao | TEXT | SIM | NULL | Valor default |
| placeholder | VARCHAR(200) | SIM | NULL | Texto de placeholder |
| help_text | TEXT | SIM | NULL | Texto de ajuda |
| visivel | BOOLEAN | NAO | true | Campo visivel no formulario |
| editavel | BOOLEAN | NAO | true | Campo editavel |
| campo_condicional | BOOLEAN | NAO | false | Se campo depende de outro |
| condicao | JSONB | SIM | NULL | Condicao para exibir (ex: {campo: 'tipo', valor: 'PF'}) |
| herdado | BOOLEAN | NAO | false | Se campo foi herdado de competencia pai |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_campos_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_campos_competencia | competencia_id | BTREE | Performance em busca por competencia |
| idx_campos_nome | (tenant_id, competencia_id, nome) | BTREE | Busca rapida por nome |
| idx_campos_ordem | (competencia_id, ordem) | BTREE | Ordenacao de campos |
| idx_campos_ativo | ativo | BTREE | Filtro de campos ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_campos_dinamicos | PRIMARY KEY | id | Chave primaria |
| fk_campos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_campos_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Competencia associada |
| fk_campos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_campos_nome | UNIQUE | (tenant_id, competencia_id, nome) | Nome unico por competencia |
| chk_campos_tipo | CHECK | tipo IN ('TEXT', 'TEXTAREA', 'NUMBER', 'DATE', 'TIME', 'DATETIME', 'SELECT', 'RADIO', 'CHECKBOX', 'CPF', 'CNPJ', 'PHONE', 'MONEY', 'FILE') | Tipos validos |
| chk_campos_ordem | CHECK | ordem >= 0 | Ordem nao negativa |

---

### 2.3 Tabela: opcoes_campo

**Descricao:** Opcoes para campos tipo SELECT, RADIO e CHECKBOX

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| campo_dinamico_id | UUID | NAO | - | FK para campo dinamico |
| valor | VARCHAR(100) | NAO | - | Valor da opcao |
| label | VARCHAR(200) | NAO | - | Label para exibicao |
| ordem | INTEGER | NAO | 0 | Ordem de exibicao |
| selecionado_padrao | BOOLEAN | NAO | false | Se e a opcao padrao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_opcoes_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_opcoes_campo | campo_dinamico_id | BTREE | Performance em busca por campo |
| idx_opcoes_ordem | (campo_dinamico_id, ordem) | BTREE | Ordenacao de opcoes |
| idx_opcoes_ativo | ativo | BTREE | Filtro de opcoes ativas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_opcoes_campo | PRIMARY KEY | id | Chave primaria |
| fk_opcoes_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_opcoes_campo | FOREIGN KEY | campo_dinamico_id REFERENCES campos_dinamicos(id) ON DELETE CASCADE | Campo associado |
| fk_opcoes_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_opcoes_valor | UNIQUE | (tenant_id, campo_dinamico_id, valor) | Valor unico por campo |
| chk_opcoes_ordem | CHECK | ordem >= 0 | Ordem nao negativa |

---

### 2.4 Tabela: valores_campos_dinamicos

**Descricao:** Valores preenchidos dos campos dinamicos para cada documento

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| documento_id | UUID | NAO | - | FK para documento |
| campo_dinamico_id | UUID | NAO | - | FK para campo dinamico |
| valor | TEXT | SIM | NULL | Valor preenchido |
| valor_numerico | DECIMAL(18,6) | SIM | NULL | Valor numerico (para calculos) |
| valor_data | DATE | SIM | NULL | Valor data (para filtros) |
| valor_timestamp | TIMESTAMP | SIM | NULL | Valor data/hora |
| valor_boolean | BOOLEAN | SIM | NULL | Valor booleano |
| origem | VARCHAR(20) | NAO | 'MANUAL' | Origem: MANUAL, OCR, IMPORTACAO, API |
| confianca | DECIMAL(5,2) | SIM | NULL | Nivel de confianca (0-100) se origem = OCR |
| validado | BOOLEAN | NAO | false | Se valor foi validado por usuario |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_valores_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_valores_documento | documento_id | BTREE | Performance em busca por documento |
| idx_valores_campo | campo_dinamico_id | BTREE | Performance em busca por campo |
| idx_valores_origem | origem | BTREE | Filtro por origem |
| idx_valores_validado | validado | BTREE | Filtro de valores validados |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_valores_campos | PRIMARY KEY | id | Chave primaria |
| fk_valores_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_valores_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) ON DELETE CASCADE | Documento associado |
| fk_valores_campo | FOREIGN KEY | campo_dinamico_id REFERENCES campos_dinamicos(id) | Campo associado |
| fk_valores_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_valores_doc_campo | UNIQUE | (tenant_id, documento_id, campo_dinamico_id) | Um valor por campo por documento |
| chk_valores_origem | CHECK | origem IN ('MANUAL', 'OCR', 'IMPORTACAO', 'API') | Origens validas |
| chk_valores_confianca | CHECK | confianca IS NULL OR (confianca >= 0 AND confianca <= 100) | Confianca entre 0-100 |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | competencias | Tenant possui muitas competencias |
| competencias | 1:N | competencias | Competencia pode ter competencias filhas (hierarquia) |
| competencias | 1:N | campos_dinamicos | Competencia possui muitos campos dinamicos |
| campos_dinamicos | 1:N | opcoes_campo | Campo dinamico possui muitas opcoes (SELECT/RADIO) |
| campos_dinamicos | 1:N | valores_campos_dinamicos | Campo dinamico possui muitos valores (documentos) |
| documentos | 1:N | valores_campos_dinamicos | Documento possui muitos valores de campos |
| users | 1:N | competencias | Usuario cria/atualiza competencias |
| users | 1:N | campos_dinamicos | Usuario cria/atualiza campos |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF022 - Campos Dinamicos por Competencia
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: competencias
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS competencias (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_pai_id UUID,
    codigo VARCHAR(50) NOT NULL,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    nivel INTEGER NOT NULL DEFAULT 1,
    ordem INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_competencias_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_competencias_pai
        FOREIGN KEY (competencia_pai_id) REFERENCES competencias(id),
    CONSTRAINT fk_competencias_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_competencias_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_competencias_codigo
        UNIQUE (tenant_id, codigo),

    -- Check Constraints
    CONSTRAINT chk_competencias_nivel
        CHECK (nivel > 0 AND nivel <= 5)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_competencias_tenant
    ON competencias(tenant_id);
CREATE INDEX IF NOT EXISTS idx_competencias_codigo
    ON competencias(tenant_id, codigo);
CREATE INDEX IF NOT EXISTS idx_competencias_pai
    ON competencias(competencia_pai_id);
CREATE INDEX IF NOT EXISTS idx_competencias_ativo
    ON competencias(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE competencias IS 'Catalogo de competencias de cartorio com hierarquia';
COMMENT ON COLUMN competencias.id IS 'Identificador unico';
COMMENT ON COLUMN competencias.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN competencias.competencia_pai_id IS 'Competencia pai para hierarquia (CIVIL > NASCIMENTO)';
COMMENT ON COLUMN competencias.codigo IS 'Codigo da competencia (CIVIL, NOTAS, RTD, PROTESTO, IMOVEIS)';
COMMENT ON COLUMN competencias.nivel IS 'Nivel na hierarquia (1=raiz, 2=filho)';


-- ---------------------------------------------
-- Tabela: campos_dinamicos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS campos_dinamicos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_id UUID NOT NULL,
    nome VARCHAR(100) NOT NULL,
    label VARCHAR(200) NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    obrigatorio BOOLEAN NOT NULL DEFAULT false,
    ordem INTEGER NOT NULL DEFAULT 0,
    mascara VARCHAR(100),
    validacoes JSONB,
    valor_padrao TEXT,
    placeholder VARCHAR(200),
    help_text TEXT,
    visivel BOOLEAN NOT NULL DEFAULT true,
    editavel BOOLEAN NOT NULL DEFAULT true,
    campo_condicional BOOLEAN NOT NULL DEFAULT false,
    condicao JSONB,
    herdado BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_campos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_campos_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id),
    CONSTRAINT fk_campos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_campos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_campos_nome
        UNIQUE (tenant_id, competencia_id, nome),

    -- Check Constraints
    CONSTRAINT chk_campos_tipo
        CHECK (tipo IN ('TEXT', 'TEXTAREA', 'NUMBER', 'DATE', 'TIME', 'DATETIME', 'SELECT', 'RADIO', 'CHECKBOX', 'CPF', 'CNPJ', 'PHONE', 'MONEY', 'FILE')),
    CONSTRAINT chk_campos_ordem
        CHECK (ordem >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_campos_tenant
    ON campos_dinamicos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_campos_competencia
    ON campos_dinamicos(competencia_id);
CREATE INDEX IF NOT EXISTS idx_campos_nome
    ON campos_dinamicos(tenant_id, competencia_id, nome);
CREATE INDEX IF NOT EXISTS idx_campos_ordem
    ON campos_dinamicos(competencia_id, ordem);
CREATE INDEX IF NOT EXISTS idx_campos_ativo
    ON campos_dinamicos(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE campos_dinamicos IS 'Definicao de campos customizados por competencia';
COMMENT ON COLUMN campos_dinamicos.id IS 'Identificador unico';
COMMENT ON COLUMN campos_dinamicos.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN campos_dinamicos.competencia_id IS 'Competencia a qual o campo pertence';
COMMENT ON COLUMN campos_dinamicos.nome IS 'Nome tecnico do campo (snake_case)';
COMMENT ON COLUMN campos_dinamicos.tipo IS 'Tipo do campo: TEXT, NUMBER, DATE, SELECT, etc';
COMMENT ON COLUMN campos_dinamicos.validacoes IS 'Regras de validacao em JSON (minLength, maxLength, pattern, min, max)';
COMMENT ON COLUMN campos_dinamicos.campo_condicional IS 'Se campo depende de outro para ser exibido';
COMMENT ON COLUMN campos_dinamicos.herdado IS 'Se campo foi herdado de competencia pai';


-- ---------------------------------------------
-- Tabela: opcoes_campo
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS opcoes_campo (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    campo_dinamico_id UUID NOT NULL,
    valor VARCHAR(100) NOT NULL,
    label VARCHAR(200) NOT NULL,
    ordem INTEGER NOT NULL DEFAULT 0,
    selecionado_padrao BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_opcoes_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_opcoes_campo
        FOREIGN KEY (campo_dinamico_id) REFERENCES campos_dinamicos(id) ON DELETE CASCADE,
    CONSTRAINT fk_opcoes_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_opcoes_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_opcoes_valor
        UNIQUE (tenant_id, campo_dinamico_id, valor),

    -- Check Constraints
    CONSTRAINT chk_opcoes_ordem
        CHECK (ordem >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_opcoes_tenant
    ON opcoes_campo(tenant_id);
CREATE INDEX IF NOT EXISTS idx_opcoes_campo
    ON opcoes_campo(campo_dinamico_id);
CREATE INDEX IF NOT EXISTS idx_opcoes_ordem
    ON opcoes_campo(campo_dinamico_id, ordem);
CREATE INDEX IF NOT EXISTS idx_opcoes_ativo
    ON opcoes_campo(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE opcoes_campo IS 'Opcoes para campos tipo SELECT, RADIO e CHECKBOX';
COMMENT ON COLUMN opcoes_campo.id IS 'Identificador unico';
COMMENT ON COLUMN opcoes_campo.campo_dinamico_id IS 'Campo dinamico associado';
COMMENT ON COLUMN opcoes_campo.valor IS 'Valor da opcao (armazenado no banco)';
COMMENT ON COLUMN opcoes_campo.label IS 'Label exibida ao usuario';


-- ---------------------------------------------
-- Tabela: valores_campos_dinamicos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS valores_campos_dinamicos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    campo_dinamico_id UUID NOT NULL,
    valor TEXT,
    valor_numerico DECIMAL(18,6),
    valor_data DATE,
    valor_timestamp TIMESTAMP,
    valor_boolean BOOLEAN,
    origem VARCHAR(20) NOT NULL DEFAULT 'MANUAL',
    confianca DECIMAL(5,2),
    validado BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_valores_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_valores_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id) ON DELETE CASCADE,
    CONSTRAINT fk_valores_campo
        FOREIGN KEY (campo_dinamico_id) REFERENCES campos_dinamicos(id),
    CONSTRAINT fk_valores_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_valores_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_valores_doc_campo
        UNIQUE (tenant_id, documento_id, campo_dinamico_id),

    -- Check Constraints
    CONSTRAINT chk_valores_origem
        CHECK (origem IN ('MANUAL', 'OCR', 'IMPORTACAO', 'API')),
    CONSTRAINT chk_valores_confianca
        CHECK (confianca IS NULL OR (confianca >= 0 AND confianca <= 100))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_valores_tenant
    ON valores_campos_dinamicos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_valores_documento
    ON valores_campos_dinamicos(documento_id);
CREATE INDEX IF NOT EXISTS idx_valores_campo
    ON valores_campos_dinamicos(campo_dinamico_id);
CREATE INDEX IF NOT EXISTS idx_valores_origem
    ON valores_campos_dinamicos(origem);
CREATE INDEX IF NOT EXISTS idx_valores_validado
    ON valores_campos_dinamicos(validado);

-- Comentarios
COMMENT ON TABLE valores_campos_dinamicos IS 'Valores preenchidos dos campos dinamicos para cada documento';
COMMENT ON COLUMN valores_campos_dinamicos.id IS 'Identificador unico';
COMMENT ON COLUMN valores_campos_dinamicos.documento_id IS 'Documento ao qual o valor pertence';
COMMENT ON COLUMN valores_campos_dinamicos.campo_dinamico_id IS 'Campo dinamico ao qual o valor se refere';
COMMENT ON COLUMN valores_campos_dinamicos.valor IS 'Valor em formato texto (universal)';
COMMENT ON COLUMN valores_campos_dinamicos.valor_numerico IS 'Valor numerico para calculos e filtros';
COMMENT ON COLUMN valores_campos_dinamicos.valor_data IS 'Valor data para filtros temporais';
COMMENT ON COLUMN valores_campos_dinamicos.origem IS 'Origem do valor: MANUAL, OCR, IMPORTACAO, API';
COMMENT ON COLUMN valores_campos_dinamicos.confianca IS 'Nivel de confianca (0-100) quando origem = OCR';
COMMENT ON COLUMN valores_campos_dinamicos.validado IS 'Se valor foi validado por usuario';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Dados iniciais de competencias
-- =============================================

-- Competencias principais (nivel 1)
INSERT INTO competencias (tenant_id, codigo, nome, nivel, ordem, created_by)
VALUES
    ('{{tenant_id}}', 'CIVIL', 'Registro Civil de Pessoas Naturais', 1, 1, '{{user_id}}'),
    ('{{tenant_id}}', 'NOTAS', 'Tabelionato de Notas', 1, 2, '{{user_id}}'),
    ('{{tenant_id}}', 'RTD', 'Registro de Titulos e Documentos', 1, 3, '{{user_id}}'),
    ('{{tenant_id}}', 'PROTESTO', 'Protesto de Titulos', 1, 4, '{{user_id}}'),
    ('{{tenant_id}}', 'IMOVEIS', 'Registro de Imoveis', 1, 5, '{{user_id}}');

-- Subcompetencias de CIVIL (nivel 2)
INSERT INTO competencias (tenant_id, competencia_pai_id, codigo, nome, nivel, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'NASCIMENTO',
    'Registro de Nascimento',
    2,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO competencias (tenant_id, competencia_pai_id, codigo, nome, nivel, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'CASAMENTO',
    'Registro de Casamento',
    2,
    2,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO competencias (tenant_id, competencia_pai_id, codigo, nome, nivel, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'OBITO',
    'Registro de Obito',
    2,
    3,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';


-- =============================================
-- Campos dinamicos para CIVIL (campos base)
-- =============================================

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'nome_registrado',
    'Nome do Registrado',
    'TEXT',
    true,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, validacoes, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'data_evento',
    'Data do Evento',
    'DATE',
    true,
    2,
    '{"min": "1900-01-01", "max": "today"}'::jsonb,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'nome_pai',
    'Nome do Pai',
    'TEXT',
    false,
    3,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'nome_mae',
    'Nome da Mae',
    'TEXT',
    true,
    4,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'local_evento',
    'Local do Evento',
    'TEXT',
    true,
    5,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'CIVIL';


-- =============================================
-- Campos dinamicos para NOTAS
-- =============================================

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'partes',
    'Partes Envolvidas',
    'TEXTAREA',
    true,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, validacoes, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'valor',
    'Valor do Ato',
    'MONEY',
    false,
    2,
    '{"min": 0}'::jsonb,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'tipo_ato',
    'Tipo de Ato',
    'SELECT',
    true,
    3,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS';

-- Opcoes para tipo_ato
INSERT INTO opcoes_campo (tenant_id, campo_dinamico_id, valor, label, ordem, created_by)
SELECT
    '{{tenant_id}}',
    cd.id,
    'PROCURACAO',
    'Procuracao',
    1,
    '{{user_id}}'
FROM campos_dinamicos cd
JOIN competencias c ON cd.competencia_id = c.id
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS' AND cd.nome = 'tipo_ato';

INSERT INTO opcoes_campo (tenant_id, campo_dinamico_id, valor, label, ordem, created_by)
SELECT
    '{{tenant_id}}',
    cd.id,
    'ESCRITURA',
    'Escritura Publica',
    2,
    '{{user_id}}'
FROM campos_dinamicos cd
JOIN competencias c ON cd.competencia_id = c.id
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS' AND cd.nome = 'tipo_ato';

INSERT INTO opcoes_campo (tenant_id, campo_dinamico_id, valor, label, ordem, created_by)
SELECT
    '{{tenant_id}}',
    cd.id,
    'ATA',
    'Ata Notarial',
    3,
    '{{user_id}}'
FROM campos_dinamicos cd
JOIN competencias c ON cd.competencia_id = c.id
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'NOTAS' AND cd.nome = 'tipo_ato';


-- =============================================
-- Campos dinamicos para RTD
-- =============================================

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'titulo',
    'Titulo do Documento',
    'TEXT',
    true,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'RTD';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'apresentante',
    'Apresentante',
    'TEXT',
    true,
    2,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'RTD';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'protocolo',
    'Numero do Protocolo',
    'TEXT',
    true,
    3,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'RTD';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'prenotacao',
    'Numero da Prenotacao',
    'TEXT',
    false,
    4,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'RTD';


-- =============================================
-- Campos dinamicos para PROTESTO
-- =============================================

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'devedor',
    'Devedor',
    'TEXT',
    true,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'PROTESTO';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'credor',
    'Credor',
    'TEXT',
    true,
    2,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'PROTESTO';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, validacoes, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'valor',
    'Valor do Titulo',
    'MONEY',
    true,
    3,
    '{"min": 0}'::jsonb,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'PROTESTO';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'data_vencimento',
    'Data de Vencimento',
    'DATE',
    true,
    4,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'PROTESTO';


-- =============================================
-- Campos dinamicos para IMOVEIS
-- =============================================

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'matricula',
    'Numero da Matricula',
    'TEXT',
    true,
    1,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'IMOVEIS';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, validacoes, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'area',
    'Area do Imovel (m2)',
    'NUMBER',
    false,
    2,
    '{"min": 0, "step": 0.01}'::jsonb,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'IMOVEIS';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'confrontacoes',
    'Confrontacoes',
    'TEXTAREA',
    false,
    3,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'IMOVEIS';

INSERT INTO campos_dinamicos (tenant_id, competencia_id, nome, label, tipo, obrigatorio, ordem, created_by)
SELECT
    '{{tenant_id}}',
    c.id,
    'proprietario',
    'Proprietario',
    'TEXT',
    true,
    4,
    '{{user_id}}'
FROM competencias c
WHERE c.tenant_id = '{{tenant_id}}' AND c.codigo = 'IMOVEIS';
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Hierarquia de Competencias:** Suporte a competencias pai/filho (ex: CIVIL > NASCIMENTO) com campo `competencia_pai_id` e nivel de hierarquia limitado a 5 niveis
- **Tipos de Campo:** Suporte a 14 tipos diferentes (TEXT, TEXTAREA, NUMBER, DATE, TIME, DATETIME, SELECT, RADIO, CHECKBOX, CPF, CNPJ, PHONE, MONEY, FILE)
- **Validacoes Flexiveis:** Campo `validacoes` em JSONB permite regras customizadas sem alterar schema
- **Heranca de Campos:** Campo `herdado` identifica campos propagados de competencia pai
- **Campos Condicionais:** Suporte a campos que aparecem baseado em condicoes (campo `condicao` em JSONB)
- **Multiplos Valores:** Tabela `valores_campos_dinamicos` permite diferentes representacoes do mesmo valor (texto, numerico, data, boolean) para performance em queries
- **Rastreabilidade OCR:** Campos `origem` e `confianca` permitem identificar valores extraidos automaticamente e seu nivel de certeza
- **Validacao Humana:** Campo `validado` permite marcar valores revisados por usuario

### 6.2 Consideracoes de Performance

- Indices em `tenant_id` em todas as tabelas para performance multi-tenant
- Indice composto em `(tenant_id, competencia_id, nome)` para busca rapida de campos
- Indice em `(competencia_id, ordem)` para ordenacao eficiente de campos no formulario
- Indice parcial em `ativo = true` para queries de campos ativos
- Campo `nivel` pre-calculado evita queries recursivas na hierarquia
- Tabela `valores_campos_dinamicos` com campos tipados (valor_numerico, valor_data) para filtros rapidos

### 6.3 Notas sobre Migracao de Dados

- Para migrar dados existentes, popular `valores_campos_dinamicos` com `origem = 'IMPORTACAO'`
- Configurar campos dinamicos antes de importar documentos
- Usar transacoes para garantir consistencia entre competencias > campos > opcoes
- Validar hierarquia de competencias para evitar ciclos
- Considerar soft-delete em campos dinamicos que ja possuem valores (manter `ativo = false`)

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
