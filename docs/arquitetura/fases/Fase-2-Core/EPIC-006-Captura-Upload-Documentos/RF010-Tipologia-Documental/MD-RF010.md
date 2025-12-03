# Modelo de Dados - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────┐       ┌──────────────────────┐
│      tenants        │       │  tipos_documentais   │
├─────────────────────┤       ├──────────────────────┤
│ id (PK)             │──┐    │ id (PK)              │
│ nome                │  │    │ tenant_id (FK)       │──┐
│ ...                 │  └───>│ codigo               │  │
└─────────────────────┘       │ nome                 │  │
                              │ categoria            │  │
                              │ competencias         │  │
                              │ retencao_anos        │  │
                              │ ativo                │  │
                              └──────────────────────┘  │
                                          │             │
                                          │             │
                       ┌──────────────────┴──────┐      │
                       │  metadados_tipos_doc    │      │
                       ├─────────────────────────┤      │
                       │ id (PK)                 │      │
                       │ tenant_id (FK)          │<─────┘
                       │ tipo_documental_id (FK) │
                       │ campo_nome              │
                       │ campo_tipo              │
                       │ obrigatorio             │
                       │ ordem                   │
                       └─────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: tipos_documentais

**Descricao:** Catalogo de tipos de documentos disponiveis no sistema. Define se o documento e um Ato de Livro (vinculado a folhas numeradas) ou Documento de Pasta (auxiliar sem numeracao).

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| codigo | VARCHAR(50) | NAO | - | Identificador unico do tipo (ex: ATO_NASCIMENTO, DOC_RG) |
| nome | VARCHAR(200) | NAO | - | Nome do tipo documental |
| categoria | VARCHAR(20) | NAO | - | ATO_LIVRO ou DOCUMENTO_PASTA |
| descricao | TEXT | SIM | NULL | Descricao do tipo documental |
| competencias | JSONB | SIM | NULL | Array de competencias que usam este tipo |
| metadados_config | JSONB | SIM | NULL | Configuracao de campos obrigatorios especificos |
| retencao_anos | INTEGER | SIM | NULL | Tempo de retencao em anos (NULL = indefinido) |
| permite_multiplas_paginas | BOOLEAN | NAO | false | Se ato de livro pode ocupar varias paginas |
| requer_vinculo_livro | BOOLEAN | NAO | false | Se requer vinculacao obrigatoria a livro |
| permite_exclusao | BOOLEAN | NAO | true | Se documento deste tipo pode ser excluido |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_tipos_doc_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_tipos_doc_codigo | codigo | BTREE | Performance em buscas por codigo |
| idx_tipos_doc_categoria | categoria | BTREE | Performance em filtros por categoria |
| idx_tipos_doc_created | created_at | BTREE | Performance em ordenacao |
| idx_tipos_doc_ativo | ativo | BTREE | Performance em filtros de ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_tipos_documentais | PRIMARY KEY | id | Chave primaria |
| fk_tipos_doc_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_tipos_doc_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_tipos_doc_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_tipos_doc_codigo | UNIQUE | (tenant_id, codigo) | Codigo unico por tenant |
| chk_tipos_doc_categoria | CHECK | categoria IN ('ATO_LIVRO', 'DOCUMENTO_PASTA') | Categorias validas |
| chk_tipos_doc_retencao | CHECK | retencao_anos IS NULL OR retencao_anos > 0 | Retencao positiva |

---

### 2.2 Tabela: metadados_tipos_doc

**Descricao:** Define campos customizados obrigatorios para cada tipo documental. Permite configurar formularios dinamicos de captura de metadados.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| tipo_documental_id | UUID | NAO | - | FK para tipos_documentais |
| campo_nome | VARCHAR(100) | NAO | - | Nome do campo (ex: numero_identidade) |
| campo_label | VARCHAR(200) | NAO | - | Label do campo (ex: Numero da Identidade) |
| campo_tipo | VARCHAR(50) | NAO | - | Tipo do campo (TEXT, NUMBER, DATE, SELECT, MULTISELECT) |
| opcoes | JSONB | SIM | NULL | Opcoes para campos SELECT/MULTISELECT |
| obrigatorio | BOOLEAN | NAO | false | Se campo e obrigatorio |
| ordem | INTEGER | NAO | 0 | Ordem de exibicao no formulario |
| validacao | JSONB | SIM | NULL | Regras de validacao (regex, min, max, etc) |
| ajuda | TEXT | SIM | NULL | Texto de ajuda para o campo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_metadados_tipos_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_metadados_tipos_tipo_doc | tipo_documental_id | BTREE | Performance em joins |
| idx_metadados_tipos_ordem | ordem | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_metadados_tipos_doc | PRIMARY KEY | id | Chave primaria |
| fk_metadados_tipos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_metadados_tipos_tipo_doc | FOREIGN KEY | tipo_documental_id REFERENCES tipos_documentais(id) ON DELETE CASCADE | Relacionamento |
| fk_metadados_tipos_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_metadados_tipos_campo | UNIQUE | (tipo_documental_id, campo_nome) | Campo unico por tipo |
| chk_metadados_tipos_campo_tipo | CHECK | campo_tipo IN ('TEXT', 'NUMBER', 'DATE', 'SELECT', 'MULTISELECT', 'BOOLEAN', 'TEXTAREA') | Tipos de campo validos |

---

### 2.3 Tabela: historico_conversao_tipos

**Descricao:** Registra conversoes de tipo documental para auditoria. Conversoes sao operacoes excepcionais que requerem aprovacao e justificativa.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| documento_id | UUID | NAO | - | ID do documento convertido |
| tipo_origem_id | UUID | NAO | - | FK para tipo documental original |
| tipo_destino_id | UUID | NAO | - | FK para tipo documental novo |
| justificativa | TEXT | NAO | - | Justificativa da conversao |
| aprovado_por | UUID | SIM | NULL | Usuario que aprovou a conversao |
| aprovado_em | TIMESTAMP | SIM | NULL | Data/hora da aprovacao |
| created_at | TIMESTAMP | NAO | NOW() | Data da conversao |
| created_by | UUID | NAO | - | Usuario que solicitou conversao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_hist_conv_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_hist_conv_documento | documento_id | BTREE | Busca por documento |
| idx_hist_conv_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_historico_conversao | PRIMARY KEY | id | Chave primaria |
| fk_hist_conv_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_hist_conv_tipo_origem | FOREIGN KEY | tipo_origem_id REFERENCES tipos_documentais(id) | Tipo original |
| fk_hist_conv_tipo_destino | FOREIGN KEY | tipo_destino_id REFERENCES tipos_documentais(id) | Tipo novo |
| fk_hist_conv_aprovado_por | FOREIGN KEY | aprovado_por REFERENCES users(id) | Aprovador |
| fk_hist_conv_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Solicitante |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | tipos_documentais | Tenant possui muitos tipos documentais |
| tipos_documentais | 1:N | metadados_tipos_doc | Tipo documental possui muitos metadados customizados |
| tipos_documentais | 1:N | historico_conversao_tipos | Tipo documental possui historico de conversoes (origem/destino) |
| users | 1:N | tipos_documentais | Usuario cria/atualiza tipos documentais |
| users | 1:N | metadados_tipos_doc | Usuario cria/atualiza metadados |
| users | 1:N | historico_conversao_tipos | Usuario solicita/aprova conversoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF010 - Tipologia Documental
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: tipos_documentais
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS tipos_documentais (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    codigo VARCHAR(50) NOT NULL,
    nome VARCHAR(200) NOT NULL,
    categoria VARCHAR(20) NOT NULL,
    descricao TEXT,
    competencias JSONB,
    metadados_config JSONB,
    retencao_anos INTEGER,
    permite_multiplas_paginas BOOLEAN NOT NULL DEFAULT false,
    requer_vinculo_livro BOOLEAN NOT NULL DEFAULT false,
    permite_exclusao BOOLEAN NOT NULL DEFAULT true,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_tipos_doc_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_tipos_doc_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_tipos_doc_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_tipos_doc_codigo
        UNIQUE (tenant_id, codigo),

    -- Check Constraints
    CONSTRAINT chk_tipos_doc_categoria
        CHECK (categoria IN ('ATO_LIVRO', 'DOCUMENTO_PASTA')),
    CONSTRAINT chk_tipos_doc_retencao
        CHECK (retencao_anos IS NULL OR retencao_anos > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_tipos_doc_tenant
    ON tipos_documentais(tenant_id);
CREATE INDEX IF NOT EXISTS idx_tipos_doc_codigo
    ON tipos_documentais(codigo);
CREATE INDEX IF NOT EXISTS idx_tipos_doc_categoria
    ON tipos_documentais(categoria);
CREATE INDEX IF NOT EXISTS idx_tipos_doc_created
    ON tipos_documentais(created_at);
CREATE INDEX IF NOT EXISTS idx_tipos_doc_ativo
    ON tipos_documentais(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE tipos_documentais IS 'Catalogo de tipos de documentos (Atos de Livro e Documentos de Pasta)';
COMMENT ON COLUMN tipos_documentais.id IS 'Identificador unico';
COMMENT ON COLUMN tipos_documentais.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN tipos_documentais.codigo IS 'Codigo identificador unico do tipo';
COMMENT ON COLUMN tipos_documentais.nome IS 'Nome do tipo documental';
COMMENT ON COLUMN tipos_documentais.categoria IS 'ATO_LIVRO ou DOCUMENTO_PASTA';
COMMENT ON COLUMN tipos_documentais.competencias IS 'Array JSON de competencias que usam este tipo';
COMMENT ON COLUMN tipos_documentais.retencao_anos IS 'Tempo de retencao em anos (NULL = indefinido)';


-- ---------------------------------------------
-- Tabela: metadados_tipos_doc
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS metadados_tipos_doc (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    tipo_documental_id UUID NOT NULL,
    campo_nome VARCHAR(100) NOT NULL,
    campo_label VARCHAR(200) NOT NULL,
    campo_tipo VARCHAR(50) NOT NULL,
    opcoes JSONB,
    obrigatorio BOOLEAN NOT NULL DEFAULT false,
    ordem INTEGER NOT NULL DEFAULT 0,
    validacao JSONB,
    ajuda TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_metadados_tipos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_metadados_tipos_tipo_doc
        FOREIGN KEY (tipo_documental_id) REFERENCES tipos_documentais(id) ON DELETE CASCADE,
    CONSTRAINT fk_metadados_tipos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_metadados_tipos_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_metadados_tipos_campo
        UNIQUE (tipo_documental_id, campo_nome),

    -- Check Constraints
    CONSTRAINT chk_metadados_tipos_campo_tipo
        CHECK (campo_tipo IN ('TEXT', 'NUMBER', 'DATE', 'SELECT', 'MULTISELECT', 'BOOLEAN', 'TEXTAREA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_metadados_tipos_tenant
    ON metadados_tipos_doc(tenant_id);
CREATE INDEX IF NOT EXISTS idx_metadados_tipos_tipo_doc
    ON metadados_tipos_doc(tipo_documental_id);
CREATE INDEX IF NOT EXISTS idx_metadados_tipos_ordem
    ON metadados_tipos_doc(ordem);

-- Comentarios
COMMENT ON TABLE metadados_tipos_doc IS 'Metadados customizados para cada tipo documental';
COMMENT ON COLUMN metadados_tipos_doc.campo_nome IS 'Nome interno do campo';
COMMENT ON COLUMN metadados_tipos_doc.campo_label IS 'Label exibido no formulario';
COMMENT ON COLUMN metadados_tipos_doc.campo_tipo IS 'Tipo do campo (TEXT, NUMBER, DATE, etc)';


-- ---------------------------------------------
-- Tabela: historico_conversao_tipos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS historico_conversao_tipos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    tipo_origem_id UUID NOT NULL,
    tipo_destino_id UUID NOT NULL,
    justificativa TEXT NOT NULL,
    aprovado_por UUID,
    aprovado_em TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_hist_conv_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_hist_conv_tipo_origem
        FOREIGN KEY (tipo_origem_id) REFERENCES tipos_documentais(id),
    CONSTRAINT fk_hist_conv_tipo_destino
        FOREIGN KEY (tipo_destino_id) REFERENCES tipos_documentais(id),
    CONSTRAINT fk_hist_conv_aprovado_por
        FOREIGN KEY (aprovado_por) REFERENCES users(id),
    CONSTRAINT fk_hist_conv_created_by
        FOREIGN KEY (created_by) REFERENCES users(id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_hist_conv_tenant
    ON historico_conversao_tipos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_hist_conv_documento
    ON historico_conversao_tipos(documento_id);
CREATE INDEX IF NOT EXISTS idx_hist_conv_created
    ON historico_conversao_tipos(created_at);

-- Comentarios
COMMENT ON TABLE historico_conversao_tipos IS 'Auditoria de conversoes de tipo documental';
COMMENT ON COLUMN historico_conversao_tipos.documento_id IS 'ID do documento convertido';
COMMENT ON COLUMN historico_conversao_tipos.justificativa IS 'Justificativa da conversao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Dados iniciais para tipos_documentais
-- =============================================

-- NOTA: Os UUIDs de tenant_id e created_by devem ser ajustados conforme o ambiente

-- Tipos de Atos de Livro (categoria: ATO_LIVRO)
INSERT INTO tipos_documentais (tenant_id, codigo, nome, categoria, descricao, requer_vinculo_livro, permite_multiplas_paginas, permite_exclusao, created_by)
VALUES
    ('00000000-0000-0000-0000-000000000001', 'ATO_NASCIMENTO', 'Assento de Nascimento', 'ATO_LIVRO', 'Registro de nascimento em livro notarial', true, false, false, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'ATO_CASAMENTO', 'Assento de Casamento', 'ATO_LIVRO', 'Registro de casamento em livro notarial', true, false, false, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'ATO_OBITO', 'Assento de Obito', 'ATO_LIVRO', 'Registro de obito em livro notarial', true, false, false, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'ATO_ESCRITURA', 'Escritura Publica', 'ATO_LIVRO', 'Escritura publica lavrada em livro de notas', true, true, false, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'ATO_PROCURACAO', 'Procuracao Publica', 'ATO_LIVRO', 'Procuracao publica lavrada em livro de notas', true, false, false, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'ATO_TESTAMENTO', 'Testamento Publico', 'ATO_LIVRO', 'Testamento publico lavrado em livro de notas', true, true, false, '00000000-0000-0000-0000-000000000001');

-- Tipos de Documentos de Pasta (categoria: DOCUMENTO_PASTA)
INSERT INTO tipos_documentais (tenant_id, codigo, nome, categoria, descricao, requer_vinculo_livro, permite_exclusao, retencao_anos, created_by)
VALUES
    ('00000000-0000-0000-0000-000000000001', 'DOC_IDENTIDADE', 'Documento de Identidade', 'DOCUMENTO_PASTA', 'RG, CPF, CNH e outros documentos de identificacao', false, true, 5, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_COMPROVANTE', 'Comprovante', 'DOCUMENTO_PASTA', 'Comprovantes de residencia, renda, etc', false, true, 2, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_PROCURACAO_PART', 'Procuracao Particular', 'DOCUMENTO_PASTA', 'Procuracoes particulares com reconhecimento de firma', false, true, 10, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_CERTIDAO', 'Certidao', 'DOCUMENTO_PASTA', 'Certidoes de outros cartorios', false, true, 5, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_ANEXO', 'Anexo de Ato', 'DOCUMENTO_PASTA', 'Documentos anexos a atos notariais', false, false, NULL, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_CORRESPONDENCIA', 'Correspondencia', 'DOCUMENTO_PASTA', 'Oficios, comunicados e correspondencias', false, true, 5, '00000000-0000-0000-0000-000000000001'),
    ('00000000-0000-0000-0000-000000000001', 'DOC_OUTROS', 'Outros Documentos', 'DOCUMENTO_PASTA', 'Documentos diversos nao classificados', false, true, 3, '00000000-0000-0000-0000-000000000001');
```

---

## 6. Observacoes

### Decisoes de Modelagem

1. **Categoria de Tipo Documental**: Campo `categoria` define se e `ATO_LIVRO` (vinculado a folhas numeradas) ou `DOCUMENTO_PASTA` (auxiliar sem numeracao), conforme RN-010.1 e RN-010.2.

2. **Flexibilidade de Metadados**: Tabela `metadados_tipos_doc` permite configurar campos customizados para cada tipo, suportando formularios dinamicos de captura.

3. **Auditoria de Conversoes**: Tabela `historico_conversao_tipos` registra todas as conversoes de tipo (operacao excepcional), incluindo justificativa e aprovacao, conforme RN-010.3.

4. **Flags de Comportamento**:
   - `permite_multiplas_paginas`: Define se ato pode ocupar mais de uma folha
   - `requer_vinculo_livro`: Obriga vinculacao a livro/pagina
   - `permite_exclusao`: Controla se documentos deste tipo podem ser excluidos

5. **Retencao de Dados**: Campo `retencao_anos` define politica de retencao por tipo. NULL significa retencao indefinida (comum para atos de livro).

### Consideracoes de Performance

- Indices em `tenant_id` em todas as tabelas para queries multi-tenant eficientes
- Indice em `categoria` para filtrar rapidamente Atos vs Documentos
- Indice em `ativo` com WHERE clause para otimizar busca de tipos ativos
- JSONB para campos `competencias` e `metadados_config` permite queries flexiveis com GIN indexes se necessario

### Notas sobre Migracao de Dados

- Seeds incluem tipos documentais basicos para Registro Civil e Notas
- UUIDs nos seeds devem ser substituidos pelos IDs reais do tenant e usuario do sistema
- Conversoes de tipo existentes devem ser migradas para `historico_conversao_tipos`
- Campo `metadados_config` em `tipos_documentais` pode ser migrado para `metadados_tipos_doc` para maior flexibilidade

### Integracao com Outros RFs

- **RF061 (Livros)**: Campo `requer_vinculo_livro` integra com sistema de livros
- **RF011 (Upload)**: Tipos documentais serao usados no processo de upload
- **RF012 (Metadados)**: Metadados customizados serao capturados conforme configuracao

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
