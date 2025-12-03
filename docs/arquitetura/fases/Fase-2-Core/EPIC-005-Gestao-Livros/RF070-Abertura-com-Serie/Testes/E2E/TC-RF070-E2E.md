# Casos de Teste E2E - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**CN Relacionado:** CN-RF070-E2E
**MT Relacionado:** MT-RF070-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 4 | TC-E2E-01 a TC-E2E-04 |
| Fluxos Criticos | 3 | TC-E2E-05 a TC-E2E-07 |
| Integracao RF005 | 2 | TC-E2E-08 a TC-E2E-09 |
| **TOTAL** | **9** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 9 |
| Passou | 0 |
| Falhou | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright
**Ambiente:** Staging/Test (banco real)

---

## TC-E2E-01 - Criar serie e abrir livro vinculado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-ADMIN |
| **Prioridade** | Critica |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF070 - Criar Serie e Livro E2E', () => {
  it('TC-E2E-01: criar serie e vincular livro', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar Serie
    cy.visit('/series');
    cy.get('[data-testid="new-serie-button"]').click();
    cy.get('[data-testid="serie-codigo"]').type('TESTE-E2E');
    cy.get('[data-testid="serie-nome"]').type('Serie Teste E2E');
    cy.get('[data-testid="serie-competencia"]').select('CIVIL');
    cy.get('[data-testid="serie-padrao"]').check();
    cy.get('[data-testid="save-button"]').click();

    // Verificar serie criada
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Serie criada com sucesso');

    // Capturar ID da serie
    cy.url().then((url) => {
      const serieId = url.split('/').pop();

      // Criar Livro
      cy.visit('/livros/novo');

      // Verificar serie no dropdown
      cy.get('[data-testid="livro-serie"]')
        .should('contain', 'TESTE-E2E');

      // Verificar pre-selecionada (padrao)
      cy.get('[data-testid="livro-serie"]')
        .should('have.value', serieId);

      // Preencher livro
      cy.get('[data-testid="livro-numero"]').should('have.value', '1'); // Sugerido
      cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
      cy.get('[data-testid="save-button"]').click();

      // Verificar livro criado
      cy.get('[data-testid="toast-success"]')
        .should('contain', 'Livro criado na serie TESTE-E2E');

      // Verificar detalhes
      cy.get('[data-testid="livro-serie"]').should('contain', 'TESTE-E2E');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Serie criada com sucesso
- [ ] Serie aparece no dropdown de livros
- [ ] Livro vinculado a serie
- [ ] Storage_path correto

---

## TC-E2E-02 - Mesmo numero em series diferentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-SERIES-MULTI |
| **Prioridade** | Critica |
| **Tempo Maximo** | 25s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF070 - Mesmo Numero em Series Diferentes', () => {
  it('TC-E2E-02: permitir numero duplicado em series diferentes', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar Livro 99 na SEDE
    cy.visit('/livros/novo');
    cy.get('[data-testid="livro-serie"]').select('SEDE');
    cy.get('[data-testid="livro-numero"]').clear().type('99');
    cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]').should('be.visible');

    // Criar Livro 99 na DISTRITO-01
    cy.visit('/livros/novo');
    cy.get('[data-testid="livro-serie"]').select('DISTRITO-01');
    cy.get('[data-testid="livro-numero"]').clear().type('99');
    cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]').should('be.visible');

    // Verificar ambos na listagem
    cy.visit('/livros?serie=SEDE');
    cy.contains('tr', '99').should('exist');

    cy.visit('/livros?serie=DISTRITO-01');
    cy.contains('tr', '99').should('exist');
  });
});
```

---

## TC-E2E-05 - Bloquear numero duplicado na mesma serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-LIVROS-SEDE |
| **Prioridade** | Critica |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF070 - Numero Duplicado', () => {
  it('TC-E2E-05: bloquear numero duplicado na mesma serie', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar primeiro livro
    cy.visit('/livros/novo');
    cy.get('[data-testid="livro-serie"]').select('SEDE');
    cy.get('[data-testid="livro-numero"]').clear().type('50');
    cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
    cy.get('[data-testid="save-button"]').click();
    cy.get('[data-testid="toast-success"]').should('be.visible');

    // Tentar criar livro duplicado
    cy.visit('/livros/novo');
    cy.get('[data-testid="livro-serie"]').select('SEDE');
    cy.get('[data-testid="livro-numero"]').clear().type('50');
    cy.get('[data-testid="livro-tipo"]').select('LIVRO_A');
    cy.get('[data-testid="save-button"]').click();

    // Verificar erro
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'Numero ja utilizado nesta serie');

    // Verificar que livro nao foi criado
    cy.visit('/livros?serie=SEDE&numero=50');
    cy.get('[data-testid="livros-table"] tbody tr')
      .should('have.length', 1); // Apenas o primeiro
  });
});
```

---

## TC-E2E-08 - Desativar serie bloqueia novos livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-11 |
| **Massa** | MT-E2E-USER-ADMIN |
| **Prioridade** | Alta |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF070 - Serie Inativa', () => {
  it('TC-E2E-08: desativar serie bloqueia novos livros', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar serie temporaria
    cy.visit('/series/novo');
    cy.get('[data-testid="serie-codigo"]').type('TEMP-TEST');
    cy.get('[data-testid="serie-nome"]').type('Serie Temporaria');
    cy.get('[data-testid="save-button"]').click();
    cy.url().then((url) => {
      const serieId = url.split('/').pop();

      // Criar livro na serie (deve funcionar)
      cy.visit('/livros/novo');
      cy.get('[data-testid="livro-serie"]').select(serieId);
      cy.get('[data-testid="livro-numero"]').type('1');
      cy.get('[data-testid="save-button"]').click();
      cy.get('[data-testid="toast-success"]').should('be.visible');

      // Desativar serie
      cy.visit(`/series/${serieId}/edit`);
      cy.get('[data-testid="serie-status"]').select('INATIVO');
      cy.get('[data-testid="save-button"]').click();

      // Tentar criar novo livro (deve falhar)
      cy.visit('/livros/novo');
      cy.get('[data-testid="livro-serie"]').select(serieId);
      cy.get('[data-testid="livro-numero"]').type('2');
      cy.get('[data-testid="save-button"]').click();

      cy.get('[data-testid="toast-error"]')
        .should('contain', 'Serie inativa');
    });
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-ADMIN | RN-070.1 | UC01 |
| TC-E2E-02 | CN-E2E-04 | MT-E2E-SERIES | RN-070.2 | UC02 |
| TC-E2E-05 | CN-E2E-06 | MT-E2E-LIVROS | RN-070.2 | UC02 |
| TC-E2E-08 | CN-E2E-11 | MT-E2E-USER-ADMIN | RF005 | UC01 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-E2E-05 | - | - | - |
| TC-E2E-08 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
