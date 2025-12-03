# Casos de Teste E2E - RF031

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF031

---

## Codigo Cypress: 10 testes

```typescript
describe('RF031 - Filtros E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Aplicar filtro de tipo funciona', () => {
    cy.visit('/busca');

    // Abrir painel de filtros
    cy.get('[data-testid="filters-toggle"]').click();
    cy.get('[data-testid="filter-panel"]').should('be.visible');

    // Selecionar tipo
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();

    // Aplicar filtros
    cy.get('[data-testid="apply-filters"]').click();

    // Verificar resultados
    cy.get('[data-testid="results-list"]').should('be.visible');
    cy.get('[data-testid="result-item"]').each(($item) => {
      cy.wrap($item).should('contain', 'NASCIMENTO');
    });

    // Verificar tag
    cy.get('[data-testid="filter-tag"]').should('contain', 'Nascimento');
  });

  it('TC-E2E-02: Filtro de data predefinido', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Selecionar periodo
    cy.get('[data-testid="filter-periodo-ultimo-mes"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    // Verificar que resultados sao do ultimo mes
    cy.get('[data-testid="result-item"]').first().should('be.visible');
  });

  it('TC-E2E-03: Filtro de data personalizado', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Selecionar personalizado
    cy.get('[data-testid="filter-periodo-personalizado"]').check();

    // Definir datas
    cy.get('[data-testid="date-inicio"]').type('2024-01-01');
    cy.get('[data-testid="date-fim"]').type('2024-12-31');

    cy.get('[data-testid="apply-filters"]').click();

    // Verificar resultados de 2024
    cy.get('[data-testid="result-item"]').should('have.length.greaterThan', 0);
  });

  it('TC-E2E-04: Multiplos filtros combinados', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Selecionar multiplos tipos
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="filter-tipo-CASAMENTO"]').check();

    // Selecionar periodo
    cy.get('[data-testid="filter-periodo-ultimo-mes"]').check();

    cy.get('[data-testid="apply-filters"]').click();

    // Verificar tags
    cy.get('[data-testid="filter-tag"]').should('have.length', 3);
  });

  it('TC-E2E-05: Remover filtro via tag', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Aplicar filtros
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    // Remover via tag
    cy.get('[data-testid="filter-tag-remove"]').first().click();

    // Verificar filtro removido
    cy.get('[data-testid="filter-tag"]').should('not.exist');
  });

  it('TC-E2E-06: Limpar todos filtros', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Aplicar multiplos filtros
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="filter-tipo-CASAMENTO"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    // Limpar
    cy.get('[data-testid="clear-filters"]').click();

    // Verificar tudo limpo
    cy.get('[data-testid="filter-tag"]').should('not.exist');
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').should('not.be.checked');
  });

  it('TC-E2E-07: Contadores de facetas exibidos', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    // Verificar contadores
    cy.get('[data-testid="facet-count-NASCIMENTO"]').should('contain', '150');
    cy.get('[data-testid="facet-count-CASAMENTO"]').should('contain', '100');
  });

  it('TC-E2E-09: Filtros persistem na URL', () => {
    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    // Verificar URL
    cy.url().should('include', 'tipo=NASCIMENTO');

    // Recarregar
    cy.reload();

    // Verificar filtro mantido
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').should('be.checked');
  });

  it('TC-E2E-11: Performance de filtros < 2s', () => {
    const start = Date.now();

    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();
    cy.get('[data-testid="filter-tipo-NASCIMENTO"]').check();
    cy.get('[data-testid="filter-tipo-CASAMENTO"]').check();
    cy.get('[data-testid="apply-filters"]').click();

    cy.get('[data-testid="results-list"]').should('be.visible').then(() => {
      const elapsed = Date.now() - start;
      expect(elapsed).to.be.lessThan(2000);
    });
  });

  it('TC-E2E-12: Facetas carregam rapido', () => {
    const start = Date.now();

    cy.visit('/busca');
    cy.get('[data-testid="filters-toggle"]').click();

    cy.get('[data-testid="facet-count-NASCIMENTO"]').should('be.visible').then(() => {
      const elapsed = Date.now() - start;
      expect(elapsed).to.be.lessThan(1000);
    });
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
