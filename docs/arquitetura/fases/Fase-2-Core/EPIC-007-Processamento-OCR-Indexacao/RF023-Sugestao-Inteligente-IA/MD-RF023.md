# Modelo de Dados - RF023

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF023 - Sugestao Inteligente (IA)
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────────┐
│    tenants      │       │  ia_sugestoes       │
├─────────────────┤       ├─────────────────────┤
│ id (PK)         │──┐    │ id (PK)             │
│ nome            │  │    │ tenant_id (FK)      │──┐
│ ...             │  └───>│ documento_id (FK)   │  │
└─────────────────┘       │ tipo_sugestao       │  │
                          │ campo               │  │
                          │ valor_sugerido      │  │
                          │ score_confianca     │  │
                          │ ...                 │  │
                          └─────────────────────┘  │
                                    │              │
                                    │              │
                          ┌─────────┴──────────┐   │
                          │ ia_feedbacks       │   │
                          ├────────────────────┤   │
                          │ id (PK)            │   │
                          │ tenant_id (FK)     │<──┘
                          │ sugestao_id (FK)   │
                          │ tipo_feedback      │
                          │ valor_final        │
                          │ ...                │
                          └────────────────────┘
                                    │
                                    │
                          ┌─────────┴──────────┐
                          │ ia_anomalias       │
                          ├────────────────────┤
                          │ id (PK)            │
                          │ tenant_id (FK)     │
                          │ documento_id (FK)  │
                          │ tipo_anomalia      │
                          │ severidade         │
                          │ ...                │
                          └────────────────────┘

┌─────────────────────┐
│  ia_modelos         │
├─────────────────────┤
│ id (PK)             │
│ tenant_id (FK)      │
│ tipo_modelo         │
│ versao              │
│ metricas            │
│ ...                 │
└─────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: ia_sugestoes

**Descricao:** Armazena todas as sugestoes geradas pela IA para classificacao e preenchimento de campos

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| documento_id | UUID | NAO | - | FK para documentos |
| tipo_sugestao | VARCHAR(50) | NAO | - | CLASSIFICACAO, CAMPO, ENTIDADE |
| campo | VARCHAR(100) | SIM | NULL | Nome do campo sugerido (se aplicavel) |
| valor_sugerido | TEXT | NAO | - | Valor sugerido pela IA |
| valor_alternativo_1 | TEXT | SIM | NULL | Segunda melhor opcao |
| valor_alternativo_2 | TEXT | SIM | NULL | Terceira melhor opcao |
| score_confianca | DECIMAL(5,4) | NAO | - | Score de confianca (0.0000 a 1.0000) |
| score_alternativo_1 | DECIMAL(5,4) | SIM | NULL | Score da segunda opcao |
| score_alternativo_2 | DECIMAL(5,4) | SIM | NULL | Score da terceira opcao |
| nivel_confianca | VARCHAR(20) | NAO | - | ALTA (>0.90), MEDIA (0.70-0.90), BAIXA (<0.70) |
| contexto_extracao | TEXT | SIM | NULL | Trecho do texto que gerou a sugestao |
| features_relevantes | JSONB | SIM | NULL | Features/palavras-chave que influenciaram |
| modelo_versao | VARCHAR(50) | NAO | - | Versao do modelo que gerou a sugestao |
| aceita_auto | BOOLEAN | NAO | false | Se foi auto-aceita (confianca > 95%) |
| processado_em | TIMESTAMP | NAO | NOW() | Quando a sugestao foi gerada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou (sistema) |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ia_sugestoes_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_ia_sugestoes_documento | documento_id | BTREE | Busca por documento |
| idx_ia_sugestoes_tipo | tipo_sugestao | BTREE | Filtro por tipo de sugestao |
| idx_ia_sugestoes_confianca | score_confianca | BTREE | Ordenacao por confianca |
| idx_ia_sugestoes_processado | processado_em | BTREE | Performance em ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ia_sugestoes | PRIMARY KEY | id | Chave primaria |
| fk_ia_sugestoes_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ia_sugestoes_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Relacionamento com documento |
| fk_ia_sugestoes_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| chk_ia_sugestoes_tipo | CHECK | tipo_sugestao IN ('CLASSIFICACAO', 'CAMPO', 'ENTIDADE') | Tipos validos |
| chk_ia_sugestoes_score | CHECK | score_confianca >= 0 AND score_confianca <= 1 | Score valido |
| chk_ia_sugestoes_nivel | CHECK | nivel_confianca IN ('ALTA', 'MEDIA', 'BAIXA') | Niveis validos |

---

### 2.2 Tabela: ia_feedbacks

**Descricao:** Registra feedback dos usuarios sobre sugestoes da IA para aprendizado continuo

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| sugestao_id | UUID | NAO | - | FK para ia_sugestoes |
| documento_id | UUID | NAO | - | FK para documentos |
| tipo_feedback | VARCHAR(20) | NAO | - | CONFIRMACAO, CORRECAO, REJEICAO, ADICAO |
| valor_final | TEXT | SIM | NULL | Valor final apos correcao do usuario |
| justificativa | TEXT | SIM | NULL | Justificativa do usuario (se fornecida) |
| tempo_resposta | INTEGER | SIM | NULL | Tempo em segundos ate feedback |
| aceito_automatico | BOOLEAN | NAO | false | Se foi aceito automaticamente |
| utilizado_treinamento | BOOLEAN | NAO | false | Se foi usado para retreinar modelo |
| usuario_id | UUID | NAO | - | Usuario que forneceu o feedback |
| feedback_em | TIMESTAMP | NAO | NOW() | Quando o feedback foi dado |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ia_feedbacks_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ia_feedbacks_sugestao | sugestao_id | BTREE | Busca por sugestao |
| idx_ia_feedbacks_documento | documento_id | BTREE | Busca por documento |
| idx_ia_feedbacks_tipo | tipo_feedback | BTREE | Analise por tipo |
| idx_ia_feedbacks_usuario | usuario_id | BTREE | Analise por usuario |
| idx_ia_feedbacks_treinamento | utilizado_treinamento | BTREE | Controle de dataset treino |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ia_feedbacks | PRIMARY KEY | id | Chave primaria |
| fk_ia_feedbacks_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ia_feedbacks_sugestao | FOREIGN KEY | sugestao_id REFERENCES ia_sugestoes(id) | Relacionamento com sugestao |
| fk_ia_feedbacks_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Relacionamento com documento |
| fk_ia_feedbacks_usuario | FOREIGN KEY | usuario_id REFERENCES users(id) | Usuario que deu feedback |
| chk_ia_feedbacks_tipo | CHECK | tipo_feedback IN ('CONFIRMACAO', 'CORRECAO', 'REJEICAO', 'ADICAO') | Tipos validos |

---

### 2.3 Tabela: ia_anomalias

**Descricao:** Registra anomalias detectadas pela IA em documentos e metadados

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| documento_id | UUID | NAO | - | FK para documentos |
| tipo_anomalia | VARCHAR(50) | NAO | - | DATA_FUTURA, DATA_IMPOSSIVEL, VALOR_OUTLIER, DUPLICATA, SEQUENCIA, FORMATO |
| severidade | VARCHAR(20) | NAO | - | ALTA, MEDIA, BAIXA |
| campo_afetado | VARCHAR(100) | SIM | NULL | Nome do campo com anomalia |
| valor_anomalo | TEXT | SIM | NULL | Valor que gerou o alerta |
| valor_esperado | TEXT | SIM | NULL | Valor esperado ou sugerido |
| mensagem | TEXT | NAO | - | Descricao da anomalia |
| sugestao_correcao | TEXT | SIM | NULL | Sugestao de correcao |
| documento_similar_id | UUID | SIM | NULL | ID de documento similar (duplicata) |
| score_similaridade | DECIMAL(5,4) | SIM | NULL | Score de similaridade (0-1) |
| regra_violada | VARCHAR(100) | SIM | NULL | Codigo da regra violada |
| dados_contexto | JSONB | SIM | NULL | Dados adicionais de contexto |
| status_resolucao | VARCHAR(20) | NAO | 'PENDENTE' | PENDENTE, CORRIGIDO, IGNORADO |
| justificativa_ignorar | TEXT | SIM | NULL | Justificativa se ignorado |
| resolvido_em | TIMESTAMP | SIM | NULL | Quando foi resolvido |
| resolvido_por | UUID | SIM | NULL | Usuario que resolveu |
| detectado_em | TIMESTAMP | NAO | NOW() | Quando foi detectada |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou (sistema) |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ia_anomalias_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ia_anomalias_documento | documento_id | BTREE | Busca por documento |
| idx_ia_anomalias_tipo | tipo_anomalia | BTREE | Filtro por tipo |
| idx_ia_anomalias_severidade | severidade | BTREE | Filtro por severidade |
| idx_ia_anomalias_status | status_resolucao | BTREE | Filtro por status |
| idx_ia_anomalias_detectado | detectado_em | BTREE | Ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ia_anomalias | PRIMARY KEY | id | Chave primaria |
| fk_ia_anomalias_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ia_anomalias_documento | FOREIGN KEY | documento_id REFERENCES documentos(id) | Relacionamento com documento |
| fk_ia_anomalias_resolvido_por | FOREIGN KEY | resolvido_por REFERENCES users(id) | Usuario que resolveu |
| chk_ia_anomalias_tipo | CHECK | tipo_anomalia IN ('DATA_FUTURA', 'DATA_IMPOSSIVEL', 'VALOR_OUTLIER', 'DUPLICATA', 'SEQUENCIA', 'FORMATO') | Tipos validos |
| chk_ia_anomalias_severidade | CHECK | severidade IN ('ALTA', 'MEDIA', 'BAIXA') | Severidades validas |
| chk_ia_anomalias_status | CHECK | status_resolucao IN ('PENDENTE', 'CORRIGIDO', 'IGNORADO') | Status validos |

---

### 2.4 Tabela: ia_modelos

**Descricao:** Controla versoes e metricas dos modelos de IA em producao

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| tipo_modelo | VARCHAR(50) | NAO | - | CLASSIFICACAO, NER, ANOMALIA |
| nome_modelo | VARCHAR(100) | NAO | - | Nome descritivo do modelo |
| versao | VARCHAR(50) | NAO | - | Versao do modelo (ex: v2.3) |
| descricao | TEXT | SIM | NULL | Descricao das mudancas |
| framework | VARCHAR(50) | SIM | NULL | TensorFlow, PyTorch, Scikit-learn |
| algoritmo | VARCHAR(100) | SIM | NULL | BERT, SVM, RandomForest, etc |
| caminho_arquivo | TEXT | NAO | - | Caminho para arquivo do modelo |
| tamanho_mb | DECIMAL(10,2) | SIM | NULL | Tamanho em MB |
| dataset_treino | VARCHAR(200) | SIM | NULL | Identificador do dataset |
| num_exemplos_treino | INTEGER | SIM | NULL | Quantidade de exemplos usados |
| metricas | JSONB | NAO | - | Accuracy, Precision, Recall, F1, etc |
| hiperparametros | JSONB | SIM | NULL | Parametros do modelo |
| status | VARCHAR(20) | NAO | 'DESENVOLVIMENTO' | DESENVOLVIMENTO, STAGING, PRODUCAO, DEPRECATED |
| em_producao | BOOLEAN | NAO | false | Se esta ativo em producao |
| data_deploy | TIMESTAMP | SIM | NULL | Quando foi colocado em producao |
| data_deprecacao | TIMESTAMP | SIM | NULL | Quando foi deprecado |
| treinado_em | TIMESTAMP | NAO | NOW() | Quando o modelo foi treinado |
| treinado_por | UUID | NAO | - | Usuario que treinou |
| observacoes | TEXT | SIM | NULL | Notas adicionais |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ia_modelos_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ia_modelos_tipo | tipo_modelo | BTREE | Filtro por tipo |
| idx_ia_modelos_status | status | BTREE | Filtro por status |
| idx_ia_modelos_producao | em_producao | BTREE | Modelos ativos |
| idx_ia_modelos_versao | versao | BTREE | Busca por versao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ia_modelos | PRIMARY KEY | id | Chave primaria |
| fk_ia_modelos_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ia_modelos_treinado_por | FOREIGN KEY | treinado_por REFERENCES users(id) | Usuario que treinou |
| uq_ia_modelos_versao | UNIQUE | (tenant_id, tipo_modelo, versao) | Versao unica por tipo e tenant |
| chk_ia_modelos_tipo | CHECK | tipo_modelo IN ('CLASSIFICACAO', 'NER', 'ANOMALIA') | Tipos validos |
| chk_ia_modelos_status | CHECK | status IN ('DESENVOLVIMENTO', 'STAGING', 'PRODUCAO', 'DEPRECATED') | Status validos |

---

### 2.5 Tabela: ia_historico_treino

**Descricao:** Log de todas as sessoes de treinamento de modelos

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| modelo_id | UUID | NAO | - | FK para ia_modelos |
| tipo_treino | VARCHAR(20) | NAO | - | INICIAL, INCREMENTAL, RETREINO |
| dataset_usado | VARCHAR(200) | SIM | NULL | Identificador do dataset |
| num_exemplos | INTEGER | NAO | - | Total de exemplos |
| num_feedbacks_usados | INTEGER | SIM | NULL | Feedbacks incorporados |
| metricas_antes | JSONB | SIM | NULL | Metricas do modelo anterior |
| metricas_depois | JSONB | NAO | - | Metricas do novo modelo |
| melhoria_percentual | DECIMAL(5,2) | SIM | NULL | Percentual de melhoria |
| tempo_treino_minutos | INTEGER | SIM | NULL | Duracao do treinamento |
| recursos_utilizados | JSONB | SIM | NULL | CPU, GPU, RAM utilizados |
| status_treino | VARCHAR(20) | NAO | - | SUCESSO, FALHA, CANCELADO |
| erro_mensagem | TEXT | SIM | NULL | Mensagem de erro se falhou |
| logs_treino | TEXT | SIM | NULL | Logs completos do treino |
| promovido_producao | BOOLEAN | NAO | false | Se foi promovido para producao |
| iniciado_em | TIMESTAMP | NAO | NOW() | Quando iniciou |
| finalizado_em | TIMESTAMP | SIM | NULL | Quando finalizou |
| iniciado_por | UUID | NAO | - | Usuario que iniciou |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_ia_historico_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_ia_historico_modelo | modelo_id | BTREE | Busca por modelo |
| idx_ia_historico_tipo | tipo_treino | BTREE | Filtro por tipo |
| idx_ia_historico_status | status_treino | BTREE | Filtro por status |
| idx_ia_historico_iniciado | iniciado_em | BTREE | Ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_ia_historico | PRIMARY KEY | id | Chave primaria |
| fk_ia_historico_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_ia_historico_modelo | FOREIGN KEY | modelo_id REFERENCES ia_modelos(id) | Relacionamento com modelo |
| fk_ia_historico_iniciado_por | FOREIGN KEY | iniciado_por REFERENCES users(id) | Usuario que iniciou |
| chk_ia_historico_tipo | CHECK | tipo_treino IN ('INICIAL', 'INCREMENTAL', 'RETREINO') | Tipos validos |
| chk_ia_historico_status | CHECK | status_treino IN ('SUCESSO', 'FALHA', 'CANCELADO') | Status validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | ia_sugestoes | Tenant possui muitas sugestoes |
| tenants | 1:N | ia_feedbacks | Tenant possui muitos feedbacks |
| tenants | 1:N | ia_anomalias | Tenant possui muitas anomalias |
| tenants | 1:N | ia_modelos | Tenant possui muitos modelos |
| tenants | 1:N | ia_historico_treino | Tenant possui muitos treinos |
| documentos | 1:N | ia_sugestoes | Documento possui muitas sugestoes |
| documentos | 1:N | ia_feedbacks | Documento possui muitos feedbacks |
| documentos | 1:N | ia_anomalias | Documento possui muitas anomalias |
| ia_sugestoes | 1:N | ia_feedbacks | Sugestao possui muitos feedbacks |
| ia_modelos | 1:N | ia_historico_treino | Modelo possui muitos treinos |
| users | 1:N | ia_feedbacks | Usuario fornece muitos feedbacks |
| users | 1:N | ia_modelos | Usuario treina muitos modelos |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF023 - Sugestao Inteligente (IA)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: ia_sugestoes
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ia_sugestoes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    tipo_sugestao VARCHAR(50) NOT NULL,
    campo VARCHAR(100),
    valor_sugerido TEXT NOT NULL,
    valor_alternativo_1 TEXT,
    valor_alternativo_2 TEXT,
    score_confianca DECIMAL(5,4) NOT NULL,
    score_alternativo_1 DECIMAL(5,4),
    score_alternativo_2 DECIMAL(5,4),
    nivel_confianca VARCHAR(20) NOT NULL,
    contexto_extracao TEXT,
    features_relevantes JSONB,
    modelo_versao VARCHAR(50) NOT NULL,
    aceita_auto BOOLEAN NOT NULL DEFAULT false,
    processado_em TIMESTAMP NOT NULL DEFAULT NOW(),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ia_sugestoes_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ia_sugestoes_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ia_sugestoes_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_ia_sugestoes_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ia_sugestoes_tipo
        CHECK (tipo_sugestao IN ('CLASSIFICACAO', 'CAMPO', 'ENTIDADE')),
    CONSTRAINT chk_ia_sugestoes_score
        CHECK (score_confianca >= 0 AND score_confianca <= 1),
    CONSTRAINT chk_ia_sugestoes_nivel
        CHECK (nivel_confianca IN ('ALTA', 'MEDIA', 'BAIXA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_tenant
    ON ia_sugestoes(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_documento
    ON ia_sugestoes(documento_id);
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_tipo
    ON ia_sugestoes(tipo_sugestao);
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_confianca
    ON ia_sugestoes(score_confianca DESC);
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_processado
    ON ia_sugestoes(processado_em DESC);
CREATE INDEX IF NOT EXISTS idx_ia_sugestoes_ativo
    ON ia_sugestoes(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE ia_sugestoes IS 'Sugestoes geradas pela IA para classificacao e preenchimento';
COMMENT ON COLUMN ia_sugestoes.id IS 'Identificador unico da sugestao';
COMMENT ON COLUMN ia_sugestoes.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN ia_sugestoes.tipo_sugestao IS 'Tipo: CLASSIFICACAO, CAMPO ou ENTIDADE';
COMMENT ON COLUMN ia_sugestoes.score_confianca IS 'Score de confianca entre 0 e 1';
COMMENT ON COLUMN ia_sugestoes.nivel_confianca IS 'ALTA (>0.90), MEDIA (0.70-0.90), BAIXA (<0.70)';


-- ---------------------------------------------
-- Tabela: ia_feedbacks
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ia_feedbacks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    sugestao_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    tipo_feedback VARCHAR(20) NOT NULL,
    valor_final TEXT,
    justificativa TEXT,
    tempo_resposta INTEGER,
    aceito_automatico BOOLEAN NOT NULL DEFAULT false,
    utilizado_treinamento BOOLEAN NOT NULL DEFAULT false,
    usuario_id UUID NOT NULL,
    feedback_em TIMESTAMP NOT NULL DEFAULT NOW(),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ia_feedbacks_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ia_feedbacks_sugestao
        FOREIGN KEY (sugestao_id) REFERENCES ia_sugestoes(id),
    CONSTRAINT fk_ia_feedbacks_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ia_feedbacks_usuario
        FOREIGN KEY (usuario_id) REFERENCES users(id),
    CONSTRAINT fk_ia_feedbacks_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ia_feedbacks_tipo
        CHECK (tipo_feedback IN ('CONFIRMACAO', 'CORRECAO', 'REJEICAO', 'ADICAO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_tenant
    ON ia_feedbacks(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_sugestao
    ON ia_feedbacks(sugestao_id);
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_documento
    ON ia_feedbacks(documento_id);
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_tipo
    ON ia_feedbacks(tipo_feedback);
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_usuario
    ON ia_feedbacks(usuario_id);
CREATE INDEX IF NOT EXISTS idx_ia_feedbacks_treinamento
    ON ia_feedbacks(utilizado_treinamento) WHERE utilizado_treinamento = false;

-- Comentarios
COMMENT ON TABLE ia_feedbacks IS 'Feedback dos usuarios sobre sugestoes da IA';
COMMENT ON COLUMN ia_feedbacks.tipo_feedback IS 'CONFIRMACAO, CORRECAO, REJEICAO ou ADICAO';
COMMENT ON COLUMN ia_feedbacks.utilizado_treinamento IS 'Se foi usado para retreinar modelo';


-- ---------------------------------------------
-- Tabela: ia_anomalias
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ia_anomalias (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    documento_id UUID NOT NULL,
    tipo_anomalia VARCHAR(50) NOT NULL,
    severidade VARCHAR(20) NOT NULL,
    campo_afetado VARCHAR(100),
    valor_anomalo TEXT,
    valor_esperado TEXT,
    mensagem TEXT NOT NULL,
    sugestao_correcao TEXT,
    documento_similar_id UUID,
    score_similaridade DECIMAL(5,4),
    regra_violada VARCHAR(100),
    dados_contexto JSONB,
    status_resolucao VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    justificativa_ignorar TEXT,
    resolvido_em TIMESTAMP,
    resolvido_por UUID,
    detectado_em TIMESTAMP NOT NULL DEFAULT NOW(),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ia_anomalias_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ia_anomalias_documento
        FOREIGN KEY (documento_id) REFERENCES documentos(id),
    CONSTRAINT fk_ia_anomalias_resolvido_por
        FOREIGN KEY (resolvido_por) REFERENCES users(id),
    CONSTRAINT fk_ia_anomalias_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ia_anomalias_tipo
        CHECK (tipo_anomalia IN ('DATA_FUTURA', 'DATA_IMPOSSIVEL', 'VALOR_OUTLIER',
                                 'DUPLICATA', 'SEQUENCIA', 'FORMATO')),
    CONSTRAINT chk_ia_anomalias_severidade
        CHECK (severidade IN ('ALTA', 'MEDIA', 'BAIXA')),
    CONSTRAINT chk_ia_anomalias_status
        CHECK (status_resolucao IN ('PENDENTE', 'CORRIGIDO', 'IGNORADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_tenant
    ON ia_anomalias(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_documento
    ON ia_anomalias(documento_id);
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_tipo
    ON ia_anomalias(tipo_anomalia);
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_severidade
    ON ia_anomalias(severidade);
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_status
    ON ia_anomalias(status_resolucao);
CREATE INDEX IF NOT EXISTS idx_ia_anomalias_detectado
    ON ia_anomalias(detectado_em DESC);

-- Comentarios
COMMENT ON TABLE ia_anomalias IS 'Anomalias detectadas pela IA em documentos';
COMMENT ON COLUMN ia_anomalias.tipo_anomalia IS 'Tipo de anomalia detectada';
COMMENT ON COLUMN ia_anomalias.severidade IS 'ALTA (bloqueia), MEDIA (confirma), BAIXA (alerta)';
COMMENT ON COLUMN ia_anomalias.status_resolucao IS 'Status da resolucao da anomalia';


-- ---------------------------------------------
-- Tabela: ia_modelos
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ia_modelos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    tipo_modelo VARCHAR(50) NOT NULL,
    nome_modelo VARCHAR(100) NOT NULL,
    versao VARCHAR(50) NOT NULL,
    descricao TEXT,
    framework VARCHAR(50),
    algoritmo VARCHAR(100),
    caminho_arquivo TEXT NOT NULL,
    tamanho_mb DECIMAL(10,2),
    dataset_treino VARCHAR(200),
    num_exemplos_treino INTEGER,
    metricas JSONB NOT NULL,
    hiperparametros JSONB,
    status VARCHAR(20) NOT NULL DEFAULT 'DESENVOLVIMENTO',
    em_producao BOOLEAN NOT NULL DEFAULT false,
    data_deploy TIMESTAMP,
    data_deprecacao TIMESTAMP,
    treinado_em TIMESTAMP NOT NULL DEFAULT NOW(),
    treinado_por UUID NOT NULL,
    observacoes TEXT,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_ia_modelos_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ia_modelos_treinado_por
        FOREIGN KEY (treinado_por) REFERENCES users(id),
    CONSTRAINT fk_ia_modelos_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_ia_modelos_versao
        UNIQUE (tenant_id, tipo_modelo, versao),

    -- Check Constraints
    CONSTRAINT chk_ia_modelos_tipo
        CHECK (tipo_modelo IN ('CLASSIFICACAO', 'NER', 'ANOMALIA')),
    CONSTRAINT chk_ia_modelos_status
        CHECK (status IN ('DESENVOLVIMENTO', 'STAGING', 'PRODUCAO', 'DEPRECATED'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ia_modelos_tenant
    ON ia_modelos(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ia_modelos_tipo
    ON ia_modelos(tipo_modelo);
CREATE INDEX IF NOT EXISTS idx_ia_modelos_status
    ON ia_modelos(status);
CREATE INDEX IF NOT EXISTS idx_ia_modelos_producao
    ON ia_modelos(em_producao) WHERE em_producao = true;
CREATE INDEX IF NOT EXISTS idx_ia_modelos_versao
    ON ia_modelos(versao);

-- Comentarios
COMMENT ON TABLE ia_modelos IS 'Versoes e metricas dos modelos de IA';
COMMENT ON COLUMN ia_modelos.tipo_modelo IS 'CLASSIFICACAO, NER ou ANOMALIA';
COMMENT ON COLUMN ia_modelos.metricas IS 'JSON com accuracy, precision, recall, f1';
COMMENT ON COLUMN ia_modelos.em_producao IS 'Se esta ativo em producao';


-- ---------------------------------------------
-- Tabela: ia_historico_treino
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS ia_historico_treino (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    modelo_id UUID NOT NULL,
    tipo_treino VARCHAR(20) NOT NULL,
    dataset_usado VARCHAR(200),
    num_exemplos INTEGER NOT NULL,
    num_feedbacks_usados INTEGER,
    metricas_antes JSONB,
    metricas_depois JSONB NOT NULL,
    melhoria_percentual DECIMAL(5,2),
    tempo_treino_minutos INTEGER,
    recursos_utilizados JSONB,
    status_treino VARCHAR(20) NOT NULL,
    erro_mensagem TEXT,
    logs_treino TEXT,
    promovido_producao BOOLEAN NOT NULL DEFAULT false,
    iniciado_em TIMESTAMP NOT NULL DEFAULT NOW(),
    finalizado_em TIMESTAMP,
    iniciado_por UUID NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,

    -- Foreign Keys
    CONSTRAINT fk_ia_historico_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_ia_historico_modelo
        FOREIGN KEY (modelo_id) REFERENCES ia_modelos(id),
    CONSTRAINT fk_ia_historico_iniciado_por
        FOREIGN KEY (iniciado_por) REFERENCES users(id),
    CONSTRAINT fk_ia_historico_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_ia_historico_tipo
        CHECK (tipo_treino IN ('INICIAL', 'INCREMENTAL', 'RETREINO')),
    CONSTRAINT chk_ia_historico_status
        CHECK (status_treino IN ('SUCESSO', 'FALHA', 'CANCELADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_ia_historico_tenant
    ON ia_historico_treino(tenant_id);
CREATE INDEX IF NOT EXISTS idx_ia_historico_modelo
    ON ia_historico_treino(modelo_id);
CREATE INDEX IF NOT EXISTS idx_ia_historico_tipo
    ON ia_historico_treino(tipo_treino);
CREATE INDEX IF NOT EXISTS idx_ia_historico_status
    ON ia_historico_treino(status_treino);
CREATE INDEX IF NOT EXISTS idx_ia_historico_iniciado
    ON ia_historico_treino(iniciado_em DESC);

-- Comentarios
COMMENT ON TABLE ia_historico_treino IS 'Log de sessoes de treinamento de modelos';
COMMENT ON COLUMN ia_historico_treino.tipo_treino IS 'INICIAL, INCREMENTAL ou RETREINO';
COMMENT ON COLUMN ia_historico_treino.melhoria_percentual IS 'Percentual de melhoria nas metricas';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Modelo inicial de classificacao (placeholder)
INSERT INTO ia_modelos (tenant_id, tipo_modelo, nome_modelo, versao, framework, algoritmo,
                        caminho_arquivo, metricas, status, treinado_por, created_by)
VALUES
    ('00000000-0000-0000-0000-000000000001',
     'CLASSIFICACAO',
     'Classificador de Documentos Notariais',
     'v1.0',
     'Scikit-learn',
     'RandomForest',
     '/models/classificacao/v1.0/model.pkl',
     '{"accuracy": 0.85, "precision": 0.83, "recall": 0.82, "f1": 0.825}'::jsonb,
     'PRODUCAO',
     '00000000-0000-0000-0000-000000000001',
     '00000000-0000-0000-0000-000000000001');

-- Modelo inicial de NER (placeholder)
INSERT INTO ia_modelos (tenant_id, tipo_modelo, nome_modelo, versao, framework, algoritmo,
                        caminho_arquivo, metricas, status, treinado_por, created_by)
VALUES
    ('00000000-0000-0000-0000-000000000001',
     'NER',
     'Extrator de Entidades Notariais',
     'v1.0',
     'spaCy',
     'Transformer (BERT)',
     '/models/ner/v1.0/model',
     '{"accuracy": 0.88, "precision": 0.87, "recall": 0.86, "f1": 0.865}'::jsonb,
     'PRODUCAO',
     '00000000-0000-0000-0000-000000000001',
     '00000000-0000-0000-0000-000000000001');

-- Modelo inicial de deteccao de anomalias (placeholder)
INSERT INTO ia_modelos (tenant_id, tipo_modelo, nome_modelo, versao, framework, algoritmo,
                        caminho_arquivo, metricas, status, treinado_por, created_by)
VALUES
    ('00000000-0000-0000-0000-000000000001',
     'ANOMALIA',
     'Detector de Anomalias',
     'v1.0',
     'Scikit-learn',
     'IsolationForest',
     '/models/anomalia/v1.0/model.pkl',
     '{"precision": 0.78, "recall": 0.75, "f1": 0.765}'::jsonb,
     'PRODUCAO',
     '00000000-0000-0000-0000-000000000001',
     '00000000-0000-0000-0000-000000000001');
```

---

## 6. Observacoes

- **Multi-tenancy:** Todas as tabelas possuem tenant_id para isolamento completo de dados
- **Auditoria:** Campos created_at, created_by, updated_at, updated_by em todas as tabelas
- **Performance:** Indices criados para queries comuns (tenant, documento, tipo, data)
- **JSONB:** Usado para metricas e contextos flexiveis (permite queries estruturadas)
- **Scores:** Armazenados como DECIMAL(5,4) permitindo valores de 0.0000 a 1.0000
- **Versionamento:** Controle de versoes de modelos com historico completo de treinos
- **Feedback Loop:** Sistema completo de captura de feedback para aprendizado continuo
- **Anomalias:** Severidades controlam comportamento (ALTA bloqueia salvamento)
- **Confianca:** Niveis automaticos calculados a partir dos scores (ALTA >90%, MEDIA 70-90%, BAIXA <70%)
- **Aprendizado:** Pipeline completo de treino-teste-deploy com metricas comparativas
- **Escalabilidade:** Estrutura preparada para multiplos modelos simultaneos
- **Rastreabilidade:** Todo feedback e anomalia rastreavel ate documento e usuario original

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
