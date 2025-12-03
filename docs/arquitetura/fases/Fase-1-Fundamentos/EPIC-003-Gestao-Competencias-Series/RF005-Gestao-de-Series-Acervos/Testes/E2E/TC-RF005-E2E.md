# Test Cases E2E - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Framework:** Cypress 13+
**Status:** Planejamento

---

## Configuração do Cypress

### Instalação

```bash
npm install -D cypress @testing-library/cypress
npx cypress open
```

### Cypress Config (`cypress.config.ts`)

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    supportFile: 'cypress/support/e2e.ts',
    specPattern: 'cypress/e2e/**/*.cy.ts',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    experimentalStudio: true,
    retries: {
      runMode: 2,
      openMode: 0,
    },
    env: {
      apiUrl: 'http://localhost:3001',
      adminEmail: 'admin@cartorio.com.br',
      adminPassword: 'Admin@123',
    },
  },
});
```

### Support Commands (`cypress/support/commands.ts`)

```typescript
/// <reference types="cypress" />

declare global {
  namespace Cypress {
    interface Chainable {
      /**
       * Faz login como administrador
       */
      loginAdmin(): Chainable<void>;

      /**
       * Faz login com credenciais customizadas
       */
      login(email: string, password: string): Chainable<void>;

      /**
       * Navega para gestão de séries de uma competência
       */
      goToSeries(competenciaId?: string): Chainable<void>;

      /**
       * Cria uma série via API (helper para setup)
       */
      createSerie(serieData: any): Chainable<any>;

      /**
       * Limpa todas as séries via API
       */
      clearSeries(competenciaId: string): Chainable<void>;

      /**
       * Aguarda requisição de API com timeout customizado
       */
      waitForApi(alias: string, timeout?: number): Chainable<any>;

      /**
       * Preenche formulário de série
       */
      fillSerieForm(data: SerieFormData): Chainable<void>;

      /**
       * Verifica toast de sucesso
       */
      assertSuccessToast(message: string): Chainable<void>;

      /**
       * Verifica toast de erro
       */
      assertErrorToast(message: string): Chainable<void>;
    }
  }
}

interface SerieFormData {
  codigo: string;
  nome: string;
  descricao?: string;
  tipo: string;
  isPadrao?: boolean;
  cor?: string;
}

// Implementações

Cypress.Commands.add('loginAdmin', () => {
  cy.login(Cypress.env('adminEmail'), Cypress.env('adminPassword'));
});

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('input[name="email"]').type(email);
    cy.get('input[name="password"]').type(password);
    cy.get('button[type="submit"]').click();
    cy.url().should('include', '/dashboard');
    cy.window().its('localStorage.token').should('exist');
  });
});

Cypress.Commands.add('goToSeries', (competenciaId = 'comp-001') => {
  cy.visit(`/competencias/${competenciaId}/series`);
  cy.get('[data-testid="series-page"]').should('be.visible');
});

Cypress.Commands.add('createSerie', (serieData) => {
  return cy.request({
    method: 'POST',
    url: `${Cypress.env('apiUrl')}/api/v1/competencias/${
      serieData.competenciaId
    }/series`,
    headers: {
      Authorization: `Bearer ${window.localStorage.getItem('token')}`,
    },
    body: serieData,
  });
});

Cypress.Commands.add('clearSeries', (competenciaId: string) => {
  cy.request({
    method: 'DELETE',
    url: `${Cypress.env('apiUrl')}/api/v1/competencias/${competenciaId}/series/all`,
    headers: {
      Authorization: `Bearer ${window.localStorage.getItem('token')}`,
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add('waitForApi', (alias: string, timeout = 10000) => {
  cy.wait(alias, { timeout });
});

Cypress.Commands.add('fillSerieForm', (data: SerieFormData) => {
  cy.get('input[name="codigo"]').clear().type(data.codigo);
  cy.get('input[name="nome"]').clear().type(data.nome);

  if (data.descricao) {
    cy.get('textarea[name="descricao"]').clear().type(data.descricao);
  }

  cy.get('select[name="tipo"]').select(data.tipo);

  if (data.isPadrao) {
    cy.get('input[name="isPadrao"]').check();
  }

  if (data.cor) {
    cy.get('input[name="cor"]').invoke('val', data.cor).trigger('change');
  }
});

Cypress.Commands.add('assertSuccessToast', (message: string) => {
  cy.get('[data-testid="toast-success"]', { timeout: 5000 })
    .should('be.visible')
    .and('contain', message);
});

Cypress.Commands.add('assertErrorToast', (message: string) => {
  cy.get('[data-testid="toast-error"]', { timeout: 5000 })
    .should('be.visible')
    .and('contain', message);
});

export {};
```

---

## TC-E2E01: Criar Primeira Série

### Arquivo: `cypress/e2e/series/criar-primeira-serie.cy.ts`

```typescript
describe('Criar Primeira Série da Competência', () => {
  const competenciaId = 'comp-001';

  beforeEach(() => {
    // Setup
    cy.loginAdmin();
    cy.clearSeries(competenciaId);
    cy.goToSeries(competenciaId);
  });

  it('deve criar primeira série com sucesso', () => {
    // Interceptar requisições
    cy.intercept('POST', '**/api/v1/competencias/*/series').as('createSerie');

    // Verificar estado vazio
    cy.get('[data-testid="empty-state"]').should('be.visible');
    cy.contains('Nenhuma série cadastrada').should('be.visible');

    // Abrir formulário
    cy.get('[data-testid="btn-criar-primeira-serie"]').click();

    // Verificar modal aberto
    cy.get('[data-testid="serie-form-modal"]').should('be.visible');
    cy.contains('Nova Série').should('be.visible');

    // Preencher formulário
    cy.fillSerieForm({
      codigo: 'SEDE',
      nome: 'Série Principal',
      descricao: 'Acervo principal do cartório',
      tipo: 'SEDE',
      isPadrao: true,
      cor: '#4CAF50',
    });

    // Screenshot antes de salvar
    cy.screenshot('criar-serie-form-preenchido');

    // Submeter
    cy.get('button[type="submit"]').contains('Salvar').click();

    // Aguardar requisição
    cy.waitForApi('@createSerie');

    // Verificar modal fechou
    cy.get('[data-testid="serie-form-modal"]').should('not.exist');

    // Verificar toast de sucesso
    cy.assertSuccessToast('Série criada com sucesso');

    // Verificar série na lista
    cy.get('[data-testid="serie-card"]').should('have.length', 1);
    cy.get('[data-testid="serie-card"]').within(() => {
      cy.contains('SEDE').should('be.visible');
      cy.contains('Série Principal').should('be.visible');
      cy.get('[data-testid="badge-padrao"]').should('be.visible');
      cy.get('[data-testid="badge-status"]').should('contain', 'Ativo');
      cy.contains('0 livros').should('be.visible');
    });

    // Screenshot final
    cy.screenshot('criar-serie-sucesso');
  });

  it('deve validar campos obrigatórios', () => {
    // Abrir formulário
    cy.get('[data-testid="btn-criar-primeira-serie"]').click();

    // Tentar submeter vazio
    cy.get('button[type="submit"]').click();

    // Verificar erros
    cy.contains('Campo obrigatório').should('have.length.at.least', 3);

    // Verificar que modal não fechou
    cy.get('[data-testid="serie-form-modal"]').should('be.visible');

    // Screenshot dos erros
    cy.screenshot('criar-serie-validacoes');
  });

  it('deve validar código duplicado', () => {
    // Criar série via API primeiro
    cy.createSerie({
      competenciaId,
      codigo: 'SEDE',
      nome: 'Primeira Sede',
      tipo: 'SEDE',
    });

    // Recarregar página
    cy.reload();

    // Tentar criar com mesmo código
    cy.get('[data-testid="btn-nova-serie"]').click();

    cy.intercept('POST', '**/api/v1/competencias/*/series').as('createSerie');

    cy.fillSerieForm({
      codigo: 'SEDE', // Duplicado
      nome: 'Segunda Sede',
      tipo: 'SEDE',
    });

    cy.get('button[type="submit"]').click();

    cy.waitForApi('@createSerie');

    // Verificar erro
    cy.assertErrorToast('Código já utilizado nesta competência');

    // Verificar campo destacado
    cy.get('input[name="codigo"]').should('have.class', 'border-red-500');

    cy.screenshot('criar-serie-codigo-duplicado');
  });
});
```

---

## TC-E2E02: Criar Múltiplas Séries

### Arquivo: `cypress/e2e/series/criar-multiplas-series.cy.ts`

```typescript
describe('Criar Múltiplas Séries', () => {
  const competenciaId = 'comp-001';

  beforeEach(() => {
    cy.loginAdmin();
    cy.clearSeries(competenciaId);
    cy.goToSeries(competenciaId);
  });

  it('deve criar 3 séries sequencialmente', () => {
    const series = [
      {
        codigo: 'SEDE',
        nome: 'Série Principal',
        tipo: 'SEDE',
        isPadrao: true,
      },
      {
        codigo: 'DISTRITO',
        nome: 'Distrito de Vila Nova',
        tipo: 'DISTRITO',
        isPadrao: false,
      },
      {
        codigo: 'ARQUIVO',
        nome: 'Arquivo Histórico',
        tipo: 'ARQUIVO',
        isPadrao: false,
      },
    ];

    series.forEach((serieData, index) => {
      cy.intercept('POST', '**/api/v1/competencias/*/series').as(
        `createSerie${index}`
      );

      // Abrir formulário
      if (index === 0) {
        cy.get('[data-testid="btn-criar-primeira-serie"]').click();
      } else {
        cy.get('[data-testid="btn-nova-serie"]').click();
      }

      // Preencher e submeter
      cy.fillSerieForm(serieData);
      cy.get('button[type="submit"]').click();

      cy.waitForApi(`@createSerie${index}`);

      // Verificar toast
      cy.assertSuccessToast('Série criada com sucesso');
    });

    // Verificar todas as séries
    cy.get('[data-testid="serie-card"]').should('have.length', 3);

    // Verificar contadores
    cy.get('[data-testid="contador-series"]').should('contain', '3 séries');
    cy.get('[data-testid="contador-ativas"]').should('contain', '3 ativas');

    // Verificar apenas SEDE é padrão
    cy.get('[data-testid="badge-padrao"]').should('have.length', 1);
    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="badge-padrao"]')
      .should('exist');

    cy.screenshot('multiplas-series-criadas');
  });
});
```

---

## TC-E2E03: Editar Série

### Arquivo: `cypress/e2e/series/editar-serie.cy.ts`

```typescript
describe('Editar Série Existente', () => {
  const competenciaId = 'comp-001';
  let serieId: string;

  beforeEach(() => {
    cy.loginAdmin();
    cy.clearSeries(competenciaId);

    // Criar série via API
    cy.createSerie({
      competenciaId,
      codigo: 'SEDE',
      nome: 'Nome Original',
      descricao: 'Descrição original',
      tipo: 'SEDE',
      cor: '#4CAF50',
    }).then((response) => {
      serieId = response.body.data.id;
    });

    cy.goToSeries(competenciaId);
  });

  it('deve editar série com sucesso', () => {
    cy.intercept('PUT', '**/api/v1/series/*').as('updateSerie');

    // Abrir edição
    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-editar"]')
      .click();

    // Verificar modal de edição
    cy.get('[data-testid="serie-form-modal"]').should('be.visible');
    cy.contains('Editar Série').should('be.visible');

    // Verificar campos preenchidos
    cy.get('input[name="codigo"]').should('have.value', 'SEDE');
    cy.get('input[name="nome"]').should('have.value', 'Nome Original');

    // Verificar código readonly
    cy.get('input[name="codigo"]').should('be.disabled');

    // Modificar campos
    cy.get('input[name="nome"]').clear().type('Nome Atualizado');
    cy.get('textarea[name="descricao"]').clear().type('Nova descrição');
    cy.get('input[name="cor"]').invoke('val', '#FF5722').trigger('change');

    cy.screenshot('editar-serie-modificado');

    // Submeter
    cy.get('button[type="submit"]').contains('Atualizar').click();

    cy.waitForApi('@updateSerie');

    // Verificar toast
    cy.assertSuccessToast('Série atualizada com sucesso');

    // Verificar mudanças
    cy.get('[data-testid="serie-card"]').within(() => {
      cy.contains('Nome Atualizado').should('be.visible');
    });

    cy.screenshot('editar-serie-sucesso');
  });

  it('não deve permitir alterar código', () => {
    // Abrir edição
    cy.get('[data-testid="btn-editar"]').first().click();

    // Verificar campo código
    cy.get('input[name="codigo"]').should('be.disabled');

    // Tentar habilitar via DOM (teste de segurança)
    cy.get('input[name="codigo"]').invoke('prop', 'disabled', false);
    cy.get('input[name="codigo"]').clear().type('NOVO-CODIGO');

    cy.intercept('PUT', '**/api/v1/series/*').as('updateSerie');

    cy.get('button[type="submit"]').click();

    cy.waitForApi('@updateSerie');

    // Verificar que API rejeitou
    cy.assertErrorToast('Campo \'codigo\' não pode ser alterado');
  });
});
```

---

## TC-E2E07: Desativar Série

### Arquivo: `cypress/e2e/series/desativar-serie.cy.ts`

```typescript
describe('Desativar Série', () => {
  const competenciaId = 'comp-001';

  beforeEach(() => {
    cy.loginAdmin();
    cy.clearSeries(competenciaId);

    // Criar 2 séries (para não ficar sem nenhuma ativa)
    cy.createSerie({
      competenciaId,
      codigo: 'SEDE',
      nome: 'Sede Principal',
      tipo: 'SEDE',
      isPadrao: true,
    });

    cy.createSerie({
      competenciaId,
      codigo: 'ARQUIVO',
      nome: 'Arquivo',
      tipo: 'ARQUIVO',
      isPadrao: false,
    });

    cy.goToSeries(competenciaId);
  });

  it('deve desativar série sem restrições', () => {
    cy.intercept('PATCH', '**/api/v1/series/*/status').as('updateStatus');

    // Abrir desativação
    cy.get('[data-testid="serie-card"]')
      .contains('ARQUIVO')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-desativar"]')
      .click();

    // Verificar modal de confirmação
    cy.get('[data-testid="modal-confirmar-desativacao"]').should('be.visible');
    cy.contains('Desativar Série?').should('be.visible');

    // Preencher motivo
    cy.get('textarea[name="motivo"]').type('Arquivamento temporário');

    cy.screenshot('desativar-serie-confirmacao');

    // Confirmar
    cy.get('button').contains('Confirmar Desativação').click();

    cy.waitForApi('@updateStatus');

    // Verificar toast
    cy.assertSuccessToast('Série desativada com sucesso');

    // Verificar mudanças
    cy.get('[data-testid="serie-card"]')
      .contains('ARQUIVO')
      .parents('[data-testid="serie-card"]')
      .within(() => {
        cy.get('[data-testid="badge-status"]').should('contain', 'Inativo');
        cy.get('[data-testid="btn-ativar"]').should('be.visible');
      });

    // Verificar contadores
    cy.get('[data-testid="contador-ativas"]').should('contain', '1 ativa');
    cy.get('[data-testid="contador-inativas"]').should('contain', '1 inativa');

    cy.screenshot('desativar-serie-sucesso');
  });

  it('não deve desativar última série ativa', () => {
    // Desativar ARQUIVO primeiro
    cy.get('[data-testid="serie-card"]')
      .contains('ARQUIVO')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-desativar"]')
      .click();

    cy.get('button').contains('Confirmar Desativação').click();
    cy.wait(1000);

    // Tentar desativar SEDE (única ativa restante)
    cy.intercept('PATCH', '**/api/v1/series/*/status').as('updateStatus');

    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-desativar"]')
      .click();

    cy.get('button').contains('Confirmar Desativação').click();

    cy.waitForApi('@updateStatus');

    // Verificar erro
    cy.assertErrorToast('Competência deve ter ao menos uma série ativa');

    // Verificar que permaneceu ativa
    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .within(() => {
        cy.get('[data-testid="badge-status"]').should('contain', 'Ativo');
      });

    cy.screenshot('desativar-ultima-serie-erro');
  });
});
```

---

## TC-E2E10: Transferir Livros

### Arquivo: `cypress/e2e/series/transferir-livros.cy.ts`

```typescript
describe('Transferir Livros Entre Séries', () => {
  const competenciaId = 'comp-001';
  let serieSedeId: string;
  let serieDistritoId: string;

  beforeEach(() => {
    cy.loginAdmin();
    cy.clearSeries(competenciaId);

    // Criar séries
    cy.createSerie({
      competenciaId,
      codigo: 'SEDE',
      nome: 'Sede',
      tipo: 'SEDE',
    }).then((res) => {
      serieSedeId = res.body.data.id;

      // Criar livros na SEDE
      for (let i = 1; i <= 5; i++) {
        cy.request({
          method: 'POST',
          url: `${Cypress.env('apiUrl')}/api/v1/series/${serieSedeId}/livros`,
          headers: {
            Authorization: `Bearer ${window.localStorage.getItem('token')}`,
          },
          body: {
            numero: String(i).padStart(3, '0'),
            tipo: 'Notas',
            folhasTotal: 100,
          },
        });
      }
    });

    cy.createSerie({
      competenciaId,
      codigo: 'DISTRITO',
      nome: 'Distrito',
      tipo: 'DISTRITO',
    }).then((res) => {
      serieDistritoId = res.body.data.id;
    });
  });

  it('deve transferir livros com sucesso', () => {
    // Acessar página de transferência
    cy.visit(`/competencias/${competenciaId}/series/transferencias`);

    cy.intercept('POST', '**/api/v1/series/transferencias').as(
      'transferencia'
    );

    // Selecionar série origem
    cy.get('select[name="serieOrigem"]').select('SEDE');

    // Aguardar carregar livros
    cy.get('[data-testid="lista-livros"]').should('be.visible');
    cy.get('[data-testid="livro-checkbox"]').should('have.length', 5);

    // Selecionar 2 livros
    cy.get('[data-testid="livro-checkbox"]').eq(0).check();
    cy.get('[data-testid="livro-checkbox"]').eq(1).check();

    // Verificar contador
    cy.get('[data-testid="contador-selecionados"]').should(
      'contain',
      '2 de 5 livros selecionados'
    );

    // Selecionar destino
    cy.get('select[name="serieDestino"]').select('DISTRITO');

    // Preencher motivo
    cy.get('textarea[name="motivo"]').type('Reorganização do acervo');

    // Marcar manter numeração
    cy.get('input[name="manterNumeracao"]').check();

    cy.screenshot('transferir-livros-form-preenchido');

    // Submeter
    cy.get('button[type="submit"]').contains('Transferir').click();

    // Modal de confirmação
    cy.get('[data-testid="modal-resumo-transferencia"]').should('be.visible');
    cy.contains('2 livros').should('be.visible');
    cy.contains('SEDE').should('be.visible');
    cy.contains('DISTRITO').should('be.visible');

    cy.screenshot('transferir-livros-confirmacao');

    // Confirmar
    cy.get('button').contains('Confirmar Transferência').click();

    cy.waitForApi('@transferencia');

    // Verificar toast
    cy.assertSuccessToast('2 livro(s) transferido(s) com sucesso');

    // Voltar para lista de séries
    cy.goToSeries(competenciaId);

    // Verificar estatísticas atualizadas
    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .should('contain', '3 livros'); // Era 5, transferiu 2

    cy.get('[data-testid="serie-card"]')
      .contains('DISTRITO')
      .parents('[data-testid="serie-card"]')
      .should('contain', '2 livros'); // Era 0, recebeu 2

    cy.screenshot('transferir-livros-sucesso');
  });

  it('deve selecionar todos os livros', () => {
    cy.visit(`/competencias/${competenciaId}/series/transferencias`);

    cy.get('select[name="serieOrigem"]').select('SEDE');

    // Clicar em "Selecionar Todos"
    cy.get('[data-testid="btn-selecionar-todos"]').click();

    // Verificar todos marcados
    cy.get('[data-testid="livro-checkbox"]:checked').should('have.length', 5);

    // Verificar contador
    cy.get('[data-testid="contador-selecionados"]').should(
      'contain',
      '5 de 5 livros selecionados'
    );

    cy.screenshot('transferir-todos-selecionados');
  });
});
```

---

## TC-E2E17: Jornada Completa

### Arquivo: `cypress/e2e/series/jornada-completa.cy.ts`

```typescript
describe('Jornada Completa de Gestão de Acervo', () => {
  const competenciaId = 'comp-001';

  it('deve completar fluxo end-to-end de gestão de séries', () => {
    // 1. Login
    cy.loginAdmin();
    cy.clearSeries(competenciaId);
    cy.goToSeries(competenciaId);

    // 2. Criar série SEDE
    cy.get('[data-testid="btn-criar-primeira-serie"]').click();
    cy.fillSerieForm({
      codigo: 'SEDE',
      nome: 'Sede Principal',
      tipo: 'SEDE',
      isPadrao: true,
    });
    cy.get('button[type="submit"]').click();
    cy.wait(1000);

    // 3. Criar série DISTRITO
    cy.get('[data-testid="btn-nova-serie"]').click();
    cy.fillSerieForm({
      codigo: 'DISTRITO',
      nome: 'Distrito de Vila Nova',
      tipo: 'DISTRITO',
    });
    cy.get('button[type="submit"]').click();
    cy.wait(1000);

    // 4. Criar série ARQUIVO
    cy.get('[data-testid="btn-nova-serie"]').click();
    cy.fillSerieForm({
      codigo: 'ARQUIVO',
      nome: 'Arquivo Histórico',
      tipo: 'ARQUIVO',
    });
    cy.get('button[type="submit"]').click();
    cy.wait(1000);

    // Validar 3 séries criadas
    cy.get('[data-testid="serie-card"]').should('have.length', 3);
    cy.screenshot('jornada-01-series-criadas');

    // 5. Desativar ARQUIVO
    cy.get('[data-testid="serie-card"]')
      .contains('ARQUIVO')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-desativar"]')
      .click();

    cy.get('textarea[name="motivo"]').type('Não utilizado');
    cy.get('button').contains('Confirmar Desativação').click();
    cy.wait(1000);

    cy.screenshot('jornada-02-arquivo-desativado');

    // 6. Alterar série padrão para DISTRITO
    cy.get('[data-testid="serie-card"]')
      .contains('DISTRITO')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="btn-editar"]')
      .click();

    cy.get('input[name="isPadrao"]').check();
    cy.get('button[type="submit"]').click();
    cy.wait(1000);

    // Validar mudança de padrão
    cy.get('[data-testid="serie-card"]')
      .contains('DISTRITO')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="badge-padrao"]')
      .should('exist');

    cy.get('[data-testid="serie-card"]')
      .contains('SEDE')
      .parents('[data-testid="serie-card"]')
      .find('[data-testid="badge-padrao"]')
      .should('not.exist');

    cy.screenshot('jornada-03-padrao-alterado');

    // 7. Filtrar apenas ativas
    cy.get('select[name="filtroStatus"]').select('ATIVO');
    cy.wait(500);

    cy.get('[data-testid="serie-card"]').should('have.length', 2);
    cy.screenshot('jornada-04-filtro-ativas');

    // 8. Buscar por texto
    cy.get('input[name="busca"]').type('distrito');
    cy.wait(500);

    cy.get('[data-testid="serie-card"]').should('have.length', 1);
    cy.contains('DISTRITO').should('be.visible');
    cy.screenshot('jornada-05-busca');

    // Limpar busca e filtro
    cy.get('input[name="busca"]').clear();
    cy.get('select[name="filtroStatus"]').select('TODAS');
    cy.wait(500);

    // Validação final
    cy.get('[data-testid="contador-series"]').should('contain', '3 séries');
    cy.get('[data-testid="contador-ativas"]').should('contain', '2 ativas');
    cy.get('[data-testid="contador-inativas"]').should('contain', '1 inativa');

    cy.screenshot('jornada-06-final');
  });
});
```

---

## Executar Testes

### Comandos

```bash
# Abrir Cypress UI
npx cypress open

# Executar todos os testes em headless
npx cypress run

# Executar suite específica
npx cypress run --spec "cypress/e2e/series/criar-primeira-serie.cy.ts"

# Executar com browser específico
npx cypress run --browser chrome

# Gerar vídeos e screenshots
npx cypress run --config video=true,screenshotOnRunFailure=true
```

### CI/CD Integration

```yaml
# .github/workflows/e2e-tests.yml
name: E2E Tests

on: [push, pull_request]

jobs:
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Node
        uses: actions/setup-node@v3
        with:
          node-version: '18'

      - name: Install dependencies
        run: npm ci

      - name: Start backend
        run: npm run start:backend &

      - name: Start frontend
        run: npm run start &

      - name: Run Cypress tests
        uses: cypress-io/github-action@v5
        with:
          wait-on: 'http://localhost:3000'
          wait-on-timeout: 120

      - name: Upload screenshots
        if: failure()
        uses: actions/upload-artifact@v3
        with:
          name: cypress-screenshots
          path: cypress/screenshots

      - name: Upload videos
        if: always()
        uses: actions/upload-artifact@v3
        with:
          name: cypress-videos
          path: cypress/videos
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial com testes Cypress completos |
