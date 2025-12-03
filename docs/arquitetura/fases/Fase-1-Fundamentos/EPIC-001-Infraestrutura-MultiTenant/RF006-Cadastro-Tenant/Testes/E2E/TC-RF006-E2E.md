# Casos de Teste E2E - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**CN Relacionado:** CN-RF006-E2E
**MT Relacionado:** MT-RF006-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 5 | TC-E2E-01 a TC-E2E-05 |
| Fluxos Criticos | 3 | TC-E2E-06 a TC-E2E-08 |
| Integracao | 3 | TC-E2E-09 a TC-E2E-11 |
| Seguranca | 1 | TC-E2E-12 |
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

**Ambiente:** Staging/Test (banco real, nao mockado)

---

## Happy Path

### TC-E2E-01 - Listar tenants cadastrados

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-TENANTS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Pre-condicoes
- Ambiente de teste disponivel
- Super Admin cadastrado e logado
- Pelo menos 3 tenants no banco

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login como Super Admin | super@admin.com / Admin@123 | Autenticado |
| 2 | Navegar para /admin/tenants | - | Pagina carrega |
| 3 | Aguardar tabela | - | Tabela visivel |
| 4 | Contar linhas da tabela | - | >= 3 linhas |
| 5 | Verificar colunas | - | 6 colunas visiveis |

#### Codigo Cypress

```typescript
describe('RF006 - Listagem de Tenants E2E', () => {
  beforeEach(() => {
    cy.login('super@admin.com', 'Admin@123');
  });

  it('TC-E2E-01: deve listar tenants cadastrados', () => {
    // Navegar para listagem
    cy.visit('/admin/tenants');

    // Aguardar carregamento
    cy.get('[data-testid="tenants-table"]').should('be.visible');

    // Verificar colunas
    cy.get('thead th').should('have.length', 6);
    cy.contains('th', 'CNS').should('be.visible');
    cy.contains('th', 'Razao Social').should('be.visible');
    cy.contains('th', 'CNPJ').should('be.visible');
    cy.contains('th', 'Plano').should('be.visible');
    cy.contains('th', 'Status').should('be.visible');
    cy.contains('th', 'Data Cadastro').should('be.visible');

    // Verificar dados
    cy.get('tbody tr').should('have.length.at.least', 3);

    // Verificar CNPJ formatado
    cy.get('tbody tr').first().within(() => {
      cy.get('td').eq(2).invoke('text').should('match', /\d{2}\.\d{3}\.\d{3}\/\d{4}-\d{2}/);
    });

    // Verificar badge de status
    cy.get('[data-testid="status-badge"]').first().should('be.visible');
  });
});
```

#### Criterios de Aprovacao
- [ ] Tabela carregada com dados
- [ ] Minimo 3 tenants listados
- [ ] CNPJ formatado corretamente
- [ ] Badges de status visiveis
- [ ] Tempo total < 10 segundos

---

### TC-E2E-02 - Criar novo tenant completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-FORM-VALID |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Criar Tenant E2E', () => {
  beforeEach(() => {
    cy.login('super@admin.com', 'Admin@123');
  });

  it('TC-E2E-02: deve criar novo tenant completo', () => {
    const tenantData = {
      cnpj: '12345678000101',
      razaoSocial: `Cartorio E2E ${Date.now()}`,
      cns: `CNS-E2E-${Date.now()}`,
      email: `admin${Date.now()}@cartorioe2e.com.br`,
      cep: '01310100',
      numero: '1000',
      plano: 'PROFESSIONAL'
    };

    // Navegar para formulario
    cy.visit('/admin/tenants');
    cy.get('[data-testid="new-tenant-button"]').click();

    // Preencher CNPJ
    cy.get('[data-testid="cnpj-input"]').type(tenantData.cnpj);

    // Aguardar validacao
    cy.get('[data-testid="cnpj-input"]').should('not.have.attr', 'aria-invalid', 'true');

    // Preencher dados cadastrais
    cy.get('[data-testid="razao-social-input"]').type(tenantData.razaoSocial);
    cy.get('[data-testid="cns-input"]').type(tenantData.cns);
    cy.get('[data-testid="email-input"]').type(tenantData.email);

    // Preencher CEP e aguardar preenchimento automatico
    cy.get('[data-testid="cep-input"]').type(tenantData.cep);
    cy.get('[data-testid="logradouro-input"]').should('not.have.value', '');

    // Preencher numero
    cy.get('[data-testid="numero-input"]').type(tenantData.numero);

    // Selecionar plano
    cy.get('[data-testid="plano-select"]').select(tenantData.plano);

    // Verificar limites exibidos
    cy.contains('Storage: 500 GB').should('be.visible');
    cy.contains('Usuarios: 20').should('be.visible');

    // Salvar
    cy.get('[data-testid="save-button"]').click();

    // Aguardar sucesso
    cy.get('[data-testid="toast-success"]', { timeout: 10000 })
      .should('contain', 'Tenant criado com sucesso');

    // Verificar redirecionamento
    cy.url().should('include', '/admin/tenants');

    // Verificar tenant na lista
    cy.contains(tenantData.razaoSocial).should('be.visible');

    // Verificar no banco
    cy.dbQuery(`
      SELECT * FROM tenants
      WHERE cns = '${tenantData.cns}'
    `).then((result) => {
      expect(result.rows).to.have.length(1);
      expect(result.rows[0].status).to.equal('PENDING');
      expect(result.rows[0].max_storage).to.equal(500);
      expect(result.rows[0].max_users).to.equal(20);
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Tenant criado no banco
- [ ] Status PENDING
- [ ] Limites corretos aplicados
- [ ] Email de ativacao enviado
- [ ] Toast de sucesso exibido
- [ ] Tenant aparece na listagem

---

### TC-E2E-03 - Visualizar detalhes de tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Visualizar Tenant E2E', () => {
  it('TC-E2E-03: deve visualizar detalhes completos', () => {
    cy.login('super@admin.com', 'Admin@123');
    cy.visit('/admin/tenants');

    // Clicar no primeiro tenant
    cy.get('[data-testid="view-button"]').first().click();

    // Aguardar carregamento
    cy.get('[data-testid="tenant-details"]').should('be.visible');

    // Verificar secoes
    cy.contains('h3', 'Identificacao').should('be.visible');
    cy.contains('h3', 'Contato').should('be.visible');
    cy.contains('h3', 'Endereco').should('be.visible');
    cy.contains('h3', 'Plano').should('be.visible');
    cy.contains('h3', 'Uso Atual').should('be.visible');

    // Verificar dados
    cy.get('[data-testid="tenant-cns"]').should('not.be.empty');
    cy.get('[data-testid="tenant-cnpj"]').invoke('text').should('match', /\d{2}\.\d{3}\.\d{3}\/\d{4}-\d{2}/);
    cy.get('[data-testid="tenant-email"]').should('not.be.empty');

    // Verificar badge de status
    cy.get('[data-testid="status-badge"]').should('be.visible');

    // Verificar progress bars
    cy.get('[data-testid="storage-progress"]').should('be.visible');
    cy.get('[data-testid="users-progress"]').should('be.visible');

    // Verificar botoes de acao
    cy.get('[data-testid="edit-button"]').should('be.visible');
  });
});
```

#### Criterios de Aprovacao
- [ ] Todas as secoes visiveis
- [ ] Dados completos exibidos
- [ ] CNPJ formatado
- [ ] Progress bars funcionando
- [ ] Botoes de acao corretos

---

### TC-E2E-04 - Editar dados de tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Editar Tenant E2E', () => {
  it('TC-E2E-04: deve editar dados do tenant', () => {
    cy.login('super@admin.com', 'Admin@123');

    // Navegar para visualizacao
    cy.visit('/admin/tenants');
    cy.get('[data-testid="view-button"]').first().click();

    // Armazenar ID do tenant
    cy.url().then((url) => {
      const tenantId = url.split('/').pop();

      // Clicar em Editar
      cy.get('[data-testid="edit-button"]').click();

      // Aguardar formulario
      cy.get('[data-testid="tenant-form"]').should('be.visible');

      // Verificar campos bloqueados
      cy.get('[data-testid="cnpj-input"]').should('be.disabled');
      cy.get('[data-testid="cns-input"]').should('be.disabled');

      // Editar dados
      const novaRazaoSocial = `Razao Atualizada ${Date.now()}`;
      cy.get('[data-testid="razao-social-input"]').clear().type(novaRazaoSocial);
      cy.get('[data-testid="plano-select"]').select('ENTERPRISE');

      // Verificar novos limites
      cy.contains('Ilimitado').should('be.visible');

      // Salvar
      cy.get('[data-testid="save-button"]').click();

      // Aguardar sucesso
      cy.get('[data-testid="toast-success"]')
        .should('contain', 'Tenant atualizado');

      // Verificar no banco
      cy.dbQuery(`
        SELECT razao_social, plano, max_storage, max_users
        FROM tenants
        WHERE id = '${tenantId}'
      `).then((result) => {
        expect(result.rows[0].razao_social).to.equal(novaRazaoSocial);
        expect(result.rows[0].plano).to.equal('ENTERPRISE');
        expect(result.rows[0].max_storage).to.be.null; // Ilimitado
        expect(result.rows[0].max_users).to.be.null; // Ilimitado
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Campos CNPJ e CNS bloqueados
- [ ] Edicao bem-sucedida
- [ ] Dados atualizados no banco
- [ ] Novos limites aplicados
- [ ] Log de auditoria registrado

---

### TC-E2E-05 - Ativar tenant via token

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-05 |
| **Cenario** | CN-E2E-05 |
| **Massa** | MT-E2E-TENANT-PENDING |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Ativar Tenant E2E', () => {
  it('TC-E2E-05: deve ativar tenant via token', () => {
    // Buscar token de ativacao no banco
    cy.dbQuery(`
      SELECT id, activation_token
      FROM tenants
      WHERE status = 'PENDING'
      LIMIT 1
    `).then((result) => {
      expect(result.rows).to.have.length.at.least(1);

      const tenantId = result.rows[0].id;
      const token = result.rows[0].activation_token;

      // Acessar URL de ativacao
      cy.visit(`/tenants/activate/${token}`);

      // Aguardar validacao do token
      cy.get('[data-testid="activation-form"]', { timeout: 5000 })
        .should('be.visible');

      // Preencher senha
      cy.get('[data-testid="password-input"]').type('Admin@123');
      cy.get('[data-testid="password-confirmation-input"]').type('Admin@123');

      // Aceitar termos
      cy.get('[data-testid="accept-terms-checkbox"]').check();

      // Ativar
      cy.get('[data-testid="activate-button"]').click();

      // Aguardar sucesso
      cy.get('[data-testid="toast-success"]', { timeout: 10000 })
        .should('contain', 'Conta ativada com sucesso');

      // Verificar redirecionamento
      cy.url().should('include', '/login');

      // Verificar no banco
      cy.dbQuery(`
        SELECT status, activation_token
        FROM tenants
        WHERE id = '${tenantId}'
      `).then((statusResult) => {
        expect(statusResult.rows[0].status).to.equal('ACTIVE');
        expect(statusResult.rows[0].activation_token).to.be.null; // Token invalidado
      });

      // Verificar usuario criado
      cy.dbQuery(`
        SELECT * FROM users
        WHERE tenant_id = '${tenantId}'
        AND roles @> '["Admin"]'
      `).then((userResult) => {
        expect(userResult.rows).to.have.length(1);
        expect(userResult.rows[0].status).to.equal('ATIVO');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Token validado
- [ ] Senha aceita
- [ ] Tenant ativado (status=ACTIVE)
- [ ] Usuario Admin criado
- [ ] Token invalidado
- [ ] Redirecionamento para login

---

## Fluxos Criticos

### TC-E2E-06 - Reenviar email de ativacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-TENANT-PENDING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Reenviar Email E2E', () => {
  it('TC-E2E-06: deve reenviar email de ativacao', () => {
    cy.login('super@admin.com', 'Admin@123');

    // Buscar tenant PENDING
    cy.dbQuery(`
      SELECT id, activation_token
      FROM tenants
      WHERE status = 'PENDING'
      LIMIT 1
    `).then((result) => {
      const tenantId = result.rows[0].id;
      const oldToken = result.rows[0].activation_token;

      // Acessar visualizacao do tenant
      cy.visit(`/admin/tenants/${tenantId}`);

      // Verificar botao visivel
      cy.get('[data-testid="resend-email-button"]').should('be.visible');

      // Clicar em reenviar
      cy.get('[data-testid="resend-email-button"]').click();

      // Confirmar modal
      cy.get('[data-testid="confirm-resend"]').click();

      // Aguardar sucesso
      cy.get('[data-testid="toast-success"]')
        .should('contain', 'Email reenviado com sucesso');

      // Verificar novo token no banco
      cy.dbQuery(`
        SELECT activation_token
        FROM tenants
        WHERE id = '${tenantId}'
      `).then((newResult) => {
        expect(newResult.rows[0].activation_token).to.not.equal(oldToken);
        expect(newResult.rows[0].activation_token).to.not.be.null;
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Botao visivel apenas para PENDING
- [ ] Novo token gerado
- [ ] Token anterior invalidado
- [ ] Email enviado
- [ ] Toast de sucesso

---

### TC-E2E-07 - Validacao de CNPJ duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Validacao CNPJ Duplicado E2E', () => {
  it('TC-E2E-07: deve bloquear CNPJ duplicado', () => {
    cy.login('super@admin.com', 'Admin@123');

    // Buscar CNPJ existente
    cy.dbQuery(`
      SELECT cnpj FROM tenants LIMIT 1
    `).then((result) => {
      const cnpjExistente = result.rows[0].cnpj;

      // Tentar criar tenant com CNPJ duplicado
      cy.visit('/admin/tenants/new');

      cy.get('[data-testid="cnpj-input"]').type(cnpjExistente);
      cy.get('[data-testid="razao-social-input"]').type('Teste Duplicado');
      cy.get('[data-testid="cns-input"]').type(`CNS-${Date.now()}`);
      cy.get('[data-testid="email-input"]').type('teste@teste.com');
      cy.get('[data-testid="plano-select"]').select('BASIC');

      cy.get('[data-testid="save-button"]').click();

      // Verificar erro
      cy.get('[data-testid="toast-error"]')
        .should('contain', 'CNPJ ja cadastrado');

      // Verificar campo destacado
      cy.get('[data-testid="cnpj-input"]')
        .should('have.attr', 'aria-invalid', 'true');

      // Verificar que nao foi criado
      cy.dbQuery(`
        SELECT COUNT(*) as count
        FROM tenants
        WHERE razao_social = 'Teste Duplicado'
      `).then((countResult) => {
        expect(parseInt(countResult.rows[0].count)).to.equal(0);
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro 409 retornado
- [ ] Mensagem clara exibida
- [ ] Campo CNPJ destacado
- [ ] Tenant nao criado no banco

---

### TC-E2E-08 - Bloqueio de downgrade com uso excedente

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-08 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-TENANT-PROF-HIGH-USAGE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Downgrade Bloqueado E2E', () => {
  it('TC-E2E-08: deve bloquear downgrade com uso excedente', () => {
    cy.login('super@admin.com', 'Admin@123');

    // Buscar tenant com uso alto
    cy.dbQuery(`
      SELECT id FROM tenants
      WHERE plano = 'PROFESSIONAL'
      AND users_count >= 10
      LIMIT 1
    `).then((result) => {
      const tenantId = result.rows[0].id;

      // Acessar edicao
      cy.visit(`/admin/tenants/${tenantId}/edit`);

      // Tentar downgrade
      cy.get('[data-testid="plano-select"]').select('BASIC');

      cy.get('[data-testid="save-button"]').click();

      // Verificar erro
      cy.get('[data-testid="toast-error"]', { timeout: 5000 })
        .should('contain', 'Uso atual')
        .and('contain', 'excede limite');

      // Verificar que plano nao foi alterado
      cy.dbQuery(`
        SELECT plano FROM tenants WHERE id = '${tenantId}'
      `).then((planoResult) => {
        expect(planoResult.rows[0].plano).to.equal('PROFESSIONAL');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Erro 400 retornado
- [ ] Mensagem explicativa
- [ ] Plano nao alterado
- [ ] Sugestao de acao exibida

---

## Integracao

### TC-E2E-09 - Fluxo completo: Criar -> Ativar -> Login

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-10 |
| **Massa** | MT-E2E-FORM-VALID |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 60s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Fluxo Completo E2E', () => {
  it('TC-E2E-09: Criar -> Ativar -> Login', () => {
    const timestamp = Date.now();
    const email = `admin${timestamp}@teste.com.br`;
    const cns = `CNS-${timestamp}`;
    const senha = 'Admin@123';

    let tenantId, activationToken;

    // PASSO 1: Super Admin cria tenant
    cy.login('super@admin.com', 'Admin@123');
    cy.visit('/admin/tenants/new');

    cy.get('[data-testid="cnpj-input"]').type('12345678000101');
    cy.get('[data-testid="razao-social-input"]').type('Cartorio Completo');
    cy.get('[data-testid="cns-input"]').type(cns);
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="cep-input"]').type('01310100');
    cy.get('[data-testid="numero-input"]').type('1000');
    cy.get('[data-testid="plano-select"]').select('BASIC');

    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]', { timeout: 10000 }).should('be.visible');

    // PASSO 2: Buscar token de ativacao
    cy.dbQuery(`
      SELECT id, activation_token
      FROM tenants
      WHERE cns = '${cns}'
    `).then((result) => {
      tenantId = result.rows[0].id;
      activationToken = result.rows[0].activation_token;

      expect(result.rows[0]).to.exist;

      // PASSO 3: Ativar tenant
      cy.logout();
      cy.visit(`/tenants/activate/${activationToken}`);

      cy.get('[data-testid="password-input"]').type(senha);
      cy.get('[data-testid="password-confirmation-input"]').type(senha);
      cy.get('[data-testid="accept-terms-checkbox"]').check();
      cy.get('[data-testid="activate-button"]').click();

      cy.get('[data-testid="toast-success"]', { timeout: 10000 }).should('be.visible');

      // PASSO 4: Fazer login com usuario criado
      cy.url().should('include', '/login');
      cy.get('[data-testid="email-input"]').type(email);
      cy.get('[data-testid="password-input"]').type(senha);
      cy.get('[data-testid="login-button"]').click();

      // Verificar sucesso do login
      cy.url().should('include', '/dashboard');
      cy.contains('Bem-vindo').should('be.visible');

      // PASSO 5: Verificacoes finais no banco
      cy.dbQuery(`
        SELECT status FROM tenants WHERE id = '${tenantId}'
      `).then((statusResult) => {
        expect(statusResult.rows[0].status).to.equal('ACTIVE');
      });

      cy.dbQuery(`
        SELECT * FROM users
        WHERE tenant_id = '${tenantId}'
        AND email = '${email}'
      `).then((userResult) => {
        expect(userResult.rows).to.have.length(1);
        expect(userResult.rows[0].roles).to.include('Admin');
      });
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Tenant criado com status PENDING
- [ ] Token gerado
- [ ] Ativacao bem-sucedida
- [ ] Status alterado para ACTIVE
- [ ] Usuario Admin criado
- [ ] Login funciona
- [ ] Fluxo completo sem erros

---

### TC-E2E-10 - Persistencia de limites por plano

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-11 |
| **Massa** | MT-E2E-TENANT-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 30s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Limites por Plano E2E', () => {
  it('TC-E2E-10: deve aplicar limites corretos', () => {
    cy.login('super@admin.com', 'Admin@123');

    const cns = `CNS-LIMITES-${Date.now()}`;

    // Criar com BASIC
    cy.visit('/admin/tenants/new');
    cy.get('[data-testid="cnpj-input"]').type('12345678000101');
    cy.get('[data-testid="razao-social-input"]').type('Teste Limites');
    cy.get('[data-testid="cns-input"]').type(cns);
    cy.get('[data-testid="email-input"]').type('teste@limites.com');
    cy.get('[data-testid="plano-select"]').select('BASIC');
    cy.get('[data-testid="save-button"]').click();

    cy.get('[data-testid="toast-success"]', { timeout: 10000 }).should('be.visible');

    // Verificar limites BASIC
    cy.dbQuery(`SELECT id, max_storage, max_users FROM tenants WHERE cns = '${cns}'`)
      .then((result) => {
        expect(result.rows[0].max_storage).to.equal(100);
        expect(result.rows[0].max_users).to.equal(5);

        const tenantId = result.rows[0].id;

        // Editar para PROFESSIONAL
        cy.visit(`/admin/tenants/${tenantId}/edit`);
        cy.get('[data-testid="plano-select"]').select('PROFESSIONAL');
        cy.get('[data-testid="save-button"]').click();

        cy.get('[data-testid="toast-success"]').should('be.visible');

        // Verificar limites PROFESSIONAL
        cy.dbQuery(`SELECT max_storage, max_users FROM tenants WHERE id = '${tenantId}'`)
          .then((profResult) => {
            expect(profResult.rows[0].max_storage).to.equal(500);
            expect(profResult.rows[0].max_users).to.equal(20);

            // Editar para ENTERPRISE
            cy.visit(`/admin/tenants/${tenantId}/edit`);
            cy.get('[data-testid="plano-select"]').select('ENTERPRISE');
            cy.get('[data-testid="save-button"]').click();

            cy.get('[data-testid="toast-success"]').should('be.visible');

            // Verificar limites ENTERPRISE (ilimitados)
            cy.dbQuery(`SELECT max_storage, max_users FROM tenants WHERE id = '${tenantId}'`)
              .then((entResult) => {
                expect(entResult.rows[0].max_storage).to.be.null;
                expect(entResult.rows[0].max_users).to.be.null;
              });
          });
      });
  });
});
```

#### Criterios de Aprovacao
- [ ] Limites BASIC: 100GB, 5 usuarios
- [ ] Limites PROFESSIONAL: 500GB, 20 usuarios
- [ ] Limites ENTERPRISE: NULL (ilimitado)
- [ ] Atualizacao automatica ao trocar plano

---

### TC-E2E-11 - Busca de CEP integrada

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-12 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Busca CEP E2E', () => {
  it('TC-E2E-11: deve buscar e preencher endereco', () => {
    cy.login('super@admin.com', 'Admin@123');
    cy.visit('/admin/tenants/new');

    // Interceptar requisicao de CEP
    cy.intercept('GET', '/admin/cep/*').as('getCep');

    // Preencher CEP
    cy.get('[data-testid="cep-input"]').type('01310100');
    cy.get('[data-testid="cep-input"]').blur();

    // Aguardar requisicao
    cy.wait('@getCep').its('response.statusCode').should('eq', 200);

    // Verificar preenchimento
    cy.get('[data-testid="logradouro-input"]').should('have.value', 'Avenida Paulista');
    cy.get('[data-testid="bairro-input"]').should('have.value', 'Bela Vista');
    cy.get('[data-testid="cidade-input"]').should('have.value', 'Sao Paulo');
    cy.get('[data-testid="uf-select"]').should('have.value', 'SP');

    // Campos numero e complemento vazios
    cy.get('[data-testid="numero-input"]').should('have.value', '');
    cy.get('[data-testid="complemento-input"]').should('have.value', '');
  });
});
```

#### Criterios de Aprovacao
- [ ] Requisicao enviada ao completar CEP
- [ ] Endereco preenchido automaticamente
- [ ] Numero e complemento vazios
- [ ] Integracao com ViaCEP funcionando

---

### TC-E2E-12 - Apenas Super Admin pode criar tenants

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-12 |
| **Cenario** | CN-E2E-13 |
| **Massa** | MT-E2E-USER-COMUM |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF006 - Seguranca E2E', () => {
  it('TC-E2E-12: apenas Super Admin pode criar', () => {
    // Login como usuario comum
    cy.login('user@comum.com', 'User@123');

    // Verificar menu nao visivel
    cy.get('[data-testid="nav-menu"]').within(() => {
      cy.contains('Cartorios').should('not.exist');
    });

    // Tentar acessar URL diretamente
    cy.visit('/admin/tenants', { failOnStatusCode: false });

    // Verificar redirect ou 403
    cy.url().should('not.include', '/admin/tenants');

    // Tentar POST direto
    cy.request({
      method: 'POST',
      url: '/api/admin/tenants',
      failOnStatusCode: false,
      body: {
        cnpj: '12345678000101',
        razao_social: 'Teste',
        cns: 'CNS123'
      }
    }).then((response) => {
      expect(response.status).to.equal(403);
      expect(response.body.message).to.contain('Acesso negado');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Menu nao visivel para usuarios comuns
- [ ] Acesso a rota bloqueado
- [ ] POST retorna 403
- [ ] Log de seguranca registrado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-TENANTS | - | UC01 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-FORM-VALID | RN-006.1, RN-006.2, RN-006.4 | UC02 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-TENANT-01 | - | UC03 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-TENANT-01 | RN-006.4 | UC04 |
| TC-E2E-05 | CN-E2E-05 | MT-E2E-TENANT-PENDING | - | UC05 |
| TC-E2E-06 | CN-E2E-06 | MT-E2E-TENANT-PENDING | RN-006.3 | UC06 |
| TC-E2E-07 | CN-E2E-07 | MT-E2E-TENANT-01 | RN-006.1 | UC02 |
| TC-E2E-08 | CN-E2E-09 | MT-E2E-TENANT-PROF-HIGH-USAGE | RN-006.4 | UC04 |
| TC-E2E-09 | CN-E2E-10 | MT-E2E-FORM-VALID | RN-006.1, RN-006.2, RN-006.3 | UC02, UC05 |
| TC-E2E-10 | CN-E2E-11 | MT-E2E-TENANT-01 | RN-006.4 | UC02, UC04 |
| TC-E2E-11 | CN-E2E-12 | N/A | - | UC02 |
| TC-E2E-12 | CN-E2E-13 | MT-E2E-USER-COMUM | - | UC02 |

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
| TC-E2E-10 | - | - | - |
| TC-E2E-11 | - | - | - |
| TC-E2E-12 | - | - | - |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
