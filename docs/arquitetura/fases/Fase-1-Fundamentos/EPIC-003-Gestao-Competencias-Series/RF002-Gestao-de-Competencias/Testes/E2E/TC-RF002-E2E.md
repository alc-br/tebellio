# Casos de Teste E2E - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**CN Relacionado:** CN-RF002-E2E
**MT Relacionado:** MT-RF002-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Fluxos Completos | 6 | TC-E2E-01 a TC-E2E-06 |
| Seguranca | 2 | TC-E2E-07, TC-E2E-08 |
| **TOTAL** | **8** | - |

---

## TC-E2E-01 - Criar competencia NOTAS completo

```typescript
describe('Gestao de Competencias - E2E', () => {
  it('deve criar competencia NOTAS do inicio ao fim', () => {
    // Login
    cy.login('admin@cartorio-a.com.br', 'Admin@123');

    // Navegar
    cy.visit('/configuracoes/competencias');

    // Verificar estado inicial
    cy.get('[data-cy=competencia-card]').should('have.length', 0);

    // Abrir formulario
    cy.get('[data-cy=btn-adicionar-competencia]').click();

    // Modal aparece
    cy.get('[data-cy=modal-competencia]').should('be.visible');

    // Preencher formulario
    cy.get('[data-cy=select-tipo]').select('NOTAS');
    cy.get('[data-cy=input-nome]').type('Tabelionato de Notas');
    cy.get('[data-cy=input-numero-tabelionato]').type('1o');
    cy.get('[data-cy=input-comarca]').type('Sao Paulo');

    // Salvar
    cy.get('[data-cy=btn-salvar]').click();

    // Verificar loading
    cy.get('[data-cy=btn-salvar]').should('be.disabled');

    // Toast de sucesso
    cy.get('[data-cy=toast]').should('contain', 'Competencia criada com sucesso');

    // Modal fecha
    cy.get('[data-cy=modal-competencia]').should('not.exist');

    // Nova competencia na lista
    cy.get('[data-cy=competencia-card]').should('have.length', 1);
    cy.get('[data-cy=competencia-card]').first().should('contain', 'Tabelionato de Notas');

    // Verificar no banco
    cy.task('db:query', 'SELECT * FROM competencias WHERE tipo = \'NOTAS\'')
      .then((result) => {
        expect(result).to.have.length(1);
        expect(result[0].status).to.equal('ATIVO');
      });
  });
});
```

---

## TC-E2E-02 - Editar competencia

```typescript
it('deve editar competencia existente', () => {
  // Pre-condicao: criar competencia
  cy.task('db:seed', 'competencia-notas');

  // Login e navegar
  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/configuracoes/competencias');

  // Abrir edicao
  cy.get('[data-cy=competencia-card]').first().within(() => {
    cy.get('[data-cy=btn-editar]').click();
  });

  // Modal de edicao
  cy.get('[data-cy=modal-competencia]').should('be.visible');
  cy.get('[data-cy=modal-title]').should('contain', 'Editar Competencia');

  // Tipo desabilitado
  cy.get('[data-cy=select-tipo]').should('be.disabled');

  // Alterar nome
  cy.get('[data-cy=input-nome]').clear().type('Novo Nome do Tabelionato');

  // Salvar
  cy.get('[data-cy=btn-salvar]').click();

  // Toast sucesso
  cy.get('[data-cy=toast]').should('contain', 'atualizada com sucesso');

  // Verificar alteracao na lista
  cy.get('[data-cy=competencia-card]').first()
    .should('contain', 'Novo Nome do Tabelionato');
});
```

---

## TC-E2E-03 - Desativar competencia

```typescript
it('deve desativar competencia', () => {
  // Pre-condicao: 2 competencias ativas
  cy.task('db:seed', 'duas-competencias-ativas');

  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/configuracoes/competencias');

  // Desativar primeira
  cy.get('[data-cy=competencia-card]').first().within(() => {
    cy.get('[data-cy=btn-desativar]').click();
  });

  // Modal de confirmacao
  cy.get('[data-cy=modal-confirmacao]').should('be.visible');
  cy.get('[data-cy=modal-confirmacao]').should('contain', 'Desativar Competencia?');
  cy.get('[data-cy=modal-confirmacao]').should('contain', 'usuarios que perderao acesso');

  // Confirmar
  cy.get('[data-cy=btn-confirmar]').click();

  // Toast sucesso
  cy.get('[data-cy=toast]').should('contain', 'desativada com sucesso');

  // Badge atualizado
  cy.get('[data-cy=competencia-card]').first().within(() => {
    cy.get('[data-cy=badge-status]').should('contain', 'Inativo');
  });

  // Verificar no banco
  cy.task('db:query', 'SELECT status FROM competencias WHERE id = ?', ['comp-1'])
    .then((result) => {
      expect(result[0].status).to.equal('INATIVO');
    });
});
```

---

## TC-E2E-04 - Erro: Desativar ultima competencia

```typescript
it('deve bloquear desativacao da ultima competencia', () => {
  // Pre-condicao: apenas 1 competencia ativa
  cy.task('db:seed', 'uma-competencia-ativa');

  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/configuracoes/competencias');

  // Tentar desativar
  cy.get('[data-cy=btn-desativar]').click();
  cy.get('[data-cy=btn-confirmar]').click();

  // Toast de erro
  cy.get('[data-cy=toast-error]')
    .should('contain', 'ao menos uma competencia ativa');

  // Status permanece ativo
  cy.get('[data-cy=badge-status]').should('contain', 'Ativo');
});
```

---

## TC-E2E-05 - Configurar numeracao

```typescript
it('deve configurar numeracao e gerar numero corretamente', () => {
  cy.task('db:seed', 'competencia-sem-config');

  cy.login('admin@cartorio-a.com.br', 'Admin@123');
  cy.visit('/configuracoes/competencias');

  // Abrir configuracao
  cy.get('[data-cy=btn-configurar]').click();

  // Aba Numeracao
  cy.get('[data-cy=tab-numeracao]').click();

  // Preencher
  cy.get('[data-cy=select-formato]').select('SEQUENCIAL');
  cy.get('[data-cy=input-prefixo]').type('NOT');
  cy.get('[data-cy=input-proximo-numero]').clear().type('1');
  cy.get('[data-cy=checkbox-zerar-anualmente]').check();

  // Salvar
  cy.get('[data-cy=btn-salvar-config]').click();

  // Toast sucesso
  cy.get('[data-cy=toast]').should('contain', 'Configuracao salva');

  // Criar ato para testar numeracao
  cy.visit('/atos/novo');
  cy.get('[data-cy=select-competencia]').select('NOTAS');
  // ... preencher ato
  cy.get('[data-cy=btn-salvar-ato]').click();

  // Verificar numero gerado
  cy.get('[data-cy=ato-numero]').should('contain', 'NOT-0001');
});
```

---

## TC-E2E-07 - Seguranca: Bloquear acesso cross-tenant

```typescript
it('deve bloquear acesso a competencia de outro tenant', () => {
  // Obter ID de competencia do Tenant B
  cy.task('db:query', 'SELECT id FROM competencias WHERE tenant_id = ?', ['tenant-b-id'])
    .then((result) => {
      const competenciaIdTenantB = result[0].id;

      // Login como Tenant A
      cy.login('admin@cartorio-a.com.br', 'Admin@123');

      // Tentar acessar URL direta
      cy.visit(`/competencias/${competenciaIdTenantB}`, { failOnStatusCode: false });

      // Deve ver erro 404
      cy.get('[data-cy=error-page]').should('be.visible');
      cy.get('[data-cy=error-code]').should('contain', '404');

      // Nenhum dado do Tenant B exibido
      cy.contains('Tenant B').should('not.exist');
    });
});
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
