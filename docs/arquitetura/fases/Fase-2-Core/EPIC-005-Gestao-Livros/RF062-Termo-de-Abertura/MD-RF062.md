# Modelo de Dados - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐       ┌─────────────────────────┐
│    tenants      │       │   livros_termos      │       │ livros_termos_modelos   │
├─────────────────┤       ├──────────────────────┤       ├─────────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │   ┌──>│ id (PK)                 │
│ nome            │  │    │ tenant_id (FK)       │   │   │ tenant_id (FK)          │
└─────────────────┘  └───>│ livro_id (FK)        │   │   │ competencia_id (FK)     │
                           │ modelo_id (FK)       │───┘   │ template_texto          │
        ┌─────────────┐    │ documento_pdf        │       │ variaveis               │
        │   livros    │<───│ status               │       │ ativo                   │
        ├─────────────┤    │ assinado             │       └─────────────────────────┘
        │ id (PK)     │    │ data_assinatura      │
        └─────────────┘    │ assinante_user_id    │       ┌─────────────────────────┐
                           │ certificado_dados    │       │livros_termos_assinaturas│
        ┌─────────────┐    └──────────────────────┘       ├─────────────────────────┤
        │competencias │                   │                │ id (PK)                 │
        ├─────────────┤                   │                │ tenant_id (FK)          │
        │ id (PK)     │<──────────────────┘                │ termo_id (FK)           │
        └─────────────┘                                    │ user_id (FK)            │
                                                           │ certificado_tipo        │
        ┌─────────────┐                                    │ certificado_dados       │
        │    users    │<───────────────────────────────────│ data_assinatura         │
        ├─────────────┤                                    │ hash_assinatura         │
        │ id (PK)     │                                    └─────────────────────────┘
        └─────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: livros_termos

**Descricao:** Armazena os termos de abertura gerados para cada livro, incluindo dados do documento PDF e informacoes de assinatura digital.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| livro_id | UUID | NAO | - | FK para livros |
| modelo_id | UUID | SIM | NULL | FK para livros_termos_modelos |
| documento_pdf | BYTEA | NAO | - | Arquivo PDF do termo |
| documento_url | VARCHAR(500) | SIM | NULL | URL do PDF em storage externo |
| status | VARCHAR(50) | NAO | 'GERADO' | Status: GERADO, ASSINADO, CANCELADO |
| assinado | BOOLEAN | NAO | false | Indica se o termo foi assinado |
| data_assinatura | TIMESTAMP | SIM | NULL | Data/hora da assinatura |
| assinante_user_id | UUID | SIM | NULL | FK para users - quem assinou |
| certificado_dados | JSONB | SIM | NULL | Dados do certificado usado |
| hash_documento | VARCHAR(128) | NAO | - | Hash SHA-256 do PDF original |
| observacoes | TEXT | SIM | NULL | Observacoes sobre o termo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_termos_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_livros_termos_livro | livro_id | BTREE | Busca por livro |
| idx_livros_termos_status | status | BTREE | Filtro por status |
| idx_livros_termos_assinado | assinado | BTREE | Termos pendentes de assinatura |
| idx_livros_termos_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_termos | PRIMARY KEY | id | Chave primaria |
| fk_livros_termos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_termos_livro | FOREIGN KEY | livro_id REFERENCES livros(id) | Termo vinculado ao livro |
| fk_livros_termos_modelo | FOREIGN KEY | modelo_id REFERENCES livros_termos_modelos(id) | Modelo utilizado |
| fk_livros_termos_assinante | FOREIGN KEY | assinante_user_id REFERENCES users(id) | Quem assinou |
| fk_livros_termos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_livros_termos_livro | UNIQUE | (tenant_id, livro_id) | Um termo por livro |
| chk_livros_termos_status | CHECK | status IN ('GERADO','ASSINADO','CANCELADO') | Status validos |

---

### 2.2 Tabela: livros_termos_modelos

**Descricao:** Armazena os modelos de termo de abertura configurados por competencia, com templates de texto e variaveis substituiveis.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| competencia_id | UUID | SIM | NULL | FK para competencias (NULL = padrao) |
| nome | VARCHAR(200) | NAO | - | Nome do modelo |
| template_texto | TEXT | NAO | - | Texto do termo com variaveis |
| variaveis | JSONB | NAO | '{}' | Lista de variaveis disponiveis |
| formatacao | JSONB | SIM | NULL | Config de formatacao (fontes, margens) |
| padrao | BOOLEAN | NAO | false | Indica se e modelo padrao |
| versao | INTEGER | NAO | 1 | Versao do modelo |
| observacoes | TEXT | SIM | NULL | Observacoes sobre o modelo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_termos_modelos_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_livros_termos_modelos_comp | competencia_id | BTREE | Busca por competencia |
| idx_livros_termos_modelos_padrao | padrao | BTREE | Busca modelo padrao |
| idx_livros_termos_modelos_ativo | ativo | BTREE | Modelos ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_termos_modelos | PRIMARY KEY | id | Chave primaria |
| fk_livros_termos_modelos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_termos_modelos_comp | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Modelo por competencia |
| fk_livros_termos_modelos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_livros_termos_modelos_comp | UNIQUE | (tenant_id, competencia_id, versao) | Versao unica por competencia |

---

### 2.3 Tabela: livros_termos_assinaturas

**Descricao:** Registra o historico de assinaturas digitais realizadas nos termos de abertura, incluindo dados completos do certificado digital.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| termo_id | UUID | NAO | - | FK para livros_termos |
| user_id | UUID | NAO | - | FK para users - assinante |
| certificado_tipo | VARCHAR(20) | NAO | - | Tipo: A1, A3, CLOUD |
| certificado_titular | VARCHAR(200) | NAO | - | Nome do titular do certificado |
| certificado_cpf | VARCHAR(14) | SIM | NULL | CPF do titular |
| certificado_emissor | VARCHAR(200) | NAO | - | Autoridade certificadora |
| certificado_validade | TIMESTAMP | NAO | - | Data de validade do certificado |
| certificado_serial | VARCHAR(100) | NAO | - | Serial do certificado |
| certificado_dados | JSONB | NAO | '{}' | Dados completos do certificado |
| data_assinatura | TIMESTAMP | NAO | NOW() | Data/hora da assinatura |
| ip_origem | VARCHAR(45) | SIM | NULL | IP de onde foi assinado |
| hash_assinatura | VARCHAR(256) | NAO | - | Hash da assinatura digital |
| algoritmo | VARCHAR(50) | NAO | 'SHA256withRSA' | Algoritmo de assinatura |
| validado | BOOLEAN | NAO | false | Indica se assinatura foi validada |
| data_validacao | TIMESTAMP | SIM | NULL | Data da validacao |
| observacoes | TEXT | SIM | NULL | Observacoes sobre a assinatura |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_livros_termos_ass_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_livros_termos_ass_termo | termo_id | BTREE | Assinaturas de um termo |
| idx_livros_termos_ass_user | user_id | BTREE | Assinaturas de um usuario |
| idx_livros_termos_ass_data | data_assinatura | BTREE | Ordenacao por data |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_livros_termos_assinaturas | PRIMARY KEY | id | Chave primaria |
| fk_livros_termos_ass_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_livros_termos_ass_termo | FOREIGN KEY | termo_id REFERENCES livros_termos(id) | Termo assinado |
| fk_livros_termos_ass_user | FOREIGN KEY | user_id REFERENCES users(id) | Assinante |
| chk_livros_termos_ass_tipo | CHECK | certificado_tipo IN ('A1','A3','CLOUD') | Tipos validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | livros_termos | Tenant possui muitos termos |
| tenants | 1:N | livros_termos_modelos | Tenant possui muitos modelos |
| tenants | 1:N | livros_termos_assinaturas | Tenant possui muitas assinaturas |
| livros | 1:1 | livros_termos | Livro possui um termo de abertura |
| livros_termos_modelos | 1:N | livros_termos | Modelo utilizado em varios termos |
| competencias | 1:N | livros_termos_modelos | Competencia possui varios modelos |
| livros_termos | 1:N | livros_termos_assinaturas | Termo pode ter multiplas assinaturas (historico) |
| users | 1:N | livros_termos | Usuario cria termos |
| users | 1:N | livros_termos_assinaturas | Usuario assina termos |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF062 - Termo de Abertura
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: livros_termos_modelos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_termos_modelos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_id UUID,
    nome VARCHAR(200) NOT NULL,
    template_texto TEXT NOT NULL,
    variaveis JSONB NOT NULL DEFAULT '{}',
    formatacao JSONB,
    padrao BOOLEAN NOT NULL DEFAULT false,
    versao INTEGER NOT NULL DEFAULT 1,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_termos_modelos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_termos_modelos_comp
        FOREIGN KEY (competencia_id) REFERENCES competencias(id),
    CONSTRAINT fk_livros_termos_modelos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_termos_modelos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_termos_modelos_comp
        UNIQUE (tenant_id, competencia_id, versao),

    -- Check Constraints
    CONSTRAINT chk_livros_termos_modelos_versao
        CHECK (versao > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_termos_modelos_tenant
    ON livros_termos_modelos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_modelos_comp
    ON livros_termos_modelos(competencia_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_modelos_padrao
    ON livros_termos_modelos(padrao) WHERE padrao = true;
CREATE INDEX IF NOT EXISTS idx_livros_termos_modelos_ativo
    ON livros_termos_modelos(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE livros_termos_modelos IS 'Modelos de termo de abertura configurados por competencia';
COMMENT ON COLUMN livros_termos_modelos.id IS 'Identificador unico';
COMMENT ON COLUMN livros_termos_modelos.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_termos_modelos.competencia_id IS 'Competencia a qual o modelo se aplica (NULL = padrao)';
COMMENT ON COLUMN livros_termos_modelos.template_texto IS 'Texto do termo com variaveis no formato {{VARIAVEL}}';
COMMENT ON COLUMN livros_termos_modelos.variaveis IS 'JSON com lista de variaveis disponiveis e suas fontes';
COMMENT ON COLUMN livros_termos_modelos.formatacao IS 'JSON com configuracoes de formatacao (fontes, margens, etc)';
COMMENT ON COLUMN livros_termos_modelos.versao IS 'Versao do modelo (permite historico)';


-- ---------------------------------------------
-- Tabela: livros_termos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_termos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    livro_id UUID NOT NULL,
    modelo_id UUID,
    documento_pdf BYTEA,
    documento_url VARCHAR(500),
    status VARCHAR(50) NOT NULL DEFAULT 'GERADO',
    assinado BOOLEAN NOT NULL DEFAULT false,
    data_assinatura TIMESTAMP,
    assinante_user_id UUID,
    certificado_dados JSONB,
    hash_documento VARCHAR(128) NOT NULL,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_livros_termos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_termos_livro
        FOREIGN KEY (livro_id) REFERENCES livros(id),
    CONSTRAINT fk_livros_termos_modelo
        FOREIGN KEY (modelo_id) REFERENCES livros_termos_modelos(id),
    CONSTRAINT fk_livros_termos_assinante
        FOREIGN KEY (assinante_user_id) REFERENCES users(id),
    CONSTRAINT fk_livros_termos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_livros_termos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_livros_termos_livro
        UNIQUE (tenant_id, livro_id),

    -- Check Constraints
    CONSTRAINT chk_livros_termos_status
        CHECK (status IN ('GERADO', 'ASSINADO', 'CANCELADO')),
    CONSTRAINT chk_livros_termos_pdf
        CHECK (documento_pdf IS NOT NULL OR documento_url IS NOT NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_termos_tenant
    ON livros_termos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_livro
    ON livros_termos(livro_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_status
    ON livros_termos(status);
CREATE INDEX IF NOT EXISTS idx_livros_termos_assinado
    ON livros_termos(assinado) WHERE assinado = false;
CREATE INDEX IF NOT EXISTS idx_livros_termos_created
    ON livros_termos(created_at);

-- Comentarios
COMMENT ON TABLE livros_termos IS 'Termos de abertura gerados para os livros';
COMMENT ON COLUMN livros_termos.id IS 'Identificador unico';
COMMENT ON COLUMN livros_termos.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_termos.livro_id IS 'Livro ao qual o termo pertence';
COMMENT ON COLUMN livros_termos.modelo_id IS 'Modelo utilizado para gerar o termo';
COMMENT ON COLUMN livros_termos.documento_pdf IS 'Arquivo PDF do termo (BYTEA para armazenamento direto)';
COMMENT ON COLUMN livros_termos.documento_url IS 'URL do PDF em storage externo (S3, Azure, etc)';
COMMENT ON COLUMN livros_termos.status IS 'Status do termo: GERADO, ASSINADO, CANCELADO';
COMMENT ON COLUMN livros_termos.hash_documento IS 'Hash SHA-256 do PDF para integridade';


-- ---------------------------------------------
-- Tabela: livros_termos_assinaturas
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS livros_termos_assinaturas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    termo_id UUID NOT NULL,
    user_id UUID NOT NULL,
    certificado_tipo VARCHAR(20) NOT NULL,
    certificado_titular VARCHAR(200) NOT NULL,
    certificado_cpf VARCHAR(14),
    certificado_emissor VARCHAR(200) NOT NULL,
    certificado_validade TIMESTAMP NOT NULL,
    certificado_serial VARCHAR(100) NOT NULL,
    certificado_dados JSONB NOT NULL DEFAULT '{}',
    data_assinatura TIMESTAMP NOT NULL DEFAULT NOW(),
    ip_origem VARCHAR(45),
    hash_assinatura VARCHAR(256) NOT NULL,
    algoritmo VARCHAR(50) NOT NULL DEFAULT 'SHA256withRSA',
    validado BOOLEAN NOT NULL DEFAULT false,
    data_validacao TIMESTAMP,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_livros_termos_ass_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_livros_termos_ass_termo
        FOREIGN KEY (termo_id) REFERENCES livros_termos(id),
    CONSTRAINT fk_livros_termos_ass_user
        FOREIGN KEY (user_id) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_livros_termos_ass_tipo
        CHECK (certificado_tipo IN ('A1', 'A3', 'CLOUD'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_livros_termos_ass_tenant
    ON livros_termos_assinaturas(tenant_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_ass_termo
    ON livros_termos_assinaturas(termo_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_ass_user
    ON livros_termos_assinaturas(user_id);
CREATE INDEX IF NOT EXISTS idx_livros_termos_ass_data
    ON livros_termos_assinaturas(data_assinatura);

-- Comentarios
COMMENT ON TABLE livros_termos_assinaturas IS 'Historico de assinaturas digitais dos termos de abertura';
COMMENT ON COLUMN livros_termos_assinaturas.id IS 'Identificador unico';
COMMENT ON COLUMN livros_termos_assinaturas.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN livros_termos_assinaturas.termo_id IS 'Termo que foi assinado';
COMMENT ON COLUMN livros_termos_assinaturas.certificado_tipo IS 'Tipo de certificado: A1, A3, CLOUD';
COMMENT ON COLUMN livros_termos_assinaturas.certificado_dados IS 'JSON com dados completos do certificado digital';
COMMENT ON COLUMN livros_termos_assinaturas.hash_assinatura IS 'Hash da assinatura digital aplicada';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Modelo padrao de Termo de Abertura (CNJ)
-- Deve ser inserido durante a instalacao do sistema

INSERT INTO livros_termos_modelos (
    tenant_id,
    competencia_id,
    nome,
    template_texto,
    variaveis,
    padrao,
    versao,
    created_by
)
VALUES (
    'tenant-uuid',  -- Sera substituido pelo tenant corrente
    NULL,           -- NULL = modelo padrao
    'Termo de Abertura - Padrao CNJ',
    'TERMO DE ABERTURA

Aos {{DATA_ABERTURA}}, neste {{CARTORIO_NOME}}, da Comarca de {{COMARCA}}, {{RESPONSAVEL}}, abro o presente {{TIPO_LIVRO}}, numero {{NUMERO_LIVRO}}, pertencente a Serie {{SERIE}}, contendo {{TOTAL_FOLHAS}} folhas numeradas e rubricadas, destinado ao registro de {{FINALIDADE}}.

O referido e verdade e dou fe.

{{LOCAL}}, {{DATA_ABERTURA}}.

_____________________________
{{RESPONSAVEL}}
{{CARGO}}',
    '{
        "NUMERO_LIVRO": {"fonte": "livros.numero", "tipo": "string"},
        "TIPO_LIVRO": {"fonte": "livros_tipos.descricao", "tipo": "string"},
        "SERIE": {"fonte": "livros.serie", "tipo": "string"},
        "DATA_ABERTURA": {"fonte": "sistema.data_atual", "tipo": "date", "formato": "extenso"},
        "TOTAL_FOLHAS": {"fonte": "livros.total_folhas", "tipo": "number", "formato": "extenso"},
        "CARTORIO_NOME": {"fonte": "tenants.nome", "tipo": "string"},
        "CARTORIO_CNS": {"fonte": "tenants.cns", "tipo": "string"},
        "COMARCA": {"fonte": "competencias.nome", "tipo": "string"},
        "RESPONSAVEL": {"fonte": "users.nome", "tipo": "string"},
        "CARGO": {"fonte": "users.cargo", "tipo": "string"},
        "FINALIDADE": {"fonte": "livros_tipos.finalidade", "tipo": "string"},
        "LOCAL": {"fonte": "competencias.cidade", "tipo": "string"}
    }'::jsonb,
    true,
    1,
    'system-uuid'
);
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Separacao de Modelos e Termos:** A tabela `livros_termos_modelos` permite configurar templates por competencia, enquanto `livros_termos` armazena os documentos gerados
- **Armazenamento do PDF:** Suporta tanto armazenamento direto (BYTEA) quanto URL externa, permitindo flexibilidade entre banco de dados e storage em nuvem
- **Historico de Assinaturas:** A tabela `livros_termos_assinaturas` registra todas as assinaturas, permitindo auditoria completa e re-assinatura se necessario
- **Variaveis em JSONB:** O campo `variaveis` nos modelos usa JSONB para flexibilidade, permitindo adicionar novas variaveis sem alterar schema

### Consideracoes de Performance

- Indices em `tenant_id` para isolamento multi-tenant eficiente
- Indice em `assinado = false` para buscar rapidamente termos pendentes de assinatura
- Hash do documento permite verificacao de integridade sem processar o PDF completo
- Considerar particionamento da tabela `livros_termos_assinaturas` por data se volume de assinaturas for muito grande

### Consideracoes de Seguranca

- Hash SHA-256 do documento garante integridade
- Armazenamento completo dos dados do certificado permite validacao posterior
- IP de origem registrado para auditoria de seguranca
- Campo `validado` permite re-validacao periodica das assinaturas

### Integracao com RF061 (Livros)

- Relacionamento 1:1 entre `livros` e `livros_termos`
- Termo e gerado automaticamente ao criar livro
- Constraint `uq_livros_termos_livro` garante unicidade

### Migracao de Dados

- Livros importados de sistemas legados podem ter termos anexados como PDF digitalizado
- Campo `modelo_id` pode ser NULL para termos importados (nao gerados pelo sistema)
- Status CANCELADO permite invalidar termos sem deletar (auditoria)

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
