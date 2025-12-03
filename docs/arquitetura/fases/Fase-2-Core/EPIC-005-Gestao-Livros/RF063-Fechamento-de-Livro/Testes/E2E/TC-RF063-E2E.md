# Casos de Teste E2E - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**CN Relacionado:** CN-RF063-E2E
**MT Relacionado:** MT-RF063-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Fluxos Criticos | 3 | TC-E2E-06 a TC-E2E-08 |
| Seguranca E2E | 3 | TC-E2E-09 a TC-E2E-11 |
| **TOTAL** | **11** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 11 |
| Passou | 0 |
| Falhou | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright
**Ambiente:** Staging/Test (banco real)

---

## Happy Path

### TC-E2E-01 - Fluxo completo de fechamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario admin logado
- Banco de dados com dados de teste

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Login | Autenticado |
| 2 | Navegar para Livros | Listagem visivel |
| 3 | Criar novo livro | Livro criado |
| 4 | Adicionar 3 atos | Atos criados |
| 5 | Clicar "Fechar Livro" | Modal abre |
| 6 | Preencher e confirmar | Livro fechado |
| 7 | Tentar adicionar ato | Bloqueado |

#### Codigo Cypress

```typescript
describe('RF063 - Fechamento E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Fluxo completo de fechamento', () => {
    const livroNumero = `Livro-E2E-${Date.now()}`;

    // Criar livro
    cy.visit('/livros');
    cy.get('[data-testid="new-livro-button"]').click();
    cy.get('[data-testid="livro-numero"]').type(livroNumero);
    cy.get('[data-testid="livro-tipo"]').select('ESCRITURAS');
    cy.get('[data-testid="save-button"]').click();

    // Aguardar criacao
    cy.get('[data-testid="toast-success"]').should('be.visible');

    // Adicionar 3 atos
    for (let i = 1; i <= 3; i++) {
      cy.get('[data-testid="new-ato-button"]').click();
      cy.get('[data-testid="ato-numero"]').type(i.toString());
      cy.get('[data-testid="ato-tipo"]').select('ESCRITURA_COMPRA_VENDA');
      cy.get('[data-testid="save-ato-button"]').click();
      cy.get('[data-testid="toast-success"]').should('be.visible');
    }

    // Fechar livro
    cy.get('[data-testid="fechar-livro-button"]').click();

    // Modal abre
    cy.get('[data-testid="modal-fechar-livro"]').should('be.visible');

    // Verificar resumo
    cy.get('[data-testid="resumo-total-atos"]').should('contain', '3');

    // Preencher formulario
    cy.get('[data-testid="motivo-select"]').select('ENCERRAMENTO_ANUAL');
    cy.get('[data-testid="observacao-textarea"]').type('Teste E2E');
    cy.get('[data-testid="confirmar-fechar-button"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro fechado com sucesso');

    // Verificar badge
    cy.get('[data-testid="status-badge"]').should('contain', 'FECHADO');

    // Tentar adicionar ato
    cy.get('[data-testid="new-ato-button"]').click();
    cy.get('[data-testid="ato-numero"]').type('4');
    cy.get('[data-testid="save-ato-button"]').click();

    // Verificar bloqueio
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'Livro fechado. Novas insercoes nao permitidas');
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado com sucesso
- [ ] 3 atos adicionados
- [ ] Livro fechado
- [ ] Badge atualizado para FECHADO
- [ ] Nova insercao bloqueada
- [ ] Tempo total < 30s

---

### TC-E2E-02 - Visualizar termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-LIVRO-FECHADO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-02: Visualizar termo de encerramento', () => {
  cy.visit('/livros/550e8400-e29b-41d4-a716-446655440101');

  // Clicar em "Ver Termo"
  cy.get('[data-testid="ver-termo-button"]').click();

  // Modal ou viewer abre
  cy.get('[data-testid="termo-viewer"]').should('be.visible');

  // Verificar conteudo
  cy.get('[data-testid="termo-pdf"]').should('exist');

  // Verificar dados
  cy.contains('TERMO DE ENCERRAMENTO').should('be.visible');
  cy.contains('primeiro ato').should('be.visible');
  cy.contains('ultimo ato').should('be.visible');

  // Baixar
  cy.get('[data-testid="download-termo-button"]').click();

  // Verificar download iniciado
  cy.readFile('cypress/downloads/termo-livro-*.pdf').should('exist');
});
```

---

### TC-E2E-03 - Retificar ato em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-LIVRO-FECHADO, MT-E2E-ATO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 25s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-03: Retificar ato em livro fechado', () => {
  cy.visit('/livros/550e8400-e29b-41d4-a716-446655440101/atos');

  // Selecionar ato
  cy.contains('tr', 'Ato 100').find('[data-testid="retificar-button"]').click();

  // Modal abre
  cy.get('[data-testid="modal-retificacao"]').should('be.visible');

  // Preencher
  cy.get('[data-testid="tipo-retificacao"]').select('ADMINISTRATIVA');
  cy.get('[data-testid="fundamento"]').type('Art. 213 LRP');
  cy.get('[data-testid="descricao"]').type('Correcao de erro material');
  cy.get('[data-testid="valor-anterior"]').type('Joao da Silva');
  cy.get('[data-testid="valor-corrigido"]').type('Joao de Silva');

  // Confirmar
  cy.get('[data-testid="confirmar-retificacao-button"]').click();

  // Verificar sucesso
  cy.get('[data-testid="toast-success"]')
    .should('contain', 'Retificacao registrada com sucesso');

  // Verificar livro permanece FECHADO
  cy.get('[data-testid="status-badge"]').should('contain', 'FECHADO');

  // Verificar retificacao no historico
  cy.contains('tr', 'Ato 100').click();
  cy.get('[data-testid="historico-retificacoes"]')
    .should('contain', 'Administrativa');
});
```

---

## Fluxos Criticos

### TC-E2E-06 - Bloquear fechamento com pendencias

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-LIVRO-COM-PENDENCIAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-06: Bloquear fechamento com pendencias', () => {
  cy.visit('/livros/550e8400-e29b-41d4-a716-446655440102');

  // Clicar em fechar
  cy.get('[data-testid="fechar-livro-button"]').click();

  // Modal abre
  cy.get('[data-testid="modal-fechar-livro"]').should('be.visible');

  // Verificar pendencias exibidas
  cy.get('[data-testid="pendencias-alert"]').should('be.visible');
  cy.get('[data-testid="pendencias-lista"]')
    .should('contain', '2 atos em rascunho');

  // Tentar confirmar
  cy.get('[data-testid="confirmar-fechar-button"]').should('be.disabled');

  // Ou se habilitado, mostra erro
  cy.get('[data-testid="confirmar-fechar-button"]').click();
  cy.get('[data-testid="toast-error"]')
    .should('contain', 'Finalize os atos pendentes');
});
```

---

### TC-E2E-07 - Reabrir livro com autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-LIVRO-FECHADO, MT-E2E-AUTORIZACAO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-07: Reabrir livro com autorizacao', () => {
  cy.visit('/livros/550e8400-e29b-41d4-a716-446655440101');

  // Clicar em reabrir
  cy.get('[data-testid="reabrir-livro-button"]').click();

  // Modal abre
  cy.get('[data-testid="modal-reabrir-livro"]').should('be.visible');

  // Verificar alerta de excepcionalidade
  cy.get('[data-testid="alerta-excepcionalidade"]').should('be.visible');

  // Preencher
  cy.get('[data-testid="motivo-reabertura"]').select('ERRO_FECHAMENTO');
  cy.get('[data-testid="justificativa"]')
    .type('Livro fechado por engano antes da finalizacao de todos os atos.');
  cy.get('[data-testid="autorizacao-select"]')
    .select('550e8400-e29b-41d4-a716-446655440300');

  // Confirmar
  cy.get('[data-testid="confirmar-reabrir-button"]').click();

  // Verificar sucesso
  cy.get('[data-testid="toast-success"]')
    .should('contain', 'Livro reaberto com sucesso');

  // Verificar status ABERTO
  cy.get('[data-testid="status-badge"]').should('contain', 'ABERTO');

  // Verificar que pode adicionar atos novamente
  cy.get('[data-testid="new-ato-button"]').should('be.visible');
});
```

---

## Seguranca E2E

### TC-E2E-09 - Isolamento multi-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-10 |
| **Massa** | MT-E2E-USER-01, MT-E2E-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-09: Isolamento multi-tenant no fechamento', () => {
  const livroTenantB = '550e8400-e29b-41d4-a716-446655440104';

  // Login como Tenant A
  cy.login('admin@cartorio-a.com.br', 'Admin@123');

  // Tentar acessar livro do Tenant B
  cy.visit(`/livros/${livroTenantB}`, { failOnStatusCode: false });

  // Verificar erro 404
  cy.get('[data-testid="error-page"]').should('be.visible');
  cy.contains('Recurso nao encontrado').should('be.visible');

  // Verificar log de seguranca (via API task)
  cy.task('db:query', {
    query: `SELECT * FROM security_logs
            WHERE event_type = 'CROSS_TENANT_ACCESS'
            AND recurso_id = $1
            ORDER BY created_at DESC LIMIT 1`,
    values: [livroTenantB]
  }).then((result) => {
    expect(result.rows[0].severity).to.equal('CRITICO');
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-01 | RN-063.1 | UC01 |
| TC-E2E-02 | CN-E2E-03 | MT-E2E-LIVRO-FECHADO | RN-063.3 | UC02 |
| TC-E2E-03 | CN-E2E-04 | MT-E2E-ATO-01 | RN-063.2 | UC04 |
| TC-E2E-06 | CN-E2E-06 | MT-E2E-LIVRO-PENDENCIAS | RN-063.1 | UC01 |
| TC-E2E-07 | CN-E2E-07 | MT-E2E-AUTORIZACAO-01 | RN-063.5 | UC03 |
| TC-E2E-09 | CN-E2E-10 | MT-E2E-LIVRO-TENANT-B | Multi-tenant | UC01 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-E2E-03 | - | - | - |
| TC-E2E-06 | - | - | - |
| TC-E2E-07 | - | - | - |
| TC-E2E-09 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
