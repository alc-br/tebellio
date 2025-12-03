# Massa de Teste E2E - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**TC Relacionado:** TC-RF052-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios E2E | 2 | MT-E2E-USER-01, MT-E2E-USER-02 |
| Configuracoes | 2 | MT-E2E-CONFIG-01, MT-E2E-CONFIG-TENANT-B |
| Atividades | 1 conjunto | MT-E2E-ATIVIDADES |
| Relatorios Gerados | 1 | MT-E2E-RELATORIO-TENANT-B |

---

## Principio de Massa E2E

> **E2E usa dados REAIS no banco de dados.**
> Nao ha mocks de API. Ambiente de staging/test com dados pre-populados.

---

## Usuarios E2E

### MT-E2E-USER-01 - Admin Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador"] |

---

### MT-E2E-USER-02 - Admin Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin"] |

---

## Configuracoes

### MT-E2E-CONFIG-01 - Configuracao Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-CONFIG-01 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | Tenant A |
| **Tipo** | ATIVIDADE_DIARIA |
| **Periodicidade** | DIARIO |
| **Ativo** | true |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo)
VALUES (
  '650e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATIVIDADE_DIARIA',
  'DIARIO',
  '06:00:00',
  'PDF',
  '["admin@cartorio-a.com.br"]',
  true
);
```

---

### MT-E2E-CONFIG-TENANT-B - Configuracao Tenant B (para teste cross-tenant)

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-CONFIG-TENANT-B |
| **UUID** | 650e8400-e29b-41d4-a716-446655440999 |
| **Tenant** | Tenant B |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo)
VALUES (
  '650e8400-e29b-41d4-a716-446655440999',
  '550e8400-e29b-41d4-a716-446655440001',
  'ATIVIDADE_DIARIA',
  'DIARIO',
  '08:00:00',
  'PDF',
  '["admin@cartorio-b.com.br"]',
  true
);
```

---

## Atividades

### MT-E2E-ATIVIDADES - Atividades para Relatorios

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-ATIVIDADES |
| **Tenant** | Tenant A |
| **Periodo** | Ultimos 30 dias |
| **Total** | ~500 registros |

```sql
INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data, detalhes)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATO', 'UPLOAD', 'EDICAO'])[floor(random() * 3 + 1)],
  '550e8400-e29b-41d4-a716-446655440010',
  NOW() - (random() * interval '30 days'),
  jsonb_build_object(
    'descricao', 'Atividade E2E',
    'numero', floor(random() * 1000)
  )
FROM generate_series(1, 500);
```

---

## Relatorios Gerados

### MT-E2E-RELATORIO-TENANT-B - Relatorio de Outro Tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-RELATORIO-TENANT-B |
| **UUID** | 850e8400-e29b-41d4-a716-446655440999 |
| **Tenant** | Tenant B |

**Uso:** Testar bloqueio de download cross-tenant

```sql
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status)
VALUES (
  '850e8400-e29b-41d4-a716-446655440999',
  '550e8400-e29b-41d4-a716-446655440001',
  'ATIVIDADE_DIARIA',
  '2025-11-30',
  '2025-11-30',
  'PDF',
  245678,
  'Sistema',
  'CONCLUIDO'
);
```

---

## Scripts de Seed

### Seed Completo

```sql
-- ================================================
-- SEED E2E - RF052
-- ================================================

-- Limpar dados E2E
DELETE FROM relatorios_gerados WHERE tenant_id IN ('tenant-a-id', 'tenant-b-id');
DELETE FROM relatorio_configuracoes WHERE tenant_id IN ('tenant-a-id', 'tenant-b-id');
DELETE FROM atividades WHERE tenant_id IN ('tenant-a-id', 'tenant-b-id');

-- CONFIGURACOES
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo) VALUES
('650e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'ATIVIDADE_DIARIA', 'DIARIO', '06:00:00', 'PDF', '["admin@cartorio-a.com.br"]', true),
('650e8400-e29b-41d4-a716-446655440999', '550e8400-e29b-41d4-a716-446655440001', 'ATIVIDADE_DIARIA', 'DIARIO', '08:00:00', 'PDF', '["admin@cartorio-b.com.br"]', true);

-- ATIVIDADES (Tenant A)
INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATO', 'UPLOAD'])[floor(random() * 2 + 1)],
  '550e8400-e29b-41d4-a716-446655440010',
  NOW() - (random() * interval '30 days')
FROM generate_series(1, 500);

-- RELATORIO TENANT B
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status) VALUES
('850e8400-e29b-41d4-a716-446655440999', '550e8400-e29b-41d4-a716-446655440001', 'ATIVIDADE_DIARIA', '2025-11-30', '2025-11-30', 'PDF', 245678, 'Sistema', 'CONCLUIDO');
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

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | TC-E2E-01 a TC-E2E-10 | Usuario principal |
| MT-E2E-CONFIG-01 | TC-E2E-01, TC-E2E-04 | Configuracao valida |
| MT-E2E-CONFIG-TENANT-B | TC-E2E-10 | Teste cross-tenant |
| MT-E2E-ATIVIDADES | TC-E2E-02, TC-E2E-03 | Dados para relatorios |
| MT-E2E-RELATORIO-TENANT-B | TC-E2E-11 | Bloqueio de download |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
