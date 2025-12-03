# Massa de Teste E2E - RF050

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** Seeds & Fixtures para Cypress
**Status:** Em Desenvolvimento

---

## Índice

1. [Database Seeds](#database-seeds)
2. [Fixtures JSON](#fixtures-json)
3. [Factory Functions](#factory-functions)
4. [Custom Tasks](#custom-tasks)
5. [Mock Data Generators](#mock-data-generators)

---

## Database Seeds

### Main Seed File

```typescript
// cypress/support/db-seed.ts
import { Pool } from 'pg';
import { v4 as uuidv4 } from 'uuid';
import * as bcrypt from 'bcryptjs';

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: Number(process.env.DB_PORT) || 5432,
  database: process.env.DB_NAME || 'ged_test',
  user: process.env.DB_USER || 'test',
  password: process.env.DB_PASSWORD || 'test',
});

// IDs fixos para uso nos testes
export const SEED_IDS = {
  TENANT_A: '123e4567-e89b-12d3-a456-426614174000',
  TENANT_B: '223e4567-e89b-12d3-a456-426614174000',
  ADMIN_USER: '789e4567-e89b-12d3-a456-426614174111',
  REGULAR_USER: '789e4567-e89b-12d3-a456-426614174112',
  EDITOR_USER: '789e4567-e89b-12d3-a456-426614174113',
  SYSTEM_USER: '00000000-0000-0000-0000-000000000000',
  LIVRO_1: '550e8400-e29b-41d4-a716-446655440001',
  LIVRO_2: '550e8400-e29b-41d4-a716-446655440002',
  ATO_1: '660e8400-e29b-41d4-a716-446655440001',
};

export async function seedDatabase(): Promise<void> {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // Desabilitar triggers temporariamente
    await client.query(
      'ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_delete'
    );

    // Limpar tabelas
    await client.query('TRUNCATE TABLE audit_logs CASCADE');
    await client.query('TRUNCATE TABLE documentos CASCADE');
    await client.query('TRUNCATE TABLE atos CASCADE');
    await client.query('TRUNCATE TABLE livros CASCADE');
    await client.query('TRUNCATE TABLE users CASCADE');
    await client.query('TRUNCATE TABLE tenants CASCADE');

    // Reabilitar triggers
    await client.query(
      'ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_delete'
    );

    // Seed tenants
    await seedTenants(client);

    // Seed users
    await seedUsers(client);

    // Seed livros
    await seedLivros(client);

    // Seed atos
    await seedAtos(client);

    await client.query('COMMIT');

    console.log('✅ Database seeded successfully');
  } catch (error) {
    await client.query('ROLLBACK');
    console.error('❌ Error seeding database:', error);
    throw error;
  } finally {
    client.release();
  }
}

async function seedTenants(client: any): Promise<void> {
  await client.query(`
    INSERT INTO tenants (id, name, slug, status, created_at, updated_at)
    VALUES
      (
        '${SEED_IDS.TENANT_A}',
        'Tenant A - Prefeitura São Paulo',
        'tenant-a',
        'ACTIVE',
        NOW() - INTERVAL '2 years',
        NOW()
      ),
      (
        '${SEED_IDS.TENANT_B}',
        'Tenant B - Prefeitura Rio',
        'tenant-b',
        'ACTIVE',
        NOW() - INTERVAL '1 year',
        NOW()
      )
  `);
}

async function seedUsers(client: any): Promise<void> {
  const passwordHash = await bcrypt.hash('senha123', 10);

  await client.query(`
    INSERT INTO users (
      id, tenant_id, email, name, password_hash, role, status, created_at, updated_at
    )
    VALUES
      (
        '${SEED_IDS.ADMIN_USER}',
        '${SEED_IDS.TENANT_A}',
        'admin@example.com',
        'Admin User',
        '${passwordHash}',
        'ADMIN',
        'ACTIVE',
        NOW() - INTERVAL '1 year',
        NOW()
      ),
      (
        '${SEED_IDS.REGULAR_USER}',
        '${SEED_IDS.TENANT_A}',
        'user@example.com',
        'Regular User',
        '${passwordHash}',
        'USER',
        'ACTIVE',
        NOW() - INTERVAL '6 months',
        NOW()
      ),
      (
        '${SEED_IDS.EDITOR_USER}',
        '${SEED_IDS.TENANT_A}',
        'editor@example.com',
        'Editor User',
        '${passwordHash}',
        'EDITOR',
        'ACTIVE',
        NOW() - INTERVAL '3 months',
        NOW()
      ),
      (
        '${SEED_IDS.SYSTEM_USER}',
        NULL,
        'system@ged.com',
        'SYSTEM',
        NULL,
        'SYSTEM',
        'ACTIVE',
        NOW() - INTERVAL '2 years',
        NOW()
      )
  `);
}

async function seedLivros(client: any): Promise<void> {
  await client.query(`
    INSERT INTO livros (
      id, tenant_id, nome, numero, status, data_abertura, created_at, updated_at
    )
    VALUES
      (
        '${SEED_IDS.LIVRO_1}',
        '${SEED_IDS.TENANT_A}',
        'Livro de Notas 1',
        1,
        'ABERTO',
        '2025-01-01',
        NOW() - INTERVAL '6 months',
        NOW() - INTERVAL '6 months'
      ),
      (
        '${SEED_IDS.LIVRO_2}',
        '${SEED_IDS.TENANT_A}',
        'Livro de Atas 1',
        2,
        'EM_USO',
        '2025-02-01',
        NOW() - INTERVAL '4 months',
        NOW() - INTERVAL '4 months'
      )
  `);
}

async function seedAtos(client: any): Promise<void> {
  await client.query(`
    INSERT INTO atos (
      id, tenant_id, livro_id, tipo, numero, ano, data, ementa, created_at, updated_at
    )
    VALUES
      (
        '${SEED_IDS.ATO_1}',
        '${SEED_IDS.TENANT_A}',
        '${SEED_IDS.LIVRO_1}',
        'PORTARIA',
        1,
        2025,
        '2025-01-15',
        'Nomeia comissão de licitação',
        NOW() - INTERVAL '5 months',
        NOW() - INTERVAL '5 months'
      )
  `);
}

export async function cleanDatabase(): Promise<void> {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    // Desabilitar triggers
    await client.query(
      'ALTER TABLE audit_logs DISABLE TRIGGER trigger_prevent_audit_log_delete'
    );

    // Limpar apenas dados transientes (manter estrutura)
    await client.query('TRUNCATE TABLE audit_logs CASCADE');
    await client.query('DELETE FROM livros WHERE id NOT IN ($1, $2)', [
      SEED_IDS.LIVRO_1,
      SEED_IDS.LIVRO_2,
    ]);
    await client.query('DELETE FROM atos WHERE id != $1', [SEED_IDS.ATO_1]);

    // Reabilitar triggers
    await client.query(
      'ALTER TABLE audit_logs ENABLE TRIGGER trigger_prevent_audit_log_delete'
    );

    await client.query('COMMIT');

    console.log('✅ Database cleaned');
  } catch (error) {
    await client.query('ROLLBACK');
    console.error('❌ Error cleaning database:', error);
    throw error;
  } finally {
    client.release();
  }
}

export async function seedAuditLogs(count: number = 50): Promise<void> {
  const client = await pool.connect();

  try {
    await client.query('BEGIN');

    const actions = ['CREATE', 'READ', 'UPDATE', 'DELETE'];
    const resourceTypes = ['livro', 'ato', 'documento'];
    const statuses = ['SUCCESS', 'ERROR', 'DENIED'];

    for (let i = 0; i < count; i++) {
      const action = actions[Math.floor(Math.random() * actions.length)];
      const resourceType =
        resourceTypes[Math.floor(Math.random() * resourceTypes.length)];
      const status = statuses[Math.floor(Math.random() * statuses.length)];

      await client.query(
        `
        INSERT INTO audit_logs (
          id, timestamp, tenant_id, user_id, action, resource_type,
          resource_id, status, ip_address, user_agent, hash, previous_hash
        )
        VALUES (
          $1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12
        )
      `,
        [
          uuidv4(),
          new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000),
          SEED_IDS.TENANT_A,
          SEED_IDS.ADMIN_USER,
          action,
          resourceType,
          uuidv4(),
          status,
          `192.168.1.${Math.floor(Math.random() * 255)}`,
          'Cypress Test Agent',
          uuidv4().replace(/-/g, ''),
          'genesis',
        ]
      );
    }

    await client.query('COMMIT');
    console.log(`✅ Seeded ${count} audit logs`);
  } catch (error) {
    await client.query('ROLLBACK');
    console.error('❌ Error seeding audit logs:', error);
    throw error;
  } finally {
    client.release();
  }
}
```

---

## Fixtures JSON

### Tenants Fixture

```json
// cypress/fixtures/tenants.json
{
  "tenant_a": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "name": "Tenant A - Prefeitura São Paulo",
    "slug": "tenant-a",
    "status": "ACTIVE",
    "config": {
      "audit_retention_days": 1825,
      "enable_two_factor": false,
      "max_users": 100
    }
  },
  "tenant_b": {
    "id": "223e4567-e89b-12d3-a456-426614174000",
    "name": "Tenant B - Prefeitura Rio",
    "slug": "tenant-b",
    "status": "ACTIVE",
    "config": {
      "audit_retention_days": 1825,
      "enable_two_factor": true,
      "max_users": 50
    }
  }
}
```

### Users Fixture

```json
// cypress/fixtures/users.json
{
  "admin": {
    "id": "789e4567-e89b-12d3-a456-426614174111",
    "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "admin@example.com",
    "name": "Admin User",
    "role": "ADMIN",
    "status": "ACTIVE",
    "credentials": {
      "email": "admin@example.com",
      "password": "senha123"
    }
  },
  "user": {
    "id": "789e4567-e89b-12d3-a456-426614174112",
    "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "user@example.com",
    "name": "Regular User",
    "role": "USER",
    "status": "ACTIVE",
    "credentials": {
      "email": "user@example.com",
      "password": "senha123"
    }
  },
  "editor": {
    "id": "789e4567-e89b-12d3-a456-426614174113",
    "tenant_id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "editor@example.com",
    "name": "Editor User",
    "role": "EDITOR",
    "status": "ACTIVE",
    "credentials": {
      "email": "editor@example.com",
      "password": "senha123"
    }
  }
}
```

### Audit Logs Fixture

```json
// cypress/fixtures/audit-logs.json
{
  "create_livro": {
    "action": "CREATE",
    "resource_type": "livro",
    "status": "SUCCESS",
    "new_values": {
      "nome": "Livro de Teste",
      "numero": 999,
      "status": "ABERTO",
      "data_abertura": "2025-01-01"
    }
  },
  "update_livro": {
    "action": "UPDATE",
    "resource_type": "livro",
    "status": "SUCCESS",
    "old_values": {
      "nome": "Livro Original",
      "status": "ABERTO"
    },
    "new_values": {
      "nome": "Livro Modificado",
      "status": "EM_USO"
    }
  },
  "delete_denied": {
    "action": "DELETE",
    "resource_type": "ato",
    "status": "DENIED",
    "error_message": "Permissão negada",
    "new_values": {
      "denial_reason": "insufficient_permissions",
      "permission_required": "ato:delete"
    }
  },
  "login_success": {
    "action": "LOGIN",
    "resource_type": "auth",
    "status": "SUCCESS",
    "new_values": {
      "auth_method": "password",
      "device_type": "desktop",
      "browser": "Chrome",
      "os": "Windows"
    }
  },
  "login_failed": {
    "action": "LOGIN_FAILED",
    "resource_type": "auth",
    "status": "ERROR",
    "error_message": "Credenciais inválidas",
    "new_values": {
      "failure_reason": "invalid_password",
      "attempt_count": 1
    }
  },
  "cross_tenant_denied": {
    "action": "READ",
    "resource_type": "documento",
    "status": "DENIED",
    "error_message": "Tentativa de acesso cross-tenant bloqueada",
    "new_values": {
      "violation_type": "cross_tenant_access",
      "user_tenant": "123e4567-e89b-12d3-a456-426614174000",
      "resource_tenant": "223e4567-e89b-12d3-a456-426614174000"
    }
  }
}
```

### Livros Fixture

```json
// cypress/fixtures/livros.json
{
  "livro_aberto": {
    "nome": "Livro de Notas 2025",
    "numero": 1,
    "status": "ABERTO",
    "data_abertura": "2025-01-01",
    "folhas_totais": 100,
    "folhas_usadas": 0
  },
  "livro_em_uso": {
    "nome": "Livro de Atas",
    "numero": 2,
    "status": "EM_USO",
    "data_abertura": "2025-02-01",
    "folhas_totais": 200,
    "folhas_usadas": 50
  },
  "livro_encerrado": {
    "nome": "Livro de Protocolo 2024",
    "numero": 3,
    "status": "ENCERRADO",
    "data_abertura": "2024-01-01",
    "data_encerramento": "2024-12-31",
    "folhas_totais": 500,
    "folhas_usadas": 500
  }
}
```

---

## Factory Functions

### Audit Log Factory

```typescript
// cypress/support/factories/audit-log.factory.ts
import { v4 as uuidv4 } from 'uuid';
import type { AuditLog, AuditAction, AuditStatus } from '@/types/audit';

export interface AuditLogFactoryOptions {
  action?: AuditAction;
  resourceType?: string;
  resourceId?: string;
  status?: AuditStatus;
  userId?: string;
  tenantId?: string;
  oldValues?: Record<string, any>;
  newValues?: Record<string, any>;
  errorMessage?: string;
}

export function createAuditLog(
  options: AuditLogFactoryOptions = {}
): AuditLog {
  const now = new Date().toISOString();

  return {
    id: uuidv4(),
    timestamp: now,
    tenant_id:
      options.tenantId || '123e4567-e89b-12d3-a456-426614174000',
    user_id: options.userId || '789e4567-e89b-12d3-a456-426614174111',
    user: {
      id: options.userId || '789e4567-e89b-12d3-a456-426614174111',
      name: 'Test User',
      email: 'test@example.com',
      role: 'ADMIN',
    },
    session_id: uuidv4(),
    action: options.action || 'CREATE',
    resource_type: options.resourceType || 'livro',
    resource_id: options.resourceId || uuidv4(),
    old_values: options.oldValues || null,
    new_values: options.newValues || {},
    ip_address: '192.168.1.100',
    user_agent: 'Cypress Test Agent',
    request_id: uuidv4(),
    duration_ms: Math.floor(Math.random() * 500),
    status: options.status || 'SUCCESS',
    error_message: options.errorMessage || null,
    hash: uuidv4().replace(/-/g, ''),
    previous_hash: 'genesis',
  };
}

export function createAuditLogBatch(
  count: number,
  options: AuditLogFactoryOptions = {}
): AuditLog[] {
  return Array.from({ length: count }, () => createAuditLog(options));
}
```

### Livro Factory

```typescript
// cypress/support/factories/livro.factory.ts
import { v4 as uuidv4 } from 'uuid';
import type { Livro } from '@/types/livro';

export interface LivroFactoryOptions {
  nome?: string;
  numero?: number;
  status?: 'ABERTO' | 'EM_USO' | 'ENCERRADO';
  tenantId?: string;
}

export function createLivro(options: LivroFactoryOptions = {}): Livro {
  return {
    id: uuidv4(),
    tenant_id: options.tenantId || '123e4567-e89b-12d3-a456-426614174000',
    nome: options.nome || `Livro ${Math.floor(Math.random() * 1000)}`,
    numero: options.numero || Math.floor(Math.random() * 100) + 1,
    status: options.status || 'ABERTO',
    data_abertura: new Date().toISOString().split('T')[0],
    data_encerramento: options.status === 'ENCERRADO' ? new Date().toISOString().split('T')[0] : null,
    folhas_totais: 100,
    folhas_usadas: 0,
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
  };
}
```

---

## Custom Tasks

### Cypress Tasks Configuration

```typescript
// cypress/support/tasks.ts
import { seedDatabase, cleanDatabase, seedAuditLogs, SEED_IDS } from './db-seed';

export const tasks = {
  // Database operations
  async 'db:seed'() {
    await seedDatabase();
    return null;
  },

  async 'db:clean'() {
    await cleanDatabase();
    return null;
  },

  async 'db:seedAuditLogs'(count: number = 50) {
    await seedAuditLogs(count);
    return null;
  },

  // Get seed IDs
  'db:getSeedIds'() {
    return SEED_IDS;
  },

  // Log para debug
  log(message: string) {
    console.log('🔍 Cypress Task:', message);
    return null;
  },

  // Aguardar tempo específico
  async wait(ms: number) {
    await new Promise((resolve) => setTimeout(resolve, ms));
    return null;
  },
};

// Registrar tasks no cypress.config.ts
export function setupTasks(on: Cypress.PluginEvents) {
  on('task', tasks);
}
```

---

## Mock Data Generators

### Generate Audit Logs

```typescript
// cypress/support/generators/audit-logs.generator.ts
import type { AuditLog } from '@/types/audit';
import { createAuditLog } from '../factories/audit-log.factory';

export function generateAuditLogTimeline(
  resourceId: string,
  events: Array<{
    action: string;
    oldValues?: any;
    newValues?: any;
    timestamp?: string;
  }>
): AuditLog[] {
  return events.map((event, index) => {
    const baseTimestamp = Date.now();
    const timestamp = event.timestamp
      ? new Date(event.timestamp).toISOString()
      : new Date(baseTimestamp - (events.length - index) * 60000).toISOString();

    return createAuditLog({
      action: event.action as any,
      resourceId,
      oldValues: event.oldValues,
      newValues: event.newValues,
    });
  });
}

export function generateLoginAttempts(
  userId: string,
  successCount: number,
  failureCount: number
): AuditLog[] {
  const logs: AuditLog[] = [];

  // Falhas primeiro
  for (let i = 0; i < failureCount; i++) {
    logs.push(
      createAuditLog({
        action: 'LOGIN_FAILED',
        userId,
        resourceType: 'auth',
        status: 'ERROR',
        errorMessage: 'Credenciais inválidas',
        newValues: {
          failure_reason: 'invalid_password',
          attempt_count: i + 1,
        },
      })
    );
  }

  // Sucessos depois
  for (let i = 0; i < successCount; i++) {
    logs.push(
      createAuditLog({
        action: 'LOGIN',
        userId,
        resourceType: 'auth',
        status: 'SUCCESS',
        newValues: {
          auth_method: 'password',
          device_type: 'desktop',
        },
      })
    );
  }

  return logs;
}

export function generateCrossTenanttAttempts(
  userId: string,
  userTenant: string,
  resourceTenant: string,
  count: number
): AuditLog[] {
  return Array.from({ length: count }, () =>
    createAuditLog({
      action: 'READ',
      userId,
      tenantId: userTenant,
      resourceType: 'documento',
      status: 'DENIED',
      errorMessage: 'Tentativa de acesso cross-tenant bloqueada',
      newValues: {
        violation_type: 'cross_tenant_access',
        user_tenant: userTenant,
        resource_tenant: resourceTenant,
      },
    })
  );
}
```

---

## Intercept Helpers

### API Intercepts

```typescript
// cypress/support/intercepts/audit-logs.intercepts.ts
export function interceptAuditLogs(fixture: string = 'audit-logs') {
  cy.intercept('GET', '/api/audit-logs*', {
    fixture: `${fixture}.json`,
  }).as('getAuditLogs');
}

export function interceptAuditLogDetails(logId: string, fixture?: any) {
  cy.intercept('GET', `/api/audit-logs/${logId}`, {
    body: fixture || { fixture: 'audit-log-detail.json' },
  }).as('getAuditLogDetails');
}

export function interceptAuditLogCreate() {
  cy.intercept('POST', '/api/audit-logs', (req) => {
    req.reply({
      statusCode: 201,
      body: {
        ...req.body,
        id: '550e8400-e29b-41d4-a716-446655440099',
        timestamp: new Date().toISOString(),
        hash: 'abc123...',
      },
    });
  }).as('createAuditLog');
}

export function interceptVerifyIntegrity() {
  cy.intercept('POST', '/api/audit-logs/*/verify-integrity', {
    body: {
      log_id: '550e8400-e29b-41d4-a716-446655440001',
      integrity: 'VALID',
      stored_hash: 'abc123...',
      calculated_hash: 'abc123...',
      match: true,
      verified_at: new Date().toISOString(),
    },
  }).as('verifyIntegrity');
}

export function interceptVerifyChain() {
  cy.intercept('POST', '/api/audit-logs/verify-chain', {
    body: {
      status: 'VALID',
      all_valid: true,
      logs_verified: 150,
      broken_links: [],
      verified_at: new Date().toISOString(),
      verification_duration_ms: 1234,
    },
  }).as('verifyChain');
}
```

---

## Usage Examples

### Using Seeds in Tests

```typescript
describe('Audit Tests with Seeds', () => {
  before(() => {
    cy.task('db:seed');
  });

  beforeEach(() => {
    cy.task('db:clean');
  });

  it('Should work with seeded data', () => {
    cy.task('db:getSeedIds').then((ids: any) => {
      cy.visit(`/livros/${ids.LIVRO_1}`);
    });
  });
});
```

### Using Fixtures

```typescript
describe('Audit Tests with Fixtures', () => {
  it('Should load user fixture', () => {
    cy.fixture('users').then((users) => {
      const admin = users.admin;
      cy.login(admin.credentials.email, admin.credentials.password);
    });
  });

  it('Should use audit log fixture', () => {
    cy.fixture('audit-logs').then((logs) => {
      const createLog = logs.create_livro;
      // Use fixture data in test
    });
  });
});
```

### Using Factories

```typescript
import { createAuditLog, createAuditLogBatch } from '../support/factories';

describe('Audit Tests with Factories', () => {
  it('Should create single log', () => {
    const log = createAuditLog({
      action: 'CREATE',
      resourceType: 'livro',
    });

    cy.request('POST', '/api/audit-logs', log);
  });

  it('Should create batch of logs', () => {
    const logs = createAuditLogBatch(10, {
      action: 'UPDATE',
    });

    logs.forEach((log) => {
      cy.request('POST', '/api/audit-logs', log);
    });
  });
});
```

---

## Scripts Úteis

```json
// package.json
{
  "scripts": {
    "db:seed": "ts-node cypress/support/db-seed.ts",
    "db:clean": "ts-node cypress/support/db-seed.ts --clean",
    "cy:fixtures:generate": "ts-node scripts/generate-fixtures.ts"
  }
}
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial de seeds e fixtures |
