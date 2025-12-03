# Massa de Teste Backend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**TC Relacionado:** TC-RF003-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 6 | MT-USER-ADMIN-01, MT-USER-02 a MT-USER-06 |
| Perfis (Roles) | 10 | MT-ROLE-01 a MT-ROLE-10 |
| Permissoes | 18 | MT-PERM-01 a MT-PERM-18 |
| Competencias | 5 | NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS |

---

## Tenants

### MT-TENANT-01 - Cartorio A (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'Cartorio do 1o Oficio de Notas',
  '12345678000101',
  'ATIVO',
  'PREMIUM',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-02 - Cartorio B (Testes Cross-Tenant)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio de Notas',
  '98765432000199',
  'ATIVO',
  'BASICO',
  '2024-02-01 00:00:00'
);
```

---

## Permissoes do Sistema

### Lista de Permissoes

| ID | Code | Modulo | Descricao |
|----|------|--------|-----------|
| MT-PERM-01 | livros.visualizar | Livros | Visualizar livros |
| MT-PERM-02 | livros.criar | Livros | Criar novos livros |
| MT-PERM-03 | livros.editar | Livros | Editar livros |
| MT-PERM-04 | livros.excluir | Livros | Excluir livros |
| MT-PERM-05 | atos.visualizar | Atos | Visualizar atos |
| MT-PERM-06 | atos.lavrar | Atos | Lavrar novos atos |
| MT-PERM-07 | atos.editar | Atos | Editar atos |
| MT-PERM-08 | atos.cancelar | Atos | Cancelar atos |
| MT-PERM-09 | documentos.visualizar | Documentos | Visualizar documentos |
| MT-PERM-10 | documentos.upload | Documentos | Upload de documentos |
| MT-PERM-11 | documentos.download | Documentos | Download de documentos |
| MT-PERM-12 | documentos.excluir | Documentos | Excluir documentos |
| MT-PERM-13 | usuarios.visualizar | Usuarios | Visualizar usuarios |
| MT-PERM-14 | usuarios.criar | Usuarios | Criar usuarios |
| MT-PERM-15 | usuarios.editar | Usuarios | Editar usuarios |
| MT-PERM-16 | config.visualizar | Configuracoes | Visualizar configuracoes |
| MT-PERM-17 | config.editar | Configuracoes | Editar configuracoes |
| MT-PERM-18 | relatorios.exportar | Relatorios | Exportar relatorios |

```sql
INSERT INTO permissions (id, code, modulo, descricao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', 'livros.visualizar', 'Livros', 'Visualizar livros', NOW()),
('550e8400-e29b-41d4-a716-446655440301', 'livros.criar', 'Livros', 'Criar novos livros', NOW()),
('550e8400-e29b-41d4-a716-446655440302', 'livros.editar', 'Livros', 'Editar livros', NOW()),
('550e8400-e29b-41d4-a716-446655440303', 'livros.excluir', 'Livros', 'Excluir livros', NOW()),
('550e8400-e29b-41d4-a716-446655440304', 'atos.visualizar', 'Atos', 'Visualizar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440305', 'atos.lavrar', 'Atos', 'Lavrar novos atos', NOW()),
('550e8400-e29b-41d4-a716-446655440306', 'atos.editar', 'Atos', 'Editar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440307', 'atos.cancelar', 'Atos', 'Cancelar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440308', 'documentos.visualizar', 'Documentos', 'Visualizar documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440309', 'documentos.upload', 'Documentos', 'Upload de documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440310', 'documentos.download', 'Documentos', 'Download de documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440311', 'documentos.excluir', 'Documentos', 'Excluir documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440312', 'usuarios.visualizar', 'Usuarios', 'Visualizar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440313', 'usuarios.criar', 'Usuarios', 'Criar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440314', 'usuarios.editar', 'Usuarios', 'Editar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440315', 'config.visualizar', 'Configuracoes', 'Visualizar configuracoes', NOW()),
('550e8400-e29b-41d4-a716-446655440316', 'config.editar', 'Configuracoes', 'Editar configuracoes', NOW()),
('550e8400-e29b-41d4-a716-446655440317', 'relatorios.exportar', 'Relatorios', 'Exportar relatorios', NOW());
```

---

## Perfis (Roles) - Tenant A

### MT-ROLE-ADMIN - Administrador (Sistema)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Administrador |
| **Descricao** | Acesso total ao sistema |
| **is_system** | true |
| **Permissoes** | TODAS (18 permissoes) |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  'Administrador',
  'Acesso total ao sistema',
  true,
  'ATIVO',
  '2024-01-01 00:00:00'
);

-- Associar todas as permissoes
INSERT INTO role_permissions (role_id, permission_id)
SELECT
  '550e8400-e29b-41d4-a716-446655440200',
  id
FROM permissions;
```

---

### MT-ROLE-01 - Escrevente (Sistema)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Escrevente |
| **Descricao** | Operacoes de lavratura |
| **is_system** | true |
| **Permissoes** | livros.*, atos.visualizar, atos.lavrar, atos.editar, documentos.* |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440000',
  'Escrevente',
  'Operacoes de lavratura de atos',
  true,
  'ATIVO',
  '2024-01-01 00:00:00'
);

-- Permissoes: livros.visualizar, livros.criar, livros.editar,
--              atos.visualizar, atos.lavrar, atos.editar,
--              documentos.visualizar, documentos.upload, documentos.download
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440301'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440302'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440305'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440306'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440309'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440310');
```

---

### MT-ROLE-02 - Atendente (Sistema)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440202 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Atendente |
| **Descricao** | Consultas e atendimento |
| **is_system** | true |
| **Permissoes** | livros.visualizar, atos.visualizar, documentos.visualizar, documentos.upload, documentos.download |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440202',
  '550e8400-e29b-41d4-a716-446655440000',
  'Atendente',
  'Consultas e atendimento ao publico',
  true,
  'ATIVO',
  '2024-01-01 00:00:00'
);

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440309'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440310');
```

---

### MT-ROLE-03 - Consulta (Sistema)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440203 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Consulta |
| **Descricao** | Somente leitura |
| **is_system** | true |
| **Permissoes** | *.visualizar, documentos.download |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440203',
  '550e8400-e29b-41d4-a716-446655440000',
  'Consulta',
  'Somente leitura de informacoes',
  true,
  'ATIVO',
  '2024-01-01 00:00:00'
);

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440310');
```

---

### MT-ROLE-04 - Auxiliar Operacional (Customizado)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440210 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Auxiliar Operacional |
| **Descricao** | Suporte operacional com acesso limitado |
| **is_system** | false |
| **Permissoes** | livros.visualizar, atos.visualizar, documentos.visualizar, documentos.upload |
| **Usuarios** | 3 usuarios vinculados |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440210',
  '550e8400-e29b-41d4-a716-446655440000',
  'Auxiliar Operacional',
  'Suporte operacional com acesso limitado',
  false,
  'ATIVO',
  '2024-06-01 00:00:00'
);

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440309');
```

---

### MT-ROLE-05 - Perfil Vazio (Para Exclusao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440211 |
| **Tenant** | MT-TENANT-01 |
| **Nome** | Perfil Teste Exclusao |
| **Descricao** | Perfil para testar exclusao |
| **is_system** | false |
| **Permissoes** | livros.visualizar |
| **Usuarios** | 0 usuarios |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440211',
  '550e8400-e29b-41d4-a716-446655440000',
  'Perfil Teste Exclusao',
  'Perfil customizado para testar exclusao',
  false,
  'ATIVO',
  '2024-06-15 00:00:00'
);

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440300');
```

---

## Perfis - Tenant B (Cross-Tenant)

### MT-ROLE-TENANT-B - Perfil do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-ROLE-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440299 |
| **Tenant** | MT-TENANT-02 |
| **Nome** | Operador Tenant B |
| **Descricao** | Perfil do outro tenant |
| **is_system** | false |

```sql
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440299',
  '550e8400-e29b-41d4-a716-446655440001',
  'Operador Tenant B',
  'Perfil de teste do outro tenant',
  false,
  'ATIVO',
  '2024-02-01 00:00:00'
);
```

---

## Usuarios

### MT-USER-ADMIN-01 - Administrador Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-ADMIN-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Administrador Cartorio A',
  'ATIVO',
  '2024-01-01 00:00:00'
);

-- Perfil: Administrador em todas as competencias
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440010', 'NOTAS', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'CIVIL', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'RTD', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'PROTESTO', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'IMOVEIS', '550e8400-e29b-41d4-a716-446655440200');
```

---

### MT-USER-02 - Usuario para Atribuicao de Perfis

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Tenant** | MT-TENANT-01 |
| **Email** | operador01@cartorio-a.com.br |
| **Senha** | Senha@123 |
| **Nome** | Operador 01 |
| **Status** | ATIVO |
| **Perfis** | Nenhum (para testes de atribuicao) |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440000',
  'operador01@cartorio-a.com.br',
  '$2b$12$hashedPassword',
  'Operador 01',
  'ATIVO',
  '2024-03-01 00:00:00'
);
```

---

### MT-USER-03 - Escrevente (Testes de Permissao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440021 |
| **Tenant** | MT-TENANT-01 |
| **Email** | escrevente@cartorio-a.com.br |
| **Senha** | Senha@123 |
| **Nome** | Escrevente Teste |
| **Status** | ATIVO |
| **Perfis** | Escrevente em NOTAS, Atendente em CIVIL |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440021',
  '550e8400-e29b-41d4-a716-446655440000',
  'escrevente@cartorio-a.com.br',
  '$2b$12$hashedPassword',
  'Escrevente Teste',
  'ATIVO',
  '2024-04-01 00:00:00'
);

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440021', 'NOTAS', '550e8400-e29b-41d4-a716-446655440201'),
('550e8400-e29b-41d4-a716-446655440021', 'CIVIL', '550e8400-e29b-41d4-a716-446655440202');
```

---

### MT-USER-04 - Consulta (Testes de Permissao Negada)

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440022 |
| **Tenant** | MT-TENANT-01 |
| **Email** | consulta@cartorio-a.com.br |
| **Senha** | Senha@123 |
| **Nome** | Usuario Consulta |
| **Status** | ATIVO |
| **Perfis** | Consulta em NOTAS |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440022',
  '550e8400-e29b-41d4-a716-446655440000',
  'consulta@cartorio-a.com.br',
  '$2b$12$hashedPassword',
  'Usuario Consulta',
  'ATIVO',
  '2024-04-15 00:00:00'
);

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440022', 'NOTAS', '550e8400-e29b-41d4-a716-446655440203');
```

---

### MT-USER-05, MT-USER-06, MT-USER-07 - Usuarios com Auxiliar Operacional

| Campo | Valores |
|-------|---------|
| **IDs** | MT-USER-05, MT-USER-06, MT-USER-07 |
| **UUIDs** | ...440023, ...440024, ...440025 |
| **Tenant** | MT-TENANT-01 |
| **Perfil** | Auxiliar Operacional em NOTAS |
| **Proposito** | Simular perfil com 3 usuarios para teste de exclusao |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440023', '550e8400-e29b-41d4-a716-446655440000', 'aux01@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 01', 'ATIVO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440024', '550e8400-e29b-41d4-a716-446655440000', 'aux02@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 02', 'ATIVO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440025', '550e8400-e29b-41d4-a716-446655440000', 'aux03@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 03', 'ATIVO', '2024-06-01');

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440023', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210'),
('550e8400-e29b-41d4-a716-446655440024', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210'),
('550e8400-e29b-41d4-a716-446655440025', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210');
```

---

## Livros (Para Testes de Permissao)

```sql
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 1, 'CIVIL', 'REGISTROS', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440150', '550e8400-e29b-41d4-a716-446655440000', 1, 'RTD', 'MATRICULAS', 'ABERTO', '2024-01-01');
```

---

## Scripts de Setup Completo

### Script de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF003 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM user_roles WHERE user_id IN (
  SELECT id FROM users WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM role_permissions WHERE role_id IN (
  SELECT id FROM roles WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM roles WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM permissions;

-- ================================================
-- PERMISSOES DO SISTEMA
-- ================================================

INSERT INTO permissions (id, code, modulo, descricao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', 'livros.visualizar', 'Livros', 'Visualizar livros', NOW()),
('550e8400-e29b-41d4-a716-446655440301', 'livros.criar', 'Livros', 'Criar novos livros', NOW()),
('550e8400-e29b-41d4-a716-446655440302', 'livros.editar', 'Livros', 'Editar livros', NOW()),
('550e8400-e29b-41d4-a716-446655440303', 'livros.excluir', 'Livros', 'Excluir livros', NOW()),
('550e8400-e29b-41d4-a716-446655440304', 'atos.visualizar', 'Atos', 'Visualizar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440305', 'atos.lavrar', 'Atos', 'Lavrar novos atos', NOW()),
('550e8400-e29b-41d4-a716-446655440306', 'atos.editar', 'Atos', 'Editar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440307', 'atos.cancelar', 'Atos', 'Cancelar atos', NOW()),
('550e8400-e29b-41d4-a716-446655440308', 'documentos.visualizar', 'Documentos', 'Visualizar documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440309', 'documentos.upload', 'Documentos', 'Upload de documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440310', 'documentos.download', 'Documentos', 'Download de documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440311', 'documentos.excluir', 'Documentos', 'Excluir documentos', NOW()),
('550e8400-e29b-41d4-a716-446655440312', 'usuarios.visualizar', 'Usuarios', 'Visualizar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440313', 'usuarios.criar', 'Usuarios', 'Criar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440314', 'usuarios.editar', 'Usuarios', 'Editar usuarios', NOW()),
('550e8400-e29b-41d4-a716-446655440315', 'config.visualizar', 'Configuracoes', 'Visualizar configuracoes', NOW()),
('550e8400-e29b-41d4-a716-446655440316', 'config.editar', 'Configuracoes', 'Editar configuracoes', NOW()),
('550e8400-e29b-41d4-a716-446655440317', 'relatorios.exportar', 'Relatorios', 'Exportar relatorios', NOW());

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01');

-- ================================================
-- ROLES (PERFIS)
-- ================================================

-- Perfis do Sistema - Tenant A
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', 'Administrador', 'Acesso total ao sistema', true, 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', 'Escrevente', 'Operacoes de lavratura', true, 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', 'Atendente', 'Consultas e atendimento', true, 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440000', 'Consulta', 'Somente leitura', true, 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440204', '550e8400-e29b-41d4-a716-446655440000', 'Financeiro', 'Gestao financeira', true, 'ATIVO', '2024-01-01');

-- Perfis Customizados - Tenant A
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440000', 'Auxiliar Operacional', 'Suporte operacional', false, 'ATIVO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440000', 'Perfil Teste Exclusao', 'Para testes', false, 'ATIVO', '2024-06-15');

-- Perfil Tenant B (cross-tenant)
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440299', '550e8400-e29b-41d4-a716-446655440001', 'Operador Tenant B', 'Perfil do outro tenant', false, 'ATIVO', '2024-02-01');

-- ================================================
-- ROLE PERMISSIONS
-- ================================================

-- Administrador: TODAS as permissoes
INSERT INTO role_permissions (role_id, permission_id)
SELECT '550e8400-e29b-41d4-a716-446655440200', id FROM permissions;

-- Escrevente
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440301'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440302'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440305'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440306'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440309'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440310');

-- Atendente
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440309'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440310');

-- Consulta
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440310');

-- Auxiliar Operacional
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440308'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440309');

-- Perfil Teste Exclusao
INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440300');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'operador01@cartorio-a.com.br', '$2b$12$hashedPassword', 'Operador 01', 'ATIVO', '2024-03-01'),
('550e8400-e29b-41d4-a716-446655440021', '550e8400-e29b-41d4-a716-446655440000', 'escrevente@cartorio-a.com.br', '$2b$12$hashedPassword', 'Escrevente Teste', 'ATIVO', '2024-04-01'),
('550e8400-e29b-41d4-a716-446655440022', '550e8400-e29b-41d4-a716-446655440000', 'consulta@cartorio-a.com.br', '$2b$12$hashedPassword', 'Usuario Consulta', 'ATIVO', '2024-04-15'),
('550e8400-e29b-41d4-a716-446655440023', '550e8400-e29b-41d4-a716-446655440000', 'aux01@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 01', 'ATIVO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440024', '550e8400-e29b-41d4-a716-446655440000', 'aux02@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 02', 'ATIVO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440025', '550e8400-e29b-41d4-a716-446655440000', 'aux03@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 03', 'ATIVO', '2024-06-01');

-- ================================================
-- USER ROLES (Atribuicoes)
-- ================================================

-- Admin em todas competencias
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440010', 'NOTAS', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'CIVIL', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'RTD', '550e8400-e29b-41d4-a716-446655440200');

-- Escrevente
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440021', 'NOTAS', '550e8400-e29b-41d4-a716-446655440201'),
('550e8400-e29b-41d4-a716-446655440021', 'CIVIL', '550e8400-e29b-41d4-a716-446655440202');

-- Consulta
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440022', 'NOTAS', '550e8400-e29b-41d4-a716-446655440203');

-- Auxiliares
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440023', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210'),
('550e8400-e29b-41d4-a716-446655440024', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210'),
('550e8400-e29b-41d4-a716-446655440025', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210');

-- ================================================
-- LIVROS (Para testes de permissao)
-- ================================================

INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 1, 'CIVIL', 'REGISTROS', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440150', '550e8400-e29b-41d4-a716-446655440000', 1, 'RTD', 'MATRICULAS', 'ABERTO', '2024-01-01');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | Todos | Tenant principal |
| MT-TENANT-02 | TC-BE-31, TC-BE-32 | Cross-tenant |
| MT-ROLE-ADMIN | TC-BE-06, TC-BE-24 | Perfil sistema |
| MT-ROLE-01 | TC-BE-01, TC-BE-13, TC-BE-21 | Perfil Escrevente |
| MT-ROLE-02 | TC-BE-05, TC-BE-08 | Perfil com usuarios |
| MT-ROLE-05 | TC-BE-07 | Perfil sem usuarios |
| MT-USER-ADMIN-01 | Todos os testes admin | Admin principal |
| MT-USER-02 | TC-BE-13 a TC-BE-16 | Atribuicao de perfis |
| MT-USER-03 | TC-BE-21, TC-BE-23 | Verificacao de permissao |
| MT-USER-04 | TC-BE-22 | Permissao negada |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
