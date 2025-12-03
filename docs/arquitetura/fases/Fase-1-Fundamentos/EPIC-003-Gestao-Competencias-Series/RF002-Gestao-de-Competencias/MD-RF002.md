# Modelo de Dados - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF002 - Gestao de Competencias]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │   competencias      │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ tipo                │  │
└─────────────────┘       │ nome_personalizado  │  │
                          │ codigo_interno      │  │
                          │ responsavel_id (FK) │  │
                          │ ativo               │  │
                          └─────────────────────┘  │
                                        │          │
                                        │          │
                              ┌─────────┴──────────┴────────┐
                              │  competencias_configuracoes │
                              ├─────────────────────────────┤
                              │ id (PK)                     │
                              │ tenant_id (FK)              │
                              │ competencia_id (FK)         │
                              │ chave                       │
                              │ valor                       │
                              │ tipo_valor                  │
                              └─────────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: competencias

**Descricao:** Armazena as competencias (areas de atuacao) de cada cartorio. Cada tenant pode ter ate 5 competencias: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| tipo | VARCHAR(20) | NAO | - | Tipo da competencia: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS |
| nome_personalizado | VARCHAR(100) | SIM | NULL | Nome customizado pelo usuario (opcional) |
| codigo_interno | VARCHAR(20) | SIM | NULL | Codigo interno usado pelo cartorio |
| responsavel_id | UUID | NAO | - | Usuario responsavel pela competencia |
| numero_identificacao | VARCHAR(50) | SIM | NULL | Numero do tabelionato/registro (ex: Numero do RI, RCPN) |
| comarca | VARCHAR(100) | SIM | NULL | Comarca do cartorio |
| circunscricao | VARCHAR(100) | SIM | NULL | Circunscricao administrativa |
| subdistrito | VARCHAR(100) | SIM | NULL | Subdistrito (quando aplicavel) |
| email_notificacoes | VARCHAR(255) | SIM | NULL | Email para receber notificacoes |
| cor_tema | VARCHAR(7) | SIM | NULL | Cor hexadecimal para identificacao visual (#RRGGBB) |
| icone | VARCHAR(50) | SIM | NULL | Icone representativo da competencia |
| observacoes | TEXT | SIM | NULL | Observacoes gerais sobre a competencia |
| configuracao_completa | BOOLEAN | NAO | false | Indica se todas configuracoes obrigatorias foram feitas |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_competencias_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_competencias_tipo | tipo | BTREE | Performance em buscas por tipo |
| idx_competencias_ativo | ativo | BTREE | Filtro por competencias ativas |
| idx_competencias_responsavel | responsavel_id | BTREE | Performance em queries por responsavel |
| idx_competencias_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_competencias | PRIMARY KEY | id | Chave primaria |
| fk_competencias_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_competencias_responsavel | FOREIGN KEY | responsavel_id REFERENCES users(id) | Usuario responsavel |
| fk_competencias_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_competencias_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_competencias_tenant_tipo | UNIQUE | (tenant_id, tipo) | Cada tipo unico por tenant (RN-002.1) |
| chk_competencias_tipo | CHECK | tipo IN ('NOTAS','CIVIL','RTD','PROTESTO','IMOVEIS') | Valida tipos permitidos |
| chk_competencias_cor | CHECK | cor_tema ~* '^#[0-9A-F]{6}$' OR cor_tema IS NULL | Valida formato hexadecimal |

---

### 2.2 Tabela: competencias_configuracoes

**Descricao:** Armazena configuracoes especificas e parametrizadas de cada competencia em formato chave-valor, permitindo flexibilidade para diferentes tipos de configuracoes.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| competencia_id | UUID | NAO | - | FK para competencias |
| chave | VARCHAR(100) | NAO | - | Chave da configuracao (ex: numeracao_formato, api_habilitada) |
| valor | TEXT | SIM | NULL | Valor da configuracao |
| tipo_valor | VARCHAR(20) | NAO | 'string' | Tipo do valor: string, number, boolean, json |
| descricao | VARCHAR(255) | SIM | NULL | Descricao da configuracao |
| obrigatoria | BOOLEAN | NAO | false | Indica se a configuracao e obrigatoria |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_comp_config_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_comp_config_competencia | competencia_id | BTREE | Performance em joins |
| idx_comp_config_chave | chave | BTREE | Performance em buscas por chave |
| idx_comp_config_obrigatoria | obrigatoria | BTREE | Validacao de configuracoes obrigatorias |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_competencias_configuracoes | PRIMARY KEY | id | Chave primaria |
| fk_comp_config_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_comp_config_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) ON DELETE CASCADE | Relacionamento com competencia |
| fk_comp_config_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_comp_config_updated_by | FOREIGN KEY | updated_by REFERENCES users(id) | Auditoria |
| uq_comp_config_chave | UNIQUE | (competencia_id, chave) | Chave unica por competencia |
| chk_comp_config_tipo | CHECK | tipo_valor IN ('string','number','boolean','json') | Valida tipos permitidos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | competencias | Tenant possui multiplas competencias (max 5) |
| users | 1:N | competencias | Usuario e responsavel por competencias |
| competencias | 1:N | competencias_configuracoes | Competencia possui multiplas configuracoes |
| users | 1:N | competencias_configuracoes | Usuario cria/atualiza configuracoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF002 - Gestao de Competencias
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: competencias
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS competencias (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    nome_personalizado VARCHAR(100),
    codigo_interno VARCHAR(20),
    responsavel_id UUID NOT NULL,
    numero_identificacao VARCHAR(50),
    comarca VARCHAR(100),
    circunscricao VARCHAR(100),
    subdistrito VARCHAR(100),
    email_notificacoes VARCHAR(255),
    cor_tema VARCHAR(7),
    icone VARCHAR(50),
    observacoes TEXT,
    configuracao_completa BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_competencias_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_competencias_responsavel
        FOREIGN KEY (responsavel_id) REFERENCES users(id),
    CONSTRAINT fk_competencias_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_competencias_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_competencias_tenant_tipo
        UNIQUE (tenant_id, tipo),

    -- Check Constraints
    CONSTRAINT chk_competencias_tipo
        CHECK (tipo IN ('NOTAS','CIVIL','RTD','PROTESTO','IMOVEIS')),
    CONSTRAINT chk_competencias_cor
        CHECK (cor_tema ~* '^#[0-9A-F]{6}$' OR cor_tema IS NULL)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_competencias_tenant
    ON competencias(tenant_id);
CREATE INDEX IF NOT EXISTS idx_competencias_tipo
    ON competencias(tipo);
CREATE INDEX IF NOT EXISTS idx_competencias_ativo
    ON competencias(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_competencias_responsavel
    ON competencias(responsavel_id);
CREATE INDEX IF NOT EXISTS idx_competencias_created
    ON competencias(created_at);

-- Comentarios
COMMENT ON TABLE competencias IS 'Competencias (areas de atuacao) de cada cartorio';
COMMENT ON COLUMN competencias.id IS 'Identificador unico da competencia';
COMMENT ON COLUMN competencias.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN competencias.tipo IS 'Tipo da competencia: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS';
COMMENT ON COLUMN competencias.nome_personalizado IS 'Nome customizado pelo usuario';
COMMENT ON COLUMN competencias.codigo_interno IS 'Codigo interno usado pelo cartorio';
COMMENT ON COLUMN competencias.responsavel_id IS 'Usuario responsavel pela competencia';
COMMENT ON COLUMN competencias.numero_identificacao IS 'Numero do tabelionato/registro';
COMMENT ON COLUMN competencias.comarca IS 'Comarca do cartorio';
COMMENT ON COLUMN competencias.circunscricao IS 'Circunscricao administrativa';
COMMENT ON COLUMN competencias.subdistrito IS 'Subdistrito quando aplicavel';
COMMENT ON COLUMN competencias.email_notificacoes IS 'Email para receber notificacoes';
COMMENT ON COLUMN competencias.cor_tema IS 'Cor hexadecimal para identificacao visual';
COMMENT ON COLUMN competencias.icone IS 'Icone representativo da competencia';
COMMENT ON COLUMN competencias.observacoes IS 'Observacoes gerais';
COMMENT ON COLUMN competencias.configuracao_completa IS 'Indica se todas configuracoes obrigatorias foram feitas';
COMMENT ON COLUMN competencias.ativo IS 'Status ativo/inativo da competencia';


-- ---------------------------------------------
-- Tabela: competencias_configuracoes
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS competencias_configuracoes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_id UUID NOT NULL,
    chave VARCHAR(100) NOT NULL,
    valor TEXT,
    tipo_valor VARCHAR(20) NOT NULL DEFAULT 'string',
    descricao VARCHAR(255),
    obrigatoria BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_comp_config_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_comp_config_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id) ON DELETE CASCADE,
    CONSTRAINT fk_comp_config_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_comp_config_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_comp_config_chave
        UNIQUE (competencia_id, chave),

    -- Check Constraints
    CONSTRAINT chk_comp_config_tipo
        CHECK (tipo_valor IN ('string','number','boolean','json'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_comp_config_tenant
    ON competencias_configuracoes(tenant_id);
CREATE INDEX IF NOT EXISTS idx_comp_config_competencia
    ON competencias_configuracoes(competencia_id);
CREATE INDEX IF NOT EXISTS idx_comp_config_chave
    ON competencias_configuracoes(chave);
CREATE INDEX IF NOT EXISTS idx_comp_config_obrigatoria
    ON competencias_configuracoes(obrigatoria) WHERE obrigatoria = true;

-- Comentarios
COMMENT ON TABLE competencias_configuracoes IS 'Configuracoes parametrizadas de cada competencia';
COMMENT ON COLUMN competencias_configuracoes.id IS 'Identificador unico da configuracao';
COMMENT ON COLUMN competencias_configuracoes.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN competencias_configuracoes.competencia_id IS 'Competencia a qual pertence';
COMMENT ON COLUMN competencias_configuracoes.chave IS 'Chave da configuracao';
COMMENT ON COLUMN competencias_configuracoes.valor IS 'Valor da configuracao';
COMMENT ON COLUMN competencias_configuracoes.tipo_valor IS 'Tipo do valor: string, number, boolean, json';
COMMENT ON COLUMN competencias_configuracoes.descricao IS 'Descricao da configuracao';
COMMENT ON COLUMN competencias_configuracoes.obrigatoria IS 'Indica se a configuracao e obrigatoria';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Dados iniciais para competencias_configuracoes
-- Configuracoes padrao que podem ser aplicadas a cada tipo de competencia

-- Exemplo de configuracoes para NOTAS
-- INSERT INTO competencias_configuracoes (tenant_id, competencia_id, chave, valor, tipo_valor, descricao, obrigatoria, created_by)
-- VALUES
--     ('tenant-uuid', 'competencia-uuid', 'numeracao_formato', 'sequencial', 'string', 'Formato de numeracao dos atos', true, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'numeracao_proximo', '1', 'number', 'Proximo numero a ser usado', true, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'numeracao_prefixo', '', 'string', 'Prefixo do numero', false, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'numeracao_sufixo', '', 'string', 'Sufixo do numero', false, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'numeracao_zerar_anualmente', 'false', 'boolean', 'Zerar numeracao a cada ano', false, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'series_permitir_novas', 'true', 'boolean', 'Permite criacao de novas series', false, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'api_habilitada', 'false', 'boolean', 'API habilitada para integracao', false, 'user-uuid'),
--     ('tenant-uuid', 'competencia-uuid', 'webhook_url', '', 'string', 'URL do webhook para eventos', false, 'user-uuid');
```

---

## 6. Observacoes

- **Multi-Tenancy:** Todas as tabelas possuem tenant_id para garantir isolamento completo dos dados entre cartorios
- **Tipos de Competencia:** Limitados a 5 tipos fixos (NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS) conforme RN-002.1
- **Unicidade:** A constraint uq_competencias_tenant_tipo garante que cada tenant tenha no maximo uma competencia de cada tipo
- **Configuracoes Flexiveis:** A tabela competencias_configuracoes usa modelo chave-valor para permitir diferentes parametros por tipo de competencia
- **Validacao de Cor:** O campo cor_tema valida formato hexadecimal (#RRGGBB) via constraint check
- **Cascade Delete:** As configuracoes sao deletadas automaticamente quando a competencia e excluida (ON DELETE CASCADE)
- **Campos Especificos:** Campos como numero_identificacao, comarca, circunscricao variam de significado conforme o tipo (ex: para CIVIL e RCPN, para IMOVEIS e Numero do RI)
- **Auditoria Completa:** Todos os registros possuem campos de auditoria (created_at, created_by, updated_at, updated_by)
- **Performance:** Indices criados em campos frequentemente consultados (tenant_id, tipo, ativo, responsavel_id)
- **Configuracao Completa:** O campo configuracao_completa indica se a competencia esta pronta para uso

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
