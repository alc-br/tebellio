# Massa de Teste E2E - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**TC Relacionado:** TC-RF063-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 2 | MT-E2E-USER-01, MT-E2E-USER-02 |
| Tenants E2E | 2 | MT-E2E-TENANT-A, MT-E2E-TENANT-B |
| Livros E2E | 4 | MT-E2E-LIVRO-* |
| Atos E2E | 5 | Distribuidos entre livros |
| Autorizacoes | 1 | MT-E2E-AUTORIZACAO-01 |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Scripts de seed garantem estado consistente antes dos testes.

---

## Tenants E2E

### MT-E2E-TENANT-A - Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |

---

### MT-E2E-TENANT-B - Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |

---

## Usuarios E2E

### MT-E2E-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-E2E-TENANT-A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador"] |

**Uso:** TC-E2E-01 a TC-E2E-09

---

### MT-E2E-USER-02 - Operador Sem Permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **Tenant** | MT-E2E-TENANT-A |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Roles** | ["Operador"] |

**Uso:** Testes de permissao

---

## Livros E2E

### MT-E2E-LIVRO-01 - Livro Aberto (para fechar)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-E2E-TENANT-A |
| **Numero** | 1 |
| **Status** | ABERTO |
| **Total Folhas** | 500 |
| **Folhas Utilizadas** | 450 |
| **Total Atos** | 500 |

**Uso:** TC-E2E-01 (criar novo durante teste)

---

### MT-E2E-LIVRO-02 - Livro Fechado

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Tenant** | MT-E2E-TENANT-A |
| **Numero** | 2 |
| **Status** | FECHADO |
| **Data Encerramento** | 2024-11-30 |
| **Motivo** | ENCERRAMENTO_ANUAL |
| **Termo ID** | 550e8400-e29b-41d4-a716-446655440200 |

**Uso:** TC-E2E-02 (visualizar termo), TC-E2E-03 (retificacao), TC-E2E-07 (reabertura)

---

### MT-E2E-LIVRO-03 - Livro com Pendencias

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | MT-E2E-TENANT-A |
| **Status** | ABERTO |
| **Total Atos** | 5 |
| **Atos Rascunho** | 2 |

**Uso:** TC-E2E-06 (bloquear fechamento)

---

### MT-E2E-LIVRO-04 - Livro Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-LIVRO-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Tenant** | MT-E2E-TENANT-B |
| **Status** | ABERTO |

**Uso:** TC-E2E-09 (cross-tenant)

---

## Atos E2E

### Atos do Livro Fechado

| ID | UUID | Livro | Numero | Status |
|----|------|-------|--------|--------|
| MT-E2E-ATO-01 | uuid-ato-01 | MT-E2E-LIVRO-02 | 100 | FINALIZADO |
| MT-E2E-ATO-02 | uuid-ato-02 | MT-E2E-LIVRO-02 | 101 | FINALIZADO |

**Uso:** TC-E2E-03 (retificacao)

---

### Atos em Rascunho

| ID | UUID | Livro | Numero | Status |
|----|------|-------|--------|--------|
| MT-E2E-ATO-03 | uuid-ato-03 | MT-E2E-LIVRO-03 | 1 | RASCUNHO |
| MT-E2E-ATO-04 | uuid-ato-04 | MT-E2E-LIVRO-03 | 2 | RASCUNHO |

**Uso:** TC-E2E-06 (pendencias)

---

## Autorizacoes

### MT-E2E-AUTORIZACAO-01 - Autorizacao Aprovada

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-AUTORIZACAO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440300 |
| **Livro** | MT-E2E-LIVRO-02 |
| **Status** | APROVADA |
| **Motivo** | ERRO_FECHAMENTO |
| **Justificativa** | Livro fechado por engano |

**Uso:** TC-E2E-07 (reabrir com autorizacao)

---

## Scripts de Seed

### seed-e2e-rf063.sql

```sql
-- ================================================
-- SEED E2E - RF063
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM retificacoes WHERE ato_id IN (
  SELECT id FROM atos WHERE livro_id IN (
    SELECT id FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
  )
);
DELETE FROM atos WHERE livro_id IN (
  SELECT id FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
);
DELETE FROM termos_encerramento WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000';
DELETE FROM autorizacoes_reabertura WHERE livro_id IN (
  SELECT id FROM livros WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
);
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- TENANTS
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', NOW()),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', NOW());

-- USUARIOS
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$hash', 'Admin A', 'ATIVO', '["Admin"]', NOW()),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', '$2b$12$hash', 'Operador A', 'ATIVO', '["Operador"]', NOW());

-- LIVROS
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, status, total_folhas, folhas_utilizadas, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'ESCRITURAS', 'NOTAS', 'ABERTO', 500, 450, NOW()),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 2, 'ESCRITURAS', 'NOTAS', 'FECHADO', 500, 500, '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 3, 'PROCURACOES', 'NOTAS', 'ABERTO', 500, 100, NOW()),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440001', 1, 'ESCRITURAS', 'NOTAS', 'ABERTO', 500, 200, NOW());

-- ATOS
INSERT INTO atos (id, livro_id, numero, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440150', '550e8400-e29b-41d4-a716-446655440101', 100, 'ESCRITURA_COMPRA_VENDA', 'FINALIZADO', '2024-06-01'),
('550e8400-e29b-41d4-a716-446655440151', '550e8400-e29b-41d4-a716-446655440102', 1, 'PROCURACAO', 'RASCUNHO', NOW()),
('550e8400-e29b-41d4-a716-446655440152', '550e8400-e29b-41d4-a716-446655440102', 2, 'PROCURACAO', 'RASCUNHO', NOW());

-- TERMOS DE ENCERRAMENTO
INSERT INTO termos_encerramento (id, livro_id, tenant_id, status, pdf_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'PENDENTE_ASSINATURA', '/termos/termo-livro-2.pdf', '2024-11-30');

-- AUTORIZACOES
INSERT INTO autorizacoes_reabertura (id, livro_id, solicitante_id, status, motivo, justificativa, created_at, aprovado_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440010', 'APROVADA', 'ERRO_FECHAMENTO', 'Fechado por engano', NOW(), NOW());
```

---

## Cypress Commands

### Login Command

```typescript
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email], () => {
    cy.visit('/login');
    cy.get('[data-testid="email-input"]').type(email);
    cy.get('[data-testid="password-input"]').type(password);
    cy.get('[data-testid="login-button"]').click();
    cy.url().should('include', '/dashboard');
  });
});
```

### DB Query Command

```typescript
Cypress.Commands.add('dbQuery', (query: string, values?: any[]) => {
  return cy.task('db:query', { query, values });
});
```

---

## Configuracao Cypress

### cypress.config.ts

```typescript
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    env: {
      DB_HOST: 'localhost',
      DB_NAME: 'ged_test',
      DB_USER: 'postgres',
      DB_PASSWORD: 'postgres'
    },
    setupNodeEvents(on, config) {
      require('./cypress/plugins')(on, config);
      return config;
    }
  }
});
```

---

## Checklist Pre-Execucao

- [ ] Ambiente de teste disponivel
- [ ] Banco de dados resetado
- [ ] Seed executado com sucesso
- [ ] Usuarios criados
- [ ] Livros distribuidos corretamente
- [ ] API rodando

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-09 | Usuario principal |
| MT-E2E-LIVRO-01 | TC-E2E-01 | Criar durante teste |
| MT-E2E-LIVRO-02 | TC-E2E-02, TC-E2E-03, TC-E2E-07 | Livro fechado |
| MT-E2E-LIVRO-03 | TC-E2E-06 | Com pendencias |
| MT-E2E-LIVRO-04 | TC-E2E-09 | Cross-tenant |
| MT-E2E-AUTORIZACAO-01 | TC-E2E-07 | Reabertura |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
