# Modelo de Dados - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF003 - Controle de Acesso Granular (RBAC)]
**Banco de Dados:** PostgreSQL

---

## 1. Diagrama de Entidades

```
┌─────────────────┐       ┌─────────────────┐
│    tenants      │       │     roles       │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │
│ nome            │  │    │ tenant_id (FK)  │──┐
│ ...             │  └───>│ nome            │  │
└─────────────────┘       │ descricao       │  │
                          │ is_system       │  │
                          └─────────────────┘  │
                                    │          │
                   ┌────────────────┴───────┐  │
                   │                        │  │
         ┌─────────┴──────────┐   ┌─────────┴──────────┐
         │   permissions      │   │   user_roles       │
         ├────────────────────┤   ├────────────────────┤
         │ id (PK)            │   │ id (PK)            │
         │ tenant_id (FK)     │<──│ tenant_id (FK)     │
         │ recurso            │   │ user_id (FK)       │
         │ acao               │   │ role_id (FK)       │
         │ codigo             │   │ competencia_id (FK)│
         └────────────────────┘   └────────────────────┘
                   │
                   │
         ┌─────────┴──────────┐
         │  role_permissions  │
         ├────────────────────┤
         │ id (PK)            │
         │ tenant_id (FK)     │
         │ role_id (FK)       │
         │ permission_id (FK) │
         └────────────────────┘
```

---

## 2. Entidades

### 2.1 Tabela: roles

**Descricao:** Armazena perfis de acesso do sistema RBAC, incluindo perfis padrao do sistema e personalizados por tenant

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants (multi-tenancy) |
| nome | VARCHAR(50) | NAO | - | Nome do perfil (ex: Escrevente, Atendente) |
| descricao | TEXT | SIM | NULL | Descricao detalhada do perfil |
| is_system | BOOLEAN | NAO | false | Indica se e perfil padrao do sistema (nao editavel) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_roles_tenant | tenant_id | BTREE | Performance em queries multi-tenant |
| idx_roles_nome | nome | BTREE | Busca por nome de perfil |
| idx_roles_created | created_at | BTREE | Performance em ordenacao |
| idx_roles_ativo | ativo | BTREE | Filtro de perfis ativos |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_roles | PRIMARY KEY | id | Chave primaria |
| fk_roles_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_roles_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_roles_nome | UNIQUE | (tenant_id, nome) | Nome unico por tenant |
| chk_roles_nome | CHECK | LENGTH(nome) >= 3 | Nome minimo 3 caracteres |

---

### 2.2 Tabela: permissions

**Descricao:** Catalogo de permissoes do sistema, define recursos e acoes disponiveis para serem atribuidas aos perfis

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| recurso | VARCHAR(50) | NAO | - | Nome do recurso (ex: livros, atos, documentos) |
| acao | VARCHAR(50) | NAO | - | Acao permitida (ex: visualizar, criar, editar, excluir) |
| codigo | VARCHAR(100) | NAO | - | Codigo da permissao (ex: livros.visualizar) |
| descricao | TEXT | SIM | NULL | Descricao da permissao |
| modulo | VARCHAR(50) | NAO | - | Agrupamento por modulo do sistema |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_permissions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_permissions_codigo | codigo | BTREE | Busca rapida por codigo |
| idx_permissions_recurso | recurso | BTREE | Filtro por recurso |
| idx_permissions_modulo | modulo | BTREE | Agrupamento por modulo |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_permissions | PRIMARY KEY | id | Chave primaria |
| fk_permissions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_permissions_created_by | FOREIGN KEY | created_by REFERENCES users(id) | Auditoria |
| uq_permissions_codigo | UNIQUE | (tenant_id, codigo) | Codigo unico por tenant |

---

### 2.3 Tabela: role_permissions

**Descricao:** Tabela associativa que vincula perfis as permissoes, define quais permissoes cada perfil possui

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| role_id | UUID | NAO | - | FK para roles |
| permission_id | UUID | NAO | - | FK para permissions |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_role_permissions_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_role_permissions_role | role_id | BTREE | Performance em joins com roles |
| idx_role_permissions_permission | permission_id | BTREE | Performance em joins com permissions |
| idx_role_permissions_composite | (role_id, permission_id) | BTREE | Verificacao rapida de permissao |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_role_permissions | PRIMARY KEY | id | Chave primaria |
| fk_role_permissions_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_role_permissions_role | FOREIGN KEY | role_id REFERENCES roles(id) ON DELETE CASCADE | Relacionamento com perfil |
| fk_role_permissions_permission | FOREIGN KEY | permission_id REFERENCES permissions(id) ON DELETE CASCADE | Relacionamento com permissao |
| uq_role_permissions | UNIQUE | (tenant_id, role_id, permission_id) | Evita duplicacao de permissao no perfil |

---

### 2.4 Tabela: user_roles

**Descricao:** Vincula usuarios aos perfis por competencia, permitindo que um usuario tenha perfis diferentes em competencias diferentes

#### Campos

| Campo | Tipo | Nulo | Default | Descricao |
|-------|------|------|---------|-----------|
| id | UUID | NAO | gen_random_uuid() | Chave primaria |
| tenant_id | UUID | NAO | - | FK para tenants |
| user_id | UUID | NAO | - | FK para users |
| role_id | UUID | NAO | - | FK para roles |
| competencia_id | UUID | SIM | NULL | FK para competencias (NULL = global) |
| ativo | BOOLEAN | NAO | true | Status ativo/inativo |
| created_at | TIMESTAMP | NAO | NOW() | Data de criacao |
| created_by | UUID | NAO | - | Usuario que criou |
| updated_at | TIMESTAMP | SIM | NULL | Data de atualizacao |
| updated_by | UUID | SIM | NULL | Usuario que atualizou |

#### Indices

| Nome | Colunas | Tipo | Descricao |
|------|---------|------|-----------|
| idx_user_roles_tenant | tenant_id | BTREE | Performance multi-tenant |
| idx_user_roles_user | user_id | BTREE | Busca de perfis do usuario |
| idx_user_roles_role | role_id | BTREE | Performance em joins |
| idx_user_roles_competencia | competencia_id | BTREE | Filtro por competencia |
| idx_user_roles_composite | (user_id, competencia_id) | BTREE | Verificacao rapida de perfil por competencia |

#### Constraints

| Nome | Tipo | Definicao | Descricao |
|------|------|-----------|-----------|
| pk_user_roles | PRIMARY KEY | id | Chave primaria |
| fk_user_roles_tenant | FOREIGN KEY | tenant_id REFERENCES tenants(id) | Multi-tenancy |
| fk_user_roles_user | FOREIGN KEY | user_id REFERENCES users(id) ON DELETE CASCADE | Relacionamento com usuario |
| fk_user_roles_role | FOREIGN KEY | role_id REFERENCES roles(id) ON DELETE CASCADE | Relacionamento com perfil |
| fk_user_roles_competencia | FOREIGN KEY | competencia_id REFERENCES competencias(id) ON DELETE CASCADE | Relacionamento com competencia |
| uq_user_roles | UNIQUE | (tenant_id, user_id, role_id, competencia_id) | Usuario nao pode ter mesmo perfil duplicado na mesma competencia |

---

## 3. Relacionamentos

| Tabela Origem | Cardinalidade | Tabela Destino | Descricao |
|---------------|---------------|----------------|-----------|
| tenants | 1:N | roles | Tenant possui muitos perfis |
| tenants | 1:N | permissions | Tenant possui muitas permissoes |
| tenants | 1:N | role_permissions | Tenant possui muitas atribuicoes de permissoes |
| tenants | 1:N | user_roles | Tenant possui muitas atribuicoes de perfis a usuarios |
| roles | 1:N | role_permissions | Perfil possui muitas permissoes |
| roles | 1:N | user_roles | Perfil atribuido a muitos usuarios |
| permissions | 1:N | role_permissions | Permissao vinculada a muitos perfis |
| users | 1:N | roles (via user_roles) | Usuario possui muitos perfis (por competencia) |
| users | 1:N | user_roles | Usuario possui muitas atribuicoes de perfis |
| competencias | 1:N | user_roles | Competencia possui muitas atribuicoes de perfis |

---

## 4. DDL - PostgreSQL

```sql
-- =============================================
-- RF003 - Controle de Acesso Granular (RBAC)
-- Modelo de Dados
-- Data: 2025-12-01
-- =============================================

-- ---------------------------------------------
-- Tabela: roles
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS roles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    nome VARCHAR(50) NOT NULL,
    descricao TEXT,
    is_system BOOLEAN NOT NULL DEFAULT false,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_roles_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_roles_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_roles_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_roles_nome
        UNIQUE (tenant_id, nome),

    -- Check Constraints
    CONSTRAINT chk_roles_nome
        CHECK (LENGTH(nome) >= 3)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_roles_tenant
    ON roles(tenant_id);
CREATE INDEX IF NOT EXISTS idx_roles_nome
    ON roles(nome);
CREATE INDEX IF NOT EXISTS idx_roles_created
    ON roles(created_at);
CREATE INDEX IF NOT EXISTS idx_roles_ativo
    ON roles(ativo) WHERE ativo = true;

-- Comentarios
COMMENT ON TABLE roles IS 'Perfis de acesso do sistema RBAC';
COMMENT ON COLUMN roles.id IS 'Identificador unico';
COMMENT ON COLUMN roles.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN roles.nome IS 'Nome do perfil';
COMMENT ON COLUMN roles.is_system IS 'Indica se e perfil padrao do sistema (nao editavel)';


-- ---------------------------------------------
-- Tabela: permissions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS permissions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    recurso VARCHAR(50) NOT NULL,
    acao VARCHAR(50) NOT NULL,
    codigo VARCHAR(100) NOT NULL,
    descricao TEXT,
    modulo VARCHAR(50) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_permissions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_permissions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_permissions_updated_by
        FOREIGN KEY (updated_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_permissions_codigo
        UNIQUE (tenant_id, codigo)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_permissions_tenant
    ON permissions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_permissions_codigo
    ON permissions(codigo);
CREATE INDEX IF NOT EXISTS idx_permissions_recurso
    ON permissions(recurso);
CREATE INDEX IF NOT EXISTS idx_permissions_modulo
    ON permissions(modulo);

-- Comentarios
COMMENT ON TABLE permissions IS 'Catalogo de permissoes do sistema';
COMMENT ON COLUMN permissions.id IS 'Identificador unico';
COMMENT ON COLUMN permissions.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN permissions.codigo IS 'Codigo da permissao (ex: livros.visualizar)';
COMMENT ON COLUMN permissions.recurso IS 'Nome do recurso (ex: livros, atos)';
COMMENT ON COLUMN permissions.acao IS 'Acao permitida (ex: visualizar, criar)';


-- ---------------------------------------------
-- Tabela: role_permissions
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS role_permissions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    role_id UUID NOT NULL,
    permission_id UUID NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_role_permissions_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_role_permissions_role
        FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    CONSTRAINT fk_role_permissions_permission
        FOREIGN KEY (permission_id) REFERENCES permissions(id) ON DELETE CASCADE,
    CONSTRAINT fk_role_permissions_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_role_permissions
        UNIQUE (tenant_id, role_id, permission_id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_role_permissions_tenant
    ON role_permissions(tenant_id);
CREATE INDEX IF NOT EXISTS idx_role_permissions_role
    ON role_permissions(role_id);
CREATE INDEX IF NOT EXISTS idx_role_permissions_permission
    ON role_permissions(permission_id);
CREATE INDEX IF NOT EXISTS idx_role_permissions_composite
    ON role_permissions(role_id, permission_id);

-- Comentarios
COMMENT ON TABLE role_permissions IS 'Vinculo entre perfis e permissoes';
COMMENT ON COLUMN role_permissions.id IS 'Identificador unico';
COMMENT ON COLUMN role_permissions.tenant_id IS 'Tenant para isolamento de dados';


-- ---------------------------------------------
-- Tabela: user_roles
-- ---------------------------------------------
CREATE TABLE IF NOT EXISTS user_roles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    user_id UUID NOT NULL,
    role_id UUID NOT NULL,
    competencia_id UUID,
    ativo BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by UUID NOT NULL,
    updated_at TIMESTAMP,
    updated_by UUID,

    -- Foreign Keys
    CONSTRAINT fk_user_roles_tenant
        FOREIGN KEY (tenant_id) REFERENCES tenants(id),
    CONSTRAINT fk_user_roles_user
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_user_roles_role
        FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    CONSTRAINT fk_user_roles_competencia
        FOREIGN KEY (competencia_id) REFERENCES competencias(id) ON DELETE CASCADE,
    CONSTRAINT fk_user_roles_created_by
        FOREIGN KEY (created_by) REFERENCES users(id),

    -- Unique Constraints
    CONSTRAINT uq_user_roles
        UNIQUE (tenant_id, user_id, role_id, competencia_id)
);

-- Indices
CREATE INDEX IF NOT EXISTS idx_user_roles_tenant
    ON user_roles(tenant_id);
CREATE INDEX IF NOT EXISTS idx_user_roles_user
    ON user_roles(user_id);
CREATE INDEX IF NOT EXISTS idx_user_roles_role
    ON user_roles(role_id);
CREATE INDEX IF NOT EXISTS idx_user_roles_competencia
    ON user_roles(competencia_id);
CREATE INDEX IF NOT EXISTS idx_user_roles_composite
    ON user_roles(user_id, competencia_id);

-- Comentarios
COMMENT ON TABLE user_roles IS 'Vinculo entre usuarios e perfis por competencia';
COMMENT ON COLUMN user_roles.id IS 'Identificador unico';
COMMENT ON COLUMN user_roles.tenant_id IS 'Tenant para isolamento de dados';
COMMENT ON COLUMN user_roles.competencia_id IS 'Competencia onde o perfil se aplica (NULL = global)';
```

---

## 5. Dados Iniciais (Seed)

```sql
-- =============================================
-- Perfis Padrao do Sistema
-- =============================================

-- Funcao auxiliar para inserir perfis padrao
DO $$
DECLARE
    v_tenant_id UUID;
    v_system_user_id UUID;
    v_admin_role_id UUID;
    v_escrevente_role_id UUID;
    v_atendente_role_id UUID;
    v_consulta_role_id UUID;
    v_financeiro_role_id UUID;
BEGIN
    -- Obter primeiro tenant (ajustar conforme necessario)
    SELECT id INTO v_tenant_id FROM tenants LIMIT 1;
    SELECT id INTO v_system_user_id FROM users WHERE email = 'system@ged.com' LIMIT 1;

    -- Inserir perfis padrao
    INSERT INTO roles (tenant_id, nome, descricao, is_system, created_by)
    VALUES
        (v_tenant_id, 'Administrador', 'Acesso total ao sistema', true, v_system_user_id)
        RETURNING id INTO v_admin_role_id;

    INSERT INTO roles (tenant_id, nome, descricao, is_system, created_by)
    VALUES
        (v_tenant_id, 'Escrevente', 'Operacoes de lavratura de atos', true, v_system_user_id)
        RETURNING id INTO v_escrevente_role_id;

    INSERT INTO roles (tenant_id, nome, descricao, is_system, created_by)
    VALUES
        (v_tenant_id, 'Atendente', 'Consultas e atendimento ao publico', true, v_system_user_id)
        RETURNING id INTO v_atendente_role_id;

    INSERT INTO roles (tenant_id, nome, descricao, is_system, created_by)
    VALUES
        (v_tenant_id, 'Consulta', 'Somente leitura de documentos e livros', true, v_system_user_id)
        RETURNING id INTO v_consulta_role_id;

    INSERT INTO roles (tenant_id, nome, descricao, is_system, created_by)
    VALUES
        (v_tenant_id, 'Financeiro', 'Gestao financeira e faturamento', true, v_system_user_id)
        RETURNING id INTO v_financeiro_role_id;

    RAISE NOTICE 'Perfis padrao criados com sucesso';
END $$;


-- =============================================
-- Permissoes Padrao do Sistema
-- =============================================

-- Inserir permissoes por modulo
INSERT INTO permissions (tenant_id, recurso, acao, codigo, modulo, descricao, created_by)
SELECT
    t.id,
    p.recurso,
    p.acao,
    p.codigo,
    p.modulo,
    p.descricao,
    (SELECT id FROM users WHERE email = 'system@ged.com' LIMIT 1)
FROM tenants t
CROSS JOIN (
    VALUES
        -- Modulo: Livros
        ('livros', 'visualizar', 'livros.visualizar', 'Livros', 'Visualizar livros do cartorio'),
        ('livros', 'criar', 'livros.criar', 'Livros', 'Criar novos livros'),
        ('livros', 'editar', 'livros.editar', 'Livros', 'Editar livros existentes'),
        ('livros', 'excluir', 'livros.excluir', 'Livros', 'Excluir livros'),

        -- Modulo: Atos
        ('atos', 'visualizar', 'atos.visualizar', 'Atos', 'Visualizar atos lavrados'),
        ('atos', 'lavrar', 'atos.lavrar', 'Atos', 'Lavrar novos atos'),
        ('atos', 'editar', 'atos.editar', 'Atos', 'Editar atos existentes'),
        ('atos', 'cancelar', 'atos.cancelar', 'Atos', 'Cancelar atos'),

        -- Modulo: Documentos
        ('documentos', 'visualizar', 'documentos.visualizar', 'Documentos', 'Visualizar documentos'),
        ('documentos', 'upload', 'documentos.upload', 'Documentos', 'Fazer upload de documentos'),
        ('documentos', 'download', 'documentos.download', 'Documentos', 'Fazer download de documentos'),
        ('documentos', 'excluir', 'documentos.excluir', 'Documentos', 'Excluir documentos'),

        -- Modulo: Usuarios
        ('usuarios', 'visualizar', 'usuarios.visualizar', 'Usuarios', 'Visualizar usuarios do sistema'),
        ('usuarios', 'criar', 'usuarios.criar', 'Usuarios', 'Criar novos usuarios'),
        ('usuarios', 'editar', 'usuarios.editar', 'Usuarios', 'Editar usuarios existentes'),
        ('usuarios', 'desativar', 'usuarios.desativar', 'Usuarios', 'Desativar usuarios'),

        -- Modulo: Configuracoes
        ('config', 'visualizar', 'config.visualizar', 'Configuracoes', 'Visualizar configuracoes'),
        ('config', 'editar', 'config.editar', 'Configuracoes', 'Editar configuracoes do sistema'),

        -- Modulo: Relatorios
        ('relatorios', 'visualizar', 'relatorios.visualizar', 'Relatorios', 'Visualizar relatorios'),
        ('relatorios', 'exportar', 'relatorios.exportar', 'Relatorios', 'Exportar relatorios'),

        -- Modulo: Financeiro
        ('financeiro', 'visualizar', 'financeiro.visualizar', 'Financeiro', 'Visualizar dados financeiros'),
        ('financeiro', 'criar', 'financeiro.criar', 'Financeiro', 'Criar lancamentos financeiros'),
        ('financeiro', 'faturar', 'financeiro.faturar', 'Financeiro', 'Gerar faturamento')
) AS p(recurso, acao, codigo, modulo, descricao)
WHERE t.ativo = true;
```

---

## 6. Observacoes

### Decisoes de Modelagem

- **Multi-tenancy obrigatorio:** Todas as tabelas possuem tenant_id para garantir isolamento completo de dados entre cartorios
- **Perfis por competencia:** A tabela user_roles permite que um usuario tenha perfis diferentes em competencias diferentes (ex: Escrevente em Notas, Atendente em Civil)
- **Perfis de sistema:** Campo is_system em roles identifica perfis padrao que nao podem ser editados ou excluidos
- **Codigo de permissao:** Formato padrao "recurso.acao" facilita verificacao programatica (ex: livros.visualizar)
- **Cascade em deletes:** Relacionamentos com ON DELETE CASCADE garantem integridade referencial ao remover perfis ou usuarios

### Consideracoes de Performance

- **Indices compostos:** idx_user_roles_composite (user_id, competencia_id) otimiza a query mais comum: "quais permissoes o usuario tem nesta competencia?"
- **Cache de permissoes:** Implementar cache em memoria (Redis) com TTL de 5 minutos para permissoes de usuario
- **Materialized view:** Considerar criar view materializada para consulta rapida de permissoes efetivas por usuario
- **Partial index:** idx_roles_ativo usa WHERE ativo = true para queries que buscam apenas perfis ativos

### Notas sobre Migracao de Dados

- Executar seed de perfis padrao apos criacao de tenants
- Garantir que usuario 'system@ged.com' exista antes de executar seeds
- Atribuir perfil "Administrador" ao primeiro usuario de cada tenant
- Validar que todos os usuarios tenham pelo menos um perfil atribuido

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
