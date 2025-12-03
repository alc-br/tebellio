# Cenários de Teste E2E - RF050

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Categoria:** End-to-End Tests (Cypress)
**Status:** Em Desenvolvimento

---

## Índice de Cenários

| ID | Cenário | Prioridade | Complexidade |
|----|---------|------------|--------------|
| CN-E2E-001 | Verificar que ações geram logs automaticamente | Crítica | Média |
| CN-E2E-002 | Validar log de criação de livro | Alta | Média |
| CN-E2E-003 | Validar log de atualização de livro | Alta | Média |
| CN-E2E-004 | Validar log de exclusão de ato | Alta | Média |
| CN-E2E-005 | Validar log de login bem-sucedido | Alta | Baixa |
| CN-E2E-006 | Validar log de login falho | Alta | Baixa |
| CN-E2E-007 | Validar log de logout | Média | Baixa |
| CN-E2E-008 | Verificar acesso negado gera log DENIED | Alta | Média |
| CN-E2E-009 | Verificar tentativa cross-tenant gera log | Alta | Alta |
| CN-E2E-010 | Consultar e visualizar logs de auditoria | Alta | Média |
| CN-E2E-011 | Filtrar logs por período funciona ponta-a-ponta | Alta | Média |
| CN-E2E-012 | Filtrar logs por usuário funciona ponta-a-ponta | Média | Média |
| CN-E2E-013 | Visualizar detalhes completos de um log | Alta | Média |
| CN-E2E-014 | Visualizar diff de alterações | Alta | Alta |
| CN-E2E-015 | Visualizar timeline completa de recurso | Alta | Alta |
| CN-E2E-016 | Verificar que hash chain está íntegro | Alta | Alta |
| CN-E2E-017 | Exportar logs para CSV funciona | Média | Média |
| CN-E2E-018 | Validar isolamento de tenant nos logs | Crítica | Alta |
| CN-E2E-019 | Fluxo completo: Criar → Editar → Ver Auditoria | Alta | Alta |
| CN-E2E-020 | Performance: Carregar 1000 logs rapidamente | Média | Baixa |

---

## CN-E2E-001: Verificar que Ações Geram Logs Automaticamente

### Descrição
Verificar que todas as ações do usuário no sistema geram automaticamente logs de auditoria, sem necessidade de intervenção manual.

### Pré-condições
- Usuário logado como Admin
- Sistema de auditoria ativo
- Banco de dados limpo (sem logs anteriores)

### Passos do Teste

1. **Login no sistema**
   ```typescript
   cy.login('admin@example.com', 'senha123');
   ```

2. **Criar um novo livro**
   ```typescript
   cy.visit('/livros');
   cy.get('[data-cy="btn-novo-livro"]').click();
   cy.get('[data-cy="input-nome"]').type('Livro de Teste E2E');
   cy.get('[data-cy="input-numero"]').type('999');
   cy.get('[data-cy="btn-salvar"]').click();
   cy.contains('Livro criado com sucesso').should('be.visible');
   ```

3. **Verificar log foi criado**
   ```typescript
   cy.visit('/auditoria');
   cy.contains('CREATE').should('be.visible');
   cy.contains('livro').should('be.visible');
   cy.contains('Livro de Teste E2E').should('be.visible');
   ```

4. **Atualizar o livro**
   ```typescript
   cy.visit('/livros');
   cy.contains('Livro de Teste E2E').click();
   cy.get('[data-cy="btn-editar"]').click();
   cy.get('[data-cy="input-nome"]').clear().type('Livro de Teste E2E - Editado');
   cy.get('[data-cy="btn-salvar"]').click();
   ```

5. **Verificar log de UPDATE foi criado**
   ```typescript
   cy.visit('/auditoria');
   cy.contains('UPDATE').should('be.visible');
   cy.contains('Livro de Teste E2E - Editado').should('be.visible');
   ```

### Resultado Esperado
- Cada ação (CREATE, UPDATE) gerou um log correspondente
- Logs aparecem na lista de auditoria imediatamente
- Informações corretas em cada log (usuário, timestamp, recurso)

### Critérios de Aceite
- [ ] Log de CREATE existe
- [ ] Log de UPDATE existe
- [ ] Timestamp está correto (dentro de ±5 segundos)
- [ ] Usuário logado está identificado nos logs
- [ ] Campos old_values e new_values preenchidos

---

## CN-E2E-002: Validar Log de Criação de Livro

### Descrição
Verificar que a criação de um livro gera um log completo com todas as informações necessárias.

### Passos do Teste

1. **Criar livro com dados completos**
   ```typescript
   cy.login('admin@example.com', 'senha123');
   cy.visit('/livros/novo');

   cy.get('[data-cy="input-nome"]').type('Livro de Notas 2025');
   cy.get('[data-cy="input-numero"]').type('1');
   cy.get('[data-cy="select-status"]').select('ABERTO');
   cy.get('[data-cy="input-data-abertura"]').type('2025-01-01');
   cy.get('[data-cy="btn-salvar"]').click();

   // Capturar ID do livro criado
   cy.url().should('include', '/livros/');
   cy.url().then((url) => {
     const livroId = url.split('/').pop();
     cy.wrap(livroId).as('livroId');
   });
   ```

2. **Acessar log de auditoria via API**
   ```typescript
   cy.get('@livroId').then((livroId) => {
     cy.request({
       method: 'GET',
       url: '/api/audit-logs',
       qs: {
         resource_type: 'livro',
         resource_id: livroId,
         action: 'CREATE',
       },
       headers: {
         Authorization: `Bearer ${Cypress.env('authToken')}`,
       },
     }).then((response) => {
       expect(response.status).to.eq(200);
       expect(response.body.data).to.have.length(1);

       const log = response.body.data[0];

       // Validações
       expect(log.action).to.eq('CREATE');
       expect(log.resource_type).to.eq('livro');
       expect(log.resource_id).to.eq(livroId);
       expect(log.status).to.eq('SUCCESS');
       expect(log.user.email).to.eq('admin@example.com');

       // Validar new_values
       expect(log.new_values).to.deep.include({
         nome: 'Livro de Notas 2025',
         numero: 1,
         status: 'ABERTO',
         data_abertura: '2025-01-01',
       });

       // old_values deve ser null para CREATE
       expect(log.old_values).to.be.null;

       // Hash deve existir e ter formato correto
       expect(log.hash).to.match(/^[a-f0-9]{64}$/);
     });
   });
   ```

3. **Verificar log na UI**
   ```typescript
   cy.visit('/auditoria');
   cy.get('[data-cy="audit-log-row"]').first().click();

   // Verificar drawer de detalhes
   cy.get('[data-cy="log-detail-action"]').should('contain', 'CREATE');
   cy.get('[data-cy="log-detail-resource"]').should('contain', 'livro');
   cy.get('[data-cy="log-detail-status"]').should('contain', 'SUCCESS');
   cy.get('[data-cy="log-detail-new-values"]').should('contain', 'Livro de Notas 2025');
   ```

### Resultado Esperado
- Log criado automaticamente
- Todos os campos preenchidos corretamente
- new_values contém dados do livro criado
- old_values é null
- Hash calculado e presente

### Critérios de Aceite
- [ ] Log existe no banco
- [ ] action = 'CREATE'
- [ ] new_values preenchido
- [ ] old_values = null
- [ ] Hash válido (64 chars hexadecimal)
- [ ] Timestamp correto
- [ ] IP capturado

---

## CN-E2E-003: Validar Log de Atualização de Livro

### Descrição
Verificar que a atualização de um livro gera log com diff correto (old_values e new_values).

### Passos do Teste

1. **Criar livro inicial**
   ```typescript
   cy.createLivro({
     nome: 'Livro Original',
     numero: 1,
     status: 'ABERTO',
   }).as('livroId');
   ```

2. **Atualizar o livro**
   ```typescript
   cy.get('@livroId').then((livroId) => {
     cy.visit(`/livros/${livroId}/editar`);

     cy.get('[data-cy="input-nome"]').clear().type('Livro Modificado');
     cy.get('[data-cy="select-status"]').select('ENCERRADO');
     cy.get('[data-cy="input-data-encerramento"]').type('2025-12-01');

     cy.get('[data-cy="btn-salvar"]').click();
     cy.contains('Livro atualizado com sucesso').should('be.visible');
   });
   ```

3. **Verificar log de UPDATE**
   ```typescript
   cy.get('@livroId').then((livroId) => {
     cy.request({
       method: 'GET',
       url: '/api/audit-logs',
       qs: {
         resource_type: 'livro',
         resource_id: livroId,
         action: 'UPDATE',
       },
     }).then((response) => {
       const log = response.body.data[0];

       expect(log.action).to.eq('UPDATE');
       expect(log.status).to.eq('SUCCESS');

       // Validar old_values
       expect(log.old_values).to.deep.include({
         nome: 'Livro Original',
         status: 'ABERTO',
         data_encerramento: null,
       });

       // Validar new_values
       expect(log.new_values).to.deep.include({
         nome: 'Livro Modificado',
         status: 'ENCERRADO',
         data_encerramento: '2025-12-01',
       });
     });
   });
   ```

4. **Verificar diff na UI**
   ```typescript
   cy.visit('/auditoria');
   cy.contains('UPDATE').click();

   cy.get('[data-cy="diff-viewer"]').should('be.visible');
   cy.get('[data-cy="diff-field-nome"]').within(() => {
     cy.contains('Livro Original').should('have.class', 'diff-old');
     cy.contains('Livro Modificado').should('have.class', 'diff-new');
   });
   ```

### Resultado Esperado
- Log de UPDATE criado
- old_values contém valores antes da alteração
- new_values contém valores depois da alteração
- Apenas campos alterados aparecem no diff

### Critérios de Aceite
- [ ] Log de UPDATE existe
- [ ] old_values correto
- [ ] new_values correto
- [ ] Diff visual funciona na UI
- [ ] Campos não alterados não aparecem (ou aparecem iguais)

---

## CN-E2E-005: Validar Log de Login Bem-Sucedido

### Descrição
Verificar que um login bem-sucedido gera log de auditoria com informações de sessão.

### Passos do Teste

1. **Fazer logout se estiver logado**
   ```typescript
   cy.clearCookies();
   cy.clearLocalStorage();
   ```

2. **Fazer login**
   ```typescript
   cy.visit('/login');
   cy.get('[data-cy="input-email"]').type('user@example.com');
   cy.get('[data-cy="input-password"]').type('senha123');
   cy.get('[data-cy="btn-login"]').click();

   cy.url().should('include', '/dashboard');
   ```

3. **Verificar log de LOGIN**
   ```typescript
   cy.request({
     method: 'GET',
     url: '/api/audit-logs',
     qs: {
       action: 'LOGIN',
       user_id: Cypress.env('userId'),
     },
   }).then((response) => {
     const log = response.body.data[0];

     expect(log.action).to.eq('LOGIN');
     expect(log.status).to.eq('SUCCESS');
     expect(log.resource_type).to.eq('auth');
     expect(log.session_id).to.exist;
     expect(log.ip_address).to.exist;
     expect(log.user_agent).to.include('Cypress');

     // Validar new_values
     expect(log.new_values).to.have.property('auth_method', 'password');
     expect(log.new_values).to.have.property('device_type');
   });
   ```

4. **Verificar na UI de auditoria**
   ```typescript
   cy.visit('/auditoria');
   cy.contains('LOGIN').should('be.visible');
   cy.contains('user@example.com').should('be.visible');
   ```

### Resultado Esperado
- Log de LOGIN criado
- Session_id gerado e registrado
- IP e user_agent capturados
- Método de autenticação registrado

### Critérios de Aceite
- [ ] Log de LOGIN existe
- [ ] action = 'LOGIN'
- [ ] status = 'SUCCESS'
- [ ] session_id presente
- [ ] IP capturado
- [ ] user_agent capturado
- [ ] Informações de dispositivo extraídas

---

## CN-E2E-006: Validar Log de Login Falho

### Descrição
Verificar que tentativas de login com falha são registradas para auditoria de segurança.

### Passos do Teste

1. **Tentar login com senha incorreta**
   ```typescript
   cy.clearCookies();
   cy.visit('/login');

   cy.get('[data-cy="input-email"]').type('user@example.com');
   cy.get('[data-cy="input-password"]').type('senha_errada');
   cy.get('[data-cy="btn-login"]').click();

   cy.contains('Credenciais inválidas').should('be.visible');
   ```

2. **Verificar log de LOGIN_FAILED**
   ```typescript
   cy.wait(1000); // Aguardar log ser criado

   cy.request({
     method: 'GET',
     url: '/api/audit-logs',
     qs: {
       action: 'LOGIN_FAILED',
     },
   }).then((response) => {
     const log = response.body.data[0];

     expect(log.action).to.eq('LOGIN_FAILED');
     expect(log.status).to.eq('ERROR');
     expect(log.error_message).to.include('Credenciais inválidas');
     expect(log.new_values.failure_reason).to.eq('invalid_password');
     expect(log.new_values.email_attempted).to.eq('user@example.com');
   });
   ```

3. **Verificar incremento de tentativas**
   ```typescript
   // Segunda tentativa falha
   cy.get('[data-cy="input-password"]').clear().type('senha_errada_2');
   cy.get('[data-cy="btn-login"]').click();

   cy.request({
     method: 'GET',
     url: '/api/audit-logs',
     qs: {
       action: 'LOGIN_FAILED',
     },
   }).then((response) => {
     const logs = response.body.data;
     expect(logs).to.have.length.at.least(2);
   });
   ```

### Resultado Esperado
- Cada tentativa falha gera um log
- Motivo da falha registrado
- Email tentado registrado (para análise de padrões)
- IP do atacante registrado

### Critérios de Aceite
- [ ] Log de LOGIN_FAILED existe
- [ ] status = 'ERROR'
- [ ] error_message preenchido
- [ ] failure_reason identificado
- [ ] Email tentado registrado
- [ ] IP capturado

---

## CN-E2E-008: Verificar Acesso Negado Gera Log DENIED

### Descrição
Verificar que tentativas de acesso sem permissão são registradas com status DENIED.

### Pré-condições
- Usuário com role 'USER' (não admin)

### Passos do Teste

1. **Login como usuário comum**
   ```typescript
   cy.login('user@example.com', 'senha123');
   ```

2. **Tentar acessar funcionalidade administrativa**
   ```typescript
   cy.visit('/admin/configuracoes');

   // Deve ser bloqueado
   cy.contains('Acesso negado').should('be.visible');
   ```

3. **Verificar log de ACCESS_DENIED**
   ```typescript
   cy.request({
     method: 'GET',
     url: '/api/audit-logs',
     qs: {
       action: 'READ',
       status: 'DENIED',
     },
   }).then((response) => {
     const log = response.body.data[0];

     expect(log.status).to.eq('DENIED');
     expect(log.error_message).to.include('Acesso negado');
     expect(log.new_values.denial_reason).to.exist;
     expect(log.new_values.permission_required).to.exist;
   });
   ```

4. **Verificar tentativa via API direta**
   ```typescript
   cy.request({
     method: 'DELETE',
     url: '/api/livros/some-id',
     failOnStatusCode: false,
   }).its('status').should('eq', 403);

   // Verificar log
   cy.wait(500);
   cy.request('GET', '/api/audit-logs?action=DELETE&status=DENIED')
     .its('body.data')
     .should('have.length.at.least', 1);
   ```

### Resultado Esperado
- Acesso bloqueado
- Log com status DENIED criado
- Motivo da negação registrado
- Permissão necessária identificada

### Critérios de Aceite
- [ ] status = 'DENIED'
- [ ] error_message presente
- [ ] denial_reason registrado
- [ ] permission_required identificada
- [ ] IP do usuário registrado

---

## CN-E2E-009: Verificar Tentativa Cross-Tenant Gera Log

### Descrição
Verificar que tentativas de acessar dados de outro tenant são bloqueadas e registradas.

### Pré-condições
- Dois tenants diferentes com dados
- Usuário logado no Tenant A

### Passos do Teste

1. **Login no Tenant A**
   ```typescript
   cy.loginAsTenant('tenant-a', 'admin@tenanta.com', 'senha123');
   ```

2. **Obter ID de recurso do Tenant B**
   ```typescript
   // Via seed conhecida ou criação prévia
   const tenantBLivroId = 'known-tenant-b-livro-id';
   ```

3. **Tentar acessar recurso do Tenant B**
   ```typescript
   cy.request({
     method: 'GET',
     url: `/api/livros/${tenantBLivroId}`,
     failOnStatusCode: false,
   }).then((response) => {
     expect(response.status).to.eq(403);
     expect(response.body.error).to.include('cross-tenant');
   });
   ```

4. **Verificar log de violação**
   ```typescript
   cy.request('GET', '/api/audit-logs?status=DENIED').then((response) => {
     const log = response.body.data[0];

     expect(log.status).to.eq('DENIED');
     expect(log.new_values.violation_type).to.eq('cross_tenant_access');
     expect(log.new_values.user_tenant).to.eq('tenant-a');
     expect(log.new_values.resource_tenant).to.eq('tenant-b');
     expect(log.error_message).to.include('cross-tenant');
   });
   ```

### Resultado Esperado
- Acesso bloqueado
- Log de segurança criado
- Tipo de violação identificado (cross_tenant_access)
- Tenants envolvidos registrados

### Critérios de Aceite
- [ ] Acesso bloqueado (403)
- [ ] Log com violation_type registrado
- [ ] user_tenant e resource_tenant identificados
- [ ] Alerta de segurança gerado

---

## CN-E2E-015: Visualizar Timeline Completa de Recurso

### Descrição
Verificar que é possível visualizar o histórico completo de alterações de um recurso na timeline.

### Passos do Teste

1. **Criar recurso e fazer múltiplas alterações**
   ```typescript
   cy.login('admin@example.com', 'senha123');

   // Criar
   cy.createLivro({
     nome: 'Livro Timeline Test',
     status: 'ABERTO',
   }).as('livroId');

   // Alterar 1
   cy.get('@livroId').then((id) => {
     cy.updateLivro(id, { nome: 'Livro Timeline Test - V2' });
   });

   // Alterar 2
   cy.get('@livroId').then((id) => {
     cy.updateLivro(id, { status: 'EM_USO' });
   });

   // Alterar 3
   cy.get('@livroId').then((id) => {
     cy.updateLivro(id, { status: 'ENCERRADO' });
   });
   ```

2. **Acessar timeline do recurso**
   ```typescript
   cy.get('@livroId').then((id) => {
     cy.visit(`/auditoria/recurso/livro/${id}`);

     // Verificar timeline renderizada
     cy.get('[data-cy="timeline-event"]').should('have.length', 4); // 1 CREATE + 3 UPDATE
   });
   ```

3. **Verificar ordem cronológica**
   ```typescript
   cy.get('[data-cy="timeline-event"]').then(($events) => {
     // Mais recente primeiro
     cy.wrap($events[0]).should('contain', 'ENCERRADO');
     cy.wrap($events[1]).should('contain', 'EM_USO');
     cy.wrap($events[2]).should('contain', 'V2');
     cy.wrap($events[3]).should('contain', 'CRIADO');
   });
   ```

4. **Expandir detalhes de um evento**
   ```typescript
   cy.get('[data-cy="timeline-event"]').first().within(() => {
     cy.get('[data-cy="btn-detalhes"]').click();
   });

   cy.get('[data-cy="event-details"]').should('be.visible');
   cy.get('[data-cy="event-hash"]').should('exist');
   cy.get('[data-cy="event-ip"]').should('exist');
   ```

### Resultado Esperado
- Timeline completa do recurso
- Eventos em ordem cronológica descendente
- Informações resumidas de cada alteração
- Possibilidade de expandir para ver detalhes

### Critérios de Aceite
- [ ] Todos os eventos aparecem
- [ ] Ordem cronológica correta (mais recente primeiro)
- [ ] Resumo de cada alteração legível
- [ ] Detalhes expandíveis
- [ ] Usuário identificado em cada evento

---

## CN-E2E-016: Verificar que Hash Chain Está Íntegro

### Descrição
Verificar integridade da cadeia de hash (blockchain-style) via endpoint de verificação.

### Passos do Teste

1. **Gerar múltiplos logs**
   ```typescript
   cy.login('admin@example.com', 'senha123');

   for (let i = 0; i < 10; i++) {
     cy.createLivro({
       nome: `Livro ${i}`,
       numero: i + 1,
     });
   }
   ```

2. **Solicitar verificação de integridade**
   ```typescript
   cy.request({
     method: 'POST',
     url: '/api/audit-logs/verify-chain',
     body: {
       tenant_id: Cypress.env('tenantId'),
       start_date: new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString(),
       end_date: new Date().toISOString(),
     },
   }).then((response) => {
     expect(response.status).to.eq(200);
     expect(response.body.status).to.eq('VALID');
     expect(response.body.all_valid).to.be.true;
     expect(response.body.logs_verified).to.be.greaterThan(10);
     expect(response.body.broken_links).to.be.empty;
   });
   ```

3. **Verificar na UI**
   ```typescript
   cy.visit('/auditoria/integridade');
   cy.get('[data-cy="btn-verificar-chain"]').click();

   cy.contains('Verificando integridade').should('be.visible');
   cy.contains('Chain íntegra', { timeout: 10000 }).should('be.visible');
   cy.get('[data-cy="verification-result"]').should('have.class', 'success');
   ```

### Resultado Esperado
- Verificação de integridade bem-sucedida
- Todos os logs com hash válido
- Chain contínua sem quebras
- UI mostra resultado positivo

### Critérios de Aceite
- [ ] status = 'VALID'
- [ ] all_valid = true
- [ ] broken_links vazio
- [ ] Todos os logs verificados
- [ ] Performance adequada (< 5s para 1000 logs)

---

## CN-E2E-019: Fluxo Completo - Criar → Editar → Ver Auditoria

### Descrição
Teste de integração completo verificando todo o fluxo desde a criação até visualização da auditoria.

### Passos do Teste

```typescript
describe('Fluxo Completo de Auditoria', () => {
  let livroId: string;
  let livroNome: string;

  it('1. Deve fazer login', () => {
    cy.visit('/login');
    cy.get('[data-cy="input-email"]').type('admin@example.com');
    cy.get('[data-cy="input-password"]').type('senha123');
    cy.get('[data-cy="btn-login"]').click();

    cy.url().should('include', '/dashboard');
  });

  it('2. Deve criar um novo livro', () => {
    cy.visit('/livros/novo');

    livroNome = `Livro E2E ${Date.now()}`;
    cy.get('[data-cy="input-nome"]').type(livroNome);
    cy.get('[data-cy="input-numero"]').type('999');
    cy.get('[data-cy="select-status"]').select('ABERTO');
    cy.get('[data-cy="btn-salvar"]').click();

    cy.contains('Livro criado com sucesso').should('be.visible');

    // Capturar ID
    cy.url().then((url) => {
      livroId = url.split('/').pop()!;
    });
  });

  it('3. Deve editar o livro', () => {
    cy.visit(`/livros/${livroId}/editar`);

    cy.get('[data-cy="input-nome"]').clear().type(`${livroNome} - Editado`);
    cy.get('[data-cy="select-status"]').select('EM_USO');
    cy.get('[data-cy="btn-salvar"]').click();

    cy.contains('Livro atualizado com sucesso').should('be.visible');
  });

  it('4. Deve visualizar logs na página de auditoria', () => {
    cy.visit('/auditoria');

    // Filtrar por recurso
    cy.get('[data-cy="filter-resource-type"]').select('livro');
    cy.get('[data-cy="filter-resource-id"]').type(livroId);
    cy.get('[data-cy="btn-aplicar-filtros"]').click();

    // Deve mostrar 2 logs: CREATE e UPDATE
    cy.get('[data-cy="audit-log-row"]').should('have.length', 2);
  });

  it('5. Deve visualizar detalhes do log de criação', () => {
    cy.get('[data-cy="audit-log-row"]').contains('CREATE').click();

    cy.get('[data-cy="log-detail-drawer"]').should('be.visible');
    cy.get('[data-cy="log-detail-action"]').should('contain', 'CREATE');
    cy.get('[data-cy="log-detail-new-values"]').should('contain', livroNome);
    cy.get('[data-cy="log-detail-hash"]').should('exist');
  });

  it('6. Deve visualizar diff do log de atualização', () => {
    cy.get('[data-cy="btn-fechar"]').click();
    cy.get('[data-cy="audit-log-row"]').contains('UPDATE').click();

    cy.get('[data-cy="diff-viewer"]').should('be.visible');
    cy.get('[data-cy="diff-field-nome"]').within(() => {
      cy.contains(livroNome).should('exist'); // Old
      cy.contains(`${livroNome} - Editado`).should('exist'); // New
    });
    cy.get('[data-cy="diff-field-status"]').within(() => {
      cy.contains('ABERTO').should('exist');
      cy.contains('EM_USO').should('exist');
    });
  });

  it('7. Deve visualizar timeline do recurso', () => {
    cy.visit(`/auditoria/recurso/livro/${livroId}`);

    cy.get('[data-cy="timeline-event"]').should('have.length', 2);
    cy.get('[data-cy="timeline-event"]').first().should('contain', 'EM_USO');
    cy.get('[data-cy="timeline-event"]').last().should('contain', 'CRIADO');
  });

  it('8. Deve verificar integridade dos logs', () => {
    cy.request('POST', `/api/audit-logs/${livroId}/verify-integrity`).then(
      (response) => {
        expect(response.body.integrity).to.eq('VALID');
      }
    );
  });
});
```

### Resultado Esperado
- Fluxo completo funciona sem erros
- Logs gerados automaticamente
- Informações corretas em todos os pontos
- UI responsiva e clara

### Critérios de Aceite
- [ ] Login bem-sucedido
- [ ] Livro criado e log gerado
- [ ] Livro editado e log gerado
- [ ] Logs aparecem na auditoria
- [ ] Detalhes corretos
- [ ] Diff funciona
- [ ] Timeline funciona
- [ ] Integridade verificada

---

## Scripts Cypress

```typescript
// cypress.config.ts
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
    env: {
      apiUrl: 'http://localhost:4000',
    },
  },
  video: true,
  screenshotOnRunFailure: true,
  viewportWidth: 1280,
  viewportHeight: 720,
});
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial dos cenários E2E |
