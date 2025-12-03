# Casos de Teste E2E - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Codigo Cypress

```typescript
describe('RF033 - Visualizacao E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Visualizar documento da busca', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('joao');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="result-item"]').first().click();

    cy.url().should('include', '/documento/');
    cy.get('[data-testid="pdf-viewer"]').should('be.visible');
  });

  it('TC-E2E-02: Download funciona', () => {
    cy.visit('/documento/doc-001');

    cy.get('[data-testid="download-button"]').click();

    cy.readFile('cypress/downloads/doc-001.pdf').should('exist');
  });

  it('TC-E2E-03: Navegar entre paginas', () => {
    cy.visit('/documento/doc-multipaginas');

    cy.get('[data-testid="page-info"]').should('contain', 'Pagina 1 de 5');

    cy.get('[data-testid="next-page"]').click();
    cy.get('[data-testid="page-info"]').should('contain', 'Pagina 2 de 5');

    cy.get('[data-testid="prev-page"]').click();
    cy.get('[data-testid="page-info"]').should('contain', 'Pagina 1 de 5');
  });

  it('TC-E2E-04: Zoom funciona', () => {
    cy.visit('/documento/doc-001');

    cy.get('[data-testid="zoom-in"]').click();
    cy.get('[data-testid="zoom-in"]').click();

    cy.get('[data-testid="zoom-level"]').should('contain', '150%');

    cy.get('[data-testid="zoom-out"]').click();
    cy.get('[data-testid="zoom-level"]').should('contain', '125%');
  });

  it('TC-E2E-05: Tela cheia funciona', () => {
    cy.visit('/documento/doc-001');

    cy.get('[data-testid="fullscreen-button"]').click();

    cy.window().then((win) => {
      expect(win.document.fullscreenElement).to.exist;
    });

    cy.get('body').type('{esc}');

    cy.window().then((win) => {
      expect(win.document.fullscreenElement).to.be.null;
    });
  });

  it('TC-E2E-06: Metadados exibidos', () => {
    cy.visit('/documento/doc-001');

    cy.get('[data-testid="metadata-panel"]').within(() => {
      cy.contains('12345').should('be.visible');
      cy.contains('NASCIMENTO').should('be.visible');
      cy.contains('Joao Silva').should('be.visible');
      cy.contains('A-001').should('be.visible');
      cy.contains('125').should('be.visible');
    });
  });

  it('TC-E2E-07: Performance < 3s', () => {
    const start = Date.now();

    cy.visit('/documento/doc-001');

    cy.get('[data-testid="pdf-viewer"]').should('be.visible').then(() => {
      const elapsed = Date.now() - start;
      expect(elapsed).to.be.lessThan(3000);
    });
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
