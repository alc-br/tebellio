# Modelo de Dados - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF031 - Filtros Avancados
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌────────────────────────┐
│    tenants      │       │   search_filter_       │
├─────────────────┤       │      presets           │
│ id (PK)         │──┐    ├────────────────────────┤
│ nome            │  │    │ id (PK)                │
│ ...             │  └───>│ tenant_id (FK)         │──┐
└─────────────────┘       │ usuario_id (FK)        │  │
                          │ nome                   │  │
                          │ descricao              │  │
                          │ compartilhado          │  │
                          │ configuracao_json      │  │
                          │ ativo                  │  │
                          └────────────────────────┘  │
                                    │                 │
                                    │                 │
                          ┌─────────┴──────────────┐  │
                          │  search_filter_        │  │
                          │  preferences           │  │
                          ├────────────────────────┤  │
                          │ id (PK)                │  │
                          │ tenant_id (FK)         │<─┘
                          │ usuario_id (FK)        │
                          │ preset_padrao_id (FK)  │
                          │ exibir_facetas         │
                          │ aplicar_auto           │
                          │ ordenacao_padrao       │
                          └────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: search_filter_presets

**Descricao:** Armazena presets (combinacoes salvas) de filtros de busca que usuarios podem criar e reutilizar

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| usuario_id | UUID | NAO | - | FK para usuario que criou o preset |
| nome | VARCHAR(200) | NAO | - | Nome do preset de filtros |
| descricao | TEXT | SIM | NULL | Descricao opcional do preset |
| compartilhado | BOOLEAN | NAO | false | Se preset e compartilhado com equipe |
| configuracao_json | JSONB | NAO | - | Configuracao completa dos filtros em JSON |
| uso_count | INTEGER | NAO | 0 | Contador de vezes que foi usado |
| ultima_utilizacao | TIMESTAMP | SIM | NULL | Data da ultima vez que foi aplicado |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_presets_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_presets_usuario | usuario_id | BTREE | Busca presets do usuario |
| idx_presets_compartilhado | compartilhado | BTREE | Filtro de presets compartilhados |
| idx_presets_nome | nome | BTREE | Busca por nome |
| idx_presets_created | created_at | BTREE | Performance em ordenacao |
| idx_presets_config | configuracao_json | GIN | Busca dentro da configuracao JSON |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_presets | PRIMARY KEY | id | Chave primaria |
| fk_presets_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_presets_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario proprietario |
| fk_presets_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_presets_nome_usuario | UNIQUE | (tenant_id, usuario_id, nome) | Nome unico por usuario/tenant |
| chk_presets_uso | CHECK | uso_count >= 0 | Contador nao pode ser negativo |

---

### 2.2 Tabela: search_filter_preferences

**Descricao:** Preferencias individuais de usuario para comportamento de filtros de busca

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| usuario_id | UUID | NAO | - | FK para usuario |
| preset_padrao_id | UUID | SIM | NULL | Preset aplicado automaticamente |
| exibir_facetas | BOOLEAN | NAO | true | Exibir contadores por tipo |
| aplicar_filtros_auto | BOOLEAN | NAO | false | Aplicar filtros automaticamente |
| ordenacao_padrao | VARCHAR(50) | NAO | 'relevancia' | Ordenacao padrao (relevancia, data, tipo) |
| itens_por_pagina | INTEGER | NAO | 25 | Quantidade de resultados por pagina |
| exibir_preview | BOOLEAN | NAO | true | Exibir preview de documentos |
| destacar_termos | BOOLEAN | NAO | true | Destacar termos de busca |
| historico_filtros_json | JSONB | SIM | NULL | Historico dos ultimos filtros aplicados |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_preferences_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_preferences_usuario | usuario_id | BTREE | Busca preferencias do usuario |
| idx_preferences_preset | preset_padrao_id | BTREE | Performance em joins com presets |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_preferences | PRIMARY KEY | id | Chave primaria |
| fk_preferences_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_preferences_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario |
| fk_preferences_preset | FOREIGN KEY | preset_padrao_id REFERENCES search_filter_presets(id) | Preset padrao |
| uq_preferences_usuario | UNIQUE | (tenant_id, usuario_id) | Uma preferencia por usuario/tenant |
| chk_preferences_itens | CHECK | itens_por_pagina BETWEEN 10 AND 100 | Limite de itens por pagina |
| chk_preferences_ordenacao | CHECK | ordenacao_padrao IN ('relevancia', 'data_desc', 'data_asc', 'tipo', 'livro') | Valores validos de ordenacao |

---

### 2.3 Tabela: search_filter_logs

**Descricao:** Log de uso de filtros para analytics e auditoria

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| usuario_id | UUID | NAO | - | FK para usuario que aplicou filtro |
| preset_id | UUID | SIM | NULL | FK para preset se foi usado |
| filtros_aplicados_json | JSONB | NAO | - | Filtros aplicados em formato JSON |
| termo_busca | TEXT | SIM | NULL | Termo de busca textual (se houver) |
| total_resultados | INTEGER | NAO | 0 | Quantidade de resultados encontrados |
| tempo_resposta_ms | INTEGER | SIM | NULL | Tempo de resposta em milissegundos |
| origem | VARCHAR(50) | NAO | 'web' | Origem da busca (web, api, mobile) |
| session_id | VARCHAR(100) | SIM | NULL | ID da sessao do usuario |
| created_at | TIMESTAMP | NAO | NOW() | Data/hora do log |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_logs_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_logs_usuario | usuario_id | BTREE | Analytics por usuario |
| idx_logs_preset | preset_id | BTREE | Rastreio de uso de presets |
| idx_logs_created | created_at | BTREE | Ordenacao cronologica |
| idx_logs_filtros | filtros_aplicados_json | GIN | Busca em filtros aplicados |
| idx_logs_origem | origem | BTREE | Filtro por origem |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_logs | PRIMARY KEY | id | Chave primaria |
| fk_logs_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_logs_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario |
| fk_logs_preset | FOREIGN KEY | preset_id REFERENCES search_filter_presets(id) | Preset usado |
| chk_logs_resultados | CHECK | total_resultados >= 0 | Resultados nao pode ser negativo |
| chk_logs_tempo | CHECK | tempo_resposta_ms >= 0 | Tempo nao pode ser negativo |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | search_filter_presets | Tenant possui muitos presets de filtros |
| tenants | 1:N | search_filter_preferences | Tenant possui muitas preferencias |
| tenants | 1:N | search_filter_logs | Tenant possui muitos logs |
| users | 1:N | search_filter_presets | Usuario cria muitos presets |
| users | 1:1 | search_filter_preferences | Usuario tem uma preferencia |
| users | 1:N | search_filter_logs | Usuario gera muitos logs |
| search_filter_presets | 1:N | search_filter_preferences | Preset pode ser padrao para varios usuarios |
| search_filter_presets | 1:N | search_filter_logs | Preset pode ser usado varias vezes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF031 - Filtros Avancados
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: search_filter_presets
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_filter_presets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    usuario_id UUID NOT NULL,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    compartilhado BOOLEAN NOT NULL DEFAULT false,
    configuracao_json JSONB NOT NULL,
    uso_count INTEGER NOT NULL DEFAULT 0,
    ultima_utilizacao TIMESTAMP,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_presets_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_presets_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_presets_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_presets_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_presets_nome_usuario
        UNIQUE (tenant_id, usuario_id, nome),

    -- Check Constraints
    CONSTRAINT chk_presets_uso
        CHECK (uso_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_presets_tenant
    ON search_filter_presets(tenant_id);
CREATE INDEX IF NOT EXISTS idx_presets_usuario
    ON search_filter_presets(usuario_id);
CREATE INDEX IF NOT EXISTS idx_presets_compartilhado
    ON search_filter_presets(compartilhado) WHERE compartilhado = true;
CREATE INDEX IF NOT EXISTS idx_presets_nome
    ON search_filter_presets(nome);
CREATE INDEX IF NOT EXISTS idx_presets_created
    ON search_filter_presets(created_at);
CREATE INDEX IF NOT EXISTS idx_presets_config
    ON search_filter_presets USING GIN(configuracao_json);
CREATE INDEX IF NOT EXISTS idx_presets_ativo
    ON search_filter_presets(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE search_filter_presets IS 'Presets salvos de filtros de busca';
COMMENT ON COLUMN search_filter_presets.id IS 'Identificador unico';
COMMENT ON COLUMN search_filter_presets.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN search_filter_presets.usuario_id IS 'Usuario proprietario do preset';
COMMENT ON COLUMN search_filter_presets.nome IS 'Nome do preset';
COMMENT ON COLUMN search_filter_presets.compartilhado IS 'Se preset e compartilhado com equipe';
COMMENT ON COLUMN search_filter_presets.configuracao_json IS 'Configuracao completa dos filtros (tipos, datas, livros, etc)';
COMMENT ON COLUMN search_filter_presets.uso_count IS 'Contador de utilizacoes';


-- ---------------------------------------------
-- Tabela: search_filter_preferences
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_filter_preferences (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    usuario_id UUID NOT NULL,
    preset_padrao_id UUID,
    exibir_facetas BOOLEAN NOT NULL DEFAULT true,
    aplicar_filtros_auto BOOLEAN NOT NULL DEFAULT false,
    ordenacao_padrao VARCHAR(50) NOT NULL DEFAULT 'relevancia',
    itens_por_pagina INTEGER NOT NULL DEFAULT 25,
    exibir_preview BOOLEAN NOT NULL DEFAULT true,
    destacar_termos BOOLEAN NOT NULL DEFAULT true,
    historico_filtros_json JSONB,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_preferences_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_preferences_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_preferences_preset
        FOREIGN KEY (preset_padrao_id) REFERENCES search_filter_presets(id),
    CONSTRAINT fk_preferences_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_preferences_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_preferences_usuario
        UNIQUE (tenant_id, usuario_id),

    -- Check Constraints
    CONSTRAINT chk_preferences_itens
        CHECK (itens_por_pagina BETWEEN 10 AND 100),
    CONSTRAINT chk_preferences_ordenacao
        CHECK (ordenacao_padrao IN ('relevancia', 'data_desc', 'data_asc', 'tipo', 'livro'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_preferences_tenant
    ON search_filter_preferences(tenant_id);
CREATE INDEX IF NOT EXISTS idx_preferences_usuario
    ON search_filter_preferences(usuario_id);
CREATE INDEX IF NOT EXISTS idx_preferences_preset
    ON search_filter_preferences(preset_padrao_id);

-- Comentarios
COMMENT ON TABLE search_filter_preferences IS 'Preferencias individuais de filtros de busca por usuario';
COMMENT ON COLUMN search_filter_preferences.id IS 'Identificador unico';
COMMENT ON COLUMN search_filter_preferences.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN search_filter_preferences.usuario_id IS 'Usuario dono das preferencias';
COMMENT ON COLUMN search_filter_preferences.preset_padrao_id IS 'Preset aplicado automaticamente ao buscar';
COMMENT ON COLUMN search_filter_preferences.exibir_facetas IS 'Exibir contadores por tipo de documento';
COMMENT ON COLUMN search_filter_preferences.aplicar_filtros_auto IS 'Aplicar filtros automaticamente ao selecionar';
COMMENT ON COLUMN search_filter_preferences.ordenacao_padrao IS 'Criterio padrao de ordenacao';
COMMENT ON COLUMN search_filter_preferences.itens_por_pagina IS 'Quantidade de resultados por pagina';
COMMENT ON COLUMN search_filter_preferences.historico_filtros_json IS 'Historico dos ultimos filtros aplicados';


-- ---------------------------------------------
-- Tabela: search_filter_logs
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS search_filter_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    usuario_id UUID NOT NULL,
    preset_id UUID,
    filtros_aplicados_json JSONB NOT NULL,
    termo_busca TEXT,
    total_resultados INTEGER NOT NULL DEFAULT 0,
    tempo_resposta_ms INTEGER,
    origem VARCHAR(50) NOT NULL DEFAULT 'web',
    session_id VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_logs_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_logs_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_logs_preset
        FOREIGN KEY (preset_id) REFERENCES search_filter_presets(id),

    -- Check Constraints
    CONSTRAINT chk_logs_resultados
        CHECK (total_resultados >= 0),
    CONSTRAINT chk_logs_tempo
        CHECK (tempo_resposta_ms >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_logs_tenant
    ON search_filter_logs(tenant_id);
CREATE INDEX IF NOT EXISTS idx_logs_usuario
    ON search_filter_logs(usuario_id);
CREATE INDEX IF NOT EXISTS idx_logs_preset
    ON search_filter_logs(preset_id);
CREATE INDEX IF NOT EXISTS idx_logs_created
    ON search_filter_logs(created_at);
CREATE INDEX IF NOT EXISTS idx_logs_filtros
    ON search_filter_logs USING GIN(filtros_aplicados_json);
CREATE INDEX IF NOT EXISTS idx_logs_origem
    ON search_filter_logs(origem);

-- Comentarios
COMMENT ON TABLE search_filter_logs IS 'Log de uso de filtros para analytics e auditoria';
COMMENT ON COLUMN search_filter_logs.id IS 'Identificador unico';
COMMENT ON COLUMN search_filter_logs.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN search_filter_logs.usuario_id IS 'Usuario que aplicou filtro';
COMMENT ON COLUMN search_filter_logs.preset_id IS 'Preset usado (se aplicavel)';
COMMENT ON COLUMN search_filter_logs.filtros_aplicados_json IS 'Filtros aplicados (tipos, datas, livros, etc)';
COMMENT ON COLUMN search_filter_logs.termo_busca IS 'Termo de busca textual';
COMMENT ON COLUMN search_filter_logs.total_resultados IS 'Quantidade de resultados encontrados';
COMMENT ON COLUMN search_filter_logs.tempo_resposta_ms IS 'Tempo de resposta em milissegundos';
COMMENT ON COLUMN search_filter_logs.origem IS 'Origem da busca (web, api, mobile)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais necessarios para filtros avancados
-- Presets e preferencias sao criados pelos usuarios durante o uso
```

---

## 6. Estrutura JSON - configuracao_json

### 6.1 Exemplo de Preset de Filtros

```json
{
  "version": "1.0",
  "filtros": {
    "tipos": ["NASCIMENTO", "CASAMENTO"],
    "competencia": "CIVIL",
    "data": {
      "campo": "data_registro",
      "tipo": "intervalo",
      "inicio": "2024-01-01",
      "fim": "2024-12-31"
    },
    "livro": {
      "serie": "SEDE",
      "livro_id": "uuid-livro-a-001",
      "livro_nome": "A-001 (Nascimentos)",
      "paginas": {
        "inicio": 1,
        "fim": 100
      }
    },
    "status": ["ATIVO", "ARQUIVADO"],
    "ordenacao": "data_desc"
  },
  "opcoes": {
    "aplicar_auto": false,
    "exibir_facetas": true
  }
}
```

### 6.2 Exemplo de Historico de Filtros

```json
{
  "ultimos_filtros": [
    {
      "timestamp": "2025-12-01T10:30:00Z",
      "tipos": ["NASCIMENTO"],
      "data_inicio": "2024-01-01",
      "resultados": 523
    },
    {
      "timestamp": "2025-12-01T09:15:00Z",
      "tipos": ["ESCRITURA"],
      "livro": "A-001",
      "resultados": 1245
    }
  ],
  "filtros_frequentes": {
    "tipos": {
      "NASCIMENTO": 45,
      "CASAMENTO": 32,
      "ESCRITURA": 28
    }
  }
}
```

### 6.3 Exemplo de Log de Filtros

```json
{
  "tipos_documentos": ["NASCIMENTO", "CASAMENTO"],
  "competencia": "CIVIL",
  "intervalo_datas": {
    "campo": "data_registro",
    "inicio": "2024-01-01",
    "fim": "2024-12-31"
  },
  "livro": {
    "id": "uuid-livro",
    "nome": "A-001",
    "paginas": "1-100"
  },
  "ordenacao": "data_desc",
  "pagina": 1,
  "itens_por_pagina": 25
}
```

---

## 7. Observacoes

### 7.1 Decisoes de Modelagem

- **JSONB para Configuracao:** Permite flexibilidade na estrutura de filtros sem alterar schema
- **Presets Compartilhados:** Facilitam padronizacao de buscas em equipes
- **Logs de Uso:** Permitem analytics de padroes de busca e otimizacao de performance
- **Preferencias por Usuario:** Personalizam experiencia de cada usuario
- **Indices GIN em JSONB:** Permitem buscas eficientes dentro das configuracoes JSON

### 7.2 Performance

- Indices em campos frequentemente filtrados (tenant_id, usuario_id, compartilhado)
- Indice GIN para busca em configuracao_json
- Particao de search_filter_logs pode ser necessaria para grandes volumes
- Considerar TTL para logs antigos (ex: manter apenas ultimos 6 meses)

### 7.3 Migracao

- Tabelas podem ser criadas de forma independente
- Nao ha dependencia de dados pre-existentes
- Migration deve criar indices CONCURRENTLY em producao
- Considerar criar search_filter_logs particionada desde o inicio se volume esperado for alto

### 7.4 Seguranca

- RLS (Row Level Security) deve ser implementado para multi-tenancy
- Presets compartilhados devem respeitar permissoes do usuario
- Logs nao devem expor dados sensiveis dos documentos
- Validar configuracao_json antes de persistir para evitar injection

### 7.5 Integracao com Elasticsearch

- Filtros devem ser traduzidos para queries Elasticsearch
- Configuracao JSON mapeia para DSL do Elasticsearch
- Logs podem incluir query Elasticsearch executada para debug
- Performance de filtros deve considerar indices do Elasticsearch

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
