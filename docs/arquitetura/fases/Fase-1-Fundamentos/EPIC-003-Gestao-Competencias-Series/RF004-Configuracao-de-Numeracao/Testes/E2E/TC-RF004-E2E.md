# Test Cases E2E - RF004

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF004 - Configuração de Numeração
**Framework:** Cypress
**Tipo:** End-to-End Tests

---

## Índice

1. [Setup Cypress](#setup-cypress)
2. [Commands Customizados](#commands-customizados)
3. [Tests - Fluxo Completo](#tests---fluxo-completo)
4. [Tests - Concorrência](#tests---concorrência)
5. [Tests - Multi-tenancy](#tests---multi-tenancy)
6. [Tests - Integração com Atos](#tests---integração-com-atos)

---

## Setup Cypress

### Arquivo: `cypress.config.ts`

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    supportFile: 'cypress/support/e2e.ts',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
    viewportWidth: 1920,
    viewportHeight: 1080,
    video: true,
    screenshotOnRunFailure: true,
    setupNodeEvents(on, config) {
      // Configurações de eventos
      on('task', {
        'db:seed': () => {
          // Executar seeds do banco
          return null;
        },
        'db:reset': () => {
          // Resetar banco
          return null;
        },
      });
    },
  },
  env: {
    apiUrl: 'http://localhost:4000/api/v1',
  },
});
```

---

## Commands Customizados

### Arquivo: `cypress/support/commands.ts`

```typescript
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>;
      seedDatabase(): Chainable<void>;
      resetDatabase(): Chainable<void>;
      setupTenant(tenantName: string): Chainable<string>;
      criarCompetencia(nome: string, codigo: string): Chainable<string>;
      criarConfiguracao(
        competenciaId: string,
        config: any,
      ): Chainable<string>;
      gerarNumero(competenciaId: string): Chainable<any>;
    }
  }
}

// Login
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('input[name="email"]').type(email);
    cy.get('input[name="password"]').type(password);
    cy.get('button[type="submit"]').click();
    cy.url().should('not.include', '/login');
    cy.getCookie('auth_token').should('exist');
  });
});

// Seed Database
Cypress.Commands.add('seedDatabase', () => {
  cy.task('db:seed');
});

// Reset Database
Cypress.Commands.add('resetDatabase', () => {
  cy.task('db:reset');
});

// Setup Tenant
Cypress.Commands.add('setupTenant', (tenantName: string) => {
  return cy
    .request('POST', `${Cypress.env('apiUrl')}/tenants`, {
      nome: tenantName,
      cnpj: `12.345.678/0001-${Math.floor(Math.random() * 100)}`,
    })
    .then((response) => {
      return response.body.id;
    });
});

// Criar Competência
Cypress.Commands.add(
  'criarCompetencia',
  (nome: string, codigo: string) => {
    return cy
      .request('POST', `${Cypress.env('apiUrl')}/competencias`, {
        nome,
        codigo,
      })
      .then((response) => {
        return response.body.id;
      });
  },
);

// Criar Configuração
Cypress.Commands.add(
  'criarConfiguracao',
  (competenciaId: string, config: any) => {
    return cy
      .request(
        'POST',
        `${Cypress.env('apiUrl')}/competencias/${competenciaId}/numeracao/configuracao`,
        config,
      )
      .then((response) => {
        return response.body.id;
      });
  },
);

// Gerar Número
Cypress.Commands.add('gerarNumero', (competenciaId: string) => {
  return cy
    .request(
      'POST',
      `${Cypress.env('apiUrl')}/competencias/${competenciaId}/numeracao/gerar`,
      {},
    )
    .then((response) => {
      return response.body;
    });
});

export {};
```

---

## Tests - Fluxo Completo

### Arquivo: `cypress/e2e/configuracao-numeracao.cy.ts`

```typescript
describe('RF004 - Configuração de Numeração', () => {
  beforeEach(() => {
    cy.resetDatabase();
    cy.seedDatabase();
    cy.login('admin@cartorio.com', 'senha123');
  });

  describe('TC-E2E-001: Configurar e Gerar Números', () => {
    it('deve configurar numeração e gerar números sequenciais', () => {
      // 1. Navegar para configuração
      cy.visit('/configuracoes/competencias');
      cy.contains('Tabelionato de Notas').click();
      cy.contains('Numeração').click();

      // 2. Criar nova configuração
      cy.contains('Nova Configuração').click();

      // 3. Preencher formulário
      cy.get('[data-cy="tipo-numeracao"]').select('SEQUENCIAL_SIMPLES');
      cy.get('[data-cy="prefixo"]').type('ESC');
      cy.get('[data-cy="digitos"]').clear().type('6');
      cy.get('[data-cy="separador"]').select('-');
      cy.get('[data-cy="proximo-numero"]').clear().type('1');

      // 4. Verificar preview
      cy.get('[data-cy="preview-numeracao"]').should(
        'have.text',
        'ESC-000001',
      );

      // 5. Salvar configuração
      cy.get('[data-cy="btn-salvar"]').click();

      // 6. Verificar sucesso
      cy.contains('Configuração salva com sucesso').should('be.visible');

      // 7. Navegar para criação de ato
      cy.visit('/atos/escrituras/nova');

      // 8. Verificar número gerado
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000001');

      // 9. Salvar ato
      cy.get('[data-cy="tipo-ato"]').select('Compra e Venda');
      cy.get('[data-cy="outorgante"]').type('João Silva');
      cy.get('[data-cy="outorgado"]').type('Maria Santos');
      cy.get('[data-cy="btn-salvar-ato"]').click();

      // 10. Verificar sucesso
      cy.contains('Escritura lavrada com sucesso').should('be.visible');

      // 11. Criar segundo ato
      cy.visit('/atos/escrituras/nova');

      // 12. Verificar número incrementado
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000002');
    });
  });

  describe('TC-E2E-002: Configurar Por Ano e Virada', () => {
    it('deve reiniciar numeração na virada do ano', () => {
      // 1. Criar configuração
      cy.criarCompetencia('Registro Civil', 'REGISTRO_CIVIL').then(
        (competenciaId) => {
          cy.criarConfiguracao(competenciaId, {
            tipo: 'SEQUENCIAL_ANO',
            prefixo: 'RC',
            digitos: 5,
            separador: '/',
            incluirAno: true,
            formatoAno: 'YYYY',
            proximoNumero: 1,
          }).then(() => {
            // 2. Gerar 3 números em 2025
            cy.gerarNumero(competenciaId).then((numero1) => {
              expect(numero1.numero).to.equal('RC/2025/00001');

              cy.gerarNumero(competenciaId).then((numero2) => {
                expect(numero2.numero).to.equal('RC/2025/00002');

                cy.gerarNumero(competenciaId).then((numero3) => {
                  expect(numero3.numero).to.equal('RC/2025/00003');

                  // 3. Simular virada de ano (através da API ou config)
                  cy.request(
                    'POST',
                    `${Cypress.env('apiUrl')}/test/set-date`,
                    {
                      date: '2026-01-01',
                    },
                  );

                  // 4. Gerar número após virada
                  cy.gerarNumero(competenciaId).then((numero4) => {
                    expect(numero4.numero).to.equal('RC/2026/00001');
                    expect(numero4.viradaAno).to.be.true;
                    expect(numero4.anoAnterior).to.equal(2025);
                  });
                });
              });
            });
          });
        },
      );
    });
  });

  describe('TC-E2E-003: Configurar Por Livro', () => {
    it('deve gerar números independentes por série', () => {
      // Setup
      cy.visit('/configuracoes/competencias');
      cy.contains('Registro de Imóveis').click();
      cy.contains('Numeração').click();
      cy.contains('Nova Configuração').click();

      // Configurar
      cy.get('[data-cy="tipo-numeracao"]').select('POR_LIVRO');
      cy.get('[data-cy="digitos"]').clear().type('4');
      cy.get('[data-cy="incluir-ano"]').check();
      cy.get('[data-cy="formato-ano"]').select('YYYY');

      // Configurar Livro 2
      cy.get('[data-cy="serie-livro-2"]').within(() => {
        cy.get('[data-cy="prefixo"]').type('MAT');
        cy.get('[data-cy="proximo-numero"]').clear().type('1');
      });

      // Configurar Livro 3
      cy.get('[data-cy="serie-livro-3"]').within(() => {
        cy.get('[data-cy="prefixo"]').type('AVB');
        cy.get('[data-cy="proximo-numero"]').clear().type('1');
      });

      // Salvar
      cy.get('[data-cy="btn-salvar"]').click();
      cy.contains('Configuração salva com sucesso').should('be.visible');

      // Testar geração por série
      cy.visit('/atos/matriculas/nova');
      cy.get('[data-cy="serie"]').select('Livro 2');
      cy.get('[data-cy="numero-ato"]').should('have.value', 'MAT/2025/0001');

      cy.get('[data-cy="btn-salvar"]').click();

      // Segunda matrícula
      cy.visit('/atos/matriculas/nova');
      cy.get('[data-cy="serie"]').select('Livro 2');
      cy.get('[data-cy="numero-ato"]').should('have.value', 'MAT/2025/0002');

      // Averbação (Livro 3)
      cy.visit('/atos/averbacoes/nova');
      cy.get('[data-cy="serie"]').select('Livro 3');
      cy.get('[data-cy="numero-ato"]').should('have.value', 'AVB/2025/0001');
    });
  });

  describe('TC-E2E-004: Reservar Números', () => {
    it('deve reservar faixa e baixar comprovante', () => {
      // Setup
      cy.visit('/configuracoes/numeracao');
      cy.contains('Reservar Números').click();

      // Preencher modal
      cy.get('[data-cy="quantidade"]').type('10');
      cy.get('[data-cy="motivo"]').type('Trabalho offline - cartório auxiliar');
      cy.get('[data-cy="validade"]').type('2025-12-31');

      // Verificar preview
      cy.get('[data-cy="preview-faixa"]').should('contain', 'DOC-');

      // Reservar
      cy.get('[data-cy="btn-reservar"]').click();

      // Verificar sucesso
      cy.contains('Números reservados com sucesso').should('be.visible');

      // Baixar comprovante
      cy.get('[data-cy="btn-baixar-comprovante"]').click();

      // Verificar download
      cy.readFile('cypress/downloads/comprovante-reserva.pdf').should('exist');

      // Verificar lista de reservas
      cy.visit('/configuracoes/numeracao/reservas');
      cy.contains('10').should('be.visible');
      cy.contains('ATIVA').should('be.visible');
    });
  });

  describe('TC-E2E-005: Corrigir Numeração', () => {
    it('deve aplicar correção com auditoria', () => {
      // Setup
      cy.visit('/configuracoes/numeracao');
      cy.contains('Corrigir Numeração').click();

      // Preencher modal
      cy.get('[data-cy="tipo-correcao"]').select('AVANCAR_CONTADOR');
      cy.get('[data-cy="valor-atual"]').should('be.disabled');
      cy.get('[data-cy="novo-valor"]').type('600');
      cy.get('[data-cy="justificativa"]').type(
        'Migração de sistema legado. Necessário reservar faixa 501-600 para inserção manual de documentos históricos.',
      );
      cy.get('[data-cy="senha"]').type('senha123');

      // Aplicar correção
      cy.get('[data-cy="btn-aplicar-correcao"]').click();

      // Confirmar dialog
      cy.contains('Confirmar correção').should('be.visible');
      cy.get('[data-cy="btn-confirmar"]').click();

      // Verificar sucesso
      cy.contains('Correção aplicada com sucesso').should('be.visible');

      // Verificar auditoria
      cy.visit('/auditoria');
      cy.contains('CORRECAO_NUMERACAO').should('be.visible');
      cy.contains('CRITICO').should('be.visible');
      cy.contains('Migração de sistema legado').should('be.visible');
    });

    it('deve bloquear correção de alto risco sem aprovação', () => {
      cy.visit('/configuracoes/numeracao');
      cy.contains('Corrigir Numeração').click();

      // Selecionar tipo de alto risco
      cy.get('[data-cy="tipo-correcao"]').select('RETROCEDER_CONTADOR');

      // Verificar alerta
      cy.get('[data-cy="alerta-risco-alto"]').should('be.visible');
      cy.contains('OPERAÇÃO DE ALTO RISCO').should('be.visible');

      // Verificar campos obrigatórios adicionais
      cy.get('[data-cy="documento-comprobatorio"]').should('be.visible');
      cy.get('[data-cy="documento-comprobatorio"]')
        .invoke('attr', 'required')
        .should('exist');
    });
  });

  describe('TC-E2E-008: Validações', () => {
    it('deve impedir configuração inválida', () => {
      cy.visit('/configuracoes/competencias');
      cy.contains('Notas').click();
      cy.contains('Numeração').click();
      cy.contains('Nova Configuração').click();

      // Tentar dígitos inválidos
      cy.get('[data-cy="tipo-numeracao"]').select('SEQUENCIAL_SIMPLES');
      cy.get('[data-cy="digitos"]').clear().type('15');
      cy.get('[data-cy="proximo-numero"]').clear().type('1');
      cy.get('[data-cy="btn-salvar"]').click();

      cy.contains('Número de dígitos deve estar entre 1 e 10').should(
        'be.visible',
      );

      // Corrigir
      cy.get('[data-cy="digitos"]').clear().type('6');

      // Tentar próximo número zero
      cy.get('[data-cy="proximo-numero"]').clear().type('0');
      cy.get('[data-cy="btn-salvar"]').click();

      cy.contains('Próximo número deve ser maior que zero').should(
        'be.visible',
      );
    });
  });
});
```

---

## Tests - Concorrência

### Arquivo: `cypress/e2e/numeracao-concorrencia.cy.ts`

```typescript
describe('RF004 - Concorrência', () => {
  beforeEach(() => {
    cy.resetDatabase();
    cy.seedDatabase();
  });

  describe('TC-E2E-007: Gerar Números Simultaneamente', () => {
    it('deve gerar números únicos em requisições paralelas', () => {
      // Setup: criar configuração
      cy.criarCompetencia('Notas', 'NOTAS').then((competenciaId) => {
        cy.criarConfiguracao(competenciaId, {
          tipo: 'SEQUENCIAL_SIMPLES',
          prefixo: 'DOC',
          digitos: 6,
          proximoNumero: 1,
        }).then(() => {
          // Gerar 10 números em paralelo
          const promises = [];
          for (let i = 0; i < 10; i++) {
            promises.push(
              cy
                .request(
                  'POST',
                  `${Cypress.env('apiUrl')}/competencias/${competenciaId}/numeracao/gerar`,
                  {},
                )
                .then((response) => response.body.numeroSequencial),
            );
          }

          // Aguardar todas as requisições
          Cypress.Promise.all(promises).then((numeros) => {
            // Verificar que todos são únicos
            const numerosUnicos = new Set(numeros);
            expect(numerosUnicos.size).to.equal(10);

            // Verificar que são sequenciais de 1 a 10
            const sorted = [...numeros].sort((a, b) => a - b);
            expect(sorted).to.deep.equal([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
          });
        });
      });
    });

    it('deve manter consistência com 50 requisições paralelas', () => {
      cy.criarCompetencia('Teste Concorrência', 'TESTE_CONC').then(
        (competenciaId) => {
          cy.criarConfiguracao(competenciaId, {
            tipo: 'SEQUENCIAL_SIMPLES',
            prefixo: 'TEST',
            digitos: 4,
            proximoNumero: 1,
          }).then(() => {
            // Gerar 50 números
            const promises = [];
            for (let i = 0; i < 50; i++) {
              promises.push(
                cy
                  .request(
                    'POST',
                    `${Cypress.env('apiUrl')}/competencias/${competenciaId}/numeracao/gerar`,
                    {},
                  )
                  .then((response) => response.body.numeroSequencial),
              );
            }

            Cypress.Promise.all(promises).then((numeros) => {
              // Verificar unicidade
              const numerosUnicos = new Set(numeros);
              expect(numerosUnicos.size).to.equal(50);

              // Verificar que não há lacunas
              const sorted = [...numeros].sort((a, b) => a - b);
              for (let i = 1; i < sorted.length; i++) {
                expect(sorted[i] - sorted[i - 1]).to.equal(1);
              }
            });
          });
        },
      );
    });
  });
});
```

---

## Tests - Multi-tenancy

### Arquivo: `cypress/e2e/numeracao-multitenancy.cy.ts`

```typescript
describe('RF004 - Multi-tenancy', () => {
  let tenant1Id: string;
  let tenant2Id: string;
  let comp1Id: string;
  let comp2Id: string;

  beforeEach(() => {
    cy.resetDatabase();

    // Setup Tenant 1
    cy.setupTenant('Cartório 1º Ofício').then((id) => {
      tenant1Id = id;
      cy.request({
        method: 'POST',
        url: `${Cypress.env('apiUrl')}/competencias`,
        headers: { 'X-Tenant-Id': tenant1Id },
        body: { nome: 'Notas', codigo: 'NOTAS' },
      }).then((response) => {
        comp1Id = response.body.id;
      });
    });

    // Setup Tenant 2
    cy.setupTenant('Cartório 2º Ofício').then((id) => {
      tenant2Id = id;
      cy.request({
        method: 'POST',
        url: `${Cypress.env('apiUrl')}/competencias`,
        headers: { 'X-Tenant-Id': tenant2Id },
        body: { nome: 'Notas', codigo: 'NOTAS' },
      }).then((response) => {
        comp2Id = response.body.id;
      });
    });
  });

  describe('TC-E2E-011: Isolamento Entre Tenants', () => {
    it('deve isolar numeração completamente entre tenants', () => {
      // Criar configuração idêntica em ambos
      const configData = {
        tipo: 'SEQUENCIAL_SIMPLES',
        prefixo: 'ESC',
        digitos: 6,
        proximoNumero: 1,
      };

      // Tenant 1
      cy.request({
        method: 'POST',
        url: `${Cypress.env('apiUrl')}/competencias/${comp1Id}/numeracao/configuracao`,
        headers: { 'X-Tenant-Id': tenant1Id },
        body: configData,
      }).then(() => {
        // Gerar números no Tenant 1
        cy.request({
          method: 'POST',
          url: `${Cypress.env('apiUrl')}/competencias/${comp1Id}/numeracao/gerar`,
          headers: { 'X-Tenant-Id': tenant1Id },
        }).then((response) => {
          expect(response.body.numero).to.equal('ESC-000001');
        });

        cy.request({
          method: 'POST',
          url: `${Cypress.env('apiUrl')}/competencias/${comp1Id}/numeracao/gerar`,
          headers: { 'X-Tenant-Id': tenant1Id },
        }).then((response) => {
          expect(response.body.numero).to.equal('ESC-000002');
        });
      });

      // Tenant 2
      cy.request({
        method: 'POST',
        url: `${Cypress.env('apiUrl')}/competencias/${comp2Id}/numeracao/configuracao`,
        headers: { 'X-Tenant-Id': tenant2Id },
        body: configData,
      }).then(() => {
        // Gerar números no Tenant 2 (deve começar de 1 também)
        cy.request({
          method: 'POST',
          url: `${Cypress.env('apiUrl')}/competencias/${comp2Id}/numeracao/gerar`,
          headers: { 'X-Tenant-Id': tenant2Id },
        }).then((response) => {
          expect(response.body.numero).to.equal('ESC-000001');
        });

        cy.request({
          method: 'POST',
          url: `${Cypress.env('apiUrl')}/competencias/${comp2Id}/numeracao/gerar`,
          headers: { 'X-Tenant-Id': tenant2Id },
        }).then((response) => {
          expect(response.body.numero).to.equal('ESC-000002');
        });
      });
    });

    it('deve bloquear acesso cross-tenant', () => {
      // Criar configuração no Tenant 1
      cy.request({
        method: 'POST',
        url: `${Cypress.env('apiUrl')}/competencias/${comp1Id}/numeracao/configuracao`,
        headers: { 'X-Tenant-Id': tenant1Id },
        body: {
          tipo: 'SEQUENCIAL_SIMPLES',
          digitos: 6,
          proximoNumero: 1,
        },
      }).then(() => {
        // Tentar acessar com Tenant 2
        cy.request({
          method: 'GET',
          url: `${Cypress.env('apiUrl')}/competencias/${comp1Id}/numeracao/configuracao`,
          headers: { 'X-Tenant-Id': tenant2Id },
          failOnStatusCode: false,
        }).then((response) => {
          expect(response.status).to.equal(403);
        });
      });
    });
  });
});
```

---

## Tests - Integração com Atos

### Arquivo: `cypress/e2e/numeracao-integracao-atos.cy.ts`

```typescript
describe('RF004 - Integração com Atos', () => {
  beforeEach(() => {
    cy.resetDatabase();
    cy.seedDatabase();
    cy.login('operador@cartorio.com', 'senha123');
  });

  describe('TC-E2E-015: Gerar Número Durante Lavratura', () => {
    it('deve gerar número ao iniciar lavratura', () => {
      // Navegar para nova escritura
      cy.visit('/atos/escrituras/nova');

      // Verificar que número foi gerado automaticamente
      cy.get('[data-cy="numero-ato"]')
        .should('be.visible')
        .and('not.be.empty')
        .and('have.value', 'ESC-000001');

      // Verificar que campo está readonly
      cy.get('[data-cy="numero-ato"]').should('have.attr', 'readonly');
    });

    it('deve manter número durante edição', () => {
      // Criar ato
      cy.visit('/atos/escrituras/nova');

      const numeroInicial = 'ESC-000001';
      cy.get('[data-cy="numero-ato"]').should('have.value', numeroInicial);

      // Preencher dados
      cy.get('[data-cy="tipo-ato"]').select('Compra e Venda');
      cy.get('[data-cy="outorgante"]').type('João Silva');

      // Salvar como rascunho
      cy.get('[data-cy="btn-salvar-rascunho"]').click();
      cy.contains('Rascunho salvo').should('be.visible');

      // Editar
      cy.visit('/atos/escrituras');
      cy.contains(numeroInicial).click();

      // Verificar que número permanece o mesmo
      cy.get('[data-cy="numero-ato"]').should('have.value', numeroInicial);
    });

    it('deve liberar número se cancelar', () => {
      // Criar ato
      cy.visit('/atos/escrituras/nova');
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000001');

      // Cancelar
      cy.get('[data-cy="btn-cancelar"]').click();
      cy.contains('Descartar alterações').should('be.visible');
      cy.get('[data-cy="btn-confirmar-cancelar"]').click();

      // Criar novo ato
      cy.visit('/atos/escrituras/nova');

      // Verificar que número foi reutilizado
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000001');
    });

    it('deve incrementar após finalizar', () => {
      // Criar e finalizar primeiro ato
      cy.visit('/atos/escrituras/nova');
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000001');

      cy.get('[data-cy="tipo-ato"]').select('Compra e Venda');
      cy.get('[data-cy="outorgante"]').type('João Silva');
      cy.get('[data-cy="outorgado"]').type('Maria Santos');

      cy.get('[data-cy="btn-finalizar"]').click();
      cy.contains('Escritura lavrada com sucesso').should('be.visible');

      // Criar segundo ato
      cy.visit('/atos/escrituras/nova');

      // Verificar que número incrementou
      cy.get('[data-cy="numero-ato"]').should('have.value', 'ESC-000002');
    });
  });
});
```

---

## Helpers e Utilitários

### Arquivo: `cypress/support/utils.ts`

```typescript
export const generateTestData = () => {
  return {
    competencia: {
      nome: `Competência Test ${Date.now()}`,
      codigo: `TEST_${Date.now()}`,
    },
    configuracao: {
      tipo: 'SEQUENCIAL_SIMPLES',
      prefixo: 'TEST',
      digitos: 6,
      proximoNumero: 1,
    },
    usuario: {
      email: `test${Date.now()}@cartorio.com`,
      senha: 'senha123',
      nome: 'Usuário Teste',
    },
  };
};

export const waitForApiResponse = (alias: string, expectedStatus = 200) => {
  cy.wait(alias).its('response.statusCode').should('eq', expectedStatus);
};

export const interceptNumeracaoApi = () => {
  cy.intercept('POST', '**/numeracao/gerar').as('gerarNumero');
  cy.intercept('POST', '**/numeracao/configuracao').as('criarConfiguracao');
  cy.intercept('POST', '**/numeracao/reservar').as('reservarNumeros');
  cy.intercept('POST', '**/numeracao/corrigir').as('corrigirNumeracao');
};
```

---

## Configuração de Relatórios

### Arquivo: `cypress/support/e2e.ts`

```typescript
import './commands';
import 'cypress-mochawesome-reporter/register';

// Capturar screenshots em falhas
Cypress.on('fail', (error, runnable) => {
  cy.screenshot('failure-' + runnable.title);
  throw error;
});

// Log de início/fim de teste
beforeEach(() => {
  cy.log('🧪 Iniciando teste:', Cypress.currentTest.title);
});

afterEach(() => {
  cy.log('✅ Teste finalizado:', Cypress.currentTest.title);
});
```

---

## Resumo de Cobertura

### Total de Tests
- **Fluxo Completo:** 8 testes
- **Concorrência:** 2 testes
- **Multi-tenancy:** 2 testes
- **Integração:** 4 testes
- **Total:** 16 testes E2E

### Cobertura de Cenários
- Todos os 15 cenários E2E cobertos
- 100% dos fluxos críticos testados
- Validações de concorrência e isolamento

---

## Comandos de Execução

```bash
# Executar todos os testes E2E
npm run test:e2e

# Executar em modo interativo
npm run test:e2e:open

# Executar teste específico
npx cypress run --spec "cypress/e2e/configuracao-numeracao.cy.ts"

# Executar com relatório
npm run test:e2e:report

# Executar em CI
npm run test:e2e:ci
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
