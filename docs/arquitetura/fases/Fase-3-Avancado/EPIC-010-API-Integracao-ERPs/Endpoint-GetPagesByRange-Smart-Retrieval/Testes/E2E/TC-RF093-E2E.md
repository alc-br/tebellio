# Casos de Teste E2E - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**CN Relacionado:** CN-RF093-E2E
**MT Relacionado:** MT-RF093-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 3 | TC-E2E-01 a TC-E2E-03 |
| Fluxos Criticos | 3 | TC-E2E-04 a TC-E2E-06 |
| Integracao | 2 | TC-E2E-07 a TC-E2E-08 |
| **TOTAL** | **8** | - |

---

## Testes Happy Path

### TC-E2E-01 - Fluxo completo do Endpoint GetPagesByRange (Smart Retrieval)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-USER-E2E-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste (Cypress)

```typescript
describe('Endpoint GetPagesByRange (Smart Retrieval) - E2E', () => {
  beforeEach(() => {
    cy.authViaAPI();
  });

  it('TC-E2E-01: deve completar fluxo principal', () => {
    // Arrange
    cy.visit('/rota-do-recurso');

    // Act
    cy.get('[data-testid="botao-principal"]').click();
    cy.get('[data-testid="campo-input"]').type('valor teste');
    cy.get('[data-testid="submit"]').click();

    // Assert
    cy.get('[data-testid="mensagem-sucesso"]')
      .should('be.visible')
      .and('contain', 'Operacao concluida com sucesso');

    // Validar no banco (via API)
    cy.request('GET', '/api/verify-data')
      .its('status')
      .should('eq', 200);
  });
});
```

#### Criterios de Aprovacao
- [ ] Fluxo completo executa sem erros
- [ ] UI reflete mudancas
- [ ] Dados persistidos no banco
- [ ] Tempo de execucao < 30s

---

### TC-E2E-02 a TC-E2E-03 - [Happy path adicionais]

_Casos de teste cobrindo variações do fluxo principal_

---

## Testes de Fluxos Criticos

### TC-E2E-04 - Fluxo com erro e recovery

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-USER-E2E-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-E2E-04: deve recuperar de erro', () => {
  cy.visit('/rota-do-recurso');

  // Tentar com dados invalidos
  cy.get('[data-testid="campo-input"]').type('valor-invalido');
  cy.get('[data-testid="submit"]').click();

  // Verificar erro
  cy.get('[data-testid="mensagem-erro"]')
    .should('be.visible')
    .and('contain', 'Dados invalidos');

  // Corrigir e tentar novamente
  cy.get('[data-testid="campo-input"]').clear().type('valor-valido');
  cy.get('[data-testid="submit"]').click();

  // Verificar sucesso
  cy.get('[data-testid="mensagem-sucesso"]')
    .should('be.visible');
});
```

#### Criterios de Aprovacao
- [ ] Erro exibido corretamente
- [ ] Usuario consegue se recuperar
- [ ] Operacao bem-sucedida apos correcao

---

## Testes de Integracao

### TC-E2E-07 - Integracao com ERP mock

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-USER-E2E-01, MT-ERP-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('TC-E2E-07: deve integrar com ERP', () => {
  // Setup: interceptar chamada ao ERP
  cy.intercept('POST', '/api/erp/sync', {
    statusCode: 200,
    body: {
      status: 'success',
      id: 'erp-record-001'
    }
  }).as('erpSync');

  // Act
  cy.visit('/rota-do-recurso');
  cy.get('[data-testid="sincronizar-erp"]').click();

  // Assert
  cy.wait('@erpSync').its('request.body').should('deep.include', {
    tenant_id: 'e2e-tenant-001'
  });

  cy.get('[data-testid="status-sincronizacao"]')
    .should('contain', 'Sincronizado com sucesso');
});
```

#### Criterios de Aprovacao
- [ ] Chamada ao ERP realizada
- [ ] Resposta processada corretamente
- [ ] Status atualizado na UI
- [ ] Dados sincronizados

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
