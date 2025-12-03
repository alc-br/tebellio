# Massa de Teste E2E - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**TC Relacionado:** TC-RF002-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Seeds | 5 | MT-E2E-SEED-01 a MT-E2E-SEED-05 |
| Fixtures | 3 | MT-E2E-FIXTURE-01 a MT-E2E-FIXTURE-03 |

---

## Seeds

### MT-E2E-SEED-01 - Tenant limpo (sem competencias)

```sql
-- seeds/tenant-limpo.sql
DELETE FROM competencias WHERE tenant_id = 'test-tenant-a';
DELETE FROM users WHERE tenant_id = 'test-tenant-a';
DELETE FROM tenants WHERE id = 'test-tenant-a';

INSERT INTO tenants (id, nome, status) VALUES
('test-tenant-a', 'Cartorio Teste A', 'ATIVO');

INSERT INTO users (id, tenant_id, email, password_hash, nome, roles) VALUES
('test-user-admin', 'test-tenant-a', 'admin@cartorio-a.com.br', '$2b$12$hash', 'Admin Teste', '["Admin"]');
```

---

### MT-E2E-SEED-02 - Uma competencia NOTAS ativa

```sql
-- seeds/competencia-notas.sql
-- (inclui seed-01 +)

INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada) VALUES
('test-comp-notas', 'test-tenant-a', 'NOTAS', 'Tabelionato de Notas', 'ATIVO', 'test-user-admin',
'{"numero_tabelionato": "1o", "comarca": "Sao Paulo"}', true);
```

---

### MT-E2E-SEED-03 - Duas competencias ativas (NOTAS + CIVIL)

```sql
-- seeds/duas-competencias.sql
-- (inclui seed-01 +)

INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada) VALUES
('test-comp-notas', 'test-tenant-a', 'NOTAS', 'Tabelionato de Notas', 'ATIVO', 'test-user-admin',
'{"numero_tabelionato": "1o", "comarca": "Sao Paulo"}', true),
('test-comp-civil', 'test-tenant-a', 'CIVIL', 'Registro Civil', 'ATIVO', 'test-user-admin',
'{"numero_rcpn": "01", "circunscricao": "1a"}', true);
```

---

### MT-E2E-SEED-04 - Competencia inativa (nao configurada)

```sql
-- seeds/competencia-inativa.sql
-- (inclui seed-03 +)

INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, campos_especificos, configurada) VALUES
('test-comp-rtd', 'test-tenant-a', 'RTD', 'Registro TD', 'INATIVO', 'test-user-admin', '{}', false);
```

---

### MT-E2E-SEED-05 - Dois tenants com competencias

```sql
-- seeds/dois-tenants.sql

-- Tenant A
INSERT INTO tenants (id, nome, status) VALUES
('test-tenant-a', 'Cartorio Teste A', 'ATIVO');

INSERT INTO users (id, tenant_id, email, password_hash, nome, roles) VALUES
('test-user-a', 'test-tenant-a', 'admin@cartorio-a.com.br', '$2b$12$hash', 'Admin A', '["Admin"]');

INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, configurada) VALUES
('test-comp-a-notas', 'test-tenant-a', 'NOTAS', 'Tabelionato A', 'ATIVO', 'test-user-a', true);

-- Tenant B
INSERT INTO tenants (id, nome, status) VALUES
('test-tenant-b', 'Cartorio Teste B', 'ATIVO');

INSERT INTO users (id, tenant_id, email, password_hash, nome, roles) VALUES
('test-user-b', 'test-tenant-b', 'admin@cartorio-b.com.br', '$2b$12$hash', 'Admin B', '["Admin"]');

INSERT INTO competencias (id, tenant_id, tipo, nome, status, responsavel_id, configurada) VALUES
('test-comp-b-notas', 'test-tenant-b', 'NOTAS', 'Tabelionato B', 'ATIVO', 'test-user-b', true);
```

---

## Fixtures

### MT-E2E-FIXTURE-01 - Nova competencia NOTAS

```json
{
  "tipo": "NOTAS",
  "nome_personalizado": "Tabelionato de Notas Cypress",
  "responsavel_id": "test-user-admin",
  "campos_especificos": {
    "numero_tabelionato": "1o",
    "comarca": "Sao Paulo",
    "circunscricao": "Capital"
  },
  "observacoes": "Criada via Cypress E2E"
}
```

---

### MT-E2E-FIXTURE-02 - Nova competencia CIVIL

```json
{
  "tipo": "CIVIL",
  "nome_personalizado": "Registro Civil Cypress",
  "responsavel_id": "test-user-admin",
  "campos_especificos": {
    "numero_rcpn": "01",
    "circunscricao": "1a Circunscricao",
    "subdistrito": "Centro"
  }
}
```

---

### MT-E2E-FIXTURE-03 - Configuracao de numeracao

```json
{
  "geral": {
    "nome_exibicao": "Tabelionato Teste",
    "cor_tema": "#1E40AF"
  },
  "numeracao": {
    "formato": "SEQUENCIAL",
    "proximo_numero": 1,
    "prefixo": "NOT",
    "sufixo": "",
    "zerar_anualmente": true
  },
  "series": {
    "series_padrao": ["Escrituras", "Procuracoes"],
    "permitir_novas": true
  }
}
```

---

## Cypress Commands Customizados

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.visit('/login');
  cy.get('[data-cy=input-email]').type(email);
  cy.get('[data-cy=input-password]').type(password);
  cy.get('[data-cy=btn-entrar]').click();
  cy.url().should('include', '/dashboard');
});

Cypress.Commands.add('criarCompetencia', (fixture: string) => {
  cy.visit('/configuracoes/competencias');
  cy.get('[data-cy=btn-adicionar]').click();

  cy.fixture(fixture).then((competencia) => {
    cy.get('[data-cy=select-tipo]').select(competencia.tipo);
    cy.get('[data-cy=input-nome]').type(competencia.nome_personalizado);
    // ... preencher demais campos
    cy.get('[data-cy=btn-salvar]').click();
  });

  cy.get('[data-cy=toast]').should('contain', 'sucesso');
});
```

---

## Configuracao Cypress

```typescript
// cypress.config.ts
import { defineConfig } from 'cypress';
import { query } from './cypress/tasks/db';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    setupNodeEvents(on, config) {
      // Task para query no banco
      on('task', {
        'db:query': ({ sql, params }) => query(sql, params),
        'db:seed': (seedName) => {
          const fs = require('fs');
          const path = require('path');
          const seedPath = path.join(__dirname, 'seeds', `${seedName}.sql`);
          const sql = fs.readFileSync(seedPath, 'utf8');
          return query(sql);
        }
      });
    }
  }
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-SEED-01 | TC-E2E-01 | Tenant limpo para criacao |
| MT-E2E-SEED-02 | TC-E2E-02 | Uma competencia para edicao |
| MT-E2E-SEED-03 | TC-E2E-03 | Duas competencias para desativar |
| MT-E2E-SEED-05 | TC-E2E-07 | Dois tenants para teste cross-tenant |
| MT-E2E-FIXTURE-01 | TC-E2E-01 | Dados de competencia NOTAS |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
