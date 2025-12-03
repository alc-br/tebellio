# Modelo de Dados - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌────────────────────────┐       ┌──────────────────────────┐
│    tenants      │       │       livros           │       │  livros_fechamentos      │
├─────────────────┤       ├────────────────────────┤       ├──────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                │──┐    │ id (PK)                  │
│ nome            │  │    │ tenant_id (FK)         │  │    │ tenant_id (FK)           │──┐
│ ...             │  └───>│ status                 │  └───>│ livro_id (FK)            │  │
└─────────────────┘       │ data_fechamento        │       │ motivo_fechamento        │  │
                          │ motivo_fechamento      │       │ status_termo             │  │
                          │ termo_encerramento_id  │       │ primeiro_ato_numero      │  │
                          │ ...                    │       │ ultimo_ato_numero        │  │
                          └────────────────────────┘       │ total_atos               │  │
                                        │                  │ folhas_utilizadas        │  │
                                        │                  │ ...                      │  │
                                        │                  └──────────────────────────┘  │
                          ┌─────────────┴────────┐                       │              │
                          │ livros_reaberturas   │                       │              │
                          ├──────────────────────┤                       │              │
                          │ id (PK)              │                       │              │
                          │ tenant_id (FK)       │<──────────────────────┘              │
                          │ livro_id (FK)        │                                      │
                          │ fechamento_id (FK)   │                                      │
                          │ motivo_reabertura    │                                      │
                          │ justificativa        │                                      │
                          │ aprovado_por         │                                      │
                          │ ...                  │                                      │
                          └──────────────────────┘                                      │
                                                                                        │
                          ┌─────────────────────────┐                                  │
                          │ livros_arquivamentos    │                                  │
                          ├─────────────────────────┤                                  │
                          │ id (PK)                 │                                  │
                          │ tenant_id (FK)          │<─────────────────────────────────┘
                          │ livro_id (FK)           │
                          │ data_arquivamento       │
                          │ ...                     │
                          └─────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: livros (Alteracoes)

**Descricao:** Adicao de campos para controle de fechamento na tabela livros existente

#### Campos Adicionados

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| data_fechamento | TIMESTAMP | SIM | NULL | Data e hora do fechamento do livro |
| motivo_fechamento | VARCHAR(50) | SIM | NULL | Motivo do fechamento (LIMITE_FOLHAS, ENCERRAMENTO_ANUAL, SUBSTITUICAO, ORDEM_JUDICIAL, OUTRO) |
| justificativa_fechamento | TEXT | SIM | NULL | Justificativa detalhada do fechamento |
| termo_encerramento_id | UUID | SIM | NULL | FK para documento do termo de encerramento |
| fechado_por | UUID | SIM | NULL | Usuario que realizou o fechamento |

#### Valores Enum para motivo_fechamento

| Valor | Descricao |
|-------|-----------|
| LIMITE_FOLHAS | Atingiu limite de folhas |
| ENCERRAMENTO_ANUAL | Fechamento anual obrigatorio |
| SUBSTITUICAO | Abertura de novo livro |
| ORDEM_JUDICIAL | Determinacao judicial |
| OUTRO | Outro motivo (informar justificativa) |

---

### 2.2 Tabela: livros_fechamentos

**Descricao:** Historico de fechamentos de livros com estatisticas e informacoes do termo de encerramento

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| livro_id | UUID | NAO | - | FK para livros |
| motivo_fechamento | VARCHAR(50) | NAO | - | Motivo do fechamento |
| justificativa | TEXT | SIM | NULL | Justificativa detalhada |
| primeiro_ato_numero | VARCHAR(50) | SIM | NULL | Numero do primeiro ato |
| primeiro_ato_data | DATE | SIM | NULL | Data do primeiro ato |
| ultimo_ato_numero | VARCHAR(50) | SIM | NULL | Numero do ultimo ato |
| ultimo_ato_data | DATE | SIM | NULL | Data do ultimo ato |
| total_atos | INTEGER | NAO | 0 | Total de atos registrados |
| total_folhas | INTEGER | SIM | NULL | Total de folhas do livro |
| folhas_utilizadas | INTEGER | SIM | NULL | Folhas utilizadas |
| folhas_em_branco | INTEGER | SIM | NULL | Folhas em branco inutilizadas |
| paginas_preenchidas | INTEGER | SIM | NULL | Total de paginas preenchidas |
| tem_pendencias | BOOLEAN | NAO | false | Indica se havia pendencias no fechamento |
| descricao_pendencias | TEXT | SIM | NULL | Descricao das pendencias |
| termo_encerramento_id | UUID | SIM | NULL | FK para documento do termo |
| status_termo | VARCHAR(30) | NAO | 'PENDENTE' | Status do termo (PENDENTE, GERADO, ASSINADO, INVALIDADO) |
| modelo_termo_usado | VARCHAR(100) | SIM | NULL | Nome do modelo usado |
| observacoes_termo | TEXT | SIM | NULL | Observacoes adicionadas ao termo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo (false se reabertura invalidou) |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou (quem fechou) |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_fechamentos_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_livros_fechamentos_livro | livro_id | BTREE | Performance em consultas por livro |
| idx_livros_fechamentos_created | created_at | BTREE | Performance em ordenacao |
| idx_livros_fechamentos_status_termo | status_termo | BTREE | Performance em filtros por status |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_fechamentos | PRIMARY KEY | id | Chave primaria |
| fk_livros_fechamentos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_fechamentos_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_livros_fechamentos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_livros_fechamentos_termo | FOREIGN KEY | termo_encerramento_id REFERENCES documentos(id) | Termo de encerramento |
| chk_livros_fechamentos_total_atos | CHECK | total_atos >= 0 | Total de atos nao negativo |
| chk_livros_fechamentos_folhas | CHECK | folhas_em_branco >= 0 AND folhas_utilizadas >= 0 | Folhas nao negativas |

---

### 2.3 Tabela: livros_reaberturas

**Descricao:** Historico de reaberturas de livros fechados com controle de aprovacao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| fechamento_id | UUID | NAO | - | FK para fechamento sendo revertido |
| motivo_reabertura | VARCHAR(50) | NAO | - | Motivo da reabertura (ERRO_FECHAMENTO, ORDEM_JUDICIAL, CORRECAO, COMPLEMENTO) |
| justificativa | TEXT | NAO | - | Justificativa detalhada obrigatoria |
| documento_comprobatorio_id | UUID | SIM | NULL | FK para documento comprobatorio |
| requer_aprovacao | BOOLEAN | NAO | true | Se requer aprovacao de nivel superior |
| status_aprovacao | VARCHAR(30) | NAO | 'PENDENTE' | Status da aprovacao (PENDENTE, APROVADO, REJEITADO) |
| solicitado_por | UUID | NAO | - | Usuario que solicitou |
| data_solicitacao | TIMESTAMP | NAO | NOW() | Data da solicitacao |
| aprovado_por | UUID | SIM | NULL | Usuario que aprovou/rejeitou |
| data_aprovacao | TIMESTAMP | SIM | NULL | Data da aprovacao/rejeicao |
| motivo_rejeicao | TEXT | SIM | NULL | Motivo da rejeicao (se aplicavel) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_reaberturas_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_livros_reaberturas_livro | livro_id | BTREE | Performance em consultas por livro |
| idx_livros_reaberturas_fechamento | fechamento_id | BTREE | Performance em consultas por fechamento |
| idx_livros_reaberturas_status | status_aprovacao | BTREE | Performance em filtros por status |
| idx_livros_reaberturas_solicitante | solicitado_por | BTREE | Performance em consultas por solicitante |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_reaberturas | PRIMARY KEY | id | Chave primaria |
| fk_livros_reaberturas_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_reaberturas_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_livros_reaberturas_fechamento | FOREIGN KEY | fechamento_id REFERENCES livros_fechamentos(id) | Fechamento sendo revertido |
| fk_livros_reaberturas_solicitado_por | FOREIGN KEY | solicitado_por REFERENCES users(id) | Usuario solicitante |
| fk_livros_reaberturas_aprovado_por | FOREIGN KEY | aprovado_por REFERENCES users(id) | Usuario aprovador |

---

### 2.4 Tabela: livros_arquivamentos

**Descricao:** Historico de arquivamentos de livros fechados para area historica

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| livro_id | UUID | NAO | - | FK para livros |
| data_arquivamento | TIMESTAMP | NAO | NOW() | Data do arquivamento |
| tempo_desde_fechamento_dias | INTEGER | SIM | NULL | Dias decorridos desde o fechamento |
| criterios_atendidos | JSONB | SIM | NULL | JSON com criterios atendidos |
| observacoes | TEXT | SIM | NULL | Observacoes do arquivamento |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_arquivamentos_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_livros_arquivamentos_livro | livro_id | BTREE | Performance em consultas por livro |
| idx_livros_arquivamentos_data | data_arquivamento | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_arquivamentos | PRIMARY KEY | id | Chave primaria |
| fk_livros_arquivamentos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_arquivamentos_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Relacionamento com livro |
| fk_livros_arquivamentos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_livros_arquivamentos_livro | UNIQUE | (tenant_id, livro_id) | Um arquivamento por livro por tenant |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | livros | Tenant possui muitos livros |
| tenants | 1:N | livros_fechamentos | Tenant possui muitos fechamentos |
| tenants | 1:N | livros_reaberturas | Tenant possui muitas reaberturas |
| tenants | 1:N | livros_arquivamentos | Tenant possui muitos arquivamentos |
| livros | 1:N | livros_fechamentos | Livro pode ter multiplos fechamentos (historico) |
| livros | 1:N | livros_reaberturas | Livro pode ter multiplas reaberturas |
| livros | 1:1 | livros_arquivamentos | Livro pode ter um arquivamento |
| livros_fechamentos | 1:N | livros_reaberturas | Fechamento pode ser revertido por reabertura |
| users | 1:N | livros_fechamentos | Usuario cria fechamentos |
| users | 1:N | livros_reaberturas | Usuario solicita/aprova reaberturas |
| users | 1:N | livros_arquivamentos | Usuario arquiva livros |
| documentos | 1:N | livros_fechamentos | Documento de termo de encerramento |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF063 - Fechamento de Livro
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Alteracoes na Tabela: livros
-- ---------------------------------------------
ALTER TABLE livros
ADD COLUMN IF NOT EXISTS data_fechamento TIMESTAMP,
ADD COLUMN IF NOT EXISTS motivo_fechamento VARCHAR(50),
ADD COLUMN IF NOT EXISTS justificativa_fechamento TEXT,
ADD COLUMN IF NOT EXISTS termo_encerramento_id UUID,
ADD COLUMN IF NOT EXISTS fechado_por UUID;

-- Constraint para motivo_fechamento
ALTER TABLE livros
ADD CONSTRAINT chk_livros_motivo_fechamento
    CHECK (motivo_fechamento IN ('LIMITE_FOLHAS', 'ENCERRAMENTO_ANUAL', 'SUBSTITUICAO', 'ORDEM_JUDICIAL', 'OUTRO'));

-- Foreign Key para termo de encerramento
ALTER TABLE livros
ADD CONSTRAINT fk_livros_termo_encerramento
    FOREIGN KEY (termo_encerramento_id) REFERENCES documentos(id);

-- Foreign Key para usuario que fechou
ALTER TABLE livros
ADD CONSTRAINT fk_livros_fechado_por
    FOREIGN KEY (fechado_por) REFERENCES users(id);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_data_fechamento
    ON livros(data_fechamento);
CREATE INDEX IF NOT EXISTS idx_livros_motivo_fechamento
    ON livros(motivo_fechamento);


-- ---------------------------------------------
-- Tabela: livros_fechamentos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_fechamentos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    motivo_fechamento VARCHAR(50) NOT NULL,
    justificativa TEXT,
    primeiro_ato_numero VARCHAR(50),
    primeiro_ato_data DATE,
    ultimo_ato_numero VARCHAR(50),
    ultimo_ato_data DATE,
    total_atos INTEGER NOT NULL DEFAULT 0,
    total_folhas INTEGER,
    folhas_utilizadas INTEGER,
    folhas_em_branco INTEGER,
    paginas_preenchidas INTEGER,
    tem_pendencias BOOLEAN NOT NULL DEFAULT false,
    descricao_pendencias TEXT,
    termo_encerramento_id UUID,
    status_termo VARCHAR(30) NOT NULL DEFAULT 'PENDENTE',
    modelo_termo_usado VARCHAR(100),
    observacoes_termo TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_fechamentos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_fechamentos_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_livros_fechamentos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_fechamentos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_livros_fechamentos_termo
        FOREIGN KEY (termo_encerramento_id) REFERENCES documentos(id),

    -- Check Constraints
    CONSTRAINT chk_livros_fechamentos_total_atos
        CHECK (total_atos >= 0),
    CONSTRAINT chk_livros_fechamentos_folhas
        CHECK (folhas_em_branco >= 0 AND folhas_utilizadas >= 0),
    CONSTRAINT chk_livros_fechamentos_status_termo
        CHECK (status_termo IN ('PENDENTE', 'GERADO', 'ASSINADO', 'INVALIDADO')),
    CONSTRAINT chk_livros_fechamentos_motivo
        CHECK (motivo_fechamento IN ('LIMITE_FOLHAS', 'ENCERRAMENTO_ANUAL', 'SUBSTITUICAO', 'ORDEM_JUDICIAL', 'OUTRO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_fechamentos_tenant
    ON livros_fechamentos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_fechamentos_livro
    ON livros_fechamentos(livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_fechamentos_created
    ON livros_fechamentos(created_at);
CREATE INDEX IF NOT EXISTS idx_livros_fechamentos_status_termo
    ON livros_fechamentos(status_termo);
CREATE INDEX IF NOT EXISTS idx_livros_fechamentos_ativo
    ON livros_fechamentos(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros_fechamentos IS 'Historico de fechamentos de livros com estatisticas e termo de encerramento';
COMMENT ON COLUMN livros_fechamentos.id IS 'Identificador unico do fechamento';
COMMENT ON COLUMN livros_fechamentos.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_fechamentos.livro_id IS 'Livro que foi fechado';
COMMENT ON COLUMN livros_fechamentos.motivo_fechamento IS 'Motivo do fechamento';
COMMENT ON COLUMN livros_fechamentos.total_atos IS 'Total de atos registrados no livro';
COMMENT ON COLUMN livros_fechamentos.folhas_utilizadas IS 'Numero de folhas utilizadas';
COMMENT ON COLUMN livros_fechamentos.folhas_em_branco IS 'Numero de folhas em branco inutilizadas';
COMMENT ON COLUMN livros_fechamentos.status_termo IS 'Status do termo de encerramento';
COMMENT ON COLUMN livros_fechamentos.ativo IS 'False se fechamento foi invalidado por reabertura';


-- ---------------------------------------------
-- Tabela: livros_reaberturas
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_reaberturas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    fechamento_id UUID NOT NULL,
    motivo_reabertura VARCHAR(50) NOT NULL,
    justificativa TEXT NOT NULL,
    documento_comprobatorio_id UUID,
    requer_aprovacao BOOLEAN NOT NULL DEFAULT true,
    status_aprovacao VARCHAR(30) NOT NULL DEFAULT 'PENDENTE',
    solicitado_por UUID NOT NULL,
    data_solicitacao TIMESTAMP NOT NULL DEFAULT NOW(),
    aprovado_por UUID,
    data_aprovacao TIMESTAMP,
    motivo_rejeicao TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_reaberturas_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_reaberturas_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_livros_reaberturas_fechamento
        FOREIGN KEY (fechamento_id) REFERENCES livros_fechamentos(id),
    CONSTRAINT fk_livros_reaberturas_solicitado_por
        FOREIGN KEY (solicitado_por) REFERENCES users(id),
    CONSTRAINT fk_livros_reaberturas_aprovado_por
        FOREIGN KEY (aprovado_por) REFERENCES users(id),
    CONSTRAINT fk_livros_reaberturas_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_reaberturas_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_livros_reaberturas_documento
        FOREIGN KEY (documento_comprobatorio_id) REFERENCES documentos(id),

    -- Check Constraints
    CONSTRAINT chk_livros_reaberturas_motivo
        CHECK (motivo_reabertura IN ('ERRO_FECHAMENTO', 'ORDEM_JUDICIAL', 'CORRECAO', 'COMPLEMENTO')),
    CONSTRAINT chk_livros_reaberturas_status
        CHECK (status_aprovacao IN ('PENDENTE', 'APROVADO', 'REJEITADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_tenant
    ON livros_reaberturas(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_livro
    ON livros_reaberturas(livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_fechamento
    ON livros_reaberturas(fechamento_id);
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_status
    ON livros_reaberturas(status_aprovacao);
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_solicitante
    ON livros_reaberturas(solicitado_por);
CREATE INDEX IF NOT EXISTS idx_livros_reaberturas_ativo
    ON livros_reaberturas(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros_reaberturas IS 'Historico de reaberturas de livros fechados com controle de aprovacao';
COMMENT ON COLUMN livros_reaberturas.id IS 'Identificador unico da reabertura';
COMMENT ON COLUMN livros_reaberturas.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_reaberturas.livro_id IS 'Livro sendo reaberto';
COMMENT ON COLUMN livros_reaberturas.fechamento_id IS 'Fechamento sendo revertido';
COMMENT ON COLUMN livros_reaberturas.status_aprovacao IS 'Status da aprovacao (PENDENTE, APROVADO, REJEITADO)';
COMMENT ON COLUMN livros_reaberturas.requer_aprovacao IS 'Se requer aprovacao de nivel superior';


-- ---------------------------------------------
-- Tabela: livros_arquivamentos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_arquivamentos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    data_arquivamento TIMESTAMP NOT NULL DEFAULT NOW(),
    tempo_desde_fechamento_dias INTEGER,
    criterios_atendidos JSONB,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_arquivamentos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_arquivamentos_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_livros_arquivamentos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_arquivamentos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_arquivamentos_livro
        UNIQUE (tenant_id, livro_id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_arquivamentos_tenant
    ON livros_arquivamentos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_arquivamentos_livro
    ON livros_arquivamentos(livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_arquivamentos_data
    ON livros_arquivamentos(data_arquivamento);
CREATE INDEX IF NOT EXISTS idx_livros_arquivamentos_ativo
    ON livros_arquivamentos(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros_arquivamentos IS 'Historico de arquivamentos de livros fechados para area historica';
COMMENT ON COLUMN livros_arquivamentos.id IS 'Identificador unico do arquivamento';
COMMENT ON COLUMN livros_arquivamentos.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_arquivamentos.livro_id IS 'Livro arquivado';
COMMENT ON COLUMN livros_arquivamentos.tempo_desde_fechamento_dias IS 'Dias decorridos desde o fechamento';
COMMENT ON COLUMN livros_arquivamentos.criterios_atendidos IS 'JSON com criterios de arquivamento atendidos';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nenhum dado inicial necessario para tabelas de fechamento/reabertura/arquivamento
-- Estas tabelas sao populadas durante as operacoes do sistema
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Campos na tabela livros**: Adicionados campos para suporte ao fechamento diretamente na tabela livros para facilitar queries de status.

- **Tabela livros_fechamentos**: Criada como historico completo, permitindo multiplos fechamentos (caso livro seja reaberto e fechado novamente). Armazena todas as estatisticas e informacoes do termo de encerramento.

- **Tabela livros_reaberturas**: Implementa fluxo de aprovacao com status (PENDENTE, APROVADO, REJEITADO). Relaciona com o fechamento especifico que esta sendo revertido.

- **Tabela livros_arquivamentos**: Constraint UNIQUE garante um unico arquivamento por livro por tenant. Campo JSONB permite flexibilidade nos criterios atendidos.

- **Campos ativo**: Todas as tabelas possuem campo ativo para soft delete e manter historico completo.

### 6.2 Consideracoes de Performance

- Indices criados em colunas de foreign keys (tenant_id, livro_id) para otimizar joins
- Indices em campos de status (status_termo, status_aprovacao) para filtros frequentes
- Indices parciais em campo ativo WHERE ativo = true para queries de registros ativos
- Indice em data_fechamento para ordenacao cronologica

### 6.3 Multi-tenancy

- Todas as tabelas incluem tenant_id para isolamento de dados
- Constraints compostas (tenant_id, campo) onde aplicavel

### 6.4 Auditoria

- Campos created_by, created_at, updated_by, updated_at em todas as tabelas
- Historico completo mantido em tabelas separadas
- Campo ativo permite rastreabilidade sem remocao fisica

### 6.5 Integracao com Outras Tabelas

- **documentos**: Termo de encerramento armazenado como documento
- **users**: Rastreamento de usuarios em todas as operacoes
- **livros**: Alteracoes para suporte ao fechamento

### 6.6 Validacoes no Banco

- CHECK constraints para garantir valores validos de enums
- CHECK constraints para garantir valores nao negativos (total_atos, folhas)
- UNIQUE constraint para evitar duplicacao de arquivamento

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
