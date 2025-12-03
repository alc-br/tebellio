# Modelo de Dados - RF005

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF005 - Gestao de Series (Acervos)]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │      series         │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ competencia_id (FK) │  │
└─────────────────┘       │ codigo              │  │
                          │ nome                │  │
┌─────────────────┐       │ descricao           │  │
│  competencias   │       │ tipo                │  │
├─────────────────┤       │ is_padrao           │  │
│ id (PK)         │──┐    │ cor                 │  │
│ tenant_id (FK)  │  │    │ responsavel_id (FK) │  │
│ ...             │  └───>│ ...                 │  │
└─────────────────┘       └─────────────────────┘  │
                                    │              │
                                    │              │
                          ┌─────────┴────────────┐ │
                          │ series_transferencias│ │
                          ├──────────────────────┤ │
                          │ id (PK)              │ │
                          │ tenant_id (FK)       │<─┘
                          │ serie_origem_id (FK) │
                          │ serie_destino_id     │
                          │ motivo               │
                          │ ...                  │
                          └──────────────────────┘
                                    │
                          ┌─────────┴────────────────┐
                          │ series_transferencias_   │
                          │ livros                   │
                          ├──────────────────────────┤
                          │ id (PK)                  │
                          │ tenant_id (FK)           │
                          │ transferencia_id (FK)    │
                          │ livro_id (FK)            │
                          │ ...                      │
                          └──────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: series

**Descricao:** Armazena as series (acervos) de livros por competencia, permitindo organizar livros homonimos de diferentes localidades (Sede, Distritos, Arquivos, etc.)

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| competencia_id | UUID | NAO | - | FK para competencias |
| codigo | VARCHAR(20) | NAO | - | Codigo unico da serie na competencia |
| nome | VARCHAR(100) | NAO | - | Nome da serie |
| descricao | TEXT | SIM | NULL | Descricao detalhada do acervo |
| tipo | VARCHAR(20) | NAO | - | Tipo da serie: SEDE, DISTRITO, ARQUIVO, INCORPORADO, ESPECIAL |
| is_padrao | BOOLEAN | NAO | false | Indica se e a serie padrao da competencia |
| cor | VARCHAR(7) | SIM | NULL | Cor de identificacao visual (formato #RRGGBB) |
| responsavel_id | UUID | SIM | NULL | FK para usuario responsavel pela serie |
| nome_distrito | VARCHAR(100) | SIM | NULL | Nome do distrito (quando tipo=DISTRITO) |
| data_anexacao | DATE | SIM | NULL | Data de anexacao do distrito (quando tipo=DISTRITO) |
| portaria_decreto | VARCHAR(100) | SIM | NULL | Portaria/Decreto de anexacao (quando tipo=DISTRITO) |
| cartorio_origem | VARCHAR(200) | SIM | NULL | Nome do cartorio de origem (quando tipo=INCORPORADO) |
| cns_origem | VARCHAR(20) | SIM | NULL | CNS do cartorio de origem (quando tipo=INCORPORADO) |
| data_incorporacao | DATE | SIM | NULL | Data de incorporacao (quando tipo=INCORPORADO) |
| motivo_incorporacao | TEXT | SIM | NULL | Motivo da incorporacao (quando tipo=INCORPORADO) |
| observacoes | TEXT | SIM | NULL | Observacoes gerais |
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
| idx_series_codigo | (tenant_id, competencia_id, codigo) | BTREE | Busca rapida por codigo |
| idx_series_tipo | tipo | BTREE | Filtros por tipo de serie |
| idx_series_padrao | (competencia_id, is_padrao) | BTREE | Busca serie padrao por competencia |
| idx_series_ativo | ativo | BTREE | Filtro de series ativas |
| idx_series_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_series | PRIMARY KEY | id | Chave primaria |
| fk_series_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_series_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Serie pertence a uma competencia |
| fk_series_responsavel | FOREIGN KEY | responsavel_id REFERENCES users(id) | Usuario responsavel |
| fk_series_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_series_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_series_codigo | UNIQUE | (tenant_id, competencia_id, codigo) | Codigo unico por competencia |
| chk_series_tipo | CHECK | tipo IN ('SEDE', 'DISTRITO', 'ARQUIVO', 'INCORPORADO', 'ESPECIAL') | Tipos validos |
| chk_series_cor | CHECK | cor ~ '^#[0-9A-Fa-f]{6}$' OR cor IS NULL | Formato hexadecimal de cor |

---

### 2.2 Tabela: series_transferencias

**Descricao:** Registra transferencias de livros entre series para rastreabilidade e auditoria

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| serie_origem_id | UUID | NAO | - | FK para serie de origem |
| serie_destino_id | UUID | NAO | - | FK para serie de destino |
| motivo | TEXT | NAO | - | Motivo da transferencia |
| opcao_numeracao | VARCHAR(20) | NAO | 'MANTER' | MANTER, RENUMERAR, PREFIXAR |
| prefixo | VARCHAR(20) | SIM | NULL | Prefixo aplicado (quando opcao=PREFIXAR) |
| quantidade_livros | INTEGER | NAO | 0 | Total de livros transferidos |
| observacoes | TEXT | SIM | NULL | Observacoes adicionais |
| revertida | BOOLEAN | NAO | false | Indica se a transferencia foi revertida |
| revertida_em | TIMESTAMP | SIM | NULL | Data/hora da reversao |
| revertida_por | UUID | SIM | NULL | Usuario que reverteu |
| motivo_reversao | TEXT | SIM | NULL | Motivo da reversao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_transferencias_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_transferencias_origem | serie_origem_id | BTREE | Busca por serie origem |
| idx_transferencias_destino | serie_destino_id | BTREE | Busca por serie destino |
| idx_transferencias_created | created_at | BTREE | Ordenacao cronologica |
| idx_transferencias_revertida | revertida | BTREE | Filtro de transferencias revertidas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_transferencias | PRIMARY KEY | id | Chave primaria |
| fk_transferencias_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_transferencias_origem | FOREIGN KEY | serie_origem_id REFERENCES series(id) | Serie de origem |
| fk_transferencias_destino | FOREIGN KEY | serie_destino_id REFERENCES series(id) | Serie de destino |
| fk_transferencias_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_transferencias_revertida_por | FOREIGN KEY | revertida_por REFERENCES users(id) | Usuario que reverteu |
| chk_transferencias_series_diferentes | CHECK | serie_origem_id != serie_destino_id | Origem e destino devem ser diferentes |
| chk_transferencias_opcao | CHECK | opcao_numeracao IN ('MANTER', 'RENUMERAR', 'PREFIXAR') | Opcoes validas |
| chk_transferencias_quantidade | CHECK | quantidade_livros > 0 | Deve transferir ao menos um livro |

---

### 2.3 Tabela: series_transferencias_livros

**Descricao:** Detalha cada livro transferido em uma transferencia entre series

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| transferencia_id | UUID | NAO | - | FK para series_transferencias |
| livro_id | UUID | NAO | - | FK para livros |
| numero_original | VARCHAR(50) | NAO | - | Numero do livro antes da transferencia |
| numero_novo | VARCHAR(50) | SIM | NULL | Numero do livro apos transferencia (se renumerado) |
| observacoes | TEXT | SIM | NULL | Observacoes sobre o livro transferido |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_transf_livros_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_transf_livros_transferencia | transferencia_id | BTREE | Busca por transferencia |
| idx_transf_livros_livro | livro_id | BTREE | Busca por livro |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_transf_livros | PRIMARY KEY | id | Chave primaria |
| fk_transf_livros_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_transf_livros_transferencia | FOREIGN KEY | transferencia_id REFERENCES series_transferencias(id) | Transferencia pai |
| fk_transf_livros_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Livro transferido |
| fk_transf_livros_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_transf_livros_livro | UNIQUE | (transferencia_id, livro_id) | Livro unico por transferencia |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | series | Tenant possui multiplas series |
| competencias | 1:N | series | Competencia possui multiplas series |
| users | 1:N | series | Usuario responsavel por series |
| users | 1:N | series_transferencias | Usuario cria transferencias |
| series | 1:N | series_transferencias | Serie origem de transferencias |
| series | 1:N | series_transferencias | Serie destino de transferencias |
| series_transferencias | 1:N | series_transferencias_livros | Transferencia possui multiplos livros |
| livros | 1:N | series_transferencias_livros | Livro pode ter historico de transferencias |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF005 - Gestao de Series (Acervos)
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
    codigo VARCHAR(20) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    tipo VARCHAR(20) NOT NULL,
    is_padrao BOOLEAN NOT NULL DEFAULT false,
    cor VARCHAR(7),
    responsavel_id UUID,
    nome_distrito VARCHAR(100),
    data_anexacao DATE,
    portaria_decreto VARCHAR(100),
    cartorio_origem VARCHAR(200),
    cns_origem VARCHAR(20),
    data_incorporacao DATE,
    motivo_incorporacao TEXT,
    observacoes TEXT,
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
    CONSTRAINT fk_series_responsavel
        FOREIGN KEY (responsavel_id) REFERENCES users(id),
    CONSTRAINT fk_series_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_series_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_series_codigo
        UNIQUE (tenant_id, competencia_id, codigo),

    -- Check Constraints
    CONSTRAINT chk_series_tipo
        CHECK (tipo IN ('SEDE', 'DISTRITO', 'ARQUIVO', 'INCORPORADO', 'ESPECIAL')),
    CONSTRAINT chk_series_cor
        CHECK (cor ~ '^#[0-9A-Fa-f]{6}$' OR cor IS NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_series_tenant
    ON series(tenant_id);
CREATE INDEX IF NOT EXISTS idx_series_competencia
    ON series(competencia_id);
CREATE INDEX IF NOT EXISTS idx_series_codigo
    ON series(tenant_id, competencia_id, codigo);
CREATE INDEX IF NOT EXISTS idx_series_tipo
    ON series(tipo);
CREATE INDEX IF NOT EXISTS idx_series_padrao
    ON series(competencia_id, is_padrao);
CREATE INDEX IF NOT EXISTS idx_series_ativo
    ON series(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_series_created
    ON series(created_at);

-- Comentarios
COMMENT ON TABLE series IS 'Series (acervos) de livros por competencia';
COMMENT ON COLUMN series.id IS 'Identificador unico';
COMMENT ON COLUMN series.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN series.competencia_id IS 'Competencia a qual a serie pertence';
COMMENT ON COLUMN series.codigo IS 'Codigo unico da serie na competencia';
COMMENT ON COLUMN series.nome IS 'Nome da serie';
COMMENT ON COLUMN series.tipo IS 'Tipo da serie: SEDE, DISTRITO, ARQUIVO, INCORPORADO, ESPECIAL';
COMMENT ON COLUMN series.is_padrao IS 'Serie padrao da competencia';
COMMENT ON COLUMN series.cor IS 'Cor de identificacao visual (formato #RRGGBB)';


-- ---------------------------------------------
-- Tabela: series_transferencias
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS series_transferencias (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    serie_origem_id UUID NOT NULL,
    serie_destino_id UUID NOT NULL,
    motivo TEXT NOT NULL,
    opcao_numeracao VARCHAR(20) NOT NULL DEFAULT 'MANTER',
    prefixo VARCHAR(20),
    quantidade_livros INTEGER NOT NULL DEFAULT 0,
    observacoes TEXT,
    revertida BOOLEAN NOT NULL DEFAULT false,
    revertida_em TIMESTAMP,
    revertida_por UUID,
    motivo_reversao TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_transferencias_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_transferencias_origem
        FOREIGN KEY (serie_origem_id) REFERENCES series(id),
    CONSTRAINT fk_transferencias_destino
        FOREIGN KEY (serie_destino_id) REFERENCES series(id),
    CONSTRAINT fk_transferencias_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_transferencias_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_transferencias_revertida_por
        FOREIGN KEY (revertida_por) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_transferencias_series_diferentes
        CHECK (serie_origem_id != serie_destino_id),
    CONSTRAINT chk_transferencias_opcao
        CHECK (opcao_numeracao IN ('MANTER', 'RENUMERAR', 'PREFIXAR')),
    CONSTRAINT chk_transferencias_quantidade
        CHECK (quantidade_livros > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_transferencias_tenant
    ON series_transferencias(tenant_id);
CREATE INDEX IF NOT EXISTS idx_transferencias_origem
    ON series_transferencias(serie_origem_id);
CREATE INDEX IF NOT EXISTS idx_transferencias_destino
    ON series_transferencias(serie_destino_id);
CREATE INDEX IF NOT EXISTS idx_transferencias_created
    ON series_transferencias(created_at);
CREATE INDEX IF NOT EXISTS idx_transferencias_revertida
    ON series_transferencias(revertida);

-- Comentarios
COMMENT ON TABLE series_transferencias IS 'Historico de transferencias de livros entre series';
COMMENT ON COLUMN series_transferencias.opcao_numeracao IS 'MANTER: mantem numeracao original, RENUMERAR: atribui novos numeros, PREFIXAR: adiciona prefixo';


-- ---------------------------------------------
-- Tabela: series_transferencias_livros
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS series_transferencias_livros (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    transferencia_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    numero_original VARCHAR(50) NOT NULL,
    numero_novo VARCHAR(50),
    observacoes TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_transf_livros_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_transf_livros_transferencia
        FOREIGN KEY (transferencia_id) REFERENCES series_transferencias(id),
    CONSTRAINT fk_transf_livros_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_transf_livros_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_transf_livros_livro
        UNIQUE (transferencia_id, livro_id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_transf_livros_tenant
    ON series_transferencias_livros(tenant_id);
CREATE INDEX IF NOT EXISTS idx_transf_livros_transferencia
    ON series_transferencias_livros(transferencia_id);
CREATE INDEX IF NOT EXISTS idx_transf_livros_livro
    ON series_transferencias_livros(livro_id);

-- Comentarios
COMMENT ON TABLE series_transferencias_livros IS 'Detalha cada livro transferido entre series';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Dados iniciais para series (exemplo)
-- Sera criado via aplicacao quando o usuario criar competencias
-- Cada competencia automaticamente recebe uma serie padrao do tipo SEDE

-- Exemplo de seed para testes:
-- INSERT INTO series (tenant_id, competencia_id, codigo, nome, descricao, tipo, is_padrao, created_by)
-- VALUES
--     ('tenant-uuid', 'comp-notas-uuid', 'SEDE', 'Serie Principal', 'Acervo principal do cartorio', 'SEDE', true, 'admin-uuid'),
--     ('tenant-uuid', 'comp-notas-uuid', 'DIST-01', 'Distrito Vila Nova', 'Acervo do distrito de Vila Nova', 'DISTRITO', false, 'admin-uuid'),
--     ('tenant-uuid', 'comp-notas-uuid', 'ARQUIVO', 'Arquivo Historico', 'Livros arquivados e findos', 'ARQUIVO', false, 'admin-uuid');
```

---

## 6. Observacoes

- **Codigo Imutavel:** O campo `codigo` de uma serie nao pode ser alterado apos criacao para manter rastreabilidade
- **Serie Padrao Unica:** Deve existir apenas uma serie com `is_padrao = true` por competencia. Implementar trigger ou validacao na aplicacao
- **Campos Especificos por Tipo:** Campos como `nome_distrito`, `cartorio_origem` sao opcionais e usados conforme o tipo da serie
- **Transferencias Reversiveis:** Transferencias podem ser revertidas em ate 24 horas, mantendo historico completo
- **Performance:** Indices criados para otimizar queries por tenant, competencia e tipo de serie
- **Soft Delete:** Utiliza campo `ativo` para desativacao logica de series
- **Auditoria Completa:** Todas as tabelas possuem campos de auditoria (created_by, updated_by, created_at, updated_at)
- **Isolamento Multi-tenant:** Todas as queries devem filtrar por `tenant_id` para garantir isolamento de dados
- **Validacao de Cor:** Formato hexadecimal (#RRGGBB) validado via CHECK constraint
- **Unicidade de Codigo:** Garantida por UNIQUE constraint composto (tenant_id, competencia_id, codigo)

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
