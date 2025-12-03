# Casos de Teste E2E - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**CN Relacionado:** CN-RF010-E2E
**MT Relacionado:** MT-RF010-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Fluxos Criticos | 3 | TC-E2E-06 a TC-E2E-08 |
| Seguranca E2E | 2 | TC-E2E-09 a TC-E2E-10 |
| **TOTAL** | **10** | - |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright
**Ambiente:** Staging/Test (banco real)

---

## Happy Path

### TC-E2E-01 - Admin cria tipologia e usa no upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-ADMIN, MT-E2E-LIVRO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login como admin | MT-E2E-ADMIN | Autenticado |
| 2 | Navegar para Tipologias | - | Listagem carregada |
| 3 | Clicar em Nova Tipologia | - | Formulario abre |
| 4 | Preencher formulario | codigo="ATO_E2E_TEST" | Campos preenchidos |
| 5 | Adicionar metadado | campo_teste (texto) | Metadado adicionado |
| 6 | Salvar tipologia | - | HTTP 201, toast sucesso |
| 7 | Navegar para Upload | - | Formulario de upload |
| 8 | Selecionar tipologia | ATO_E2E_TEST | Metadados aparecem |
| 9 | Preencher e fazer upload | - | Documento criado |

#### Codigo Cypress

```typescript
describe('RF010 - Admin cria e usa tipologia', () => {
  it('TC-E2E-01: Fluxo completo criar tipologia e usar no upload', () => {
    const tipologiaCodigo = `ATO_E2E_${Date.now()}`;

    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar Tipologia
    cy.visit('/configuracoes/tipologias');
    cy.get('[data-testid="new-tipologia-button"]').click();

    cy.get('[data-testid="tipologia-codigo"]').type(tipologiaCodigo);
    cy.get('[data-testid="tipologia-nome"]').type('Ato E2E Test');
    cy.get('[data-testid="categoria-ato-livro"]').check();

    // Adicionar metadado
    cy.get('[data-testid="add-metadado"]').click();
    cy.get('[data-testid="metadado-campo"]').type('campo_teste');
    cy.get('[data-testid="metadado-tipo"]').select('texto');
    cy.get('[data-testid="metadado-obrigatorio"]').check();

    cy.get('[data-testid="save-button"]').click();

    // Verificar toast de sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Tipologia criada com sucesso');

    // Usar no upload
    cy.visit('/upload');
    cy.get('[data-testid="tipologia-select"]').select(tipologiaCodigo);

    // Verificar metadado apareceu
    cy.get('[data-testid="metadado-campo_teste"]').should('be.visible');
    cy.get('[data-testid="metadado-campo_teste"]').type('Valor teste');

    // Selecionar livro e pagina
    cy.get('[data-testid="livro-select"]').select('1');
    cy.get('[data-testid="pagina-input"]').type('10');

    // Upload de arquivo
    cy.get('[data-testid="file-input"]').attachFile('documento-teste.pdf');
    cy.get('[data-testid="upload-button"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Documento enviado com sucesso');
  });
});
```

#### Criterios de Aprovacao
- [ ] Tipologia criada no banco
- [ ] Tipologia aparece no dropdown de upload
- [ ] Metadados dinamicos funcionam
- [ ] Documento salvo com tipologia e metadados corretos

---

### TC-E2E-02 - Criar tipologia de pasta e fazer upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 25s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Tipologia Documento Pasta', () => {
  it('TC-E2E-02: Criar e usar documento de pasta', () => {
    const tipologiaCodigo = `DOC_E2E_${Date.now()}`;

    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar tipologia DOCUMENTO_PASTA
    cy.visit('/configuracoes/tipologias');
    cy.get('[data-testid="new-tipologia-button"]').click();

    cy.get('[data-testid="tipologia-codigo"]').type(tipologiaCodigo);
    cy.get('[data-testid="tipologia-nome"]').type('Documento E2E');
    cy.get('[data-testid="categoria-documento-pasta"]').check();
    cy.get('[data-testid="tempo-retencao"]').type('5');

    cy.get('[data-testid="save-button"]').click();

    // Usar no upload
    cy.visit('/upload');
    cy.get('[data-testid="tipologia-select"]').select(tipologiaCodigo);

    // Verificar que campos livro/pagina NAO aparecem
    cy.get('[data-testid="livro-select"]').should('not.exist');
    cy.get('[data-testid="pagina-input"]').should('not.exist');

    // Campo pasta (opcional) aparece
    cy.get('[data-testid="pasta-select"]').should('be.visible');

    // Upload
    cy.get('[data-testid="file-input"]').attachFile('comprovante.pdf');
    cy.get('[data-testid="upload-button"]').click();

    cy.get('[data-testid="toast-success"]').should('be.visible');
  });
});
```

#### Criterios de Aprovacao
- [ ] Tipologia categoria DOCUMENTO_PASTA
- [ ] Campos livro/pagina NAO aparecem
- [ ] Upload sem vinculacao a livro

---

### TC-E2E-03 - Desativar tipologia sem documentos

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-TIPO-SEM-USO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Desativar Tipologia', () => {
  it('TC-E2E-03: Desativar tipologia sem documentos', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipologias');

    // Buscar tipologia sem uso
    cy.get('[data-testid="tipologia-row"]').first()
      .find('[data-testid="deactivate-button"]').click();

    // Confirmar
    cy.get('[data-testid="confirm-deactivate"]').click();

    // Verificar toast
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Tipologia desativada');

    // Verificar status
    cy.get('[data-testid="tipologia-row"]').first()
      .should('contain', 'Inativa');

    // Verificar nao aparece no upload
    cy.visit('/upload');
    cy.get('[data-testid="tipologia-select"]')
      .find('option')
      .should('not.contain', 'Tipologia Desativada');
  });
});
```

#### Criterios de Aprovacao
- [ ] Tipologia desativada
- [ ] Nao aparece em formularios
- [ ] Pode ser reativada

---

## Fluxos Criticos

### TC-E2E-06 - Tentar excluir tipologia em uso

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-TIPO-EM-USO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Validacoes', () => {
  it('TC-E2E-06: Bloqueio de exclusao de tipologia em uso', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipologias');

    // Tentar excluir tipologia em uso (com documentos)
    cy.contains('tr', 'ATO_NASCIMENTO')
      .find('[data-testid="delete-button"]')
      .click();

    // Verificar modal de erro
    cy.get('[data-testid="error-modal"]').should('be.visible');
    cy.get('[data-testid="error-modal"]')
      .should('contain', 'Nao e possivel excluir tipologia em uso');
    cy.get('[data-testid="error-modal"]')
      .should('contain', '5 documentos');  // Contagem

    // Fechar modal
    cy.get('[data-testid="close-modal"]').click();

    // Verificar tipologia ainda existe
    cy.contains('tr', 'ATO_NASCIMENTO').should('exist');
  });
});
```

#### Criterios de Aprovacao
- [ ] Exclusao bloqueada
- [ ] Mensagem com contagem de documentos
- [ ] Tipologia preservada

---

### TC-E2E-07 - Validacao de metadado obrigatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-TIPO-METADADOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Validacao Metadados', () => {
  it('TC-E2E-07: Validar metadado obrigatorio no upload', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/upload');

    // Selecionar tipologia com metadado obrigatorio
    cy.get('[data-testid="tipologia-select"]').select('ATO_NASCIMENTO');

    // Metadado obrigatorio aparece
    cy.get('[data-testid="metadado-nome_nascido"]').should('be.visible');
    cy.get('[data-testid="metadado-nome_nascido"]')
      .should('have.attr', 'aria-required', 'true');

    // Tentar fazer upload sem preencher
    cy.get('[data-testid="file-input"]').attachFile('documento.pdf');
    cy.get('[data-testid="upload-button"]').click();

    // Verificar erro
    cy.get('[data-testid="field-error"]')
      .should('contain', 'Campo obrigatorio');

    // Campo destacado
    cy.get('[data-testid="metadado-nome_nascido"]')
      .should('have.attr', 'aria-invalid', 'true');

    // Upload nao realizado
    cy.url().should('include', '/upload');
  });
});
```

#### Criterios de Aprovacao
- [ ] Validacao frontend funciona
- [ ] Upload bloqueado
- [ ] Mensagem de erro clara

---

### TC-E2E-08 - Conversao de tipo de documento

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-DOC-PASTA, MT-E2E-TIPO-ATO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Conversao de Tipo', () => {
  it('TC-E2E-08: Converter documento de pasta para ato de livro', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Acessar documento de pasta
    cy.visit('/documentos');
    cy.contains('tr', 'Comprovante de Residencia').click();

    // Converter tipo
    cy.get('[data-testid="convert-type-button"]').click();

    // Preencher formulario
    cy.get('[data-testid="nova-tipologia"]').select('ATO_NASCIMENTO');
    cy.get('[data-testid="livro-select"]').select('1');
    cy.get('[data-testid="pagina-input"]').type('15');
    cy.get('[data-testid="justificativa"]')
      .type('Documento classificado incorretamente');

    cy.get('[data-testid="confirm-convert"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Tipo convertido com sucesso');

    // Verificar documento atualizado
    cy.get('[data-testid="documento-tipologia"]')
      .should('contain', 'ATO_NASCIMENTO');

    // Verificar vinculacao a livro
    cy.get('[data-testid="documento-livro"]').should('contain', 'Livro 1');
    cy.get('[data-testid="documento-pagina"]').should('contain', 'Pagina 15');
  });
});
```

#### Criterios de Aprovacao
- [ ] Conversao realizada
- [ ] Vinculacao a livro criada
- [ ] Auditoria registrada

---

## Seguranca E2E

### TC-E2E-09 - Bloqueio cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-14 |
| **Massa** | MT-E2E-USER-TENANT-A, MT-E2E-TIPO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - Seguranca Cross-Tenant', () => {
  it('TC-E2E-09: Bloqueio de acesso a tipologia de outro tenant', () => {
    const idTipologiaTenantB = '650e8400-e29b-41d4-a716-446655449999';

    // Login como usuario Tenant A
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Tentar acessar tipologia do Tenant B via URL
    cy.visit(`/configuracoes/tipologias/${idTipologiaTenantB}`, {
      failOnStatusCode: false
    });

    // Verificar erro 404
    cy.get('[data-testid="error-404"]').should('be.visible');
    cy.contains('Recurso nao encontrado').should('be.visible');

    // Nao deve expor dados do Tenant B
    cy.get('body').should('not.contain', 'Cartorio do 2o Oficio');

    // Verificar log de seguranca (via API ou DB)
    cy.task('db:query', {
      query: `SELECT * FROM security_logs
              WHERE event_type = 'CROSS_TENANT_ACCESS'
              ORDER BY created_at DESC LIMIT 1`
    }).then((result) => {
      expect(result.rows[0].severity).to.equal('CRITICO');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado vazado
- [ ] Log de seguranca registrado

---

### TC-E2E-10 - RBAC - Operador nao cria tipologias

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-OPERADOR |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF010 - RBAC', () => {
  it('TC-E2E-10: Operador nao pode criar tipologias', () => {
    // Login como operador
    cy.login('operador@cartorio-a.com.br', 'Oper@123');

    // Tentar acessar configuracoes
    cy.visit('/configuracoes/tipologias', { failOnStatusCode: false });

    // Verificar acesso negado
    cy.get('[data-testid="access-denied"]').should('be.visible');
    cy.contains('Acesso negado').should('be.visible');

    // OU verificar que menu nao aparece
    cy.get('[data-testid="nav-menu"]')
      .should('not.contain', 'Tipologias');
  });
});
```

#### Criterios de Aprovacao
- [ ] Acesso bloqueado
- [ ] RBAC funcionando
- [ ] Apenas admin pode gerenciar tipologias

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-ADMIN | RN-010.3 | UC03, UC01 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-ADMIN | RN-010.2 | UC03, UC02 |
| TC-E2E-03 | CN-E2E-05 | MT-E2E-TIPO-SEM-USO | RN-010.3 | UC03 |
| TC-E2E-06 | CN-E2E-07 | MT-E2E-TIPO-EM-USO | RN-010.3 | UC03 |
| TC-E2E-07 | CN-E2E-08 | MT-E2E-TIPO-METADADOS | RN-010.1 | UC01 |
| TC-E2E-08 | CN-E2E-09 | MT-E2E-DOC-PASTA | RN-010.3 | UC04 |
| TC-E2E-09 | CN-E2E-14 | MT-E2E-USER-TENANT-A | RN-001.2 | UC03 |
| TC-E2E-10 | CN-E2E-15 | MT-E2E-OPERADOR | - | UC03 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
