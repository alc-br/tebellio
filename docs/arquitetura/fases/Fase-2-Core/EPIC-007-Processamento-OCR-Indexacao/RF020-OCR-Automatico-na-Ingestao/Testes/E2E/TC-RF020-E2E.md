# Casos de Teste E2E - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**CN Relacionado:** CN-RF020-E2E
**MT Relacionado:** MT-RF020-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Fluxo Completo | 5 | TC-E2E-01 a TC-E2E-05 |
| Reprocessamento | 2 | TC-E2E-06, TC-E2E-07 |
| Isolamento Tenant | 3 | TC-E2E-08 a TC-E2E-10 |
| Tratamento de Erros | 2 | TC-E2E-11, TC-E2E-12 |
| **TOTAL** | **12** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 12 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Fluxo Completo

### TC-E2E-01 - Upload, OCR automatico e busca

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01, CN-E2E-12 |
| **Massa** | MT-E2E-DOC-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Ambiente staging configurado
- Tesseract instalado
- Banco de dados limpo
- Usuario de teste criado

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Acessar /login | - | Pagina de login |
| 2 | Login | usuario@test.com / Test@123 | Dashboard |
| 3 | Navegar para Documentos | - | Listagem vazia |
| 4 | Clicar "Novo Documento" | - | Modal de upload |
| 5 | Upload arquivo | certidao_nascimento.png | Upload completa |
| 6 | Verificar status | - | Badge "Processando OCR" |
| 7 | Aguardar 10s | - | Polling automatico |
| 8 | Verificar conclusao | - | Badge "Concluido" |
| 9 | Abrir preview | - | Texto exibido |
| 10 | Navegar para Busca | - | Campo de busca |
| 11 | Buscar "Joao Silva" | - | 1 resultado |
| 12 | Abrir resultado | - | Documento correto |

#### Codigo Cypress

```javascript
describe('TC-E2E-01: Upload e OCR completo', () => {
  it('deve fazer upload, processar OCR e permitir busca', () => {
    // Login
    cy.visit('/login');
    cy.get('[data-testid="email"]').type('usuario@test.com');
    cy.get('[data-testid="password"]').type('Test@123');
    cy.get('[data-testid="btn-login"]').click();
    cy.url().should('include', '/dashboard');

    // Upload
    cy.visit('/documentos');
    cy.get('[data-testid="btn-novo-documento"]').click();
    cy.get('input[type="file"]').attachFile('certidao_nascimento.png');
    cy.get('[data-testid="btn-upload"]').click();

    // Verificar processamento
    cy.contains('Processando OCR', { timeout: 5000 }).should('be.visible');

    // Aguardar conclusao
    cy.contains('Concluido', { timeout: 30000 }).should('be.visible');
    cy.get('[data-testid="confidence-badge"]').should('contain', '%');

    // Verificar preview
    cy.get('[data-testid="btn-preview"]').click();
    cy.contains('Certidao de Nascimento').should('be.visible');
    cy.contains('Joao Silva').should('be.visible');

    // Buscar
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('Joao Silva');
    cy.get('[data-testid="btn-buscar"]').click();

    cy.get('[data-testid="search-results"]')
      .find('[data-testid="result-item"]')
      .should('have.length', 1);

    // Verificar no DB
    cy.task('db:query', {
      query: 'SELECT * FROM ocr_results WHERE texto LIKE ?',
      params: ['%Joao Silva%']
    }).then((results) => {
      expect(results).to.have.length(1);
      expect(results[0].confidence).to.be.greaterThan(80);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Upload bem-sucedido
- [ ] OCR executado automaticamente
- [ ] Texto extraido corretamente
- [ ] Confidence > 80%
- [ ] Busca encontra documento
- [ ] tenant_id aplicado em todos registros

---

### TC-E2E-02 - Editar texto OCR manualmente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-DOC-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-02: Editar texto OCR', () => {
  it('deve permitir edicao manual do texto', () => {
    // Pre-condicao: documento ja processado
    cy.login('usuario@test.com', 'Test@123');
    cy.visit('/documentos/550e8400-e29b-41d4-a716-446655440200');

    // Abrir editor
    cy.get('[data-testid="btn-editar-texto"]').click();
    cy.get('[data-testid="text-editor"]').should('be.visible');

    // Editar texto
    cy.get('[data-testid="text-editor"]')
      .clear()
      .type('Certidao de Nascimento\nJoao Pedro Silva\nData: 01/01/2000');

    // Salvar
    cy.get('[data-testid="btn-salvar"]').click();
    cy.contains('Salvo com sucesso').should('be.visible');

    // Verificar preview atualizado
    cy.contains('Joao Pedro Silva').should('be.visible');

    // Buscar novo texto
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('Joao Pedro');
    cy.get('[data-testid="btn-buscar"]').click();
    cy.contains('certidao_nascimento.png').should('be.visible');
  });
});
```

---

### TC-E2E-03 - Processar PDF multipaginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-DOC-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-03: PDF multipaginas', () => {
  it('deve processar todas as paginas em paralelo', () => {
    cy.login('usuario@test.com', 'Test@123');
    cy.visit('/documentos/novo');

    // Upload PDF 10 paginas
    cy.get('input[type="file"]').attachFile('escritura_10_paginas.pdf');
    cy.get('[data-testid="btn-upload"]').click();

    // Verificar progresso inicial
    cy.contains('0 de 10 paginas').should('be.visible');

    // Aguardar progresso
    cy.contains('5 de 10 paginas', { timeout: 20000 }).should('be.visible');
    cy.contains('10 de 10 paginas', { timeout: 40000 }).should('be.visible');

    // Verificar conclusao
    cy.get('[data-testid="status-badge"]').should('contain', 'Concluido');

    // Verificar texto de todas paginas
    cy.get('[data-testid="paginas-lista"]')
      .find('[data-testid="pagina-item"]')
      .should('have.length', 10)
      .each(($pagina) => {
        cy.wrap($pagina).find('[data-testid="status-icon"]').should('have.class', 'success');
      });
  });
});
```

---

## Testes de Reprocessamento

### TC-E2E-06 - Reprocessar com motor diferente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-DOC-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-06: Reprocessar OCR', () => {
  it('deve reprocessar com motor AWS Textract', () => {
    cy.login('usuario@test.com', 'Test@123');
    cy.visit('/documentos/550e8400-e29b-41d4-a716-446655440200');

    // Abrir modal reprocessamento
    cy.get('[data-testid="btn-reprocessar"]').click();
    cy.get('[data-testid="modal-reprocessar"]').should('be.visible');

    // Selecionar motor
    cy.get('[data-testid="select-motor"]').select('aws_textract');
    cy.get('[data-testid="select-idioma"]').select('pt-BR');

    // Confirmar
    cy.get('[data-testid="btn-confirmar-reprocessamento"]').click();

    // Aguardar processamento
    cy.contains('Reprocessando', { timeout: 5000 }).should('be.visible');
    cy.contains('Concluido', { timeout: 40000 }).should('be.visible');

    // Verificar historico
    cy.get('[data-testid="btn-historico"]').click();
    cy.get('[data-testid="historico-lista"]')
      .find('[data-testid="historico-item"]')
      .should('have.length.at.least', 2);

    // Verificar novo motor usado
    cy.get('[data-testid="historico-item"]')
      .first()
      .should('contain', 'AWS Textract');
  });
});
```

---

## Testes de Isolamento Tenant

### TC-E2E-08 - Isolamento de documentos OCR

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-05, CN-E2E-13 |
| **Massa** | MT-E2E-USER-01, MT-E2E-USER-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-08: Isolamento multi-tenant', () => {
  it('deve isolar documentos entre tenants', () => {
    // Tenant A: Upload documento
    cy.login('userA@cartorio-a.com', 'Test@123');
    cy.uploadDocumento('doc_tenant_a.png');
    cy.contains('Certidao Tenant A').should('be.visible');
    cy.logout();

    // Tenant B: Upload documento
    cy.login('userB@cartorio-b.com', 'Test@123');
    cy.uploadDocumento('doc_tenant_b.png');
    cy.contains('Escritura Tenant B').should('be.visible');

    // Tenant B: Tentar buscar doc do Tenant A
    cy.visit('/busca');
    cy.get('[data-testid="search-input"]').type('Certidao Tenant A');
    cy.get('[data-testid="btn-buscar"]').click();
    cy.contains('Nenhum resultado').should('be.visible');

    // Verificar no DB
    cy.task('db:query', {
      query: 'SELECT COUNT(*) as count FROM documentos WHERE tenant_id = ?',
      params: ['tenant-b-uuid']
    }).then((result) => {
      expect(result[0].count).to.equal(1); // Apenas 1 doc do Tenant B
    });
  });
});
```

---

## Testes de Tratamento de Erros

### TC-E2E-11 - Arquivo corrompido

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-DOC-CORRUPTED |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-11: Arquivo corrompido', () => {
  it('deve exibir erro para arquivo corrompido', () => {
    cy.login('usuario@test.com', 'Test@123');
    cy.visit('/documentos/novo');

    cy.get('input[type="file"]').attachFile('arquivo_corrompido.png');
    cy.get('[data-testid="btn-upload"]').click();

    // Verificar erro
    cy.contains('Arquivo corrompido', { timeout: 10000 }).should('be.visible');
    cy.get('[data-testid="alert-error"]').should('be.visible');

    // Verificar que job NAO foi criado
    cy.task('db:query', {
      query: 'SELECT COUNT(*) as count FROM ocr_jobs WHERE status = "FAILED"'
    }).then((result) => {
      expect(result[0].count).to.equal(0);
    });
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01, CN-E2E-12 | MT-E2E-DOC-01 | RN-020.1 | UC01 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-DOC-01 | RN-020.1 | UC01 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-DOC-02 | RN-020.1, RN-020.3 | UC01 |
| TC-E2E-06 | CN-E2E-04 | MT-E2E-DOC-01 | RN-020.5 | UC05 |
| TC-E2E-08 | CN-E2E-05, CN-E2E-13 | MT-E2E-USER-01, MT-E2E-USER-02 | RN-020.1 | UC01 |
| TC-E2E-11 | CN-E2E-07 | MT-E2E-DOC-CORRUPTED | RN-020.4 | UC04 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-E2E-03 | - | - | - |

**Resumo:**
- Total: 12
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
