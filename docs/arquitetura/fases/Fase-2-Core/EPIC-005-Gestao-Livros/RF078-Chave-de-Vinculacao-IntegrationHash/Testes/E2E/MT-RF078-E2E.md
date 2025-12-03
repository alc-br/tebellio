# Massa de Teste E2E - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**TC Relacionado:** TC-RF078-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios de Teste | 2 | MT-E2E-USER-01, MT-E2E-USER-02 |
| Tipos de Livro | 2 | MT-E2E-TIPO-01, MT-E2E-TIPO-02 |
| Series | 2 | MT-E2E-SERIE-01, MT-E2E-SERIE-02 |
| Livros Pre-existentes | 2 | MT-E2E-LIVRO-01, MT-E2E-LIVRO-SEM-HASH |
| Configuracoes de Webhook | 1 | MT-E2E-WEBHOOK-MOCK |
| Scripts de Setup | 1 | MT-E2E-SETUP-SCRIPT |

---

## Usuarios de Teste

### MT-E2E-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Tenant** | Cartorio A (uuid-tenant-a) |
| **Roles** | Admin, Operador |
| **Status** | ATIVO |

#### Script de Login (Cypress)

```typescript
// cypress/support/commands.ts
Cypress.Commands.add('loginTenantA', () => {
  cy.session('tenant-a-session', () => {
    cy.visit('/login');
    cy.get('[name="email"]').type('admin@cartorio-a.com.br');
    cy.get('[name="password"]').type('Admin@123');
    cy.contains('button', 'Entrar').click();
    cy.url().should('include', '/dashboard');
  });
});
```

---

### MT-E2E-USER-02 - Admin Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Tenant** | Cartorio B (uuid-tenant-b) |
| **Roles** | Admin |
| **Status** | ATIVO |

#### Script de Login

```typescript
Cypress.Commands.add('loginTenantB', () => {
  cy.session('tenant-b-session', () => {
    cy.visit('/login');
    cy.get('[name="email"]').type('admin@cartorio-b.com.br');
    cy.get('[name="password"]').type('Admin@123');
    cy.contains('button', 'Entrar').click();
    cy.url().should('include', '/dashboard');
  });
});
```

---

## Tipos de Livro

### MT-E2E-TIPO-01 - Livro A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-01 |
| **UUID** | uuid-tipo-01 |
| **Nome** | Livro A |
| **Competencia** | NOTAS |
| **Status** | ATIVO |

#### SQL de Setup

```sql
INSERT INTO tipos_livro (id, nome, competencia, status)
VALUES ('uuid-tipo-01', 'Livro A', 'NOTAS', 'ATIVO')
ON CONFLICT (id) DO NOTHING;
```

---

### MT-E2E-TIPO-02 - Livro B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-02 |
| **UUID** | uuid-tipo-02 |
| **Nome** | Livro B |
| **Competencia** | NOTAS |
| **Status** | ATIVO |

---

## Series

### MT-E2E-SERIE-01 - SEDE (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-01 |
| **UUID** | uuid-serie-01 |
| **Nome** | SEDE |
| **Tenant** | uuid-tenant-a |
| **Status** | ATIVA |

#### SQL de Setup

```sql
INSERT INTO series (id, tenant_id, nome, status)
VALUES ('uuid-serie-01', 'uuid-tenant-a', 'SEDE', 'ATIVA')
ON CONFLICT (id) DO NOTHING;
```

---

### MT-E2E-SERIE-02 - FILIAL (Tenant B)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-02 |
| **UUID** | uuid-serie-02 |
| **Nome** | FILIAL |
| **Tenant** | uuid-tenant-b |
| **Status** | ATIVA |

---

## Livros Pre-existentes

### MT-E2E-LIVRO-01 - Livro com Hash (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-01 |
| **UUID** | uuid-livro-01 |
| **Numero** | 001 |
| **Tipo** | MT-E2E-TIPO-01 |
| **Serie** | MT-E2E-SERIE-01 |
| **Tenant** | uuid-tenant-a |
| **Integration Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |
| **Status** | ABERTO |

#### SQL de Setup

```sql
INSERT INTO livros (
  id,
  tenant_id,
  tipo_livro_id,
  serie_id,
  numero,
  integration_hash,
  status,
  created_at
)
VALUES (
  'uuid-livro-01',
  'uuid-tenant-a',
  'uuid-tipo-01',
  'uuid-serie-01',
  '001',
  'a1b2c3d4-e5f6-4789-a012-345678901234',
  'ABERTO',
  NOW()
)
ON CONFLICT (id) DO UPDATE
SET integration_hash = EXCLUDED.integration_hash;
```

---

### MT-E2E-LIVRO-SEM-HASH - Livro SEM Hash (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-SEM-HASH |
| **UUID** | uuid-livro-sem-hash |
| **Numero** | 099 |
| **Tipo** | MT-E2E-TIPO-01 |
| **Serie** | MT-E2E-SERIE-01 |
| **Tenant** | uuid-tenant-a |
| **Integration Hash** | NULL |
| **Status** | ABERTO |
| **Uso** | Teste de adicao de hash a livro existente |

#### SQL de Setup

```sql
INSERT INTO livros (
  id,
  tenant_id,
  tipo_livro_id,
  serie_id,
  numero,
  integration_hash,
  status,
  created_at
)
VALUES (
  'uuid-livro-sem-hash',
  'uuid-tenant-a',
  'uuid-tipo-01',
  'uuid-serie-01',
  '099',
  NULL,
  'ABERTO',
  NOW()
)
ON CONFLICT (id) DO UPDATE
SET integration_hash = NULL;
```

---

## Configuracoes de Webhook

### MT-E2E-WEBHOOK-MOCK - Mock de Webhook Externo

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-WEBHOOK-MOCK |
| **URL** | http://localhost:3001/webhooks/test |
| **Evento** | ato.created |
| **Metodo** | POST |
| **Headers** | Content-Type: application/json |

#### Servidor Mock (Express)

```typescript
// cypress/support/webhook-server.ts
import express from 'express';

const app = express();
app.use(express.json());

const webhookLogs: any[] = [];

app.post('/webhooks/test', (req, res) => {
  webhookLogs.push({
    timestamp: new Date(),
    body: req.body,
  });

  console.log('Webhook recebido:', req.body);

  res.status(200).json({ success: true });
});

app.get('/webhooks/logs', (req, res) => {
  res.json(webhookLogs);
});

app.delete('/webhooks/logs', (req, res) => {
  webhookLogs.length = 0;
  res.json({ success: true });
});

export const startWebhookServer = () => {
  return app.listen(3001, () => {
    console.log('Webhook mock server rodando na porta 3001');
  });
};
```

#### Task Cypress

```typescript
// cypress.config.ts
import { defineConfig } from 'cypress';
import { startWebhookServer } from './cypress/support/webhook-server';

let webhookServer: any;

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      // Iniciar servidor de webhook
      on('before:run', () => {
        webhookServer = startWebhookServer();
      });

      on('after:run', () => {
        if (webhookServer) {
          webhookServer.close();
        }
      });

      // Task para verificar logs de webhook
      on('task', {
        getWebhookLogs() {
          return fetch('http://localhost:3001/webhooks/logs')
            .then((res) => res.json());
        },
        clearWebhookLogs() {
          return fetch('http://localhost:3001/webhooks/logs', { method: 'DELETE' })
            .then((res) => res.json());
        },
      });

      return config;
    },
  },
});
```

---

## Scripts de Setup

### MT-E2E-SETUP-SCRIPT - Script Completo de Setup

#### SQL Setup

```sql
-- ================================================
-- MASSA DE TESTE E2E - RF078
-- ================================================

-- Limpar dados de teste anteriores
DELETE FROM livros WHERE id IN ('uuid-livro-01', 'uuid-livro-sem-hash');
DELETE FROM series WHERE id IN ('uuid-serie-01', 'uuid-serie-02');
DELETE FROM tipos_livro WHERE id IN ('uuid-tipo-01', 'uuid-tipo-02');
DELETE FROM users WHERE email IN ('admin@cartorio-a.com.br', 'admin@cartorio-b.com.br');
DELETE FROM tenants WHERE id IN ('uuid-tenant-a', 'uuid-tenant-b');

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano) VALUES
('uuid-tenant-a', 'Cartorio A - Teste E2E', '11111111000101', 'ATIVO', 'PREMIUM'),
('uuid-tenant-b', 'Cartorio B - Teste E2E', '22222222000102', 'ATIVO', 'BASICO');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles) VALUES
('uuid-user-a', 'uuid-tenant-a', 'admin@cartorio-a.com.br', '$2b$12$hash...', 'Admin Tenant A', 'ATIVO', '["Admin", "Operador"]'),
('uuid-user-b', 'uuid-tenant-b', 'admin@cartorio-b.com.br', '$2b$12$hash...', 'Admin Tenant B', 'ATIVO', '["Admin"]');

-- ================================================
-- TIPOS DE LIVRO
-- ================================================

INSERT INTO tipos_livro (id, nome, competencia, status) VALUES
('uuid-tipo-01', 'Livro A', 'NOTAS', 'ATIVO'),
('uuid-tipo-02', 'Livro B', 'NOTAS', 'ATIVO');

-- ================================================
-- SERIES
-- ================================================

INSERT INTO series (id, tenant_id, nome, status) VALUES
('uuid-serie-01', 'uuid-tenant-a', 'SEDE', 'ATIVA'),
('uuid-serie-02', 'uuid-tenant-b', 'FILIAL', 'ATIVA');

-- ================================================
-- LIVROS
-- ================================================

INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at) VALUES
('uuid-livro-01', 'uuid-tenant-a', 'uuid-tipo-01', 'uuid-serie-01', '001', 'a1b2c3d4-e5f6-4789-a012-345678901234', 'ABERTO', NOW()),
('uuid-livro-sem-hash', 'uuid-tenant-a', 'uuid-tipo-01', 'uuid-serie-01', '099', NULL, 'ABERTO', NOW());

-- ================================================
-- FIM DO SETUP
-- ================================================
```

#### Cypress Task

```typescript
// cypress/support/e2e.ts
import { defineConfig } from 'cypress';
import { Client } from 'pg';

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      on('task', {
        async dbSetup() {
          const client = new Client({
            host: 'localhost',
            port: 5432,
            database: 'ged_test',
            user: 'postgres',
            password: 'postgres',
          });

          await client.connect();

          const setupSQL = `
            -- SQL de setup aqui (ver acima)
          `;

          await client.query(setupSQL);
          await client.end();

          return null;
        },

        async dbQuery({ query, params = [] }) {
          const client = new Client({
            host: 'localhost',
            port: 5432,
            database: 'ged_test',
            user: 'postgres',
            password: 'postgres',
          });

          await client.connect();
          const result = await client.query(query, params);
          await client.end();

          return result;
        },

        async dbTeardown() {
          const client = new Client({
            host: 'localhost',
            port: 5432,
            database: 'ged_test',
            user: 'postgres',
            password: 'postgres',
          });

          await client.connect();

          const teardownSQL = `
            DELETE FROM livros WHERE tenant_id IN ('uuid-tenant-a', 'uuid-tenant-b');
            DELETE FROM series WHERE tenant_id IN ('uuid-tenant-a', 'uuid-tenant-b');
            DELETE FROM tipos_livro WHERE id IN ('uuid-tipo-01', 'uuid-tipo-02');
            DELETE FROM users WHERE tenant_id IN ('uuid-tenant-a', 'uuid-tenant-b');
            DELETE FROM tenants WHERE id IN ('uuid-tenant-a', 'uuid-tenant-b');
          `;

          await client.query(teardownSQL);
          await client.end();

          return null;
        },
      });

      return config;
    },
  },
});
```

---

## Comandos Customizados Cypress

### Login Commands

```typescript
// cypress/support/commands.ts
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>;
      loginTenantA(): Chainable<void>;
      loginTenantB(): Chainable<void>;
      logout(): Chainable<void>;
    }
  }
}

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('[name="email"]').type(email);
    cy.get('[name="password"]').type(password);
    cy.contains('button', 'Entrar').click();
    cy.url().should('include', '/dashboard');
  });
});

Cypress.Commands.add('logout', () => {
  cy.visit('/dashboard');
  cy.get('[data-testid="user-menu"]').click();
  cy.contains('Sair').click();
  cy.url().should('include', '/login');
});
```

---

## Fixtures

### fixture-livro-form.json

```json
{
  "livroComHash": {
    "numero": "100",
    "tipo_livro_id": "uuid-tipo-01",
    "serie_id": "uuid-serie-01",
    "integration_hash": "c3d4e5f6-a7b8-4901-c234-567890123456"
  },
  "livroSemHash": {
    "numero": "101",
    "tipo_livro_id": "uuid-tipo-02",
    "serie_id": "uuid-serie-02"
  }
}
```

---

## Hooks de Teste

### Before/After Hooks

```typescript
// cypress/e2e/rf078-integration-hash.cy.ts
describe('RF078 - Integration Hash E2E', () => {
  before(() => {
    // Setup do banco
    cy.task('dbSetup');

    // Limpar logs de webhook
    cy.task('clearWebhookLogs');
  });

  beforeEach(() => {
    // Login antes de cada teste
    cy.loginTenantA();
  });

  after(() => {
    // Teardown do banco
    cy.task('dbTeardown');
  });

  // Testes aqui...
});
```

---

## Variaveis de Ambiente

### cypress.env.json

```json
{
  "API_URL": "http://localhost:3000",
  "DB_HOST": "localhost",
  "DB_PORT": 5432,
  "DB_NAME": "ged_test",
  "DB_USER": "postgres",
  "DB_PASSWORD": "postgres",
  "WEBHOOK_URL": "http://localhost:3001/webhooks/test",
  "INTEGRATION_TOKEN": "Bearer test-integration-token-12345"
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-09 | Usuario principal Tenant A |
| MT-E2E-USER-02 | TC-E2E-10 | Usuario Tenant B (cross-tenant) |
| MT-E2E-TIPO-01 | TC-E2E-01, TC-E2E-04 | Tipo de livro para testes |
| MT-E2E-SERIE-01 | TC-E2E-01, TC-E2E-04 | Serie para Tenant A |
| MT-E2E-LIVRO-01 | TC-E2E-03, TC-E2E-06, TC-E2E-07 | Livro com hash para busca |
| MT-E2E-LIVRO-SEM-HASH | TC-E2E-04 | Livro sem hash para atualizacao |
| MT-E2E-WEBHOOK-MOCK | TC-E2E-06 | Mock de webhook externo |
| MT-E2E-SETUP-SCRIPT | Todos | Setup geral do ambiente |

---

## Checklist de Pre-Teste

- [ ] Banco de dados de teste configurado
- [ ] Servidor de webhook mockado rodando
- [ ] Variaveis de ambiente configuradas
- [ ] Usuarios de teste criados
- [ ] Tipos de livro e series cadastrados
- [ ] Livros de massa pre-existentes criados
- [ ] Cypress instalado e configurado
- [ ] Tasks de banco de dados funcionando

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
