# Casos de Teste E2E - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**CN Relacionado:** CN-RF062-E2E
**MT Relacionado:** MT-RF062-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Validacoes | 4 | TC-E2E-06 a TC-E2E-09 |
| Integracao | 3 | TC-E2E-10 a TC-E2E-12 |
| **TOTAL** | **12** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 12 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright
**Ambiente:** Staging/Test (banco real, servico PDF real)

---

## Happy Path

### TC-E2E-01 - Gerar termo automaticamente ao abrir livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-ADMIN, MT-E2E-MODELO-PADRAO |
| **Prioridade** | Critica |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Termo de Abertura E2E', () => {
  it('TC-E2E-01: Gerar termo automaticamente ao abrir livro', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Abrir novo livro (RF061)
    cy.visit('/livros');
    cy.get('[data-testid="btn-abrir-livro"]').click();

    // Wizard
    cy.get('[data-testid="tipo-livro-a"]').click();
    cy.get('[data-testid="btn-proximo"]').click();
    cy.get('[data-testid="serie-sede"]').click();
    cy.get('[data-testid="btn-proximo"]').click();
    cy.get('[data-testid="btn-criar-livro"]').click();

    // Aguardar criacao
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro criado com sucesso');

    // Capturar ID do livro (da URL ou elemento)
    cy.url().then((url) => {
      const livroId = url.split('/').pop();

      // Aguardar geracao do termo (polling ate 30s)
      cy.waitForTermoGerado(livroId, 30000);

      // Verificar termo na aba Termos
      cy.get('[data-testid="tab-termos"]').click();
      cy.get('[data-testid="termo-abertura"]').should('exist');
      cy.get('[data-testid="termo-status"]')
        .should('contain', 'PENDENTE_ASSINATURA');

      // Verificar no banco
      cy.task('db:query', {
        query: 'SELECT * FROM termos_abertura WHERE livro_id = $1',
        values: [livroId]
      }).then((result) => {
        expect(result.rows).to.have.length(1);
        expect(result.rows[0].status).to.equal('PENDENTE_ASSINATURA');
        expect(result.rows[0].pdf_url).to.not.be.null;
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado
- [ ] Termo gerado automaticamente (< 30s)
- [ ] Status = PENDENTE_ASSINATURA
- [ ] PDF gerado e acessivel
- [ ] Termo vinculado ao livro

---

### TC-E2E-02 - Configurar modelo de termo personalizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-USER-ADMIN, MT-E2E-COMPETENCIA-01 |
| **Prioridade** | Alta |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Configuracao de Modelo', () => {
  it('TC-E2E-02: Configurar modelo personalizado', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Acessar configuracoes
    cy.visit('/configuracoes/modelos/termo-abertura');

    // Selecionar competencia
    cy.get('[data-testid="select-competencia"]')
      .select('Sao Paulo/SP');

    // Aguardar carregamento do editor
    cy.get('[data-testid="editor-template"]').should('be.visible');

    // Editar template
    cy.get('[data-testid="editor-template"]')
      .clear()
      .type(`TERMO DE ABERTURA PERSONALIZADO

Aos {{DATA_ABERTURA}}, abro o {{TIPO_LIVRO}} numero {{NUMERO_LIVRO}}.

{{RESPONSAVEL}}
{{CARGO}}`);

    // Preview
    cy.get('[data-testid="btn-preview"]').click();
    cy.get('[data-testid="preview-modal"]')
      .should('contain', 'TERMO DE ABERTURA PERSONALIZADO')
      .and('contain', 'Livro A - Nascimentos'); // Dados de exemplo

    cy.get('[data-testid="btn-fechar-preview"]').click();

    // Salvar
    cy.get('[data-testid="btn-salvar"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Modelo salvo com sucesso');

    // Verificar no banco
    cy.task('db:query', {
      query: 'SELECT * FROM modelos_termo WHERE competencia_id = $1',
      values: ['uuid-competencia-sp']
    }).then((result) => {
      expect(result.rows[0].template).to.contain('PERSONALIZADO');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Template editado
- [ ] Preview funcional
- [ ] Modelo salvo
- [ ] Disponivel para novos livros

---

### TC-E2E-03 - Visualizar termo gerado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-LIVRO-COM-TERMO |
| **Prioridade** | Alta |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Visualizacao de Termo', () => {
  it('TC-E2E-03: Visualizar termo gerado', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Acessar livro com termo
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200');

    // Ir para aba Termos
    cy.get('[data-testid="tab-termos"]').click();

    // Clicar no Termo de Abertura
    cy.get('[data-testid="termo-abertura"]').click();

    // Verificar visualizador PDF
    cy.get('[data-testid="pdf-viewer"]').should('be.visible');

    // Testar controles
    cy.get('[data-testid="btn-zoom-in"]').click();
    cy.get('[data-testid="btn-zoom-out"]').click();

    // Verificar informacoes de assinatura
    cy.get('[data-testid="assinatura-status"]')
      .should('contain', 'Pendente');

    // Testar download
    cy.get('[data-testid="btn-download"]').click();
    cy.verifyDownload('termo-abertura-livro-26.pdf');

    // Verificar dados no PDF (OCR ou texto extraido)
    cy.get('[data-testid="pdf-viewer"]')
      .should('contain.text', 'Livro A - Nascimentos')
      .and('contain.text', 'numero 26');
  });
});
```

#### Criterios de Aprovacao
- [ ] PDF exibido corretamente
- [ ] Controles funcionais
- [ ] Download funciona
- [ ] Dados corretos no termo

---

### TC-E2E-04 - Assinar termo digitalmente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-TERMO-PENDENTE, MT-E2E-CERTIFICADO-MOCK |
| **Prioridade** | Critica |
| **Tempo Maximo** | 60s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Assinatura Digital', () => {
  it('TC-E2E-04: Assinar termo digitalmente', () => {
    cy.login('responsavel@cartorio-a.com.br', 'Resp@123');

    // Configurar mock de certificado
    cy.mockCertificadoDigital({
      tipo: 'A3',
      nome: 'Joao da Silva',
      cpf: '12345678900',
      validade: '2026-12-31',
      valido: true
    });

    // Acessar termo pendente
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200/termos/abertura');

    // Clicar em Assinar
    cy.get('[data-testid="btn-assinar-termo"]').click();

    // Selecionar certificado
    cy.get('[data-testid="modal-assinatura"]').should('be.visible');
    cy.get('[data-testid="select-certificado"]')
      .select('Joao da Silva - CPF: 123.456.789-00');

    // Informar PIN
    cy.get('[data-testid="input-pin"]').type('1234');

    // Confirmar
    cy.get('[data-testid="btn-confirmar-assinatura"]').click();

    // Aguardar processamento
    cy.get('[data-testid="loading-assinatura"]', { timeout: 30000 })
      .should('not.exist');

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Termo assinado com sucesso');

    // Verificar status atualizado
    cy.get('[data-testid="assinatura-status"]')
      .should('contain', 'ASSINADO');

    // Verificar informacoes da assinatura
    cy.get('[data-testid="assinatura-info"]')
      .should('contain', 'Joao da Silva')
      .and('contain', new Date().toLocaleDateString());

    // Verificar no banco
    cy.task('db:query', {
      query: 'SELECT * FROM assinaturas_termo WHERE termo_id = $1',
      values: ['uuid-termo']
    }).then((result) => {
      expect(result.rows[0].status).to.equal('ASSINADO');
      expect(result.rows[0].assinante_nome).to.equal('Joao da Silva');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Assinatura aplicada
- [ ] Status = ASSINADO
- [ ] Informacoes visiveis
- [ ] Log registrado

---

### TC-E2E-05 - Reimprimir termo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-TERMO-ASSINADO |
| **Prioridade** | Media |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Reimpressao', () => {
  it('TC-E2E-05: Reimprimir termo assinado', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Acessar termo assinado
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200/termos/abertura');

    // Clicar em Imprimir
    cy.get('[data-testid="btn-imprimir"]').click();

    // Selecionar opcoes
    cy.get('[data-testid="modal-impressao"]').should('be.visible');
    cy.get('[data-testid="check-qrcode"]').check();
    cy.get('[data-testid="check-segunda-via"]').check();

    // Confirmar (mock de impressao)
    cy.window().then((win) => {
      cy.stub(win, 'print').as('windowPrint');
    });

    cy.get('[data-testid="btn-confirmar-impressao"]').click();

    // Verificar que print foi chamado
    cy.get('@windowPrint').should('have.been.called');

    // Verificar log
    cy.task('db:query', {
      query: 'SELECT * FROM logs_impressao WHERE termo_id = $1 ORDER BY created_at DESC LIMIT 1',
      values: ['uuid-termo']
    }).then((result) => {
      expect(result.rows[0].opcoes).to.deep.include({
        qrcode: true,
        segunda_via: true
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Impressao disparada
- [ ] Opcoes aplicadas
- [ ] Log registrado
- [ ] Termo nao alterado

---

## Validacoes

### TC-E2E-06 - Termo com modelo personalizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-MODELO-CUSTOM |
| **Prioridade** | Alta |
| **Tempo Maximo** | 40s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Modelo Personalizado', () => {
  it('TC-E2E-06: Gerar termo com modelo personalizado', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 1. Configurar modelo personalizado
    cy.visit('/configuracoes/modelos/termo-abertura');
    cy.get('[data-testid="select-competencia"]').select('Sao Paulo/SP');

    const modeloCustom = `MODELO PERSONALIZADO E2E
Livro: {{TIPO_LIVRO}} - Numero: {{NUMERO_LIVRO}}
Responsavel: {{RESPONSAVEL}}`;

    cy.get('[data-testid="editor-template"]')
      .clear()
      .type(modeloCustom);
    cy.get('[data-testid="btn-salvar"]').click();

    // 2. Abrir livro
    cy.abrirLivro('livro-a', 'sede');

    // 3. Aguardar termo
    cy.url().then((url) => {
      const livroId = url.split('/').pop();
      cy.waitForTermoGerado(livroId, 30000);

      // 4. Verificar PDF gerado
      cy.visit(`/livros/${livroId}/termos/abertura`);

      // Verificar conteudo do PDF
      cy.task('pdf:extract', {
        url: `${Cypress.config('baseUrl')}/api/termos/${livroId}/abertura/pdf`
      }).then((pdfText) => {
        expect(pdfText).to.contain('MODELO PERSONALIZADO E2E');
        expect(pdfText).to.contain('Livro A - Nascimentos');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Modelo personalizado salvo
- [ ] Termo gerado com modelo
- [ ] Variaveis substituidas
- [ ] Formatacao preservada

---

### TC-E2E-07 - Bloquear assinatura com certificado invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-CERTIFICADO-EXPIRADO |
| **Prioridade** | Critica |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Validacoes Assinatura', () => {
  it('TC-E2E-07: Bloquear assinatura com certificado invalido', () => {
    cy.login('responsavel@cartorio-a.com.br', 'Resp@123');

    // Mock certificado expirado
    cy.mockCertificadoDigital({
      tipo: 'A3',
      nome: 'Joao da Silva',
      validade: '2020-01-01', // Expirado
      valido: false
    });

    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200/termos/abertura');

    // Tentar assinar
    cy.get('[data-testid="btn-assinar-termo"]').click();
    cy.get('[data-testid="select-certificado"]')
      .select('Joao da Silva - EXPIRADO');
    cy.get('[data-testid="input-pin"]').type('1234');
    cy.get('[data-testid="btn-confirmar-assinatura"]').click();

    // Verificar erro
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'Certificado invalido ou expirado');

    // Status nao muda
    cy.get('[data-testid="assinatura-status"]')
      .should('contain', 'PENDENTE_ASSINATURA');

    // Verificar banco
    cy.task('db:query', {
      query: 'SELECT status FROM termos_abertura WHERE id = $1',
      values: ['uuid-termo']
    }).then((result) => {
      expect(result.rows[0].status).to.equal('PENDENTE_ASSINATURA');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Assinatura bloqueada
- [ ] Erro exibido
- [ ] Status nao alterado

---

### TC-E2E-08 - Bloquear assinatura com PIN incorreto

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-CERTIFICADO-VALIDO |
| **Prioridade** | Alta |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - PIN Incorreto', () => {
  it('TC-E2E-08: Bloquear apos 3 tentativas de PIN', () => {
    cy.login('responsavel@cartorio-a.com.br', 'Resp@123');
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200/termos/abertura');

    // Tentativa 1
    cy.get('[data-testid="btn-assinar-termo"]').click();
    cy.get('[data-testid="input-pin"]').type('0000');
    cy.get('[data-testid="btn-confirmar-assinatura"]').click();
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'PIN incorreto');

    // Tentativa 2
    cy.get('[data-testid="input-pin"]').clear().type('1111');
    cy.get('[data-testid="btn-confirmar-assinatura"]').click();
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'PIN incorreto');

    // Tentativa 3
    cy.get('[data-testid="input-pin"]').clear().type('2222');
    cy.get('[data-testid="btn-confirmar-assinatura"]').click();
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'PIN incorreto');

    // Bloqueio
    cy.get('[data-testid="modal-bloqueio"]')
      .should('be.visible')
      .and('contain', 'Bloqueado temporariamente');

    // Botao desabilitado
    cy.get('[data-testid="btn-confirmar-assinatura"]')
      .should('be.disabled');
  });
});
```

#### Criterios de Aprovacao
- [ ] 3 tentativas permitidas
- [ ] Bloqueio apos 3 erros
- [ ] Mensagens corretas

---

### TC-E2E-09 - Criar livro sem modelo configurado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-COMPETENCIA-SEM-MODELO |
| **Prioridade** | Media |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Sem Modelo', () => {
  it('TC-E2E-09: Livro criado sem termo quando modelo ausente', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Garantir que nao ha modelo para a competencia
    cy.task('db:exec', {
      query: 'DELETE FROM modelos_termo WHERE competencia_id = $1',
      values: ['uuid-competencia-sem-modelo']
    });

    // Criar livro
    cy.abrirLivro('livro-a', 'sede'); // Serie em competencia sem modelo

    // Verificar alerta
    cy.get('[data-testid="toast-warning"]')
      .should('contain', 'Configure modelo de termo');

    // Livro criado normalmente
    cy.url().should('include', '/livros/');

    // Termo NAO existe
    cy.get('[data-testid="tab-termos"]').click();
    cy.get('[data-testid="termo-abertura"]').should('not.exist');
    cy.get('[data-testid="alerta-sem-termo"]')
      .should('contain', 'Termo nao gerado');
  });
});
```

#### Criterios de Aprovacao
- [ ] Livro criado
- [ ] Alerta exibido
- [ ] Termo nao gerado

---

## Integracao

### TC-E2E-10 - Integracao com RF061 (evento de criacao)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-10 |
| **Massa** | MT-E2E-USER-ADMIN |
| **Prioridade** | Critica |
| **Tempo Maximo** | 35s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Integracao RF061', () => {
  it('TC-E2E-10: Termo gerado via evento de criacao de livro', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Interceptar evento
    cy.intercept('POST', '/api/events/livro-criado').as('eventoLivro');

    // Criar livro (RF061)
    cy.abrirLivro('livro-a', 'sede');

    // Verificar evento disparado
    cy.wait('@eventoLivro').its('response.statusCode').should('eq', 200);

    // Verificar job executado
    cy.url().then((url) => {
      const livroId = url.split('/').pop();

      cy.task('db:query', {
        query: 'SELECT * FROM jobs WHERE tipo = $1 AND payload->>\'livro_id\' = $2',
        values: ['GERAR_TERMO_ABERTURA', livroId]
      }).then((result) => {
        expect(result.rows[0].status).to.equal('COMPLETED');
      });

      // Termo vinculado
      cy.task('db:query', {
        query: 'SELECT * FROM termos_abertura WHERE livro_id = $1',
        values: [livroId]
      }).then((result) => {
        expect(result.rows).to.have.length(1);
        expect(result.rows[0].pagina_numero).to.equal(0);
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Evento disparado
- [ ] Job executado
- [ ] Termo vinculado

---

### TC-E2E-11 - Integracao com RF002 (dados da competencia)

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-11 |
| **Massa** | MT-E2E-COMPETENCIA-NOVA |
| **Prioridade** | Alta |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Integracao RF002', () => {
  it('TC-E2E-11: Termo usa dados da competencia', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar competencia (RF002)
    cy.visit('/competencias');
    cy.get('[data-testid="btn-nova-competencia"]').click();
    cy.get('[data-testid="input-comarca"]').type('Campinas/SP');
    cy.get('[data-testid="btn-salvar"]').click();

    // Configurar modelo para essa competencia
    cy.visit('/configuracoes/modelos/termo-abertura');
    cy.get('[data-testid="select-competencia"]').select('Campinas/SP');
    cy.get('[data-testid="editor-template"]')
      .type('Comarca: {{COMARCA}}');
    cy.get('[data-testid="btn-salvar"]').click();

    // Criar livro nessa competencia
    cy.abrirLivro('livro-a', 'sede'); // Serie em Campinas

    // Verificar termo gerado
    cy.url().then((url) => {
      const livroId = url.split('/').pop();
      cy.waitForTermoGerado(livroId, 30000);

      cy.task('pdf:extract', {
        url: `${Cypress.config('baseUrl')}/api/termos/${livroId}/abertura/pdf`
      }).then((pdfText) => {
        expect(pdfText).to.contain('Campinas/SP');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Competencia criada
- [ ] Modelo configurado
- [ ] Termo usa dados corretos

---

### TC-E2E-12 - Verificar assinatura digital

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-12 |
| **Cenario** | CN-E2E-12 |
| **Massa** | MT-E2E-TERMO-ASSINADO |
| **Prioridade** | Alta |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF062 - Verificacao Assinatura', () => {
  it('TC-E2E-12: Verificar assinatura digital do termo', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Acessar termo assinado
    cy.visit('/livros/550e8400-e29b-41d4-a716-446655440200/termos/abertura');

    // Clicar em Validar Assinatura
    cy.get('[data-testid="btn-validar-assinatura"]').click();

    // Modal de validacao
    cy.get('[data-testid="modal-validacao"]').should('be.visible');

    // Verificar informacoes
    cy.get('[data-testid="validacao-status"]')
      .should('contain', 'Assinatura valida');

    cy.get('[data-testid="validacao-certificado"]')
      .should('contain', 'Joao da Silva')
      .and('contain', 'CPF: 123.456.789-00')
      .and('contain', 'Validade: 31/12/2026');

    cy.get('[data-testid="validacao-data"]')
      .should('contain', new Date().toLocaleDateString());

    // Link para validacao externa
    cy.get('[data-testid="link-validacao-externa"]')
      .should('have.attr', 'href')
      .and('include', 'validador.iti.gov.br');
  });
});
```

#### Criterios de Aprovacao
- [ ] Validacao executada
- [ ] Dados do certificado exibidos
- [ ] Status correto
- [ ] Link externo disponivel

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-ADMIN | UC01 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-COMPETENCIA-01 | UC02 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-LIVRO-COM-TERMO | UC03 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-TERMO-PENDENTE | UC04 |
| TC-E2E-05 | CN-E2E-05 | MT-E2E-TERMO-ASSINADO | UC05 |
| TC-E2E-06 | CN-E2E-06 | MT-E2E-MODELO-CUSTOM | UC01, UC02 |
| TC-E2E-07 | CN-E2E-07 | MT-E2E-CERTIFICADO-EXPIRADO | UC04 |
| TC-E2E-08 | CN-E2E-08 | MT-E2E-CERTIFICADO-VALIDO | UC04 |
| TC-E2E-09 | CN-E2E-09 | MT-E2E-COMPETENCIA-SEM-MODELO | UC01 |
| TC-E2E-10 | CN-E2E-10 | MT-E2E-USER-ADMIN | UC01, RF061 |
| TC-E2E-11 | CN-E2E-11 | MT-E2E-COMPETENCIA-NOVA | UC01, RF002 |
| TC-E2E-12 | CN-E2E-12 | MT-E2E-TERMO-ASSINADO | UC04, RF046 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
