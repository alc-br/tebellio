# Massa de Teste E2E - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**TC Relacionado:** TC-RF060-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 2 | MT-E2E-USER-ADMIN, MT-E2E-USER-OPERADOR |
| Tenants E2E | 2 | MT-E2E-TENANT-A, MT-E2E-TENANT-B |
| Tipos de Livro | 8 | Distribuidos entre tenants |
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
| **Tipos de Livro** | 7 |

---

### MT-E2E-TENANT-B - Cartorio B (Secundario)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |
| **Tipos de Livro** | 3 |

---

## Usuarios E2E

### MT-E2E-USER-ADMIN - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-E2E-TENANT-A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Roles** | ["Admin", "Configurador"] |

**Uso:** Testes de CRUD, configuracao, isolamento

---

### MT-E2E-USER-OPERADOR - Operador sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-OPERADOR |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-E2E-TENANT-A |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Nome** | Operador Cartorio A |
| **Roles** | ["Operador"] |

**Uso:** Teste de bloqueio de permissao

---

## Tipos de Livro - Tenant A (7 tipos)

### Competencia CIVIL (3 tipos)

| Codigo | Nome | Status | Livros |
|--------|------|--------|--------|
| A | Livro A | ATIVO | 0 |
| B | Livro B | ATIVO | 0 |
| C | Livro C | ATIVO | 0 |

### Competencia NOTAS (4 tipos)

| Codigo | Nome | Prefixo | Paginacao | Status | Livros |
|--------|------|---------|-----------|--------|--------|
| NOTAS | Livro de Notas | NOT- | FRENTE_VERSO | ATIVO | 5 |
| PROC | Procuracoes | PROC- | SIMPLES | ATIVO | 0 |
| TEST | Testamentos | - | SIMPLES | ATIVO | 0 |
| ATA | Atas Notariais | - | SIMPLES | ATIVO | 0 |

**Nota:** O tipo "NOTAS" possui 5 livros criados, usado para testar restricoes de edicao.

---

## Tipos de Livro - Tenant B (3 tipos)

### Competencia IMOVEIS (3 tipos)

| Codigo | Nome | Status |
|--------|------|--------|
| 2 | Livro 2 | ATIVO |
| 3 | Livro 3 | ATIVO |
| 4 | Livro 4 | ATIVO |

**Uso:** Testes de isolamento cross-tenant

---

## Scripts de Seed

### seed-e2e.sql

```sql
-- ================================================
-- SEED E2E - RF060
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tipos_livro WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', NOW()),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', NOW());

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Configurador"]', NOW()),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', '$2b$12$hashedPasswordOper', 'Operador Cartorio A', 'ATIVO', '["Operador"]', NOW());

-- ================================================
-- TIPOS DE LIVRO - Tenant A (7 tipos)
-- ================================================

-- CIVIL
INSERT INTO tipos_livro (id, tenant_id, codigo, nome, descricao, competencia, paginacao, status, created_at, created_by) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'A', 'Livro A', 'Nascimentos', 'CIVIL', 'SIMPLES', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'B', 'Livro B', 'Casamentos', 'CIVIL', 'SIMPLES', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'C', 'Livro C', 'Obitos', 'CIVIL', 'SIMPLES', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010');

-- NOTAS
INSERT INTO tipos_livro (id, tenant_id, codigo, nome, descricao, competencia, prefixo, sufixo, paginacao, folhas_por_livro, permite_sublivros, cor_identificacao, status, created_at, created_by) VALUES
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 'NOTAS', 'Livro de Notas', 'Escrituras publicas', 'NOTAS', 'NOT-', '-2025', 'FRENTE_VERSO', 200, false, '#1976d2', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 'PROC', 'Procuracoes', 'Procuracoes publicas', 'NOTAS', 'PROC-', NULL, 'SIMPLES', NULL, false, '#dc004e', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440000', 'TEST', 'Testamentos', 'Testamentos publicos', 'NOTAS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440000', 'ATA', 'Atas Notariais', 'Atas e constatacoes', 'NOTAS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440010');

-- ================================================
-- TIPOS DE LIVRO - Tenant B (3 tipos)
-- ================================================

-- IMOVEIS
INSERT INTO tipos_livro (id, tenant_id, codigo, nome, descricao, competencia, paginacao, status, created_at, created_by) VALUES
('550e8400-e29b-41d4-a716-446655440107', '550e8400-e29b-41d4-a716-446655440001', '2', 'Livro 2', 'Registro Geral', 'IMOVEIS', 'FRENTE_VERSO', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440011'),
('550e8400-e29b-41d4-a716-446655440108', '550e8400-e29b-41d4-a716-446655440001', '3', 'Livro 3', 'Registro Auxiliar', 'IMOVEIS', 'SIMPLES', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440011'),
('550e8400-e29b-41d4-a716-446655440109', '550e8400-e29b-41d4-a716-446655440001', '4', 'Livro 4', 'Indicador Real', 'IMOVEIS', 'SIMPLES', 'ATIVO', NOW(), '550e8400-e29b-41d4-a716-446655440011');

-- ================================================
-- LIVROS (para tipo NOTAS ter restricoes)
-- ================================================

-- 5 livros usando tipo NOTAS
INSERT INTO livros (id, tenant_id, tipo_livro_id, numero, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 1, 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 2, 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 3, 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 4, 'ABERTO', NOW()),
('550e8400-e29b-41d4-a716-446655440204', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 5, 'ENCERRADO', NOW());

-- ================================================
-- FIM DO SEED
-- ================================================
```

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
      const seedScript = require('./seed-e2e');
      await seedScript.run();
      return null;
    }
  });
};
```

---

## Configuracao do Ambiente

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    supportFile: 'cypress/support/e2e.ts',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 10000,
    env: {
      DB_HOST: 'localhost',
      DB_PORT: 5432,
      DB_NAME: 'ged_test',
      DB_USER: 'postgres',
      DB_PASSWORD: 'postgres'
    },
    setupNodeEvents(on, config) {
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
    "db:seed": "psql -d ged_test -f cypress/fixtures/seed-e2e.sql",
    "db:reset": "psql -d ged_test -f cypress/fixtures/reset-e2e.sql"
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
    "roles": ["Admin", "Configurador"]
  },
  "operadorTenantA": {
    "email": "operador@cartorio-a.com.br",
    "password": "Oper@123",
    "tenant": "Cartorio do 1o Oficio de Notas",
    "roles": ["Operador"]
  }
}
```

### tipos-livro.json

```json
{
  "tenantA": {
    "civil": [
      { "codigo": "A", "nome": "Livro A" },
      { "codigo": "B", "nome": "Livro B" },
      { "codigo": "C", "nome": "Livro C" }
    ],
    "notas": [
      { "codigo": "NOTAS", "nome": "Livro de Notas", "livros_count": 5 },
      { "codigo": "PROC", "nome": "Procuracoes", "livros_count": 0 },
      { "codigo": "TEST", "nome": "Testamentos", "livros_count": 0 },
      { "codigo": "ATA", "nome": "Atas Notariais", "livros_count": 0 }
    ]
  },
  "tenantB": {
    "imoveis": [
      { "codigo": "2", "nome": "Livro 2" },
      { "codigo": "3", "nome": "Livro 3" },
      { "codigo": "4", "nome": "Livro 4" }
    ]
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-ADMIN | TC-E2E-01 a TC-E2E-07 | Usuario principal de testes |
| MT-E2E-USER-OPERADOR | TC-E2E-09 | Teste de bloqueio de permissao |
| MT-E2E-TENANT-A | Todos | Tenant principal |
| MT-E2E-TENANT-B | TC-E2E-08 | Tenant para testes cross-tenant |
| Tipos CIVIL | TC-E2E-02 | Filtro por competencia |
| Tipos NOTAS | TC-E2E-01 a TC-E2E-07 | Testes principais |
| Tipo NOTAS com livros | TC-E2E-05 | Restricoes de edicao |
| Tipo PROC sem livros | TC-E2E-03 | Edicao livre |
| Tipo ATA | TC-E2E-04 | Ativacao/Desativacao |
| Tipos Tenant B | TC-E2E-08 | Cross-tenant |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados com senhas corretas
- [ ] Tipos de livro distribuidos corretamente
- [ ] Livros criados para tipo NOTAS
- [ ] Conexao com banco de dados funcionando
- [ ] API rodando e respondendo
- [ ] Frontend compilado e servindo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
