# Casos de Teste E2E - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**CN Relacionado:** CN-RF061-E2E
**MT Relacionado:** MT-RF061-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 4 | TC-E2E-01 a TC-E2E-04 |
| Validacoes | 3 | TC-E2E-05 a TC-E2E-07 |
| Integracao | 3 | TC-E2E-08 a TC-E2E-10 |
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
**Ambiente:** Staging/Test (banco real)

---

## Happy Path

### TC-E2E-01 - Fluxo completo de criacao de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-ADMIN, MT-E2E-TIPO-01 |
| **Prioridade** | Critica |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF061 - Abertura de Livro E2E', () => {
  it('TC-E2E-01: Fluxo completo de criacao', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Navegar para Livros
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Step 1: Selecionar tipo
    cy.get('[data-testid="tipo-livro-a"]').click();
    cy.get('[data-testid="btn-proximo"]').click();

    // Step 2: Selecionar serie
    cy.get('[data-testid="serie-sede"]').click();
    cy.get('[data-testid="btn-proximo"]').click();

    // Step 3: Configuracoes (numero auto)
    cy.get('[data-testid="input-numero"]').should('have.value', '26');
    cy.get('[data-testid="btn-criar-livro"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro 26 criado com sucesso');

    // Verificar redirect
    cy.url().should('include', '/livros/');

    // Verificar na listagem
    cy.visit('/livros');
    cy.get('[data-testid="livros-table"]')
      .should('contain', 'Livro 26');
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado com sucesso
- [ ] Numero sequencial correto
- [ ] Aparece na listagem
- [ ] Tempo < 20s

---

### TC-E2E-02 - Abrir segundo livro sequencial

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-LIVRO-025 (encerrado) |
| **Prioridade** | Critica |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Pre-condicoes
- Livro 025 existe e esta ENCERRADO

#### Codigo Cypress

```typescript
describe('RF061 - Sequencia de Livros', () => {
  it('TC-E2E-02: Abrir livro sequencial', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Verificar livro anterior encerrado
    cy.task('db:query', {
      query: 'SELECT status FROM livros WHERE numero = 25 AND serie_id = $1',
      values: ['uuid-serie-sede']
    }).then((result) => {
      expect(result.rows[0].status).to.equal('ENCERRADO');
    });

    // Abrir novo livro
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Wizard completo
    // ... preencher steps

    // Verificar numero = 026
    cy.get('[data-testid="input-numero"]').should('have.value', '26');

    // Criar
    cy.get('[data-testid="btn-criar-livro"]').click();

    // Verificar no banco
    cy.task('db:query', {
      query: 'SELECT numero, status FROM livros WHERE numero = 26'
    }).then((result) => {
      expect(result.rows[0].numero).to.equal(26);
      expect(result.rows[0].status).to.equal('ABERTO');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Numero sugerido = 026
- [ ] Livro criado com status ABERTO
- [ ] Verificacao no banco bem-sucedida

---

## Validacoes

### TC-E2E-05 - Bloquear abertura com livro anterior aberto

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-LIVRO-025 (ABERTO) |
| **Prioridade** | Critica |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Pre-condicoes
- Livro 025 com status=ABERTO

#### Codigo Cypress

```typescript
describe('RF061 - Validacoes', () => {
  it('TC-E2E-05: Bloquear abertura com anterior aberto', () => {
    // Garantir que livro 025 esta ABERTO
    cy.task('db:exec', {
      query: 'UPDATE livros SET status = $1 WHERE numero = 25',
      values: ['ABERTO']
    });

    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Preencher wizard
    // ... steps

    // Tentar criar
    cy.get('[data-testid="btn-criar-livro"]').click();

    // Verificar erro
    cy.get('[data-testid="modal-error"]')
      .should('be.visible')
      .and('contain', 'Feche o livro anterior (025)');

    // Verificar link para livro 025
    cy.get('[data-testid="link-ver-livro-025"]').should('exist');

    // Verificar que livro NAO foi criado
    cy.task('db:query', {
      query: 'SELECT COUNT(*) FROM livros WHERE numero = 26'
    }).then((result) => {
      expect(Number(result.rows[0].count)).to.equal(0);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro exibido corretamente
- [ ] Modal especial visivel
- [ ] Livro NAO criado
- [ ] Link para livro anterior funcional

---

### TC-E2E-06 - Rejeitar numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-LIVRO-025 |
| **Prioridade** | Critica |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF061 - Validacoes', () => {
  it('TC-E2E-06: Rejeitar numero duplicado', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Preencher wizard
    // ... steps

    // Alterar numero para 25 (existente)
    cy.get('[data-testid="input-numero"]').clear().type('25');

    // Tentar criar
    cy.get('[data-testid="btn-criar-livro"]').click();

    // Verificar erro
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'Numero ja utilizado');

    // Campo destacado em vermelho
    cy.get('[data-testid="input-numero"]')
      .should('have.attr', 'aria-invalid', 'true');
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro exibido
- [ ] Campo destacado
- [ ] Livro NAO criado

---

## Integracao

### TC-E2E-08 - Integracao com RF060 (Tipo)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-TIPO-NOVO |
| **Prioridade** | Critica |
| **Tempo Maximo** | 25s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF061 - Integracao RF060', () => {
  it('TC-E2E-08: Criar tipo e usar no livro', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 1. Criar tipo no RF060
    cy.visit('/tipos-livro');
    cy.get('[data-testid="btn-novo-tipo"]').click();
    cy.get('[data-testid="input-nome"]').type('Livro Z - Teste E2E');
    cy.get('[data-testid="input-codigo"]').type('Z');
    cy.get('[data-testid="input-limite-folhas"]').type('300');
    cy.get('[data-testid="btn-salvar"]').click();

    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Tipo criado');

    // 2. Abrir livro com esse tipo
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Selecionar "Livro Z"
    cy.contains('Livro Z - Teste E2E').click();
    // ... resto do wizard

    cy.get('[data-testid="btn-criar-livro"]').click();

    // 3. Verificar que limite foi aplicado
    cy.wait(2000);
    cy.task('db:query', {
      query: 'SELECT limite_folhas FROM livros ORDER BY created_at DESC LIMIT 1'
    }).then((result) => {
      expect(result.rows[0].limite_folhas).to.equal(300);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Tipo criado no RF060
- [ ] Livro criado com tipo
- [ ] Limite herdado do tipo

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-ADMIN | UC02 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-LIVRO-025 | UC02 |
| TC-E2E-05 | CN-E2E-05 | MT-E2E-LIVRO-025 | UC02 |
| TC-E2E-06 | CN-E2E-06 | MT-E2E-LIVRO-025 | UC02 |
| TC-E2E-08 | CN-E2E-08 | MT-E2E-TIPO-NOVO | UC02, RF060 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
