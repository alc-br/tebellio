# Massa de Teste E2E - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**TC Relacionado:** TC-RF003-E2E
**Tipo:** E2E (Seeds e Fixtures)

---

## Resumo dos Seeds

| Seed | Descricao | Uso |
|------|-----------|-----|
| SEED-BASIC | Setup basico completo | Maioria dos testes |
| SEED-WITH-USERS | Perfis com usuarios | Testes de edicao |
| SEED-ESCREVENTE-CONSULTA | Usuarios com permissoes diferentes | Testes de permissao |
| SEED-ROLE-WITH-USERS | Perfil com 3 usuarios | Teste de exclusao |

---

## Seeds SQL

### SEED-BASIC - Setup Basico Completo

```sql
-- ================================================
-- SEED BASIC - RF003 E2E
-- ================================================

-- Limpar dados anteriores
DELETE FROM user_roles;
DELETE FROM role_permissions;
DELETE FROM users WHERE email LIKE '%@cartorio-a.com.br%' OR email LIKE '%@teste.com%';
DELETE FROM roles WHERE tenant_id IN (
  SELECT id FROM tenants WHERE cnpj = '12345678000101'
);
DELETE FROM tenants WHERE cnpj = '12345678000101';
DELETE FROM permissions;

-- ================================================
-- PERMISSOES DO SISTEMA
-- ================================================

INSERT INTO permissions (id, code, modulo, descricao, ordem, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', 'livros.visualizar', 'Livros', 'Visualizar livros', 1, NOW()),
('550e8400-e29b-41d4-a716-446655440301', 'livros.criar', 'Livros', 'Criar novos livros', 2, NOW()),
('550e8400-e29b-41d4-a716-446655440302', 'livros.editar', 'Livros', 'Editar livros', 3, NOW()),
('550e8400-e29b-41d4-a716-446655440303', 'livros.excluir', 'Livros', 'Excluir livros', 4, NOW()),
('550e8400-e29b-41d4-a716-446655440304', 'atos.visualizar', 'Atos', 'Visualizar atos', 1, NOW()),
('550e8400-e29b-41d4-a716-446655440305', 'atos.lavrar', 'Atos', 'Lavrar novos atos', 2, NOW()),
('550e8400-e29b-41d4-a716-446655440306', 'atos.editar', 'Atos', 'Editar atos', 3, NOW()),
('550e8400-e29b-41d4-a716-446655440307', 'atos.cancelar', 'Atos', 'Cancelar atos', 4, NOW()),
('550e8400-e29b-41d4-a716-446655440308', 'documentos.visualizar', 'Documentos', 'Visualizar documentos', 1, NOW()),
('550e8400-e29b-41d4-a716-446655440309', 'documentos.upload', 'Documentos', 'Upload de documentos', 2, NOW()),
('550e8400-e29b-41d4-a716-446655440310', 'documentos.download', 'Documentos', 'Download de documentos', 3, NOW()),
('550e8400-e29b-41d4-a716-446655440311', 'documentos.excluir', 'Documentos', 'Excluir documentos', 4, NOW()),
('550e8400-e29b-41d4-a716-446655440312', 'usuarios.visualizar', 'Usuarios', 'Visualizar usuarios', 1, NOW()),
('550e8400-e29b-41d4-a716-446655440313', 'usuarios.criar', 'Usuarios', 'Criar usuarios', 2, NOW()),
('550e8400-e29b-41d4-a716-446655440314', 'usuarios.editar', 'Usuarios', 'Editar usuarios', 3, NOW()),
('550e8400-e29b-41d4-a716-446655440315', 'config.visualizar', 'Configuracoes', 'Visualizar configuracoes', 1, NOW()),
('550e8400-e29b-41d4-a716-446655440316', 'config.editar', 'Configuracoes', 'Editar configuracoes', 2, NOW()),
('550e8400-e29b-41d4-a716-446655440317', 'relatorios.exportar', 'Relatorios', 'Exportar relatorios', 1, NOW());

-- ================================================
-- TENANT
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', NOW());

-- ================================================
-- PERFIS PADRAO
-- ================================================

INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', 'Administrador', 'Acesso total ao sistema', true, 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', 'Escrevente', 'Operacoes de lavratura', true, 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', 'Atendente', 'Consultas e atendimento', true, 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440000', 'Consulta', 'Somente leitura', true, 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440204', '550e8400-e29b-41d4-a716-446655440000', 'Financeiro', 'Gestao financeira', true, 'ATIVO', NOW());

-- ================================================
-- PERMISSOES DOS PERFIS
-- ================================================

-- Administrador: TODAS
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

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', NOW());

-- Atribuir perfil Admin em todas competencias
INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440010', 'NOTAS', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'CIVIL', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'RTD', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'PROTESTO', '550e8400-e29b-41d4-a716-446655440200'),
('550e8400-e29b-41d4-a716-446655440010', 'IMOVEIS', '550e8400-e29b-41d4-a716-446655440200');

-- ================================================
-- LIVROS (Para testes)
-- ================================================

INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 1, 'CIVIL', 'REGISTROS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 1, 'RTD', 'MATRICULAS', 'ABERTO', NOW());

-- ================================================
-- FIM DO SEED
-- ================================================
```

---

### SEED-WITH-USERS - Perfil com Usuarios

```sql
-- Executar SEED-BASIC primeiro
-- Depois adicionar:

-- Perfil customizado com usuarios
INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440000', 'Auxiliar Operacional', 'Suporte operacional', false, 'ATIVO', NOW());

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440300'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440304'),
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440308');

-- Usuarios com este perfil
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'aux01@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 01', 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440021', '550e8400-e29b-41d4-a716-446655440000', 'aux02@cartorio-a.com.br', '$2b$12$hashedPassword', 'Auxiliar 02', 'ATIVO', NOW());

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440020', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210'),
('550e8400-e29b-41d4-a716-446655440021', 'NOTAS', '550e8400-e29b-41d4-a716-446655440210');
```

---

### SEED-ESCREVENTE-CONSULTA - Usuarios com Permissoes Diferentes

```sql
-- Executar SEED-BASIC primeiro
-- Depois adicionar:

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440030', '550e8400-e29b-41d4-a716-446655440000', 'escrevente@cartorio-a.com.br', '$2b$12$hashedPassword', 'Escrevente Teste', 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440031', '550e8400-e29b-41d4-a716-446655440000', 'consulta@cartorio-a.com.br', '$2b$12$hashedPassword', 'Usuario Consulta', 'ATIVO', NOW());

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440030', 'NOTAS', '550e8400-e29b-41d4-a716-446655440201'), -- Escrevente
('550e8400-e29b-41d4-a716-446655440031', 'NOTAS', '550e8400-e29b-41d4-a716-446655440203'); -- Consulta
```

---

### SEED-ROLE-WITH-USERS - Perfil com 3 Usuarios

```sql
-- Executar SEED-BASIC primeiro
-- Depois adicionar:

INSERT INTO roles (id, tenant_id, nome, descricao, is_system, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440000', 'Auxiliar Operacional', 'Com 3 usuarios', false, 'ATIVO', NOW());

INSERT INTO role_permissions (role_id, permission_id) VALUES
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440300');

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440040', '550e8400-e29b-41d4-a716-446655440000', 'user01@cartorio-a.com.br', '$2b$12$hashedPassword', 'Usuario 01', 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440041', '550e8400-e29b-41d4-a716-446655440000', 'user02@cartorio-a.com.br', '$2b$12$hashedPassword', 'Usuario 02', 'ATIVO', NOW()),
('550e8400-e29b-41d4-a716-446655440042', '550e8400-e29b-41d4-a716-446655440000', 'user03@cartorio-a.com.br', '$2b$12$hashedPassword', 'Usuario 03', 'ATIVO', NOW());

INSERT INTO user_roles (user_id, competencia, role_id) VALUES
('550e8400-e29b-41d4-a716-446655440040', 'NOTAS', '550e8400-e29b-41d4-a716-446655440211'),
('550e8400-e29b-41d4-a716-446655440041', 'NOTAS', '550e8400-e29b-41d4-a716-446655440211'),
('550e8400-e29b-41d4-a716-446655440042', 'NOTAS', '550e8400-e29b-41d4-a716-446655440211');
```

---

## Fixtures Cypress

### fixtures/roles.json

```json
{
  "basicRole": {
    "nome": "Suporte Tecnico",
    "descricao": "Equipe de suporte ao usuario",
    "permissions": [
      "livros.visualizar",
      "atos.visualizar",
      "usuarios.visualizar"
    ]
  },
  "escreventeJunior": {
    "nome": "Escrevente Junior",
    "descricao": "Escrevente em treinamento",
    "copyFromRoleId": "550e8400-e29b-41d4-a716-446655440201",
    "removePermissions": ["atos.editar"]
  },
  "invalidRole": {
    "nome": "",
    "descricao": "Sem nome",
    "permissions": []
  }
}
```

---

### fixtures/users.json

```json
{
  "basicUser": {
    "nome": "Operador Teste E2E",
    "email": "operador-e2e@teste.com",
    "senha": "Senha@123",
    "roles": {
      "NOTAS": "Escrevente"
    }
  },
  "multiRoleUser": {
    "nome": "Usuario Multi Perfil",
    "email": "multi@teste.com",
    "senha": "Senha@123",
    "roles": {
      "NOTAS": "Escrevente",
      "CIVIL": "Atendente",
      "RTD": "Consulta"
    }
  }
}
```

---

## Cypress Commands Customizados

### cypress/support/commands.ts

```typescript
// Login command
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('[data-testid="input-email"]').type(email);
    cy.get('[data-testid="input-password"]').type(password);
    cy.get('[data-testid="btn-login"]').click();
    cy.url().should('include', '/dashboard');
  });

  // Sempre visitar dashboard apos login
  cy.visit('/dashboard');
});

// Logout command
Cypress.Commands.add('logout', () => {
  cy.get('[data-testid="user-menu"]').click();
  cy.get('[data-testid="btn-logout"]').click();
  cy.url().should('include', '/login');
});

// Database seed command
Cypress.Commands.add('dbSeed', (seedName: string) => {
  cy.task('db:seed', seedName);
});

// Database query command
Cypress.Commands.add('dbQuery', (query: string) => {
  return cy.task('db:query', query);
});

// Create role helper
Cypress.Commands.add('createRole', (roleData: any) => {
  cy.visit('/configuracoes/perfis');
  cy.get('[data-testid="btn-new-role"]').click();
  cy.get('[data-testid="input-nome"]').type(roleData.nome);

  if (roleData.descricao) {
    cy.get('[data-testid="input-descricao"]').type(roleData.descricao);
  }

  roleData.permissions.forEach((permission: string) => {
    const [modulo] = permission.split('.');
    cy.get(`[data-testid="accordion-${modulo}"]`).click();
    cy.get(`[data-testid="permission-${permission}"]`).check();
  });

  cy.get('[data-testid="btn-save-role"]').click();
  cy.get('[data-testid="toast-success"]').should('be.visible');
});
```

---

## Cypress Tasks (cypress/plugins/index.ts)

```typescript
import { Client } from 'pg';

export default (on: Cypress.PluginEvents, config: Cypress.PluginConfigOptions) => {
  // Database seed task
  on('task', {
    'db:seed': async (seedName: string) => {
      const client = new Client({
        host: config.env.DB_HOST,
        port: config.env.DB_PORT,
        database: config.env.DB_NAME,
        user: config.env.DB_USER,
        password: config.env.DB_PASSWORD
      });

      await client.connect();

      try {
        const seedPath = `./cypress/seeds/${seedName}.sql`;
        const fs = require('fs');
        const sql = fs.readFileSync(seedPath, 'utf8');

        await client.query(sql);
        return null;
      } finally {
        await client.end();
      }
    },

    // Database query task
    'db:query': async (query: string) => {
      const client = new Client({
        host: config.env.DB_HOST,
        port: config.env.DB_PORT,
        database: config.env.DB_NAME,
        user: config.env.DB_USER,
        password: config.env.DB_PASSWORD
      });

      await client.connect();

      try {
        const result = await client.query(query);
        return result;
      } finally {
        await client.end();
      }
    }
  });

  return config;
};
```

---

## Cypress Environment (cypress.env.json)

```json
{
  "DB_HOST": "localhost",
  "DB_PORT": 5432,
  "DB_NAME": "ged_test",
  "DB_USER": "postgres",
  "DB_PASSWORD": "postgres",
  "TENANT_A_ID": "550e8400-e29b-41d4-a716-446655440000",
  "API_URL": "http://localhost:3000",
  "adminToken": "generated-during-test",
  "consultaToken": "generated-during-test"
}
```

---

## Script de Reset do Banco

### scripts/reset-test-db.sh

```bash
#!/bin/bash

# Reset test database
echo "Resetting test database..."

# Drop and recreate database
psql -U postgres -c "DROP DATABASE IF EXISTS ged_test;"
psql -U postgres -c "CREATE DATABASE ged_test;"

# Run migrations
npm run migrate:test

echo "Database reset complete!"
```

---

## Matriz de Rastreabilidade

| Seed | Usado em TC | Proposito |
|------|-------------|-----------|
| SEED-BASIC | TC-E2E-01, TC-E2E-04, TC-E2E-09 | Setup padrao |
| SEED-WITH-USERS | TC-E2E-02, TC-E2E-05 | Perfis com usuarios |
| SEED-ESCREVENTE-CONSULTA | TC-E2E-06 | Permissoes diferentes |
| SEED-ROLE-WITH-USERS | TC-E2E-10 | Teste de exclusao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
