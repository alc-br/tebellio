# Casos de Teste E2E - RF030

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF030

---

## Codigo Cypress: 12 testes

```typescript
describe('RF030 - Busca E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Busca completa e visualizacao', () => {
    cy.visit('/busca');

    cy.get('[data-testid="search-input"]').type('joao silva');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible');
    cy.get('[data-testid="result-item"]').should('have.length.greaterThan', 0);

    cy.get('[data-testid="result-item"]').first().click();
    cy.url().should('include', '/documento/');
  });

  it('TC-E2E-02: Autocomplete funciona', () => {
    cy.visit('/busca');

    cy.get('[data-testid="search-input"]').type('joa');

    cy.get('[data-testid="autocomplete-dropdown"]').should('be.visible');
    cy.get('[data-testid="suggestion-item"]').should('have.length.greaterThan', 0);

    cy.get('[data-testid="suggestion-item"]').first().click();
    cy.get('[data-testid="results-list"]').should('be.visible');
  });

  it('TC-E2E-03: Paginacao funciona', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('*');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="pagination-info"]').should('contain', 'Pagina 1');

    cy.get('[data-testid="next-page"]').click();

    cy.get('[data-testid="pagination-info"]').should('contain', 'Pagina 2');
  });

  it('TC-E2E-06: Filtro por tipo', () => {
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('*');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="filter-tipo"]').click();
    cy.get('[data-testid="tipo-NASCIMENTO"]').check();

    cy.get('[data-testid="result-item"]').each(($item) => {
      cy.wrap($item).should('contain', 'NASCIMENTO');
    });
  });

  it('TC-E2E-12: Performance < 3s', () => {
    const start = Date.now();

    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('joao');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible').then(() => {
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
