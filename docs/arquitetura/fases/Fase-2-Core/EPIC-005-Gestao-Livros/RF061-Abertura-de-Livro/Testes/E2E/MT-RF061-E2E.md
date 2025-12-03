# Massa de Teste E2E - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**TC Relacionado:** TC-RF061-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 1 | MT-E2E-USER-ADMIN |
| Tipos de Livro | 2 | MT-E2E-TIPO-01, MT-E2E-TIPO-NOVO |
| Series | 2 | MT-E2E-SERIE-SEDE, MT-E2E-SERIE-NOVA |
| Livros | 5 | MT-E2E-LIVRO-001 a MT-E2E-LIVRO-025 |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Ambiente de staging/test com dados pre-populados via seed.

---

## Usuarios

### MT-E2E-USER-ADMIN - Admin Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador"] |

---

## Tipos de Livro

### MT-E2E-TIPO-01 - Livro A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TIPO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Nome** | Livro A - Nascimentos |
| **Codigo** | A |
| **Limite Folhas Padrao** | 500 |

---

## Series

### MT-E2E-SERIE-SEDE - Serie Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-SERIE-SEDE |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Nome** | SEDE |
| **Codigo** | 001 |
| **Livros** | 5 (001, 005, 010, 020, 025) |

---

## Livros

### MT-E2E-LIVRO-025 - Livro 025 (Ultimo)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-025 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Numero** | 25 |
| **Serie** | MT-E2E-SERIE-SEDE |
| **Status** | ENCERRADO (para testes de sequencia) |

**Nota:** Para TC-E2E-05, status muda para ABERTO via script

---

## Scripts de Seed

### seed-e2e-rf061.sql

```sql
-- ================================================
-- SEED E2E - RF061
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM series WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM tipos_livro WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';

-- Tipos de Livro
INSERT INTO tipos_livro (id, tenant_id, nome, codigo, limite_folhas_padrao, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'Livro A - Nascimentos', 'A', 500, 'ATIVO', NOW());

-- Series
INSERT INTO series (id, tenant_id, nome, codigo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'SEDE', '001', 'ATIVA', NOW());

-- Livros
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 1, 'ENCERRADO', 'SIMPLES', 500, 500, '2020-01-01', NOW()),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 5, 'ENCERRADO', 'SIMPLES', 500, 500, '2021-01-01', NOW()),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 10, 'ENCERRADO', 'SIMPLES', 500, 500, '2022-01-01', NOW()),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 20, 'ENCERRADO', 'SIMPLES', 500, 500, '2023-01-01', NOW()),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 25, 'ENCERRADO', 'SIMPLES', 500, 120, '2024-01-01', NOW());
```

---

## Cypress Commands

### Custom Commands

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email], () => {
    cy.visit('/login');
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="password-input"]').type(password);
    cy.get('[data-testid="login-button"]').click();
    cy.url().should('include', '/dashboard');
  });
});

Cypress.Commands.add('abrirLivro', (tipo: string, serie: string, numero?: number) => {
  cy.visit('/livros');
  cy.get('[data-testid="btn-abrir-livro"]').click();

  // Step 1: Tipo
  cy.get(`[data-testid="tipo-${tipo}"]`).click();
  cy.get('[data-testid="btn-proximo"]').click();

  // Step 2: Serie
  cy.get(`[data-testid="serie-${serie}"]`).click();
  cy.get('[data-testid="btn-proximo"]').click();

  // Step 3: Configuracoes
  if (numero) {
    cy.get('[data-testid="input-numero"]').clear().type(String(numero));
  }
  cy.get('[data-testid="btn-criar-livro"]').click();
});
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-ADMIN | Todos | Usuario principal |
| MT-E2E-TIPO-01 | TC-E2E-01, TC-E2E-02 | Tipo padrao |
| MT-E2E-SERIE-SEDE | Todos | Serie principal |
| MT-E2E-LIVRO-025 | TC-E2E-02, TC-E2E-05, TC-E2E-06 | Livro de referencia |

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste/staging disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados
- [ ] Tipos e series cadastrados
- [ ] Livros de teste existem
- [ ] API rodando

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
