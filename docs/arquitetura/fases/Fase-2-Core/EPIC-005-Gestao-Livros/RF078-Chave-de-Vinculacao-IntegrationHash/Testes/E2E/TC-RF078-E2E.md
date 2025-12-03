# Casos de Teste E2E - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**CN Relacionado:** CN-RF078-E2E
**MT Relacionado:** MT-RF078-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Fluxos Completos | 5 | TC-E2E-01 a TC-E2E-05 |
| Sincronizacao | 3 | TC-E2E-06 a TC-E2E-08 |
| Validacoes | 2 | TC-E2E-09 a TC-E2E-10 |
| **TOTAL** | **10** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 10 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Fluxos Completos

### TC-E2E-01 - Criar livro com hash gerado e visualizar

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01, MT-E2E-TIPO-01, MT-E2E-SERIE-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste (Cypress)

```typescript
describe('RF078 - Integration Hash E2E', () => {
  beforeEach(() => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('deve criar livro com hash gerado automaticamente', () => {
    // Passo 1: Navegar para novo livro
    cy.visit('/livros');
    cy.contains('button', 'Novo Livro').click();

    // Passo 2: Preencher formulario
    cy.get('[name="numero"]').type('001');
    cy.get('[name="tipo_livro_id"]').select('Livro A');
    cy.get('[name="serie_id"]').select('SEDE');

    // Passo 3: Gerar hash
    cy.contains('button', 'Gerar Hash').click();

    // Passo 4: Verificar hash gerado
    cy.get('[name="integration_hash"]').should(($input) => {
      const value = $input.val();
      expect(value).to.match(/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i);
    });

    // Capturar hash para verificacao posterior
    cy.get('[name="integration_hash"]').invoke('val').as('generatedHash');

    // Passo 5: Salvar
    cy.contains('button', 'Salvar').click();

    // Passo 6: Verificar sucesso
    cy.contains('Livro criado com sucesso').should('be.visible');

    // Passo 7: Verificar detalhes
    cy.url().should('include', '/livros/');

    cy.get('@generatedHash').then((hash) => {
      cy.contains(hash).should('be.visible');
    });

    // Passo 8: Verificar banco de dados
    cy.task('dbQuery', {
      query: 'SELECT integration_hash FROM livros WHERE numero = $1',
      params: ['001'],
    }).then((result) => {
      expect(result.rows[0].integration_hash).to.match(/^[0-9a-f-]{36}$/);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Hash UUID v4 gerado
- [ ] Livro criado no banco
- [ ] Hash salvo corretamente
- [ ] UI exibe hash nos detalhes

---

### TC-E2E-02 - Criar livro SEM hash (campo opcional)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve criar livro sem integration_hash', () => {
  cy.visit('/livros/novo');

  // Preencher apenas campos obrigatorios
  cy.get('[name="numero"]').type('002');
  cy.get('[name="tipo_livro_id"]').select('Livro B');
  cy.get('[name="serie_id"]').select('SEDE');

  // Deixar hash vazio
  cy.get('[name="integration_hash"]').should('have.value', '');

  cy.contains('button', 'Salvar').click();

  // Verificar sucesso
  cy.contains('Livro criado com sucesso').should('be.visible');

  // Verificar banco
  cy.task('dbQuery', {
    query: 'SELECT integration_hash FROM livros WHERE numero = $1',
    params: ['002'],
  }).then((result) => {
    expect(result.rows[0].integration_hash).to.be.null;
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado sem hash
- [ ] Campo NULL no banco
- [ ] Nenhum erro de validacao

---

### TC-E2E-03 - Buscar livro por integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-LIVRO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve buscar livro por integration_hash', () => {
  const hashBusca = 'a1b2c3d4-e5f6-4789-a012-345678901234';

  cy.visit('/livros');

  // Campo de busca
  cy.get('[placeholder*="Buscar por hash"]').type(hashBusca);

  // Aguardar debounce
  cy.wait(600);

  // Verificar resultado
  cy.get('[data-testid="livros-table"]')
    .find('tbody tr')
    .should('have.length', 1);

  cy.contains('001').should('be.visible'); // Numero do livro
  cy.contains('a1b2c3d4...').should('be.visible'); // Hash truncado
});
```

#### Criterios de Aprovacao
- [ ] Busca retorna 1 resultado
- [ ] Livro correto exibido
- [ ] Tempo de busca < 2s

---

### TC-E2E-04 - Adicionar hash a livro existente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-LIVRO-SEM-HASH |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve adicionar hash a livro existente', () => {
  cy.visit('/livros');

  // Selecionar livro sem hash
  cy.contains('tr', 'N/A').within(() => {
    cy.contains('Editar').click();
  });

  // Gerar hash
  cy.contains('button', 'Gerar Hash').click();

  // Verificar hash gerado
  cy.get('[name="integration_hash"]')
    .should('not.have.value', '')
    .invoke('val')
    .as('newHash');

  // Salvar
  cy.contains('button', 'Salvar').click();

  // Verificar atualizacao
  cy.contains('Livro atualizado com sucesso').should('be.visible');

  // Verificar banco
  cy.get('@newHash').then((hash) => {
    cy.task('dbQuery', {
      query: 'SELECT integration_hash FROM livros WHERE integration_hash = $1',
      params: [hash],
    }).then((result) => {
      expect(result.rows).to.have.length(1);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Hash adicionado com sucesso
- [ ] Banco atualizado
- [ ] UI reflete mudanca

---

### TC-E2E-05 - Copiar hash para clipboard

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-LIVRO-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve copiar hash para clipboard', () => {
  const hashEsperado = 'a1b2c3d4-e5f6-4789-a012-345678901234';

  cy.visit('/livros/uuid-livro-01');

  // Clicar em botao copiar
  cy.get('[data-testid="copy-hash-button"]').click();

  // Verificar toast
  cy.contains('Hash copiado').should('be.visible');

  // Verificar clipboard (Cypress nao suporta nativamente, usar plugin ou workaround)
  cy.window().then((win) => {
    win.navigator.clipboard.readText().then((text) => {
      expect(text).to.equal(hashEsperado);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Hash copiado
- [ ] Toast exibido
- [ ] Clipboard contem hash correto

---

## Testes de Sincronizacao

### TC-E2E-06 - Webhook disparado com integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-LIVRO-01, MT-E2E-WEBHOOK-MOCK |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve enviar webhook com integration_hash ao criar ato', () => {
  const webhookUrl = Cypress.env('WEBHOOK_URL');

  // Interceptar webhook
  cy.intercept('POST', webhookUrl).as('webhook');

  cy.visit('/livros/uuid-livro-01/atos/novo');

  // Preencher ato
  cy.get('[name="numero"]').type('001');
  cy.get('[name="tipo"]').select('Nascimento');
  cy.contains('button', 'Salvar').click();

  // Aguardar webhook
  cy.wait('@webhook').then((interception) => {
    expect(interception.request.body).to.have.property('event', 'ato.created');
    expect(interception.request.body.livro).to.have.property('integration_hash');
    expect(interception.request.body.livro.integration_hash).to.equal('a1b2c3d4-e5f6-4789-a012-345678901234');
  });
});
```

#### Criterios de Aprovacao
- [ ] Webhook disparado
- [ ] Payload contem integration_hash
- [ ] Hash correto

---

### TC-E2E-07 - Sincronizar livro via hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve sincronizar livro via integration_hash', () => {
  const hashSync = 'a1b2c3d4-e5f6-4789-a012-345678901234';

  // Enviar requisicao de sincronismo
  cy.request({
    method: 'POST',
    url: '/api/sync/livros',
    headers: {
      Authorization: `Bearer ${Cypress.env('INTEGRATION_TOKEN')}`,
    },
    body: {
      integration_hash: hashSync,
      updates: {
        status: 'ENCERRADO',
      },
    },
  }).then((response) => {
    expect(response.status).to.eq(200);
    expect(response.body).to.have.property('success', true);
  });

  // Verificar UI
  cy.visit('/livros/uuid-livro-01');
  cy.contains('ENCERRADO').should('be.visible');

  // Verificar banco
  cy.task('dbQuery', {
    query: 'SELECT status FROM livros WHERE integration_hash = $1',
    params: [hashSync],
  }).then((result) => {
    expect(result.rows[0].status).to.equal('ENCERRADO');
  });
});
```

#### Criterios de Aprovacao
- [ ] Sincronismo bem-sucedido
- [ ] UI atualizada
- [ ] Banco reflete mudanca

---

## Testes de Validacao

### TC-E2E-09 - Rejeitar hash duplicado no tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-LIVRO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve rejeitar hash duplicado no mesmo tenant', () => {
  const hashDuplicado = 'a1b2c3d4-e5f6-4789-a012-345678901234'; // Ja existe

  cy.visit('/livros/novo');

  cy.get('[name="numero"]').type('999');
  cy.get('[name="tipo_livro_id"]').select('Livro A');
  cy.get('[name="serie_id"]').select('SEDE');
  cy.get('[name="integration_hash"]').type(hashDuplicado);

  cy.contains('button', 'Salvar').click();

  // Verificar erro
  cy.contains('Hash ja utilizado').should('be.visible');

  // Verificar campo destacado
  cy.get('[name="integration_hash"]').should('have.class', 'border-red-500');

  // Verificar que livro NAO foi criado
  cy.task('dbQuery', {
    query: 'SELECT COUNT(*) as count FROM livros WHERE numero = $1',
    params: ['999'],
  }).then((result) => {
    expect(result.rows[0].count).to.equal('0');
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro exibido
- [ ] Livro NAO criado
- [ ] Validacao funcionando

---

### TC-E2E-10 - Permitir mesmo hash em tenants diferentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-10 |
| **Massa** | MT-E2E-USER-01 (Tenant A), MT-E2E-USER-02 (Tenant B) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
it('deve permitir mesmo hash em tenants diferentes', () => {
  const hashCompartilhado = 'd4e5f6a7-b8c9-4012-d345-678901234567';

  // Tenant A - Criar livro com hash
  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/livros/novo');
  cy.get('[name="numero"]').type('100');
  cy.get('[name="tipo_livro_id"]').select('Livro A');
  cy.get('[name="serie_id"]').select('SEDE');
  cy.get('[name="integration_hash"]').type(hashCompartilhado);
  cy.contains('button', 'Salvar').click();
  cy.contains('Livro criado com sucesso').should('be.visible');
  cy.logout();

  // Tenant B - Criar livro com MESMO hash
  cy.login('admin@cartorio-b.com.br', 'Admin@123');
  cy.visit('/livros/novo');
  cy.get('[name="numero"]').type('100');
  cy.get('[name="tipo_livro_id"]').select('Livro B');
  cy.get('[name="serie_id"]').select('FILIAL');
  cy.get('[name="integration_hash"]').type(hashCompartilhado);
  cy.contains('button', 'Salvar').click();
  cy.contains('Livro criado com sucesso').should('be.visible');

  // Verificar banco - 2 registros com mesmo hash, tenants diferentes
  cy.task('dbQuery', {
    query: 'SELECT COUNT(*) as count FROM livros WHERE integration_hash = $1',
    params: [hashCompartilhado],
  }).then((result) => {
    expect(result.rows[0].count).to.equal('2');
  });

  // Verificar isolamento - Tenant A nao ve livro de B
  cy.logout();
  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/livros');
  cy.get('[placeholder*="Buscar por hash"]').type(hashCompartilhado);
  cy.wait(600);
  cy.get('[data-testid="livros-table"] tbody tr').should('have.length', 1);
});
```

#### Criterios de Aprovacao
- [ ] Ambos livros criados
- [ ] Mesmo hash em tenants diferentes
- [ ] Isolamento mantido
- [ ] Unicidade por tenant validada

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-01, MT-E2E-TIPO-01 | UC01, UC02 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-USER-01 | UC01 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-LIVRO-01 | UC02 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-LIVRO-SEM-HASH | UC01 |
| TC-E2E-06 | CN-E2E-06 | MT-E2E-LIVRO-01, MT-E2E-WEBHOOK | UC04 |
| TC-E2E-07 | CN-E2E-07 | MT-E2E-LIVRO-01 | UC04 |
| TC-E2E-09 | CN-E2E-09 | MT-E2E-LIVRO-01 | UC01 |
| TC-E2E-10 | CN-E2E-10 | MT-E2E-USER-01, MT-E2E-USER-02 | UC03 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |

**Resumo:**
- Total: 10
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
