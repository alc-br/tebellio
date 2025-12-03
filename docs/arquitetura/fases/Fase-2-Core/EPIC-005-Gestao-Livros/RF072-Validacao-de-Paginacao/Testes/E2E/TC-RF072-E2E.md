# Test Cases E2E - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**UC Relacionado:** UC-RF072
**Tipo:** E2E (End-to-End)

---

## Resumo Executivo

| Metrica | Valor |
|---------|-------|
| Total de Test Cases | 17 |
| Prioridade Critica | 8 |
| Prioridade Alta | 7 |
| Prioridade Media | 2 |
| Framework Recomendado | Cypress / Playwright |
| Tempo Total Estimado | 71 minutos |

---

## TC-E2E-01 - Criar livro simplex e inserir primeira pagina

**ID:** TC-E2E-01
**Cenario:** CN-E2E-01
**Prioridade:** Critica
**Tempo Estimado:** 3 minutos

### Setup

```javascript
describe('RF072 - TC-E2E-01', () => {
  beforeEach(() => {
    cy.login('admin@test.com', 'senha123');
    cy.visit('/gestao-livros');
  });

  afterEach(() => {
    cy.cleanupTestData('livros', { titulo: 'Livro Simplex Teste' });
  });
});
```

### Test Steps

```javascript
it('deve criar livro simplex e inserir primeira pagina', () => {
  // Passo 1: Acessar Gestao de Livros
  cy.url().should('include', '/gestao-livros');

  // Passo 2: Clicar em Novo Livro
  cy.get('[data-testid="btn-novo-livro"]').click();

  // Passo 3: Preencher formulario
  cy.get('[data-testid="input-titulo"]').type('Livro Simplex Teste');
  cy.get('[data-testid="select-tipo"]').select('SIMPLEX');

  // Passo 4: Salvar livro
  cy.get('[data-testid="btn-salvar-livro"]').click();
  cy.get('[data-testid="toast-success"]').should('contain', 'Livro criado com sucesso');

  // Passo 5: Adicionar primeira pagina
  cy.get('[data-testid="btn-adicionar-pagina"]').click();

  // Passo 6: Fazer upload
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/pagina-01.jpg');

  // Passo 7: Preview exibido
  cy.get('[data-testid="preview-imagem"]').should('be.visible');

  // Passo 8: Confirmar
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validacoes
  cy.get('[data-testid="lista-paginas"]').should('contain', 'Pagina 1');
  cy.get('[data-testid="pagina-1"]').within(() => {
    cy.contains('Folha 1').should('exist');
    cy.contains('FRENTE').should('exist');
  });
  cy.get('[data-testid="select-lado"]').should('not.exist'); // Simplex nao tem opcao verso
});
```

### Validacoes de Banco

```sql
-- Validar livro criado
SELECT id, titulo, modo_paginacao, tenant_id
FROM livros
WHERE titulo = 'Livro Simplex Teste'
  AND modo_paginacao = 'SIMPLEX';

-- Validar pagina inserida
SELECT numero_pagina, numero_folha, lado
FROM paginas
WHERE livro_id = :livro_id
  AND numero_pagina = 1
  AND lado = 'FRENTE';
```

---

## TC-E2E-02 - Inserir sequencia de paginas em livro simplex

**ID:** TC-E2E-02
**Cenario:** CN-E2E-02
**Prioridade:** Critica
**Tempo Estimado:** 4 minutos

### Setup

```javascript
beforeEach(() => {
  cy.login('admin@test.com', 'senha123');
  cy.createTestBook({ tipo: 'SIMPLEX', paginas: 1 }); // Helper cria livro com 1 pagina
  cy.visit('/livros/:livroId');
});
```

### Test Steps

```javascript
it('deve inserir sequencia de 3 paginas em simplex', () => {
  // Verificar pagina 1 existe
  cy.get('[data-testid="pagina-1"]').should('exist');

  // Inserir pagina 2
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/pagina-02.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Inserir pagina 3
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/pagina-03.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar lista
  cy.get('[data-testid="lista-paginas"]').children().should('have.length', 3);

  // Validar cada pagina
  [1, 2, 3].forEach(num => {
    cy.get(`[data-testid="pagina-${num}"]`).within(() => {
      cy.contains(`Pagina ${num}`).should('exist');
      cy.contains(`Folha ${num}`).should('exist');
      cy.contains('FRENTE').should('exist');
    });
  });

  // Validar proxima pagina
  cy.get('[data-testid="info-proxima-pagina"]').should('contain', '4');
});
```

---

## TC-E2E-03 - Visualizar paginacao simplex no frontend

**ID:** TC-E2E-03
**Cenario:** CN-E2E-03
**Prioridade:** Alta
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve visualizar grid de paginacao simplex', () => {
  // Pre-condicao: Livro com 5 paginas
  cy.createTestBook({ tipo: 'SIMPLEX', paginas: 5 });
  cy.visit('/livros/:livroId/paginacao');

  // Verificar grid
  cy.get('[data-testid="grid-paginas"]').should('be.visible');
  cy.get('[data-testid="card-pagina"]').should('have.length', 5);

  // Verificar cada card
  cy.get('[data-testid="card-pagina"]').each(($card, index) => {
    const num = index + 1;
    cy.wrap($card).within(() => {
      cy.get('[data-testid="miniatura"]').should('exist');
      cy.contains(`Pagina ${num}`).should('exist');
      cy.contains(`Folha ${num}`).should('exist');
      cy.get('[data-testid="icone-frente"]').should('exist');
    });
  });

  // Testar navegacao
  cy.get('[data-testid="btn-proxima"]').click();
  cy.get('[data-testid="pagina-atual"]').should('contain', '2');

  cy.get('[data-testid="btn-anterior"]').click();
  cy.get('[data-testid="pagina-atual"]').should('contain', '1');
});
```

---

## TC-E2E-04 - Criar livro duplex e inserir frente e verso

**ID:** TC-E2E-04
**Cenario:** CN-E2E-04
**Prioridade:** Critica
**Tempo Estimado:** 4 minutos

### Test Steps

```javascript
it('deve criar livro duplex e inserir primeira folha completa', () => {
  // Criar livro DUPLEX
  cy.visit('/gestao-livros');
  cy.get('[data-testid="btn-novo-livro"]').click();
  cy.get('[data-testid="input-titulo"]').type('Livro Duplex Teste');
  cy.get('[data-testid="select-tipo"]').select('DUPLEX');
  cy.get('[data-testid="btn-salvar-livro"]').click();

  // Inserir FRENTE
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="select-lado"]').should('be.visible'); // Duplex tem opcao
  cy.get('[data-testid="select-lado"]').select('FRENTE');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/frente-01.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar frente inserida
  cy.get('[data-testid="pagina-1"]').within(() => {
    cy.contains('Pagina 1').should('exist');
    cy.contains('Folha 1').should('exist');
    cy.contains('FRENTE').should('exist');
  });
  cy.get('[data-testid="estado-folha-1"]').should('contain', 'PARCIAL');

  // Inserir VERSO
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="select-lado"]').should('have.value', 'VERSO'); // Pre-selecionado
  cy.get('[data-testid="sugestao-folha"]').should('contain', 'Folha 1');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/verso-01.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar verso inserido
  cy.get('[data-testid="pagina-2"]').within(() => {
    cy.contains('Pagina 2').should('exist');
    cy.contains('Folha 1').should('exist');
    cy.contains('VERSO').should('exist');
  });
  cy.get('[data-testid="estado-folha-1"]').should('contain', 'COMPLETA');

  // Validar agrupamento visual
  cy.get('[data-testid="grupo-folha-1"]').within(() => {
    cy.get('[data-testid="pagina-1"]').should('exist');
    cy.get('[data-testid="pagina-2"]').should('exist');
  });

  // Validar proxima sugestao
  cy.get('[data-testid="info-proxima-pagina"]').should('contain', 'Folha 2 - FRENTE (Pag 3)');
});
```

---

## TC-E2E-05 - Marcar verso como em branco em livro duplex

**ID:** TC-E2E-05
**Cenario:** CN-E2E-05
**Prioridade:** Alta
**Tempo Estimado:** 3 minutos

### Test Steps

```javascript
it('deve marcar verso como em branco', () => {
  // Pre-condicao: Folha 1 completa, Folha 2 apenas frente
  cy.createTestBook({
    tipo: 'DUPLEX',
    folhas: [
      { frente: true, verso: true },  // Folha 1 completa
      { frente: true, verso: false }  // Folha 2 parcial
    ]
  });
  cy.visit('/livros/:livroId');

  // Verificar alerta visual
  cy.get('[data-testid="folha-2"]').should('have.class', 'alerta-incompleta');

  // Clicar em completar folha
  cy.get('[data-testid="btn-completar-folha-2"]').click();

  // Selecionar marcar em branco
  cy.get('[data-testid="modal-completar"]').within(() => {
    cy.contains('Marcar verso em branco').click();
  });

  // Confirmar
  cy.get('[data-testid="btn-confirmar-branco"]').click();
  cy.get('[data-testid="toast-success"]').should('contain', 'Verso marcado como em branco');

  // Validar resultado
  cy.get('[data-testid="pagina-4"]').within(() => {
    cy.get('[data-testid="icone-pagina-branca"]').should('exist');
    cy.contains('EM BRANCO').should('exist');
  });
  cy.get('[data-testid="estado-folha-2"]').should('contain', 'VERSO_EM_BRANCO');

  // Verificar que pode inserir folha 3
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="sugestao-folha"]').should('contain', 'Folha 3 - FRENTE (Pag 5)');
});
```

---

## TC-E2E-06 - Inserir multiplas folhas duplex completas

**ID:** TC-E2E-06
**Cenario:** CN-E2E-06
**Prioridade:** Alta
**Tempo Estimado:** 5 minutos

### Test Steps

```javascript
it('deve inserir 3 folhas duplex completas', () => {
  cy.createTestBook({ tipo: 'DUPLEX' });
  cy.visit('/livros/:livroId');

  // Inserir 3 folhas (6 paginas)
  for (let folha = 1; folha <= 3; folha++) {
    // Frente
    cy.get('[data-testid="btn-adicionar-pagina"]').click();
    cy.get('[data-testid="select-lado"]').select('FRENTE');
    cy.get('[data-testid="input-upload"]').selectFile(`cypress/fixtures/folha-${folha}-frente.jpg`);
    cy.get('[data-testid="btn-confirmar"]').click();
    cy.wait(500);

    // Verso
    cy.get('[data-testid="btn-adicionar-pagina"]').click();
    cy.get('[data-testid="select-lado"]').select('VERSO');
    cy.get('[data-testid="input-upload"]').selectFile(`cypress/fixtures/folha-${folha}-verso.jpg`);
    cy.get('[data-testid="btn-confirmar"]').click();
    cy.wait(500);
  }

  // Validar 6 paginas
  cy.get('[data-testid="lista-paginas"]').children().should('have.length', 6);

  // Validar agrupamento por folha
  [1, 2, 3].forEach(folha => {
    cy.get(`[data-testid="grupo-folha-${folha}"]`).within(() => {
      const paginaFrente = (folha - 1) * 2 + 1;
      const paginaVerso = folha * 2;

      cy.get(`[data-testid="pagina-${paginaFrente}"]`).should('contain', 'FRENTE');
      cy.get(`[data-testid="pagina-${paginaVerso}"]`).should('contain', 'VERSO');
    });

    cy.get(`[data-testid="estado-folha-${folha}"]`).should('contain', 'COMPLETA');
  });

  // Validar proxima sugestao
  cy.get('[data-testid="info-proxima-pagina"]').should('contain', 'Folha 4 - FRENTE (Pag 7)');
});
```

---

## TC-E2E-07 - Executar verificacao de integridade via interface

**ID:** TC-E2E-07
**Cenario:** CN-E2E-07
**Prioridade:** Critica
**Tempo Estimado:** 3 minutos

### Test Steps

```javascript
it('deve detectar lacuna via verificacao de integridade', () => {
  // Pre-condicao: Paginas 1, 2, 3, 5, 6 (falta 4)
  cy.createTestBook({
    tipo: 'SIMPLEX',
    paginas: [1, 2, 3, 5, 6]
  });
  cy.visit('/livros/:livroId');

  // Executar verificacao
  cy.get('[data-testid="btn-verificar-integridade"]').click();

  // Aguardar processamento
  cy.get('[data-testid="loader"]').should('be.visible');
  cy.get('[data-testid="loader"]').should('not.exist', { timeout: 10000 });

  // Validar relatorio
  cy.get('[data-testid="relatorio-integridade"]').should('be.visible');
  cy.get('[data-testid="status-verificacao"]').should('contain', 'INCONSISTENCIAS ENCONTRADAS');

  // Validar lacuna detectada
  cy.get('[data-testid="lista-lacunas"]').within(() => {
    cy.contains('Pagina 4: FALTANTE').should('exist');
    cy.get('[data-testid="severidade-lacuna"]').should('contain', 'ALTA');
  });

  // Validar recomendacoes
  cy.get('[data-testid="recomendacoes"]').should('contain', 'Inserir pagina 4 ou ajustar numeracao');

  // Validar opcoes de acao
  cy.get('[data-testid="acoes-correcao"]').within(() => {
    cy.get('[data-testid="btn-inserir-pagina"]').should('exist');
    cy.get('[data-testid="btn-renumerar"]').should('exist');
    cy.get('[data-testid="btn-marcar-intencional"]').should('exist');
  });

  // Validar badge de alerta
  cy.get('[data-testid="badge-inconsistencias"]').should('contain', '1');
});
```

---

## TC-E2E-08 - Visualizar alerta de verso faltante em duplex

**ID:** TC-E2E-08
**Cenario:** CN-E2E-08
**Prioridade:** Alta
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve exibir alerta de verso faltante automaticamente', () => {
  // Pre-condicao: Folha 3 com frente, sem verso
  cy.createTestBook({
    tipo: 'DUPLEX',
    folhas: [
      { frente: true, verso: true },
      { frente: true, verso: true },
      { frente: true, verso: false } // Folha 3 incompleta
    ]
  });
  cy.visit('/livros/:livroId');

  // Validar alerta visual
  cy.get('[data-testid="folha-3"]').should('have.class', 'borda-alerta');
  cy.get('[data-testid="folha-3"]').within(() => {
    cy.get('[data-testid="icone-alerta"]').should('exist');
    cy.contains('Verso faltante').should('exist');
  });

  // Validar botoes de acao
  cy.get('[data-testid="folha-3"]').within(() => {
    cy.get('[data-testid="btn-adicionar-verso"]').should('be.visible');
    cy.get('[data-testid="btn-marcar-branco"]').should('be.visible');
  });

  // Validar contador
  cy.get('[data-testid="contador-inconsistencias"]').should('contain', '1');

  // Validar severidade
  cy.get('[data-testid="severidade-alerta"]').should('contain', 'MEDIA');
});
```

---

## TC-E2E-09 - Interface bloqueia insercao de verso em livro simplex

**ID:** TC-E2E-09
**Cenario:** CN-E2E-09
**Prioridade:** Critica
**Tempo Estimado:** 1 minuto

### Test Steps

```javascript
it('nao deve exibir opcao de verso em livro simplex', () => {
  cy.createTestBook({ tipo: 'SIMPLEX' });
  cy.visit('/livros/:livroId');

  // Abrir formulario de adicionar pagina
  cy.get('[data-testid="btn-adicionar-pagina"]').click();

  // Validar que campo lado nao existe
  cy.get('[data-testid="select-lado"]').should('not.exist');
  cy.get('[data-testid="radio-verso"]').should('not.exist');

  // Validar tooltip explicativo
  cy.get('[data-testid="info-simplex"]').within(() => {
    cy.contains('Livro simplex: apenas frente').should('exist');
  });

  // Validar que apenas frente e aceito implicitamente
  cy.get('[data-testid="input-upload"]').should('be.visible');
});
```

---

## TC-E2E-10 - Interface impede verso sem frente em duplex

**ID:** TC-E2E-10
**Cenario:** CN-E2E-10
**Prioridade:** Critica
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve bloquear selecao de verso quando livro esta vazio', () => {
  cy.createTestBook({ tipo: 'DUPLEX' });
  cy.visit('/livros/:livroId');

  // Abrir formulario
  cy.get('[data-testid="btn-adicionar-pagina"]').click();

  // Validar que verso esta desabilitado
  cy.get('[data-testid="select-lado"]').should('be.visible');
  cy.get('[data-testid="option-verso"]').should('be.disabled');
  cy.get('[data-testid="option-frente"]').should('not.be.disabled');

  // Validar mensagem
  cy.get('[data-testid="msg-verso-bloqueado"]').should('contain', 'Insira a frente primeiro');

  // Validar que apenas frente pode ser selecionada
  cy.get('[data-testid="select-lado"]').select('FRENTE');
  cy.get('[data-testid="select-lado"]').should('have.value', 'FRENTE');
});
```

---

## TC-E2E-11 - Alerta ao tentar pular folha em duplex

**ID:** TC-E2E-11
**Cenario:** CN-E2E-11
**Prioridade:** Alta
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve exibir alerta ao tentar pular folhas', () => {
  // Pre-condicao: Folhas 1 e 2 completas
  cy.createTestBook({
    tipo: 'DUPLEX',
    folhas: [
      { frente: true, verso: true },
      { frente: true, verso: true }
    ]
  });
  cy.visit('/livros/:livroId');

  // Tentar inserir folha 5 (pulando 3 e 4)
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="select-lado"]').select('FRENTE');
  cy.get('[data-testid="checkbox-manual"]').check(); // Modo manual
  cy.get('[data-testid="input-numero-folha"]').type('5');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/frente-05.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar modal de alerta
  cy.get('[data-testid="modal-alerta-lacuna"]').should('be.visible');
  cy.get('[data-testid="modal-alerta-lacuna"]').within(() => {
    cy.contains('Lacuna detectada').should('exist');
    cy.contains('folhas 3 e 4 faltantes').should('exist');
    cy.contains('Deseja continuar mesmo assim?').should('exist');

    // Botoes
    cy.get('[data-testid="btn-cancelar"]').should('exist');
    cy.get('[data-testid="btn-continuar"]').should('exist');
  });

  // Testar cancelar
  cy.get('[data-testid="btn-cancelar"]').click();
  cy.get('[data-testid="modal-alerta-lacuna"]').should('not.exist');
  cy.get('[data-testid="input-numero-folha"]').should('have.value', '5'); // Volta ao form
});
```

---

## TC-E2E-12 - Interface exibe calculo de paginacao duplex

**ID:** TC-E2E-12
**Cenario:** CN-E2E-12
**Prioridade:** Media
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve exibir sugestao automatica de paginacao', () => {
  // Pre-condicao: 2 folhas completas (4 paginas)
  cy.createTestBook({
    tipo: 'DUPLEX',
    folhas: [
      { frente: true, verso: true },
      { frente: true, verso: true }
    ]
  });
  cy.visit('/livros/:livroId');

  // Abrir formulario
  cy.get('[data-testid="btn-adicionar-pagina"]').click();

  // Validar pre-preenchimento
  cy.get('[data-testid="input-numero-folha"]').should('have.value', '3');
  cy.get('[data-testid="select-lado"]').should('have.value', 'FRENTE');
  cy.get('[data-testid="preview-numero-pagina"]').should('contain', '5');

  // Validar tooltip com calculo
  cy.get('[data-testid="tooltip-calculo"]').trigger('mouseover');
  cy.get('[data-testid="tooltip-content"]').should('contain', '(folha 3 - 1) * 2 + 1 = 5');

  // Validar que pode ajustar manualmente
  cy.get('[data-testid="checkbox-manual"]').check();
  cy.get('[data-testid="input-numero-folha"]').clear().type('10');
  cy.get('[data-testid="preview-numero-pagina"]').should('contain', '19');
});
```

---

## TC-E2E-13 - Prevencao de pagina duplicada via UI

**ID:** TC-E2E-13
**Cenario:** CN-E2E-13
**Prioridade:** Alta
**Tempo Estimado:** 2 minutos

### Test Steps

```javascript
it('deve bloquear insercao de numero duplicado', () => {
  // Pre-condicao: Livro com paginas 1 a 10
  cy.createTestBook({ tipo: 'SIMPLEX', paginas: 10 });
  cy.visit('/livros/:livroId');

  // Tentar inserir pagina 5 duplicada
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="checkbox-manual"]').check();
  cy.get('[data-testid="input-numero-pagina"]').clear().type('5');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/pagina-05-dup.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar mensagem de erro
  cy.get('[data-testid="erro-numero-duplicado"]').should('be.visible');
  cy.get('[data-testid="erro-numero-duplicado"]').should('contain', 'Numero de pagina 5 ja existe');

  // Validar sugestao
  cy.get('[data-testid="sugestao-pagina"]').should('contain', 'Proxima pagina disponivel: 11');

  // Validar destaque do campo
  cy.get('[data-testid="input-numero-pagina"]').should('have.class', 'campo-erro');

  // Validar focus
  cy.focused().should('have.attr', 'data-testid', 'input-numero-pagina');

  // Validar que nao salvou
  cy.get('[data-testid="lista-paginas"]').children().should('have.length', 10);
});
```

---

## TC-E2E-14 - Fluxo completo: Criar livro simplex com 10 paginas

**ID:** TC-E2E-14
**Cenario:** CN-E2E-14
**Prioridade:** Alta
**Tempo Estimado:** 10 minutos

### Test Steps

```javascript
it('deve criar livro simplex e inserir 10 paginas com sucesso', () => {
  const startTime = Date.now();

  // Login
  cy.login('admin@test.com', 'senha123');

  // Criar livro
  cy.visit('/gestao-livros');
  cy.get('[data-testid="btn-novo-livro"]').click();
  cy.get('[data-testid="input-titulo"]').type('Livro Simplex 10 Paginas');
  cy.get('[data-testid="select-tipo"]').select('SIMPLEX');
  cy.get('[data-testid="btn-salvar-livro"]').click();

  // Inserir 10 paginas
  for (let i = 1; i <= 10; i++) {
    cy.get('[data-testid="btn-adicionar-pagina"]').click();
    cy.get('[data-testid="input-upload"]').selectFile(`cypress/fixtures/pagina-${i.toString().padStart(2, '0')}.jpg`);
    cy.get('[data-testid="btn-confirmar"]').click();
    cy.get('[data-testid="toast-success"]').should('contain', 'Pagina inserida');
    cy.wait(500);
  }

  // Validar 10 paginas criadas
  cy.get('[data-testid="lista-paginas"]').children().should('have.length', 10);

  // Executar verificacao de integridade
  cy.get('[data-testid="btn-verificar-integridade"]').click();
  cy.get('[data-testid="status-verificacao"]').should('contain', 'SEM INCONSISTENCIAS');

  // Validar performance
  const endTime = Date.now();
  const duration = (endTime - startTime) / 1000;
  expect(duration).to.be.lessThan(30);

  // Validar banco
  cy.task('queryDatabase', {
    query: 'SELECT COUNT(*) as total FROM paginas WHERE livro_id = ?',
    params: [':livroId']
  }).then(result => {
    expect(result[0].total).to.equal(10);
  });

  cy.task('queryDatabase', {
    query: 'SELECT numero_pagina, numero_folha, lado FROM paginas WHERE livro_id = ? ORDER BY numero_pagina',
    params: [':livroId']
  }).then(result => {
    result.forEach((row, index) => {
      expect(row.numero_pagina).to.equal(index + 1);
      expect(row.numero_folha).to.equal(index + 1);
      expect(row.lado).to.equal('FRENTE');
    });
  });
});
```

---

## TC-E2E-15 - Fluxo completo: Criar livro duplex com 5 folhas completas

**ID:** TC-E2E-15
**Cenario:** CN-E2E-15
**Prioridade:** Alta
**Tempo Estimado:** 12 minutos

### Test Steps

```javascript
it('deve criar livro duplex com 5 folhas completas (10 paginas)', () => {
  cy.login('admin@test.com', 'senha123');

  // Criar livro duplex
  cy.visit('/gestao-livros');
  cy.get('[data-testid="btn-novo-livro"]').click();
  cy.get('[data-testid="input-titulo"]').type('Livro Duplex 5 Folhas');
  cy.get('[data-testid="select-tipo"]').select('DUPLEX');
  cy.get('[data-testid="btn-salvar-livro"]').click();

  // Inserir 5 folhas (10 paginas)
  for (let folha = 1; folha <= 5; folha++) {
    // Frente
    cy.get('[data-testid="btn-adicionar-pagina"]').click();
    cy.get('[data-testid="select-lado"]').select('FRENTE');
    cy.get('[data-testid="input-upload"]').selectFile(`cypress/fixtures/folha-${folha}-frente.jpg`);
    cy.get('[data-testid="btn-confirmar"]').click();
    cy.wait(500);

    // Verso
    cy.get('[data-testid="btn-adicionar-pagina"]').click();
    cy.get('[data-testid="select-lado"]').select('VERSO');
    cy.get('[data-testid="input-upload"]').selectFile(`cypress/fixtures/folha-${folha}-verso.jpg`);
    cy.get('[data-testid="btn-confirmar"]').click();
    cy.wait(500);
  }

  // Validar paginacao no frontend
  cy.visit('/livros/:livroId/paginacao');

  // Validar agrupamento
  for (let folha = 1; folha <= 5; folha++) {
    const paginaFrente = (folha - 1) * 2 + 1;
    const paginaVerso = folha * 2;

    cy.get(`[data-testid="grupo-folha-${folha}"]`).within(() => {
      cy.contains(`Pagina ${paginaFrente}`).should('exist');
      cy.contains(`Pagina ${paginaVerso}`).should('exist');
    });
  }

  // Verificar integridade
  cy.get('[data-testid="btn-verificar-integridade"]').click();
  cy.get('[data-testid="status-verificacao"]').should('contain', 'SEM INCONSISTENCIAS');

  // Validar banco
  cy.task('queryDatabase', {
    query: `
      SELECT numero_pagina, numero_folha, lado
      FROM paginas
      WHERE livro_id = ?
      ORDER BY numero_pagina
    `,
    params: [':livroId']
  }).then(result => {
    expect(result.length).to.equal(10);

    // Validar numeracao
    expect(result[0].numero_pagina).to.equal(1);
    expect(result[0].numero_folha).to.equal(1);
    expect(result[0].lado).to.equal('FRENTE');

    expect(result[1].numero_pagina).to.equal(2);
    expect(result[1].numero_folha).to.equal(1);
    expect(result[1].lado).to.equal('VERSO');

    expect(result[8].numero_pagina).to.equal(9);
    expect(result[8].numero_folha).to.equal(5);
    expect(result[8].lado).to.equal('FRENTE');

    expect(result[9].numero_pagina).to.equal(10);
    expect(result[9].numero_folha).to.equal(5);
    expect(result[9].lado).to.equal('VERSO');
  });
});
```

---

## TC-E2E-16 - Fluxo completo: Detectar e corrigir lacuna

**ID:** TC-E2E-16
**Cenario:** CN-E2E-16
**Prioridade:** Critica
**Tempo Estimado:** 8 minutos

### Test Steps

```javascript
it('deve detectar lacuna e permitir correcao', () => {
  // Pre-condicao: Livro com paginas 1, 2, 3, 5, 6
  cy.createTestBook({
    tipo: 'SIMPLEX',
    paginas: [1, 2, 3, 5, 6]
  });
  cy.visit('/livros/:livroId');

  // Validar alerta automatico
  cy.get('[data-testid="badge-alerta"]').should('be.visible');
  cy.get('[data-testid="badge-alerta"]').should('contain', '1');

  // Executar verificacao
  cy.get('[data-testid="btn-verificar-integridade"]').click();

  // Validar lacuna detectada
  cy.get('[data-testid="relatorio-integridade"]').within(() => {
    cy.contains('Pagina 4: FALTANTE').should('exist');
  });

  // Corrigir lacuna
  cy.get('[data-testid="btn-inserir-pagina-4"]').click();
  cy.get('[data-testid="modal-inserir"]').should('be.visible');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/pagina-04.jpg');
  cy.get('[data-testid="btn-confirmar-insercao"]').click();

  // Validar insercao
  cy.get('[data-testid="toast-success"]').should('contain', 'Pagina 4 inserida');
  cy.get('[data-testid="pagina-4"]').should('exist');

  // Executar nova verificacao
  cy.get('[data-testid="btn-verificar-integridade"]').click();
  cy.get('[data-testid="status-verificacao"]').should('contain', 'SEM INCONSISTENCIAS');

  // Validar alerta removido
  cy.get('[data-testid="badge-alerta"]').should('not.exist');

  // Validar auditoria
  cy.task('queryDatabase', {
    query: `
      SELECT * FROM auditoria
      WHERE entidade_tipo = 'pagina'
        AND acao = 'CORRECAO_LACUNA'
        AND livro_id = ?
    `,
    params: [':livroId']
  }).then(result => {
    expect(result.length).to.be.greaterThan(0);
    expect(result[0].detalhes).to.contain('Pagina 4 inserida para corrigir lacuna');
  });
});
```

---

## TC-E2E-17 - Fluxo completo: Marcar verso em branco e continuar

**ID:** TC-E2E-17
**Cenario:** CN-E2E-17
**Prioridade:** Alta
**Tempo Estimado:** 6 minutos

### Test Steps

```javascript
it('deve marcar verso em branco e continuar insercao', () => {
  // Pre-condicao: Folha 1 completa, Folha 2 apenas frente
  cy.createTestBook({
    tipo: 'DUPLEX',
    folhas: [
      { frente: true, verso: true },
      { frente: true, verso: false }
    ]
  });
  cy.visit('/livros/:livroId');

  // Marcar verso da folha 2 como em branco
  cy.get('[data-testid="folha-2"]').within(() => {
    cy.get('[data-testid="btn-marcar-branco"]').click();
  });
  cy.get('[data-testid="modal-confirmar"]').within(() => {
    cy.get('[data-testid="btn-confirmar"]').click();
  });

  // Validar marcacao
  cy.get('[data-testid="pagina-4"]').within(() => {
    cy.get('[data-testid="icone-pagina-branca"]').should('exist');
    cy.contains('EM BRANCO').should('exist');
  });
  cy.get('[data-testid="estado-folha-2"]').should('contain', 'VERSO_EM_BRANCO');

  // Inserir folha 3 frente
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="select-lado"]').should('have.value', 'FRENTE');
  cy.get('[data-testid="preview-numero-pagina"]').should('contain', '5');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/folha-3-frente.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Inserir folha 3 verso
  cy.get('[data-testid="btn-adicionar-pagina"]').click();
  cy.get('[data-testid="select-lado"]').should('have.value', 'VERSO');
  cy.get('[data-testid="input-upload"]').selectFile('cypress/fixtures/folha-3-verso.jpg');
  cy.get('[data-testid="btn-confirmar"]').click();

  // Validar resultado final
  cy.get('[data-testid="lista-paginas"]').children().should('have.length', 5);
  cy.get('[data-testid="estado-folha-3"]').should('contain', 'COMPLETA');

  // Verificar integridade
  cy.get('[data-testid="btn-verificar-integridade"]').click();
  cy.get('[data-testid="status-verificacao"]').should('contain', 'SEM INCONSISTENCIAS');

  // Validar que verso em branco e aceito como valido
  cy.get('[data-testid="relatorio-integridade"]').should('contain', 'Verso em branco detectado: permitido');

  // Validar banco
  cy.task('queryDatabase', {
    query: 'SELECT verso_em_branco FROM paginas WHERE numero_pagina = 4 AND livro_id = ?',
    params: [':livroId']
  }).then(result => {
    expect(result[0].verso_em_branco).to.equal(true);
  });
});
```

---

## Configuracao de Test Helpers

### cypress/support/commands.js

```javascript
// Helper: Login
Cypress.Commands.add('login', (email, password) => {
  cy.request('POST', '/api/auth/login', { email, password })
    .then(response => {
      window.localStorage.setItem('token', response.body.token);
    });
});

// Helper: Criar livro de teste
Cypress.Commands.add('createTestBook', (config) => {
  cy.request({
    method: 'POST',
    url: '/api/test/seed-book',
    body: config
  }).then(response => {
    Cypress.env('livroId', response.body.livro_id);
  });
});

// Helper: Cleanup
Cypress.Commands.add('cleanupTestData', (table, filter) => {
  cy.request('DELETE', `/api/test/cleanup/${table}`, filter);
});
```

### cypress.config.js

```javascript
module.exports = {
  e2e: {
    baseUrl: 'http://localhost:3000',
    env: {
      apiUrl: 'http://localhost:3001'
    },
    setupNodeEvents(on, config) {
      // Task para queries diretas no banco
      on('task', {
        queryDatabase({ query, params }) {
          return db.query(query, params);
        }
      });
    }
  }
};
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
