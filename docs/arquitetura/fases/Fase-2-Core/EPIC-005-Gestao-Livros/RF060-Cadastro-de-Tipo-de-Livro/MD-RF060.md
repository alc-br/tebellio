# Modelo de Dados - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────────┐
│    tenants      │       │  tipo_livro             │
├─────────────────┤       ├─────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                 │
│ nome            │  │    │ tenant_id (FK)          │──┐
│ ...             │  └───>│ competencia             │  │
└─────────────────┘       │ codigo                  │  │
                          │ nome                    │  │
                          │ descricao               │  │
                          │ prefixo                 │  │
                          │ sufixo                  │  │
                          │ paginacao               │  │
                          │ folhas_por_livro        │  │
                          │ permite_sublivros       │  │
                          │ cor_identificacao       │  │
                          │ ativo                   │  │
                          │ created_at              │  │
                          │ created_by              │  │
                          │ updated_at              │  │
                          │ updated_by              │  │
                          └─────────────────────────┘  │
                                                       │
┌─────────────────┐                                   │
│     users       │                                   │
├─────────────────┤                                   │
│ id (PK)         │<──────────────────────────────────┘
│ ...             │
└─────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: tipo_livro

**Descricao:** Armazena os tipos de livro cadastrados por competencia (CIVIL, NOTAS, IMOVEIS). Define as caracteristicas e regras de cada tipo de livro utilizado no cartorio.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| competencia | VARCHAR(20) | NAO | - | Competencia do tipo: CIVIL, NOTAS, IMOVEIS |
| codigo | VARCHAR(10) | NAO | - | Codigo identificador do tipo (ex: A, B, C, 2, 3) |
| nome | VARCHAR(100) | NAO | - | Nome do tipo de livro (ex: Livro A, Livro de Notas) |
| descricao | TEXT | SIM | NULL | Descricao detalhada do tipo de livro |
| prefixo | VARCHAR(20) | SIM | NULL | Prefixo para numeracao do livro |
| sufixo | VARCHAR(20) | SIM | NULL | Sufixo para numeracao do livro |
| paginacao | VARCHAR(20) | NAO | 'SIMPLES' | Modo de paginacao: SIMPLES ou FRENTE_VERSO |
| folhas_por_livro | INTEGER | SIM | NULL | Limite de folhas por livro (NULL = sem limite) |
| permite_sublivros | BOOLEAN | NAO | false | Indica se permite criacao de sublivros |
| cor_identificacao | VARCHAR(7) | SIM | NULL | Cor hexadecimal para identificacao visual (ex: #FF5733) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_tipo_livro_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_tipo_livro_competencia | competencia | BTREE | Filtragem por competencia |
| idx_tipo_livro_codigo | (tenant_id, competencia, codigo) | BTREE | Busca rapida por codigo |
| idx_tipo_livro_ativo | ativo | BTREE | Filtragem por status ativo |
| idx_tipo_livro_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_tipo_livro | PRIMARY KEY | id | Chave primaria |
| fk_tipo_livro_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_tipo_livro_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria - criacao |
| fk_tipo_livro_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria - atualizacao |
| uq_tipo_livro_codigo | UNIQUE | (tenant_id, competencia, codigo) | Codigo unico por tenant e competencia |
| chk_tipo_livro_competencia | CHECK | competencia IN ('CIVIL', 'NOTAS', 'IMOVEIS') | Valores validos de competencia |
| chk_tipo_livro_paginacao | CHECK | paginacao IN ('SIMPLES', 'FRENTE_VERSO') | Valores validos de paginacao |
| chk_tipo_livro_folhas | CHECK | folhas_por_livro IS NULL OR folhas_por_livro > 0 | Folhas deve ser positivo |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | tipo_livro | Tenant possui muitos tipos de livro |
| users | 1:N | tipo_livro | Usuario cria/atualiza tipos de livro |
| tipo_livro | 1:N | livro | Tipo de livro pode ter muitos livros (relacao futura) |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF060 - Cadastro de Tipo de Livro
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: tipo_livro
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS tipo_livro (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia VARCHAR(20) NOT NULL,
    codigo VARCHAR(10) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    prefixo VARCHAR(20),
    sufixo VARCHAR(20),
    paginacao VARCHAR(20) NOT NULL DEFAULT 'SIMPLES',
    folhas_por_livro INTEGER,
    permite_sublivros BOOLEAN NOT NULL DEFAULT false,
    cor_identificacao VARCHAR(7),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_tipo_livro_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_tipo_livro_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_tipo_livro_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_tipo_livro_codigo
        UNIQUE (tenant_id, competencia, codigo),

    -- Check Constraints
    CONSTRAINT chk_tipo_livro_competencia
        CHECK (competencia IN ('CIVIL', 'NOTAS', 'IMOVEIS')),
    CONSTRAINT chk_tipo_livro_paginacao
        CHECK (paginacao IN ('SIMPLES', 'FRENTE_VERSO')),
    CONSTRAINT chk_tipo_livro_folhas
        CHECK (folhas_por_livro IS NULL OR folhas_por_livro > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_tipo_livro_tenant
    ON tipo_livro(tenant_id);
CREATE INDEX IF NOT EXISTS idx_tipo_livro_competencia
    ON tipo_livro(competencia);
CREATE INDEX IF NOT EXISTS idx_tipo_livro_codigo
    ON tipo_livro(tenant_id, competencia, codigo);
CREATE INDEX IF NOT EXISTS idx_tipo_livro_ativo
    ON tipo_livro(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_tipo_livro_created
    ON tipo_livro(created_at);

-- Comentarios
COMMENT ON TABLE tipo_livro IS 'Tipos de livro cadastrados por competencia (CIVIL, NOTAS, IMOVEIS)';
COMMENT ON COLUMN tipo_livro.id IS 'Identificador unico do tipo de livro';
COMMENT ON COLUMN tipo_livro.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN tipo_livro.competencia IS 'Competencia do tipo: CIVIL, NOTAS ou IMOVEIS';
COMMENT ON COLUMN tipo_livro.codigo IS 'Codigo identificador do tipo (ex: A, B, C para Civil; 2, 3, 4 para Imoveis)';
COMMENT ON COLUMN tipo_livro.nome IS 'Nome descritivo do tipo de livro';
COMMENT ON COLUMN tipo_livro.descricao IS 'Descricao detalhada do tipo de livro';
COMMENT ON COLUMN tipo_livro.prefixo IS 'Prefixo para numeracao do livro (opcional)';
COMMENT ON COLUMN tipo_livro.sufixo IS 'Sufixo para numeracao do livro (opcional)';
COMMENT ON COLUMN tipo_livro.paginacao IS 'Modo de paginacao: SIMPLES (uma pagina por folha) ou FRENTE_VERSO (duas paginas por folha)';
COMMENT ON COLUMN tipo_livro.folhas_por_livro IS 'Limite de folhas por livro (NULL indica sem limite)';
COMMENT ON COLUMN tipo_livro.permite_sublivros IS 'Indica se o tipo permite criacao de sublivros';
COMMENT ON COLUMN tipo_livro.cor_identificacao IS 'Cor hexadecimal para identificacao visual na interface';
COMMENT ON COLUMN tipo_livro.ativo IS 'Status ativo/inativo do tipo de livro';
COMMENT ON COLUMN tipo_livro.created_at IS 'Data e hora de criacao do registro';
COMMENT ON COLUMN tipo_livro.created_by IS 'Usuario que criou o registro';
COMMENT ON COLUMN tipo_livro.updated_at IS 'Data e hora da ultima atualizacao';
COMMENT ON COLUMN tipo_livro.updated_by IS 'Usuario que fez a ultima atualizacao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Dados Iniciais - Tipos de Livro Padrao
-- =============================================

-- Nota: Os valores de tenant_id e created_by devem ser ajustados
-- conforme o ambiente de execucao

-- ---------------------------------------------
-- Tipos de Livro - REGISTRO CIVIL
-- ---------------------------------------------
-- INSERT INTO tipo_livro (tenant_id, competencia, codigo, nome, descricao, prefixo, paginacao, created_by)
-- VALUES
--     ('tenant-uuid', 'CIVIL', 'A', 'Livro A', 'Nascimentos', 'A-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'B', 'Livro B', 'Casamentos', 'B-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'B-AUX', 'Livro B Auxiliar', 'Proclamas', 'B-AUX-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'C', 'Livro C', 'Obitos', 'C-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'C-AUX', 'Livro C Auxiliar', 'Natimortos', 'C-AUX-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'D', 'Livro D', 'Registro Civil Diverso', 'D-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'CIVIL', 'E', 'Livro E', 'Emancipacoes, Interdicoes', 'E-', 'SIMPLES', 'user-uuid');

-- ---------------------------------------------
-- Tipos de Livro - TABELIONATO DE NOTAS
-- ---------------------------------------------
-- INSERT INTO tipo_livro (tenant_id, competencia, codigo, nome, descricao, prefixo, paginacao, created_by)
-- VALUES
--     ('tenant-uuid', 'NOTAS', 'NOTAS', 'Livro de Notas', 'Escrituras publicas', 'N-', 'FRENTE_VERSO', 'user-uuid'),
--     ('tenant-uuid', 'NOTAS', 'PROC', 'Procuracoes', 'Procuracoes publicas', 'P-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'NOTAS', 'TEST', 'Testamentos', 'Testamentos publicos', 'T-', 'SIMPLES', 'user-uuid'),
--     ('tenant-uuid', 'NOTAS', 'ATA', 'Atas Notariais', 'Atas e constatacoes', 'ATA-', 'SIMPLES', 'user-uuid');

-- ---------------------------------------------
-- Tipos de Livro - REGISTRO DE IMOVEIS
-- ---------------------------------------------
-- INSERT INTO tipo_livro (tenant_id, competencia, codigo, nome, descricao, prefixo, paginacao, folhas_por_livro, created_by)
-- VALUES
--     ('tenant-uuid', 'IMOVEIS', '2', 'Livro 2', 'Registro Geral', 'L2-', 'FRENTE_VERSO', 500, 'user-uuid'),
--     ('tenant-uuid', 'IMOVEIS', '3', 'Livro 3', 'Registro Auxiliar', 'L3-', 'FRENTE_VERSO', 500, 'user-uuid'),
--     ('tenant-uuid', 'IMOVEIS', '4', 'Livro 4', 'Indicador Real', 'L4-', 'SIMPLES', NULL, 'user-uuid'),
--     ('tenant-uuid', 'IMOVEIS', '5', 'Livro 5', 'Indicador Pessoal', 'L5-', 'SIMPLES', NULL, 'user-uuid');
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Competencia como Campo:** A competencia (CIVIL, NOTAS, IMOVEIS) foi modelada como campo VARCHAR com constraint CHECK ao inves de tabela separada, pois sao valores fixos e raramente alterados.

- **Codigo Unico por Competencia:** A constraint UNIQUE (tenant_id, competencia, codigo) garante que cada codigo seja unico dentro da combinacao tenant + competencia, permitindo codigos iguais em competencias diferentes.

- **Paginacao:** O campo paginacao define como as folhas sao contabilizadas:
  - SIMPLES: Uma pagina por folha
  - FRENTE_VERSO: Duas paginas por folha (frente e verso)

- **Folhas por Livro:** NULL indica que nao ha limite de folhas. Quando definido, representa o maximo de folhas permitidas antes de encerrar o livro.

- **Cor Identificacao:** Armazenada em formato hexadecimal (#RRGGBB) para uso em interfaces visuais.

### 6.2 Consideracoes de Performance

- Indices criados para otimizar:
  - Queries multi-tenant (tenant_id)
  - Filtragem por competencia
  - Busca rapida por codigo
  - Listagem de tipos ativos
  - Ordenacao por data de criacao

- Indice parcial em ativo otimiza queries que buscam apenas tipos ativos.

### 6.3 Regras de Negocio Implementadas

- **RN-060.1:** Tipos organizados por competencia (CHECK constraint)
- **RN-060.2:** Codigo unico por tenant e competencia (UNIQUE constraint)
- **RN-060.3:** Prefixo e sufixo opcionais (campos nullable)
- **RN-060.4:** Restricoes de edicao serao implementadas na camada de aplicacao

### 6.4 Integracao com Outros Modulos

- A tabela tipo_livro sera referenciada pela tabela livro (RF061) atraves de FK
- Auditoria completa atraves dos campos created_by e updated_by
- Multi-tenancy garantido pelo tenant_id em todas as queries

### 6.5 Migracao de Dados

- Os dados iniciais (seed) fornecem tipos padrao baseados nas normas do CNJ
- Cartorios podem personalizar ou adicionar novos tipos conforme necessidade
- Desativacao de tipos (campo ativo) preserva historico sem impedir uso em livros existentes

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
