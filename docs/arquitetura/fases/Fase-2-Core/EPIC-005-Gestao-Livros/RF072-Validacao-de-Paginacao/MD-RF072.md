# Modelo de Dados - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │   livros            │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ modo_paginacao      │  │
└─────────────────┘       │ ...                 │  │
                          └─────────────────────┘  │
                                    │              │
                                    │              │
                          ┌─────────┴──────────┐   │
                          │ paginas_livro      │   │
                          ├────────────────────┤   │
                          │ id (PK)            │   │
                          │ tenant_id (FK)     │<──┘
                          │ livro_id (FK)      │
                          │ numero_pagina      │
                          │ tipo_pagina        │
                          │ numero_folha       │
                          │ estado_validacao   │
                          │ ...                │
                          └────────────────────┘
                                    │
                                    │
                          ┌─────────┴──────────────┐
                          │ validacoes_paginacao   │
                          ├────────────────────────┤
                          │ id (PK)                │
                          │ tenant_id (FK)         │
                          │ pagina_id (FK)         │
                          │ tipo_validacao         │
                          │ resultado              │
                          │ mensagem               │
                          │ ...                    │
                          └────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: paginas_livro

**Descricao:** Armazena as paginas dos livros com controle de numeracao, tipo (frente/verso) e estado de validacao para garantir integridade da paginacao conforme modo do livro (Simplex/Duplex)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| livro_id | UUID | NAO | - | FK para livros |
| numero_pagina | INTEGER | NAO | - | Numero sequencial da pagina |
| numero_folha | INTEGER | NAO | - | Numero da folha fisica |
| tipo_pagina | VARCHAR(10) | NAO | 'FRENTE' | Tipo: FRENTE, VERSO |
| estado_validacao | VARCHAR(20) | NAO | 'PENDENTE' | VALIDA, INVALIDA, PENDENTE, EM_BRANCO |
| arquivo_id | UUID | SIM | NULL | FK para arquivo de imagem da pagina |
| em_branco | BOOLEAN | NAO | false | Indica se pagina esta em branco |
| observacao | TEXT | SIM | NULL | Observacoes sobre a pagina |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_paginas_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_paginas_livro | livro_id | BTREE | Performance em busca por livro |
| idx_paginas_numero | numero_pagina | BTREE | Performance em ordenacao por numero |
| idx_paginas_folha | numero_folha | BTREE | Performance em busca por folha |
| idx_paginas_validacao | estado_validacao | BTREE | Performance em filtragem por estado |
| idx_paginas_created | created_at | BTREE | Performance em ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_paginas_livro | PRIMARY KEY | id | Chave primaria |
| fk_paginas_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_paginas_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_paginas_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria criacao |
| fk_paginas_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria atualizacao |
| uq_paginas_numero | UNIQUE | (tenant_id, livro_id, numero_pagina) | Numero unico por livro e tenant |
| uq_paginas_folha_tipo | UNIQUE | (tenant_id, livro_id, numero_folha, tipo_pagina) | Folha e tipo unicos por livro |
| chk_paginas_numero | CHECK | numero_pagina > 0 | Numero de pagina positivo |
| chk_paginas_folha | CHECK | numero_folha > 0 | Numero de folha positivo |
| chk_paginas_tipo | CHECK | tipo_pagina IN ('FRENTE', 'VERSO') | Tipo valido |
| chk_paginas_estado | CHECK | estado_validacao IN ('VALIDA', 'INVALIDA', 'PENDENTE', 'EM_BRANCO') | Estado valido |

---

### 2.2 Tabela: validacoes_paginacao

**Descricao:** Registra historico de validacoes executadas sobre as paginas, incluindo tipo de validacao, resultado e mensagens de erro ou alerta

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| pagina_id | UUID | SIM | NULL | FK para paginas_livro (NULL para validacoes de livro completo) |
| tipo_validacao | VARCHAR(30) | NAO | - | SEQUENCIA, SIMPLEX, DUPLEX, LACUNA, DUPLICIDADE |
| resultado | VARCHAR(20) | NAO | - | APROVADO, REPROVADO, ALERTA |
| severidade | VARCHAR(20) | NAO | 'MEDIA' | CRITICA, ALTA, MEDIA, BAIXA |
| mensagem | TEXT | NAO | - | Mensagem descritiva do resultado |
| detalhes | JSONB | SIM | NULL | Detalhes adicionais em JSON |
| corrigido | BOOLEAN | NAO | false | Indica se problema foi corrigido |
| correcao_id | UUID | SIM | NULL | FK para registro de correcao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_validacoes_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_validacoes_livro | livro_id | BTREE | Performance em busca por livro |
| idx_validacoes_pagina | pagina_id | BTREE | Performance em busca por pagina |
| idx_validacoes_tipo | tipo_validacao | BTREE | Performance em filtragem por tipo |
| idx_validacoes_resultado | resultado | BTREE | Performance em filtragem por resultado |
| idx_validacoes_severidade | severidade | BTREE | Performance em filtragem por severidade |
| idx_validacoes_corrigido | corrigido | BTREE | Performance em busca por pendencias |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_validacoes_paginacao | PRIMARY KEY | id | Chave primaria |
| fk_validacoes_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_validacoes_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_validacoes_pagina | FOREIGN KEY | pagina_id REFERENCES paginas_livro(id) | Relacionamento com pagina |
| fk_validacoes_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria criacao |
| chk_validacoes_tipo | CHECK | tipo_validacao IN ('SEQUENCIA', 'SIMPLEX', 'DUPLEX', 'LACUNA', 'DUPLICIDADE', 'ORDEM') | Tipo valido |
| chk_validacoes_resultado | CHECK | resultado IN ('APROVADO', 'REPROVADO', 'ALERTA') | Resultado valido |
| chk_validacoes_severidade | CHECK | severidade IN ('CRITICA', 'ALTA', 'MEDIA', 'BAIXA') | Severidade valida |

---

### 2.3 Tabela: correcoes_paginacao

**Descricao:** Registra correcoes aplicadas em problemas de paginacao, incluindo tipo de correcao, justificativa e impacto

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| pagina_id | UUID | SIM | NULL | FK para paginas_livro afetada |
| validacao_id | UUID | NAO | - | FK para validacao que originou correcao |
| tipo_correcao | VARCHAR(30) | NAO | - | INSERIR, RENUMERAR, MARCAR_BRANCO, REMOVER, REORDENAR |
| descricao | TEXT | NAO | - | Descricao da correcao aplicada |
| justificativa | TEXT | NAO | - | Justificativa da correcao |
| valor_anterior | JSONB | SIM | NULL | Estado anterior em JSON |
| valor_posterior | JSONB | SIM | NULL | Estado posterior em JSON |
| impacto | TEXT | SIM | NULL | Descricao do impacto da correcao |
| aprovado_por | UUID | SIM | NULL | Usuario que aprovou correcao |
| aprovado_em | TIMESTAMP | SIM | NULL | Data de aprovacao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_correcoes_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_correcoes_livro | livro_id | BTREE | Performance em busca por livro |
| idx_correcoes_pagina | pagina_id | BTREE | Performance em busca por pagina |
| idx_correcoes_validacao | validacao_id | BTREE | Performance em busca por validacao |
| idx_correcoes_tipo | tipo_correcao | BTREE | Performance em filtragem por tipo |
| idx_correcoes_created | created_at | BTREE | Performance em ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_correcoes_paginacao | PRIMARY KEY | id | Chave primaria |
| fk_correcoes_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_correcoes_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_correcoes_pagina | FOREIGN KEY | pagina_id REFERENCES paginas_livro(id) | Relacionamento com pagina |
| fk_correcoes_validacao | FOREIGN KEY | validacao_id REFERENCES validacoes_paginacao(id) | Relacionamento com validacao |
| fk_correcoes_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria criacao |
| fk_correcoes_aprovado_por | FOREIGN KEY | aprovado_por REFERENCES users(id) | Usuario aprovador |
| chk_correcoes_tipo | CHECK | tipo_correcao IN ('INSERIR', 'RENUMERAR', 'MARCAR_BRANCO', 'REMOVER', 'REORDENAR') | Tipo valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | paginas_livro | Tenant possui muitas paginas |
| tenants | 1:N | validacoes_paginacao | Tenant possui muitas validacoes |
| tenants | 1:N | correcoes_paginacao | Tenant possui muitas correcoes |
| livros | 1:N | paginas_livro | Livro possui muitas paginas |
| livros | 1:N | validacoes_paginacao | Livro possui muitas validacoes |
| livros | 1:N | correcoes_paginacao | Livro possui muitas correcoes |
| paginas_livro | 1:N | validacoes_paginacao | Pagina pode ter multiplas validacoes |
| paginas_livro | 1:N | correcoes_paginacao | Pagina pode ter multiplas correcoes |
| validacoes_paginacao | 1:N | correcoes_paginacao | Validacao pode gerar multiplas correcoes |
| users | 1:N | paginas_livro | Usuario cria/atualiza paginas |
| users | 1:N | validacoes_paginacao | Usuario executa validacoes |
| users | 1:N | correcoes_paginacao | Usuario aplica/aprova correcoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF072 - Validacao de Paginacao
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: paginas_livro
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS paginas_livro (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    numero_pagina INTEGER NOT NULL,
    numero_folha INTEGER NOT NULL,
    tipo_pagina VARCHAR(10) NOT NULL DEFAULT 'FRENTE',
    estado_validacao VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    arquivo_id UUID,
    em_branco BOOLEAN NOT NULL DEFAULT false,
    observacao TEXT,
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
    CONSTRAINT fk_paginas_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_paginas_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_paginas_numero
        UNIQUE (tenant_id, livro_id, numero_pagina),
    CONSTRAINT uq_paginas_folha_tipo
        UNIQUE (tenant_id, livro_id, numero_folha, tipo_pagina),

    -- Check Constraints
    CONSTRAINT chk_paginas_numero
        CHECK (numero_pagina > 0),
    CONSTRAINT chk_paginas_folha
        CHECK (numero_folha > 0),
    CONSTRAINT chk_paginas_tipo
        CHECK (tipo_pagina IN ('FRENTE', 'VERSO')),
    CONSTRAINT chk_paginas_estado
        CHECK (estado_validacao IN ('VALIDA', 'INVALIDA', 'PENDENTE', 'EM_BRANCO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_paginas_tenant
    ON paginas_livro(tenant_id);
CREATE INDEX IF NOT EXISTS idx_paginas_livro
    ON paginas_livro(livro_id);
CREATE INDEX IF NOT EXISTS idx_paginas_numero
    ON paginas_livro(numero_pagina);
CREATE INDEX IF NOT EXISTS idx_paginas_folha
    ON paginas_livro(numero_folha);
CREATE INDEX IF NOT EXISTS idx_paginas_validacao
    ON paginas_livro(estado_validacao);
CREATE INDEX IF NOT EXISTS idx_paginas_created
    ON paginas_livro(created_at);
CREATE INDEX IF NOT EXISTS idx_paginas_ativo
    ON paginas_livro(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE paginas_livro IS 'Paginas dos livros com controle de numeracao e validacao';
COMMENT ON COLUMN paginas_livro.id IS 'Identificador unico da pagina';
COMMENT ON COLUMN paginas_livro.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN paginas_livro.livro_id IS 'Livro ao qual a pagina pertence';
COMMENT ON COLUMN paginas_livro.numero_pagina IS 'Numero sequencial da pagina no livro';
COMMENT ON COLUMN paginas_livro.numero_folha IS 'Numero da folha fisica';
COMMENT ON COLUMN paginas_livro.tipo_pagina IS 'Tipo da pagina: FRENTE ou VERSO';
COMMENT ON COLUMN paginas_livro.estado_validacao IS 'Estado de validacao: VALIDA, INVALIDA, PENDENTE, EM_BRANCO';
COMMENT ON COLUMN paginas_livro.arquivo_id IS 'Arquivo de imagem da pagina';
COMMENT ON COLUMN paginas_livro.em_branco IS 'Indica se pagina esta em branco';


-- ---------------------------------------------
-- Tabela: validacoes_paginacao
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS validacoes_paginacao (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    pagina_id UUID,
    tipo_validacao VARCHAR(30) NOT NULL,
    resultado VARCHAR(20) NOT NULL,
    severidade VARCHAR(20) NOT NULL DEFAULT 'MEDIA',
    mensagem TEXT NOT NULL,
    detalhes JSONB,
    corrigido BOOLEAN NOT NULL DEFAULT false,
    correcao_id UUID,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_validacoes_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_validacoes_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_validacoes_pagina
        FOREIGN KEY (pagina_id) REFERENCES paginas_livro(id),
    CONSTRAINT fk_validacoes_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_validacoes_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_validacoes_tipo
        CHECK (tipo_validacao IN ('SEQUENCIA', 'SIMPLEX', 'DUPLEX', 'LACUNA', 'DUPLICIDADE', 'ORDEM')),
    CONSTRAINT chk_validacoes_resultado
        CHECK (resultado IN ('APROVADO', 'REPROVADO', 'ALERTA')),
    CONSTRAINT chk_validacoes_severidade
        CHECK (severidade IN ('CRITICA', 'ALTA', 'MEDIA', 'BAIXA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_validacoes_tenant
    ON validacoes_paginacao(tenant_id);
CREATE INDEX IF NOT EXISTS idx_validacoes_livro
    ON validacoes_paginacao(livro_id);
CREATE INDEX IF NOT EXISTS idx_validacoes_pagina
    ON validacoes_paginacao(pagina_id);
CREATE INDEX IF NOT EXISTS idx_validacoes_tipo
    ON validacoes_paginacao(tipo_validacao);
CREATE INDEX IF NOT EXISTS idx_validacoes_resultado
    ON validacoes_paginacao(resultado);
CREATE INDEX IF NOT EXISTS idx_validacoes_severidade
    ON validacoes_paginacao(severidade);
CREATE INDEX IF NOT EXISTS idx_validacoes_corrigido
    ON validacoes_paginacao(corrigido);
CREATE INDEX IF NOT EXISTS idx_validacoes_created
    ON validacoes_paginacao(created_at);

-- Comentarios
COMMENT ON TABLE validacoes_paginacao IS 'Historico de validacoes de paginacao executadas';
COMMENT ON COLUMN validacoes_paginacao.id IS 'Identificador unico da validacao';
COMMENT ON COLUMN validacoes_paginacao.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN validacoes_paginacao.livro_id IS 'Livro validado';
COMMENT ON COLUMN validacoes_paginacao.pagina_id IS 'Pagina validada (NULL para validacao de livro completo)';
COMMENT ON COLUMN validacoes_paginacao.tipo_validacao IS 'Tipo de validacao: SEQUENCIA, SIMPLEX, DUPLEX, LACUNA, DUPLICIDADE, ORDEM';
COMMENT ON COLUMN validacoes_paginacao.resultado IS 'Resultado: APROVADO, REPROVADO, ALERTA';
COMMENT ON COLUMN validacoes_paginacao.severidade IS 'Severidade: CRITICA, ALTA, MEDIA, BAIXA';
COMMENT ON COLUMN validacoes_paginacao.mensagem IS 'Mensagem descritiva do resultado';
COMMENT ON COLUMN validacoes_paginacao.detalhes IS 'Detalhes adicionais em formato JSON';
COMMENT ON COLUMN validacoes_paginacao.corrigido IS 'Indica se problema foi corrigido';


-- ---------------------------------------------
-- Tabela: correcoes_paginacao
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS correcoes_paginacao (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    pagina_id UUID,
    validacao_id UUID NOT NULL,
    tipo_correcao VARCHAR(30) NOT NULL,
    descricao TEXT NOT NULL,
    justificativa TEXT NOT NULL,
    valor_anterior JSONB,
    valor_posterior JSONB,
    impacto TEXT,
    aprovado_por UUID,
    aprovado_em TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_correcoes_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_correcoes_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_correcoes_pagina
        FOREIGN KEY (pagina_id) REFERENCES paginas_livro(id),
    CONSTRAINT fk_correcoes_validacao
        FOREIGN KEY (validacao_id) REFERENCES validacoes_paginacao(id),
    CONSTRAINT fk_correcoes_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_correcoes_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_correcoes_aprovado_por
        FOREIGN KEY (aprovado_por) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_correcoes_tipo
        CHECK (tipo_correcao IN ('INSERIR', 'RENUMERAR', 'MARCAR_BRANCO', 'REMOVER', 'REORDENAR'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_correcoes_tenant
    ON correcoes_paginacao(tenant_id);
CREATE INDEX IF NOT EXISTS idx_correcoes_livro
    ON correcoes_paginacao(livro_id);
CREATE INDEX IF NOT EXISTS idx_correcoes_pagina
    ON correcoes_paginacao(pagina_id);
CREATE INDEX IF NOT EXISTS idx_correcoes_validacao
    ON correcoes_paginacao(validacao_id);
CREATE INDEX IF NOT EXISTS idx_correcoes_tipo
    ON correcoes_paginacao(tipo_correcao);
CREATE INDEX IF NOT EXISTS idx_correcoes_created
    ON correcoes_paginacao(created_at);
CREATE INDEX IF NOT EXISTS idx_correcoes_aprovado
    ON correcoes_paginacao(aprovado_em);

-- Comentarios
COMMENT ON TABLE correcoes_paginacao IS 'Registro de correcoes aplicadas em problemas de paginacao';
COMMENT ON COLUMN correcoes_paginacao.id IS 'Identificador unico da correcao';
COMMENT ON COLUMN correcoes_paginacao.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN correcoes_paginacao.livro_id IS 'Livro corrigido';
COMMENT ON COLUMN correcoes_paginacao.pagina_id IS 'Pagina afetada pela correcao';
COMMENT ON COLUMN correcoes_paginacao.validacao_id IS 'Validacao que originou a correcao';
COMMENT ON COLUMN correcoes_paginacao.tipo_correcao IS 'Tipo: INSERIR, RENUMERAR, MARCAR_BRANCO, REMOVER, REORDENAR';
COMMENT ON COLUMN correcoes_paginacao.descricao IS 'Descricao da correcao aplicada';
COMMENT ON COLUMN correcoes_paginacao.justificativa IS 'Justificativa da correcao';
COMMENT ON COLUMN correcoes_paginacao.valor_anterior IS 'Estado anterior em formato JSON';
COMMENT ON COLUMN correcoes_paginacao.valor_posterior IS 'Estado posterior em formato JSON';
COMMENT ON COLUMN correcoes_paginacao.impacto IS 'Descricao do impacto da correcao';
COMMENT ON COLUMN correcoes_paginacao.aprovado_por IS 'Usuario que aprovou a correcao';
COMMENT ON COLUMN correcoes_paginacao.aprovado_em IS 'Data de aprovacao da correcao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para as tabelas de validacao de paginacao
-- Os registros serao criados dinamicamente conforme uso do sistema
```

---

## 6. Observacoes

- **Multi-tenancy:** Todas as tabelas incluem tenant_id para isolamento de dados entre cartorios
- **Auditoria Completa:** Todas as tabelas possuem campos de auditoria (created_at, created_by, updated_at, updated_by)
- **Validacao Simplex vs Duplex:** O tipo de validacao aplicado depende do campo modo_paginacao na tabela livros
- **Estado de Validacao:** Permite rastreamento do estado de cada pagina (VALIDA, INVALIDA, PENDENTE, EM_BRANCO)
- **Historico de Validacoes:** Tabela validacoes_paginacao mantém historico completo de todas validacoes executadas
- **Rastreabilidade de Correcoes:** Tabela correcoes_paginacao permite rastrear todas correcoes aplicadas, com referencia a validacao original
- **Flexibilidade JSONB:** Uso de JSONB em detalhes, valor_anterior e valor_posterior permite armazenar informacoes adicionais sem necessidade de alterar schema
- **Indices de Performance:** Indices criados para otimizar queries por tenant, livro, pagina, tipo e data
- **Constraints de Integridade:**
  - Unique constraints garantem que nao haja duplicidade de numeros de pagina
  - Check constraints garantem valores validos para enums
  - Foreign keys garantem integridade referencial
- **Suporte a Correcoes em Lote:** Estrutura permite implementar correcoes em lote mantendo rastreabilidade individual
- **Severidade de Problemas:** Campo severidade permite priorizar correcoes (CRITICA, ALTA, MEDIA, BAIXA)
- **Aprovacao de Correcoes:** Campos aprovado_por e aprovado_em permitem workflow de aprovacao de correcoes criticas
- **Performance:** Indices parciais (WHERE ativo = true) otimizam queries que filtram apenas registros ativos

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
