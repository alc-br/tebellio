# Massa de Teste E2E - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**TC Relacionado:** TC-RF015-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 3 | MT-E2E-USER-* |
| PDFs de Teste | 5 | MT-E2E-PDF-* |
| Livros | 2 | MT-E2E-LIVRO-* |
| Jobs | 2 | MT-E2E-JOB-* |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados e storage.**
> Nao ha mocks. Ambiente de staging/test com dados pre-populados.
> Scripts de seed/reset garantem estado consistente antes dos testes.

---

## Usuarios E2E

### MT-E2E-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | Tenant A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador", "BulkUpload"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles)
VALUES ('550e8400-e29b-41d4-a716-446655440010',
        '550e8400-e29b-41d4-a716-446655440000',
        'admin@cartorio-a.com.br',
        '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
        'Admin Cartorio A', 'ATIVO',
        '["Admin", "Operador", "BulkUpload"]');
```

**Uso:** TC-E2E-01 a TC-E2E-09

---

### MT-E2E-USER-02 - Operador Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | Tenant B |
| **Email** | operador@cartorio-b.com.br |
| **Senha** | Oper@123 |

**Uso:** TC-E2E-09 (teste cross-tenant)

---

### MT-E2E-USER-READER - Leitor sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-READER |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Email** | leitor@cartorio-a.com.br |
| **Senha** | Leitor@123 |
| **Roles** | ["Leitor"] |

**Uso:** TC-E2E-10 (teste de permissoes)

---

## PDFs de Teste

### MT-E2E-PDF-100 - PDF com 100 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-PDF-100 |
| **Arquivo** | livro-100-paginas.pdf |
| **Tamanho** | 15 MB |
| **Paginas** | 100 |
| **Localizacao** | cypress/fixtures/pdfs/ |

**Geracao:**
```bash
# Usando ImageMagick
convert -density 150 -size 1754x2480 \
  xc:white -pointsize 48 \
  -annotate +100+100 'Pagina %p de 100' \
  -duplicate 99 \
  cypress/fixtures/pdfs/livro-100-paginas.pdf
```

**Uso:** TC-E2E-01

---

### MT-E2E-PDF-50 - PDF com 50 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-PDF-50 |
| **Arquivo** | livro-50-paginas.pdf |
| **Tamanho** | 7 MB |
| **Paginas** | 50 |

**Uso:** TC-E2E-02

---

### MT-E2E-PDF-200 - PDF com 200 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-PDF-200 |
| **Arquivo** | livro-200-paginas.pdf |
| **Tamanho** | 30 MB |
| **Paginas** | 200 |

**Uso:** TC-E2E-03 (monitoramento de progresso)

---

### MT-E2E-PDF-2000 - PDF no limite (2000 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-PDF-2000 |
| **Arquivo** | livro-2000-paginas.pdf |
| **Tamanho** | 450 MB |
| **Paginas** | 2000 |

**Uso:** TC-E2E-06

---

### MT-E2E-PDF-600MB - PDF acima do limite

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-PDF-600MB |
| **Arquivo** | livro-600mb.pdf |
| **Tamanho** | 600 MB |
| **Paginas** | 2500 |

**Uso:** TC-E2E-07 (testar rejeicao)

---

## Livros E2E

### MT-E2E-LIVRO-01 - Livro Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | Tenant A |
| **Numero** | 1 |
| **Tipo** | ESCRITURAS |
| **Status** | ABERTO |
| **Paginas Atuais** | 50 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, status, paginas_count)
VALUES ('550e8400-e29b-41d4-a716-446655440100',
        '550e8400-e29b-41d4-a716-446655440000',
        1, 'ESCRITURAS', 'ABERTO', 50);

-- Criar 50 paginas pre-existentes
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  generate_series,
  NOW()
FROM generate_series(1, 50);
```

---

### MT-E2E-LIVRO-02 - Livro Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440999 |
| **Tenant** | Tenant B |

**Uso:** Teste cross-tenant

---

## Jobs E2E

### MT-E2E-JOB-TENANT-B - Job do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-JOB-TENANT-B |
| **UUID** | bulk-job-tenant-b-999 |
| **Tenant** | Tenant B |
| **Status** | REVIEWING |

```sql
INSERT INTO bulk_jobs (id, tenant_id, user_id, status, total_pages)
VALUES ('bulk-job-tenant-b-999',
        '550e8400-e29b-41d4-a716-446655440001',
        '550e8400-e29b-41d4-a716-446655440011',
        'REVIEWING', 50);
```

**Uso:** TC-E2E-09 (bloqueio cross-tenant)

---

## Scripts de Setup

### Seed E2E

```sql
-- ================================================
-- SEED E2E - RF015
-- ================================================

-- Limpar dados anteriores
DELETE FROM bulk_pages WHERE job_id LIKE 'bulk-job-%';
DELETE FROM bulk_jobs WHERE id LIKE 'bulk-job-%';
DELETE FROM paginas WHERE livro_id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440999'
);
DELETE FROM livros WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440999'
);

-- ================================================
-- LIVROS
-- ================================================

-- Livro Tenant A
INSERT INTO livros (id, tenant_id, numero, tipo, status, paginas_count, created_at)
VALUES ('550e8400-e29b-41d4-a716-446655440100',
        '550e8400-e29b-41d4-a716-446655440000',
        1, 'ESCRITURAS', 'ABERTO', 50, NOW());

-- Paginas pre-existentes
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  generate_series,
  NOW()
FROM generate_series(1, 50);

-- Livro Tenant B
INSERT INTO livros (id, tenant_id, numero, tipo, status, created_at)
VALUES ('550e8400-e29b-41d4-a716-446655440999',
        '550e8400-e29b-41d4-a716-446655440001',
        1, 'ESCRITURAS', 'ABERTO', NOW());

-- ================================================
-- JOBS
-- ================================================

-- Job do Tenant B (para teste cross-tenant)
INSERT INTO bulk_jobs (id, tenant_id, user_id, status, total_pages, created_at)
VALUES ('bulk-job-tenant-b-999',
        '550e8400-e29b-41d4-a716-446655440001',
        '550e8400-e29b-41d4-a716-446655440011',
        'REVIEWING', 50, NOW());

-- ================================================
-- FIM DO SEED
-- ================================================
```

---

## Configuracao Cypress

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    specPattern: 'cypress/e2e/**/*.cy.{js,ts}',
    supportFile: 'cypress/support/e2e.ts',
    fixturesFolder: 'cypress/fixtures',
    viewportWidth: 1920,
    viewportHeight: 1080,
    video: true,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 10000,
    requestTimeout: 30000,
    responseTimeout: 60000,
    env: {
      DB_HOST: 'localhost',
      DB_PORT: 5432,
      DB_NAME: 'ged_test',
      DB_USER: 'postgres',
      DB_PASSWORD: 'postgres'
    },
    setupNodeEvents(on, config) {
      // DB tasks
      require('./cypress/plugins/db-tasks')(on, config);

      // File upload plugin
      require('cypress-file-upload/plugin')(on);

      return config;
    }
  }
});
```

---

### Cypress Commands

```typescript
// cypress/support/commands.ts

import 'cypress-file-upload';

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email], () => {
    cy.visit('/login');
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="password-input"]').type(password);
    cy.get('[data-testid="login-button"]').click();
    cy.url().should('include', '/dashboard');
  });
});

Cypress.Commands.add('bulkUpload', (pdfFile: string, options: any) => {
  cy.visit('/bulk-upload');
  cy.get('[data-testid="livro-select"]').select(options.livro);

  if (options.paginaInicial) {
    cy.get('[data-testid="pagina-inicial"]').clear().type(String(options.paginaInicial));
  }

  cy.get('[data-testid="dropzone"]').attachFile({
    filePath: `pdfs/${pdfFile}`,
    mimeType: 'application/pdf'
  });

  cy.get('[data-testid="submit-button"]').click();
  cy.url().should('match', /\/bulk-upload\/bulk-job-\w+/);
});

Cypress.Commands.add('waitForJobStatus', (status: string, options = {}) => {
  const timeout = options.timeout || 180000;
  cy.get('[data-testid="job-status"]', { timeout })
    .should('contain', status);
});

// Tipagem
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>;
      bulkUpload(pdfFile: string, options: any): Chainable<void>;
      waitForJobStatus(status: string, options?: any): Chainable<void>;
    }
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-09 | Usuario principal |
| MT-E2E-USER-READER | TC-E2E-10 | Usuario sem permissao |
| MT-E2E-PDF-100 | TC-E2E-01 | Upload padrao |
| MT-E2E-PDF-50 | TC-E2E-02 | Upload com exclusao |
| MT-E2E-PDF-200 | TC-E2E-03 | Monitoramento |
| MT-E2E-PDF-2000 | TC-E2E-06 | Teste de limite |
| MT-E2E-PDF-600MB | TC-E2E-07 | Teste de rejeicao |
| MT-E2E-LIVRO-01 | TC-E2E-01, TC-E2E-02 | Livro destino |
| MT-E2E-JOB-TENANT-B | TC-E2E-09 | Bloqueio cross-tenant |

---

## Checklist Pre-Execucao

- [ ] Ambiente de staging disponivel
- [ ] Banco de dados resetado e seedado
- [ ] Workers de background rodando
- [ ] Storage configurado e acessivel
- [ ] PDFs de teste gerados em cypress/fixtures/pdfs/
- [ ] Usuarios criados com senhas corretas
- [ ] Livros criados com dados corretos

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
