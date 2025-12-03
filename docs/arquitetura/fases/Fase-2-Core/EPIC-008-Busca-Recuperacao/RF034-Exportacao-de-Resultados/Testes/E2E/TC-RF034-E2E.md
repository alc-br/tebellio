# Casos de Teste E2E - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Codigo Cypress

```typescript
describe('RF034 - Exportacao E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Exportar para Excel funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('joao');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="export-button"]').click();
    cy.get('[data-testid="export-modal"]').should('be.visible');

    cy.get('[data-testid="format-excel"]').check();
    cy.get('[data-testid="column-numero"]').check();
    cy.get('[data-testid="column-nome"]').check();
    cy.get('[data-testid="export-submit"]').click();

    cy.readFile('cypress/downloads/export.xlsx').should('exist');
  });

  it('TC-E2E-02: Exportar para CSV funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('maria');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="export-button"]').click();
    cy.get('[data-testid="format-csv"]').check();
    cy.get('[data-testid="export-submit"]').click();

    cy.readFile('cypress/downloads/export.csv').should('exist');
  });

  it('TC-E2E-03: Exportar para PDF funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="export-button"]').click();
    cy.get('[data-testid="format-pdf"]').check();
    cy.get('[data-testid="pdf-template"]').select('lista-simples');
    cy.get('[data-testid="export-submit"]').click();

    cy.readFile('cypress/downloads/relatorio.pdf').should('exist');
  });

  it('TC-E2E-04: Download em lote funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="select-item"]').first().check();
    cy.get('[data-testid="select-item"]').eq(1).check();
    cy.get('[data-testid="select-item"]').eq(2).check();

    cy.get('[data-testid="batch-download"]').click();
    cy.get('[data-testid="zip-organization"]').select('tipo');
    cy.get('[data-testid="download-submit"]').click();

    cy.readFile('cypress/downloads/documentos.zip').should('exist');
  });

  it('TC-E2E-05: Criar agendamento funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="export-button"]').click();
    cy.get('[data-testid="schedule-tab"]').click();

    cy.get('[data-testid="schedule-name"]').type('Relatorio Semanal');
    cy.get('[data-testid="schedule-frequency"]').select('weekly');
    cy.get('[data-testid="schedule-day"]').select('monday');
    cy.get('[data-testid="schedule-time"]').type('06:00');
    cy.get('[data-testid="schedule-format"]').select('excel');
    cy.get('[data-testid="schedule-email"]').type('relatorios@cartorio.com.br');
    cy.get('[data-testid="schedule-submit"]').click();

    cy.get('[data-testid="success-message"]').should('contain', 'Agendamento criado');

    cy.visit('/agendamentos');
    cy.get('[data-testid="schedule-list"]').should('contain', 'Relatorio Semanal');
  });

  it('TC-E2E-07: Progress bar exibida para grandes exportacoes', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('*');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="export-button"]').click();
    cy.get('[data-testid="format-excel"]').check();
    cy.get('[data-testid="export-submit"]').click();

    cy.get('[data-testid="progress-bar"]').should('be.visible');
    cy.get('[data-testid="progress-percentage"]').should('exist');

    cy.get('[data-testid="export-complete"]', { timeout: 30000 }).should('be.visible');
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
