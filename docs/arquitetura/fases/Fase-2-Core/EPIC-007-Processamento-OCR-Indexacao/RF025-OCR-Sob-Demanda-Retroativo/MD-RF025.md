# Modelo de Dados - RF025

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF025 - OCR Sob Demanda (Retroativo)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────┐
│    tenants      │       │  ocr_requisicoes     │
├─────────────────┤       ├──────────────────────┤
│ id (PK)         │──┐    │ id (PK)              │
│ nome            │  │    │ tenant_id (FK)       │──┐
│ ...             │  └───>│ documento_id (FK)    │  │
└─────────────────┘       │ usuario_id (FK)      │  │
                          │ tipo                 │  │
                          │ status               │  │
                          │ prioridade           │  │
                          │ ...                  │  │
                          └──────────────────────┘  │
                                    │               │
                                    │               │
                          ┌─────────┴───────────┐   │
                          │ ocr_processamentos  │   │
                          ├─────────────────────┤   │
                          │ id (PK)             │   │
                          │ tenant_id (FK)      │<──┘
                          │ requisicao_id (FK)  │
                          │ motor_ocr           │
                          │ status_processamento│
                          │ resultado_json      │
                          │ ...                 │
                          └─────────────────────┘
                                    │
                                    │
                          ┌─────────┴───────────┐
                          │ ocr_historico       │
                          ├─────────────────────┤
                          │ id (PK)             │
                          │ tenant_id (FK)      │
                          │ documento_id (FK)   │
                          │ processamento_id    │
                          │ versao_ocr          │
                          │ ativo               │
                          │ ...                 │
                          └─────────────────────┘
                                    │
                                    │
                          ┌─────────┴───────────┐
                          │ ocr_lotes           │
                          ├─────────────────────┤
                          │ id (PK)             │
                          │ tenant_id (FK)      │
                          │ usuario_id (FK)     │
                          │ nome_lote           │
                          │ status_lote         │
                          │ ...                 │
                          └─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: ocr_requisicoes

**Descricao:** Armazena requisicoes de OCR retroativo, tanto individuais quanto em lote

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| documento_id | UUID | NAO | - | FK para documentos |
| usuario_id | UUID | NAO | - | Usuario que solicitou |
| lote_id | UUID | SIM | NULL | FK para lote (se parte de lote) |
| tipo | VARCHAR(20) | NAO | 'INDIVIDUAL' | INDIVIDUAL, LOTE |
| status | VARCHAR(30) | NAO | 'PENDENTE' | PENDENTE, FILA, PROCESSANDO, CONCLUIDO, ERRO, CANCELADO |
| prioridade | INTEGER | NAO | 50 | 0-100 (maior = mais prioritario) |
| score_prioridade | DECIMAL(10,2) | NAO | 50.0 | Score calculado para ordenacao |
| motivo | VARCHAR(50) | SIM | NULL | MIGRADO, FALHA_ANTERIOR, NOVO_MOTOR, QUALIDADE_BAIXA, NOVO_IDIOMA |
| motor_solicitado | VARCHAR(30) | SIM | NULL | TESSERACT, AZURE, GOOGLE |
| idioma_solicitado | VARCHAR(10) | SIM | 'pt-BR' | Codigo ISO do idioma |
| qualidade_solicitada | VARCHAR(20) | SIM | 'ALTA' | BAIXA, MEDIA, ALTA |
| reindexar_apos | BOOLEAN | NAO | true | Reindexar documento apos OCR |
| gerar_pdf_pesquisavel | BOOLEAN | NAO | false | Gerar PDF com camada de texto |
| notificar_usuario | BOOLEAN | NAO | true | Notificar quando concluido |
| urgente | BOOLEAN | NAO | false | Marcado como urgente |
| tentativas | INTEGER | NAO | 0 | Numero de tentativas de processamento |
| max_tentativas | INTEGER | NAO | 3 | Maximo de tentativas |
| tempo_estimado_segundos | INTEGER | SIM | NULL | Tempo estimado de processamento |
| iniciado_em | TIMESTAMP | SIM | NULL | Data/hora de inicio |
| concluido_em | TIMESTAMP | SIM | NULL | Data/hora de conclusao |
| erro_mensagem | TEXT | SIM | NULL | Mensagem de erro se falhou |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_req_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_ocr_req_documento | documento_id | BTREE | Busca por documento |
| idx_ocr_req_usuario | usuario_id | BTREE | Busca por usuario |
| idx_ocr_req_lote | lote_id | BTREE | Busca por lote |
| idx_ocr_req_status | status | BTREE | Filtragem por status |
| idx_ocr_req_prioridade | (score_prioridade DESC, created_at) | BTREE | Ordenacao de fila |
| idx_ocr_req_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_requisicoes | PRIMARY KEY | id | Chave primaria |
| fk_ocr_req_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_req_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Documento alvo |
| fk_ocr_req_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario solicitante |
| fk_ocr_req_lote | FOREIGN KEY | lote_id REFERENCES ocr_lotes(id) | Lote pai |
| fk_ocr_req_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_ocr_req_tipo | CHECK | tipo IN ('INDIVIDUAL', 'LOTE') | Tipos validos |
| chk_ocr_req_status | CHECK | status IN ('PENDENTE', 'FILA', 'PROCESSANDO', 'CONCLUIDO', 'ERRO', 'CANCELADO') | Status validos |
| chk_ocr_req_prioridade | CHECK | prioridade BETWEEN 0 AND 100 | Prioridade valida |
| chk_ocr_req_tentativas | CHECK | tentativas <= max_tentativas | Tentativas validas |

---

### 2.2 Tabela: ocr_processamentos

**Descricao:** Armazena detalhes de cada processamento OCR realizado

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| requisicao_id | UUID | NAO | - | FK para requisicao |
| documento_id | UUID | NAO | - | FK para documento (desnormalizado) |
| motor_ocr | VARCHAR(30) | NAO | - | TESSERACT, AZURE, GOOGLE |
| versao_motor | VARCHAR(20) | SIM | NULL | Versao do motor utilizado |
| idioma | VARCHAR(10) | NAO | 'pt-BR' | Idioma processado |
| qualidade | VARCHAR(20) | NAO | 'ALTA' | Qualidade utilizada |
| status_processamento | VARCHAR(30) | NAO | 'INICIADO' | INICIADO, EM_PROGRESSO, CONCLUIDO, ERRO |
| progresso_percentual | INTEGER | NAO | 0 | 0-100 |
| paginas_total | INTEGER | SIM | NULL | Total de paginas |
| paginas_processadas | INTEGER | NAO | 0 | Paginas ja processadas |
| confianca_media | DECIMAL(5,2) | SIM | NULL | Confianca media 0-1 |
| caracteres_reconhecidos | INTEGER | SIM | NULL | Total de caracteres |
| palavras_reconhecidas | INTEGER | SIM | NULL | Total de palavras |
| caracteres_estranhos | INTEGER | SIM | NULL | Caracteres nao reconhecidos |
| texto_extraido | TEXT | SIM | NULL | Texto completo extraido |
| resultado_json | JSONB | SIM | NULL | Resultado completo do motor |
| metadata_json | JSONB | SIM | NULL | Metadados adicionais |
| tempo_processamento_segundos | INTEGER | SIM | NULL | Tempo total de processamento |
| custo_api | DECIMAL(10,4) | SIM | NULL | Custo se motor cloud |
| iniciado_em | TIMESTAMP | NAO | NOW() | Data/hora de inicio |
| concluido_em | TIMESTAMP | SIM | NULL | Data/hora de conclusao |
| erro_mensagem | TEXT | SIM | NULL | Mensagem de erro |
| erro_stack_trace | TEXT | SIM | NULL | Stack trace completo |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_proc_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_proc_requisicao | requisicao_id | BTREE | Busca por requisicao |
| idx_ocr_proc_documento | documento_id | BTREE | Busca por documento |
| idx_ocr_proc_status | status_processamento | BTREE | Filtragem por status |
| idx_ocr_proc_motor | motor_ocr | BTREE | Estatisticas por motor |
| idx_ocr_proc_created | created_at | BTREE | Ordenacao temporal |
| idx_ocr_proc_resultado | resultado_json | GIN | Busca em JSON |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_processamentos | PRIMARY KEY | id | Chave primaria |
| fk_ocr_proc_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_proc_requisicao | FOREIGN KEY | requisicao_id REFERENCES ocr_requisicoes(id) | Requisicao origem |
| fk_ocr_proc_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Documento |
| fk_ocr_proc_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_ocr_proc_motor | CHECK | motor_ocr IN ('TESSERACT', 'AZURE', 'GOOGLE') | Motores validos |
| chk_ocr_proc_status | CHECK | status_processamento IN ('INICIADO', 'EM_PROGRESSO', 'CONCLUIDO', 'ERRO') | Status validos |
| chk_ocr_proc_progresso | CHECK | progresso_percentual BETWEEN 0 AND 100 | Progresso valido |
| chk_ocr_proc_confianca | CHECK | confianca_media BETWEEN 0 AND 1 | Confianca valida |
| chk_ocr_proc_paginas | CHECK | paginas_processadas <= paginas_total | Paginas validas |

---

### 2.3 Tabela: ocr_historico

**Descricao:** Historico de versoes de OCR para cada documento, permitindo comparacao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| documento_id | UUID | NAO | - | FK para documento |
| processamento_id | UUID | NAO | - | FK para processamento |
| versao_ocr | INTEGER | NAO | 1 | Numero da versao (incremental) |
| motor_ocr | VARCHAR(30) | NAO | - | Motor utilizado |
| versao_motor | VARCHAR(20) | SIM | NULL | Versao do motor |
| confianca_media | DECIMAL(5,2) | SIM | NULL | Confianca media |
| texto_extraido | TEXT | SIM | NULL | Texto desta versao |
| resultado_json | JSONB | SIM | NULL | Resultado completo |
| ativo | BOOLEAN | NAO | false | Versao ativa para indexacao |
| data_processamento | TIMESTAMP | NAO | NOW() | Quando foi processado |
| definido_ativo_em | TIMESTAMP | SIM | NULL | Quando foi marcado ativo |
| definido_ativo_por | UUID | SIM | NULL | Usuario que marcou ativo |
| motivo_substituicao | TEXT | SIM | NULL | Por que foi substituido |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_hist_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_hist_documento | documento_id | BTREE | Busca por documento |
| idx_ocr_hist_processamento | processamento_id | BTREE | Busca por processamento |
| idx_ocr_hist_versao | (documento_id, versao_ocr) | BTREE | Busca por versao |
| idx_ocr_hist_ativo | (documento_id, ativo) | BTREE | Versao ativa |
| idx_ocr_hist_resultado | resultado_json | GIN | Busca em JSON |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_historico | PRIMARY KEY | id | Chave primaria |
| fk_ocr_hist_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_hist_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Documento |
| fk_ocr_hist_processamento | FOREIGN KEY | processamento_id REFERENCES ocr_processamentos(id) | Processamento |
| fk_ocr_hist_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| fk_ocr_hist_ativo_por | FOREIGN KEY | definido_ativo_por REFERENCES users(id) | Usuario que ativou |
| uq_ocr_hist_versao | UNIQUE | (tenant_id, documento_id, versao_ocr) | Versao unica por documento |
| chk_ocr_hist_versao | CHECK | versao_ocr > 0 | Versao positiva |
| chk_ocr_hist_ativo_unico | UNIQUE | (documento_id, ativo) WHERE ativo = true | Apenas uma versao ativa |

---

### 2.4 Tabela: ocr_lotes

**Descricao:** Controla processamentos em lote de OCR retroativo

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| usuario_id | UUID | NAO | - | Usuario que criou lote |
| nome_lote | VARCHAR(200) | NAO | - | Nome descritivo do lote |
| descricao | TEXT | SIM | NULL | Descricao detalhada |
| status_lote | VARCHAR(30) | NAO | 'CRIADO' | CRIADO, AGENDADO, EXECUTANDO, PAUSADO, CONCLUIDO, CANCELADO, ERRO |
| tipo_selecao | VARCHAR(30) | NAO | 'MANUAL' | MANUAL, FILTRO, QUERY |
| filtros_json | JSONB | SIM | NULL | Filtros aplicados |
| motor_ocr | VARCHAR(30) | NAO | 'TESSERACT' | Motor padrao para lote |
| prioridade_lote | INTEGER | NAO | 50 | Prioridade do lote |
| workers | INTEGER | NAO | 2 | Numero de processadores paralelos |
| processar_fora_expediente | BOOLEAN | NAO | false | Processar apenas fora expediente |
| agendado_para | TIMESTAMP | SIM | NULL | Data/hora agendada |
| total_documentos | INTEGER | NAO | 0 | Total de documentos |
| documentos_processados | INTEGER | NAO | 0 | Documentos ja processados |
| documentos_sucesso | INTEGER | NAO | 0 | Documentos com sucesso |
| documentos_erro | INTEGER | NAO | 0 | Documentos com erro |
| progresso_percentual | INTEGER | NAO | 0 | 0-100 |
| tempo_estimado_segundos | INTEGER | SIM | NULL | Tempo estimado total |
| tempo_decorrido_segundos | INTEGER | SIM | NULL | Tempo ja decorrido |
| velocidade_docs_min | DECIMAL(10,2) | SIM | NULL | Velocidade media |
| notificar_ao_concluir | BOOLEAN | NAO | true | Notificar usuario |
| gerar_relatorio | BOOLEAN | NAO | true | Gerar relatorio ao final |
| relatorio_path | VARCHAR(500) | SIM | NULL | Caminho do relatorio |
| iniciado_em | TIMESTAMP | SIM | NULL | Data/hora de inicio |
| concluido_em | TIMESTAMP | SIM | NULL | Data/hora de conclusao |
| pausado_em | TIMESTAMP | SIM | NULL | Data/hora de pausa |
| erro_mensagem | TEXT | SIM | NULL | Mensagem de erro |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ocr_lote_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ocr_lote_usuario | usuario_id | BTREE | Busca por usuario |
| idx_ocr_lote_status | status_lote | BTREE | Filtragem por status |
| idx_ocr_lote_agendado | agendado_para | BTREE | Lotes agendados |
| idx_ocr_lote_created | created_at | BTREE | Ordenacao temporal |
| idx_ocr_lote_filtros | filtros_json | GIN | Busca em filtros |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ocr_lotes | PRIMARY KEY | id | Chave primaria |
| fk_ocr_lote_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ocr_lote_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario criador |
| fk_ocr_lote_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_ocr_lote_status | CHECK | status_lote IN ('CRIADO', 'AGENDADO', 'EXECUTANDO', 'PAUSADO', 'CONCLUIDO', 'CANCELADO', 'ERRO') | Status validos |
| chk_ocr_lote_tipo | CHECK | tipo_selecao IN ('MANUAL', 'FILTRO', 'QUERY') | Tipos validos |
| chk_ocr_lote_workers | CHECK | workers BETWEEN 1 AND 10 | Workers validos |
| chk_ocr_lote_progresso | CHECK | progresso_percentual BETWEEN 0 AND 100 | Progresso valido |
| chk_ocr_lote_docs | CHECK | documentos_processados <= total_documentos | Documentos validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | ocr_requisicoes | Tenant possui muitas requisicoes |
| tenants | 1:N | ocr_processamentos | Tenant possui muitos processamentos |
| tenants | 1:N | ocr_historico | Tenant possui historico |
| tenants | 1:N | ocr_lotes | Tenant possui lotes |
| documentos | 1:N | ocr_requisicoes | Documento pode ter varias requisicoes |
| documentos | 1:N | ocr_processamentos | Documento pode ter varios processamentos |
| documentos | 1:N | ocr_historico | Documento possui historico de versoes |
| users | 1:N | ocr_requisicoes | Usuario solicita OCR |
| users | 1:N | ocr_lotes | Usuario cria lotes |
| ocr_lotes | 1:N | ocr_requisicoes | Lote contem requisicoes |
| ocr_requisicoes | 1:N | ocr_processamentos | Requisicao pode ter tentativas |
| ocr_processamentos | 1:1 | ocr_historico | Processamento gera entrada no historico |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF025 - OCR Sob Demanda (Retroativo)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: ocr_requisicoes
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_requisicoes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    usuario_id UUID NOT NULL,
    lote_id UUID,
    tipo VARCHAR(20) NOT NULL DEFAULT 'INDIVIDUAL',
    status VARCHAR(30) NOT NULL DEFAULT 'PENDENTE',
    prioridade INTEGER NOT NULL DEFAULT 50,
    score_prioridade DECIMAL(10,2) NOT NULL DEFAULT 50.0,
    motivo VARCHAR(50),
    motor_solicitado VARCHAR(30),
    idioma_solicitado VARCHAR(10) DEFAULT 'pt-BR',
    qualidade_solicitada VARCHAR(20) DEFAULT 'ALTA',
    reindexar_apos BOOLEAN NOT NULL DEFAULT true,
    gerar_pdf_pesquisavel BOOLEAN NOT NULL DEFAULT false,
    notificar_usuario BOOLEAN NOT NULL DEFAULT true,
    urgente BOOLEAN NOT NULL DEFAULT false,
    tentativas INTEGER NOT NULL DEFAULT 0,
    max_tentativas INTEGER NOT NULL DEFAULT 3,
    tempo_estimado_segundos INTEGER,
    iniciado_em TIMESTAMP,
    concluido_em TIMESTAMP,
    erro_mensagem TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_req_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_req_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ocr_req_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_ocr_req_lote
        FOREIGN KEY (lote_id) REFERENCES ocr_lotes(id),
    CONSTRAINT fk_ocr_req_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_req_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ocr_req_tipo
        CHECK (tipo IN ('INDIVIDUAL', 'LOTE')),
    CONSTRAINT chk_ocr_req_status
        CHECK (status IN ('PENDENTE', 'FILA', 'PROCESSANDO', 'CONCLUIDO', 'ERRO', 'CANCELADO')),
    CONSTRAINT chk_ocr_req_prioridade
        CHECK (prioridade BETWEEN 0 AND 100),
    CONSTRAINT chk_ocr_req_tentativas
        CHECK (tentativas <= max_tentativas)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_req_tenant
    ON ocr_requisicoes(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_req_documento
    ON ocr_requisicoes(documento_id);
CREATE INDEX IF NOT EXISTS idx_ocr_req_usuario
    ON ocr_requisicoes(usuario_id);
CREATE INDEX IF NOT EXISTS idx_ocr_req_lote
    ON ocr_requisicoes(lote_id);
CREATE INDEX IF NOT EXISTS idx_ocr_req_status
    ON ocr_requisicoes(status);
CREATE INDEX IF NOT EXISTS idx_ocr_req_prioridade
    ON ocr_requisicoes(score_prioridade DESC, created_at);
CREATE INDEX IF NOT EXISTS idx_ocr_req_created
    ON ocr_requisicoes(created_at);

-- Comentarios
COMMENT ON TABLE ocr_requisicoes IS 'Requisicoes de OCR retroativo individuais ou em lote';
COMMENT ON COLUMN ocr_requisicoes.id IS 'Identificador unico da requisicao';
COMMENT ON COLUMN ocr_requisicoes.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ocr_requisicoes.score_prioridade IS 'Score calculado para ordenacao na fila';
COMMENT ON COLUMN ocr_requisicoes.motivo IS 'Motivo da requisicao retroativa';


-- ---------------------------------------------
-- Tabela: ocr_processamentos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_processamentos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    requisicao_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    motor_ocr VARCHAR(30) NOT NULL,
    versao_motor VARCHAR(20),
    idioma VARCHAR(10) NOT NULL DEFAULT 'pt-BR',
    qualidade VARCHAR(20) NOT NULL DEFAULT 'ALTA',
    status_processamento VARCHAR(30) NOT NULL DEFAULT 'INICIADO',
    progresso_percentual INTEGER NOT NULL DEFAULT 0,
    paginas_total INTEGER,
    paginas_processadas INTEGER NOT NULL DEFAULT 0,
    confianca_media DECIMAL(5,2),
    caracteres_reconhecidos INTEGER,
    palavras_reconhecidas INTEGER,
    caracteres_estranhos INTEGER,
    texto_extraido TEXT,
    resultado_json JSONB,
    metadata_json JSONB,
    tempo_processamento_segundos INTEGER,
    custo_api DECIMAL(10,4),
    iniciado_em TIMESTAMP NOT NULL DEFAULT NOW(),
    concluido_em TIMESTAMP,
    erro_mensagem TEXT,
    erro_stack_trace TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_proc_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_proc_requisicao
        FOREIGN KEY (requisicao_id) REFERENCES ocr_requisicoes(id),
    CONSTRAINT fk_ocr_proc_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ocr_proc_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_proc_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ocr_proc_motor
        CHECK (motor_ocr IN ('TESSERACT', 'AZURE', 'GOOGLE')),
    CONSTRAINT chk_ocr_proc_status
        CHECK (status_processamento IN ('INICIADO', 'EM_PROGRESSO', 'CONCLUIDO', 'ERRO')),
    CONSTRAINT chk_ocr_proc_progresso
        CHECK (progresso_percentual BETWEEN 0 AND 100),
    CONSTRAINT chk_ocr_proc_confianca
        CHECK (confianca_media IS NULL OR confianca_media BETWEEN 0 AND 1),
    CONSTRAINT chk_ocr_proc_paginas
        CHECK (paginas_total IS NULL OR paginas_processadas <= paginas_total)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_proc_tenant
    ON ocr_processamentos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_requisicao
    ON ocr_processamentos(requisicao_id);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_documento
    ON ocr_processamentos(documento_id);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_status
    ON ocr_processamentos(status_processamento);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_motor
    ON ocr_processamentos(motor_ocr);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_created
    ON ocr_processamentos(created_at);
CREATE INDEX IF NOT EXISTS idx_ocr_proc_resultado
    ON ocr_processamentos USING GIN(resultado_json);

-- Comentarios
COMMENT ON TABLE ocr_processamentos IS 'Detalhes de cada processamento OCR realizado';
COMMENT ON COLUMN ocr_processamentos.id IS 'Identificador unico do processamento';
COMMENT ON COLUMN ocr_processamentos.resultado_json IS 'Resultado completo do motor OCR em JSON';
COMMENT ON COLUMN ocr_processamentos.confianca_media IS 'Confianca media entre 0 e 1';


-- ---------------------------------------------
-- Tabela: ocr_historico
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_historico (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    processamento_id UUID NOT NULL,
    versao_ocr INTEGER NOT NULL DEFAULT 1,
    motor_ocr VARCHAR(30) NOT NULL,
    versao_motor VARCHAR(20),
    confianca_media DECIMAL(5,2),
    texto_extraido TEXT,
    resultado_json JSONB,
    ativo BOOLEAN NOT NULL DEFAULT false,
    data_processamento TIMESTAMP NOT NULL DEFAULT NOW(),
    definido_ativo_em TIMESTAMP,
    definido_ativo_por UUID,
    motivo_substituicao TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_hist_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_hist_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ocr_hist_processamento
        FOREIGN KEY (processamento_id) REFERENCES ocr_processamentos(id),
    CONSTRAINT fk_ocr_hist_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_hist_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_hist_ativo_por
        FOREIGN KEY (definido_ativo_por) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_ocr_hist_versao
        UNIQUE (tenant_id, documento_id, versao_ocr),

    -- Check Constraints
    CONSTRAINT chk_ocr_hist_versao
        CHECK (versao_ocr > 0)
);

-- Indice parcial para garantir apenas uma versao ativa por documento
CREATE UNIQUE INDEX IF NOT EXISTS idx_ocr_hist_ativo_unico
    ON ocr_historico(documento_id)
    WHERE ativo = true;

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_hist_tenant
    ON ocr_historico(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_hist_documento
    ON ocr_historico(documento_id);
CREATE INDEX IF NOT EXISTS idx_ocr_hist_processamento
    ON ocr_historico(processamento_id);
CREATE INDEX IF NOT EXISTS idx_ocr_hist_versao
    ON ocr_historico(documento_id, versao_ocr);
CREATE INDEX IF NOT EXISTS idx_ocr_hist_ativo
    ON ocr_historico(documento_id, ativo);
CREATE INDEX IF NOT EXISTS idx_ocr_hist_resultado
    ON ocr_historico USING GIN(resultado_json);

-- Comentarios
COMMENT ON TABLE ocr_historico IS 'Historico de versoes de OCR para cada documento';
COMMENT ON COLUMN ocr_historico.versao_ocr IS 'Numero sequencial da versao';
COMMENT ON COLUMN ocr_historico.ativo IS 'Apenas uma versao pode estar ativa por documento';


-- ---------------------------------------------
-- Tabela: ocr_lotes
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ocr_lotes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    usuario_id UUID NOT NULL,
    nome_lote VARCHAR(200) NOT NULL,
    descricao TEXT,
    status_lote VARCHAR(30) NOT NULL DEFAULT 'CRIADO',
    tipo_selecao VARCHAR(30) NOT NULL DEFAULT 'MANUAL',
    filtros_json JSONB,
    motor_ocr VARCHAR(30) NOT NULL DEFAULT 'TESSERACT',
    prioridade_lote INTEGER NOT NULL DEFAULT 50,
    workers INTEGER NOT NULL DEFAULT 2,
    processar_fora_expediente BOOLEAN NOT NULL DEFAULT false,
    agendado_para TIMESTAMP,
    total_documentos INTEGER NOT NULL DEFAULT 0,
    documentos_processados INTEGER NOT NULL DEFAULT 0,
    documentos_sucesso INTEGER NOT NULL DEFAULT 0,
    documentos_erro INTEGER NOT NULL DEFAULT 0,
    progresso_percentual INTEGER NOT NULL DEFAULT 0,
    tempo_estimado_segundos INTEGER,
    tempo_decorrido_segundos INTEGER,
    velocidade_docs_min DECIMAL(10,2),
    notificar_ao_concluir BOOLEAN NOT NULL DEFAULT true,
    gerar_relatorio BOOLEAN NOT NULL DEFAULT true,
    relatorio_path VARCHAR(500),
    iniciado_em TIMESTAMP,
    concluido_em TIMESTAMP,
    pausado_em TIMESTAMP,
    erro_mensagem TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ocr_lote_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ocr_lote_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_ocr_lote_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ocr_lote_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ocr_lote_status
        CHECK (status_lote IN ('CRIADO', 'AGENDADO', 'EXECUTANDO', 'PAUSADO', 'CONCLUIDO', 'CANCELADO', 'ERRO')),
    CONSTRAINT chk_ocr_lote_tipo
        CHECK (tipo_selecao IN ('MANUAL', 'FILTRO', 'QUERY')),
    CONSTRAINT chk_ocr_lote_workers
        CHECK (workers BETWEEN 1 AND 10),
    CONSTRAINT chk_ocr_lote_progresso
        CHECK (progresso_percentual BETWEEN 0 AND 100),
    CONSTRAINT chk_ocr_lote_docs
        CHECK (documentos_processados <= total_documentos)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ocr_lote_tenant
    ON ocr_lotes(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ocr_lote_usuario
    ON ocr_lotes(usuario_id);
CREATE INDEX IF NOT EXISTS idx_ocr_lote_status
    ON ocr_lotes(status_lote);
CREATE INDEX IF NOT EXISTS idx_ocr_lote_agendado
    ON ocr_lotes(agendado_para);
CREATE INDEX IF NOT EXISTS idx_ocr_lote_created
    ON ocr_lotes(created_at);
CREATE INDEX IF NOT EXISTS idx_ocr_lote_filtros
    ON ocr_lotes USING GIN(filtros_json);

-- Comentarios
COMMENT ON TABLE ocr_lotes IS 'Controle de processamentos em lote de OCR retroativo';
COMMENT ON COLUMN ocr_lotes.id IS 'Identificador unico do lote';
COMMENT ON COLUMN ocr_lotes.workers IS 'Numero de processadores paralelos (1-10)';
COMMENT ON COLUMN ocr_lotes.filtros_json IS 'Filtros aplicados para selecao de documentos';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nenhum dado inicial necessario
-- As tabelas serao populadas conforme uso do sistema
```

---

## 6. Observacoes

### 6.1 Decisoes de Modelagem

- **Multi-tenancy**: Todas as tabelas incluem `tenant_id` para isolamento completo de dados
- **Versionamento**: `ocr_historico` mantem todas as versoes de OCR para comparacao
- **Apenas uma versao ativa**: Indice parcial garante que apenas uma versao de OCR esta ativa por documento
- **Score de prioridade**: Campo calculado para ordenacao eficiente da fila
- **JSONB**: Usado para `resultado_json` e `metadata_json` para flexibilidade
- **Desnormalizacao**: `documento_id` em `ocr_processamentos` para performance em queries
- **Soft delete**: Campo `ativo` permite desativacao sem perda de dados

### 6.2 Consideracoes de Performance

- Indices em campos de busca frequente (status, tenant_id, documento_id)
- Indice GIN em campos JSONB para busca eficiente
- Indice parcial para versao ativa (evita full scan)
- Indice composto em prioridade para ordenacao de fila
- Particionamento futuro em `ocr_processamentos` por data se volume crescer

### 6.3 Notas sobre Migracao

- Documentos existentes sem OCR podem ser identificados por query
- Script de migracao deve criar requisicoes iniciais para documentos legados
- Considerar processamento gradual para nao sobrecarregar sistema
- Priorizar documentos mais acessados ou criticos

### 6.4 Integracao com Outros RFs

- **RF020**: Tabelas se relacionam com processamento automatico
- **RF023**: Indexacao usa texto da versao ativa em `ocr_historico`
- **RF024**: Busca acessa `ocr_historico.texto_extraido`
- **Auditoria**: Todos os campos de auditoria (`created_by`, `updated_by`) presentes

### 6.5 Triggers e Funcoes Recomendadas

```sql
-- Trigger para auto-incrementar versao_ocr
CREATE OR REPLACE FUNCTION auto_increment_versao_ocr()
RETURNS TRIGGER AS $$
BEGIN
    NEW.versao_ocr := COALESCE(
        (SELECT MAX(versao_ocr) + 1
         FROM ocr_historico
         WHERE documento_id = NEW.documento_id
         AND tenant_id = NEW.tenant_id),
        1
    );
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_auto_increment_versao_ocr
    BEFORE INSERT ON ocr_historico
    FOR EACH ROW
    EXECUTE FUNCTION auto_increment_versao_ocr();

-- Trigger para atualizar progresso do lote
CREATE OR REPLACE FUNCTION atualizar_progresso_lote()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE ocr_lotes
    SET
        documentos_processados = (
            SELECT COUNT(*)
            FROM ocr_requisicoes
            WHERE lote_id = NEW.lote_id
            AND status IN ('CONCLUIDO', 'ERRO')
        ),
        documentos_sucesso = (
            SELECT COUNT(*)
            FROM ocr_requisicoes
            WHERE lote_id = NEW.lote_id
            AND status = 'CONCLUIDO'
        ),
        documentos_erro = (
            SELECT COUNT(*)
            FROM ocr_requisicoes
            WHERE lote_id = NEW.lote_id
            AND status = 'ERRO'
        ),
        progresso_percentual = CASE
            WHEN total_documentos > 0 THEN
                (SELECT COUNT(*) * 100 / total_documentos
                 FROM ocr_requisicoes
                 WHERE lote_id = NEW.lote_id
                 AND status IN ('CONCLUIDO', 'ERRO'))
            ELSE 0
        END,
        updated_at = NOW()
    WHERE id = NEW.lote_id;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_atualizar_progresso_lote
    AFTER UPDATE OF status ON ocr_requisicoes
    FOR EACH ROW
    WHEN (NEW.lote_id IS NOT NULL)
    EXECUTE FUNCTION atualizar_progresso_lote();
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
