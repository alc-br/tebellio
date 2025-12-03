# Test Cases E2E - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** Cypress
**Linguagem:** TypeScript

---

## Setup de Testes E2E

### Dependencias

```json
{
  "devDependencies": {
    "cypress": "^13.6.0",
    "@cypress/webpack-preprocessor": "^6.0.0",
    "cypress-axe": "^1.5.0",
    "cypress-file-upload": "^5.0.8",
    "cypress-real-events": "^1.11.0",
    "@types/cypress": "^1.1.3",
    "ts-loader": "^9.5.0",
    "typescript": "^5.3.0"
  }
}
```

### Configuracao Cypress

```typescript
// cypress.config.ts
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
    supportFile: 'cypress/support/e2e.ts',
    video: false,
    screenshotOnRunFailure: true,
    viewportWidth: 1920,
    viewportHeight: 1080,
    defaultCommandTimeout: 10000,
    requestTimeout: 15000,
    responseTimeout: 15000,
    env: {
      apiUrl: 'http://localhost:3001/api/v1',
      testUser: 'admin@cartorio.com',
      testPassword: 'Admin@123'
    }
  }
});
```

### Setup de Suporte

```typescript
// cypress/support/e2e.ts
import './commands';
import 'cypress-axe';

// Prevenir falhas de testes nao capturadas
Cypress.on('uncaught:exception', (err, runnable) => {
  // Retornar false previne que o Cypress falhe o teste
  if (err.message.includes('ResizeObserver')) {
    return false;
  }
  return true;
});

// Before each test
beforeEach(() => {
  // Limpa local storage e cookies
  cy.clearLocalStorage();
  cy.clearCookies();
});
```

---

## Commands Customizados

### Auth Commands

```typescript
// cypress/support/commands/auth.commands.ts
declare global {
  namespace Cypress {
    interface Chainable {
      login(email?: string, password?: string): Chainable<void>;
      logout(): Chainable<void>;
      getAuthToken(): Chainable<string>;
    }
  }
}

Cypress.Commands.add('login', (
  email = Cypress.env('testUser'),
  password = Cypress.env('testPassword')
) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('input[name="email"]').type(email);
    cy.get('input[name="password"]').type(password);
    cy.get('button[type="submit"]').click();
    cy.url().should('not.include', '/login');
    cy.window().its('localStorage.token').should('exist');
  });
});

Cypress.Commands.add('logout', () => {
  cy.window().then((win) => {
    win.localStorage.clear();
  });
  cy.visit('/login');
});

Cypress.Commands.add('getAuthToken', () => {
  return cy.window().then((win) => {
    return win.localStorage.getItem('token') || '';
  });
});
```

### Audit Logs Commands

```typescript
// cypress/support/commands/audit-logs.commands.ts
declare global {
  namespace Cypress {
    interface Chainable {
      visitAuditLogs(): Chainable<void>;
      waitForLogsToLoad(): Chainable<void>;
      applyFilters(filters: Record<string, any>): Chainable<void>;
      searchLogs(query: string): Chainable<void>;
      openLogDetail(index: number): Chainable<void>;
      exportLogs(format: 'csv' | 'json'): Chainable<void>;
    }
  }
}

Cypress.Commands.add('visitAuditLogs', () => {
  cy.visit('/auditoria/logs');
  cy.waitForLogsToLoad();
});

Cypress.Commands.add('waitForLogsToLoad', () => {
  cy.get('[data-testid="table-skeleton"]').should('not.exist');
  cy.get('[data-testid="logs-table"]').should('be.visible');
});

Cypress.Commands.add('applyFilters', (filters) => {
  if (filters.status) {
    cy.get('[data-testid="filter-status"]').click();
    cy.get(`[data-value="${filters.status}"]`).click();
  }

  if (filters.actions) {
    cy.get('[data-testid="filter-actions"]').click();
    filters.actions.forEach((action: string) => {
      cy.get(`[data-value="${action}"]`).click();
    });
    // Fecha dropdown
    cy.get('body').click(0, 0);
  }

  if (filters.resourceType) {
    cy.get('[data-testid="filter-resource-type"]').click();
    cy.get(`[data-value="${filters.resourceType}"]`).click();
  }

  cy.get('button').contains('Pesquisar').click();
  cy.waitForLogsToLoad();
});

Cypress.Commands.add('searchLogs', (query) => {
  cy.get('[data-testid="quick-search"]').type(query);
  cy.wait(500); // Debounce
  cy.waitForLogsToLoad();
});

Cypress.Commands.add('openLogDetail', (index = 0) => {
  cy.get('[data-testid="logs-table"] tbody tr').eq(index).click();
  cy.get('[data-testid="log-detail-modal"]').should('be.visible');
});

Cypress.Commands.add('exportLogs', (format = 'csv') => {
  cy.get('button').contains('Exportar').click();
  cy.get('[data-testid="export-dialog"]').should('be.visible');
  cy.get(`input[value="${format}"]`).click();
  cy.get('button').contains('Exportar').click();
});
```

---

## Test Cases E2E

### TC-E2E-001: Jornada Completa de Consulta

**Cenario:** CN-E2E-001
**Prioridade:** Alta

```typescript
// cypress/e2e/audit-logs/complete-journey.cy.ts
describe('TC-E2E-001: Jornada Completa de Consulta', () => {
  beforeEach(() => {
    cy.login();
  });

  it('deve completar jornada de consulta de ponta a ponta', () => {
    // 1. Acessa pagina de logs
    cy.visit('/auditoria/logs');

    // 2. Verifica titulo
    cy.contains('h1', 'Logs de Auditoria').should('be.visible');

    // 3. Aguarda carregamento
    cy.waitForLogsToLoad();

    // 4. Verifica que logs foram carregados
    cy.get('[data-testid="logs-table"] tbody tr')
      .should('have.length.at.least', 1);

    // 5. Verifica informacoes de paginacao
    cy.contains(/Exibindo .* de .* registros/i).should('be.visible');

    // 6. Verifica que controles estao visiveis
    cy.get('button').contains('Exportar').should('be.visible');
    cy.get('button').contains('Pesquisar').should('be.visible');
  });

  it('deve exibir filtros default (ultimas 24h)', () => {
    cy.visitAuditLogs();

    // Verifica que filtro de periodo esta aplicado
    cy.get('[data-testid="filter-date-from"]').should('have.value');
    cy.get('[data-testid="filter-date-to"]').should('have.value');

    // Verifica badge de filtros aplicados
    cy.contains(/filtros aplicados/i).should('be.visible');
  });

  it('deve navegar entre paginas', () => {
    cy.visitAuditLogs();

    // Botao anterior desabilitado na primeira pagina
    cy.get('button[aria-label*="Anterior"]').should('be.disabled');

    // Clica em proxima
    cy.get('button[aria-label*="Proxima"]').click();

    // Aguarda carregamento
    cy.waitForLogsToLoad();

    // URL atualizada
    cy.url().should('include', 'page=2');

    // Botao anterior habilitado
    cy.get('button[aria-label*="Anterior"]').should('not.be.disabled');
  });
});
```

---

### TC-E2E-002: Aplicar Filtros

**Cenario:** CN-E2E-002
**Prioridade:** Alta

```typescript
describe('TC-E2E-002: Aplicar Filtros', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve aplicar filtro de status', () => {
    // Aplica filtro
    cy.applyFilters({ status: 'ERROR' });

    // Verifica URL
    cy.url().should('include', 'status=ERROR');

    // Verifica badge
    cy.contains('1 filtro ativo').should('be.visible');

    // Verifica que todos os registros tem status ERROR
    cy.get('[data-testid="logs-table"] tbody tr').each(($row) => {
      cy.wrap($row).find('[data-testid="status-badge"]')
        .should('contain', 'ERROR');
    });
  });

  it('deve aplicar multiplos filtros', () => {
    cy.applyFilters({
      status: 'SUCCESS',
      actions: ['UPDATE', 'DELETE'],
      resourceType: 'livro'
    });

    // Verifica badges de filtro
    cy.contains('3 filtros ativos').should('be.visible');

    // Verifica URL
    cy.url().should('include', 'status=SUCCESS');
    cy.url().should('include', 'actions=UPDATE,DELETE');
    cy.url().should('include', 'resource_type=livro');
  });

  it('deve limpar filtros', () => {
    // Aplica filtro
    cy.applyFilters({ status: 'ERROR' });

    // Limpa filtros
    cy.get('button').contains('Limpar').click();

    // Aguarda reload
    cy.waitForLogsToLoad();

    // URL sem query params de filtro (exceto periodo default)
    cy.url().should('not.include', 'status=ERROR');

    // Badge de filtros nao visivel ou mostra apenas default
    cy.contains('1 filtro ativo').should('not.exist');
  });

  it('deve validar periodo maximo de 90 dias', () => {
    // Tenta aplicar periodo maior que 90 dias
    cy.get('[data-testid="filter-date-from"]').clear().type('2025-01-01');
    cy.get('[data-testid="filter-date-to"]').clear().type('2025-12-01');

    cy.get('button').contains('Pesquisar').click();

    // Verifica mensagem de erro
    cy.contains(/periodo muito amplo/i).should('be.visible');
    cy.contains(/90 dias/i).should('be.visible');
  });
});
```

---

### TC-E2E-003: Visualizar Detalhe

**Cenario:** CN-E2E-003
**Prioridade:** Alta

```typescript
describe('TC-E2E-003: Visualizar Detalhe do Log', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve abrir modal de detalhe ao clicar na linha', () => {
    // Clica na primeira linha
    cy.openLogDetail(0);

    // Verifica que modal esta visivel
    cy.get('[data-testid="log-detail-modal"]').should('be.visible');

    // Verifica secoes
    cy.contains('Usuario e Sessao').should('be.visible');
    cy.contains('Acao e Recurso').should('be.visible');
    cy.contains('Dados Alterados').should('be.visible');
    cy.contains('Metadados').should('be.visible');
  });

  it('deve exibir tabs de visualizacao', () => {
    cy.openLogDetail(0);

    // Verifica tabs
    cy.get('[role="tab"]').contains('Diff').should('be.visible');
    cy.get('[role="tab"]').contains('JSON Antes').should('be.visible');
    cy.get('[role="tab"]').contains('JSON Depois').should('be.visible');
  });

  it('deve alternar entre tabs', () => {
    cy.openLogDetail(0);

    // Tab Diff ativa por padrao
    cy.get('[data-testid="diff-viewer"]').should('be.visible');

    // Clica na tab JSON Antes
    cy.get('[role="tab"]').contains('JSON Antes').click();
    cy.get('[data-testid="json-viewer-before"]').should('be.visible');

    // Clica na tab JSON Depois
    cy.get('[role="tab"]').contains('JSON Depois').click();
    cy.get('[data-testid="json-viewer-after"]').should('be.visible');
  });

  it('deve navegar para proximo log', () => {
    cy.openLogDetail(0);

    // Captura nome do usuario atual
    cy.get('[data-testid="user-name"]').invoke('text').then((firstUser) => {
      // Clica em proximo
      cy.get('button[aria-label*="Proximo"]').click();

      // Aguarda atualizacao
      cy.wait(500);

      // Verifica que usuario mudou
      cy.get('[data-testid="user-name"]').invoke('text').should('not.equal', firstUser);
    });
  });

  it('deve fechar modal com ESC', () => {
    cy.openLogDetail(0);

    // Pressiona ESC
    cy.get('body').type('{esc}');

    // Modal nao deve estar visivel
    cy.get('[data-testid="log-detail-modal"]').should('not.exist');
  });

  it('deve copiar log para clipboard', () => {
    cy.openLogDetail(0);

    // Stub clipboard API
    cy.window().then((win) => {
      cy.stub(win.navigator.clipboard, 'writeText').as('clipboardWrite');
    });

    // Clica em copiar
    cy.get('button').contains('Copiar').click();

    // Verifica que clipboard.writeText foi chamado
    cy.get('@clipboardWrite').should('have.been.called');

    // Verifica toast
    cy.contains(/log copiado/i).should('be.visible');
  });

  it('deve exibir alerta de integridade quando hash invalido', () => {
    // Intercepta request e retorna log com hash invalido
    cy.intercept('GET', '**/api/v1/audit/logs/*', {
      statusCode: 200,
      body: {
        id: 'log-test',
        user_name: 'Test User',
        action: 'UPDATE',
        status: 'SUCCESS',
        metadata: {
          hash: 'invalid-hash',
          signature_valid: false
        },
        warnings: [
          {
            code: 'INTEGRITY_CHECK_FAILED',
            message: 'Hash de integridade nao confere',
            severity: 'CRITICAL'
          }
        ]
      }
    }).as('getLogDetail');

    cy.openLogDetail(0);

    cy.wait('@getLogDetail');

    // Verifica alerta de seguranca
    cy.contains(/alerta de seguranca/i).should('be.visible');
    cy.contains(/hash de integridade nao confere/i).should('be.visible');
  });
});
```

---

### TC-E2E-004: Exportar Logs

**Cenario:** CN-E2E-004
**Prioridade:** Alta

```typescript
describe('TC-E2E-004: Exportar Logs', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve abrir dialog de exportacao', () => {
    cy.get('button').contains('Exportar').click();

    cy.get('[data-testid="export-dialog"]').should('be.visible');
    cy.contains('Formato').should('be.visible');
    cy.contains('Campos a Incluir').should('be.visible');
  });

  it('deve iniciar exportacao em CSV', () => {
    // Intercepta request de exportacao
    cy.intercept('POST', '**/api/v1/audit/logs/export', {
      statusCode: 202,
      body: {
        export_id: 'export-test-123',
        status: 'PROCESSING',
        format: 'csv'
      }
    }).as('startExport');

    cy.exportLogs('csv');

    // Verifica que request foi feita
    cy.wait('@startExport');

    // Verifica toast
    cy.contains(/exportacao iniciada/i).should('be.visible');
  });

  it('deve completar fluxo de exportacao e download', () => {
    // Mock do fluxo completo
    cy.intercept('POST', '**/api/v1/audit/logs/export', {
      statusCode: 202,
      body: {
        export_id: 'export-123',
        status: 'PROCESSING'
      }
    });

    cy.intercept('GET', '**/api/v1/audit/exports/export-123/status', {
      statusCode: 200,
      body: {
        export_id: 'export-123',
        status: 'COMPLETED',
        download_url: '/api/v1/audit/exports/export-123/download'
      }
    });

    cy.exportLogs('csv');

    // Aguarda toast de conclusao
    cy.contains(/exportacao concluida/i, { timeout: 10000 }).should('be.visible');

    // Verifica botao de download
    cy.get('button').contains(/baixar/i).should('be.visible');
  });

  it('deve validar limite de exportacao', () => {
    // Mock de erro de limite
    cy.intercept('POST', '**/api/v1/audit/logs/export', {
      statusCode: 400,
      body: {
        error: {
          code: 'EXPORT_LIMIT_EXCEEDED',
          message: 'Exportacao excede limite de 100.000 registros',
          limit: 100000,
          estimated: 150000
        }
      }
    });

    cy.exportLogs('csv');

    // Verifica mensagem de erro
    cy.contains(/limite excedido/i).should('be.visible');
    cy.contains(/100.000/i).should('be.visible');
  });

  it('deve permitir selecionar campos especificos', () => {
    cy.get('button').contains('Exportar').click();

    // Desmarca "Selecionar Todos"
    cy.get('[data-testid="select-all-fields"]').click();

    // Seleciona campos especificos
    cy.get('input[name="field-timestamp"]').click();
    cy.get('input[name="field-user"]').click();
    cy.get('input[name="field-action"]').click();
    cy.get('input[name="field-status"]').click();

    // Confirma exportacao
    cy.intercept('POST', '**/api/v1/audit/logs/export').as('exportRequest');
    cy.get('button').contains('Exportar').click();

    // Verifica payload
    cy.wait('@exportRequest').its('request.body').should('deep.include', {
      fields: ['timestamp', 'user', 'action', 'status']
    });
  });
});
```

---

### TC-E2E-005: Busca Rapida

**Cenario:** CN-E2E-005
**Prioridade:** Media

```typescript
describe('TC-E2E-005: Busca Rapida', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve buscar por nome de usuario', () => {
    cy.searchLogs('Joao');

    // Verifica que apenas logs de Joao aparecem
    cy.get('[data-testid="logs-table"] tbody tr').each(($row) => {
      cy.wrap($row).should('contain', 'Joao');
    });
  });

  it('deve aplicar debounce de 500ms', () => {
    cy.clock();

    // Digita sem esperar
    cy.get('[data-testid="quick-search"]').type('Joao');

    // Nao deve ter feito request ainda
    cy.get('[data-testid="loading-overlay"]').should('not.exist');

    // Avanca 500ms
    cy.tick(500);

    // Agora deve ter feito request
    cy.waitForLogsToLoad();
  });

  it('deve limpar busca ao clicar no X', () => {
    cy.searchLogs('Joao');

    // Verifica que resultados foram filtrados
    cy.get('[data-testid="logs-table"] tbody tr')
      .should('have.length.lessThan', 20);

    // Clica no X
    cy.get('[data-testid="clear-search"]').click();

    // Aguarda reload
    cy.waitForLogsToLoad();

    // Resultados completos novamente
    cy.get('[data-testid="logs-table"] tbody tr')
      .should('have.length', 20);
  });

  it('deve buscar por IP', () => {
    cy.searchLogs('192.168.1.100');

    cy.get('[data-testid="logs-table"] tbody tr').each(($row) => {
      cy.wrap($row).should('contain', '192.168.1.100');
    });
  });
});
```

---

### TC-E2E-006: Salvar e Aplicar Filtro

**Cenario:** CN-E2E-006
**Prioridade:** Media

```typescript
describe('TC-E2E-006: Salvar e Aplicar Filtro', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve salvar filtro customizado', () => {
    // Aplica filtros
    cy.applyFilters({
      status: 'ERROR',
      actions: ['UPDATE', 'DELETE']
    });

    // Clica em "Salvar Filtro"
    cy.get('button').contains('Salvar Filtro').click();

    // Dialog abre
    cy.get('[data-testid="save-filter-dialog"]').should('be.visible');

    // Preenche nome
    cy.get('input[name="name"]').type('Erros em Atualizacoes');

    // Preenche descricao
    cy.get('textarea[name="description"]')
      .type('Logs de erro em updates e deletes');

    // Seleciona cor
    cy.get('[data-testid="color-picker"]').click();
    cy.get('[data-color="#FF0000"]').click();

    // Salva
    cy.intercept('POST', '**/api/v1/audit/saved-filters').as('saveFilter');
    cy.get('button').contains('Salvar').click();

    cy.wait('@saveFilter');

    // Toast de sucesso
    cy.contains(/filtro salvo/i).should('be.visible');
  });

  it('deve aplicar filtro salvo', () => {
    // Mock de filtros salvos
    cy.intercept('GET', '**/api/v1/audit/saved-filters', {
      statusCode: 200,
      body: {
        data: [
          {
            id: 'filter-1',
            name: 'Erros em Atualizacoes',
            filters: {
              status: 'ERROR',
              actions: ['UPDATE', 'DELETE']
            }
          }
        ]
      }
    });

    // Abre menu de filtros salvos
    cy.get('[data-testid="saved-filters-menu"]').click();

    // Seleciona filtro
    cy.contains('Erros em Atualizacoes').click();

    // Aguarda aplicacao
    cy.waitForLogsToLoad();

    // Verifica que filtros foram aplicados
    cy.url().should('include', 'status=ERROR');
    cy.url().should('include', 'actions=UPDATE,DELETE');

    // Badge indicando filtro salvo ativo
    cy.contains(/Filtro: Erros em Atualizacoes/i).should('be.visible');
  });

  it('deve deletar filtro salvo', () => {
    // Mock
    cy.intercept('GET', '**/api/v1/audit/saved-filters', {
      body: {
        data: [
          { id: 'filter-1', name: 'Teste Filtro' }
        ]
      }
    });

    // Abre gerenciamento
    cy.get('[data-testid="saved-filters-menu"]').click();
    cy.contains('Gerenciar Filtros').click();

    // Dialog de gerenciamento
    cy.get('[data-testid="manage-filters-dialog"]').should('be.visible');

    // Clica em deletar
    cy.intercept('DELETE', '**/api/v1/audit/saved-filters/filter-1').as('deleteFilter');
    cy.get('[data-filter-id="filter-1"] button[aria-label="Deletar"]').click();

    // Confirma
    cy.get('[data-testid="confirm-dialog"]').should('be.visible');
    cy.get('button').contains('Deletar').click();

    cy.wait('@deleteFilter');

    // Toast de sucesso
    cy.contains(/filtro deletado/i).should('be.visible');
  });
});
```

---

### TC-E2E-007: Ordenacao

**Cenario:** CN-E2E-009
**Prioridade:** Media

```typescript
describe('TC-E2E-007: Ordenacao de Colunas', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
  });

  it('deve ordenar por usuario (asc)', () => {
    // Clica no header "Usuario"
    cy.get('th').contains('Usuario').click();

    // Aguarda reload
    cy.waitForLogsToLoad();

    // Verifica icone ASC
    cy.get('th').contains('Usuario')
      .find('[data-testid="sort-icon-asc"]')
      .should('be.visible');

    // Verifica URL
    cy.url().should('include', 'sort_by=user_name');
    cy.url().should('include', 'sort_order=asc');

    // Verifica ordenacao
    cy.get('[data-testid="logs-table"] tbody tr')
      .first()
      .should('contain', 'Ana'); // Primeira alfabeticamente
  });

  it('deve ordenar por usuario (desc)', () => {
    // Primeira clique: ASC
    cy.get('th').contains('Usuario').click();
    cy.waitForLogsToLoad();

    // Segunda clique: DESC
    cy.get('th').contains('Usuario').click();
    cy.waitForLogsToLoad();

    // Verifica icone DESC
    cy.get('th').contains('Usuario')
      .find('[data-testid="sort-icon-desc"]')
      .should('be.visible');

    // Verifica URL
    cy.url().should('include', 'sort_order=desc');
  });

  it('deve remover ordenacao na terceira clique', () => {
    // Tres cliques
    cy.get('th').contains('Usuario').click();
    cy.waitForLogsToLoad();
    cy.get('th').contains('Usuario').click();
    cy.waitForLogsToLoad();
    cy.get('th').contains('Usuario').click();
    cy.waitForLogsToLoad();

    // Nao deve ter icone de ordenacao
    cy.get('th').contains('Usuario')
      .find('[data-testid^="sort-icon"]')
      .should('not.exist');

    // URL sem sort params
    cy.url().should('not.include', 'sort_by=user_name');
  });
});
```

---

### TC-E2E-008: Performance

**Cenario:** CN-E2E-015
**Prioridade:** Media

```typescript
describe('TC-E2E-008: Performance', () => {
  beforeEach(() => {
    cy.login();
  });

  it('deve carregar pagina inicial em menos de 3 segundos', () => {
    const start = Date.now();

    cy.visit('/auditoria/logs');
    cy.waitForLogsToLoad();

    const end = Date.now();
    const duration = end - start;

    expect(duration).to.be.lessThan(3000);
  });

  it('deve aplicar filtro em menos de 1 segundo', () => {
    cy.visitAuditLogs();

    const start = Date.now();

    cy.applyFilters({ status: 'SUCCESS' });

    const end = Date.now();
    const duration = end - start;

    expect(duration).to.be.lessThan(1000);
  });

  it('deve mudar de pagina em menos de 800ms', () => {
    cy.visitAuditLogs();

    const start = Date.now();

    cy.get('button[aria-label*="Proxima"]').click();
    cy.waitForLogsToLoad();

    const end = Date.now();
    const duration = end - start;

    expect(duration).to.be.lessThan(800);
  });

  it('deve abrir modal em menos de 200ms', () => {
    cy.visitAuditLogs();

    const start = Date.now();

    cy.get('[data-testid="logs-table"] tbody tr').first().click();
    cy.get('[data-testid="log-detail-modal"]').should('be.visible');

    const end = Date.now();
    const duration = end - start;

    expect(duration).to.be.lessThan(200);
  });
});
```

---

### TC-E2E-009: Acessibilidade

**Cenario:** CN-E2E-020
**Prioridade:** Media

```typescript
describe('TC-E2E-009: Acessibilidade', () => {
  beforeEach(() => {
    cy.login();
    cy.visitAuditLogs();
    cy.injectAxe();
  });

  it('nao deve ter violacoes de acessibilidade', () => {
    cy.checkA11y(null, {
      rules: {
        'color-contrast': { enabled: true },
        'label': { enabled: true },
        'button-name': { enabled: true }
      }
    });
  });

  it('deve permitir navegacao por teclado', () => {
    // Tab para primeiro campo
    cy.get('body').tab();

    // Verifica foco visivel
    cy.focused().should('have.css', 'outline-style', 'solid');

    // Tab para proximo campo
    cy.focused().tab();

    // Continua navegando
    cy.focused().tab();
    cy.focused().tab();

    // Deve eventualmente focar botao de pesquisa
    cy.focused().should('contain', 'Pesquisar');
  });

  it('deve ter labels em todos os inputs', () => {
    cy.get('input').each(($input) => {
      const id = $input.attr('id');
      const ariaLabel = $input.attr('aria-label');

      // Input deve ter ou um label associado ou aria-label
      if (id) {
        cy.get(`label[for="${id}"]`).should('exist');
      } else {
        expect(ariaLabel).to.exist;
      }
    });
  });

  it('deve anunciar mudancas para screen readers', () => {
    // Verifica aria-live regions
    cy.get('[aria-live="polite"]').should('exist');

    // Aplica filtro
    cy.applyFilters({ status: 'ERROR' });

    // Region deve ter conteudo atualizado
    cy.get('[aria-live="polite"]').should('not.be.empty');
  });
});
```

---

## Helpers e Utilitarios

### Data Generators

```typescript
// cypress/support/utils/data-generators.ts
export function generateLog(overrides = {}) {
  return {
    id: `log-${Date.now()}`,
    timestamp: new Date().toISOString(),
    user_name: 'Test User',
    action: 'UPDATE',
    status: 'SUCCESS',
    ...overrides
  };
}

export function generateLogs(count: number) {
  return Array.from({ length: count }, (_, i) => generateLog({ id: `log-${i}` }));
}
```

### Custom Assertions

```typescript
// cypress/support/assertions.ts
chai.Assertion.addMethod('sortedBy', function (field: string, order: 'asc' | 'desc' = 'asc') {
  const values = this._obj.map((item: any) => item[field]);

  const sorted = [...values].sort((a, b) => {
    if (order === 'asc') {
      return a > b ? 1 : -1;
    }
    return a < b ? 1 : -1;
  });

  this.assert(
    JSON.stringify(values) === JSON.stringify(sorted),
    `expected array to be sorted by ${field} in ${order} order`,
    `expected array not to be sorted by ${field} in ${order} order`
  );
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
    "cy:run:headless": "cypress run --headless",
    "test:e2e": "start-server-and-test start http://localhost:3000 cy:run",
    "test:e2e:ci": "start-server-and-test start:ci http://localhost:3000 cy:run:headless"
  }
}
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Test Cases E2E com Cypress |
