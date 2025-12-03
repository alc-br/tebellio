# Casos de Teste - RF072 - E2E

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**Camada:** E2E (End-to-End)
**Status:** Planejamento

---

## Informacoes Gerais

### Objetivo
Casos de teste executaveis E2E usando Cypress/Playwright para validacao de paginacao.

### Ferramenta
- Cypress 13+
- Playwright (alternativa)

### Ambiente
- Frontend: Angular rodando em localhost:4200
- Backend: API rodando em localhost:8000
- Banco de Dados: PostgreSQL de teste

### Cobertura Esperada
- Fluxos criticos: 100%
- Fluxos secundarios: 80%

---

## Configuracao de Testes

### Setup Cypress

```javascript
// cypress.config.js

const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://localhost:4200',
    env: {
      apiUrl: 'http://localhost:8000/api/v1'
    },
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    setupNodeEvents(on, config) {
      // plugins aqui
    },
  },
});
```

---

### Commands Customizados

```javascript
// cypress/support/commands.js

Cypress.Commands.add('login', (username, password) => {
  cy.session([username, password], () => {
    cy.visit('/login');
    cy.get('input[name="username"]').type(username);
    cy.get('input[name="password"]').type(password);
    cy.get('button[type="submit"]').click();
    cy.url().should('not.include', '/login');
  });
});

Cypress.Commands.add('criarLivroSimplex', (codigo) => {
  return cy.request({
    method: 'POST',
    url: `${Cypress.env('apiUrl')}/livros`,
    body: {
      codigo: codigo,
      tipo: 'REGISTRO',
      modo_paginacao: 'SIMPLEX'
    }
  }).then(response => response.body.id);
});

Cypress.Commands.add('criarLivroDuplex', (codigo) => {
  return cy.request({
    method: 'POST',
    url: `${Cypress.env('apiUrl')}/livros`,
    body: {
      codigo: codigo,
      tipo: 'REGISTRO',
      modo_paginacao: 'DUPLEX'
    }
  }).then(response => response.body.id);
});

Cypress.Commands.add('uploadPagina', (livroId, arquivo, tipo = 'FRENTE') => {
  cy.fixture(arquivo, 'base64').then(fileContent => {
    cy.get('input[type="file"]').attachFile({
      fileContent,
      fileName: arquivo,
      mimeType: 'image/jpeg',
      encoding: 'base64'
    });
  });

  if (tipo === 'VERSO') {
    cy.get('mat-radio-button[value="VERSO"]').click();
  }

  cy.get('button[type="submit"]').click();
});
```

---

## TC01 - Upload Simplex

### TC01.01 - Fluxo Completo Upload Simplex

```javascript
describe('RF072 - Upload Simplex', () => {
  beforeEach(() => {
    cy.login('operador@cartorio.com', 'senha123');
  });

  it('CN01-E2E: deve realizar upload completo de pagina em livro Simplex', () => {
    // Arrange
    cy.criarLivroSimplex('A-001-TEST').then(livroId => {
      // Act
      cy.visit(`/livros/${livroId}`);
      cy.get('[data-cy="btn-adicionar-pagina"]').click();

      // Verificar campo tipo desabilitado
      cy.get('select[formControlName="tipoPagina"]')
        .should('be.disabled')
        .should('have.value', 'FRENTE');

      // Upload
      cy.uploadPagina(livroId, 'test-images/pagina-001.jpg');

      // Assert
      cy.get('mat-snack-bar-container')
        .should('contain', 'Pagina 1 inserida com sucesso')
        .should('be.visible');

      cy.get('[data-cy="tabela-paginas"]')
        .find('tr')
        .should('have.length', 2); // header + 1 linha

      cy.get('[data-cy="pagina-row-1"]')
        .should('contain', '1')
        .should('contain', 'FRENTE');

      cy.get('[data-cy="thumbnail-1"]')
        .should('be.visible');
    });
  });
});
```

---

### TC01.02 - Upload Sequencial 10 Paginas

```javascript
it('CN02-E2E: deve inserir 10 paginas sequencialmente', () => {
  cy.criarLivroSimplex('A-002-TEST').then(livroId => {
    cy.visit(`/livros/${livroId}`);

    // Upload de 10 paginas
    for (let i = 1; i <= 10; i++) {
      cy.get('[data-cy="btn-adicionar-pagina"]').click();
      cy.uploadPagina(livroId, `test-images/pagina-${String(i).padStart(3, '0')}.jpg`);
      cy.get('mat-snack-bar-container', { timeout: 10000 })
        .should('contain', `Pagina ${i} inserida`);
    }

    // Verificar todas as 10 paginas
    cy.get('[data-cy="tabela-paginas"] tbody tr').should('have.length', 10);

    // Verificar numeracao sequencial
    cy.get('[data-cy="pagina-row-1"]').should('contain', '1');
    cy.get('[data-cy="pagina-row-10"]').should('contain', '10');

    // Verificar status do livro
    cy.get('[data-cy="livro-total-paginas"]').should('contain', '10 paginas');
  });
});
```

---

### TC01.03 - Tentativa Verso Rejeitada

```javascript
it('CN03-E2E: deve bloquear insercao de verso em livro Simplex', () => {
  cy.criarLivroSimplex('A-003-TEST').then(livroId => {
    // Tentar forcar verso via API
    cy.request({
      method: 'POST',
      url: `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`,
      body: {
        imagem: 'base64_fake_image',
        tipo_pagina: 'VERSO'
      },
      failOnStatusCode: false
    }).then(response => {
      expect(response.status).to.eq(400);
      expect(response.body.error.code).to.eq('INVALID_PAGE_TYPE');
      expect(response.body.error.message).to.include('simplex nao aceita verso');
    });

    // Verificar que nenhuma pagina foi criada
    cy.request(`${Cypress.env('apiUrl')}/livros/${livroId}/paginas`)
      .its('body')
      .should('have.length', 0);
  });
});
```

---

### TC01.04 - Inserir em Posicao Especifica

```javascript
it('CN04-E2E: deve preencher lacuna em posicao especifica', () => {
  cy.criarLivroSimplex('A-004-TEST').then(livroId => {
    // Criar paginas 1, 2, 4, 5 (falta 3)
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 1,
      imagem: 'base64_img'
    });
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 2,
      imagem: 'base64_img'
    });
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 4,
      imagem: 'base64_img'
    });
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 5,
      imagem: 'base64_img'
    });

    cy.visit(`/livros/${livroId}`);

    // Verificar indicador de lacuna
    cy.get('[data-cy="lacuna-row-3"]')
      .should('exist')
      .should('contain', 'Pagina faltante');

    // Clicar em inserir pagina 3
    cy.get('[data-cy="btn-inserir-pagina-3"]').click();

    // Verificar numero pre-preenchido
    cy.get('input[formControlName="numeroPagina"]')
      .should('have.value', '3');

    cy.uploadPagina(livroId, 'test-images/pagina-003.jpg');

    // Verificar lacuna preenchida
    cy.get('[data-cy="lacuna-row-3"]').should('not.exist');
    cy.get('[data-cy="pagina-row-3"]').should('exist');

    // Verificar sequencia completa
    cy.get('[data-cy="tabela-paginas"] tbody tr').should('have.length', 5);
  });
});
```

---

### TC01.05 - Duplicidade Bloqueada

```javascript
it('CN05-E2E: deve bloquear numero duplicado', () => {
  cy.criarLivroSimplex('A-005-TEST').then(livroId => {
    // Criar pagina 5
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 5,
      imagem: 'base64_img'
    });

    cy.visit(`/livros/${livroId}`);
    cy.get('[data-cy="btn-adicionar-pagina"]').click();

    // Digitar numero 5 manualmente
    cy.get('input[formControlName="numeroPagina"]').type('5');
    cy.uploadPagina(livroId, 'test-images/pagina-005-novo.jpg');

    // Verificar erro
    cy.get('mat-error')
      .should('contain', 'Pagina 5 ja existe');

    // Verificar que pagina original nao foi modificada
    cy.visit(`/livros/${livroId}`);
    cy.get('[data-cy="tabela-paginas"] tbody tr').should('have.length', 1);
  });
});
```

---

## TC02 - Upload Duplex

### TC02.01 - Fluxo Completo Folha Duplex

```javascript
describe('RF072 - Upload Duplex', () => {
  it('CN06-E2E: deve inserir folha completa em livro Duplex', () => {
    cy.login('operador@cartorio.com', 'senha123');
    cy.criarLivroDuplex('B-001-TEST').then(livroId => {
      cy.visit(`/livros/${livroId}`);

      // Inserir FRENTE
      cy.get('[data-cy="btn-adicionar-pagina"]').click();
      cy.get('mat-radio-button[value="FRENTE"]').click();
      cy.uploadPagina(livroId, 'test-images/folha-01-frente.jpg', 'FRENTE');

      cy.get('mat-snack-bar-container')
        .should('contain', 'Pagina 1 inserida');

      // Verificar indicador verso pendente
      cy.get('[data-cy="folha-card-1"]')
        .should('have.class', 'parcial')
        .should('contain', 'Verso pendente');

      // Inserir VERSO
      cy.get('[data-cy="btn-adicionar-verso-1"]').click();
      cy.get('mat-radio-button[value="VERSO"]').should('be.checked');
      cy.get('input[formControlName="folha"]').should('have.value', '1');
      cy.uploadPagina(livroId, 'test-images/folha-01-verso.jpg', 'VERSO');

      cy.get('mat-snack-bar-container')
        .should('contain', 'Pagina 2 inserida');

      // Verificar folha completa
      cy.get('[data-cy="folha-card-1"]')
        .should('have.class', 'completa')
        .should('contain', 'Completa');

      // Verificar visualizacao frente e verso
      cy.get('[data-cy="folha-1-frente"]').should('be.visible');
      cy.get('[data-cy="folha-1-verso"]').should('be.visible');
    });
  });
});
```

---

### TC02.02 - Bloqueio Verso sem Frente

```javascript
it('CN07-E2E: deve bloquear verso sem frente', () => {
  cy.criarLivroDuplex('B-002-TEST').then(livroId => {
    cy.visit(`/livros/${livroId}`);
    cy.get('[data-cy="btn-adicionar-pagina"]').click();

    // Selecionar VERSO
    cy.get('mat-radio-button[value="VERSO"]').click();
    cy.get('input[formControlName="folha"]').type('1');

    // Verificar botao desabilitado
    cy.get('button[type="submit"]').should('be.disabled');

    // Verificar mensagem de erro
    cy.get('mat-error')
      .should('contain', 'nao possui frente')
      .should('contain', 'Insira a frente primeiro');
  });
});
```

---

### TC02.03 - Marcar Verso como Branco

```javascript
it('CN08-E2E: deve permitir marcar verso como branco', () => {
  cy.criarLivroDuplex('B-003-TEST').then(livroId => {
    // Criar frente primeiro
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      tipo_pagina: 'FRENTE',
      imagem: 'base64_img'
    });

    cy.visit(`/livros/${livroId}`);
    cy.get('[data-cy="btn-adicionar-verso-1"]').click();

    // Marcar verso em branco
    cy.get('mat-checkbox[formControlName="versoEmBranco"]').click();

    // Verificar campo arquivo desabilitado
    cy.get('input[type="file"]').should('be.disabled');

    // Digitar justificativa
    cy.get('textarea[formControlName="justificativa"]')
      .type('Verso original em branco');

    cy.get('button[type="submit"]').click();

    // Verificar sucesso
    cy.get('mat-snack-bar-container')
      .should('contain', 'Pagina 2 inserida');

    // Verificar visual verso branco
    cy.get('[data-cy="folha-card-1"]')
      .should('contain', 'Verso em Branco');

    cy.get('[data-cy="folha-1-verso"]')
      .find('mat-icon')
      .should('contain', 'insert_drive_file');
  });
});
```

---

### TC02.04 - Sequencia 5 Folhas Duplex

```javascript
it('CN09-E2E: deve validar numeracao em 5 folhas', () => {
  cy.criarLivroDuplex('B-004-TEST').then(livroId => {
    const folhas = [
      { frente: 'folha-01-frente.jpg', verso: 'folha-01-verso.jpg' },
      { frente: 'folha-02-frente.jpg', verso: 'folha-02-verso.jpg' },
      { frente: 'folha-03-frente.jpg', verso: 'folha-03-verso.jpg' },
      { frente: 'folha-04-frente.jpg', verso: 'folha-04-verso.jpg' },
      { frente: 'folha-05-frente.jpg', verso: 'folha-05-verso.jpg' },
    ];

    cy.visit(`/livros/${livroId}`);

    folhas.forEach((folha, index) => {
      const folhaNum = index + 1;
      const paginaFrente = folhaNum * 2 - 1;
      const paginaVerso = folhaNum * 2;

      // Inserir frente
      cy.get('[data-cy="btn-adicionar-pagina"]').click();
      cy.get('mat-radio-button[value="FRENTE"]').click();
      cy.uploadPagina(livroId, `test-images/${folha.frente}`, 'FRENTE');
      cy.get('mat-snack-bar-container', { timeout: 10000 })
        .should('contain', `Pagina ${paginaFrente} inserida`);

      // Inserir verso
      cy.get(`[data-cy="btn-adicionar-verso-${folhaNum}"]`).click();
      cy.uploadPagina(livroId, `test-images/${folha.verso}`, 'VERSO');
      cy.get('mat-snack-bar-container', { timeout: 10000 })
        .should('contain', `Pagina ${paginaVerso} inserida`);
    });

    // Verificar resultado final
    cy.get('[data-cy="livro-total-folhas"]').should('contain', '5 folhas');
    cy.get('[data-cy="livro-total-paginas"]').should('contain', '10 paginas');

    // Verificar numeracao
    cy.get('[data-cy="folha-card-1"]').should('contain', 'Paginas 1, 2');
    cy.get('[data-cy="folha-card-5"]').should('contain', 'Paginas 9, 10');
  });
});
```

---

## TC03 - Dashboard de Integridade

### TC03.01 - Gerar Relatorio Integridade

```javascript
describe('RF072 - Integridade', () => {
  it('CN11-E2E: deve gerar relatorio de integridade com lacunas', () => {
    cy.login('admin@cartorio.com', 'senha123');
    cy.criarLivroSimplex('A-006-TEST').then(livroId => {
      // Criar paginas com lacunas
      [1, 2, 4, 5, 7, 8].forEach(num => {
        cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
          numero_pagina: num,
          imagem: 'base64_img'
        });
      });

      cy.visit(`/livros/${livroId}`);
      cy.get('[data-cy="menu-opcoes"]').click();
      cy.get('[data-cy="menu-validar-integridade"]').click();

      // Aguardar processamento
      cy.get('[data-cy="loading-integridade"]', { timeout: 5000 })
        .should('not.exist');

      // Verificar dashboard
      cy.get('[data-cy="status-integridade"]')
        .should('contain', 'INCONSISTENTE');

      cy.get('[data-cy="total-paginas"]').should('contain', '6');
      cy.get('[data-cy="paginas-faltantes"]').should('contain', '2');

      // Verificar detalhes
      cy.get('[data-cy="lacuna-item"]').should('have.length', 2);
      cy.get('[data-cy="lacuna-item-3"]')
        .should('contain', 'Pagina 3')
        .should('contain', 'FALTANTE');
      cy.get('[data-cy="lacuna-item-6"]')
        .should('contain', 'Pagina 6')
        .should('contain', 'FALTANTE');
    });
  });
});
```

---

### TC03.02 - Filtrar Lacunas

```javascript
it('CN12-E2E: deve filtrar lacunas por tipo', () => {
  cy.login('admin@cartorio.com', 'senha123');
  cy.criarLivroSimplex('A-007-TEST').then(livroId => {
    // Criar cenario: 2 faltantes, 1 duplicidade
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 1,
      imagem: 'img1'
    });
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 4,
      imagem: 'img2'
    });
    // Duplicar pagina 4
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
      numero_pagina: 4,
      imagem: 'img3',
      failOnStatusCode: false
    });

    cy.visit(`/livros/${livroId}/integridade`);

    // Verificar total
    cy.get('[data-cy="lacuna-item"]').should('have.length', 3);

    // Filtrar faltantes
    cy.get('[data-cy="filtro-PAGINA_FALTANTE"]').click();
    cy.get('[data-cy="lacuna-item"]').should('have.length', 2);

    // Filtrar duplicidades
    cy.get('[data-cy="filtro-DUPLICIDADE"]').click();
    cy.get('[data-cy="lacuna-item"]').should('have.length', 1);

    // Voltar para todos
    cy.get('[data-cy="filtro-TODOS"]').click();
    cy.get('[data-cy="lacuna-item"]').should('have.length', 3);
  });
});
```

---

### TC03.03 - Timeline Visual

```javascript
it('CN13-E2E: deve exibir timeline com lacunas destacadas', () => {
  cy.criarLivroSimplex('A-008-TEST').then(livroId => {
    // Criar paginas: 1, 2, 4, 5
    [1, 2, 4, 5].forEach(num => {
      cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
        numero_pagina: num,
        imagem: 'img'
      });
    });

    cy.visit(`/livros/${livroId}/integridade`);

    // Verificar timeline
    cy.get('[data-cy="timeline-pagina-1"]')
      .should('have.class', 'pagina-existente');

    cy.get('[data-cy="timeline-pagina-3"]')
      .should('have.class', 'pagina-faltante')
      .trigger('mouseover');

    cy.get('.mat-tooltip')
      .should('contain', 'Pagina 3 - FALTANTE');

    // Clicar em lacuna deve abrir correcao
    cy.get('[data-cy="timeline-pagina-3"]').click();
    cy.get('[data-cy="wizard-correcao"]').should('be.visible');
  });
});
```

---

### TC03.04 - Exportar PDF

```javascript
it('CN14-E2E: deve exportar relatorio como PDF', () => {
  cy.criarLivroSimplex('A-009-TEST').then(livroId => {
    cy.visit(`/livros/${livroId}/integridade`);

    cy.get('[data-cy="btn-exportar-pdf"]').click();

    // Verificar download
    const downloadPath = 'cypress/downloads';
    cy.readFile(`${downloadPath}/integridade-${livroId}.pdf`, { timeout: 10000 })
      .should('exist');

    cy.task('getPdfContent', `${downloadPath}/integridade-${livroId}.pdf`)
      .should('contain', 'Relatorio de Integridade');
  });
});
```

---

## TC04 - Wizard de Correcao

### TC04.01 - Wizard Inserir Pagina

```javascript
describe('RF072 - Correcao', () => {
  it('CN16-E2E: deve corrigir lacuna usando wizard', () => {
    cy.login('admin@cartorio.com', 'senha123');
    cy.criarLivroSimplex('A-010-TEST').then(livroId => {
      // Criar lacuna
      [1, 2, 4].forEach(num => {
        cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
          numero_pagina: num,
          imagem: 'img'
        });
      });

      cy.visit(`/livros/${livroId}/integridade`);
      cy.get('[data-cy="btn-corrigir-lacuna-3"]').click();

      // Passo 1: Tipo de correcao
      cy.get('[data-cy="wizard-step-1"]').should('be.visible');
      cy.get('mat-radio-button[value="INSERIR_PAGINA"]').click();
      cy.get('[data-cy="btn-proximo"]').click();

      // Passo 2: Dados
      cy.get('[data-cy="wizard-step-2"]').should('be.visible');
      cy.fixture('test-images/pagina-003.jpg', 'base64').then(file => {
        cy.get('input[type="file"]').attachFile({
          fileContent: file,
          fileName: 'pagina-003.jpg',
          mimeType: 'image/jpeg',
          encoding: 'base64'
        });
      });
      cy.get('[data-cy="btn-proximo"]').click();

      // Passo 3: Confirmacao
      cy.get('[data-cy="wizard-step-3"]').should('be.visible');
      cy.get('[data-cy="confirmacao-tipo"]').should('contain', 'INSERIR_PAGINA');
      cy.get('[data-cy="confirmacao-pagina"]').should('contain', '3');
      cy.get('[data-cy="btn-aplicar-correcao"]').click();

      // Verificar sucesso
      cy.get('mat-snack-bar-container')
        .should('contain', 'Correcao aplicada com sucesso');

      cy.get('[data-cy="lacuna-item-3"]').should('not.exist');
    });
  });
});
```

---

### TC04.02 - Historico de Auditorias

```javascript
it('CN19-E2E: deve exibir historico de auditorias', () => {
  cy.criarLivroSimplex('A-011-TEST').then(livroId => {
    // Realizar 2 correcoes
    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/corrigir-paginacao`, {
      numero_pagina: 5,
      tipo_correcao: 'INSERIR_PAGINA',
      imagem: 'img',
      justificativa: 'Digitalizacao atrasada'
    });

    cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/corrigir-paginacao`, {
      folha: 3,
      tipo_pagina: 'VERSO',
      tipo_correcao: 'MARCAR_BRANCO',
      justificativa: 'Verso original em branco'
    });

    cy.visit(`/livros/${livroId}`);
    cy.get('[data-cy="tab-auditoria"]').click();

    // Verificar listagem
    cy.get('[data-cy="auditoria-item"]').should('have.length', 2);

    cy.get('[data-cy="auditoria-item-0"]')
      .should('contain', 'MARCAR_BRANCO')
      .should('contain', 'Verso original em branco')
      .should('contain', 'admin@cartorio.com');

    cy.get('[data-cy="auditoria-item-1"]')
      .should('contain', 'INSERIR_PAGINA')
      .should('contain', 'Digitalizacao atrasada');
  });
});
```

---

## TC05 - Performance e Stress

### TC05.01 - Upload 50 Paginas

```javascript
describe('RF072 - Performance', () => {
  it('CN21-E2E: deve suportar upload de 50 paginas', () => {
    cy.login('operador@cartorio.com', 'senha123');
    cy.criarLivroSimplex('A-PERF-TEST').then(livroId => {
      const inicio = Date.now();

      for (let i = 1; i <= 50; i++) {
        cy.request('POST', `${Cypress.env('apiUrl')}/livros/${livroId}/paginas`, {
          numero_pagina: i,
          imagem: `base64_img_${i}`,
          tipo_pagina: 'FRENTE'
        }).then(response => {
          expect(response.status).to.eq(201);
        });
      }

      const fim = Date.now();
      const tempoTotal = (fim - inicio) / 1000;

      cy.log(`Tempo total: ${tempoTotal}s`);
      expect(tempoTotal).to.be.lessThan(300); // < 5min

      // Verificar resultado
      cy.visit(`/livros/${livroId}`);
      cy.get('[data-cy="tabela-paginas"] tbody tr').should('have.length', 50);
    });
  });
});
```

---

## Comandos de Execucao

```bash
# Executar todos os testes E2E RF072
npx cypress run --spec "cypress/e2e/rf072/**/*.cy.js"

# Com interface grafica
npx cypress open

# Apenas um cenario
npx cypress run --spec "cypress/e2e/rf072/upload-simplex.cy.js"

# Com video e screenshots
npx cypress run --spec "cypress/e2e/rf072/**/*.cy.js" --video --screenshot

# Headless
npx cypress run --headless --browser chrome
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
