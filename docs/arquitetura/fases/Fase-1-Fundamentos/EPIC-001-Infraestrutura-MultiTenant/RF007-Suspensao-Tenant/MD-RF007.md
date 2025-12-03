# Modelo de Dados - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────────────┐       ┌─────────────────────────┐
│      tenants            │       │ tenant_suspension_log   │
├─────────────────────────┤       ├─────────────────────────┤
│ id (PK)                 │──┐    │ id (PK)                 │
│ cns                     │  │    │ tenant_id (FK)          │──┘
│ razao_social            │  │    │ action                  │
│ status                  │  │    │ reason                  │
│ suspended_at            │  │    │ notes                   │
│ suspension_reason       │  │    │ suspended_by (FK)       │
│ suspension_notes        │  │    │ created_at              │
│ ...                     │  │    └─────────────────────────┘
└─────────────────────────┘  │
                             │
                             │    ┌─────────────────────────┐
                             │    │        users            │
                             │    ├─────────────────────────┤
                             └───>│ id (PK)                 │
                                  │ tenant_id (FK)          │
                                  │ ...                     │
                                  └─────────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: tenants (Alteracao)

**Descricao:** Adiciona campos de suspensao na tabela existente de tenants para controlar o ciclo de vida

#### Campos Adicionados

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| suspended_at | TIMESTAMP | SIM | NULL | Data e hora da suspensao |
| suspension_reason | VARCHAR(50) | SIM | NULL | Motivo da suspensao (enum) |
| suspension_notes | TEXT | SIM | NULL | Observacoes adicionais sobre a suspensao |
| reactivated_at | TIMESTAMP | SIM | NULL | Data e hora da ultima reativacao |

#### Valores para suspension_reason

| Valor | Descricao |
|-------|-----------|
| INADIMPLENCIA | Pagamento em atraso |
| VIOLACAO_TERMOS | Uso indevido da plataforma |
| SOLICITACAO_CLIENTE | Pedido do proprio cartorio |
| INVESTIGACAO_SEGURANCA | Suspeita de acesso indevido |
| MANUTENCAO | Intervencao tecnica programada |
| OUTRO | Motivo nao listado (requer notes) |

#### Indices Adicionados

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_tenants_status_suspended | status, suspended_at | BTREE | Performance para queries de tenants suspensos |
| idx_tenants_suspended_at | suspended_at | BTREE | Performance para job de arquivamento |

#### Constraints Adicionadas

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| chk_tenants_suspension_reason | CHECK | (status != 'SUSPENDED' OR suspension_reason IS NOT NULL) | Motivo obrigatorio se suspenso |
| chk_tenants_suspension_notes | CHECK | (suspension_reason != 'OUTRO' OR suspension_notes IS NOT NULL) | Notes obrigatorio se motivo = OUTRO |

---

### 2.2 Tabela: tenant_suspension_log

**Descricao:** Historico completo de todas as acoes de suspensao e reativacao de tenants para auditoria

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| action | VARCHAR(20) | NAO | - | Acao realizada (SUSPEND, REACTIVATE, ARCHIVE) |
| reason | VARCHAR(50) | SIM | NULL | Motivo da acao |
| notes | TEXT | SIM | NULL | Observacoes adicionais |
| suspended_by | UUID | NAO | - | Usuario que executou a acao (Super Admin) |
| previous_status | VARCHAR(20) | NAO | - | Status anterior do tenant |
| new_status | VARCHAR(20) | NAO | - | Novo status do tenant |
| created_at | TIMESTAMP | NAO | NOW() | Data e hora da acao |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_suspension_log_tenant | tenant_id | BTREE | Performance em queries por tenant |
| idx_suspension_log_action | action | BTREE | Performance em queries por tipo de acao |
| idx_suspension_log_created | created_at | BTREE | Performance em ordenacao temporal |
| idx_suspension_log_suspended_by | suspended_by | BTREE | Performance em queries por admin |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_suspension_log | PRIMARY KEY | id | Chave primaria |
| fk_suspension_log_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Relacionamento com tenant |
| fk_suspension_log_user | FOREIGN KEY | suspended_by REFERENCES users(id) | Rastreabilidade de auditoria |
| chk_suspension_log_action | CHECK | action IN ('SUSPEND', 'REACTIVATE', 'ARCHIVE') | Acoes validas |
| chk_suspension_log_status | CHECK | previous_status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED') AND new_status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED') | Status validos |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | tenant_suspension_log | Tenant possui historico de suspensoes |
| users | 1:N | tenant_suspension_log | Super Admin realiza acoes de suspensao |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF007 - Suspensao de Tenant
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Alteracao: tenants
-- Adiciona campos de suspensao
-- ---------------------------------------------
ALTER TABLE tenants
    ADD COLUMN IF NOT EXISTS suspended_at TIMESTAMP,
    ADD COLUMN IF NOT EXISTS suspension_reason VARCHAR(50),
    ADD COLUMN IF NOT EXISTS suspension_notes TEXT,
    ADD COLUMN IF NOT EXISTS reactivated_at TIMESTAMP;

-- Indices
CREATE INDEX IF NOT EXISTS idx_tenants_status_suspended
    ON tenants(status, suspended_at)
    WHERE status = 'SUSPENDED';

CREATE INDEX IF NOT EXISTS idx_tenants_suspended_at
    ON tenants(suspended_at)
    WHERE suspended_at IS NOT NULL;

-- Constraints
ALTER TABLE tenants
    ADD CONSTRAINT chk_tenants_suspension_reason
        CHECK (status != 'SUSPENDED' OR suspension_reason IS NOT NULL);

ALTER TABLE tenants
    ADD CONSTRAINT chk_tenants_suspension_notes
        CHECK (suspension_reason != 'OUTRO' OR suspension_notes IS NOT NULL);

-- Comentarios
COMMENT ON COLUMN tenants.suspended_at IS 'Data e hora da suspensao do tenant';
COMMENT ON COLUMN tenants.suspension_reason IS 'Motivo da suspensao: INADIMPLENCIA, VIOLACAO_TERMOS, SOLICITACAO_CLIENTE, INVESTIGACAO_SEGURANCA, MANUTENCAO, OUTRO';
COMMENT ON COLUMN tenants.suspension_notes IS 'Observacoes adicionais sobre a suspensao (obrigatorio se reason = OUTRO)';
COMMENT ON COLUMN tenants.reactivated_at IS 'Data e hora da ultima reativacao';


-- ---------------------------------------------
-- Tabela: tenant_suspension_log
-- Historico de suspensoes e reativacoes
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS tenant_suspension_log (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    action VARCHAR(20) NOT NULL,
    reason VARCHAR(50),
    notes TEXT,
    suspended_by UUID NOT NULL,
    previous_status VARCHAR(20) NOT NULL,
    new_status VARCHAR(20) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Foreign Keys
    CONSTRAINT fk_suspension_log_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_suspension_log_user
        FOREIGN KEY (suspended_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_suspension_log_action
        CHECK (action IN ('SUSPEND', 'REACTIVATE', 'ARCHIVE')),
    CONSTRAINT chk_suspension_log_status
        CHECK (
            previous_status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED') AND
            new_status IN ('PENDING', 'ACTIVE', 'SUSPENDED', 'CANCELLED')
        )
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_suspension_log_tenant
    ON tenant_suspension_log(tenant_id);

CREATE INDEX IF NOT EXISTS idx_suspension_log_action
    ON tenant_suspension_log(action);

CREATE INDEX IF NOT EXISTS idx_suspension_log_created
    ON tenant_suspension_log(created_at);

CREATE INDEX IF NOT EXISTS idx_suspension_log_suspended_by
    ON tenant_suspension_log(suspended_by);

-- Comentarios
COMMENT ON TABLE tenant_suspension_log IS 'Historico de acoes de suspensao, reativacao e arquivamento de tenants';
COMMENT ON COLUMN tenant_suspension_log.id IS 'Identificador unico do registro de log';
COMMENT ON COLUMN tenant_suspension_log.tenant_id IS 'Tenant afetado pela acao';
COMMENT ON COLUMN tenant_suspension_log.action IS 'Acao realizada: SUSPEND, REACTIVATE, ARCHIVE';
COMMENT ON COLUMN tenant_suspension_log.reason IS 'Motivo da acao';
COMMENT ON COLUMN tenant_suspension_log.notes IS 'Observacoes adicionais sobre a acao';
COMMENT ON COLUMN tenant_suspension_log.suspended_by IS 'Usuario (Super Admin) que executou a acao';
COMMENT ON COLUMN tenant_suspension_log.previous_status IS 'Status do tenant antes da acao';
COMMENT ON COLUMN tenant_suspension_log.new_status IS 'Status do tenant apos a acao';
COMMENT ON COLUMN tenant_suspension_log.created_at IS 'Data e hora da acao';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais para RF007
-- O historico de suspensoes sera populado conforme acoes de Super Admin
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Campos na tabela tenants:** Optamos por adicionar campos de suspensao diretamente na tabela tenants para facilitar queries de verificacao de status durante middleware de autenticacao e autorizacao
- **Tabela de log separada:** A tabela tenant_suspension_log mantem historico completo de todas as transicoes, permitindo auditoria detalhada e analise de padroes de suspensao
- **Enum para motivos:** Os motivos de suspensao sao armazenados como VARCHAR mas limitados por constraint CHECK, permitindo facil extensao futura sem alterar schema

### Consideracoes de Performance

- **Indices parciais:** Indices foram criados com clausula WHERE para otimizar queries especificas (ex: apenas tenants suspensos)
- **Job de arquivamento:** O indice idx_tenants_suspended_at permite que o job diario identifique rapidamente tenants elegiveis para arquivamento
- **Middleware:** O indice idx_tenants_status_suspended permite verificacao rapida de status durante cada requisicao

### Integracao com RF Existentes

- **RF-001 (Isolamento):** Os campos de suspensao nao afetam o isolamento de dados, que continua baseado em tenant_id
- **RF-006 (Cadastro):** A transicao PENDING → ACTIVE → SUSPENDED → ACTIVE → CANCELLED e controlada pelos campos status e suspended_at

### Preservacao de Dados

- **90 dias:** O campo suspended_at e usado pelo job de arquivamento para calcular se o tenant deve ser movido para cold storage
- **Cold storage:** Apos 90 dias, dados sao movidos mas metadados essenciais permanecem na tabela tenants com status CANCELLED
- **Recuperacao:** Dados em cold storage podem ser recuperados sob demanda dentro de periodo de retencao legal

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
