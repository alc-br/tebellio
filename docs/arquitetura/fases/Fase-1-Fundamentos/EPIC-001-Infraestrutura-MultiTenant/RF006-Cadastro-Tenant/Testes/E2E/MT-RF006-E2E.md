# Massa de Teste E2E - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**TC Relacionado:** TC-RF006-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Super Admins | 2 | MT-E2E-SUPER-01, MT-E2E-SUPER-02 |
| Tenants Criados | 3 | MT-E2E-TENANT-01, MT-E2E-TENANT-02, MT-E2E-TENANT-03 |
| Usuarios Comuns | 1 | MT-E2E-USER-COMUM |
| Tokens de Ativacao | 2 | Valido, Expirado |
| Formularios | 2 | Valido, Invalido |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Nao ha mocks. Ambiente de staging/test com dados pre-populados.
> Scripts de seed/reset garantem estado consistente antes dos testes.

---

## Super Admins E2E

### MT-E2E-SUPER-01 - Super Admin Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SUPER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | SUPER (tenant especial) |
| **Email** | super@admin.com |
| **Senha** | Admin@123 |
| **Nome** | Super Administrador |
| **Roles** | ["SuperAdmin"] |
| **Status** | ATIVO |

**Uso:** Testes de criacao, edicao, visualizacao de tenants

---

### MT-E2E-SUPER-02 - Super Admin Secundario

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SUPER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Tenant** | SUPER |
| **Email** | super2@admin.com |
| **Senha** | Admin@123 |
| **Nome** | Super Admin Secundario |
| **Roles** | ["SuperAdmin"] |
| **Status** | ATIVO |

**Uso:** Testes de conflito de edicao, auditoria

---

## Usuario Comum (Nao Super Admin)

### MT-E2E-USER-COMUM - Usuario sem permissoes

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-COMUM |
| **UUID** | 550e8400-e29b-41d4-a716-446655440210 |
| **Tenant** | MT-E2E-TENANT-02 (Ativo) |
| **Email** | user@comum.com |
| **Senha** | User@123 |
| **Nome** | Usuario Comum |
| **Roles** | ["Operador"] |
| **Status** | ATIVO |

**Uso:** Testes de seguranca, bloqueio de acesso

---

## Tenants E2E

### MT-E2E-TENANT-01 - Tenant Pendente

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440301 |
| **CNS** | CNS-E2E-001 |
| **CNPJ** | 12345678000101 |
| **Razao Social** | Cartorio E2E 1o Oficio de Notas |
| **Nome Fantasia** | Cartorio E2E 1o Oficio |
| **Email** | admin@cartorioe2e01.com.br |
| **Telefone** | 11987654321 |
| **CEP** | 01310100 |
| **Logradouro** | Avenida Paulista |
| **Numero** | 1000 |
| **Complemento** | Sala 100 |
| **Bairro** | Bela Vista |
| **Cidade** | Sao Paulo |
| **UF** | SP |
| **Plano** | PROFESSIONAL |
| **Max Storage** | 500 GB |
| **Max Users** | 20 |
| **Storage Used** | 0 GB |
| **Users Count** | 0 |
| **Status** | PENDING |
| **Activation Token** | token-valido-123abc |
| **Token Expires At** | NOW() + INTERVAL '48 hours' |
| **Created At** | 2025-11-01T10:00:00Z |

**Uso:** Testes de ativacao, reenvio de email

---

### MT-E2E-TENANT-02 - Tenant Ativo

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440302 |
| **CNS** | CNS-E2E-002 |
| **CNPJ** | 98765432000199 |
| **Razao Social** | Cartorio E2E 2o Oficio de Notas |
| **Email** | admin@cartorioe2e02.com.br |
| **Plano** | BASIC |
| **Max Storage** | 100 GB |
| **Max Users** | 5 |
| **Storage Used** | 30 GB |
| **Users Count** | 3 |
| **Status** | ACTIVE |
| **Activation Token** | NULL |
| **Created At** | 2025-11-05T14:30:00Z |

**Uso:** Testes de visualizacao, edicao, validacao de duplicacao

---

### MT-E2E-TENANT-03 - Tenant Professional com Uso Alto

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440303 |
| **CNS** | CNS-E2E-003 |
| **CNPJ** | 11122233000144 |
| **Razao Social** | Cartorio E2E de Registro Civil |
| **Email** | admin@cartorioe2e03.com.br |
| **Plano** | PROFESSIONAL |
| **Max Storage** | 500 GB |
| **Max Users** | 20 |
| **Storage Used** | 425 GB |
| **Storage Percentage** | 85% |
| **Users Count** | 15 |
| **Status** | ACTIVE |
| **Created At** | 2025-11-10T09:15:00Z |

**Uso:** Testes de downgrade bloqueado, indicadores de uso

---

## Tokens de Ativacao

### Token Valido

```
token: token-valido-123abc
tenant_id: 550e8400-e29b-41d4-a716-446655440301
expires_at: NOW() + INTERVAL '48 hours'
used: false
```

**Uso:** Testes de ativacao bem-sucedida

---

### Token Expirado

```
token: token-expirado-xyz789
tenant_id: 550e8400-e29b-41d4-a716-446655440304
expires_at: NOW() - INTERVAL '72 hours'
used: false
```

**Uso:** Teste de bloqueio de token expirado

---

## Formularios de Teste

### MT-E2E-FORM-VALID - Formulario valido completo

```typescript
export const formDataValid = {
  cnpj: '12345678000101',
  razao_social: 'Cartorio E2E Test',
  nome_fantasia: 'Cartorio E2E',
  cns: 'CNS-E2E-001',
  email: 'admin@cartorioe2e.com.br',
  telefone: '11987654321',
  cep: '01310100',
  logradouro: 'Avenida Paulista',
  numero: '1000',
  complemento: 'Sala 100',
  bairro: 'Bela Vista',
  cidade: 'Sao Paulo',
  uf: 'SP',
  plano: 'PROFESSIONAL',
  observacoes: 'Tenant criado para testes E2E'
};
```

---

### MT-E2E-FORM-MINIMAL - Apenas campos obrigatorios

```typescript
export const formDataMinimal = {
  cnpj: '12345678000101',
  razao_social: 'Cartorio E2E Minimal',
  cns: 'CNS-E2E-MIN',
  email: 'minimal@cartorioe2e.com.br',
  cep: '01310100',
  logradouro: 'Avenida Paulista',
  numero: '1000',
  bairro: 'Bela Vista',
  cidade: 'Sao Paulo',
  uf: 'SP',
  plano: 'BASIC'
};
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

Cypress.Commands.add('logout', () => {
  cy.get('[data-testid="user-menu"]').click();
  cy.get('[data-testid="logout-button"]').click();
  cy.url().should('include', '/login');
});

// Tipagem
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>;
      logout(): Chainable<void>;
    }
  }
}
```

---

### DB Query Command

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('dbQuery', (query: string, values?: any[]) => {
  return cy.task('db:query', { query, values });
});

// Tipagem
declare global {
  namespace Cypress {
    interface Chainable {
      dbQuery(query: string, values?: any[]): Chainable<any>;
    }
  }
}
```

---

### Plugin de Banco de Dados

```typescript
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
      const fs = require('fs');
      const seedScript = fs.readFileSync('./cypress/fixtures/seed-e2e.sql', 'utf8');
      const client = await pool.connect();
      try {
        await client.query(seedScript);
        return { success: true };
      } finally {
        client.release();
      }
    },
    'db:reset': async () => {
      const client = await pool.connect();
      try {
        // Limpar dados de teste
        await client.query(`
          DELETE FROM users WHERE tenant_id IN (
            SELECT id FROM tenants WHERE cns LIKE 'CNS-E2E-%'
          );
          DELETE FROM tenants WHERE cns LIKE 'CNS-E2E-%';
        `);
        return { success: true };
      } finally {
        client.release();
      }
    }
  });

  return config;
};
```

---

## Scripts de Seed

### seed-e2e.sql

```sql
-- ================================================
-- SEED E2E - RF006 - Cadastro de Tenant
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM users WHERE tenant_id IN (
  SELECT id FROM tenants WHERE cns LIKE 'CNS-E2E-%'
);
DELETE FROM tenants WHERE cns LIKE 'CNS-E2E-%';

-- Limpar Super Admins de teste
DELETE FROM users WHERE email LIKE 'super%@admin.com';

-- ================================================
-- SUPER ADMINS
-- ================================================

-- Tenant SUPER (especial para Super Admins)
INSERT INTO tenants (id, cns, razao_social, cnpj, status, plano, created_at)
VALUES ('550e8400-e29b-41d4-a716-446655440100', 'SUPER', 'Sistema - Super Admin', '00000000000000', 'ACTIVE', 'ENTERPRISE', NOW())
ON CONFLICT (id) DO NOTHING;

-- Super Admin 1
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
(
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440100',
  'super@admin.com',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeOwLeowLeow', -- Admin@123
  'Super Administrador',
  'ATIVO',
  '["SuperAdmin"]',
  NOW()
);

-- Super Admin 2
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
(
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440100',
  'super2@admin.com',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeOwLeowLeow', -- Admin@123
  'Super Admin Secundario',
  'ATIVO',
  '["SuperAdmin"]',
  NOW()
);

-- ================================================
-- TENANTS - E2E
-- ================================================

-- Tenant 1: PENDING (para testes de ativacao)
INSERT INTO tenants (
  id, cns, cnpj, razao_social, nome_fantasia, email, telefone,
  cep, logradouro, numero, complemento, bairro, cidade, uf,
  plano, max_storage, max_users, storage_used, users_count, status,
  activation_token, token_expires_at, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440301',
  'CNS-E2E-001',
  '12345678000101',
  'Cartorio E2E 1o Oficio de Notas',
  'Cartorio E2E 1o Oficio',
  'admin@cartorioe2e01.com.br',
  '11987654321',
  '01310100',
  'Avenida Paulista',
  '1000',
  'Sala 100',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  500,
  20,
  0,
  0,
  'PENDING',
  'token-valido-123abc',
  NOW() + INTERVAL '48 hours',
  NOW()
);

-- Tenant 2: ACTIVE (para testes de visualizacao/edicao)
INSERT INTO tenants (
  id, cns, cnpj, razao_social, email,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, max_storage, max_users, storage_used, users_count, status,
  activation_token, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440302',
  'CNS-E2E-002',
  '98765432000199',
  'Cartorio E2E 2o Oficio de Notas',
  'admin@cartorioe2e02.com.br',
  '01310100',
  'Avenida Paulista',
  '2000',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'BASIC',
  100,
  5,
  30,
  3,
  'ACTIVE',
  NULL,
  NOW() - INTERVAL '10 days'
);

-- Usuario Admin do Tenant 2 (para testes de seguranca)
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
(
  '550e8400-e29b-41d4-a716-446655440210',
  '550e8400-e29b-41d4-a716-446655440302',
  'user@comum.com',
  '$2b$12$UserHashUserHashUserHashUserHashUserHashUser', -- User@123
  'Usuario Comum',
  'ATIVO',
  '["Operador"]',
  NOW()
);

-- Tenant 3: ACTIVE com uso alto (para testes de downgrade)
INSERT INTO tenants (
  id, cns, cnpj, razao_social, email,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, max_storage, max_users, storage_used, users_count, status,
  activation_token, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440303',
  'CNS-E2E-003',
  '11122233000144',
  'Cartorio E2E de Registro Civil',
  'admin@cartorioe2e03.com.br',
  '01310100',
  'Avenida Paulista',
  '3000',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'PROFESSIONAL',
  500,
  20,
  425,
  15,
  'ACTIVE',
  NULL,
  NOW() - INTERVAL '20 days'
);

-- ================================================
-- TOKEN EXPIRADO (para testes)
-- ================================================

-- Tenant com token expirado
INSERT INTO tenants (
  id, cns, cnpj, razao_social, email,
  cep, logradouro, numero, bairro, cidade, uf,
  plano, max_storage, max_users, storage_used, users_count, status,
  activation_token, token_expires_at, created_at
) VALUES (
  '550e8400-e29b-41d4-a716-446655440304',
  'CNS-E2E-EXPIRED',
  '44455566000177',
  'Cartorio E2E Token Expirado',
  'expired@cartorioe2e.com.br',
  '01310100',
  'Avenida Paulista',
  '4000',
  'Bela Vista',
  'Sao Paulo',
  'SP',
  'BASIC',
  100,
  5,
  0,
  0,
  'PENDING',
  'token-expirado-xyz789',
  NOW() - INTERVAL '72 hours', -- Expirado ha 72 horas
  NOW() - INTERVAL '80 hours'
);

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
    baseUrl: 'http://localhost:3000',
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
      require('./cypress/plugins')(on, config);
      return config;
    }
  }
});
```

---

### package.json Scripts

```json
{
  "scripts": {
    "cypress:open": "cypress open",
    "cypress:run": "cypress run",
    "test:e2e": "npm run db:seed && cypress run",
    "test:e2e:ci": "start-server-and-test start http://localhost:3000 test:e2e",
    "db:seed": "node cypress/scripts/seed.js",
    "db:reset": "node cypress/scripts/reset.js"
  }
}
```

---

### Script de Seed (Node.js)

```javascript
// cypress/scripts/seed.js

const { Pool } = require('pg');
const fs = require('fs');

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: process.env.DB_PORT || 5432,
  database: process.env.DB_NAME || 'ged_test',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'postgres'
});

async function seed() {
  const client = await pool.connect();

  try {
    console.log('🌱 Executando seed E2E para RF006...');

    const seedScript = fs.readFileSync('./cypress/fixtures/seed-e2e.sql', 'utf8');
    await client.query(seedScript);

    console.log('✅ Seed executado com sucesso!');

    // Verificar dados criados
    const result = await client.query(`
      SELECT COUNT(*) as count FROM tenants WHERE cns LIKE 'CNS-E2E-%'
    `);
    console.log(`📊 Total de tenants E2E: ${result.rows[0].count}`);

  } catch (error) {
    console.error('❌ Erro ao executar seed:', error);
    process.exit(1);
  } finally {
    client.release();
    await pool.end();
  }
}

seed();
```

---

## Fixtures

### tenants.json

```json
{
  "pending": {
    "id": "550e8400-e29b-41d4-a716-446655440301",
    "cns": "CNS-E2E-001",
    "cnpj": "12345678000101",
    "razao_social": "Cartorio E2E 1o Oficio de Notas",
    "email": "admin@cartorioe2e01.com.br",
    "status": "PENDING",
    "plano": "PROFESSIONAL",
    "activation_token": "token-valido-123abc"
  },
  "active": {
    "id": "550e8400-e29b-41d4-a716-446655440302",
    "cns": "CNS-E2E-002",
    "cnpj": "98765432000199",
    "razao_social": "Cartorio E2E 2o Oficio de Notas",
    "email": "admin@cartorioe2e02.com.br",
    "status": "ACTIVE",
    "plano": "BASIC"
  },
  "highUsage": {
    "id": "550e8400-e29b-41d4-a716-446655440303",
    "cns": "CNS-E2E-003",
    "cnpj": "11122233000144",
    "razao_social": "Cartorio E2E de Registro Civil",
    "email": "admin@cartorioe2e03.com.br",
    "status": "ACTIVE",
    "plano": "PROFESSIONAL",
    "users_count": 15,
    "max_users": 20
  }
}
```

---

### usuarios.json

```json
{
  "superAdmin": {
    "email": "super@admin.com",
    "password": "Admin@123",
    "nome": "Super Administrador",
    "roles": ["SuperAdmin"]
  },
  "userComum": {
    "email": "user@comum.com",
    "password": "User@123",
    "nome": "Usuario Comum",
    "roles": ["Operador"]
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-SUPER-01 | TC-E2E-01 a TC-E2E-12 | Super Admin principal |
| MT-E2E-SUPER-02 | Testes de auditoria | Super Admin secundario |
| MT-E2E-USER-COMUM | TC-E2E-12 | Usuario sem permissoes |
| MT-E2E-TENANT-01 | TC-E2E-03, TC-E2E-05, TC-E2E-06 | Tenant pendente |
| MT-E2E-TENANT-02 | TC-E2E-04, TC-E2E-07 | Tenant ativo |
| MT-E2E-TENANT-03 | TC-E2E-08 | Tenant com uso alto |
| MT-E2E-FORM-VALID | TC-E2E-02, TC-E2E-09 | Formulario valido |
| token-valido-123abc | TC-E2E-05 | Ativacao bem-sucedida |
| token-expirado-xyz789 | Teste de token expirado | Token expirado |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados acessivel
- [ ] Seed executado com sucesso
- [ ] Super Admins criados
- [ ] 3 Tenants criados (1 PENDING, 2 ACTIVE)
- [ ] Usuario comum criado
- [ ] Tokens de ativacao gerados
- [ ] Conexao com banco funcionando
- [ ] API rodando e respondendo
- [ ] Email service configurado (ou mockado)

---

## Comandos Uteis

```bash
# Resetar banco
npm run db:reset

# Executar seed
npm run db:seed

# Verificar dados
psql -U postgres -d ged_test -c "SELECT cns, status FROM tenants WHERE cns LIKE 'CNS-E2E-%'"

# Abrir Cypress
npm run cypress:open

# Executar testes E2E
npm run test:e2e

# Executar no CI
npm run test:e2e:ci
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
