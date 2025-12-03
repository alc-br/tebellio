# Casos de Teste E2E - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**CN Relacionado:** CN-RF053-E2E
**MT Relacionado:** MT-RF053-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Configuracao e Deteccao | 3 | TC-E2E-01 a TC-E2E-03 |
| Alertas e Notificacoes | 2 | TC-E2E-04 a TC-E2E-05 |
| Investigacao e Resolucao | 3 | TC-E2E-06 a TC-E2E-08 |
| Bloqueios e Acoes | 2 | TC-E2E-09 a TC-E2E-10 |
| Integracao Completa | 2 | TC-E2E-11 a TC-E2E-12 |
| **TOTAL** | **12** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 12 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Configuracao e Deteccao

### TC-E2E-01 - Fluxo completo de brute force

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-ADMIN, MT-E2E-USER-TEST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Sistema rodando localmente ou em staging
- Banco de dados limpo para este teste
- Email service configurado (ou mockado)

#### Passos de Execucao (Cypress)

```javascript
describe('TC-E2E-01: Configurar regra e detectar brute force', () => {
  it('Deve criar regra, detectar anomalia e bloquear usuario', () => {
    // 1. Login como admin
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 2. Acessar configuracao de regras
    cy.visit('/seguranca/regras');
    cy.contains('Nova Regra').click();

    // 3. Configurar regra BRUTE_FORCE
    cy.get('[data-testid="tipo-regra"]').select('BRUTE_FORCE');
    cy.get('[data-testid="tentativas-max"]').clear().type('3');
    cy.get('[data-testid="janela-minutos"]').clear().type('2');
    cy.get('[data-testid="acao-automatica"]').select('BLOQUEAR_USUARIO');
    cy.get('[data-testid="duracao-bloqueio"]').clear().type('10');
    cy.contains('Salvar').click();

    // 4. Verificar regra criada
    cy.contains('BRUTE_FORCE').should('be.visible');
    cy.contains('Regra criada com sucesso').should('be.visible');

    // 5. Logout
    cy.logout();

    // 6. Tentar login com senha errada 4 vezes
    for (let i = 0; i < 4; i++) {
      cy.visit('/login');
      cy.get('[data-testid="email"]').type('user@cartorio-a.com.br');
      cy.get('[data-testid="senha"]').type('SenhaErrada123');
      cy.contains('Entrar').click();
      cy.contains('Credenciais invalidas').should('be.visible');
    }

    // 7. Verificar bloqueio na 4a tentativa
    cy.contains('Usuario bloqueado').should('be.visible');

    // 8. Login como admin e verificar anomalia
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/seguranca/anomalias');

    // 9. Verificar anomalia criada
    cy.contains('BRUTE_FORCE').should('be.visible');
    cy.contains('CRITICA').should('be.visible');

    // 10. Verificar banco de dados
    cy.task('queryDB', {
      query: 'SELECT * FROM anomalias WHERE regra = ? ORDER BY created_at DESC LIMIT 1',
      params: ['BRUTE_FORCE']
    }).then((result) => {
      expect(result).to.have.length(1);
      expect(result[0].severidade).to.equal('CRITICA');
      expect(result[0].status).to.equal('ABERTA');
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Regra criada e persistida no banco
- [ ] Anomalia detectada apos 3a tentativa
- [ ] Usuario bloqueado automaticamente
- [ ] Anomalia visivel no dashboard
- [ ] Registro correto no banco de dados

---

### TC-E2E-02 - Detectar mass download

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-DOCUMENTOS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-02: Detectar mass download', () => {
  it('Deve detectar anomalia apos threshold de downloads', () => {
    // Setup: Criar regra MASS_DOWNLOAD (10 docs em 5 min)
    cy.task('seedDB', 'regra-mass-download');
    cy.task('seedDB', '20-documentos');

    // 1. Login como usuario
    cy.login('user@cartorio-a.com.br', 'User@123');

    // 2. Acessar documentos
    cy.visit('/documentos');

    // 3. Baixar 15 documentos
    for (let i = 1; i <= 15; i++) {
      cy.get(`[data-testid="download-doc-${i}"]`).click();
      cy.wait(200); // Pequeno delay entre downloads
    }

    // 4. Verificar que anomalia foi criada (via API)
    cy.request({
      method: 'GET',
      url: '/api/anomalias',
      headers: {
        'Authorization': 'Bearer ' + Cypress.env('token')
      }
    }).then((response) => {
      expect(response.status).to.eq(200);
      const massDownload = response.body.items.find(a => a.regra === 'MASS_DOWNLOAD');
      expect(massDownload).to.exist;
      expect(massDownload.severidade).to.eq('ALTA');
    });

    // 5. Verificar email enviado (mock ou servico real)
    cy.task('checkEmail', {
      to: 'admin@cartorio-a.com.br',
      subject: 'ALERTA',
      contains: 'MASS_DOWNLOAD'
    }).then((emailFound) => {
      expect(emailFound).to.be.true;
    });
  });
});
```

---

### TC-E2E-03 - Isolamento multi-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-08 |
| **Massa** | MT-E2E-TENANT-A, MT-E2E-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-03: Isolamento multi-tenant em anomalias', () => {
  it('Deve isolar anomalias por tenant', () => {
    // 1. Usuario do Tenant A dispara anomalia
    cy.task('dispararAnomalia', { tenant: 'A', regra: 'BRUTE_FORCE' });

    // 2. Usuario do Tenant B dispara anomalia
    cy.task('dispararAnomalia', { tenant: 'B', regra: 'BRUTE_FORCE' });

    // 3. Login como admin do Tenant A
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 4. Acessar anomalias
    cy.visit('/seguranca/anomalias');

    // 5. Verificar que apenas anomalias do Tenant A aparecem
    cy.get('[data-testid="anomalia-row"]').should('have.length', 1);

    // 6. Verificar diretamente no banco
    cy.task('queryDB', {
      query: 'SELECT COUNT(*) as total FROM anomalias WHERE tenant_id = ?',
      params: ['uuid-tenant-a']
    }).then((result) => {
      expect(result[0].total).to.equal(1);
    });

    // 7. Verificar que Tenant B tem sua anomalia separada
    cy.task('queryDB', {
      query: 'SELECT COUNT(*) as total FROM anomalias WHERE tenant_id = ?',
      params: ['uuid-tenant-b']
    }).then((result) => {
      expect(result[0].total).to.equal(1);
    });
  });
});
```

---

## Testes de Alertas e Notificacoes

### TC-E2E-04 - Notificacao push em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-07 |
| **Massa** | MT-E2E-USER-ADMIN, MT-E2E-USER-TEST |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-04: Notificacao push em tempo real', () => {
  it('Deve receber notificacao push ao detectar anomalia', () => {
    // 1. Login como admin
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 2. Abrir dashboard
    cy.visit('/seguranca/dashboard');

    // 3. Conectar ao WebSocket (automatico)
    cy.window().its('websocket').should('exist');

    // 4. Em outra sessao/contexto, disparar anomalia
    cy.task('dispararAnomalia', { regra: 'BRUTE_FORCE' });

    // 5. Verificar que notificacao aparece
    cy.get('[data-testid="notification-push"]', { timeout: 5000 })
      .should('be.visible')
      .and('contain', 'Nova anomalia critica detectada')
      .and('contain', 'BRUTE_FORCE');

    // 6. Verificar badge no menu
    cy.get('[data-testid="menu-badge-anomalias"]')
      .should('be.visible')
      .and('have.text', '1');

    // 7. Clicar na notificacao
    cy.get('[data-testid="notification-push"]').click();

    // 8. Verificar que painel de detalhes abre
    cy.get('[data-testid="anomalia-detalhes"]').should('be.visible');
  });
});
```

---

## Testes de Investigacao e Resolucao

### TC-E2E-06 - Marcar como falso positivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-06 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-ANOMALIA-BRUTE-FORCE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-06: Investigar e marcar falso positivo', () => {
  it('Deve permitir marcar anomalia como falso positivo', () => {
    // Setup: Criar anomalia
    cy.task('seedDB', 'anomalia-brute-force');

    // 1. Login como admin
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // 2. Acessar anomalias
    cy.visit('/seguranca/anomalias');

    // 3. Clicar na primeira anomalia
    cy.get('[data-testid="anomalia-row"]').first().click();

    // 4. Verificar painel de detalhes
    cy.get('[data-testid="anomalia-detalhes"]').should('be.visible');
    cy.contains('Timeline de Eventos').should('be.visible');

    // 5. Clicar em "Falso Positivo"
    cy.contains('Falso Positivo').click();

    // 6. Preencher justificativa
    cy.get('[data-testid="justificativa"]').type('Usuario esqueceu senha, confirmado por telefone');

    // 7. Salvar
    cy.contains('Salvar').click();

    // 8. Verificar mensagem de sucesso
    cy.contains('Anomalia resolvida').should('be.visible');

    // 9. Verificar status no banco
    cy.task('queryDB', {
      query: 'SELECT status, resolucao FROM anomalias WHERE id = ?',
      params: ['uuid-anomalia-1']
    }).then((result) => {
      expect(result[0].status).to.equal('RESOLVIDA');
      expect(JSON.parse(result[0].resolucao).tipo).to.equal('FALSO_POSITIVO');
    });

    // 10. Verificar usuario desbloqueado
    cy.task('queryDB', {
      query: 'SELECT status FROM users WHERE id = ?',
      params: ['uuid-user-test']
    }).then((result) => {
      expect(result[0].status).to.equal('ATIVO');
    });
  });
});
```

---

### TC-E2E-07 - Bloquear usuario apos investigacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-07 |
| **Cenario** | CN-E2E-06 |
| **Massa** | MT-E2E-ANOMALIA-CONFIRMADA |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-07: Bloquear usuario apos confirmacao', () => {
  it('Deve bloquear usuario permanentemente apos confirmar incidente', () => {
    // Setup
    cy.task('seedDB', 'anomalia-confirmada');

    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/seguranca/anomalias');

    // 1. Abrir detalhes
    cy.get('[data-testid="anomalia-row"]').first().click();

    // 2. Confirmar incidente
    cy.contains('Confirmar Incidente').click();

    // 3. Selecionar acao
    cy.get('[data-testid="acao-resolucao"]').select('BLOQUEAR_USUARIO');
    cy.get('[data-testid="duracao"]').select('PERMANENTE');

    // 4. Justificar
    cy.get('[data-testid="justificativa"]').type('Tentativa confirmada de invasao');

    // 5. Modal de confirmacao
    cy.contains('Bloquear Usuario').click();
    cy.get('[data-testid="modal-confirmacao"]').should('be.visible');
    cy.contains('Confirmar Bloqueio').click();

    // 6. Verificar bloqueio
    cy.contains('Usuario bloqueado com sucesso').should('be.visible');

    // 7. Tentar login com usuario bloqueado
    cy.logout();
    cy.visit('/login');
    cy.get('[data-testid="email"]').type('user-atacante@example.com');
    cy.get('[data-testid="senha"]').type('QualquerSenha');
    cy.contains('Entrar').click();

    // 8. Verificar mensagem de bloqueio
    cy.contains('Usuario bloqueado').should('be.visible');
  });
});
```

---

## Testes de Bloqueios e Acoes

### TC-E2E-09 - Bloqueio automatico previne acesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-09 |
| **Cenario** | CN-E2E-09 |
| **Massa** | MT-E2E-USER-TEST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-09: Bloqueio automatico', () => {
  it('Deve bloquear automaticamente e prevenir acesso', () => {
    // Setup: Regra ativa
    cy.task('seedDB', 'regra-brute-force-3-tentativas');

    // 1. Tentar login 4 vezes
    for (let i = 0; i < 4; i++) {
      cy.visit('/login');
      cy.get('[data-testid="email"]').type('user@example.com');
      cy.get('[data-testid="senha"]').type('SenhaErrada');
      cy.contains('Entrar').click();

      if (i < 3) {
        cy.contains('Credenciais invalidas').should('be.visible');
      } else {
        // 4a tentativa = bloqueado
        cy.contains('Usuario bloqueado').should('be.visible');
        cy.contains('15 minutos').should('be.visible');
      }
    }

    // 2. Verificar que nao consegue fazer login mesmo com senha correta
    cy.visit('/login');
    cy.get('[data-testid="email"]').type('user@example.com');
    cy.get('[data-testid="senha"]').type('SenhaCorreta@123');
    cy.contains('Entrar').click();
    cy.contains('Usuario bloqueado').should('be.visible');

    // 3. Verificar banco
    cy.task('queryDB', {
      query: 'SELECT bloqueado_ate FROM users WHERE email = ?',
      params: ['user@example.com']
    }).then((result) => {
      expect(result[0].bloqueado_ate).to.not.be.null;
      const bloqueadoAte = new Date(result[0].bloqueado_ate);
      const agora = new Date();
      expect(bloqueadoAte).to.be.greaterThan(agora);
    });
  });
});
```

---

## Testes de Integracao Completa

### TC-E2E-11 - Fluxo completo end-to-end

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-COMPLETO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo Cypress

```javascript
describe('TC-E2E-11: Fluxo completo de deteccao a resolucao', () => {
  it('Deve executar fluxo completo: Deteccao -> Alerta -> Investigacao -> Resolucao', () => {
    // Setup
    cy.task('seedDB', 'cenario-completo');

    // 1. Admin abre dashboard
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/seguranca/dashboard');

    // 2. Usuario dispara anomalia (em background)
    cy.task('dispararAnomalia', { regra: 'BRUTE_FORCE' });

    // 3. Verificar notificacao push (< 2 segundos)
    const startTime = Date.now();
    cy.get('[data-testid="notification-push"]', { timeout: 3000 })
      .should('be.visible')
      .then(() => {
        const latencia = Date.now() - startTime;
        expect(latencia).to.be.lessThan(2000);
      });

    // 4. Clicar na notificacao
    cy.get('[data-testid="notification-push"]').click();

    // 5. Painel de detalhes abre
    cy.get('[data-testid="anomalia-detalhes"]').should('be.visible');

    // 6. Investigar (verificar timeline)
    cy.contains('Timeline de Eventos').should('be.visible');
    cy.get('[data-testid="timeline-evento"]').should('have.length.greaterThan', 0);

    // 7. Marcar como falso positivo
    cy.contains('Falso Positivo').click();
    cy.get('[data-testid="justificativa"]').type('Teste E2E - Anomalia esperada');
    cy.contains('Salvar').click();

    // 8. Dashboard atualiza
    cy.contains('Anomalia resolvida').should('be.visible');
    cy.get('[data-testid="card-anomalias-abertas"]').should('contain', '0');

    // 9. Verificar consistencia no banco
    cy.task('queryDB', {
      query: 'SELECT status FROM anomalias ORDER BY created_at DESC LIMIT 1'
    }).then((result) => {
      expect(result[0].status).to.equal('RESOLVIDA');
    });

    // 10. Verificar email foi enviado
    cy.task('checkEmail', {
      to: 'admin@cartorio-a.com.br',
      subject: 'ALERTA'
    }).then((emailFound) => {
      expect(emailFound).to.be.true;
    });
  });
});
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC | Prioridade |
|---------------|---------|-------|----|------------|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-ADMIN, MT-E2E-USER-TEST | UC01, UC02 | Critica |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-DOCUMENTOS | UC02, UC03 | Critica |
| TC-E2E-03 | CN-E2E-08 | MT-E2E-TENANT-A, MT-E2E-TENANT-B | UC02 | Critica |
| TC-E2E-04 | CN-E2E-07 | MT-E2E-USER-ADMIN, MT-E2E-USER-TEST | UC02, UC03 | Alta |
| TC-E2E-06 | CN-E2E-03 | MT-E2E-ANOMALIA-BRUTE-FORCE | UC04 | Alta |
| TC-E2E-09 | CN-E2E-09 | MT-E2E-USER-TEST | UC06 | Critica |
| TC-E2E-11 | CN-E2E-15 | MT-E2E-COMPLETO | UC02, UC03, UC04 | Critica |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
