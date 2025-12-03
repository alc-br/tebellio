# Casos de Teste E2E - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**CN Relacionado:** CN-RF052-E2E
**MT Relacionado:** MT-RF052-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Happy Path | 6 | TC-E2E-01 a TC-E2E-06 |
| Fluxos Criticos | 3 | TC-E2E-07 a TC-E2E-09 |
| Seguranca E2E | 2 | TC-E2E-10 a TC-E2E-11 |
| **TOTAL** | **11** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 11 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Framework e Configuracao

**Framework:** Cypress 13.x ou Playwright
**Ambiente:** Staging/Test (banco real, nao mockado)

---

## Happy Path

### TC-E2E-01 - Configurar relatorio automatico completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-01 |
| **Cenario** | CN-E2E-01 |
| **Massa** | MT-E2E-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF052 - Configurar Relatorio', () => {
  it('TC-E2E-01: Criar configuracao completa', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/relatorios/configuracoes');

    cy.get('[data-testid="btn-nova-config"]').click();
    cy.get('[data-testid="select-tipo"]').select('ATIVIDADE_DIARIA');
    cy.get('[data-testid="select-periodicidade"]').select('DIARIO');
    cy.get('[data-testid="input-horario"]').type('06:00');
    cy.get('[data-testid="input-destinatario"]').type('admin@cartorio.com.br{enter}');
    cy.get('[data-testid="toggle-ativo"]').click();
    cy.get('[data-testid="btn-salvar"]').click();

    cy.get('[data-testid="toast-success"]')
      .should('contain', 'Configuracao salva');

    // Verificar no banco
    cy.task('db:query', {
      query: 'SELECT * FROM relatorio_configuracoes WHERE tipo = $1 ORDER BY created_at DESC LIMIT 1',
      values: ['ATIVIDADE_DIARIA']
    }).then((result) => {
      expect(result.rows[0].tenant_id).to.equal('tenant-a-id');
      expect(result.rows[0].ativo).to.be.true;
    });
  });
});
```

#### Criterios de Aprovacao
- [ ] Configuracao criada com sucesso
- [ ] Toast de sucesso visivel
- [ ] Registro no banco com tenant_id correto
- [ ] Tempo total < 15s

---

### TC-E2E-02 - Gerar relatorio e baixar PDF

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-02 |
| **Cenario** | CN-E2E-02 |
| **Massa** | MT-E2E-USER-01, MT-E2E-ATIVIDADES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 20s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF052 - Gerar Relatorio', () => {
  it('TC-E2E-02: Gerar e baixar PDF', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/relatorios/gerar');

    cy.get('[data-testid="select-tipo"]').select('ATIVIDADE_DIARIA');
    cy.get('[data-testid="btn-periodo-hoje"]').click();
    cy.get('[data-testid="select-formato"]').select('PDF');
    cy.get('[data-testid="btn-gerar"]').click();

    // Aguardar geracao
    cy.get('[data-testid="loading"]').should('be.visible');
    cy.get('[data-testid="relatorio-preview"]', { timeout: 15000 })
      .should('be.visible');

    // Verificar metricas
    cy.get('[data-testid="metrica-atos"]').should('contain', '45');

    // Download
    cy.get('[data-testid="btn-download"]').click();

    // Verificar arquivo baixado (verifica na pasta de downloads)
    cy.readFile('cypress/downloads/relatorio_atividade_20251201.pdf')
      .should('exist');
  });
});
```

#### Criterios de Aprovacao
- [ ] Relatorio gerado em < 10s
- [ ] Preview com metricas visiveis
- [ ] PDF baixado
- [ ] Arquivo valido

---

### TC-E2E-03 - Visualizar dashboard com metricas

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-03 |
| **Cenario** | CN-E2E-03 |
| **Massa** | MT-E2E-USER-01, MT-E2E-ATIVIDADES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF052 - Dashboard', () => {
  it('TC-E2E-03: Carregar dashboard com metricas', () => {
    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit('/dashboard/atividade');

    // Verificar KPIs
    cy.get('[data-testid="kpi-atos-hoje"]')
      .should('be.visible')
      .and('contain', '45');

    cy.get('[data-testid="kpi-usuarios-online"]')
      .should('contain', '3');

    // Verificar grafico
    cy.get('[data-testid="grafico-tendencia"]')
      .should('be.visible');

    // Trocar periodo
    cy.get('[data-testid="select-periodo"]').select('7d');

    // Aguardar atualizacao
    cy.wait('@getTendencia');
    cy.get('[data-testid="grafico-tendencia"]')
      .should('be.visible');
  });
});
```

#### Criterios de Aprovacao
- [ ] Dashboard carrega em < 2s
- [ ] KPIs corretos
- [ ] Graficos renderizados
- [ ] Troca de periodo funciona

---

### TC-E2E-04 - Job automatico envia email

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-04 |
| **Cenario** | CN-E2E-04 |
| **Massa** | MT-E2E-CONFIG-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim (com job mock) |
| **Tempo Maximo** | 60s |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Criar configuracao com horario em 1 min | Config salva |
| 2 | Aguardar execucao do job | Job executado |
| 3 | Verificar email mock | Email recebido |
| 4 | Verificar anexo | PDF presente |
| 5 | Verificar banco | Registro de envio salvo |

---

## Seguranca E2E

### TC-E2E-10 - Bloqueio cross-tenant em configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-10 |
| **Cenario** | CN-E2E-14 |
| **Massa** | MT-E2E-USER-01, MT-E2E-CONFIG-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 15s |
| **Status** | Pendente |

#### Codigo Cypress

```typescript
describe('RF052 - Seguranca Cross-Tenant', () => {
  it('TC-E2E-10: Bloqueio de acesso a config de outro tenant', () => {
    const configTenantB = 'uuid-config-tenant-b';

    cy.login('admin@cartorio-a.com.br', 'Admin@123');
    cy.visit(`/relatorios/configuracoes/${configTenantB}`, { failOnStatusCode: false });

    cy.get('[data-testid="error-page"]').should('be.visible');
    cy.contains('Nao encontrado').should('be.visible');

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
- [ ] Acesso bloqueado
- [ ] Erro 404 exibido
- [ ] Log de seguranca registrado

---

### TC-E2E-11 - Bloqueio de download cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-E2E-11 |
| **Cenario** | CN-E2E-15 |
| **Massa** | MT-E2E-USER-01, MT-E2E-RELATORIO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Tempo Maximo** | 10s |
| **Status** | Pendente |

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-E2E-01 | CN-E2E-01 | MT-E2E-USER-01 | RN-052.1 | UC01 |
| TC-E2E-02 | CN-E2E-02 | MT-E2E-USER-01 | RN-052.2 | UC02 |
| TC-E2E-03 | CN-E2E-03 | MT-E2E-USER-01 | RN-052.3 | UC03 |
| TC-E2E-04 | CN-E2E-04 | MT-E2E-CONFIG-01 | RN-052.4 | UC04 |
| TC-E2E-10 | CN-E2E-14 | MT-E2E-USER-01 | Isolamento | UC01 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
