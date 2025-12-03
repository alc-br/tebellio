# Casos de Teste E2E - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**CN Relacionado:** CN-RF003-E2E
**MT Relacionado:** MT-RF003-E2E
**Tipo:** E2E (Cypress)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Fluxos Completos | 8 | TC-E2E-01 a TC-E2E-08 |
| Fluxos de Erro | 4 | TC-E2E-09 a TC-E2E-12 |
| Integracao | 3 | TC-E2E-13 a TC-E2E-15 |
| **TOTAL** | **15** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 15 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Fluxos Completos

### TC-E2E-01 - Criar perfil customizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | SEED-BASIC |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Banco de dados com seeds basicos
- Usuario admin@cartorio-a.com.br existe

#### Codigo do Teste (Cypress)

```typescript
describe('RF003 - Gestao de Perfis', () => {
  beforeEach(() => {
    // Limpar e popular banco
    cy.task('db:seed', 'basic');

    // Login como admin
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
  });

  it('TC-E2E-01: deve criar perfil customizado completo', () => {
    // Navegar para Perfis
    cy.visit('/configuracoes/perfis');
    cy.url().should('include', '/perfis');

    // Verificar estado inicial
    cy.get('[data-testid="roles-table"]').should('be.visible');
    cy.get('tbody tr').should('have.length', 5); // 5 perfis padrao

    // Clicar em Novo Perfil
    cy.get('[data-testid="btn-new-role"]').click();

    // Verificar modal abriu
    cy.get('[data-testid="modal-role"]').should('be.visible');
    cy.get('[data-testid="modal-title"]').should('contain', 'Novo Perfil');

    // Preencher formulario
    cy.get('[data-testid="input-nome"]').type('Suporte Tecnico');
    cy.get('[data-testid="input-descricao"]').type('Equipe de suporte ao usuario');

    // Expandir modulo Livros
    cy.get('[data-testid="accordion-livros"]').click();
    cy.get('[data-testid="permission-livros.visualizar"]').check();

    // Expandir modulo Atos
    cy.get('[data-testid="accordion-atos"]').click();
    cy.get('[data-testid="permission-atos.visualizar"]').check();

    // Expandir modulo Usuarios
    cy.get('[data-testid="accordion-usuarios"]').click();
    cy.get('[data-testid="permission-usuarios.visualizar"]').check();

    // Verificar botao Salvar habilitado
    cy.get('[data-testid="btn-save-role"]').should('not.be.disabled');

    // Salvar
    cy.get('[data-testid="btn-save-role"]').click();

    // Aguardar loading
    cy.get('[data-testid="btn-save-role"]').should('contain', 'Salvando');

    // Verificar toast de sucesso
    cy.get('[data-testid="toast-success"]')
      .should('be.visible')
      .and('contain', 'Perfil criado com sucesso');

    // Verificar modal fechou
    cy.get('[data-testid="modal-role"]').should('not.exist');

    // Verificar novo perfil na lista
    cy.get('tbody tr').should('have.length', 6);
    cy.get('tbody').should('contain', 'Suporte Tecnico');

    // Verificar badge customizado
    cy.get('tbody tr')
      .contains('Suporte Tecnico')
      .parent('tr')
      .within(() => {
        cy.get('[data-testid="badge-system"]').should('not.exist');
        cy.get('[data-testid="users-count"]').should('contain', '0');
      });

    // Verificar no banco de dados
    cy.task('db:query',
      `SELECT * FROM roles WHERE nome = 'Suporte Tecnico' AND tenant_id = '${Cypress.env('TENANT_A_ID')}'`
    ).then((result: any) => {
      expect(result.rows).to.have.length(1);
      expect(result.rows[0].is_system).to.be.false;

      const roleId = result.rows[0].id;

      // Verificar permissoes
      return cy.task('db:query',
        `SELECT COUNT(*) as count FROM role_permissions WHERE role_id = '${roleId}'`
      );
    }).then((result: any) => {
      expect(parseInt(result.rows[0].count)).to.equal(3);
    });

    // Verificar log de auditoria
    cy.task('db:query',
      `SELECT * FROM audit_logs WHERE event_type = 'ROLE_CREATED' ORDER BY created_at DESC LIMIT 1`
    ).then((result: any) => {
      expect(result.rows).to.have.length(1);
      expect(result.rows[0].metadata).to.have.property('nome', 'Suporte Tecnico');
    });
  });
});
```

---

### TC-E2E-02 - Editar perfil e verificar usuarios afetados

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | SEED-WITH-USERS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-E2E-02: deve editar perfil e afetar usuarios', () => {
  // Criar perfil com usuarios
  cy.task('db:seed', 'roleWithUsers');

  cy.visit('/configuracoes/perfis');

  // Encontrar perfil "Auxiliar Operacional" (com 2 usuarios)
  cy.get('tbody')
    .contains('Auxiliar Operacional')
    .parent('tr')
    .within(() => {
      cy.get('[data-testid="users-count"]').should('contain', '2');
      cy.get('[data-testid="btn-edit"]').click();
    });

  // Verificar modal
  cy.get('[data-testid="modal-role"]').should('be.visible');

  // Verificar alerta de usuarios
  cy.get('[data-testid="alert-warning"]')
    .should('be.visible')
    .and('contain', '2 usuarios')
    .and('contain', 'serao aplicadas imediatamente');

  // Adicionar permissao
  cy.get('[data-testid="accordion-documentos"]').click();
  cy.get('[data-testid="permission-documentos.upload"]').check();
  cy.get('[data-testid="permission-documentos.download"]').check();

  // Salvar
  cy.get('[data-testid="btn-save-role"]').click();

  // Verificar sucesso
  cy.get('[data-testid="toast-success"]').should('contain', 'atualizado');

  // Fazer logout
  cy.logout();

  // Login como um dos usuarios afetados
  cy.login('aux01@cartorio-a.com.br', 'Senha@123');

  // Navegar para Documentos
  cy.visit('/documentos');

  // Verificar que botao Upload esta visivel (nova permissao)
  cy.get('[data-testid="btn-upload"]').should('be.visible');

  // Tentar fazer upload
  cy.get('[data-testid="btn-upload"]').click();
  cy.get('[data-testid="upload-modal"]').should('be.visible'); // Acesso permitido
});
```

---

### TC-E2E-04 - Atribuir perfil a usuario em uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | SEED-BASIC |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Atribuicao de Perfis', () => {
  it('TC-E2E-04: deve atribuir perfil em uma competencia', () => {
    cy.task('db:seed', 'basic');
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Criar novo usuario
    cy.visit('/usuarios/novo');

    // Preencher dados basicos
    cy.get('[data-testid="input-nome"]').type('Operador Teste E2E');
    cy.get('[data-testid="input-email"]').type('operador-e2e@teste.com');
    cy.get('[data-testid="input-senha"]').type('Senha@123');
    cy.get('[data-testid="input-senha-confirma"]').type('Senha@123');

    // Scroll para secao de perfis
    cy.get('[data-testid="section-roles"]').scrollIntoView();

    // Verificar competencias visiveis
    cy.get('[data-testid="competencia-NOTAS"]').should('be.visible');
    cy.get('[data-testid="competencia-CIVIL"]').should('be.visible');
    cy.get('[data-testid="competencia-RTD"]').should('be.visible');

    // Atribuir Escrevente em NOTAS
    cy.get('[data-testid="select-role-NOTAS"]').select('Escrevente');

    // Verificar badge verde
    cy.get('[data-testid="badge-NOTAS"]')
      .should('be.visible')
      .and('have.class', 'badge-success');

    // Verificar resumo
    cy.get('[data-testid="roles-summary"]')
      .should('contain', '1 de 5 competencias');

    // Salvar usuario
    cy.get('[data-testid="btn-save-user"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]').should('contain', 'Usuario criado');

    // Logout do admin
    cy.logout();

    // Login como novo usuario
    cy.login('operador-e2e@teste.com', 'Senha@123');

    // Tentar acessar Livros de NOTAS (deve permitir)
    cy.visit('/livros?competencia=NOTAS');
    cy.url().should('include', '/livros');
    cy.get('[data-testid="livros-list"]').should('be.visible');

    // Tentar acessar Livros de CIVIL (deve negar)
    cy.visit('/livros?competencia=CIVIL');

    // Verificar redirecionamento ou erro 403
    cy.get('[data-testid="error-403"]')
      .should('be.visible')
      .and('contain', 'Acesso negado');

    // OU verificar que URL nao mudou
    cy.url().should('not.include', 'competencia=CIVIL');
  });
});
```

---

### TC-E2E-05 - Atribuir perfis diferentes em multiplas competencias

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | SEED-WITH-USER |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-E2E-05: deve atribuir perfis diferentes por competencia', () => {
  // Setup: Usuario ja criado
  cy.task('db:seed', 'userWithOneRole');
  cy.login('admin@cartorio-a.com.br', 'Admin@123');

  // Editar usuario
  cy.visit('/usuarios');
  cy.get('tbody').contains('Operador Teste').parent('tr')
    .find('[data-testid="btn-edit"]').click();

  // Atribuir perfis diferentes
  cy.get('[data-testid="select-role-NOTAS"]').select('Escrevente');
  cy.get('[data-testid="select-role-CIVIL"]').select('Atendente');
  cy.get('[data-testid="select-role-RTD"]').select('Consulta');

  // Verificar resumo
  cy.get('[data-testid="roles-summary"]').should('contain', '3 de 5');

  // Salvar
  cy.get('[data-testid="btn-save-user"]').click();
  cy.get('[data-testid="toast-success"]').should('be.visible');

  // Logout e login como usuario
  cy.logout();
  cy.login('operador@teste.com', 'Senha@123');

  // Testar permissoes em NOTAS (Escrevente)
  cy.visit('/atos?competencia=NOTAS');
  cy.get('[data-testid="btn-new-ato"]').should('be.visible'); // Pode criar

  // Testar permissoes em CIVIL (Atendente)
  cy.visit('/atos?competencia=CIVIL');
  cy.get('[data-testid="btn-new-ato"]').should('not.exist'); // NAO pode criar
  cy.get('[data-testid="atos-list"]').should('be.visible'); // Pode visualizar

  // Testar permissoes em RTD (Consulta)
  cy.visit('/atos?competencia=RTD');
  cy.get('[data-testid="btn-new-ato"]').should('not.exist');
  cy.get('[data-testid="atos-list"]').should('be.visible');
});
```

---

### TC-E2E-06 - Verificar permissao de criar ato

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | SEED-ESCREVENTE-CONSULTA |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Verificacao de Permissoes', () => {
  it('TC-E2E-06: deve permitir criar ato para Escrevente e negar para Consulta', () => {
    cy.task('db:seed', 'escreventeConsulta');

    // Teste como Escrevente
    cy.login('escrevente@cartorio-a.com.br', 'Senha@123');
    cy.visit('/atos?competencia=NOTAS');

    // Verificar botao visivel
    cy.get('[data-testid="btn-new-ato"]').should('be.visible').click();

    // Preencher formulario
    cy.get('[data-testid="modal-ato"]').should('be.visible');
    cy.get('[data-testid="select-livro"]').select('Livro 1 - NOTAS');
    cy.get('[data-testid="select-tipo"]').select('ESCRITURA');
    cy.get('[data-testid="input-parte-1"]').type('Fulano de Tal');

    // Salvar
    cy.get('[data-testid="btn-save-ato"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]').should('contain', 'Ato criado');

    // Logout
    cy.logout();

    // Teste como Consulta
    cy.login('consulta@cartorio-a.com.br', 'Senha@123');
    cy.visit('/atos?competencia=NOTAS');

    // Verificar botao NAO visivel
    cy.get('[data-testid="btn-new-ato"]').should('not.exist');

    // Tentar POST direto via API (simular tentativa maliciosa)
    cy.request({
      method: 'POST',
      url: '/api/atos',
      headers: {
        Authorization: `Bearer ${Cypress.env('consultaToken')}`
      },
      body: {
        livro_id: 'uuid-livro-1',
        tipo: 'ESCRITURA'
      },
      failOnStatusCode: false
    }).then((response) => {
      expect(response.status).to.equal(403);
      expect(response.body.message).to.contain('nao tem permissao');
    });

    // Verificar log de acesso negado
    cy.task('db:query',
      `SELECT * FROM security_logs WHERE event_type = 'ACCESS_DENIED' ORDER BY created_at DESC LIMIT 1`
    ).then((result: any) => {
      expect(result.rows).to.have.length(1);
      expect(result.rows[0].severity).to.equal('WARNING');
    });
  });
});
```

---

## Testes de Fluxos de Erro

### TC-E2E-09 - Erro ao criar perfil com nome duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-09 |
| **Massa** | SEED-BASIC |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Fluxos de Erro', () => {
  it('TC-E2E-09: deve exibir erro ao criar perfil com nome duplicado', () => {
    cy.task('db:seed', 'basic');
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/configuracoes/perfis');

    // Abrir modal
    cy.get('[data-testid="btn-new-role"]').click();

    // Preencher com nome existente
    cy.get('[data-testid="input-nome"]').type('Escrevente'); // Nome ja existe
    cy.get('[data-testid="accordion-livros"]').click();
    cy.get('[data-testid="permission-livros.visualizar"]').check();

    // Tentar salvar
    cy.get('[data-testid="btn-save-role"]').click();

    // Aguardar erro 409
    cy.wait(500);

    // Verificar modal ainda aberto
    cy.get('[data-testid="modal-role"]').should('be.visible');

    // Verificar mensagem de erro
    cy.get('[data-testid="error-nome"]')
      .should('be.visible')
      .and('contain', 'Ja existe perfil com este nome');

    // Verificar campo com erro
    cy.get('[data-testid="input-nome"]').should('have.class', 'input-error');

    // Corrigir nome
    cy.get('[data-testid="input-nome"]').clear().type('Escrevente Novo');

    // Salvar novamente
    cy.get('[data-testid="btn-save-role"]').click();

    // Verificar sucesso
    cy.get('[data-testid="toast-success"]').should('be.visible');
  });
});
```

---

### TC-E2E-10 - Erro ao excluir perfil em uso

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-10 |
| **Massa** | SEED-ROLE-WITH-USERS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
it('TC-E2E-10: deve impedir exclusao de perfil em uso', () => {
  cy.task('db:seed', 'roleWithUsers');
  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/configuracoes/perfis');

  // Encontrar perfil com usuarios
  cy.get('tbody')
    .contains('Auxiliar Operacional')
    .parent('tr')
    .within(() => {
      cy.get('[data-testid="users-count"]').should('contain', '3');
      cy.get('[data-testid="btn-delete"]').click();
    });

  // Confirmar exclusao
  cy.get('[data-testid="confirm-dialog"]').should('be.visible');
  cy.get('[data-testid="btn-confirm-delete"]').click();

  // Aguardar erro 409
  cy.wait(500);

  // Verificar toast de erro
  cy.get('[data-testid="toast-error"]')
    .should('be.visible')
    .and('contain', '3 usuarios vinculados');

  // Verificar perfil ainda na lista
  cy.get('tbody').should('contain', 'Auxiliar Operacional');
});
```

---

## Testes de Integracao

### TC-E2E-13 - Permissao revogada durante sessao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-13 |
| **Cenario** | CN-E2E-13 |
| **Massa** | SEED-ESCREVENTE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo do Teste

```typescript
describe('Testes de Integracao', () => {
  it('TC-E2E-13: deve revogar permissao durante sessao ativa', () => {
    cy.task('db:seed', 'escrevente');

    // Usuario A: Escrevente
    cy.login('escrevente@cartorio-a.com.br', 'Senha@123');
    cy.visit('/atos?competencia=NOTAS');

    // Verificar botao criar ato visivel
    cy.get('[data-testid="btn-new-ato"]').should('be.visible');

    // Abrir segunda janela como Admin
    cy.window().then((win) => {
      const adminWindow = win.open('/configuracoes/perfis', '_blank');

      // No contexto do admin (simulado via API direta)
      cy.request({
        method: 'PUT',
        url: '/api/roles/uuid-role-escrevente',
        headers: {
          Authorization: `Bearer ${Cypress.env('adminToken')}`
        },
        body: {
          permissions: ['livros.visualizar', 'atos.visualizar'] // Remove atos.lavrar
        }
      });
    });

    // Esperar cache expirar (5 minutos ou forcar refresh)
    cy.wait(5000);

    // Usuario A tenta criar ato
    cy.get('[data-testid="btn-new-ato"]').click();

    // Verificar erro 403
    cy.get('[data-testid="toast-error"]')
      .should('be.visible')
      .and('contain', 'nao tem permissao');

    // Recarregar pagina
    cy.reload();

    // Verificar botao desapareceu
    cy.get('[data-testid="btn-new-ato"]').should('not.exist');
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|-----|-----------|
| TC-E2E-01 | CN-E2E-01 | SEED-BASIC | UC02 | Critica |
| TC-E2E-02 | CN-E2E-02 | SEED-WITH-USERS | UC03 | Critica |
| TC-E2E-04 | CN-E2E-04 | SEED-BASIC | UC05 | Critica |
| TC-E2E-05 | CN-E2E-05 | SEED-WITH-USER | UC05 | Alta |
| TC-E2E-06 | CN-E2E-06 | SEED-ESCREVENTE-CONSULTA | UC06 | Critica |
| TC-E2E-09 | CN-E2E-09 | SEED-BASIC | UC02 | Alta |
| TC-E2E-10 | CN-E2E-10 | SEED-ROLE-WITH-USERS | UC04 | Alta |
| TC-E2E-13 | CN-E2E-13 | SEED-ESCREVENTE | UC06 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
