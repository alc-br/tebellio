# Test Cases E2E - RF050

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Framework:** Cypress
**Status:** Em Desenvolvimento

---

## Configuração do Cypress

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    apiUrl: 'http://localhost:4000',
    setupNodeEvents(on, config) {
      // Database seeding plugin
      on('task', {
        async 'db:seed'() {
          const { seedDatabase } = await import('./cypress/support/db-seed');
          await seedDatabase();
          return null;
        },
        async 'db:clean'() {
          const { cleanDatabase } = await import('./cypress/support/db-seed');
          await cleanDatabase();
          return null;
        },
      });

      return config;
    },
    env: {
      TENANT_ID: '123e4567-e89b-12d3-a456-426614174000',
      ADMIN_EMAIL: 'admin@example.com',
      ADMIN_PASSWORD: 'senha123',
      USER_EMAIL: 'user@example.com',
      USER_PASSWORD: 'senha123',
    },
    video: true,
    screenshotOnRunFailure: true,
    viewportWidth: 1920,
    viewportHeight: 1080,
    defaultCommandTimeout: 10000,
    requestTimeout: 10000,
    responseTimeout: 10000,
  },
});
```

---

## Commands Customizados

### cypress/support/commands.ts

```typescript
// Login command
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('[data-cy="input-email"]').type(email);
    cy.get('[data-cy="input-password"]').type(password);
    cy.get('[data-cy="btn-login"]').click();
    cy.url().should('include', '/dashboard');

    // Armazenar token
    cy.window().then((window) => {
      const token = window.localStorage.getItem('authToken');
      cy.wrap(token).as('authToken');
    });
  });
});

// Login as tenant
Cypress.Commands.add(
  'loginAsTenant',
  (tenantSlug: string, email: string, password: string) => {
    cy.visit(`/${tenantSlug}/login`);
    cy.get('[data-cy="input-email"]').type(email);
    cy.get('[data-cy="input-password"]').type(password);
    cy.get('[data-cy="btn-login"]').click();
    cy.url().should('include', `/${tenantSlug}/dashboard`);
  }
);

// Criar livro
Cypress.Commands.add('createLivro', (data: Partial<Livro>) => {
  return cy
    .request({
      method: 'POST',
      url: `${Cypress.config('apiUrl')}/api/livros`,
      body: {
        nome: data.nome || 'Livro de Teste',
        numero: data.numero || Math.floor(Math.random() * 1000),
        status: data.status || 'ABERTO',
        tenant_id: Cypress.env('TENANT_ID'),
        ...data,
      },
      headers: {
        Authorization: `Bearer ${window.localStorage.getItem('authToken')}`,
      },
    })
    .then((response) => {
      expect(response.status).to.eq(201);
      return response.body.id;
    });
});

// Atualizar livro
Cypress.Commands.add('updateLivro', (id: string, data: Partial<Livro>) => {
  return cy
    .request({
      method: 'PUT',
      url: `${Cypress.config('apiUrl')}/api/livros/${id}`,
      body: data,
      headers: {
        Authorization: `Bearer ${window.localStorage.getItem('authToken')}`,
      },
    })
    .then((response) => {
      expect(response.status).to.eq(200);
      return response.body;
    });
});

// Buscar logs de auditoria
Cypress.Commands.add('getAuditLogs', (filters?: AuditLogFilters) => {
  const params = new URLSearchParams(filters as any).toString();
  return cy
    .request({
      method: 'GET',
      url: `${Cypress.config('apiUrl')}/api/audit-logs?${params}`,
      headers: {
        Authorization: `Bearer ${window.localStorage.getItem('authToken')}`,
      },
    })
    .then((response) => {
      expect(response.status).to.eq(200);
      return response.body.data;
    });
});

// Aguardar log ser criado
Cypress.Commands.add(
  'waitForAuditLog',
  (action: string, resourceId: string, timeout = 5000) => {
    const startTime = Date.now();

    function checkLog() {
      return cy
        .getAuditLogs({
          action,
          resource_id: resourceId,
        })
        .then((logs) => {
          if (logs.length > 0) {
            return logs[0];
          }

          if (Date.now() - startTime > timeout) {
            throw new Error(
              `Timeout: Log não encontrado após ${timeout}ms`
            );
          }

          cy.wait(500);
          return checkLog();
        });
    }

    return checkLog();
  }
);

// TypeScript declarations
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): void;
      loginAsTenant(
        tenantSlug: string,
        email: string,
        password: string
      ): void;
      createLivro(data: Partial<Livro>): Chainable<string>;
      updateLivro(id: string, data: Partial<Livro>): Chainable<any>;
      getAuditLogs(filters?: AuditLogFilters): Chainable<AuditLog[]>;
      waitForAuditLog(
        action: string,
        resourceId: string,
        timeout?: number
      ): Chainable<AuditLog>;
    }
  }
}
```

---

## Database Seeding

### cypress/support/db-seed.ts

```typescript
import { Client } from 'pg';

const client = new Client({
  host: 'localhost',
  port: 5432,
  database: 'ged_test',
  user: 'test',
  password: 'test',
});

export async function seedDatabase() {
  await client.connect();

  // Limpar dados existentes
  await client.query('TRUNCATE TABLE audit_logs CASCADE');
  await client.query('TRUNCATE TABLE livros CASCADE');
  await client.query('TRUNCATE TABLE users CASCADE');
  await client.query('TRUNCATE TABLE tenants CASCADE');

  // Inserir tenant
  await client.query(`
    INSERT INTO tenants (id, name, slug, status)
    VALUES (
      '123e4567-e89b-12d3-a456-426614174000',
      'Tenant Test',
      'tenant-test',
      'ACTIVE'
    )
  `);

  // Inserir usuários
  await client.query(`
    INSERT INTO users (id, tenant_id, email, name, password_hash, role, status)
    VALUES
    (
      '789e4567-e89b-12d3-a456-426614174111',
      '123e4567-e89b-12d3-a456-426614174000',
      'admin@example.com',
      'Admin User',
      '$2b$10$abc...',
      'ADMIN',
      'ACTIVE'
    ),
    (
      '789e4567-e89b-12d3-a456-426614174112',
      '123e4567-e89b-12d3-a456-426614174000',
      'user@example.com',
      'Regular User',
      '$2b$10$def...',
      'USER',
      'ACTIVE'
    )
  `);

  await client.end();
}

export async function cleanDatabase() {
  await client.connect();

  await client.query('TRUNCATE TABLE audit_logs CASCADE');
  await client.query('TRUNCATE TABLE livros CASCADE');

  await client.end();
}
```

---

## TC-E2E-001: Ações Geram Logs Automaticamente

```typescript
// cypress/e2e/audit/auto-logging.cy.ts
describe('RF050-E2E-001: Ações Geram Logs Automaticamente', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
  });

  it('Deve criar log ao criar livro', () => {
    cy.visit('/livros/novo');

    const livroNome = `Livro Test ${Date.now()}`;
    cy.get('[data-cy="input-nome"]').type(livroNome);
    cy.get('[data-cy="input-numero"]').type('999');
    cy.get('[data-cy="select-status"]').select('ABERTO');
    cy.get('[data-cy="btn-salvar"]').click();

    cy.contains('Livro criado com sucesso').should('be.visible');

    // Capturar ID do livro
    cy.url().then((url) => {
      const livroId = url.split('/').pop()!;

      // Verificar log foi criado
      cy.waitForAuditLog('CREATE', livroId).then((log) => {
        expect(log.action).to.eq('CREATE');
        expect(log.resource_type).to.eq('livro');
        expect(log.resource_id).to.eq(livroId);
        expect(log.status).to.eq('SUCCESS');
        expect(log.new_values.nome).to.eq(livroNome);
      });
    });
  });

  it('Deve criar log ao atualizar livro', () => {
    // Criar livro primeiro
    cy.createLivro({ nome: 'Livro Original' }).then((livroId) => {
      cy.visit(`/livros/${livroId}/editar`);

      cy.get('[data-cy="input-nome"]').clear().type('Livro Modificado');
      cy.get('[data-cy="btn-salvar"]').click();

      cy.contains('Livro atualizado').should('be.visible');

      // Verificar log de UPDATE
      cy.waitForAuditLog('UPDATE', livroId).then((log) => {
        expect(log.action).to.eq('UPDATE');
        expect(log.old_values.nome).to.eq('Livro Original');
        expect(log.new_values.nome).to.eq('Livro Modificado');
      });
    });
  });

  it('Deve criar múltiplos logs para múltiplas ações', () => {
    cy.createLivro({ nome: 'Livro Multi-Action' }).then((livroId) => {
      // Ação 1: UPDATE nome
      cy.updateLivro(livroId, { nome: 'Nome Atualizado 1' });
      cy.wait(500);

      // Ação 2: UPDATE status
      cy.updateLivro(livroId, { status: 'EM_USO' });
      cy.wait(500);

      // Ação 3: UPDATE nome novamente
      cy.updateLivro(livroId, { nome: 'Nome Atualizado 2' });
      cy.wait(500);

      // Verificar 4 logs: 1 CREATE + 3 UPDATE
      cy.getAuditLogs({ resource_id: livroId }).then((logs) => {
        expect(logs).to.have.length(4);
        expect(logs.filter((l) => l.action === 'CREATE')).to.have.length(1);
        expect(logs.filter((l) => l.action === 'UPDATE')).to.have.length(3);
      });
    });
  });
});
```

---

## TC-E2E-002: Log de Criação Completo

```typescript
// cypress/e2e/audit/create-log.cy.ts
describe('RF050-E2E-002: Log de Criação Completo', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
  });

  it('Deve criar log completo com todos os campos', () => {
    const livroData = {
      nome: 'Livro Completo',
      numero: 42,
      status: 'ABERTO',
      data_abertura: '2025-01-01',
    };

    cy.visit('/livros/novo');

    cy.get('[data-cy="input-nome"]').type(livroData.nome);
    cy.get('[data-cy="input-numero"]').type(String(livroData.numero));
    cy.get('[data-cy="select-status"]').select(livroData.status);
    cy.get('[data-cy="input-data-abertura"]').type(livroData.data_abertura);
    cy.get('[data-cy="btn-salvar"]').click();

    cy.url().then((url) => {
      const livroId = url.split('/').pop()!;

      cy.waitForAuditLog('CREATE', livroId).then((log) => {
        // Validar campos principais
        expect(log.id).to.match(
          /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i
        );
        expect(log.timestamp).to.exist;
        expect(new Date(log.timestamp)).to.be.instanceOf(Date);

        // Validar contexto
        expect(log.tenant_id).to.eq(Cypress.env('TENANT_ID'));
        expect(log.user.email).to.eq(Cypress.env('ADMIN_EMAIL'));
        expect(log.session_id).to.exist;

        // Validar ação
        expect(log.action).to.eq('CREATE');
        expect(log.resource_type).to.eq('livro');
        expect(log.resource_id).to.eq(livroId);

        // Validar valores
        expect(log.old_values).to.be.null;
        expect(log.new_values).to.deep.include(livroData);

        // Validar status
        expect(log.status).to.eq('SUCCESS');
        expect(log.error_message).to.not.exist;

        // Validar contexto técnico
        expect(log.ip_address).to.exist;
        expect(log.user_agent).to.include('Cypress');
        expect(log.request_id).to.exist;
        expect(log.duration_ms).to.be.a('number');

        // Validar integridade
        expect(log.hash).to.match(/^[a-f0-9]{64}$/);
        expect(log.previous_hash).to.exist;
      });
    });
  });

  it('Deve capturar IP e user agent corretos', () => {
    cy.createLivro({ nome: 'Test IP' }).then((livroId) => {
      cy.waitForAuditLog('CREATE', livroId).then((log) => {
        expect(log.ip_address).to.match(
          /^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$/
        );
        expect(log.user_agent).to.be.a('string');
        expect(log.user_agent.length).to.be.greaterThan(0);
      });
    });
  });

  it('Deve gerar hash válido', () => {
    cy.createLivro({ nome: 'Test Hash' }).then((livroId) => {
      cy.waitForAuditLog('CREATE', livroId).then((log) => {
        // Hash deve ser SHA-256 (64 chars hexadecimal)
        expect(log.hash).to.match(/^[a-f0-9]{64}$/);

        // Previous hash deve existir
        expect(log.previous_hash).to.exist;
        expect(log.previous_hash).to.be.a('string');
      });
    });
  });
});
```

---

## TC-E2E-003: Log de Atualização com Diff

```typescript
// cypress/e2e/audit/update-log.cy.ts
describe('RF050-E2E-003: Log de Atualização com Diff', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
  });

  it('Deve registrar old_values e new_values corretamente', () => {
    const initialData = {
      nome: 'Nome Inicial',
      numero: 1,
      status: 'ABERTO',
    };

    const updatedData = {
      nome: 'Nome Atualizado',
      status: 'EM_USO',
    };

    cy.createLivro(initialData).then((livroId) => {
      cy.updateLivro(livroId, updatedData);

      cy.waitForAuditLog('UPDATE', livroId).then((log) => {
        // old_values deve conter valores antes da alteração
        expect(log.old_values).to.deep.include({
          nome: initialData.nome,
          status: initialData.status,
        });

        // new_values deve conter valores após alteração
        expect(log.new_values).to.deep.include(updatedData);

        // Campos não alterados não devem aparecer (ou devem ser iguais)
        if (log.old_values.numero) {
          expect(log.old_values.numero).to.eq(log.new_values.numero);
        }
      });
    });
  });

  it('Deve registrar apenas campos alterados', () => {
    cy.createLivro({
      nome: 'Livro',
      numero: 5,
      status: 'ABERTO',
    }).then((livroId) => {
      // Alterar apenas status
      cy.updateLivro(livroId, { status: 'ENCERRADO' });

      cy.waitForAuditLog('UPDATE', livroId).then((log) => {
        expect(log.old_values.status).to.eq('ABERTO');
        expect(log.new_values.status).to.eq('ENCERRADO');

        // Nome não deve aparecer (ou deve ser igual em old e new)
        if (log.old_values.nome && log.new_values.nome) {
          expect(log.old_values.nome).to.eq(log.new_values.nome);
        }
      });
    });
  });

  it('Deve preservar tipos de dados no diff', () => {
    cy.createLivro({
      nome: 'Livro Tipos',
      numero: 10,
      folhas_usadas: 50,
    }).then((livroId) => {
      cy.updateLivro(livroId, { folhas_usadas: 100 });

      cy.waitForAuditLog('UPDATE', livroId).then((log) => {
        // Número deve ser number, não string
        expect(log.old_values.folhas_usadas).to.be.a('number');
        expect(log.old_values.folhas_usadas).to.eq(50);
        expect(log.new_values.folhas_usadas).to.be.a('number');
        expect(log.new_values.folhas_usadas).to.eq(100);
      });
    });
  });
});
```

---

## TC-E2E-005: Log de Login

```typescript
// cypress/e2e/audit/login-audit.cy.ts
describe('RF050-E2E-005: Log de Login', () => {
  beforeEach(() => {
    cy.task('db:clean');
  });

  it('Deve registrar login bem-sucedido', () => {
    cy.visit('/login');

    cy.get('[data-cy="input-email"]').type(Cypress.env('ADMIN_EMAIL'));
    cy.get('[data-cy="input-password"]').type(Cypress.env('ADMIN_PASSWORD'));
    cy.get('[data-cy="btn-login"]').click();

    cy.url().should('include', '/dashboard');

    // Buscar log de LOGIN
    cy.wait(1000); // Aguardar log ser criado
    cy.getAuditLogs({ action: 'LOGIN' }).then((logs) => {
      expect(logs).to.have.length.at.least(1);

      const log = logs[0];
      expect(log.action).to.eq('LOGIN');
      expect(log.status).to.eq('SUCCESS');
      expect(log.resource_type).to.eq('auth');
      expect(log.user.email).to.eq(Cypress.env('ADMIN_EMAIL'));

      // Validar sessão
      expect(log.session_id).to.exist;
      expect(log.session_id).to.match(/^[0-9a-f-]{36}$/);

      // Validar new_values
      expect(log.new_values).to.have.property('auth_method', 'password');
      expect(log.new_values).to.have.property('device_type');

      // IP e user agent
      expect(log.ip_address).to.exist;
      expect(log.user_agent).to.exist;
    });
  });

  it('Deve registrar login falho', () => {
    cy.visit('/login');

    cy.get('[data-cy="input-email"]').type(Cypress.env('ADMIN_EMAIL'));
    cy.get('[data-cy="input-password"]').type('senha_errada');
    cy.get('[data-cy="btn-login"]').click();

    cy.contains('Credenciais inválidas').should('be.visible');

    cy.wait(1000);
    cy.getAuditLogs({ action: 'LOGIN_FAILED' }).then((logs) => {
      expect(logs).to.have.length.at.least(1);

      const log = logs[0];
      expect(log.action).to.eq('LOGIN_FAILED');
      expect(log.status).to.eq('ERROR');
      expect(log.error_message).to.include('Credenciais inválidas');
      expect(log.new_values.failure_reason).to.eq('invalid_password');
    });
  });
});
```

---

## TC-E2E-008: Log de Acesso Negado

```typescript
// cypress/e2e/audit/access-denied.cy.ts
describe('RF050-E2E-008: Log de Acesso Negado', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('USER_EMAIL'), Cypress.env('USER_PASSWORD'));
  });

  it('Deve registrar acesso negado a funcionalidade administrativa', () => {
    // Tentar acessar página admin
    cy.visit('/admin/configuracoes', { failOnStatusCode: false });

    cy.contains('Acesso negado').should('be.visible');

    cy.wait(1000);
    cy.getAuditLogs({ status: 'DENIED' }).then((logs) => {
      expect(logs).to.have.length.at.least(1);

      const log = logs[0];
      expect(log.status).to.eq('DENIED');
      expect(log.error_message).to.include('Acesso negado');
      expect(log.new_values.denial_reason).to.exist;
    });
  });

  it('Deve registrar tentativa de DELETE sem permissão', () => {
    cy.createLivro({ nome: 'Livro para Teste DELETE' }).then((livroId) => {
      // Tentar deletar via API
      cy.request({
        method: 'DELETE',
        url: `${Cypress.config('apiUrl')}/api/livros/${livroId}`,
        failOnStatusCode: false,
      }).then((response) => {
        expect(response.status).to.eq(403);

        cy.wait(1000);
        cy.getAuditLogs({
          action: 'DELETE',
          status: 'DENIED',
          resource_id: livroId,
        }).then((logs) => {
          expect(logs).to.have.length(1);

          const log = logs[0];
          expect(log.action).to.eq('DELETE');
          expect(log.status).to.eq('DENIED');
          expect(log.resource_id).to.eq(livroId);
        });
      });
    });
  });
});
```

---

## TC-E2E-015: Timeline de Recurso

```typescript
// cypress/e2e/audit/resource-timeline.cy.ts
describe('RF050-E2E-015: Timeline de Recurso', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
  });

  it('Deve exibir timeline completa de um livro', () => {
    const livroName = `Livro Timeline ${Date.now()}`;

    // Criar livro
    cy.createLivro({ nome: livroName }).then((livroId) => {
      // Fazer múltiplas alterações
      cy.updateLivro(livroId, { nome: `${livroName} - V2` });
      cy.wait(500);
      cy.updateLivro(livroId, { status: 'EM_USO' });
      cy.wait(500);
      cy.updateLivro(livroId, { status: 'ENCERRADO' });
      cy.wait(500);

      // Acessar timeline
      cy.visit(`/auditoria/recurso/livro/${livroId}`);

      // Verificar eventos
      cy.get('[data-cy="timeline-event"]').should('have.length', 4); // 1 CREATE + 3 UPDATE

      // Verificar ordem cronológica (mais recente primeiro)
      cy.get('[data-cy="timeline-event"]').first().should('contain', 'ENCERRADO');
      cy.get('[data-cy="timeline-event"]').last().should('contain', 'CRIADO');

      // Verificar resumo de alterações
      cy.get('[data-cy="timeline-event"]')
        .contains('V2')
        .should('be.visible');
      cy.get('[data-cy="timeline-event"]')
        .contains('EM_USO')
        .should('be.visible');
    });
  });

  it('Deve permitir expandir detalhes de evento', () => {
    cy.createLivro({ nome: 'Livro Detalhes' }).then((livroId) => {
      cy.visit(`/auditoria/recurso/livro/${livroId}`);

      cy.get('[data-cy="timeline-event"]').first().within(() => {
        cy.get('[data-cy="btn-ver-detalhes"]').click();
      });

      cy.get('[data-cy="event-details"]').should('be.visible');
      cy.get('[data-cy="event-hash"]').should('exist');
      cy.get('[data-cy="event-ip"]').should('exist');
      cy.get('[data-cy="event-user-agent"]').should('exist');
    });
  });
});
```

---

## TC-E2E-016: Verificação de Integridade

```typescript
// cypress/e2e/audit/integrity-check.cy.ts
describe('RF050-E2E-016: Verificação de Integridade', () => {
  beforeEach(() => {
    cy.task('db:clean');
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
  });

  it('Deve verificar integridade de hash chain', () => {
    // Criar múltiplos logs
    const promises = [];
    for (let i = 0; i < 10; i++) {
      promises.push(cy.createLivro({ nome: `Livro ${i}`, numero: i + 1 }));
    }

    // Aguardar todos serem criados
    cy.wrap(Promise.all(promises)).then(() => {
      cy.wait(2000); // Aguardar logs serem criados

      // Solicitar verificação
      cy.request({
        method: 'POST',
        url: `${Cypress.config('apiUrl')}/api/audit-logs/verify-chain`,
        body: {
          tenant_id: Cypress.env('TENANT_ID'),
          start_date: new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString(),
          end_date: new Date().toISOString(),
        },
      }).then((response) => {
        expect(response.status).to.eq(200);
        expect(response.body.status).to.eq('VALID');
        expect(response.body.all_valid).to.be.true;
        expect(response.body.logs_verified).to.be.at.least(10);
        expect(response.body.broken_links).to.be.empty;
      });
    });
  });

  it('Deve verificar integridade via UI', () => {
    // Criar alguns logs
    cy.createLivro({ nome: 'Livro 1' });
    cy.createLivro({ nome: 'Livro 2' });
    cy.createLivro({ nome: 'Livro 3' });

    cy.wait(2000);

    cy.visit('/auditoria/integridade');

    cy.get('[data-cy="btn-verificar-chain"]').click();

    cy.contains('Verificando integridade', { timeout: 1000 }).should(
      'be.visible'
    );

    cy.contains('Chain íntegra', { timeout: 10000 }).should('be.visible');

    cy.get('[data-cy="verification-result"]').should(
      'have.class',
      'bg-green-100'
    );
  });
});
```

---

## TC-E2E-019: Fluxo Completo

```typescript
// cypress/e2e/audit/complete-flow.cy.ts
describe('RF050-E2E-019: Fluxo Completo de Auditoria', () => {
  let livroId: string;
  const livroNome = `Livro Fluxo Completo ${Date.now()}`;

  beforeEach(() => {
    cy.task('db:clean');
  });

  it('Passo 1: Login', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
    cy.visit('/dashboard');
  });

  it('Passo 2: Criar Livro', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));

    cy.visit('/livros/novo');
    cy.get('[data-cy="input-nome"]').type(livroNome);
    cy.get('[data-cy="input-numero"]').type('999');
    cy.get('[data-cy="select-status"]').select('ABERTO');
    cy.get('[data-cy="btn-salvar"]').click();

    cy.url().then((url) => {
      livroId = url.split('/').pop()!;
      cy.wrap(livroId).as('livroId');
    });
  });

  it('Passo 3: Editar Livro', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
    cy.get('@livroId').then((id) => {
      cy.visit(`/livros/${id}/editar`);
      cy.get('[data-cy="input-nome"]').clear().type(`${livroNome} - Editado`);
      cy.get('[data-cy="btn-salvar"]').click();
    });
  });

  it('Passo 4: Visualizar Logs', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
    cy.get('@livroId').then((id) => {
      cy.visit('/auditoria');
      cy.get('[data-cy="filter-resource-type"]').select('livro');
      cy.get('[data-cy="filter-resource-id"]').type(id as string);
      cy.get('[data-cy="btn-aplicar-filtros"]').click();

      cy.get('[data-cy="audit-log-row"]').should('have.length', 2);
    });
  });

  it('Passo 5: Ver Detalhes e Diff', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
    cy.visit('/auditoria');

    cy.get('[data-cy="audit-log-row"]').contains('UPDATE').click();

    cy.get('[data-cy="diff-viewer"]').should('be.visible');
    cy.get('[data-cy="diff-field-nome"]').should('exist');
  });

  it('Passo 6: Ver Timeline', () => {
    cy.login(Cypress.env('ADMIN_EMAIL'), Cypress.env('ADMIN_PASSWORD'));
    cy.get('@livroId').then((id) => {
      cy.visit(`/auditoria/recurso/livro/${id}`);
      cy.get('[data-cy="timeline-event"]').should('have.length', 2);
    });
  });
});
```

---

## Hooks de Setup/Teardown

```typescript
// cypress/support/e2e.ts
beforeEach(() => {
  // Limpar cookies e storage
  cy.clearCookies();
  cy.clearLocalStorage();

  // Resetar estado do servidor (se necessário)
  cy.task('db:clean');
});

after(() => {
  // Limpeza final
  cy.task('db:clean');
});
```

---

## Scripts Package.json

```json
{
  "scripts": {
    "cy:open": "cypress open",
    "cy:run": "cypress run",
    "cy:run:chrome": "cypress run --browser chrome",
    "cy:run:firefox": "cypress run --browser firefox",
    "cy:run:audit": "cypress run --spec 'cypress/e2e/audit/**/*.cy.ts'",
    "cy:run:headed": "cypress run --headed --no-exit",
    "test:e2e": "start-server-and-test 'npm run dev' http://localhost:3000 'npm run cy:run'"
  }
}
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial dos test cases E2E |
