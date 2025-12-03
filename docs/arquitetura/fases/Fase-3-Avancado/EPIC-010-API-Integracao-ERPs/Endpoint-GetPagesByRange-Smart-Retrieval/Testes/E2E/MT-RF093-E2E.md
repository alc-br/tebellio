# Massa de Teste E2E - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**TC Relacionado:** TC-RF093-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios de Teste | 2 | MT-USER-E2E-01, MT-USER-E2E-02 |
| Dados de Setup | 5+ | Conforme necessidade |
| ERP Mock Data | 3+ | MT-ERP-01 a MT-ERP-03 |

---

## Usuarios de Teste E2E

### MT-USER-E2E-01 - Usuario Admin para E2E

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-E2E-01 |
| **Email** | e2e-admin@test.com |
| **Senha** | Test@123 |
| **Tenant** | e2e-tenant-001 |
| **Roles** | Admin, API_User |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, roles, status)
VALUES (
  'e2e-user-001',
  'e2e-tenant-001',
  'e2e-admin@test.com',
  '$2b$12$hashedPassword',
  '["Admin", "API_User"]',
  'ATIVO'
);
```

---

## ERP Mock Data

### MT-ERP-01 - Resposta de sucesso do ERP

```json
{
  "status": "success",
  "id": "erp-record-001",
  "timestamp": "2025-12-01T10:00:00Z",
  "data": {
    "campo1": "valor1",
    "campo2": "valor2"
  }
}
```

---

### MT-ERP-02 - Resposta de erro do ERP

```json
{
  "status": "error",
  "code": "ERP_VALIDATION_ERROR",
  "message": "Dados invalidos",
  "timestamp": "2025-12-01T10:00:00Z"
}
```

---

## Dados de Setup E2E

```sql
-- Setup completo para testes E2E
-- Incluindo usuarios, tenants, permissoes, dados iniciais

BEGIN;

-- Cleanup
DELETE FROM users WHERE email LIKE '%@test.com';
DELETE FROM tenants WHERE id LIKE 'e2e-tenant-%';

-- Setup
INSERT INTO tenants (id, nome, status) VALUES
('e2e-tenant-001', 'E2E Tenant', 'ATIVO');

INSERT INTO users (id, tenant_id, email, password_hash, roles, status) VALUES
('e2e-user-001', 'e2e-tenant-001', 'e2e-admin@test.com', '$2b$12$hash', '["Admin"]', 'ATIVO');

COMMIT;
```

---

## Comandos Cypress/Playwright

```typescript
// cypress/support/commands.ts

Cypress.Commands.add('loginE2E', (email, password) => {
  cy.visit('/login');
  cy.get('[data-testid="email"]').type(email);
  cy.get('[data-testid="password"]').type(password);
  cy.get('[data-testid="login-button"]').click();
  cy.url().should('include', '/dashboard');
});

Cypress.Commands.add('authViaAPI', () => {
  cy.request({
    method: 'POST',
    url: '/api/auth/login',
    body: {
      email: 'e2e-admin@test.com',
      password: 'Test@123'
    }
  }).then((resp) => {
    window.localStorage.setItem('auth_token', resp.body.token);
  });
});
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
