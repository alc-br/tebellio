# Casos de Teste E2E - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**CN Relacionado:** CN-RF007-E2E
**MT Relacionado:** MT-RF007-E2E
**Tipo:** End-to-End (Cypress)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade |
|---------------|------------|
| Suspensao E2E | 4 |
| Reativacao E2E | 2 |
| Bloqueio de Acesso | 2 |
| APIs durante Suspensao | 2 |
| Job de Arquivamento | 1 |
| **TOTAL** | **11** |

---

## TC-E2E-01 - Suspender tenant completo

```typescript
describe('TC-E2E-01 - Suspender tenant completo', () => {
  before(() => {
    // Setup: Criar tenant ativo com usuarios
    cy.task('db:seed', 'tenants-active');
    cy.task('db:seed', 'users-tenant-active');
  });

  it('deve suspender tenant com sucesso', () => {
    // Login como Super Admin
    cy.loginAsSuperAdmin('superadmin@gednotarial.com.br', 'SuperAdmin@123');

    // Navegar para lista de tenants
    cy.visit('/admin/tenants');
    cy.contains('Cartorio Teste Suspensao').click();

    // Abrir modal de suspensao
    cy.contains('button', 'Suspender Tenant').click();

    // Preencher formulario
    cy.get('[data-testid="select-motivo"]').select('Inadimplencia');
    cy.get('[data-testid="textarea-observacoes"]').type(
      'Pagamento em atraso ha 90 dias. Notificado em 01/09/2025.'
    );
    cy.get('[data-testid="checkbox-confirmar"]').check();

    // Submeter
    cy.contains('button', 'Suspender').click();

    // Verificar feedback
    cy.contains('Cartorio suspenso com sucesso').should('be.visible');
    cy.get('[data-testid="badge-status"]')
      .should('contain', 'SUSPENSO')
      .and('have.class', 'badge-danger');

    // Verificar botoes
    cy.contains('button', 'Suspender').should('not.exist');
    cy.contains('button', 'Reativar').should('be.visible');

    // Verificar no banco de dados
    cy.task('db:query', {
      sql: 'SELECT status, suspended_at FROM tenants WHERE nome = $1',
      params: ['Cartorio Teste Suspensao']
    }).then((result: any) => {
      expect(result.rows[0].status).to.equal('SUSPENDED');
      expect(result.rows[0].suspended_at).to.not.be.null;
    });
  });

  after(() => {
    cy.task('db:teardown');
  });
});
```

---

## TC-E2E-02 - Reativar tenant

```typescript
describe('TC-E2E-02 - Reativar tenant', () => {
  before(() => {
    cy.task('db:seed', 'tenant-suspended');
  });

  it('deve reativar tenant suspenso', () => {
    cy.loginAsSuperAdmin();

    cy.visit('/admin/tenants');
    cy.contains('Cartorio Suspenso Teste').click();

    // Modal de reativacao
    cy.contains('button', 'Reativar Tenant').click();

    // Verificar informacoes exibidas
    cy.contains('30 dias suspenso').should('be.visible');
    cy.contains('Inadimplencia').should('be.visible');

    // Observacao opcional
    cy.get('[data-testid="textarea-observacao-reativacao"]').type(
      'Pagamento regularizado. Acesso imediato.'
    );

    // Confirmar
    cy.contains('button', 'Reativar').click();

    // Verificar sucesso
    cy.contains('Cartorio reativado com sucesso').should('be.visible');
    cy.get('[data-testid="badge-status"]')
      .should('contain', 'ATIVO')
      .and('have.class', 'badge-success');

    // Verificar DB
    cy.task('db:query', {
      sql: 'SELECT status, suspended_at, reactivated_at FROM tenants WHERE id = $1',
      params: ['550e8400-e29b-41d4-a716-446655440010']
    }).then((result: any) => {
      expect(result.rows[0].status).to.equal('ACTIVE');
      expect(result.rows[0].suspended_at).to.be.null;
      expect(result.rows[0].reactivated_at).to.not.be.null;
    });
  });
});
```

---

## TC-E2E-03 - Bloquear login de usuario de tenant suspenso

```typescript
describe('TC-E2E-03 - Bloqueio de login', () => {
  before(() => {
    cy.task('db:seed', 'tenant-suspended-with-user');
  });

  it('deve bloquear login e exibir mensagem apropriada', () => {
    cy.visit('/login');

    // Tentar login
    cy.get('[data-testid="input-email"]').type('admin@suspenso.com.br');
    cy.get('[data-testid="input-senha"]').type('Admin@123');
    cy.contains('button', 'Entrar').click();

    // Verificar modal de bloqueio
    cy.contains('Acesso Bloqueado').should('be.visible');
    cy.contains('temporariamente suspenso').should('be.visible');
    cy.contains('suporte@gednotarial.com.br').should('be.visible');

    // Verificar que nao foi redirecionado
    cy.url().should('include', '/login');

    // Verificar que nao ha token no localStorage
    cy.window().then((win) => {
      expect(win.localStorage.getItem('access_token')).to.be.null;
    });
  });
});
```

---

## TC-E2E-04 - APIs GET permitidas, POST bloqueadas

```typescript
describe('TC-E2E-04 - APIs durante suspensao', () => {
  let apiToken: string;

  before(() => {
    cy.task('db:seed', 'tenant-suspended-with-data');

    // Gerar token de API para tenant suspenso (bypass para teste)
    cy.task('generateTestToken', {
      userId: 'user-suspended-id',
      tenantId: 'tenant-suspended-id',
      roles: ['Admin']
    }).then((token) => {
      apiToken = token as string;
    });
  });

  it('deve permitir GET mas bloquear POST', () => {
    // Teste GET - Deve funcionar
    cy.request({
      method: 'GET',
      url: '/api/v1/livros',
      headers: {
        Authorization: `Bearer ${apiToken}`
      }
    }).then((response) => {
      expect(response.status).to.equal(200);
      expect(response.body.items).to.have.length.greaterThan(0);
    });

    // Teste POST - Deve ser bloqueado
    cy.request({
      method: 'POST',
      url: '/api/v1/livros',
      headers: {
        Authorization: `Bearer ${apiToken}`
      },
      body: {
        numero: 100,
        competencia: 'NOTAS',
        tipo: 'ESCRITURAS'
      },
      failOnStatusCode: false
    }).then((response) => {
      expect(response.status).to.equal(403);
      expect(response.body.code).to.equal('TENANT_SUSPENDED');
      expect(response.body.message).to.contain('bloqueadas');
    });

    // Verificar que nenhum livro foi criado
    cy.task('db:query', {
      sql: 'SELECT COUNT(*) FROM livros WHERE numero = $1',
      params: [100]
    }).then((result: any) => {
      expect(parseInt(result.rows[0].count)).to.equal(0);
    });
  });
});
```

---

## TC-E2E-05 - Invalidacao de sessoes ao suspender

```typescript
describe('TC-E2E-05 - Invalidacao de sessoes', () => {
  it('deve invalidar todas as sessoes ativas ao suspender', () => {
    cy.task('db:seed', 'tenant-with-3-active-users');

    // Simular 3 usuarios logados
    const users = [
      { email: 'user1@teste.com', password: 'User@123' },
      { email: 'user2@teste.com', password: 'User@123' },
      { email: 'user3@teste.com', password: 'User@123' }
    ];

    // Login de cada usuario e guardar tokens
    const tokens: string[] = [];

    users.forEach((user) => {
      cy.request('POST', '/auth/login', user).then((response) => {
        tokens.push(response.body.access_token);
      });
    });

    // Super Admin suspende tenant
    cy.loginAsSuperAdmin();
    cy.visit('/admin/tenants/550e8400-e29b-41d4-a716-446655440002');
    cy.contains('button', 'Suspender Tenant').click();
    cy.get('[data-testid="select-motivo"]').select('Manutencao');
    cy.get('[data-testid="checkbox-confirmar"]').check();
    cy.contains('button', 'Suspender').click();
    cy.contains('sucesso').should('be.visible');

    // Verificar que todos os 3 tokens estao invalidados
    tokens.forEach((token) => {
      cy.request({
        method: 'GET',
        url: '/api/v1/livros',
        headers: { Authorization: `Bearer ${token}` },
        failOnStatusCode: false
      }).then((response) => {
        expect(response.status).to.equal(403);
      });
    });
  });
});
```

---

## TC-E2E-06 - Fluxo completo: Suspender -> Login bloqueado -> Reativar -> Login OK

```typescript
describe('TC-E2E-06 - Fluxo completo de suspensao e reativacao', () => {
  const userCredentials = {
    email: 'admin@fluxocompleto.com.br',
    password: 'Admin@123'
  };

  before(() => {
    cy.task('db:seed', 'tenant-for-full-flow');
  });

  it('deve executar fluxo completo', () => {
    // 1. Usuario faz login normalmente
    cy.login(userCredentials.email, userCredentials.password);
    cy.url().should('include', '/dashboard');
    cy.contains('Dashboard').should('be.visible');

    // 2. Usuario cria um livro (para validar que esta funcionando)
    cy.visit('/livros');
    cy.contains('button', 'Novo Livro').click();
    cy.get('[data-testid="input-numero"]').type('50');
    cy.get('[data-testid="select-competencia"]').select('NOTAS');
    cy.contains('button', 'Salvar').click();
    cy.contains('Livro criado').should('be.visible');

    // 3. Logout
    cy.get('[data-testid="menu-usuario"]').click();
    cy.contains('Sair').click();

    // 4. Super Admin suspende tenant
    cy.loginAsSuperAdmin();
    cy.visit('/admin/tenants');
    cy.contains('Cartorio Fluxo Completo').click();
    cy.contains('button', 'Suspender Tenant').click();
    cy.get('[data-testid="select-motivo"]').select('Inadimplencia');
    cy.get('[data-testid="checkbox-confirmar"]').check();
    cy.contains('button', 'Suspender').click();
    cy.contains('suspenso com sucesso').should('be.visible');
    cy.logout();

    // 5. Usuario tenta login - deve ser bloqueado
    cy.visit('/login');
    cy.get('[data-testid="input-email"]').type(userCredentials.email);
    cy.get('[data-testid="input-senha"]').type(userCredentials.password);
    cy.contains('button', 'Entrar').click();
    cy.contains('Acesso Bloqueado').should('be.visible');
    cy.contains('Entendi').click();

    // 6. Super Admin reativa tenant
    cy.loginAsSuperAdmin();
    cy.visit('/admin/tenants');
    cy.contains('Cartorio Fluxo Completo').click();
    cy.contains('button', 'Reativar Tenant').click();
    cy.contains('button', 'Reativar').click();
    cy.contains('reativado com sucesso').should('be.visible');
    cy.logout();

    // 7. Usuario faz login com sucesso
    cy.login(userCredentials.email, userCredentials.password);
    cy.url().should('include', '/dashboard');

    // 8. Usuario cria outro livro para validar que tudo voltou ao normal
    cy.visit('/livros');
    cy.contains('button', 'Novo Livro').click();
    cy.get('[data-testid="input-numero"]').type('51');
    cy.get('[data-testid="select-competencia"]').select('NOTAS');
    cy.contains('button', 'Salvar').click();
    cy.contains('Livro criado').should('be.visible');

    // Verificar que ambos os livros foram criados
    cy.visit('/livros');
    cy.contains('Livro 50').should('be.visible');
    cy.contains('Livro 51').should('be.visible');
  });
});
```

---

## TC-E2E-07 - Job de arquivamento (simulado)

```typescript
describe('TC-E2E-07 - Job de arquivamento', () => {
  before(() => {
    cy.task('db:seed', 'tenant-91-days-suspended');
  });

  it('deve identificar tenant elegivel e enviar notificacao', () => {
    // Executar job manualmente via task
    cy.task('runArchivalJob').then((result: any) => {
      expect(result.eligibleTenants).to.have.length(1);
      expect(result.eligibleTenants[0].id).to.equal(
        '550e8400-e29b-41d4-a716-446655440021'
      );
    });

    // Verificar que email foi enfileirado
    cy.task('db:query', {
      sql: `SELECT * FROM email_queue
            WHERE type = 'archival_notification'
            ORDER BY created_at DESC LIMIT 1`
    }).then((result: any) => {
      expect(result.rows.length).to.equal(1);
      expect(result.rows[0].to).to.contain('superadmin@');
      expect(result.rows[0].subject).to.contain('arquivado');
    });

    // Verificar que campo archival_notified_at foi preenchido
    cy.task('db:query', {
      sql: 'SELECT archival_notified_at FROM tenants WHERE id = $1',
      params: ['550e8400-e29b-41d4-a716-446655440021']
    }).then((result: any) => {
      expect(result.rows[0].archival_notified_at).to.not.be.null;
    });
  });
});
```

---

## Comandos Cypress Customizados

### cypress/support/commands.ts

```typescript
// Login como Super Admin
Cypress.Commands.add('loginAsSuperAdmin', (email?: string, password?: string) => {
  cy.request('POST', '/auth/login', {
    email: email || 'superadmin@gednotarial.com.br',
    password: password || 'SuperAdmin@123'
  }).then((response) => {
    window.localStorage.setItem('access_token', response.body.access_token);
  });
});

// Login comum
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.visit('/login');
  cy.get('[data-testid="input-email"]').type(email);
  cy.get('[data-testid="input-senha"]').type(password);
  cy.contains('button', 'Entrar').click();
  cy.url().should('not.include', '/login');
});

// Logout
Cypress.Commands.add('logout', () => {
  cy.get('[data-testid="menu-usuario"]').click();
  cy.contains('Sair').click();
  cy.url().should('include', '/login');
});
```

---

## Tasks Cypress

### cypress/plugins/index.ts

```typescript
module.exports = (on, config) => {
  on('task', {
    // Seed database
    'db:seed': async (seedName: string) => {
      const { execSync } = require('child_process');
      execSync(`npm run db:seed -- ${seedName}`);
      return null;
    },

    // Query database
    'db:query': async ({ sql, params }: { sql: string; params: any[] }) => {
      const { Pool } = require('pg');
      const pool = new Pool({ connectionString: process.env.DATABASE_URL });
      const result = await pool.query(sql, params);
      await pool.end();
      return result;
    },

    // Teardown database
    'db:teardown': async () => {
      const { execSync } = require('child_process');
      execSync('npm run db:teardown');
      return null;
    },

    // Generate test token
    'generateTestToken': async (payload: any) => {
      const jwt = require('jsonwebtoken');
      return jwt.sign(payload, process.env.JWT_SECRET, { expiresIn: '1h' });
    },

    // Run archival job
    'runArchivalJob': async () => {
      const { ArchivalJob } = require('../../src/jobs/archival-job');
      const job = new ArchivalJob();
      const result = await job.run();
      return result;
    }
  });
};
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
