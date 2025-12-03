# Casos de Teste E2E - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**CN Relacionado:** CN-RF060-E2E
**MT Relacionado:** MT-RF060-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 4 | TC-E2E-01 a TC-E2E-04 |
| Fluxos Criticos | 3 | TC-E2E-05 a TC-E2E-07 |
| Seguranca E2E | 2 | TC-E2E-08 a TC-E2E-09 |
| **TOTAL** | **9** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 9 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright

**Ambiente:** Staging/Test (banco real, nao mockado)

---

## Happy Path

### TC-E2E-01 - Fluxo completo: cadastrar tipo e criar livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Pre-condicoes
- Ambiente de teste disponivel
- Usuario admin logado
- Banco de dados limpo (sem tipo "NOTAS" na competencia NOTAS)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login | admin@cartorio-a.com.br | Autenticado |
| 2 | Navegar | /configuracoes/tipos-livro | Pagina carregada |
| 3 | Clicar | "Novo Tipo" | Modal abre |
| 4 | Preencher codigo | "NOTAS" | Campo preenchido |
| 5 | Preencher nome | "Livro de Notas" | Campo preenchido |
| 6 | Selecionar competencia | "NOTAS" | Selecionado |
| 7 | Selecionar paginacao | "FRENTE_VERSO" | Selecionado |
| 8 | Preencher prefixo | "NOT-" | Campo preenchido |
| 9 | Clicar Salvar | - | Toast sucesso |
| 10 | Verificar listagem | - | Tipo "NOTAS" visivel |
| 11 | Navegar | /livros/novo | Pagina abertura |
| 12 | Selecionar tipo | "NOTAS" | Tipo disponivel |
| 13 | Criar livro | Numero 1 | Livro criado |
| 14 | Verificar banco | - | tipo_livro_id correto |

#### Codigo Cypress

```typescript
describe('RF060 - E2E Completo', () => {
  it('TC-E2E-01: Cadastrar tipo e usar na abertura de livro', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Navegar para tipos
    cy.visit('/configuracoes/tipos-livro');

    // Criar novo tipo
    cy.get('[data-testid="new-tipo-button"]').click();

    cy.get('[data-testid="codigo-input"]').type('NOTAS');
    cy.get('[data-testid="nome-input"]').type('Livro de Notas');
    cy.get('[data-testid="competencia-select"]').select('NOTAS');
    cy.get('[data-testid="paginacao-select"]').select('FRENTE_VERSO');
    cy.get('[data-testid="prefixo-input"]').type('NOT-');

    cy.get('[data-testid="save-button"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Tipo criado com sucesso');

    // Verificar na listagem
    cy.get('[data-testid="tipos-table"]')
      .should('contain', 'NOTAS')
      .and('contain', 'Livro de Notas');

    // Navegar para abertura de livro
    cy.visit('/livros/novo');

    // Verificar tipo disponivel
    cy.get('[data-testid="tipo-livro-select"]')
      .find('option')
      .should('contain', 'NOTAS - Livro de Notas');

    // Selecionar tipo e criar livro
    cy.get('[data-testid="tipo-livro-select"]').select('NOTAS');
    cy.get('[data-testid="numero-input"]').type('1');
    cy.get('[data-testid="abrir-livro-button"]').click();

    // Verificar criacao
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Livro aberto com sucesso');

    // Verificar no banco via task
    cy.task('db:query', {
      query: `SELECT tipo_livro_id FROM livros
              WHERE tenant_id = $1 AND numero = $2`,
      values: ['uuid-tenant-a', 1]
    }).then((result) => {
      expect(result.rows[0].tipo_livro_id).to.exist;
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Tipo criado com sucesso
- [ ] Tipo aparece em select de abertura
- [ ] Livro criado com tipo correto
- [ ] Fluxo completo < 30s

---

### TC-E2E-02 - Listar e filtrar tipos por competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-TIPOS-SEED |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Pre-condicoes
- 4 tipos NOTAS e 3 tipos CIVIL cadastrados

#### Codigo Cypress

```typescript
describe('RF060 - Listagem e Filtros', () => {
  beforeEach(() => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');
  });

  it('TC-E2E-02: Deve filtrar tipos por competencia', () => {
    // Filtrar NOTAS
    cy.get('[data-testid="competencia-filter"]').select('NOTAS');

    cy.get('[data-testid="tipos-table"] tbody tr')
      .should('have.length', 4);

    cy.get('[data-testid="tipos-table"]')
      .should('contain', 'NOTAS')
      .and('contain', 'PROC')
      .and('contain', 'TEST');

    // Filtrar CIVIL
    cy.get('[data-testid="competencia-filter"]').select('CIVIL');

    cy.get('[data-testid="tipos-table"] tbody tr')
      .should('have.length', 3);

    cy.get('[data-testid="tipos-table"]')
      .should('contain', 'Livro A')
      .and('contain', 'Livro B')
      .and('contain', 'Livro C');

    // Verificar URL atualizada
    cy.url().should('include', 'competencia=CIVIL');
  });
});
```

#### Criterios de Aprovacao
- [ ] Filtro aplica corretamente
- [ ] Apenas tipos da competencia aparecem
- [ ] URL reflete filtro

---

### TC-E2E-03 - Editar tipo sem livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-TIPO-PROC |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Edicao', () => {
  it('TC-E2E-03: Editar tipo sem livros', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');

    // Localizar tipo PROC e clicar em editar
    cy.contains('tr', 'PROC')
      .find('[data-testid="edit-button"]')
      .click();

    // Verificar formulario carregado
    cy.get('[data-testid="tipo-form"]').should('be.visible');
    cy.get('[data-testid="codigo-input"]')
      .should('have.value', 'PROC')
      .and('be.disabled'); // imutavel

    // Alterar campos
    cy.get('[data-testid="nome-input"]')
      .clear()
      .type('Procuracoes Publicas');

    cy.get('[data-testid="descricao-input"]')
      .clear()
      .type('Procuracoes publicas e especiais');

    cy.get('[data-testid="cor-input"]').type('#dc004e');

    // Salvar
    cy.get('[data-testid="save-button"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'atualizado com sucesso');

    // Verificar atualizacao na listagem
    cy.get('[data-testid="tipos-table"]')
      .should('contain', 'Procuracoes Publicas');
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos editaveis funcionam
- [ ] Campo codigo bloqueado
- [ ] Atualizacao refletida

---

### TC-E2E-04 - Desativar e reativar tipo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-TIPO-ATA |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Ativacao/Desativacao', () => {
  it('TC-E2E-04: Desativar e reativar tipo', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');

    // Localizar tipo ATA
    cy.contains('tr', 'ATA')
      .find('[data-testid="status-toggle"]')
      .click();

    // Confirmar desativacao
    cy.get('[data-testid="confirm-dialog"]').should('be.visible');
    cy.get('[data-testid="confirm-button"]').click();

    // Verificar badge mudou
    cy.contains('tr', 'ATA')
      .find('[data-testid="status-badge"]')
      .should('have.class', 'badge-inactive');

    // Verificar que nao aparece em select de abertura
    cy.visit('/livros/novo');
    cy.get('[data-testid="tipo-livro-select"]')
      .find('option')
      .should('not.contain', 'ATA');

    // Voltar e reativar
    cy.visit('/configuracoes/tipos-livro');
    cy.get('[data-testid="show-inactive"]').check();

    cy.contains('tr', 'ATA')
      .find('[data-testid="status-toggle"]')
      .click();

    cy.get('[data-testid="confirm-button"]').click();

    // Verificar badge mudou para ativo
    cy.contains('tr', 'ATA')
      .find('[data-testid="status-badge"]')
      .should('have.class', 'badge-active');
  });
});
```

#### Criterios de Aprovacao
- [ ] Desativacao funciona
- [ ] Tipo inativo nao aparece em selects
- [ ] Reativacao funciona

---

## Fluxos Criticos

### TC-E2E-05 - Bloquear edicao de campos criticos com livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-TIPO-NOTAS-COM-LIVROS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Pre-condicoes
- Tipo "NOTAS" com 5 livros criados

#### Codigo Cypress

```typescript
describe('RF060 - Restricoes de Edicao', () => {
  it('TC-E2E-05: Campos criticos bloqueados com livros', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');

    // Editar tipo com livros
    cy.contains('tr', 'NOTAS')
      .find('[data-testid="edit-button"]')
      .click();

    // Verificar campos bloqueados
    cy.get('[data-testid="paginacao-select"]').should('be.disabled');
    cy.get('[data-testid="prefixo-input"]').should('be.disabled');

    // Verificar tooltips
    cy.get('[data-testid="paginacao-tooltip"]')
      .should('contain', 'nao pode ser alterado com livros existentes');

    // Verificar campos editaveis
    cy.get('[data-testid="nome-input"]').should('not.be.disabled');
    cy.get('[data-testid="descricao-input"]').should('not.be.disabled');

    // Tentar editar campo permitido
    cy.get('[data-testid="nome-input"]')
      .clear()
      .type('Livro de Notas Atualizado');

    cy.get('[data-testid="save-button"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]').should('be.visible');
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos criticos bloqueados visualmente
- [ ] Tooltips de restricao visiveis
- [ ] Campos permitidos funcionam

---

### TC-E2E-06 - Validar codigo unico por competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-TIPO-NOTAS-EXIST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Validacao Codigo Unico', () => {
  it('TC-E2E-06: Codigo unico por competencia', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');

    // Tentar criar tipo com codigo duplicado na mesma competencia
    cy.get('[data-testid="new-tipo-button"]').click();

    cy.get('[data-testid="codigo-input"]').type('NOTAS');
    cy.get('[data-testid="nome-input"]').type('Outro Livro');
    cy.get('[data-testid="competencia-select"]').select('NOTAS');
    cy.get('[data-testid="paginacao-select"]').select('SIMPLES');

    cy.get('[data-testid="save-button"]').click();

    // Verificar erro
    cy.get('[data-testid="toast-error"]')
      .should('contain', 'Codigo ja utilizado');

    cy.get('[data-testid="codigo-input"]')
      .should('have.attr', 'aria-invalid', 'true');

    // Alterar para competencia diferente
    cy.get('[data-testid="competencia-select"]').select('CIVIL');

    cy.get('[data-testid="save-button"]').click();

    // Agora deve funcionar
    cy.get('[data-testid="toast-success"]')
      .should('contain', 'criado com sucesso');
  });
});
```

#### Criterios de Aprovacao
- [ ] Codigo duplicado na mesma competencia rejeitado
- [ ] Codigo duplicado em competencia diferente permitido

---

### TC-E2E-07 - Auditoria de criacao e edicao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-USER-ADMIN |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Auditoria', () => {
  it('TC-E2E-07: Auditoria de criacao e edicao', () => {
    const userId = 'uuid-admin';
    const tenantId = 'uuid-tenant-a';

    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/tipos-livro');

    // Criar tipo
    cy.get('[data-testid="new-tipo-button"]').click();
    cy.get('[data-testid="codigo-input"]').type('TEST');
    cy.get('[data-testid="nome-input"]').type('Tipo Teste');
    cy.get('[data-testid="competencia-select"]').select('NOTAS');
    cy.get('[data-testid="paginacao-select"]').select('SIMPLES');
    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]').should('be.visible');

    // Verificar auditoria de criacao
    cy.task('db:query', {
      query: `SELECT created_by, created_at, tenant_id
              FROM tipos_livro
              WHERE codigo = $1 AND competencia = $2`,
      values: ['TEST', 'NOTAS']
    }).then((result) => {
      expect(result.rows[0].created_by).to.equal(userId);
      expect(result.rows[0].tenant_id).to.equal(tenantId);
      expect(result.rows[0].created_at).to.exist;
    });

    // Editar tipo
    cy.contains('tr', 'TEST')
      .find('[data-testid="edit-button"]')
      .click();

    cy.get('[data-testid="nome-input"]')
      .clear()
      .type('Tipo Teste Atualizado');

    cy.get('[data-testid="save-button"]').click();

    // Verificar auditoria de edicao
    cy.task('db:query', {
      query: `SELECT created_by, updated_by, updated_at
              FROM tipos_livro
              WHERE codigo = $1`,
      values: ['TEST']
    }).then((result) => {
      expect(result.rows[0].created_by).to.equal(userId); // inalterado
      expect(result.rows[0].updated_by).to.equal(userId);
      expect(result.rows[0].updated_at).to.exist;
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Auditoria de criacao completa
- [ ] Auditoria de edicao completa
- [ ] created_by inalterado na edicao

---

## Seguranca E2E

### TC-E2E-08 - Bloquear acesso cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-13 |
| **Massa** | MT-E2E-USER-A, MT-E2E-TIPO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Seguranca Cross-Tenant', () => {
  it('TC-E2E-08: Bloquear acesso a tipo de outro tenant', () => {
    const tipoTenantB = 'uuid-tipo-tenant-b';

    // Login como usuario Tenant A
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Tentar acessar URL direta do tipo do Tenant B
    cy.visit(`/configuracoes/tipos-livro/${tipoTenantB}/editar`, {
      failOnStatusCode: false
    });

    // Deve mostrar erro 404
    cy.get('[data-testid="error-page"]').should('be.visible');
    cy.contains('Recurso nao encontrado').should('be.visible');

    // Verificar que nao expoe dados do Tenant B
    cy.get('body').should('not.contain', 'Tenant B');
    cy.get('body').should('not.contain', 'Cartorio do 2o');

    // Verificar log de seguranca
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
- [ ] Erro 404 exibido
- [ ] Nenhum dado do Tenant B visivel
- [ ] Log de seguranca registrado

---

### TC-E2E-09 - Validar permissoes de usuario

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-14 |
| **Massa** | MT-E2E-USER-OPERADOR |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF060 - Permissoes', () => {
  it('TC-E2E-09: Bloquear usuario sem permissao', () => {
    // Login como operador (sem permissao)
    cy.login('operador@cartorio-a.com.br', 'Oper@123');

    // Tentar acessar configuracoes
    cy.visit('/configuracoes/tipos-livro', {
      failOnStatusCode: false
    });

    // Deve mostrar erro 403
    cy.get('[data-testid="error-page"]').should('be.visible');
    cy.contains('Permissao negada').should('be.visible');

    // Verificar menu oculto
    cy.get('[data-testid="nav-menu"]')
      .should('not.contain', 'Configuracoes');
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro 403 exibido
- [ ] Menu nao aparece
- [ ] Mensagem clara

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-ADMIN | RN-060.1, RN-060.3 | UC02 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-TIPOS-SEED | RN-060.1 | UC01 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-TIPO-PROC | RN-060.4 | UC03 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-TIPO-ATA | - | UC04 |
| TC-E2E-05 | CN-E2E-06 | MT-E2E-TIPO-NOTAS-COM-LIVROS | RN-060.4 | UC03 |
| TC-E2E-06 | CN-E2E-07 | MT-E2E-TIPO-NOTAS-EXIST | RN-060.2 | UC02 |
| TC-E2E-07 | CN-E2E-09 | MT-E2E-USER-ADMIN | - | UC02, UC03 |
| TC-E2E-08 | CN-E2E-13 | MT-E2E-TIPO-TENANT-B | RN-060.1 | UC03 |
| TC-E2E-09 | CN-E2E-14 | MT-E2E-USER-OPERADOR | - | UC02 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-E2E-01 | - | - | - |
| TC-E2E-02 | - | - | - |
| TC-E2E-03 | - | - | - |
| TC-E2E-04 | - | - | - |
| TC-E2E-05 | - | - | - |
| TC-E2E-06 | - | - | - |
| TC-E2E-07 | - | - | - |
| TC-E2E-08 | - | - | - |
| TC-E2E-09 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
