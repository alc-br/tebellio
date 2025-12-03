# Modelo de Dados - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────────┐
│    tenants      │       │    livros               │
├─────────────────┤       ├─────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                 │
│ nome            │  │    │ tenant_id (FK)          │──┐
│ ...             │  └───>│ modo_paginacao          │  │
└─────────────────┘       │ ...                     │  │
                          └─────────────────────────┘  │
                                    │                  │
                                    │                  │
                          ┌─────────┴─────────┐        │
                          │ folhas_livro      │        │
                          ├───────────────────┤        │
                          │ id (PK)           │        │
                          │ tenant_id (FK)    │<───────┘
                          │ livro_id (FK)     │
                          │ numero_folha      │
                          │ ...               │
                          └───────────────────┘
                                    │
                                    │
                          ┌─────────┴─────────┐
                          │ paginas_livro     │
                          ├───────────────────┤
                          │ id (PK)           │
                          │ tenant_id (FK)    │
                          │ folha_id (FK)     │
                          │ livro_id (FK)     │
                          │ documento_id (FK) │
                          │ numero_pagina     │
                          │ lado              │
                          │ estado_verso      │
                          │ ...               │
                          └───────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: livros

**Descricao:** Armazena informacoes dos livros notariais com configuracao de modo de paginacao (Simplex ou Duplex)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| codigo | VARCHAR(50) | NAO | - | Codigo do livro |
| tipo_livro_id | UUID | NAO | - | FK para tipos_livro |
| modo_paginacao | VARCHAR(20) | NAO | - | SIMPLEX ou DUPLEX |
| data_abertura | DATE | NAO | - | Data de abertura do livro |
| data_encerramento | DATE | SIM | NULL | Data de encerramento |
| status | VARCHAR(20) | NAO | 'ABERTO' | ABERTO, ENCERRADO, ARQUIVADO |
| pode_alterar_modo | BOOLEAN | NAO | true | Se o modo de paginacao pode ser alterado |
| primeira_pagina_inserida | BOOLEAN | NAO | false | Se ja tem paginas (trava alteracao de modo) |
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
| idx_livros_codigo | codigo | BTREE | Busca por codigo |
| idx_livros_tipo | tipo_livro_id | BTREE | Performance em joins com tipos |
| idx_livros_status | status | BTREE | Filtragem por status |
| idx_livros_modo | modo_paginacao | BTREE | Filtragem por modo de paginacao |
| idx_livros_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros | PRIMARY KEY | id | Chave primaria |
| fk_livros_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_tipo | FOREIGN KEY | tipo_livro_id REFERENCES tipos_livro(id) | Tipo do livro |
| fk_livros_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_livros_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_livros_codigo | UNIQUE | (tenant_id, codigo) | Codigo unico por tenant |
| chk_livros_modo | CHECK | modo_paginacao IN ('SIMPLEX', 'DUPLEX') | Apenas modos validos |
| chk_livros_status | CHECK | status IN ('ABERTO', 'ENCERRADO', 'ARQUIVADO') | Apenas status validos |

---

### 2.2 Tabela: folhas_livro

**Descricao:** Representa as folhas fisicas de um livro (cada folha pode ter frente e verso em modo DUPLEX)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| numero_folha | INTEGER | NAO | - | Numero sequencial da folha no livro |
| tem_frente | BOOLEAN | NAO | false | Se a frente foi inserida |
| tem_verso | BOOLEAN | NAO | false | Se o verso foi inserido |
| folha_completa | BOOLEAN | NAO | false | Se a folha esta completa (calculado) |
| observacoes | TEXT | SIM | NULL | Observacoes sobre a folha |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_folhas_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_folhas_livro | livro_id | BTREE | Performance em joins com livros |
| idx_folhas_numero | (livro_id, numero_folha) | BTREE | Busca por numero de folha |
| idx_folhas_completa | folha_completa | BTREE | Filtragem de folhas completas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_folhas_livro | PRIMARY KEY | id | Chave primaria |
| fk_folhas_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_folhas_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_folhas_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_folhas_numero | UNIQUE | (livro_id, numero_folha) | Numero de folha unico por livro |
| chk_folhas_numero | CHECK | numero_folha > 0 | Numero de folha positivo |

---

### 2.3 Tabela: paginas_livro

**Descricao:** Representa as paginas individuais do livro (uma ou duas por folha conforme modo de paginacao)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| folha_id | UUID | NAO | - | FK para folhas_livro |
| documento_id | UUID | SIM | NULL | FK para documentos (imagem da pagina) |
| numero_pagina | INTEGER | NAO | - | Numero sequencial da pagina no livro |
| lado | VARCHAR(10) | SIM | NULL | FRENTE ou VERSO (NULL para SIMPLEX) |
| estado_verso | VARCHAR(20) | SIM | NULL | PENDENTE, PREENCHIDO, EM_BRANCO, INUTILIZADO |
| tem_imagem | BOOLEAN | NAO | false | Se tem imagem associada |
| data_insercao | TIMESTAMP | SIM | NULL | Data de insercao da imagem |
| observacoes | TEXT | SIM | NULL | Observacoes sobre a pagina |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_paginas_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_paginas_livro | livro_id | BTREE | Performance em joins com livros |
| idx_paginas_folha | folha_id | BTREE | Performance em joins com folhas |
| idx_paginas_documento | documento_id | BTREE | Performance em joins com documentos |
| idx_paginas_numero | (livro_id, numero_pagina) | BTREE | Busca por numero de pagina |
| idx_paginas_lado | lado | BTREE | Filtragem por lado (frente/verso) |
| idx_paginas_estado | estado_verso | BTREE | Filtragem por estado do verso |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_paginas_livro | PRIMARY KEY | id | Chave primaria |
| fk_paginas_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_paginas_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_paginas_folha | FOREIGN KEY | folha_id REFERENCES folhas_livro(id) | Relacionamento com folha |
| fk_paginas_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Imagem da pagina |
| fk_paginas_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_paginas_numero | UNIQUE | (livro_id, numero_pagina) | Numero de pagina unico por livro |
| chk_paginas_numero | CHECK | numero_pagina > 0 | Numero de pagina positivo |
| chk_paginas_lado | CHECK | lado IN ('FRENTE', 'VERSO') OR lado IS NULL | Apenas lados validos |
| chk_paginas_estado | CHECK | estado_verso IN ('PENDENTE', 'PREENCHIDO', 'EM_BRANCO', 'INUTILIZADO') OR estado_verso IS NULL | Apenas estados validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | livros | Tenant possui muitos livros |
| tipos_livro | 1:N | livros | Tipo de livro possui muitos livros |
| livros | 1:N | folhas_livro | Livro possui muitas folhas |
| folhas_livro | 1:N | paginas_livro | Folha possui uma ou duas paginas (conforme modo) |
| livros | 1:N | paginas_livro | Livro possui muitas paginas |
| documentos | 1:1 | paginas_livro | Documento (imagem) vinculado a uma pagina |
| users | 1:N | livros | Usuario cria/atualiza livros |
| users | 1:N | folhas_livro | Usuario cria/atualiza folhas |
| users | 1:N | paginas_livro | Usuario cria/atualiza paginas |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF016 - Controle de Paginacao (Frente/Verso)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: livros
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    codigo VARCHAR(50) NOT NULL,
    tipo_livro_id UUID NOT NULL,
    modo_paginacao VARCHAR(20) NOT NULL,
    data_abertura DATE NOT NULL,
    data_encerramento DATE,
    status VARCHAR(20) NOT NULL DEFAULT 'ABERTO',
    pode_alterar_modo BOOLEAN NOT NULL DEFAULT true,
    primeira_pagina_inserida BOOLEAN NOT NULL DEFAULT false,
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
        FOREIGN KEY (tipo_livro_id) REFERENCES tipos_livro(id),
    CONSTRAINT fk_livros_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_codigo
        UNIQUE (tenant_id, codigo),

    -- Check Constraints
    CONSTRAINT chk_livros_modo
        CHECK (modo_paginacao IN ('SIMPLEX', 'DUPLEX')),
    CONSTRAINT chk_livros_status
        CHECK (status IN ('ABERTO', 'ENCERRADO', 'ARQUIVADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_tenant
    ON livros(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_codigo
    ON livros(codigo);
CREATE INDEX IF NOT EXISTS idx_livros_tipo
    ON livros(tipo_livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_status
    ON livros(status);
CREATE INDEX IF NOT EXISTS idx_livros_modo
    ON livros(modo_paginacao);
CREATE INDEX IF NOT EXISTS idx_livros_created
    ON livros(created_at);
CREATE INDEX IF NOT EXISTS idx_livros_ativo
    ON livros(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros IS 'Livros notariais com configuracao de modo de paginacao';
COMMENT ON COLUMN livros.id IS 'Identificador unico do livro';
COMMENT ON COLUMN livros.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros.codigo IS 'Codigo identificador do livro';
COMMENT ON COLUMN livros.modo_paginacao IS 'Modo de paginacao: SIMPLEX (1 pagina/folha) ou DUPLEX (2 paginas/folha)';
COMMENT ON COLUMN livros.pode_alterar_modo IS 'Indica se o modo de paginacao ainda pode ser alterado';
COMMENT ON COLUMN livros.primeira_pagina_inserida IS 'Indica se ja foi inserida a primeira pagina (trava alteracao de modo)';


-- ---------------------------------------------
-- Tabela: folhas_livro
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS folhas_livro (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    numero_folha INTEGER NOT NULL,
    tem_frente BOOLEAN NOT NULL DEFAULT false,
    tem_verso BOOLEAN NOT NULL DEFAULT false,
    folha_completa BOOLEAN NOT NULL DEFAULT false,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_folhas_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_folhas_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_folhas_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_folhas_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_folhas_numero
        UNIQUE (livro_id, numero_folha),

    -- Check Constraints
    CONSTRAINT chk_folhas_numero
        CHECK (numero_folha > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_folhas_tenant
    ON folhas_livro(tenant_id);
CREATE INDEX IF NOT EXISTS idx_folhas_livro
    ON folhas_livro(livro_id);
CREATE INDEX IF NOT EXISTS idx_folhas_numero
    ON folhas_livro(livro_id, numero_folha);
CREATE INDEX IF NOT EXISTS idx_folhas_completa
    ON folhas_livro(folha_completa);

-- Comentarios
COMMENT ON TABLE folhas_livro IS 'Folhas fisicas dos livros (cada folha pode ter frente e verso)';
COMMENT ON COLUMN folhas_livro.id IS 'Identificador unico da folha';
COMMENT ON COLUMN folhas_livro.numero_folha IS 'Numero sequencial da folha no livro';
COMMENT ON COLUMN folhas_livro.tem_frente IS 'Indica se a frente da folha foi inserida';
COMMENT ON COLUMN folhas_livro.tem_verso IS 'Indica se o verso da folha foi inserido';
COMMENT ON COLUMN folhas_livro.folha_completa IS 'Indica se a folha esta completa (frente e verso quando aplicavel)';


-- ---------------------------------------------
-- Tabela: paginas_livro
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS paginas_livro (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    folha_id UUID NOT NULL,
    documento_id UUID,
    numero_pagina INTEGER NOT NULL,
    lado VARCHAR(10),
    estado_verso VARCHAR(20),
    tem_imagem BOOLEAN NOT NULL DEFAULT false,
    data_insercao TIMESTAMP,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_paginas_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_paginas_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_paginas_folha
        FOREIGN KEY (folha_id) REFERENCES folhas_livro(id),
    CONSTRAINT fk_paginas_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_paginas_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_paginas_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_paginas_numero
        UNIQUE (livro_id, numero_pagina),

    -- Check Constraints
    CONSTRAINT chk_paginas_numero
        CHECK (numero_pagina > 0),
    CONSTRAINT chk_paginas_lado
        CHECK (lado IN ('FRENTE', 'VERSO') OR lado IS NULL),
    CONSTRAINT chk_paginas_estado
        CHECK (estado_verso IN ('PENDENTE', 'PREENCHIDO', 'EM_BRANCO', 'INUTILIZADO') OR estado_verso IS NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_paginas_tenant
    ON paginas_livro(tenant_id);
CREATE INDEX IF NOT EXISTS idx_paginas_livro
    ON paginas_livro(livro_id);
CREATE INDEX IF NOT EXISTS idx_paginas_folha
    ON paginas_livro(folha_id);
CREATE INDEX IF NOT EXISTS idx_paginas_documento
    ON paginas_livro(documento_id);
CREATE INDEX IF NOT EXISTS idx_paginas_numero
    ON paginas_livro(livro_id, numero_pagina);
CREATE INDEX IF NOT EXISTS idx_paginas_lado
    ON paginas_livro(lado);
CREATE INDEX IF NOT EXISTS idx_paginas_estado
    ON paginas_livro(estado_verso);

-- Comentarios
COMMENT ON TABLE paginas_livro IS 'Paginas individuais dos livros (uma ou duas por folha conforme modo)';
COMMENT ON COLUMN paginas_livro.id IS 'Identificador unico da pagina';
COMMENT ON COLUMN paginas_livro.numero_pagina IS 'Numero sequencial da pagina no livro';
COMMENT ON COLUMN paginas_livro.lado IS 'Lado da folha: FRENTE ou VERSO (NULL para modo SIMPLEX)';
COMMENT ON COLUMN paginas_livro.estado_verso IS 'Estado do verso: PENDENTE, PREENCHIDO, EM_BRANCO, INUTILIZADO';
COMMENT ON COLUMN paginas_livro.tem_imagem IS 'Indica se tem imagem associada';
COMMENT ON COLUMN paginas_livro.data_insercao IS 'Data de insercao da imagem da pagina';


-- ---------------------------------------------
-- Trigger para atualizar folha_completa
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION atualizar_folha_completa()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE folhas_livro
    SET folha_completa = (
        SELECT
            CASE
                WHEN l.modo_paginacao = 'SIMPLEX' THEN fl.tem_frente
                WHEN l.modo_paginacao = 'DUPLEX' THEN fl.tem_frente AND (fl.tem_verso OR EXISTS (
                    SELECT 1 FROM paginas_livro p
                    WHERE p.folha_id = fl.id AND p.lado = 'VERSO' AND p.estado_verso = 'EM_BRANCO'
                ))
                ELSE false
            END
        FROM folhas_livro fl
        INNER JOIN livros l ON fl.livro_id = l.id
        WHERE fl.id = NEW.folha_id
    )
    WHERE id = NEW.folha_id;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_atualizar_folha_completa
    AFTER INSERT OR UPDATE ON paginas_livro
    FOR EACH ROW
    EXECUTE FUNCTION atualizar_folha_completa();


-- ---------------------------------------------
-- Trigger para bloquear alteracao de modo
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION bloquear_alteracao_modo()
RETURNS TRIGGER AS $$
BEGIN
    -- Se ja tem paginas, nao pode alterar modo
    IF NEW.primeira_pagina_inserida = true AND OLD.modo_paginacao != NEW.modo_paginacao THEN
        RAISE EXCEPTION 'Nao e possivel alterar o modo de paginacao apos inserir a primeira pagina';
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_bloquear_alteracao_modo
    BEFORE UPDATE ON livros
    FOR EACH ROW
    EXECUTE FUNCTION bloquear_alteracao_modo();


-- ---------------------------------------------
-- Trigger para marcar primeira pagina inserida
-- ---------------------------------------------
CREATE OR REPLACE FUNCTION marcar_primeira_pagina()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE livros
    SET primeira_pagina_inserida = true,
        pode_alterar_modo = false
    WHERE id = NEW.livro_id AND primeira_pagina_inserida = false;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_marcar_primeira_pagina
    AFTER INSERT ON paginas_livro
    FOR EACH ROW
    EXECUTE FUNCTION marcar_primeira_pagina();
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para RF016
-- As tabelas serao populadas durante o uso do sistema
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Modo de Paginacao Imutavel:** Campo `primeira_pagina_inserida` e `pode_alterar_modo` garantem que o modo nao pode ser alterado apos a primeira pagina, conforme RN-016.1

- **Tabela Folhas Separada:** Criacao de tabela `folhas_livro` para representar folhas fisicas, facilitando navegacao em modo DUPLEX

- **Campo lado em Paginas:** Campo `lado` permite diferenciar FRENTE e VERSO em modo DUPLEX, sendo NULL em modo SIMPLEX

- **Estados do Verso:** Campo `estado_verso` permite marcar verso como EM_BRANCO, PENDENTE, PREENCHIDO ou INUTILIZADO

- **Calculo Automatico:** Triggers calculam automaticamente se a folha esta completa baseado no modo de paginacao

### 6.2 Consideracoes de Performance

- Indices compostos em `(livro_id, numero_folha)` e `(livro_id, numero_pagina)` para buscas rapidas

- Indice parcial em `ativo` para queries que filtram apenas registros ativos

- Indices em campos de FK para melhorar performance de JOINs

### 6.3 Regras de Negocio Implementadas

- **RN-016.1:** Trigger `trg_bloquear_alteracao_modo` impede alteracao de modo apos primeira pagina

- **RN-016.2:** Constraint `chk_paginas_lado` valida que lado e FRENTE ou VERSO em modo DUPLEX

- **RN-016.3:** Calculo de numero de pagina baseado em folha e lado (implementado em camada de aplicacao)

- **RN-016.4:** Validacao de sequencia frente-verso (implementado em camada de aplicacao)

- **RN-016.5:** Campo `estado_verso` permite marcar verso como EM_BRANCO

- **RN-016.6:** Estrutura permite navegacao por folha ou por pagina conforme modo

### 6.4 Migracao de Dados

- Sistema novo, sem necessidade de migracao de dados existentes

- Livros criados devem ter modo_paginacao definido na criacao

- Validacoes em triggers garantem integridade desde o inicio

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
