# Casos de Teste E2E - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032

---

## Codigo Cypress: 8 testes

```typescript
describe('RF032 - Intervalo de Paginas E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Busca por livro e pagina exata', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-livro"]').type('A-001');
    cy.get('[data-testid="filter-pagina"]').type('125');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible');
    cy.get('[data-testid="result-item"]').should('have.length', 1);
    cy.get('[data-testid="result-item"]').should('contain', 'Pagina 125');
  });

  it('TC-E2E-02: Busca por intervalo de paginas', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-livro"]').type('A-001');
    cy.get('[data-testid="filter-pagina-inicio"]').type('100');
    cy.get('[data-testid="filter-pagina-fim"]').type('150');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible');
    cy.get('[data-testid="result-item"]').should('have.length.greaterThan', 10);

    // Verificar ordenacao
    cy.get('[data-testid="result-pagina"]').first().should('contain', '100');
  });

  it('TC-E2E-03: Autocomplete de livros funciona', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-livro"]').type('A');

    cy.get('[data-testid="autocomplete-dropdown"]').should('be.visible');
    cy.get('[data-testid="suggestion-item"]').should('contain', 'A-001');
    cy.get('[data-testid="suggestion-item"]').first().click();

    cy.get('[data-testid="filter-livro"]').should('have.value', 'A-001');
  });

  it('TC-E2E-04: Erro quando inicio > fim', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-livro"]').type('A-001');
    cy.get('[data-testid="filter-pagina-inicio"]').type('150');
    cy.get('[data-testid="filter-pagina-fim"]').type('100');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="error-message"]').should('contain', 'Pagina inicial deve ser menor');
  });

  it('TC-E2E-05: Erro quando livro vazio', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-pagina"]').type('125');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="error-message"]').should('contain', 'Livro e obrigatorio');
  });

  it('TC-E2E-06: Combinacao pagina + tipo', () => {
    cy.visit('/busca');

    cy.get('[data-testid="filter-livro"]').type('A-001');
    cy.get('[data-testid="filter-pagina-inicio"]').type('100');
    cy.get('[data-testid="filter-pagina-fim"]').type('150');

    cy.get('[data-testid="filters-toggle"]').click();
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    cy.get('[data-testid="result-item"]').each(($item) => {
      cy.wrap($item).should('contain', 'NASCIMENTO');
    });
  });

  it('TC-E2E-07: Performance < 2s', () => {
    const start = Date.now();

    cy.visit('/busca');
    cy.get('[data-testid="filter-livro"]').type('A-001');
    cy.get('[data-testid="filter-pagina"]').type('125');
    cy.get('[data-testid="search-button"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible').then(() => {
      const elapsed = Date.now() - start;
      expect(elapsed).to.be.lessThan(2000);
    });
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
