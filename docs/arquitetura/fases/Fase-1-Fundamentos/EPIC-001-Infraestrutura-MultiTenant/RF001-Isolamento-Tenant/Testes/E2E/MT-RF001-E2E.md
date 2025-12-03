# Massa de Teste E2E - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**TC Relacionado:** TC-RF001-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 3 | MT-E2E-USER-01 a MT-E2E-USER-03 |
| Tenants E2E | 2 | MT-E2E-TENANT-A, MT-E2E-TENANT-B |
| Livros E2E | 8 | Distribuidos entre tenants |
| Ambiente | 1 | Staging/Test |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Nao ha mocks. Ambiente de staging/test com dados pre-populados.
> Scripts de seed/reset garantem estado consistente antes dos testes.

---

## Tenants E2E

### MT-E2E-TENANT-A - Cartorio A (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |
| **Livros** | 5 |

---

### MT-E2E-TENANT-B - Cartorio B (Secundario)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |
| **Livros** | 3 |

---

## Usuarios E2E

### MT-E2E-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-E2E-TENANT-A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Roles** | ["Admin", "Operador"] |

**Uso:** Testes de login, CRUD, isolamento

---

### MT-E2E-USER-02 - Operador Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-E2E-TENANT-B |
| **Email** | operador@cartorio-b.com.br |
| **Senha** | Oper@123 |
| **Nome** | Operador Cartorio B |
| **Roles** | ["Operador"] |

**Uso:** Testes de isolamento multi-tenant

---

### MT-E2E-USER-03 - Usuario Tenant Suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | Suspenso |
| **Email** | admin@cartorio-suspenso.com.br |
| **Senha** | Admin@123 |
| **Nome** | Admin Suspenso |
| **Roles** | ["Admin"] |

**Uso:** Teste de bloqueio de tenant suspenso

---

## Livros E2E

### Livros do Tenant A (5 livros)

| ID | UUID | Numero | Tipo | Status |
|----|------|--------|------|--------|
| 1 | 550e8400...100 | 1 | ESCRITURAS | ABERTO |
| 2 | 550e8400...101 | 2 | ESCRITURAS | ABERTO |
| 3 | 550e8400...102 | 3 | PROCURACOES | ABERTO |
| 4 | 550e8400...103 | 4 | ATAS | ABERTO |
| 5 | 550e8400...104 | 5 | ESCRITURAS | ENCERRADO |

---

### Livros do Tenant B (3 livros)

| ID | UUID | Numero | Tipo | Status |
|----|------|--------|------|--------|
| 6 | 550e8400...105 | 1 | ESCRITURAS | ABERTO |
| 7 | 550e8400...106 | 2 | PROCURACOES | ABERTO |
| 8 | 550e8400...107 | 3 | ATAS | ABERTO |

**Nota:** O livro UUID `550e8400-e29b-41d4-a716-446655440105` e usado para testar acesso cross-tenant (TC-E2E-09).

---

## Cypress Commands

### Login Command

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email], () => {
    cy.visit('/login');
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="password-input"]').type(password);
    cy.get('[data-testid="login-button"]').click();
    cy.url().should('include', '/dashboard');
  });
});

// Tipagem
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>;
    }
  }
}
```

### DB Query Command

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('dbQuery', (query: string, values?: any[]) => {
  return cy.task('db:query', { query, values });
});

// cypress/plugins/index.ts
const { Pool } = require('pg');

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: process.env.DB_PORT || 5432,
  database: process.env.DB_NAME || 'ged_test',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'postgres'
});

module.exports = (on, config) => {
  on('task', {
    'db:query': async ({ query, values }) => {
      const client = await pool.connect();
      try {
        const result = await client.query(query, values);
        return result;
      } finally {
        client.release();
      }
    },
    'db:seed': async () => {
      // Executar script de seed
      const seedScript = require('./seed-e2e');
      await seedScript.run();
      return null;
    },
    'db:reset': async () => {
      // Resetar banco para estado inicial
      const resetScript = require('./reset-e2e');
      await resetScript.run();
      return null;
    }
  });
};
```

---

## Scripts de Seed

### seed-e2e.sql

```sql
-- ================================================
-- SEED E2E - RF001
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', NOW()),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', NOW()),
('550e8400-e29b-41d4-a716-446655440002', 'Cartorio Suspenso', '11111111000111', 'SUSPENSO', 'BASICO', NOW());

-- ================================================
-- USUARIOS
-- ================================================

-- Senha: Admin@123 (hash bcrypt)
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Operador"]', NOW()),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440001', 'operador@cartorio-b.com.br', '$2b$12$hashedPasswordB', 'Operador Cartorio B', 'ATIVO', '["Operador"]', NOW()),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440002', 'admin@cartorio-suspenso.com.br', '$2b$12$hashedPasswordC', 'Admin Suspenso', 'ATIVO', '["Admin"]', NOW());

-- ================================================
-- LIVROS - Tenant A (5 livros)
-- ================================================

INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 2, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 3, 'NOTAS', 'PROCURACOES', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 4, 'NOTAS', 'ATAS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 5, 'NOTAS', 'ESCRITURAS', 'ENCERRADO', NOW());

-- ================================================
-- LIVROS - Tenant B (3 livros)
-- ================================================

INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440001', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440001', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440107', '550e8400-e29b-41d4-a716-446655440001', 3, 'NOTAS', 'ATAS', 'ABERTO', NOW());

-- ================================================
-- FIM DO SEED
-- ================================================
```

---

## Configuracao do Ambiente

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000', // ou URL de staging
    supportFile: 'cypress/support/e2e.ts',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 10000,
    requestTimeout: 10000,
    responseTimeout: 30000,
    env: {
      DB_HOST: 'localhost',
      DB_PORT: 5432,
      DB_NAME: 'ged_test',
      DB_USER: 'postgres',
      DB_PASSWORD: 'postgres'
    },
    setupNodeEvents(on, config) {
      // Configurar tasks de banco
      require('./cypress/plugins')(on, config);
      return config;
    }
  }
});
```

### package.json Scripts

```json
{
  "scripts": {
    "cypress:open": "cypress open",
    "cypress:run": "cypress run",
    "test:e2e": "npm run db:seed && cypress run",
    "test:e2e:ci": "start-server-and-test start http://localhost:3000 test:e2e",
    "db:seed": "psql -f cypress/fixtures/seed-e2e.sql",
    "db:reset": "psql -f cypress/fixtures/reset-e2e.sql"
  }
}
```

---

## Fixtures

### usuarios.json

```json
{
  "adminTenantA": {
    "email": "admin@cartorio-a.com.br",
    "password": "Admin@123",
    "tenant": "Cartorio do 1o Oficio de Notas",
    "roles": ["Admin", "Operador"]
  },
  "operadorTenantB": {
    "email": "operador@cartorio-b.com.br",
    "password": "Oper@123",
    "tenant": "Cartorio do 2o Oficio de Notas",
    "roles": ["Operador"]
  },
  "adminSuspenso": {
    "email": "admin@cartorio-suspenso.com.br",
    "password": "Admin@123",
    "tenant": "Cartorio Suspenso",
    "roles": ["Admin"]
  }
}
```

### livros.json

```json
{
  "tenantA": {
    "count": 5,
    "items": [
      { "numero": 1, "tipo": "ESCRITURAS" },
      { "numero": 2, "tipo": "ESCRITURAS" },
      { "numero": 3, "tipo": "PROCURACOES" },
      { "numero": 4, "tipo": "ATAS" },
      { "numero": 5, "tipo": "ESCRITURAS" }
    ]
  },
  "tenantB": {
    "count": 3,
    "items": [
      { "numero": 1, "tipo": "ESCRITURAS" },
      { "numero": 2, "tipo": "PROCURACOES" },
      { "numero": 3, "tipo": "ATAS" }
    ]
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-10 | Usuario principal de testes |
| MT-E2E-USER-02 | TC-E2E-11 | Teste de isolamento multi-tenant |
| MT-E2E-USER-03 | TC-E2E-07 | Teste de tenant suspenso |
| MT-E2E-TENANT-A | Todos | Tenant principal |
| MT-E2E-TENANT-B | TC-E2E-09, TC-E2E-11 | Tenant para testes cross-tenant |
| Livros Tenant A | TC-E2E-02, TC-E2E-03 | Verificar isolamento |
| Livros Tenant B | TC-E2E-09 | Alvo de tentativa cross-tenant |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados com senhas corretas
- [ ] Livros distribuidos corretamente entre tenants
- [ ] Conexao com banco de dados funcionando
- [ ] API rodando e respondendo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
