# Casos de Teste E2E - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**CN Relacionado:** CN-RF001-E2E
**MT Relacionado:** MT-RF001-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Fluxos Criticos | 3 | TC-E2E-06 a TC-E2E-08 |
| Seguranca E2E | 4 | TC-E2E-09 a TC-E2E-12 |
| **TOTAL** | **12** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 12 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright

**Ambiente:** Staging/Test (banco real, nao mockado)

---

## Happy Path

### TC-E2E-01 - Login completo ate dashboard

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Pre-condicoes
- Ambiente de teste disponivel
- Usuario MT-E2E-USER-01 cadastrado
- Banco de dados com dados de teste

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Navegar para /login | - | Pagina de login carrega |
| 2 | Preencher email | admin@cartorio-a.com.br | Campo preenchido |
| 3 | Preencher senha | Admin@123 | Campo preenchido |
| 4 | Clicar em Entrar | - | Loading visivel |
| 5 | Aguardar redirect | - | URL = /dashboard |
| 6 | Verificar header | - | Nome do cartorio visivel |
| 7 | Verificar menu | - | Opcoes de admin visiveis |

#### Codigo Cypress

```typescript
describe('RF001 - Login E2E', () => {
  it('TC-E2E-01: Login completo ate dashboard', () => {
    // Arrange
    cy.visit('/login');

    // Act
    cy.get('[data-testid="email-input"]').type('admin@cartorio-a.com.br');
    cy.get('[data-testid="password-input"]').type('Admin@123');
    cy.get('[data-testid="login-button"]').click();

    // Assert - Redirect
    cy.url().should('include', '/dashboard');

    // Assert - Header
    cy.get('[data-testid="tenant-name"]')
      .should('be.visible')
      .and('contain', 'Cartorio do 1o Oficio');

    // Assert - Menu
    cy.get('[data-testid="nav-menu"]').within(() => {
      cy.contains('Dashboard').should('be.visible');
      cy.contains('Livros').should('be.visible');
      cy.contains('Configuracoes').should('be.visible');
    });

    // Assert - Token armazenado
    cy.window().its('localStorage.access_token').should('exist');
  });
});
```

#### Criterios de Aprovacao
- [ ] Pagina de login carrega sem erros
- [ ] Login realizado com sucesso
- [ ] Redirect para dashboard funciona
- [ ] Nome do tenant visivel no header
- [ ] Token armazenado no localStorage
- [ ] Tempo total < 10 segundos

---

### TC-E2E-02 - CRUD completo de livro com isolamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-03, CN-E2E-11 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 60s |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login | MT-E2E-USER-01 | Autenticado |
| 2 | Navegar para Livros | - | Listagem visivel |
| 3 | Clicar em Novo Livro | - | Formulario abre |
| 4 | Preencher formulario | Livro E2E-Test | Campos preenchidos |
| 5 | Clicar em Salvar | - | Livro criado |
| 6 | Verificar na lista | - | Livro aparece |
| 7 | Editar livro | Nova descricao | Livro atualizado |
| 8 | Excluir livro | - | Livro removido |

#### Codigo Cypress

```typescript
describe('RF001 - CRUD Livro E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-02: CRUD completo de livro', () => {
    const livroNumero = `E2E-${Date.now()}`;

    // CREATE
    cy.visit('/livros');
    cy.get('[data-testid="new-livro-button"]').click();
    cy.get('[data-testid="livro-numero"]').type(livroNumero);
    cy.get('[data-testid="livro-tipo"]').select('ESCRITURAS');
    cy.get('[data-testid="livro-competencia"]').select('NOTAS');
    cy.get('[data-testid="save-button"]').click();

    // Verificar toast de sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro criado com sucesso');

    // READ - Verificar na listagem
    cy.get('[data-testid="livros-table"]')
      .should('contain', livroNumero);

    // UPDATE
    cy.contains('tr', livroNumero)
      .find('[data-testid="edit-button"]')
      .click();
    cy.get('[data-testid="livro-observacao"]').type('Atualizado via E2E');
    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro atualizado');

    // DELETE
    cy.contains('tr', livroNumero)
      .find('[data-testid="delete-button"]')
      .click();
    cy.get('[data-testid="confirm-delete"]').click();

    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro excluido');

    // Verificar remocao da lista
    cy.get('[data-testid="livros-table"]')
      .should('not.contain', livroNumero);
  });
});
```

#### Verificacao de Isolamento (Banco)

```typescript
// cypress/support/commands.ts
Cypress.Commands.add('verifyTenantIsolation', (livroId: string, expectedTenantId: string) => {
  cy.task('db:query', {
    query: 'SELECT tenant_id FROM livros WHERE id = $1',
    values: [livroId]
  }).then((result) => {
    expect(result.rows[0].tenant_id).to.equal(expectedTenantId);
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado com tenant_id correto
- [ ] Livro aparece na listagem
- [ ] Edicao funciona corretamente
- [ ] Exclusao remove o livro
- [ ] Todas as operacoes isoladas por tenant

---

### TC-E2E-03 - Listagem filtra por tenant automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-USER-01, MT-E2E-LIVROS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Pre-condicoes
- 5 livros no Tenant A
- 3 livros no Tenant B

#### Codigo Cypress

```typescript
describe('RF001 - Isolamento de Listagem', () => {
  it('TC-E2E-03: Listagem filtra por tenant', () => {
    // Login como usuario do Tenant A
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/livros');

    // Contar livros na tabela
    cy.get('[data-testid="livros-table"] tbody tr')
      .should('have.length', 5);

    // Verificar que todos pertencem ao Tenant A
    cy.get('[data-testid="livros-table"] tbody tr').each(($row) => {
      // Nao deve existir coluna de tenant visivel
      cy.wrap($row).should('not.contain', 'Cartorio do 2o Oficio');
    });

    // Interceptar requisicao para verificar filtro
    cy.intercept('GET', '/api/livros*').as('getLivros');
    cy.reload();
    cy.wait('@getLivros').then((interception) => {
      // Verificar que resposta contem apenas 5 livros
      expect(interception.response.body.items).to.have.length(5);

      // Verificar tenant_id em cada livro
      interception.response.body.items.forEach((livro) => {
        expect(livro.tenant_id).to.equal('550e8400-e29b-41d4-a716-446655440000');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Apenas 5 livros listados
- [ ] Todos pertencem ao Tenant A
- [ ] Nenhum livro do Tenant B visivel

---

### TC-E2E-04 - Logout limpa sessao completamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF001 - Logout E2E', () => {
  it('TC-E2E-04: Logout limpa sessao', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/dashboard');

    // Verificar token existe
    cy.window().its('localStorage.access_token').should('exist');

    // Logout
    cy.get('[data-testid="user-menu"]').click();
    cy.get('[data-testid="logout-button"]').click();

    // Verificar redirect para login
    cy.url().should('include', '/login');

    // Verificar token removido
    cy.window().its('localStorage.access_token').should('not.exist');

    // Tentar acessar rota protegida
    cy.visit('/dashboard');
    cy.url().should('include', '/login');
  });
});
```

#### Criterios de Aprovacao
- [ ] Usuario redirecionado para login
- [ ] Token removido do localStorage
- [ ] Acesso a rotas protegidas bloqueado

---

## Seguranca E2E

### TC-E2E-09 - Bloqueio de acesso cross-tenant via URL

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-13 |
| **Massa** | MT-E2E-USER-01, MT-E2E-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- ID de livro do Tenant B conhecido

#### Codigo Cypress

```typescript
describe('RF001 - Seguranca Cross-Tenant', () => {
  it('TC-E2E-09: Bloqueio de acesso cross-tenant', () => {
    const livroTenantB = '550e8400-e29b-41d4-a716-446655440105';

    // Login como usuario do Tenant A
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Tentar acessar livro do Tenant B via URL
    cy.visit(`/livros/${livroTenantB}`);

    // Deve mostrar erro 404 ou "Nao encontrado"
    cy.get('[data-testid="error-page"]').should('be.visible');
    cy.contains('Recurso nao encontrado').should('be.visible');

    // Verificar que nao expoe dados do Tenant B
    cy.get('body').should('not.contain', 'Cartorio do 2o Oficio');

    // Verificar log de seguranca (via API ou DB)
    cy.task('db:query', {
      query: `SELECT * FROM security_logs
              WHERE event_type = 'CROSS_TENANT_ACCESS'
              ORDER BY created_at DESC LIMIT 1`
    }).then((result) => {
      expect(result.rows[0].severity).to.equal('CRITICO');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Pagina de erro 404 exibida
- [ ] Nenhum dado do Tenant B visivel
- [ ] Log de seguranca registrado

---

### TC-E2E-10 - Manipulacao de token detectada

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-14 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF001 - Token Manipulation', () => {
  it('TC-E2E-10: Manipulacao de token detectada', () => {
    // Login normal
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Manipular token no localStorage
    cy.window().then((win) => {
      const token = win.localStorage.getItem('access_token');
      const parts = token.split('.');

      // Decodificar payload
      const payload = JSON.parse(atob(parts[1]));

      // Alterar tenant_id
      payload.tenant_id = '550e8400-e29b-41d4-a716-446655440001'; // Tenant B

      // Re-encodar (assinatura invalida)
      const newPayload = btoa(JSON.stringify(payload));
      const manipulatedToken = `${parts[0]}.${newPayload}.${parts[2]}`;

      win.localStorage.setItem('access_token', manipulatedToken);
    });

    // Tentar fazer requisicao com token manipulado
    cy.visit('/livros');

    // Deve mostrar erro de token invalido
    cy.get('[data-testid="session-expired-modal"]').should('be.visible');
    cy.contains('Token invalido').should('be.visible');

    // Clicar em fazer login novamente
    cy.get('[data-testid="relogin-button"]').click();
    cy.url().should('include', '/login');
  });
});
```

#### Criterios de Aprovacao
- [ ] Token manipulado rejeitado
- [ ] Modal de sessao invalida exibido
- [ ] Usuario forcado a relogar

---

### TC-E2E-11 - Dois usuarios de tenants diferentes simultaneos

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-USER-01, MT-E2E-USER-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress (Multi-Session)

```typescript
describe('RF001 - Isolamento Multi-Sessao', () => {
  it('TC-E2E-11: Dois usuarios simultaneos isolados', () => {
    // Sessao 1: Usuario Tenant A
    cy.session('tenant-a', () => {
      cy.visit('/login');
      cy.get('[data-testid="email-input"]').type('admin@cartorio-a.com.br');
      cy.get('[data-testid="password-input"]').type('Admin@123');
      cy.get('[data-testid="login-button"]').click();
      cy.url().should('include', '/dashboard');
    });

    // Verificar dados do Tenant A
    cy.visit('/livros');
    cy.get('[data-testid="livros-table"] tbody tr')
      .should('have.length', 5); // 5 livros do Tenant A

    // Limpar sessao
    cy.clearCookies();
    cy.clearLocalStorage();

    // Sessao 2: Usuario Tenant B
    cy.session('tenant-b', () => {
      cy.visit('/login');
      cy.get('[data-testid="email-input"]').type('operador@cartorio-b.com.br');
      cy.get('[data-testid="password-input"]').type('Oper@123');
      cy.get('[data-testid="login-button"]').click();
      cy.url().should('include', '/dashboard');
    });

    // Verificar dados do Tenant B
    cy.visit('/livros');
    cy.get('[data-testid="livros-table"] tbody tr')
      .should('have.length', 3); // 3 livros do Tenant B

    // Nenhum livro do Tenant A deve aparecer
    cy.get('body').should('not.contain', 'Livro criado pelo Tenant A');
  });
});
```

#### Criterios de Aprovacao
- [ ] Tenant A ve apenas seus 5 livros
- [ ] Tenant B ve apenas seus 3 livros
- [ ] Nenhum vazamento de dados entre sessoes

---

### TC-E2E-12 - Health check acessivel sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-12 |
| **Cenario** | CN-E2E-12 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 5s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF001 - Health Check', () => {
  it('TC-E2E-12: Health check sem autenticacao', () => {
    // Sem login, acessar health
    cy.request({
      method: 'GET',
      url: '/health',
      failOnStatusCode: false
    }).then((response) => {
      expect(response.status).to.eq(200);
      expect(response.body).to.have.property('status', 'healthy');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK sem token
- [ ] Status "healthy" retornado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-01 | RN-001.1 | UC01, UC02 |
| TC-E2E-02 | CN-E2E-03, CN-E2E-11 | MT-E2E-USER-01 | RN-001.1, RN-001.2 | UC02 |
| TC-E2E-03 | CN-E2E-04 | MT-E2E-USER-01 | RN-001.1 | UC02 |
| TC-E2E-04 | CN-E2E-05 | MT-E2E-USER-01 | - | UC01 |
| TC-E2E-09 | CN-E2E-13 | MT-E2E-USER-01 | RN-001.2 | UC03 |
| TC-E2E-10 | CN-E2E-14 | MT-E2E-USER-01 | RN-001.2 | UC03 |
| TC-E2E-11 | CN-E2E-15 | MT-E2E-USER-01/02 | RN-001.1 | UC02 |
| TC-E2E-12 | CN-E2E-12 | N/A | RN-001.3 | UC04 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-E2E-03 | - | - | - |
| TC-E2E-04 | - | - | - |
| TC-E2E-09 | - | - | - |
| TC-E2E-10 | - | - | - |
| TC-E2E-11 | - | - | - |
| TC-E2E-12 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
