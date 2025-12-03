# Massa de Teste E2E - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**TC Relacionado:** TC-RF007-E2E
**Tipo:** End-to-End (Seeds e Fixtures)

---

## Resumo dos Dados

| Categoria | Quantidade |
|-----------|------------|
| Seeds | 6 |
| Fixtures JSON | 4 |
| Scripts de Dados | 3 |

---

## Seeds do Banco de Dados

### Seed: tenants-active

```sql
-- seeds/tenants-active.sql
-- Tenant ativo para testes de suspensao

DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

-- Tenant para suspensao
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio Teste Suspensao', '11222333000101', 'ACTIVE', 'PREMIUM', NOW() - INTERVAL '180 days');

-- Super Admin
INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin) VALUES
('550e8400-e29b-41d4-a716-446655440100', 'superadmin@gednotarial.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Super Admin', '["SuperAdmin"]', 'ATIVO', true);

-- Admin do tenant
INSERT INTO users (id, tenant_id, email, password_hash, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440001', 'admin@teste-suspensao.com.br', '$2b$12$hash', 'Admin Teste', '["Admin"]', 'ATIVO');
```

---

### Seed: tenant-suspended

```sql
-- seeds/tenant-suspended.sql
-- Tenant ja suspenso para testes de reativacao

DELETE FROM users WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440010';
DELETE FROM tenants WHERE id = '550e8400-e29b-41d4-a716-446655440010';

-- Tenant suspenso ha 30 dias
INSERT INTO tenants (
  id, nome, cnpj, status, plano,
  suspended_at, suspended_by, suspension_reason, suspension_notes,
  created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  'Cartorio Suspenso Teste',
  '44555666000104',
  'SUSPENDED',
  'BASICO',
  NOW() - INTERVAL '30 days',
  '550e8400-e29b-41d4-a716-446655440100',
  'Inadimplencia',
  'Pagamento em atraso ha 90 dias',
  NOW() - INTERVAL '180 days'
);

-- Super Admin
INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin) VALUES
('550e8400-e29b-41d4-a716-446655440100', 'superadmin@gednotarial.com.br', '$2b$12$hash', 'Super Admin', '["SuperAdmin"]', 'ATIVO', true)
ON CONFLICT (id) DO NOTHING;

-- Usuario do tenant suspenso
INSERT INTO users (id, tenant_id, email, password_hash, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440110', '550e8400-e29b-41d4-a716-446655440010', 'admin@suspenso-teste.com.br', '$2b$12$hash', 'Admin Suspenso', '["Admin"]', 'ATIVO');
```

---

### Seed: tenant-suspended-with-user

```sql
-- seeds/tenant-suspended-with-user.sql
-- Para testes de bloqueio de login

DELETE FROM users WHERE email = 'admin@suspenso.com.br';
DELETE FROM tenants WHERE id = '550e8400-e29b-41d4-a716-446655440011';

INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, suspension_reason, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  'Cartorio Bloqueio Login',
  '55666777000105',
  'SUSPENDED',
  NOW() - INTERVAL '15 days',
  'Violacao de Termos',
  NOW() - INTERVAL '200 days'
);

INSERT INTO users (id, tenant_id, email, password_hash, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440111', '550e8400-e29b-41d4-a716-446655440011', 'admin@suspenso.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Admin Bloqueado', '["Admin"]', 'ATIVO');
```

---

### Seed: tenant-suspended-with-data

```sql
-- seeds/tenant-suspended-with-data.sql
-- Tenant suspenso com livros para testes de API

DELETE FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440012';
DELETE FROM users WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440012';
DELETE FROM tenants WHERE id = '550e8400-e29b-41d4-a716-446655440012';

INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, suspension_reason, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440012',
  'Cartorio API Teste',
  '66777888000106',
  'SUSPENDED',
  NOW() - INTERVAL '20 days',
  'Manutencao',
  NOW() - INTERVAL '150 days'
);

INSERT INTO users (id, tenant_id, email, password_hash, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440112', '550e8400-e29b-41d4-a716-446655440012', 'admin@api-teste.com.br', '$2b$12$hash', 'Admin API', '["Admin"]', 'ATIVO');

-- Livros para teste GET
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('livro-api-01', '550e8400-e29b-41d4-a716-446655440012', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW() - INTERVAL '60 days'),
('livro-api-02', '550e8400-e29b-41d4-a716-446655440012', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', NOW() - INTERVAL '50 days'),
('livro-api-03', '550e8400-e29b-41d4-a716-446655440012', 3, 'NOTAS', 'ATAS', 'ABERTO', NOW() - INTERVAL '40 days');
```

---

### Seed: tenant-with-3-active-users

```sql
-- seeds/tenant-with-3-active-users.sql
-- Para testes de invalidacao de sessoes

DELETE FROM users WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440002';
DELETE FROM tenants WHERE id = '550e8400-e29b-41d4-a716-446655440002';

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440002', 'Cartorio Sessoes Ativas', '22333444000102', 'ACTIVE', 'BASICO', NOW() - INTERVAL '120 days');

-- 3 usuarios
INSERT INTO users (id, tenant_id, email, password_hash, nome, roles, status) VALUES
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440002', 'user1@teste.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Usuario 1', '["Operador"]', 'ATIVO'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440002', 'user2@teste.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Usuario 2', '["Operador"]', 'ATIVO'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440002', 'user3@teste.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Usuario 3', '["Operador"]', 'ATIVO');

-- Super Admin
INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin) VALUES
('550e8400-e29b-41d4-a716-446655440100', 'superadmin@gednotarial.com.br', '$2b$12$hash', 'Super Admin', '["SuperAdmin"]', 'ATIVO', true)
ON CONFLICT (id) DO NOTHING;
```

---

### Seed: tenant-91-days-suspended

```sql
-- seeds/tenant-91-days-suspended.sql
-- Para testes de job de arquivamento

DELETE FROM tenants WHERE id = '550e8400-e29b-41d4-a716-446655440021';

INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, suspension_reason, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440021',
  'Tenant 91 Dias Elegivel',
  '77888999000107',
  'SUSPENDED',
  NOW() - INTERVAL '91 days',
  'Solicitacao do Cliente',
  NOW() - INTERVAL '365 days'
);

-- Super Admin
INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin) VALUES
('550e8400-e29b-41d4-a716-446655440100', 'superadmin@gednotarial.com.br', '$2b$12$hash', 'Super Admin', '["SuperAdmin"]', 'ATIVO', true)
ON CONFLICT (id) DO NOTHING;
```

---

## Fixtures Cypress

### cypress/fixtures/tenant-active.json

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "nome": "Cartorio Teste Suspensao",
  "cnpj": "11.222.333/0001-01",
  "status": "ACTIVE",
  "plano": "PREMIUM",
  "created_at": "2024-06-15T00:00:00Z",
  "active_users_count": 1,
  "storage_used_mb": 250,
  "documents_count": 150
}
```

---

### cypress/fixtures/tenant-suspended.json

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440010",
  "nome": "Cartorio Suspenso Teste",
  "cnpj": "44.555.666/0001-04",
  "status": "SUSPENDED",
  "plano": "BASICO",
  "suspended_at": "2025-11-01T10:00:00Z",
  "suspended_by": "550e8400-e29b-41d4-a716-446655440100",
  "suspension_reason": "Inadimplencia",
  "suspension_notes": "Pagamento em atraso ha 90 dias",
  "days_suspended": 30,
  "days_until_archival": 60,
  "created_at": "2024-06-01T00:00:00Z"
}
```

---

### cypress/fixtures/suspend-request.json

```json
{
  "reason": "Inadimplencia",
  "notes": "Pagamento em atraso ha 90 dias. Notificado em 01/09/2025."
}
```

---

### cypress/fixtures/livros.json

```json
[
  {
    "id": "livro-api-01",
    "tenant_id": "550e8400-e29b-41d4-a716-446655440012",
    "numero": 1,
    "competencia": "NOTAS",
    "tipo": "ESCRITURAS",
    "status": "ABERTO",
    "created_at": "2025-10-01T00:00:00Z"
  },
  {
    "id": "livro-api-02",
    "tenant_id": "550e8400-e29b-41d4-a716-446655440012",
    "numero": 2,
    "competencia": "NOTAS",
    "tipo": "PROCURACOES",
    "status": "ABERTO",
    "created_at": "2025-10-10T00:00:00Z"
  },
  {
    "id": "livro-api-03",
    "tenant_id": "550e8400-e29b-41d4-a716-446655440012",
    "numero": 3,
    "competencia": "NOTAS",
    "tipo": "ATAS",
    "status": "ABERTO",
    "created_at": "2025-10-20T00:00:00Z"
  }
]
```

---

## Scripts de Seed

### package.json (scripts)

```json
{
  "scripts": {
    "db:seed": "node scripts/seed.js",
    "db:teardown": "node scripts/teardown.js",
    "test:e2e": "cypress run",
    "test:e2e:open": "cypress open"
  }
}
```

---

### scripts/seed.js

```javascript
const { Pool } = require('pg');
const fs = require('fs');
const path = require('path');

const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://localhost/ged_test'
});

async function runSeed(seedName) {
  const seedPath = path.join(__dirname, '..', 'seeds', `${seedName}.sql`);

  if (!fs.existsSync(seedPath)) {
    console.error(`Seed file not found: ${seedPath}`);
    process.exit(1);
  }

  const sql = fs.readFileSync(seedPath, 'utf8');

  try {
    await pool.query(sql);
    console.log(`Seed ${seedName} executed successfully`);
  } catch (error) {
    console.error(`Error executing seed ${seedName}:`, error);
    process.exit(1);
  } finally {
    await pool.end();
  }
}

const seedName = process.argv[2];

if (!seedName) {
  console.error('Usage: npm run db:seed -- <seed-name>');
  process.exit(1);
}

runSeed(seedName);
```

---

### scripts/teardown.js

```javascript
const { Pool } = require('pg');

const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://localhost/ged_test'
});

async function teardown() {
  try {
    await pool.query('DELETE FROM livros WHERE tenant_id LIKE \'550e8400-e29b-41d4-a716%\'');
    await pool.query('DELETE FROM users WHERE tenant_id LIKE \'550e8400-e29b-41d4-a716%\' OR email LIKE \'%@teste%\'');
    await pool.query('DELETE FROM tenants WHERE id LIKE \'550e8400-e29b-41d4-a716%\'');
    await pool.query('DELETE FROM email_queue WHERE created_at > NOW() - INTERVAL \'1 hour\'');

    console.log('Teardown completed successfully');
  } catch (error) {
    console.error('Error during teardown:', error);
    process.exit(1);
  } finally {
    await pool.end();
  }
}

teardown();
```

---

## Configuracao Cypress

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    specPattern: 'cypress/e2e/**/*.cy.ts',
    supportFile: 'cypress/support/e2e.ts',
    video: true,
    screenshotOnRunFailure: true,
    viewportWidth: 1280,
    viewportHeight: 720,
    defaultCommandTimeout: 10000,
    requestTimeout: 10000,
    env: {
      DATABASE_URL: 'postgresql://localhost/ged_test',
      API_URL: 'http://localhost:4000'
    },
    setupNodeEvents(on, config) {
      // Importar tasks
      require('./cypress/plugins/index')(on, config);
      return config;
    }
  }
});
```

---

## Matriz de Rastreabilidade

| Seed/Fixture | Usado em TC | Proposito |
|--------------|-------------|-----------|
| tenants-active | TC-E2E-01 | Tenant para suspensao |
| tenant-suspended | TC-E2E-02 | Tenant para reativacao |
| tenant-suspended-with-user | TC-E2E-03 | Bloqueio de login |
| tenant-suspended-with-data | TC-E2E-04 | APIs durante suspensao |
| tenant-with-3-active-users | TC-E2E-05 | Invalidacao de sessoes |
| tenant-91-days-suspended | TC-E2E-07 | Job de arquivamento |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
