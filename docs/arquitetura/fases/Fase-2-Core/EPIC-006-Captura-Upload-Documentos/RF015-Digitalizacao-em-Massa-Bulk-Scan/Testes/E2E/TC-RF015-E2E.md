# Casos de Teste E2E - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**CN Relacionado:** CN-RF015-E2E
**MT Relacionado:** MT-RF015-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Fluxos Criticos | 3 | TC-E2E-06 a TC-E2E-08 |
| Seguranca E2E | 2 | TC-E2E-09 a TC-E2E-10 |
| **TOTAL** | **10** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 10 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright

**Ambiente:** Staging/Test (banco real, storage real, workers rodando)

---

## Happy Path

### TC-E2E-01 - Upload completo de 100 paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01, MT-E2E-PDF-100 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 5 minutos |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF015 - Bulk Upload E2E', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: Upload completo de 100 paginas', () => {
    // 1. Navegar para upload em massa
    cy.visit('/bulk-upload');
    cy.url().should('include', '/bulk-upload');

    // 2. Selecionar livro destino
    cy.get('[data-testid="livro-select"]').select('Livro 1 - ESCRITURAS');

    // 3. Configurar upload
    cy.get('[data-testid="pagina-inicial"]').clear().type('51');
    cy.get('[data-testid="modo-select"]').select('SIMPLEX');

    // 4. Upload de PDF
    cy.get('[data-testid="dropzone"]').attachFile({
      filePath: 'fixtures/pdfs/livro-100-paginas.pdf',
      mimeType: 'application/pdf'
    });

    // 5. Verificar arquivo aceito
    cy.get('[data-testid="file-name"]').should('contain', 'livro-100-paginas.pdf');
    cy.get('[data-testid="file-size"]').should('be.visible');

    // 6. Iniciar processamento
    cy.get('[data-testid="submit-button"]').click();

    // 7. Aguardar redirect para monitoramento
    cy.url().should('match', /\/bulk-upload\/bulk-job-\w+/);

    // 8. Monitorar progresso
    cy.get('[data-testid="progress-bar"]', { timeout: 180000 })
      .should('have.attr', 'aria-valuenow', '100');

    // 9. Verificar status REVIEWING
    cy.get('[data-testid="job-status"]').should('contain', 'Aguardando Revisao');

    // 10. Acessar revisao
    cy.get('[data-testid="review-button"]').click();

    // 11. Verificar 100 thumbnails
    cy.get('[data-testid="page-thumbnail"]').should('have.length', 20); // Primeira pagina
    cy.get('[data-testid="total-pages"]').should('contain', '100 paginas');

    // 12. Confirmar numeracao
    cy.get('[data-testid="confirm-button"]').click();
    cy.get('[data-testid="confirm-modal"]').within(() => {
      cy.contains('100 paginas serao criadas').should('be.visible');
      cy.get('[data-testid="confirm-yes"]').click();
    });

    // 13. Aguardar conclusao
    cy.get('[data-testid="success-message"]', { timeout: 30000 })
      .should('contain', '100 paginas criadas com sucesso');

    // 14. Verificar no livro
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440100');
    cy.get('[data-testid="paginas-count"]').should('contain', '150'); // 50 anteriores + 100 novas
  });
});
```

#### Verificacao de Banco

```javascript
cy.task('db:query', {
  query: `
    SELECT COUNT(*) as total,
           MIN(numero_pagina) as min_num,
           MAX(numero_pagina) as max_num
    FROM paginas
    WHERE livro_id = '550e8400-e29b-41d4-a716-446655440100'
    AND numero_pagina BETWEEN 51 AND 150
  `
}).then((result) => {
  expect(result.rows[0].total).to.equal(100);
  expect(result.rows[0].min_num).to.equal(51);
  expect(result.rows[0].max_num).to.equal(150);
});
```

#### Criterios de Aprovacao
- [ ] Upload bem-sucedido
- [ ] 100 paginas extraidas
- [ ] Todas numeradas corretamente (51-150)
- [ ] Vinculadas ao livro correto
- [ ] tempo total < 5 minutos

---

### TC-E2E-02 - Upload com exclusao de paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-PDF-50 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 4 minutos |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-02: Upload com exclusao de paginas', () => {
  // Upload e processar
  cy.bulkUpload('livro-50-paginas.pdf', {
    livro: 'Livro 1',
    paginaInicial: 1
  });

  // Aguardar revisao
  cy.waitForJobStatus('REVIEWING');

  // Selecionar paginas para excluir
  cy.get('[data-testid="page-thumbnail"]').eq(4).click(); // Pagina 5
  cy.get('[data-testid="page-thumbnail"]').eq(9).click(); // Pagina 10
  cy.get('[data-testid="page-thumbnail"]').eq(14).click(); // Pagina 15

  // Verificar contador
  cy.get('[data-testid="selected-count"]').should('contain', '3 selecionadas');

  // Excluir
  cy.get('[data-testid="delete-selected"]').click();
  cy.get('[data-testid="confirm-delete"]').click();

  // Verificar remocao
  cy.get('[data-testid="toast-success"]')
    .should('contain', '3 paginas excluidas');
  cy.get('[data-testid="total-pages"]').should('contain', '47 paginas');

  // Confirmar
  cy.get('[data-testid="confirm-button"]').click();
  cy.get('[data-testid="confirm-yes"]').click();

  // Verificar criacao
  cy.waitForJobStatus('COMPLETED');
  cy.get('[data-testid="success-message"]')
    .should('contain', '47 paginas criadas');
});
```

---

### TC-E2E-03 - Monitoramento de progresso em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-PDF-200 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 3 minutos |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-03: Monitoramento de progresso', () => {
  // Upload de PDF grande
  cy.bulkUpload('livro-200-paginas.pdf', { livro: 'Livro 1' });

  // Observar progresso
  let lastProgress = 0;
  const checkProgress = () => {
    cy.get('[data-testid="progress-value"]').invoke('text').then((text) => {
      const progress = parseInt(text);
      expect(progress).to.be.gte(lastProgress);
      lastProgress = progress;
    });
  };

  // Verificar atualizacoes periodicas
  cy.intercept('GET', '/api/bulk-upload/*/status').as('getStatus');

  for (let i = 0; i < 5; i++) {
    cy.wait('@getStatus', { timeout: 10000 });
    checkProgress();
    cy.wait(2000);
  }

  // Aguardar conclusao
  cy.get('[data-testid="job-status"]', { timeout: 180000 })
    .should('contain', 'Aguardando Revisao');
});
```

---

## Fluxos Criticos

### TC-E2E-06 - Upload de PDF grande (2000 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-PDF-2000 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30 minutos |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-06: Upload de PDF no limite (2000 paginas)', () => {
  cy.bulkUpload('livro-2000-paginas.pdf', {
    livro: 'Livro 1',
    paginaInicial: 1
  });

  // Aguardar processamento (pode demorar)
  cy.waitForJobStatus('REVIEWING', { timeout: 1800000 }); // 30 min

  // Verificar total de paginas
  cy.get('[data-testid="total-pages"]').should('contain', '2000 paginas');

  // Verificar paginacao funciona
  cy.get('[data-testid="page-number"]').should('contain', '1 / 100'); // 20 por pagina

  // Navegar pelas paginas
  cy.get('[data-testid="next-page"]').click();
  cy.get('[data-testid="page-number"]').should('contain', '2 / 100');
});
```

---

### TC-E2E-07 - Rejeicao de PDF muito grande (> 500 MB)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-PDF-600MB |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 1 minuto |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-07: Rejeicao de arquivo muito grande', () => {
  cy.visit('/bulk-upload');

  // Tentar upload de arquivo grande
  cy.get('[data-testid="dropzone"]').attachFile({
    filePath: 'fixtures/pdfs/livro-600mb.pdf',
    mimeType: 'application/pdf'
  });

  // Verificar erro
  cy.get('[data-testid="error-toast"]', { timeout: 10000 })
    .should('contain', 'excede tamanho maximo de 500 MB');

  // Arquivo nao deve ser aceito
  cy.get('[data-testid="file-name"]').should('not.exist');

  // Botao deve permanecer desabilitado
  cy.get('[data-testid="submit-button"]').should('be.disabled');
});
```

---

## Seguranca E2E

### TC-E2E-09 - Bloqueio de acesso a job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-14 |
| **Massa** | MT-E2E-USER-01, MT-E2E-JOB-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 2 minutos |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-09: Bloqueio de acesso cross-tenant', () => {
  const jobTenantB = 'bulk-job-tenant-b-999';

  // Login como Tenant A
  cy.login('admin@cartorio-a.com.br', 'Admin@123');

  // Tentar acessar job do Tenant B
  cy.visit(`/bulk-upload/${jobTenantB}`, { failOnStatusCode: false });

  // Verificar erro 404
  cy.get('[data-testid="error-page"]').should('be.visible');
  cy.contains('Nao encontrado').should('be.visible');

  // Nenhum dado do Tenant B deve aparecer
  cy.get('body').should('not.contain', 'Cartorio do 2o Oficio');

  // Verificar log de seguranca
  cy.task('db:query', {
    query: `
      SELECT * FROM security_logs
      WHERE event_type = 'CROSS_TENANT_ACCESS'
      AND user_id = '550e8400-e29b-41d4-a716-446655440010'
      ORDER BY created_at DESC LIMIT 1
    `
  }).then((result) => {
    expect(result.rows[0].severity).to.equal('CRITICO');
    expect(result.rows[0].resource_id).to.equal(jobTenantB);
  });
});
```

---

### TC-E2E-10 - Validacao de permissoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-USER-READER |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 1 minuto |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
it('TC-E2E-10: Usuario sem permissao de bulk upload', () => {
  // Login como usuario leitor (sem permissao)
  cy.login('leitor@cartorio-a.com.br', 'Leitor@123');

  // Tentar acessar tela de bulk upload
  cy.visit('/bulk-upload', { failOnStatusCode: false });

  // Verificar bloqueio
  cy.get('[data-testid="permission-error"]')
    .should('contain', 'Voce nao tem permissao');

  // Redirect para dashboard
  cy.url().should('include', '/dashboard');
});
```

---

## Helpers Customizados

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('bulkUpload', (pdfFile: string, options: any) => {
  cy.visit('/bulk-upload');
  cy.get('[data-testid="livro-select"]').select(options.livro);

  if (options.paginaInicial) {
    cy.get('[data-testid="pagina-inicial"]').clear().type(String(options.paginaInicial));
  }

  cy.get('[data-testid="dropzone"]').attachFile({
    filePath: `fixtures/pdfs/${pdfFile}`,
    mimeType: 'application/pdf'
  });

  cy.get('[data-testid="submit-button"]').click();
  cy.url().should('match', /\/bulk-upload\/bulk-job-\w+/);
});

Cypress.Commands.add('waitForJobStatus', (status: string, options = {}) => {
  const timeout = options.timeout || 180000;

  cy.get('[data-testid="job-status"]', { timeout })
    .should(($el) => {
      const text = $el.text().toLowerCase();
      expect(text).to.include(status.toLowerCase());
    });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-PDF-100 | RN-015.1 a RN-015.4 | UC01-04 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-PDF-50 | RN-015.3 | UC03 |
| TC-E2E-03 | CN-E2E-05 | MT-E2E-PDF-200 | RN-015.5 | UC05 |
| TC-E2E-06 | CN-E2E-07 | MT-E2E-PDF-2000 | RN-015.1 | UC01, UC02 |
| TC-E2E-09 | CN-E2E-14 | MT-E2E-JOB-TENANT-B | RN-015.1 | UC05 |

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
| TC-E2E-10 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
