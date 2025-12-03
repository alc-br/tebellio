# Modelo de Dados - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF053 - Deteccao de Anomalias]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────┐       ┌──────────────────────┐
│      tenants        │       │ anomaly_rules        │
├─────────────────────┤       ├──────────────────────┤
│ id (PK)             │──┐    │ id (PK)              │
│ nome                │  │    │ tenant_id (FK)       │──┐
│ ...                 │  └───>│ rule_code            │  │
└─────────────────────┘       │ rule_name            │  │
                              │ threshold_value      │  │
                              │ window_minutes       │  │
                              │ severity_level       │  │
                              │ auto_action          │  │
                              │ is_active            │  │
                              └──────────────────────┘  │
                                        │               │
                                        │               │
                          ┌─────────────┴────────┐      │
                          │                      │      │
                ┌─────────┴──────────┐  ┌────────┴──────────────┐
                │ anomaly_detections │  │ anomaly_notifications │
                ├────────────────────┤  ├───────────────────────┤
                │ id (PK)            │  │ id (PK)               │
                │ tenant_id (FK)     │<─┤ tenant_id (FK)        │
                │ rule_id (FK)       │  │ detection_id (FK)     │
                │ user_id (FK)       │  │ recipient_id (FK)     │
                │ severity           │  │ channel               │
                │ status             │  │ sent_at               │
                │ event_data         │  │ read_at               │
                │ ip_address         │  └───────────────────────┘
                │ geolocation        │
                │ detected_at        │
                │ resolved_at        │
                └────────────────────┘
                          │
                          │
                ┌─────────┴────────────┐
                │ anomaly_actions      │
                ├──────────────────────┤
                │ id (PK)              │
                │ tenant_id (FK)       │
                │ detection_id (FK)    │
                │ action_type          │
                │ action_taken         │
                │ blocked_until        │
                │ executed_at          │
                └──────────────────────┘
                          │
                          │
                ┌─────────┴────────────┐
                │ anomaly_resolutions  │
                ├──────────────────────┤
                │ id (PK)              │
                │ tenant_id (FK)       │
                │ detection_id (FK)    │
                │ resolution_type      │
                │ justification        │
                │ resolved_by (FK)     │
                │ resolved_at          │
                └──────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: anomaly_rules

**Descricao:** Armazena as regras de deteccao de anomalias configuradas por tenant, incluindo thresholds, acoes automaticas e severidade.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| rule_code | VARCHAR(50) | NAO | - | Codigo da regra (BRUTE_FORCE, MASS_DOWNLOAD, etc) |
| rule_name | VARCHAR(200) | NAO | - | Nome descritivo da regra |
| description | TEXT | SIM | NULL | Descricao detalhada da regra |
| threshold_value | INTEGER | NAO | 0 | Valor limite para disparar anomalia |
| window_minutes | INTEGER | NAO | 5 | Janela de tempo em minutos |
| severity_level | VARCHAR(20) | NAO | 'MEDIA' | Nivel de severidade (BAIXA, MEDIA, ALTA, CRITICA) |
| auto_action | VARCHAR(50) | NAO | 'ALERTA' | Acao automatica (ALERTA, BLOQUEAR_SESSAO, etc) |
| notification_channels | JSONB | SIM | NULL | Canais de notificacao (email, sms, push, webhook) |
| recipients | JSONB | SIM | NULL | Lista de destinatarios |
| exception_users | JSONB | SIM | NULL | Usuarios isentos da regra |
| custom_config | JSONB | SIM | NULL | Configuracoes customizadas por tipo de regra |
| is_active | BOOLEAN | NAO | true | Regra ativa/inativa |
| is_system | BOOLEAN | NAO | false | Regra do sistema (nao pode ser deletada) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_anomaly_rules_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_anomaly_rules_code | rule_code | BTREE | Busca rapida por codigo |
| idx_anomaly_rules_active | is_active, tenant_id | BTREE | Regras ativas por tenant |
| idx_anomaly_rules_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_anomaly_rules | PRIMARY KEY | id | Chave primaria |
| fk_anomaly_rules_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_anomaly_rules_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_anomaly_rules_code | UNIQUE | (tenant_id, rule_code) | Codigo unico por tenant |
| chk_anomaly_rules_threshold | CHECK | threshold_value >= 0 | Threshold nao negativo |
| chk_anomaly_rules_window | CHECK | window_minutes > 0 | Janela de tempo valida |
| chk_anomaly_rules_severity | CHECK | severity_level IN ('BAIXA','MEDIA','ALTA','CRITICA') | Severidade valida |
| chk_anomaly_rules_action | CHECK | auto_action IN ('ALERTA','ALERTA_USUARIO','BLOQUEAR_SESSAO','BLOQUEAR_USUARIO','BLOQUEAR_IP','REQUERER_MFA') | Acao valida |

---

### 2.2 Tabela: anomaly_detections

**Descricao:** Registra todas as anomalias detectadas pelo sistema, com contexto completo do evento, status e resolucao.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| rule_id | UUID | NAO | - | FK para anomaly_rules |
| user_id | UUID | SIM | NULL | Usuario relacionado a anomalia |
| severity | VARCHAR(20) | NAO | - | Severidade da anomalia |
| status | VARCHAR(20) | NAO | 'ABERTA' | Status (ABERTA, EM_ANALISE, RESOLVIDA, FALSO_POSITIVO) |
| event_type | VARCHAR(50) | NAO | - | Tipo de evento que disparou |
| event_count | INTEGER | NAO | 1 | Quantidade de eventos na janela |
| event_data | JSONB | NAO | '{}' | Dados detalhados do evento |
| ip_address | VARCHAR(45) | SIM | NULL | IP de origem (IPv4 ou IPv6) |
| user_agent | TEXT | SIM | NULL | User agent do navegador |
| geolocation | JSONB | SIM | NULL | Dados de geolocalizacao (pais, cidade, lat/lng) |
| session_id | VARCHAR(255) | SIM | NULL | ID da sessao ativa |
| risk_score | DECIMAL(5,2) | SIM | NULL | Score de risco calculado (0-100) |
| is_false_positive | BOOLEAN | NAO | false | Marcado como falso positivo |
| detected_at | TIMESTAMP | NAO | NOW() | Data/hora da deteccao |
| acknowledged_at | TIMESTAMP | SIM | NULL | Data/hora do reconhecimento |
| acknowledged_by | UUID | SIM | NULL | Usuario que reconheceu |
| resolved_at | TIMESTAMP | SIM | NULL | Data/hora da resolucao |
| resolved_by | UUID | SIM | NULL | Usuario que resolveu |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_anomaly_detections_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_anomaly_detections_rule | rule_id | BTREE | Busca por regra |
| idx_anomaly_detections_user | user_id | BTREE | Busca por usuario |
| idx_anomaly_detections_status | status, tenant_id | BTREE | Anomalias por status |
| idx_anomaly_detections_severity | severity, detected_at | BTREE | Anomalias por severidade |
| idx_anomaly_detections_detected | detected_at DESC | BTREE | Ordenacao por data |
| idx_anomaly_detections_ip | ip_address | BTREE | Busca por IP |
| idx_anomaly_detections_event_data | event_data | GIN | Busca em dados JSON |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_anomaly_detections | PRIMARY KEY | id | Chave primaria |
| fk_anomaly_detections_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_anomaly_detections_rule | FOREIGN KEY | rule_id REFERENCES anomaly_rules(id) | Regra violada |
| fk_anomaly_detections_user | FOREIGN KEY | user_id REFERENCES users(id) | Usuario relacionado |
| fk_anomaly_detections_ack_by | FOREIGN KEY | acknowledged_by REFERENCES users(id) | Quem reconheceu |
| fk_anomaly_detections_res_by | FOREIGN KEY | resolved_by REFERENCES users(id) | Quem resolveu |
| chk_anomaly_detections_severity | CHECK | severity IN ('BAIXA','MEDIA','ALTA','CRITICA') | Severidade valida |
| chk_anomaly_detections_status | CHECK | status IN ('ABERTA','EM_ANALISE','RESOLVIDA','FALSO_POSITIVO') | Status valido |
| chk_anomaly_detections_count | CHECK | event_count > 0 | Contagem positiva |

---

### 2.3 Tabela: anomaly_actions

**Descricao:** Registra todas as acoes automaticas executadas em resposta a anomalias detectadas.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| detection_id | UUID | NAO | - | FK para anomaly_detections |
| action_type | VARCHAR(50) | NAO | - | Tipo de acao (BLOQUEAR_SESSAO, BLOQUEAR_USUARIO, etc) |
| action_taken | TEXT | NAO | - | Descricao da acao tomada |
| target_type | VARCHAR(50) | SIM | NULL | Tipo de alvo (USER, IP, SESSION) |
| target_id | VARCHAR(255) | SIM | NULL | ID do alvo da acao |
| blocked_until | TIMESTAMP | SIM | NULL | Data/hora ate quando bloqueio e valido |
| is_automatic | BOOLEAN | NAO | true | Acao automatica ou manual |
| success | BOOLEAN | NAO | true | Acao executada com sucesso |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| executed_at | TIMESTAMP | NAO | NOW() | Data/hora da execucao |
| executed_by | UUID | SIM | NULL | Usuario que executou (se manual) |
| reverted_at | TIMESTAMP | SIM | NULL | Data/hora da reversao |
| reverted_by | UUID | SIM | NULL | Usuario que reverteu |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_anomaly_actions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_anomaly_actions_detection | detection_id | BTREE | Acoes por deteccao |
| idx_anomaly_actions_type | action_type | BTREE | Busca por tipo |
| idx_anomaly_actions_target | target_type, target_id | BTREE | Busca por alvo |
| idx_anomaly_actions_blocked | blocked_until | BTREE | Bloqueios ativos |
| idx_anomaly_actions_executed | executed_at | BTREE | Ordenacao por data |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_anomaly_actions | PRIMARY KEY | id | Chave primaria |
| fk_anomaly_actions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_anomaly_actions_detection | FOREIGN KEY | detection_id REFERENCES anomaly_detections(id) | Deteccao relacionada |
| fk_anomaly_actions_executed_by | FOREIGN KEY | executed_by REFERENCES users(id) | Quem executou |
| fk_anomaly_actions_reverted_by | FOREIGN KEY | reverted_by REFERENCES users(id) | Quem reverteu |
| chk_anomaly_actions_type | CHECK | action_type IN ('BLOQUEAR_SESSAO','BLOQUEAR_USUARIO','BLOQUEAR_IP','REQUERER_MFA','ALERTA','ESCALAR') | Tipo valido |

---

### 2.4 Tabela: anomaly_notifications

**Descricao:** Controla o envio e status de notificacoes de anomalias para destinatarios configurados.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| detection_id | UUID | NAO | - | FK para anomaly_detections |
| recipient_id | UUID | SIM | NULL | FK para users (se destinatario e usuario) |
| recipient_email | VARCHAR(255) | SIM | NULL | Email alternativo |
| recipient_phone | VARCHAR(20) | SIM | NULL | Telefone para SMS |
| channel | VARCHAR(20) | NAO | - | Canal (PUSH, EMAIL, SMS, WEBHOOK, SLACK) |
| subject | VARCHAR(500) | SIM | NULL | Assunto da notificacao |
| message | TEXT | NAO | - | Conteudo da mensagem |
| payload | JSONB | SIM | NULL | Payload completo enviado |
| status | VARCHAR(20) | NAO | 'PENDENTE' | Status (PENDENTE, ENVIADO, FALHOU, ENTREGUE) |
| sent_at | TIMESTAMP | SIM | NULL | Data/hora do envio |
| delivered_at | TIMESTAMP | SIM | NULL | Data/hora da entrega |
| read_at | TIMESTAMP | SIM | NULL | Data/hora da leitura |
| error_message | TEXT | SIM | NULL | Mensagem de erro se falhou |
| retry_count | INTEGER | NAO | 0 | Numero de tentativas |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_anomaly_notifications_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_anomaly_notifications_detection | detection_id | BTREE | Notificacoes por deteccao |
| idx_anomaly_notifications_recipient | recipient_id | BTREE | Notificacoes por destinatario |
| idx_anomaly_notifications_channel | channel | BTREE | Busca por canal |
| idx_anomaly_notifications_status | status, sent_at | BTREE | Notificacoes pendentes |
| idx_anomaly_notifications_read | read_at | BTREE | Notificacoes lidas |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_anomaly_notifications | PRIMARY KEY | id | Chave primaria |
| fk_anomaly_notifications_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_anomaly_notifications_detection | FOREIGN KEY | detection_id REFERENCES anomaly_detections(id) | Deteccao relacionada |
| fk_anomaly_notifications_recipient | FOREIGN KEY | recipient_id REFERENCES users(id) | Destinatario |
| chk_anomaly_notifications_channel | CHECK | channel IN ('PUSH','EMAIL','SMS','WEBHOOK','SLACK','TEAMS') | Canal valido |
| chk_anomaly_notifications_status | CHECK | status IN ('PENDENTE','ENVIADO','FALHOU','ENTREGUE') | Status valido |
| chk_anomaly_notifications_retry | CHECK | retry_count >= 0 | Tentativas nao negativas |

---

### 2.5 Tabela: anomaly_resolutions

**Descricao:** Armazena as resolucoes de anomalias com justificativas e acoes tomadas pelos administradores.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| detection_id | UUID | NAO | - | FK para anomaly_detections |
| resolution_type | VARCHAR(50) | NAO | - | Tipo (CONFIRMAR_INCIDENTE, FALSO_POSITIVO, etc) |
| justification | TEXT | NAO | - | Justificativa da resolucao |
| action_taken | VARCHAR(100) | SIM | NULL | Acao adicional tomada |
| attachments | JSONB | SIM | NULL | Anexos (evidencias, prints) |
| follow_up_required | BOOLEAN | NAO | false | Requer follow-up |
| follow_up_notes | TEXT | SIM | NULL | Notas para follow-up |
| escalated_to | UUID | SIM | NULL | Usuario para quem foi escalado |
| escalated_at | TIMESTAMP | SIM | NULL | Data/hora do escalonamento |
| resolved_by | UUID | NAO | - | Usuario que resolveu |
| resolved_at | TIMESTAMP | NAO | NOW() | Data/hora da resolucao |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_anomaly_resolutions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_anomaly_resolutions_detection | detection_id | BTREE | Resolucoes por deteccao |
| idx_anomaly_resolutions_type | resolution_type | BTREE | Busca por tipo |
| idx_anomaly_resolutions_resolved_by | resolved_by | BTREE | Resolucoes por usuario |
| idx_anomaly_resolutions_resolved_at | resolved_at | BTREE | Ordenacao por data |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_anomaly_resolutions | PRIMARY KEY | id | Chave primaria |
| fk_anomaly_resolutions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_anomaly_resolutions_detection | FOREIGN KEY | detection_id REFERENCES anomaly_detections(id) | Deteccao relacionada |
| fk_anomaly_resolutions_resolved_by | FOREIGN KEY | resolved_by REFERENCES users(id) | Quem resolveu |
| fk_anomaly_resolutions_escalated_to | FOREIGN KEY | escalated_to REFERENCES users(id) | Para quem escalou |
| uq_anomaly_resolutions_detection | UNIQUE | detection_id | Uma resolucao por deteccao |
| chk_anomaly_resolutions_type | CHECK | resolution_type IN ('CONFIRMAR_INCIDENTE','FALSO_POSITIVO','DESBLOQUEAR_USUARIO','MANTER_BLOQUEIO','ESCALAR','SOLICITAR_INFO') | Tipo valido |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | anomaly_rules | Tenant possui muitas regras de deteccao |
| tenants | 1:N | anomaly_detections | Tenant possui muitas deteccoes de anomalias |
| anomaly_rules | 1:N | anomaly_detections | Regra pode gerar multiplas deteccoes |
| anomaly_detections | 1:N | anomaly_actions | Deteccao pode ter multiplas acoes |
| anomaly_detections | 1:N | anomaly_notifications | Deteccao pode gerar multiplas notificacoes |
| anomaly_detections | 1:1 | anomaly_resolutions | Deteccao tem uma resolucao |
| users | 1:N | anomaly_detections | Usuario pode estar relacionado a multiplas anomalias |
| users | 1:N | anomaly_notifications | Usuario pode receber multiplas notificacoes |
| users | 1:N | anomaly_resolutions | Usuario pode resolver multiplas anomalias |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF053 - Deteccao de Anomalias
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: anomaly_rules
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS anomaly_rules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    rule_code VARCHAR(50) NOT NULL,
    rule_name VARCHAR(200) NOT NULL,
    description TEXT,
    threshold_value INTEGER NOT NULL DEFAULT 0,
    window_minutes INTEGER NOT NULL DEFAULT 5,
    severity_level VARCHAR(20) NOT NULL DEFAULT 'MEDIA',
    auto_action VARCHAR(50) NOT NULL DEFAULT 'ALERTA',
    notification_channels JSONB,
    recipients JSONB,
    exception_users JSONB,
    custom_config JSONB,
    is_active BOOLEAN NOT NULL DEFAULT true,
    is_system BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_anomaly_rules_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_anomaly_rules_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_rules_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_anomaly_rules_code
        UNIQUE (tenant_id, rule_code),

    -- Check Constraints
    CONSTRAINT chk_anomaly_rules_threshold
        CHECK (threshold_value >= 0),
    CONSTRAINT chk_anomaly_rules_window
        CHECK (window_minutes > 0),
    CONSTRAINT chk_anomaly_rules_severity
        CHECK (severity_level IN ('BAIXA','MEDIA','ALTA','CRITICA')),
    CONSTRAINT chk_anomaly_rules_action
        CHECK (auto_action IN ('ALERTA','ALERTA_USUARIO','BLOQUEAR_SESSAO','BLOQUEAR_USUARIO','BLOQUEAR_IP','REQUERER_MFA'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_anomaly_rules_tenant
    ON anomaly_rules(tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_rules_code
    ON anomaly_rules(rule_code);
CREATE INDEX IF NOT EXISTS idx_anomaly_rules_active
    ON anomaly_rules(is_active, tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_rules_created
    ON anomaly_rules(created_at);

-- Comentarios
COMMENT ON TABLE anomaly_rules IS 'Regras de deteccao de anomalias configuradas por tenant';
COMMENT ON COLUMN anomaly_rules.id IS 'Identificador unico';
COMMENT ON COLUMN anomaly_rules.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN anomaly_rules.rule_code IS 'Codigo da regra (BRUTE_FORCE, MASS_DOWNLOAD, etc)';
COMMENT ON COLUMN anomaly_rules.threshold_value IS 'Valor limite para disparar anomalia';
COMMENT ON COLUMN anomaly_rules.window_minutes IS 'Janela de tempo em minutos';
COMMENT ON COLUMN anomaly_rules.severity_level IS 'Nivel de severidade (BAIXA, MEDIA, ALTA, CRITICA)';
COMMENT ON COLUMN anomaly_rules.auto_action IS 'Acao automatica a ser executada';


-- ---------------------------------------------
-- Tabela: anomaly_detections
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS anomaly_detections (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    rule_id UUID NOT NULL,
    user_id UUID,
    severity VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ABERTA',
    event_type VARCHAR(50) NOT NULL,
    event_count INTEGER NOT NULL DEFAULT 1,
    event_data JSONB NOT NULL DEFAULT '{}',
    ip_address VARCHAR(45),
    user_agent TEXT,
    geolocation JSONB,
    session_id VARCHAR(255),
    risk_score DECIMAL(5,2),
    is_false_positive BOOLEAN NOT NULL DEFAULT false,
    detected_at TIMESTAMP NOT NULL DEFAULT NOW(),
    acknowledged_at TIMESTAMP,
    acknowledged_by UUID,
    resolved_at TIMESTAMP,
    resolved_by UUID,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_anomaly_detections_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_anomaly_detections_rule
        FOREIGN KEY (rule_id) REFERENCES anomaly_rules(id),
    CONSTRAINT fk_anomaly_detections_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_anomaly_detections_ack_by
        FOREIGN KEY (acknowledged_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_detections_res_by
        FOREIGN KEY (resolved_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_detections_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_anomaly_detections_severity
        CHECK (severity IN ('BAIXA','MEDIA','ALTA','CRITICA')),
    CONSTRAINT chk_anomaly_detections_status
        CHECK (status IN ('ABERTA','EM_ANALISE','RESOLVIDA','FALSO_POSITIVO')),
    CONSTRAINT chk_anomaly_detections_count
        CHECK (event_count > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_tenant
    ON anomaly_detections(tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_rule
    ON anomaly_detections(rule_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_user
    ON anomaly_detections(user_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_status
    ON anomaly_detections(status, tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_severity
    ON anomaly_detections(severity, detected_at);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_detected
    ON anomaly_detections(detected_at DESC);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_ip
    ON anomaly_detections(ip_address);
CREATE INDEX IF NOT EXISTS idx_anomaly_detections_event_data
    ON anomaly_detections USING GIN(event_data);

-- Comentarios
COMMENT ON TABLE anomaly_detections IS 'Anomalias detectadas pelo sistema';
COMMENT ON COLUMN anomaly_detections.event_data IS 'Dados detalhados do evento em formato JSON';
COMMENT ON COLUMN anomaly_detections.risk_score IS 'Score de risco calculado (0-100)';


-- ---------------------------------------------
-- Tabela: anomaly_actions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS anomaly_actions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    detection_id UUID NOT NULL,
    action_type VARCHAR(50) NOT NULL,
    action_taken TEXT NOT NULL,
    target_type VARCHAR(50),
    target_id VARCHAR(255),
    blocked_until TIMESTAMP,
    is_automatic BOOLEAN NOT NULL DEFAULT true,
    success BOOLEAN NOT NULL DEFAULT true,
    error_message TEXT,
    executed_at TIMESTAMP NOT NULL DEFAULT NOW(),
    executed_by UUID,
    reverted_at TIMESTAMP,
    reverted_by UUID,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_anomaly_actions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_anomaly_actions_detection
        FOREIGN KEY (detection_id) REFERENCES anomaly_detections(id),
    CONSTRAINT fk_anomaly_actions_executed_by
        FOREIGN KEY (executed_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_actions_reverted_by
        FOREIGN KEY (reverted_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_actions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_anomaly_actions_type
        CHECK (action_type IN ('BLOQUEAR_SESSAO','BLOQUEAR_USUARIO','BLOQUEAR_IP','REQUERER_MFA','ALERTA','ESCALAR'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_tenant
    ON anomaly_actions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_detection
    ON anomaly_actions(detection_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_type
    ON anomaly_actions(action_type);
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_target
    ON anomaly_actions(target_type, target_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_blocked
    ON anomaly_actions(blocked_until);
CREATE INDEX IF NOT EXISTS idx_anomaly_actions_executed
    ON anomaly_actions(executed_at);

-- Comentarios
COMMENT ON TABLE anomaly_actions IS 'Acoes automaticas executadas em resposta a anomalias';
COMMENT ON COLUMN anomaly_actions.blocked_until IS 'Data/hora ate quando bloqueio e valido';


-- ---------------------------------------------
-- Tabela: anomaly_notifications
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS anomaly_notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    detection_id UUID NOT NULL,
    recipient_id UUID,
    recipient_email VARCHAR(255),
    recipient_phone VARCHAR(20),
    channel VARCHAR(20) NOT NULL,
    subject VARCHAR(500),
    message TEXT NOT NULL,
    payload JSONB,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    sent_at TIMESTAMP,
    delivered_at TIMESTAMP,
    read_at TIMESTAMP,
    error_message TEXT,
    retry_count INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_anomaly_notifications_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_anomaly_notifications_detection
        FOREIGN KEY (detection_id) REFERENCES anomaly_detections(id),
    CONSTRAINT fk_anomaly_notifications_recipient
        FOREIGN KEY (recipient_id) REFERENCES users(id),
    CONSTRAINT fk_anomaly_notifications_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_anomaly_notifications_channel
        CHECK (channel IN ('PUSH','EMAIL','SMS','WEBHOOK','SLACK','TEAMS')),
    CONSTRAINT chk_anomaly_notifications_status
        CHECK (status IN ('PENDENTE','ENVIADO','FALHOU','ENTREGUE')),
    CONSTRAINT chk_anomaly_notifications_retry
        CHECK (retry_count >= 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_tenant
    ON anomaly_notifications(tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_detection
    ON anomaly_notifications(detection_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_recipient
    ON anomaly_notifications(recipient_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_channel
    ON anomaly_notifications(channel);
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_status
    ON anomaly_notifications(status, sent_at);
CREATE INDEX IF NOT EXISTS idx_anomaly_notifications_read
    ON anomaly_notifications(read_at);

-- Comentarios
COMMENT ON TABLE anomaly_notifications IS 'Notificacoes de anomalias enviadas aos destinatarios';
COMMENT ON COLUMN anomaly_notifications.channel IS 'Canal de notificacao (PUSH, EMAIL, SMS, etc)';


-- ---------------------------------------------
-- Tabela: anomaly_resolutions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS anomaly_resolutions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    detection_id UUID NOT NULL,
    resolution_type VARCHAR(50) NOT NULL,
    justification TEXT NOT NULL,
    action_taken VARCHAR(100),
    attachments JSONB,
    follow_up_required BOOLEAN NOT NULL DEFAULT false,
    follow_up_notes TEXT,
    escalated_to UUID,
    escalated_at TIMESTAMP,
    resolved_by UUID NOT NULL,
    resolved_at TIMESTAMP NOT NULL DEFAULT NOW(),
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_anomaly_resolutions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_anomaly_resolutions_detection
        FOREIGN KEY (detection_id) REFERENCES anomaly_detections(id),
    CONSTRAINT fk_anomaly_resolutions_resolved_by
        FOREIGN KEY (resolved_by) REFERENCES users(id),
    CONSTRAINT fk_anomaly_resolutions_escalated_to
        FOREIGN KEY (escalated_to) REFERENCES users(id),
    CONSTRAINT fk_anomaly_resolutions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_anomaly_resolutions_detection
        UNIQUE (detection_id),

    -- Check Constraints
    CONSTRAINT chk_anomaly_resolutions_type
        CHECK (resolution_type IN ('CONFIRMAR_INCIDENTE','FALSO_POSITIVO','DESBLOQUEAR_USUARIO','MANTER_BLOQUEIO','ESCALAR','SOLICITAR_INFO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_anomaly_resolutions_tenant
    ON anomaly_resolutions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_resolutions_detection
    ON anomaly_resolutions(detection_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_resolutions_type
    ON anomaly_resolutions(resolution_type);
CREATE INDEX IF NOT EXISTS idx_anomaly_resolutions_resolved_by
    ON anomaly_resolutions(resolved_by);
CREATE INDEX IF NOT EXISTS idx_anomaly_resolutions_resolved_at
    ON anomaly_resolutions(resolved_at);

-- Comentarios
COMMENT ON TABLE anomaly_resolutions IS 'Resolucoes de anomalias com justificativas';
COMMENT ON COLUMN anomaly_resolutions.justification IS 'Justificativa da resolucao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Dados iniciais: Regras de Deteccao Padrao
-- =============================================

-- Nota: Substituir 'tenant-uuid' e 'user-uuid' por valores reais durante a execucao

INSERT INTO anomaly_rules (
    tenant_id,
    rule_code,
    rule_name,
    description,
    threshold_value,
    window_minutes,
    severity_level,
    auto_action,
    is_system,
    created_by
) VALUES
-- Brute Force
(
    'tenant-uuid',
    'BRUTE_FORCE',
    'Multiplas Falhas de Login',
    'Detecta tentativas repetidas de login com falha que podem indicar ataque de forca bruta',
    5,
    5,
    'CRITICA',
    'BLOQUEAR_USUARIO',
    true,
    'user-uuid'
),

-- Mass Download
(
    'tenant-uuid',
    'MASS_DOWNLOAD',
    'Downloads em Massa',
    'Detecta downloads excessivos que podem indicar exfiltracao de dados',
    50,
    10,
    'ALTA',
    'ALERTA',
    true,
    'user-uuid'
),

-- Off Hours Access
(
    'tenant-uuid',
    'OFF_HOURS_ACCESS',
    'Acesso Fora do Horario',
    'Detecta acessos fora do horario comercial configurado',
    1,
    1,
    'MEDIA',
    'ALERTA',
    true,
    'user-uuid'
),

-- Unusual IP
(
    'tenant-uuid',
    'UNUSUAL_IP',
    'IP de Localizacao Incomum',
    'Detecta acessos de IPs de paises diferentes do usual',
    1,
    1,
    'ALTA',
    'REQUERER_MFA',
    true,
    'user-uuid'
),

-- Multiple Sessions
(
    'tenant-uuid',
    'MULTIPLE_SESSIONS',
    'Sessoes Simultaneas',
    'Detecta multiplas sessoes simultaneas do mesmo usuario',
    3,
    1,
    'MEDIA',
    'ALERTA_USUARIO',
    true,
    'user-uuid'
),

-- Privilege Escalation
(
    'tenant-uuid',
    'PRIVILEGE_ESCALATION',
    'Tentativa de Elevacao de Privilegio',
    'Detecta tentativas de acesso a recursos sem permissao',
    1,
    1,
    'CRITICA',
    'BLOQUEAR_SESSAO',
    true,
    'user-uuid'
),

-- Data Exfiltration
(
    'tenant-uuid',
    'DATA_EXFILTRATION',
    'Exportacao Massiva',
    'Detecta exportacao excessiva de dados em curto periodo',
    100,
    10,
    'CRITICA',
    'ALERTA',
    true,
    'user-uuid'
),

-- Cross Tenant
(
    'tenant-uuid',
    'CROSS_TENANT',
    'Acesso Entre Tenants',
    'Detecta tentativas de acesso a dados de outros tenants',
    1,
    1,
    'CRITICA',
    'BLOQUEAR_SESSAO',
    true,
    'user-uuid'
);
```

---

## 6. Observacoes

### Decisoes de Modelagem

1. **JSONB para Flexibilidade:**
   - `event_data`, `custom_config`, `payload`, `attachments` usam JSONB para permitir estruturas flexiveis e evolutivas
   - Indices GIN em campos JSONB para busca eficiente

2. **Soft Delete:**
   - Todas as tabelas possuem campo `ativo` para soft delete
   - Permite manter historico completo sem perda de dados

3. **Multi-tenancy Rigoroso:**
   - Todas as tabelas possuem `tenant_id` obrigatorio
   - Indices compostos incluem `tenant_id` para isolamento de dados

4. **Auditoria Completa:**
   - Campos `created_at`, `created_by`, `updated_at`, `updated_by` em todas as tabelas
   - Rastreabilidade total de todas as operacoes

5. **Severidade e Status:**
   - Valores predefinidos via CHECK constraints
   - Previne inconsistencias nos dados

### Consideracoes de Performance

1. **Indices Estrategicos:**
   - Indices compostos para queries multi-tenant frequentes
   - Indice GIN para busca em campos JSON
   - Indices em campos de data para ordenacao e filtragem temporal

2. **Particionamento Futuro:**
   - `anomaly_detections` pode ser particionada por `detected_at` (mensal/trimestral)
   - `anomaly_notifications` pode ser particionada por `sent_at`

3. **Arquivamento:**
   - Considerar politica de arquivamento de deteccoes antigas (> 2 anos)
   - Manter apenas anomalias criticas/nao resolvidas por tempo indeterminado

4. **Caching:**
   - `anomaly_rules` ativas devem ser cacheadas em memoria
   - Dashboard metrics podem usar materialized views

### Notas sobre Migracao de Dados

1. **Ordem de Criacao:**
   - Criar tabelas na ordem: `anomaly_rules` -> `anomaly_detections` -> demais tabelas

2. **Dados Iniciais:**
   - Regras do sistema devem ser criadas para cada tenant na criacao
   - Template de regras pode ser aplicado em novos tenants

3. **Retrocompatibilidade:**
   - Campos JSONB permitem adicionar novos atributos sem ALTER TABLE
   - Novos tipos de severidade/status requerem ALTER TABLE com CHECK constraint

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
