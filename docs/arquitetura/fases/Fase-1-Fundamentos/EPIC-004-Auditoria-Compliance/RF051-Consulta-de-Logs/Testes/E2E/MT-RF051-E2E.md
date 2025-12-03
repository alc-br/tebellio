# Massa de Teste E2E - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** Cypress + Seeds SQL

---

## Indice

- [Fixtures do Cypress](#fixtures-do-cypress)
- [Seeds do Banco de Dados](#seeds-do-banco-de-dados)
- [Factory Functions](#factory-functions)
- [Scripts de Setup](#scripts-de-setup)

---

## Fixtures do Cypress

### Fixture de Usuarios

```json
// cypress/fixtures/users.json
{
  "admin": {
    "id": "11111111-1111-1111-1111-111111111111",
    "name": "Admin Sistema",
    "email": "admin@cartorio.com",
    "password": "Admin@123",
    "profile": "Super Admin",
    "permissions": ["AUDIT_READ", "AUDIT_EXPORT"]
  },
  "tabeliao": {
    "id": "22222222-2222-2222-2222-222222222222",
    "name": "Joao Silva",
    "email": "joao@cartorio.com",
    "password": "Joao@123",
    "profile": "Tabeliao",
    "permissions": ["AUDIT_READ"]
  },
  "escrevente": {
    "id": "33333333-3333-3333-3333-333333333333",
    "name": "Maria Santos",
    "email": "maria@cartorio.com",
    "password": "Maria@123",
    "profile": "Escrevente",
    "permissions": ["AUDIT_READ"]
  },
  "auxiliar": {
    "id": "44444444-4444-4444-4444-444444444444",
    "name": "Pedro Costa",
    "email": "pedro@cartorio.com",
    "password": "Pedro@123",
    "profile": "Auxiliar",
    "permissions": []
  }
}
```

### Fixture de Logs

```json
// cypress/fixtures/audit-logs.json
{
  "logs": [
    {
      "id": "log-fixture-1",
      "timestamp": "2025-12-01T10:00:00Z",
      "user_id": "22222222-2222-2222-2222-222222222222",
      "user_name": "Joao Silva",
      "user_email": "joao@cartorio.com",
      "user_profile": "Tabeliao",
      "session_id": "session-1",
      "ip_address": "192.168.1.100",
      "action": "UPDATE",
      "resource_type": "livro",
      "resource_id": "livro-1",
      "resource_name": "Livro de Notas 001",
      "status": "SUCCESS",
      "severity": "INFO",
      "old_values": {
        "status": "ABERTO",
        "folhas_usadas": 150
      },
      "new_values": {
        "status": "ENCERRADO",
        "folhas_usadas": 200
      },
      "request_id": "req-1",
      "duration_ms": 120,
      "hash": "sha256-hash-1"
    },
    {
      "id": "log-fixture-2",
      "timestamp": "2025-12-01T09:00:00Z",
      "user_id": "33333333-3333-3333-3333-333333333333",
      "user_name": "Maria Santos",
      "user_email": "maria@cartorio.com",
      "user_profile": "Escrevente",
      "session_id": "session-2",
      "ip_address": "192.168.1.101",
      "action": "CREATE",
      "resource_type": "ato",
      "resource_id": "ato-1",
      "resource_name": "Ato 001/2025",
      "status": "SUCCESS",
      "severity": "INFO",
      "old_values": null,
      "new_values": {
        "tipo": "ESCRITURA",
        "numero": "001/2025"
      },
      "request_id": "req-2",
      "duration_ms": 85,
      "hash": "sha256-hash-2"
    },
    {
      "id": "log-fixture-3",
      "timestamp": "2025-12-01T08:00:00Z",
      "user_id": "44444444-4444-4444-4444-444444444444",
      "user_name": "Pedro Costa",
      "user_email": "pedro@cartorio.com",
      "user_profile": "Auxiliar",
      "session_id": "session-3",
      "ip_address": "192.168.1.102",
      "action": "UPDATE",
      "resource_type": "livro",
      "resource_id": "livro-2",
      "resource_name": "Livro de Notas 002",
      "status": "ERROR",
      "severity": "ERROR",
      "old_values": {
        "status": "ABERTO"
      },
      "new_values": null,
      "request_id": "req-3",
      "duration_ms": 250,
      "hash": "sha256-hash-3",
      "error_message": "Falha ao atualizar livro"
    }
  ]
}
```

### Fixture de Filtros Salvos

```json
// cypress/fixtures/saved-filters.json
{
  "filters": [
    {
      "id": "filter-fixture-1",
      "owner_id": "22222222-2222-2222-2222-222222222222",
      "name": "Meus Erros",
      "description": "Logs de erro das minhas acoes",
      "filters": {
        "status": "ERROR",
        "user_id": "22222222-2222-2222-2222-222222222222"
      },
      "shared": false,
      "color": "#FF0000"
    },
    {
      "id": "filter-fixture-2",
      "owner_id": "11111111-1111-1111-1111-111111111111",
      "name": "Alteracoes Criticas",
      "description": "Updates em configuracoes do sistema",
      "filters": {
        "action": ["UPDATE", "DELETE"],
        "resource_type": "configuracao",
        "severity": "WARNING"
      },
      "shared": true,
      "color": "#FFA500"
    }
  ]
}
```

### Fixture de Exportacoes

```json
// cypress/fixtures/exports.json
{
  "processing": {
    "export_id": "export-processing-1",
    "status": "PROCESSING",
    "format": "csv",
    "estimated_records": 150,
    "estimated_time_seconds": 30
  },
  "completed": {
    "export_id": "export-completed-1",
    "status": "COMPLETED",
    "format": "csv",
    "total_records": 150,
    "file_size_bytes": 25000,
    "download_url": "/api/v1/audit/exports/export-completed-1/download",
    "expires_at": "2025-12-02T10:00:00Z"
  },
  "failed": {
    "export_id": "export-failed-1",
    "status": "FAILED",
    "error_message": "Timeout ao gerar exportacao"
  }
}
```

---

## Seeds do Banco de Dados

### Seed de Usuarios

```sql
-- cypress/seeds/01-users.sql

-- Limpar dados existentes
TRUNCATE TABLE users CASCADE;

-- Inserir usuarios de teste
INSERT INTO users (id, name, email, password_hash, profile, active, created_at) VALUES
(
    '11111111-1111-1111-1111-111111111111',
    'Admin Sistema',
    'admin@cartorio.com',
    '$2b$10$hashedPasswordAdmin',
    'Super Admin',
    TRUE,
    NOW() - INTERVAL '1 year'
),
(
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '$2b$10$hashedPasswordJoao',
    'Tabeliao',
    TRUE,
    NOW() - INTERVAL '6 months'
),
(
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'maria@cartorio.com',
    '$2b$10$hashedPasswordMaria',
    'Escrevente',
    TRUE,
    NOW() - INTERVAL '6 months'
),
(
    '44444444-4444-4444-4444-444444444444',
    'Pedro Costa',
    'pedro@cartorio.com',
    '$2b$10$hashedPasswordPedro',
    'Auxiliar',
    TRUE,
    NOW() - INTERVAL '3 months'
);

-- Inserir permissoes
INSERT INTO user_permissions (user_id, permission) VALUES
('11111111-1111-1111-1111-111111111111', 'AUDIT_READ'),
('11111111-1111-1111-1111-111111111111', 'AUDIT_EXPORT'),
('22222222-2222-2222-2222-222222222222', 'AUDIT_READ'),
('22222222-2222-2222-2222-222222222222', 'AUDIT_EXPORT'),
('33333333-3333-3333-3333-333333333333', 'AUDIT_READ');
```

### Seed de Logs (Ultimas 24h)

```sql
-- cypress/seeds/02-audit-logs-recent.sql

-- Limpar logs existentes
TRUNCATE TABLE audit_logs CASCADE;

-- Logs das ultimas 24 horas
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email, user_profile,
    session_id, ip_address, action, resource_type, resource_id, resource_name,
    status, severity, old_values, new_values, request_id, duration_ms, hash
) VALUES
-- Log 1: UPDATE bem-sucedido do Joao
(
    'e2e-log-1',
    NOW() - INTERVAL '1 hour',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    'Tabeliao',
    'session-1',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    '{"status":"ABERTO","folhas_usadas":150}',
    '{"status":"ENCERRADO","folhas_usadas":200}',
    'req-1',
    120,
    encode(digest('e2e-log-1', 'sha256'), 'hex')
),
-- Log 2: CREATE bem-sucedido da Maria
(
    'e2e-log-2',
    NOW() - INTERVAL '2 hours',
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'maria@cartorio.com',
    'Escrevente',
    'session-2',
    '192.168.1.101',
    'CREATE',
    'ato',
    'ato-1',
    'Ato 001/2025',
    'SUCCESS',
    'INFO',
    NULL,
    '{"tipo":"ESCRITURA","numero":"001/2025"}',
    'req-2',
    85,
    encode(digest('e2e-log-2', 'sha256'), 'hex')
),
-- Log 3: UPDATE com erro do Pedro
(
    'e2e-log-3',
    NOW() - INTERVAL '3 hours',
    '44444444-4444-4444-4444-444444444444',
    'Pedro Costa',
    'pedro@cartorio.com',
    'Auxiliar',
    'session-3',
    '192.168.1.102',
    'UPDATE',
    'livro',
    'livro-2',
    'Livro de Notas 002',
    'ERROR',
    'ERROR',
    '{"status":"ABERTO"}',
    NULL,
    'req-3',
    250,
    encode(digest('e2e-log-3', 'sha256'), 'hex')
),
-- Log 4: DELETE do Joao
(
    'e2e-log-4',
    NOW() - INTERVAL '4 hours',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    'Tabeliao',
    'session-1',
    '192.168.1.100',
    'DELETE',
    'documento',
    'doc-1',
    'Documento Temporario',
    'SUCCESS',
    'WARNING',
    '{"nome":"Documento Temporario","status":"RASCUNHO"}',
    NULL,
    'req-4',
    95,
    encode(digest('e2e-log-4', 'sha256'), 'hex')
),
-- Log 5: LOGIN da Maria
(
    'e2e-log-5',
    NOW() - INTERVAL '5 hours',
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'maria@cartorio.com',
    'Escrevente',
    'session-2',
    '192.168.1.101',
    'LOGIN',
    'usuario',
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'SUCCESS',
    'INFO',
    NULL,
    NULL,
    'req-5',
    45,
    encode(digest('e2e-log-5', 'sha256'), 'hex')
);

-- Gerar mais logs para paginacao (total de 100 logs)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email, user_profile,
    session_id, ip_address, action, resource_type, resource_id, resource_name,
    status, severity, request_id, duration_ms, hash
)
SELECT
    'e2e-log-' || generate_series,
    NOW() - (generate_series * INTERVAL '10 minutes'),
    (ARRAY[
        '22222222-2222-2222-2222-222222222222',
        '33333333-3333-3333-3333-333333333333',
        '44444444-4444-4444-4444-444444444444'
    ])[floor(random() * 3 + 1)],
    (ARRAY['Joao Silva', 'Maria Santos', 'Pedro Costa'])[floor(random() * 3 + 1)],
    (ARRAY['joao@cartorio.com', 'maria@cartorio.com', 'pedro@cartorio.com'])[floor(random() * 3 + 1)],
    (ARRAY['Tabeliao', 'Escrevente', 'Auxiliar'])[floor(random() * 3 + 1)],
    gen_random_uuid(),
    ('192.168.1.' || floor(random() * 255))::INET,
    (ARRAY['CREATE', 'READ', 'UPDATE', 'DELETE'])[floor(random() * 4 + 1)],
    (ARRAY['livro', 'ato', 'documento'])[floor(random() * 3 + 1)],
    gen_random_uuid()::TEXT,
    'Recurso ' || generate_series,
    'SUCCESS',
    'INFO',
    gen_random_uuid(),
    floor(random() * 300)::INTEGER,
    encode(digest('e2e-log-' || generate_series::TEXT, 'sha256'), 'hex')
FROM generate_series(6, 100);
```

### Seed de Historico de Recurso

```sql
-- cypress/seeds/03-audit-logs-history.sql

-- Historico completo de um livro (livro-history-1)
INSERT INTO audit_logs (
    id, timestamp, user_id, user_name, user_email,
    ip_address, action, resource_type, resource_id, resource_name,
    status, severity, old_values, new_values, hash
) VALUES
-- Criacao
(
    'history-1-create',
    '2025-11-01 09:00:00+00',
    '11111111-1111-1111-1111-111111111111',
    'Admin Sistema',
    'admin@cartorio.com',
    '192.168.1.1',
    'CREATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 1',
    'SUCCESS',
    'INFO',
    NULL,
    '{"nome":"Livro de Notas 1","status":"ABERTO","folhas_usadas":0}',
    encode(digest('history-1-create', 'sha256'), 'hex')
),
-- Atualizacao 1
(
    'history-1-update-1',
    '2025-11-15 14:30:00+00',
    '33333333-3333-3333-3333-333333333333',
    'Maria Santos',
    'maria@cartorio.com',
    '192.168.1.101',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    '{"nome":"Livro de Notas 1"}',
    '{"nome":"Livro de Notas 001"}',
    encode(digest('history-1-update-1', 'sha256'), 'hex')
),
-- Atualizacao 2
(
    'history-1-update-2',
    '2025-11-25 10:00:00+00',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    '{"folhas_usadas":50}',
    '{"folhas_usadas":150}',
    encode(digest('history-1-update-2', 'sha256'), 'hex')
),
-- Encerramento
(
    'history-1-close',
    '2025-12-01 10:00:00+00',
    '22222222-2222-2222-2222-222222222222',
    'Joao Silva',
    'joao@cartorio.com',
    '192.168.1.100',
    'UPDATE',
    'livro',
    'livro-history-1',
    'Livro de Notas 001',
    'SUCCESS',
    'INFO',
    '{"status":"ABERTO","folhas_usadas":150}',
    '{"status":"ENCERRADO","folhas_usadas":200}',
    encode(digest('history-1-close', 'sha256'), 'hex')
);
```

### Seed de Filtros Salvos

```sql
-- cypress/seeds/04-saved-filters.sql

-- Limpar filtros existentes
TRUNCATE TABLE audit_saved_filters CASCADE;

-- Inserir filtros de teste
INSERT INTO audit_saved_filters (
    id, owner_id, name, description, filters, shared, color, created_at
) VALUES
(
    'filter-e2e-1',
    '22222222-2222-2222-2222-222222222222',
    'Meus Erros',
    'Logs de erro das minhas acoes',
    '{"status":"ERROR","user_id":"22222222-2222-2222-2222-222222222222"}',
    FALSE,
    '#FF0000',
    NOW() - INTERVAL '1 month'
),
(
    'filter-e2e-2',
    '11111111-1111-1111-1111-111111111111',
    'Alteracoes Criticas',
    'Updates em configuracoes do sistema',
    '{"action":["UPDATE","DELETE"],"resource_type":"configuracao","severity":"WARNING"}',
    TRUE,
    '#FFA500',
    NOW() - INTERVAL '2 weeks'
),
(
    'filter-e2e-3',
    '22222222-2222-2222-2222-222222222222',
    'Erros de Hoje',
    'Logs com status ERROR das ultimas 24h',
    '{"status":"ERROR","date_from":"{{today-24h}}","date_to":"{{now}}"}',
    FALSE,
    '#DC143C',
    NOW() - INTERVAL '1 week'
);
```

---

## Factory Functions

### Log Factory

```typescript
// cypress/support/factories/log.factory.ts
export class LogFactory {
  static create(overrides: Partial<AuditLog> = {}): AuditLog {
    return {
      id: `log-${Date.now()}-${Math.random()}`,
      timestamp: new Date().toISOString(),
      user_id: '22222222-2222-2222-2222-222222222222',
      user_name: 'Joao Silva',
      user_email: 'joao@cartorio.com',
      user_profile: 'Tabeliao',
      session_id: `session-${Date.now()}`,
      ip_address: '192.168.1.100',
      action: 'UPDATE',
      resource_type: 'livro',
      resource_id: `resource-${Date.now()}`,
      resource_name: 'Recurso Teste',
      status: 'SUCCESS',
      severity: 'INFO',
      old_values: null,
      new_values: { campo: 'valor' },
      request_id: `req-${Date.now()}`,
      duration_ms: 100,
      hash: `hash-${Date.now()}`,
      ...overrides
    };
  }

  static createMany(count: number, overrides: Partial<AuditLog> = {}): AuditLog[] {
    return Array.from({ length: count }, (_, i) =>
      this.create({ ...overrides, id: `log-batch-${i}` })
    );
  }

  static createError(overrides: Partial<AuditLog> = {}): AuditLog {
    return this.create({
      status: 'ERROR',
      severity: 'ERROR',
      error_message: 'Erro de teste',
      ...overrides
    });
  }

  static createWithHistory(resourceId: string, count: number): AuditLog[] {
    const baseTime = Date.now();

    return Array.from({ length: count }, (_, i) =>
      this.create({
        id: `history-${resourceId}-${i}`,
        timestamp: new Date(baseTime - i * 3600000).toISOString(),
        resource_id: resourceId,
        action: i === 0 ? 'CREATE' : 'UPDATE'
      })
    );
  }
}
```

### User Factory

```typescript
// cypress/support/factories/user.factory.ts
export class UserFactory {
  static create(overrides: Partial<User> = {}): User {
    return {
      id: `user-${Date.now()}`,
      name: 'Usuario Teste',
      email: `teste${Date.now()}@cartorio.com`,
      profile: 'Auxiliar',
      permissions: [],
      active: true,
      ...overrides
    };
  }

  static createAdmin(overrides: Partial<User> = {}): User {
    return this.create({
      name: 'Admin Teste',
      profile: 'Super Admin',
      permissions: ['AUDIT_READ', 'AUDIT_EXPORT'],
      ...overrides
    });
  }
}
```

### Filter Factory

```typescript
// cypress/support/factories/filter.factory.ts
export class FilterFactory {
  static create(overrides: Partial<SavedFilter> = {}): SavedFilter {
    return {
      id: `filter-${Date.now()}`,
      owner_id: '22222222-2222-2222-2222-222222222222',
      name: `Filtro Teste ${Date.now()}`,
      description: 'Filtro de teste',
      filters: {
        status: 'SUCCESS'
      },
      shared: false,
      color: '#000000',
      ...overrides
    };
  }

  static createShared(overrides: Partial<SavedFilter> = {}): SavedFilter {
    return this.create({
      shared: true,
      ...overrides
    });
  }
}
```

---

## Scripts de Setup

### Script Principal de Setup

```bash
#!/bin/bash
# cypress/scripts/setup-e2e.sh

echo "===== Setup E2E Tests ====="

# 1. Verificar se banco de dados esta rodando
echo "Verificando banco de dados..."
pg_isready -h localhost -p 5432 -U postgres

if [ $? -ne 0 ]; then
  echo "Erro: Banco de dados nao esta rodando"
  exit 1
fi

# 2. Criar banco de teste
echo "Criando banco de teste..."
psql -U postgres -c "DROP DATABASE IF EXISTS ged_test;"
psql -U postgres -c "CREATE DATABASE ged_test;"

# 3. Rodar migrations
echo "Rodando migrations..."
npm run migrate:test

# 4. Rodar seeds
echo "Rodando seeds..."
psql -U postgres -d ged_test -f cypress/seeds/01-users.sql
psql -U postgres -d ged_test -f cypress/seeds/02-audit-logs-recent.sql
psql -U postgres -d ged_test -f cypress/seeds/03-audit-logs-history.sql
psql -U postgres -d ged_test -f cypress/seeds/04-saved-filters.sql

echo "Setup completo!"
```

### Script de Reset

```bash
#!/bin/bash
# cypress/scripts/reset-e2e.sh

echo "===== Reset E2E Database ====="

# Truncar todas as tabelas
psql -U postgres -d ged_test <<EOF
TRUNCATE TABLE audit_logs CASCADE;
TRUNCATE TABLE audit_exports CASCADE;
TRUNCATE TABLE audit_saved_filters CASCADE;
TRUNCATE TABLE users CASCADE;
EOF

# Re-rodar seeds
./cypress/scripts/setup-e2e.sh
```

### Task do Cypress para Seed

```typescript
// cypress.config.ts (adicionar)
import { defineConfig } from 'cypress';
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      // Task para rodar seeds
      on('task', {
        async seedDatabase() {
          await execAsync('bash cypress/scripts/setup-e2e.sh');
          return null;
        },

        async resetDatabase() {
          await execAsync('bash cypress/scripts/reset-e2e.sh');
          return null;
        },

        async seedLogs(count: number) {
          // Seed programatico de logs
          const { Pool } = require('pg');
          const pool = new Pool({
            host: 'localhost',
            port: 5432,
            database: 'ged_test',
            user: 'postgres'
          });

          const logs = LogFactory.createMany(count);

          for (const log of logs) {
            await pool.query(
              `INSERT INTO audit_logs (id, timestamp, user_id, ...) VALUES ($1, $2, $3, ...)`,
              [log.id, log.timestamp, log.user_id, ...]
            );
          }

          await pool.end();
          return null;
        }
      });
    }
  }
});
```

### Uso das Tasks nos Testes

```typescript
describe('Test com seed customizado', () => {
  before(() => {
    // Reset banco antes de todos os testes
    cy.task('resetDatabase');
  });

  beforeEach(() => {
    // Seed especifico para cada teste
    cy.task('seedLogs', 50);
  });

  it('deve funcionar com logs seedados', () => {
    cy.visitAuditLogs();
    // teste...
  });
});
```

---

## Interceptors com Fixtures

### Setup de Interceptors

```typescript
// cypress/support/interceptors.ts
import logsFixture from '../fixtures/audit-logs.json';
import usersFixture from '../fixtures/users.json';
import filtersFixture from '../fixtures/saved-filters.json';
import exportsFixture from '../fixtures/exports.json';

export function setupInterceptors() {
  // Logs
  cy.intercept('GET', '**/api/v1/audit/logs', {
    statusCode: 200,
    body: {
      data: logsFixture.logs,
      pagination: {
        page: 1,
        page_size: 20,
        total_records: logsFixture.logs.length,
        total_pages: 1
      }
    }
  }).as('getLogs');

  // Detalhe do log
  cy.intercept('GET', '**/api/v1/audit/logs/*', (req) => {
    const id = req.url.split('/').pop();
    const log = logsFixture.logs.find(l => l.id === id);

    if (log) {
      req.reply({
        statusCode: 200,
        body: log
      });
    } else {
      req.reply({
        statusCode: 404,
        body: { error: 'Log not found' }
      });
    }
  }).as('getLogDetail');

  // Filtros salvos
  cy.intercept('GET', '**/api/v1/audit/saved-filters', {
    statusCode: 200,
    body: {
      data: filtersFixture.filters
    }
  }).as('getSavedFilters');

  // Exportacao
  cy.intercept('POST', '**/api/v1/audit/logs/export', {
    statusCode: 202,
    body: exportsFixture.processing
  }).as('startExport');

  cy.intercept('GET', '**/api/v1/audit/exports/*/status', {
    statusCode: 200,
    body: exportsFixture.completed
  }).as('getExportStatus');
}
```

### Uso nos Testes

```typescript
describe('Test com interceptors', () => {
  beforeEach(() => {
    setupInterceptors();
    cy.login();
  });

  it('deve carregar logs com fixture', () => {
    cy.visit('/auditoria/logs');
    cy.wait('@getLogs');

    // Logs da fixture foram carregados
    cy.contains('Joao Silva').should('be.visible');
  });
});
```

---

## CSV de Teste para Download

```csv
# cypress/fixtures/export-sample.csv
id,timestamp,user_name,action,resource_type,status
log-1,2025-12-01T10:00:00Z,Joao Silva,UPDATE,livro,SUCCESS
log-2,2025-12-01T09:00:00Z,Maria Santos,CREATE,ato,SUCCESS
log-3,2025-12-01T08:00:00Z,Pedro Costa,UPDATE,livro,ERROR
```

---

## Package.json Scripts

```json
{
  "scripts": {
    "seed:e2e": "bash cypress/scripts/setup-e2e.sh",
    "reset:e2e": "bash cypress/scripts/reset-e2e.sh",
    "test:e2e:fresh": "npm run reset:e2e && npm run test:e2e"
  }
}
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Massa de Teste E2E (Seeds + Fixtures) |
