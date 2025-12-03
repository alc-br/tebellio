# Modelo de Dados - RF004

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF004 - Configuracao de Numeracao]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌──────────────────────────┐
│    tenants      │       │ numeracao_config         │
├─────────────────┤       ├──────────────────────────┤
│ id (PK)         │──┐    │ id (PK)                  │
│ nome            │  │    │ tenant_id (FK)           │──┐
│ ...             │  └───>│ competencia_id (FK)      │  │
└─────────────────┘       │ tipo_numeracao           │  │
                          │ prefixo                  │  │
                          │ sufixo                   │  │
                          │ digitos                  │  │
                          │ separador                │  │
                          │ incluir_ano              │  │
                          │ formato_ano              │  │
                          │ proximo_numero           │  │
                          │ ultimo_ano               │  │
                          │ ativo                    │  │
                          │ ...                      │  │
                          └──────────────────────────┘  │
                                    │                   │
                          ┌─────────┴──────────────┐    │
                          │                        │    │
            ┌─────────────┴──────────┐  ┌──────────┴────────────┐
            │ numeracao_serie        │  │ numeracao_reserva     │
            ├────────────────────────┤  ├───────────────────────┤
            │ id (PK)                │  │ id (PK)               │
            │ tenant_id (FK)         │<─┤ tenant_id (FK)        │
            │ config_id (FK)         │  │ config_id (FK)        │
            │ serie_id (FK)          │  │ serie_id (FK)         │
            │ proximo_numero         │  │ numero_inicio         │
            │ prefixo_serie          │  │ numero_fim            │
            │ usar_config_comp       │  │ quantidade            │
            │ ativo                  │  │ motivo                │
            │ ...                    │  │ validade              │
            └────────────────────────┘  │ status                │
                                        │ numeros_usados        │
                                        │ ...                   │
                                        └───────────────────────┘
                                                  │
                                        ┌─────────┴─────────────┐
                                        │ numeracao_historico   │
                                        ├───────────────────────┤
                                        │ id (PK)               │
                                        │ tenant_id (FK)        │
                                        │ config_id (FK)        │
                                        │ serie_id (FK)         │
                                        │ numero_gerado         │
                                        │ numero_formatado      │
                                        │ tipo_evento           │
                                        │ ato_id (FK)           │
                                        │ reserva_id (FK)       │
                                        │ status                │
                                        │ ...                   │
                                        └───────────────────────┘
                                                  │
                                        ┌─────────┴─────────────┐
                                        │ numeracao_correcao    │
                                        ├───────────────────────┤
                                        │ id (PK)               │
                                        │ tenant_id (FK)        │
                                        │ config_id (FK)        │
                                        │ tipo_correcao         │
                                        │ valor_anterior        │
                                        │ valor_novo            │
                                        │ justificativa         │
                                        │ documento             │
                                        │ senha_confirmacao     │
                                        │ aprovado_por          │
                                        │ nivel_risco           │
                                        │ ...                   │
                                        └───────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: numeracao_config

**Descricao:** Armazena as configuracoes de numeracao por competencia, definindo o tipo de numeracao, formato, prefixo, sufixo e controle de sequencia.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| competencia_id | UUID | NAO | - | FK para competencias |
| tipo_numeracao | VARCHAR(50) | NAO | 'SEQUENCIAL_SIMPLES' | Tipo: SEQUENCIAL_SIMPLES, SEQUENCIAL_ANO, POR_LIVRO, POR_TIPO_ATO, MANUAL |
| prefixo | VARCHAR(50) | SIM | NULL | Texto antes do numero |
| sufixo | VARCHAR(50) | SIM | NULL | Texto apos o numero |
| digitos | INTEGER | NAO | 5 | Quantidade minima de digitos (1-10) |
| separador | VARCHAR(5) | SIM | NULL | Separador: /, -, . ou NULL |
| incluir_ano | BOOLEAN | NAO | false | Incluir ano no formato |
| formato_ano | VARCHAR(10) | SIM | NULL | YYYY ou YY |
| proximo_numero | INTEGER | NAO | 1 | Proximo numero a ser gerado |
| ultimo_ano | INTEGER | SIM | NULL | Ultimo ano utilizado (para SEQUENCIAL_ANO) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_numconfig_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_numconfig_competencia | competencia_id | BTREE | Busca por competencia |
| idx_numconfig_ativo | ativo | BTREE | Filtro de configuracoes ativas |
| idx_numconfig_created | created_at | BTREE | Performance em ordenacao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_numeracao_config | PRIMARY KEY | id | Chave primaria |
| fk_numconfig_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_numconfig_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) | Relacionamento com competencia |
| fk_numconfig_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_numconfig_competencia | UNIQUE | (tenant_id, competencia_id) | Uma config por competencia/tenant |
| chk_numconfig_digitos | CHECK | digitos >= 1 AND digitos <= 10 | Validacao de digitos |
| chk_numconfig_proximo | CHECK | proximo_numero > 0 | Numero sempre positivo |
| chk_numconfig_tipo | CHECK | tipo_numeracao IN ('SEQUENCIAL_SIMPLES', 'SEQUENCIAL_ANO', 'POR_LIVRO', 'POR_TIPO_ATO', 'MANUAL') | Tipos validos |

---

### 2.2 Tabela: numeracao_serie

**Descricao:** Configuracao especifica de numeracao por serie (livro), utilizada quando o tipo de numeracao e POR_LIVRO.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| config_id | UUID | NAO | - | FK para numeracao_config |
| serie_id | UUID | NAO | - | FK para series (livros) |
| proximo_numero | INTEGER | NAO | 1 | Proximo numero desta serie |
| prefixo_serie | VARCHAR(50) | SIM | NULL | Prefixo especifico da serie |
| usar_config_competencia | BOOLEAN | NAO | true | Herdar configuracao da competencia |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_numserie_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_numserie_config | config_id | BTREE | Busca por configuracao |
| idx_numserie_serie | serie_id | BTREE | Busca por serie |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_numeracao_serie | PRIMARY KEY | id | Chave primaria |
| fk_numserie_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_numserie_config | FOREIGN KEY | config_id REFERENCES numeracao_config(id) | Relacionamento com config |
| fk_numserie_serie | FOREIGN KEY | serie_id REFERENCES series(id) | Relacionamento com serie |
| uq_numserie_serie | UNIQUE | (tenant_id, serie_id) | Uma config por serie/tenant |
| chk_numserie_proximo | CHECK | proximo_numero > 0 | Numero sempre positivo |

---

### 2.3 Tabela: numeracao_reserva

**Descricao:** Controle de faixas de numeros reservadas para uso especial (ex: trabalho offline).

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| config_id | UUID | NAO | - | FK para numeracao_config |
| serie_id | UUID | SIM | NULL | FK para series (se POR_LIVRO) |
| numero_inicio | INTEGER | NAO | - | Primeiro numero da faixa |
| numero_fim | INTEGER | NAO | - | Ultimo numero da faixa |
| quantidade | INTEGER | NAO | - | Quantidade de numeros reservados |
| motivo | TEXT | NAO | - | Justificativa da reserva |
| validade | DATE | NAO | - | Data limite para uso |
| status | VARCHAR(20) | NAO | 'ATIVA' | ATIVA, UTILIZADA, EXPIRADA, CANCELADA |
| numeros_usados | INTEGER | NAO | 0 | Quantidade de numeros ja utilizados |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_numreserva_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_numreserva_config | config_id | BTREE | Busca por configuracao |
| idx_numreserva_status | status | BTREE | Filtro por status |
| idx_numreserva_validade | validade | BTREE | Controle de expiracao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_numeracao_reserva | PRIMARY KEY | id | Chave primaria |
| fk_numreserva_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_numreserva_config | FOREIGN KEY | config_id REFERENCES numeracao_config(id) | Relacionamento com config |
| fk_numreserva_serie | FOREIGN KEY | serie_id REFERENCES series(id) | Relacionamento com serie |
| chk_numreserva_faixa | CHECK | numero_fim > numero_inicio | Faixa valida |
| chk_numreserva_qtd | CHECK | quantidade > 0 AND quantidade <= 100 | Quantidade valida |
| chk_numreserva_status | CHECK | status IN ('ATIVA', 'UTILIZADA', 'EXPIRADA', 'CANCELADA') | Status validos |
| chk_numreserva_usados | CHECK | numeros_usados >= 0 AND numeros_usados <= quantidade | Quantidade usada valida |

---

### 2.4 Tabela: numeracao_historico

**Descricao:** Registro de todos os numeros gerados, reservados ou corrigidos no sistema para auditoria completa.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| config_id | UUID | NAO | - | FK para numeracao_config |
| serie_id | UUID | SIM | NULL | FK para series (se aplicavel) |
| numero_gerado | INTEGER | NAO | - | Numero sequencial gerado |
| numero_formatado | VARCHAR(200) | NAO | - | Numero completo formatado |
| tipo_evento | VARCHAR(30) | NAO | - | GERACAO_AUTO, GERACAO_MANUAL, RESERVA, CORRECAO |
| ato_id | UUID | SIM | NULL | FK para atos (se vinculado) |
| reserva_id | UUID | SIM | NULL | FK para numeracao_reserva |
| status | VARCHAR(20) | NAO | 'USADO' | USADO, RESERVADO, ANULADO, PULADO |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_numhist_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_numhist_config | config_id | BTREE | Busca por configuracao |
| idx_numhist_numero | numero_gerado | BTREE | Busca por numero |
| idx_numhist_formatado | numero_formatado | BTREE | Busca por numero formatado |
| idx_numhist_tipo | tipo_evento | BTREE | Filtro por tipo de evento |
| idx_numhist_status | status | BTREE | Filtro por status |
| idx_numhist_created | created_at | BTREE | Ordenacao temporal |
| idx_numhist_ato | ato_id | BTREE | Busca por ato |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_numeracao_historico | PRIMARY KEY | id | Chave primaria |
| fk_numhist_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_numhist_config | FOREIGN KEY | config_id REFERENCES numeracao_config(id) | Relacionamento com config |
| fk_numhist_serie | FOREIGN KEY | serie_id REFERENCES series(id) | Relacionamento com serie |
| fk_numhist_reserva | FOREIGN KEY | reserva_id REFERENCES numeracao_reserva(id) | Relacionamento com reserva |
| uq_numhist_numero | UNIQUE | (tenant_id, config_id, serie_id, numero_gerado) | Numero unico por contexto |
| chk_numhist_tipo | CHECK | tipo_evento IN ('GERACAO_AUTO', 'GERACAO_MANUAL', 'RESERVA', 'CORRECAO') | Tipos validos |
| chk_numhist_status | CHECK | status IN ('USADO', 'RESERVADO', 'ANULADO', 'PULADO') | Status validos |

---

### 2.5 Tabela: numeracao_correcao

**Descricao:** Registro de todas as correcoes manuais realizadas na numeracao, com auditoria completa e nivel de risco.

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| config_id | UUID | NAO | - | FK para numeracao_config |
| tipo_correcao | VARCHAR(50) | NAO | - | AVANCAR_CONTADOR, RETROCEDER_CONTADOR, PREENCHER_LACUNA, CORRIGIR_DUPLICIDADE |
| valor_anterior | INTEGER | NAO | - | Valor antes da correcao |
| valor_novo | INTEGER | NAO | - | Valor apos a correcao |
| justificativa | TEXT | NAO | - | Justificativa detalhada |
| documento | VARCHAR(500) | SIM | NULL | Path do documento comprobatorio |
| senha_confirmacao | VARCHAR(255) | NAO | - | Hash da senha de confirmacao |
| aprovado_por | UUID | SIM | NULL | Super Admin que aprovou (se aplicavel) |
| nivel_risco | VARCHAR(20) | NAO | - | BAIXO, MEDIO, ALTO |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_numcorr_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_numcorr_config | config_id | BTREE | Busca por configuracao |
| idx_numcorr_tipo | tipo_correcao | BTREE | Filtro por tipo |
| idx_numcorr_risco | nivel_risco | BTREE | Filtro por nivel de risco |
| idx_numcorr_created | created_at | BTREE | Ordenacao temporal |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_numeracao_correcao | PRIMARY KEY | id | Chave primaria |
| fk_numcorr_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_numcorr_config | FOREIGN KEY | config_id REFERENCES numeracao_config(id) | Relacionamento com config |
| fk_numcorr_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Usuario que executou |
| fk_numcorr_aprovado_por | FOREIGN KEY | aprovado_por REFERENCES users(id) | Usuario que aprovou |
| chk_numcorr_tipo | CHECK | tipo_correcao IN ('AVANCAR_CONTADOR', 'RETROCEDER_CONTADOR', 'PREENCHER_LACUNA', 'CORRIGIR_DUPLICIDADE') | Tipos validos |
| chk_numcorr_risco | CHECK | nivel_risco IN ('BAIXO', 'MEDIO', 'ALTO') | Niveis validos |
| chk_numcorr_valores | CHECK | valor_anterior <> valor_novo | Valores diferentes |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | numeracao_config | Tenant possui multiplas configuracoes |
| competencias | 1:1 | numeracao_config | Competencia possui uma configuracao |
| numeracao_config | 1:N | numeracao_serie | Configuracao possui multiplas series |
| numeracao_config | 1:N | numeracao_reserva | Configuracao possui multiplas reservas |
| numeracao_config | 1:N | numeracao_historico | Configuracao possui historico de numeros |
| numeracao_config | 1:N | numeracao_correcao | Configuracao possui correcoes |
| series | 1:1 | numeracao_serie | Serie possui uma configuracao de numeracao |
| numeracao_reserva | 1:N | numeracao_historico | Reserva pode ter multiplos numeros no historico |
| users | 1:N | numeracao_config | Usuario cria/atualiza configuracoes |
| users | 1:N | numeracao_reserva | Usuario cria reservas |
| users | 1:N | numeracao_correcao | Usuario executa/aprova correcoes |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF004 - Configuracao de Numeracao
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: numeracao_config
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS numeracao_config (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    competencia_id UUID NOT NULL,
    tipo_numeracao VARCHAR(50) NOT NULL DEFAULT 'SEQUENCIAL_SIMPLES',
    prefixo VARCHAR(50),
    sufixo VARCHAR(50),
    digitos INTEGER NOT NULL DEFAULT 5,
    separador VARCHAR(5),
    incluir_ano BOOLEAN NOT NULL DEFAULT false,
    formato_ano VARCHAR(10),
    proximo_numero INTEGER NOT NULL DEFAULT 1,
    ultimo_ano INTEGER,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_numconfig_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_numconfig_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id),
    CONSTRAINT fk_numconfig_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_numconfig_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_numconfig_competencia
        UNIQUE (tenant_id, competencia_id),

    -- Check Constraints
    CONSTRAINT chk_numconfig_digitos
        CHECK (digitos >= 1 AND digitos <= 10),
    CONSTRAINT chk_numconfig_proximo
        CHECK (proximo_numero > 0),
    CONSTRAINT chk_numconfig_tipo
        CHECK (tipo_numeracao IN ('SEQUENCIAL_SIMPLES', 'SEQUENCIAL_ANO', 'POR_LIVRO', 'POR_TIPO_ATO', 'MANUAL'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_numconfig_tenant
    ON numeracao_config(tenant_id);
CREATE INDEX IF NOT EXISTS idx_numconfig_competencia
    ON numeracao_config(competencia_id);
CREATE INDEX IF NOT EXISTS idx_numconfig_ativo
    ON numeracao_config(ativo) WHERE ativo = true;
CREATE INDEX IF NOT EXISTS idx_numconfig_created
    ON numeracao_config(created_at);

-- Comentarios
COMMENT ON TABLE numeracao_config IS 'Configuracoes de numeracao por competencia';
COMMENT ON COLUMN numeracao_config.id IS 'Identificador unico';
COMMENT ON COLUMN numeracao_config.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN numeracao_config.competencia_id IS 'Competencia associada';
COMMENT ON COLUMN numeracao_config.tipo_numeracao IS 'Tipo de numeracao: SEQUENCIAL_SIMPLES, SEQUENCIAL_ANO, POR_LIVRO, POR_TIPO_ATO, MANUAL';
COMMENT ON COLUMN numeracao_config.proximo_numero IS 'Proximo numero a ser gerado';


-- ---------------------------------------------
-- Tabela: numeracao_serie
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS numeracao_serie (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    config_id UUID NOT NULL,
    serie_id UUID NOT NULL,
    proximo_numero INTEGER NOT NULL DEFAULT 1,
    prefixo_serie VARCHAR(50),
    usar_config_competencia BOOLEAN NOT NULL DEFAULT true,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_numserie_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_numserie_config
        FOREIGN KEY (config_id) REFERENCES numeracao_config(id),
    CONSTRAINT fk_numserie_serie
        FOREIGN KEY (serie_id) REFERENCES series(id),
    CONSTRAINT fk_numserie_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_numserie_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_numserie_serie
        UNIQUE (tenant_id, serie_id),

    -- Check Constraints
    CONSTRAINT chk_numserie_proximo
        CHECK (proximo_numero > 0)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_numserie_tenant
    ON numeracao_serie(tenant_id);
CREATE INDEX IF NOT EXISTS idx_numserie_config
    ON numeracao_serie(config_id);
CREATE INDEX IF NOT EXISTS idx_numserie_serie
    ON numeracao_serie(serie_id);

-- Comentarios
COMMENT ON TABLE numeracao_serie IS 'Configuracao especifica de numeracao por serie (livro)';
COMMENT ON COLUMN numeracao_serie.usar_config_competencia IS 'Se true, herda configuracao da competencia';


-- ---------------------------------------------
-- Tabela: numeracao_reserva
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS numeracao_reserva (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    config_id UUID NOT NULL,
    serie_id UUID,
    numero_inicio INTEGER NOT NULL,
    numero_fim INTEGER NOT NULL,
    quantidade INTEGER NOT NULL,
    motivo TEXT NOT NULL,
    validade DATE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ATIVA',
    numeros_usados INTEGER NOT NULL DEFAULT 0,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_numreserva_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_numreserva_config
        FOREIGN KEY (config_id) REFERENCES numeracao_config(id),
    CONSTRAINT fk_numreserva_serie
        FOREIGN KEY (serie_id) REFERENCES series(id),
    CONSTRAINT fk_numreserva_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_numreserva_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_numreserva_faixa
        CHECK (numero_fim > numero_inicio),
    CONSTRAINT chk_numreserva_qtd
        CHECK (quantidade > 0 AND quantidade <= 100),
    CONSTRAINT chk_numreserva_status
        CHECK (status IN ('ATIVA', 'UTILIZADA', 'EXPIRADA', 'CANCELADA')),
    CONSTRAINT chk_numreserva_usados
        CHECK (numeros_usados >= 0 AND numeros_usados <= quantidade)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_numreserva_tenant
    ON numeracao_reserva(tenant_id);
CREATE INDEX IF NOT EXISTS idx_numreserva_config
    ON numeracao_reserva(config_id);
CREATE INDEX IF NOT EXISTS idx_numreserva_status
    ON numeracao_reserva(status);
CREATE INDEX IF NOT EXISTS idx_numreserva_validade
    ON numeracao_reserva(validade);

-- Comentarios
COMMENT ON TABLE numeracao_reserva IS 'Controle de faixas de numeros reservadas';
COMMENT ON COLUMN numeracao_reserva.status IS 'Status da reserva: ATIVA, UTILIZADA, EXPIRADA, CANCELADA';
COMMENT ON COLUMN numeracao_reserva.validade IS 'Data limite para uso da reserva';


-- ---------------------------------------------
-- Tabela: numeracao_historico
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS numeracao_historico (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    config_id UUID NOT NULL,
    serie_id UUID,
    numero_gerado INTEGER NOT NULL,
    numero_formatado VARCHAR(200) NOT NULL,
    tipo_evento VARCHAR(30) NOT NULL,
    ato_id UUID,
    reserva_id UUID,
    status VARCHAR(20) NOT NULL DEFAULT 'USADO',
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_numhist_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_numhist_config
        FOREIGN KEY (config_id) REFERENCES numeracao_config(id),
    CONSTRAINT fk_numhist_serie
        FOREIGN KEY (serie_id) REFERENCES series(id),
    CONSTRAINT fk_numhist_reserva
        FOREIGN KEY (reserva_id) REFERENCES numeracao_reserva(id),
    CONSTRAINT fk_numhist_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_numhist_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_numhist_numero
        UNIQUE (tenant_id, config_id, COALESCE(serie_id, '00000000-0000-0000-0000-000000000000'::UUID), numero_gerado),

    -- Check Constraints
    CONSTRAINT chk_numhist_tipo
        CHECK (tipo_evento IN ('GERACAO_AUTO', 'GERACAO_MANUAL', 'RESERVA', 'CORRECAO')),
    CONSTRAINT chk_numhist_status
        CHECK (status IN ('USADO', 'RESERVADO', 'ANULADO', 'PULADO'))
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_numhist_tenant
    ON numeracao_historico(tenant_id);
CREATE INDEX IF NOT EXISTS idx_numhist_config
    ON numeracao_historico(config_id);
CREATE INDEX IF NOT EXISTS idx_numhist_numero
    ON numeracao_historico(numero_gerado);
CREATE INDEX IF NOT EXISTS idx_numhist_formatado
    ON numeracao_historico(numero_formatado);
CREATE INDEX IF NOT EXISTS idx_numhist_tipo
    ON numeracao_historico(tipo_evento);
CREATE INDEX IF NOT EXISTS idx_numhist_status
    ON numeracao_historico(status);
CREATE INDEX IF NOT EXISTS idx_numhist_created
    ON numeracao_historico(created_at);
CREATE INDEX IF NOT EXISTS idx_numhist_ato
    ON numeracao_historico(ato_id) WHERE ato_id IS NOT NULL;

-- Comentarios
COMMENT ON TABLE numeracao_historico IS 'Historico completo de numeros gerados para auditoria';
COMMENT ON COLUMN numeracao_historico.tipo_evento IS 'Tipo: GERACAO_AUTO, GERACAO_MANUAL, RESERVA, CORRECAO';
COMMENT ON COLUMN numeracao_historico.status IS 'Status: USADO, RESERVADO, ANULADO, PULADO';


-- ---------------------------------------------
-- Tabela: numeracao_correcao
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS numeracao_correcao (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    config_id UUID NOT NULL,
    tipo_correcao VARCHAR(50) NOT NULL,
    valor_anterior INTEGER NOT NULL,
    valor_novo INTEGER NOT NULL,
    justificativa TEXT NOT NULL,
    documento VARCHAR(500),
    senha_confirmacao VARCHAR(255) NOT NULL,
    aprovado_por UUID,
    nivel_risco VARCHAR(20) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_numcorr_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_numcorr_config
        FOREIGN KEY (config_id) REFERENCES numeracao_config(id),
    CONSTRAINT fk_numcorr_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_numcorr_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),
    CONSTRAINT fk_numcorr_aprovado_por
        FOREIGN KEY (aprovado_por) REFERENCES users(id),

    -- Check Constraints
    CONSTRAINT chk_numcorr_tipo
        CHECK (tipo_correcao IN ('AVANCAR_CONTADOR', 'RETROCEDER_CONTADOR', 'PREENCHER_LACUNA', 'CORRIGIR_DUPLICIDADE')),
    CONSTRAINT chk_numcorr_risco
        CHECK (nivel_risco IN ('BAIXO', 'MEDIO', 'ALTO')),
    CONSTRAINT chk_numcorr_valores
        CHECK (valor_anterior <> valor_novo)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_numcorr_tenant
    ON numeracao_correcao(tenant_id);
CREATE INDEX IF NOT EXISTS idx_numcorr_config
    ON numeracao_correcao(config_id);
CREATE INDEX IF NOT EXISTS idx_numcorr_tipo
    ON numeracao_correcao(tipo_correcao);
CREATE INDEX IF NOT EXISTS idx_numcorr_risco
    ON numeracao_correcao(nivel_risco);
CREATE INDEX IF NOT EXISTS idx_numcorr_created
    ON numeracao_correcao(created_at);

-- Comentarios
COMMENT ON TABLE numeracao_correcao IS 'Registro de correcoes manuais na numeracao com auditoria completa';
COMMENT ON COLUMN numeracao_correcao.tipo_correcao IS 'Tipo: AVANCAR_CONTADOR, RETROCEDER_CONTADOR, PREENCHER_LACUNA, CORRIGIR_DUPLICIDADE';
COMMENT ON COLUMN numeracao_correcao.nivel_risco IS 'Nivel de risco da correcao: BAIXO, MEDIO, ALTO';
COMMENT ON COLUMN numeracao_correcao.aprovado_por IS 'Super Admin que aprovou (para correcoes de ALTO risco)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- Nao ha dados iniciais obrigatorios para este modulo.
-- As configuracoes de numeracao sao criadas pelo administrador
-- conforme necessidade de cada competencia do cartorio.
```

---

## 6. Observacoes

- **Controle de Concorrencia:** A geracao de numeros deve utilizar locks (SELECT FOR UPDATE) ou mecanismos de lock distribuido (Redis) para evitar numeros duplicados em ambientes multi-instancia.

- **Performance:** Os indices em `tenant_id`, `config_id` e `created_at` sao essenciais para queries de consulta e relatorios. A tabela `numeracao_historico` pode crescer significativamente e deve ser monitorada para particionamento futuro.

- **Auditoria:** Todas as tabelas possuem campos de auditoria completos (`created_by`, `created_at`, `updated_by`, `updated_at`). Correcoes geram logs de nivel CRITICO.

- **Multi-tenancy:** Todas as constraints UNIQUE incluem `tenant_id` para garantir isolamento completo entre tenants.

- **Validacao de Ano:** Para tipo `SEQUENCIAL_ANO`, o campo `ultimo_ano` controla a reinicializacao do contador na virada do ano.

- **Reservas:** Numeros reservados incrementam o contador da configuracao, mesmo que nao sejam usados. Reservas expiradas deixam lacunas na sequencia.

- **Tipos de Numeracao:**
  - `SEQUENCIAL_SIMPLES`: Contador continuo sem reinicio
  - `SEQUENCIAL_ANO`: Reinicia todo ano (ex: 2025/0001)
  - `POR_LIVRO`: Contador independente por serie
  - `POR_TIPO_ATO`: Contador por tipo de ato (futuro)
  - `MANUAL`: Usuario informa o numero

- **Historico:** A constraint `uq_numhist_numero` usa `COALESCE` para serie_id para permitir NULL mas garantir unicidade.

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
