# Massa de Teste Backend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**TC Relacionado:** TC-RF052-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 3 | MT-USER-01 a MT-USER-03 |
| Configuracoes de Relatorio | 5 | MT-CONFIG-01 a MT-CONFIG-05 |
| Atividades | 2 conjuntos | MT-ATIVIDADES, MT-ATIVIDADES-LARGE |
| Logs de Acesso | 1 conjunto | MT-LOGS-ACESSO |
| Relatorios Gerados | 1 conjunto | MT-RELATORIOS-HISTORICO |

---

## Usuarios

### MT-USER-01 - Admin Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Roles** | ["Admin", "Operador"] |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Administrador Cartorio A',
  'ATIVO',
  '["Admin", "Operador"]',
  NOW()
);
```

---

### MT-USER-02 - Operador Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Nome** | Operador Cartorio A |
| **Roles** | ["Operador"] |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  'operador@cartorio-a.com.br',
  '$2b$12$hashedPasswordB',
  'Operador Cartorio A',
  'ATIVO',
  '["Operador"]',
  NOW()
);
```

---

### MT-USER-03 - Admin Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio B |
| **Roles** | ["Admin"] |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440012',
  '550e8400-e29b-41d4-a716-446655440001',
  'admin@cartorio-b.com.br',
  '$2b$12$hashedPasswordC',
  'Administrador Cartorio B',
  'ATIVO',
  '["Admin"]',
  NOW()
);
```

---

## Configuracoes de Relatorio

### MT-CONFIG-01 - Relatorio Diario de Atividade

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-01 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Tipo** | ATIVIDADE_DIARIA |
| **Periodicidade** | DIARIO |
| **Horario** | 06:00 |
| **Formato** | PDF |
| **Destinatarios** | ["admin@cartorio-a.com.br"] |
| **Ativo** | true |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  'ATIVIDADE_DIARIA',
  'DIARIO',
  '06:00:00',
  'PDF',
  '["admin@cartorio-a.com.br"]',
  true,
  NOW()
);
```

---

### MT-CONFIG-02 - Relatorio Semanal de Acessos

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-02 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440101 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Tipo** | ACESSOS |
| **Periodicidade** | SEMANAL |
| **Horario** | 06:00 |
| **Formato** | EXCEL |
| **Destinatarios** | ["admin@cartorio-a.com.br", "gerente@cartorio-a.com.br"] |
| **Ativo** | true |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  'ACESSOS',
  'SEMANAL',
  '06:00:00',
  'EXCEL',
  '["admin@cartorio-a.com.br", "gerente@cartorio-a.com.br"]',
  true,
  NOW()
);
```

---

### MT-CONFIG-03 - Relatorio Mensal de Erros (Desativado)

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-03 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Tipo** | ERROS |
| **Periodicidade** | MENSAL |
| **Horario** | 06:00 |
| **Formato** | PDF |
| **Destinatarios** | ["admin@cartorio-a.com.br"] |
| **Ativo** | false |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440000',
  'ERROS',
  'MENSAL',
  '06:00:00',
  'PDF',
  '["admin@cartorio-a.com.br"]',
  false,
  NOW()
);
```

---

### MT-CONFIG-04 - Relatorio Diario Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-04 |
| **UUID** | 650e8400-e29b-41d4-a716-446655440103 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 |
| **Tipo** | ATIVIDADE_DIARIA |
| **Periodicidade** | DIARIO |
| **Horario** | 08:00 |
| **Formato** | PDF |
| **Destinatarios** | ["admin@cartorio-b.com.br"] |
| **Ativo** | true |

```sql
INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo, created_at)
VALUES (
  '650e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440001',
  'ATIVIDADE_DIARIA',
  'DIARIO',
  '08:00:00',
  'PDF',
  '["admin@cartorio-b.com.br"]',
  true,
  NOW()
);
```

---

### MT-CONFIG-05 - Configuracao de Teste (Invalida)

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-INVALID |
| **Dados** | Para testes de validacao |

**Uso:** Configuracoes com emails invalidos, destinatarios vazios, etc.

```json
{
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "horario": "06:00",
  "formato": "PDF",
  "destinatarios": ["email-invalido", "admin@cartorio.com.br"]
}
```

---

## Atividades

### MT-ATIVIDADES - Atividades do Tenant A (30 dias)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ATIVIDADES |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Periodo** | Ultimos 30 dias |
| **Total Registros** | ~1000 |

#### Distribuicao

| Tipo | Quantidade | Observacao |
|------|------------|------------|
| Atos Lavrados | 450 | ~15 por dia |
| Uploads | 1230 | ~41 por dia |
| Edicoes | 320 | ~11 por dia |
| Logins | 245 | Multiplos usuarios |
| Erros | 15 | Poucos erros |

```sql
-- Script de seed simplificado
INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data, detalhes)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATO', 'UPLOAD', 'EDICAO'])[floor(random() * 3 + 1)],
  '550e8400-e29b-41d4-a716-446655440010',
  NOW() - (random() * interval '30 days'),
  '{"descricao": "Atividade de teste"}'
FROM generate_series(1, 1000);
```

---

### MT-ATIVIDADES-LARGE - Dataset Grande (1 ano)

| Campo | Valor |
|-------|-------|
| **ID** | MT-ATIVIDADES-LARGE |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Periodo** | 1 ano |
| **Total Registros** | ~120.000 |

**Uso:** Testar performance e geracao em background

```sql
INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data, detalhes)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATO', 'UPLOAD', 'EDICAO'])[floor(random() * 3 + 1)],
  '550e8400-e29b-41d4-a716-446655440010',
  NOW() - (random() * interval '365 days'),
  '{"descricao": "Atividade historica"}'
FROM generate_series(1, 120000);
```

---

### MT-ATIVIDADES-MULTI-TENANT - Dados Multiplos Tenants

| Campo | Valor |
|-------|-------|
| **ID** | MT-ATIVIDADES-MULTI-TENANT |
| **Tenants** | Tenant A e Tenant B |

**Distribuicao:**
- Tenant A: 1000 registros
- Tenant B: 500 registros

**Uso:** Validar isolamento multi-tenant

```sql
-- Tenant A
INSERT INTO atividades (id, tenant_id, tipo, data)
SELECT gen_random_uuid(), '550e8400-e29b-41d4-a716-446655440000', 'ATO', NOW() - (random() * interval '30 days')
FROM generate_series(1, 1000);

-- Tenant B
INSERT INTO atividades (id, tenant_id, tipo, data)
SELECT gen_random_uuid(), '550e8400-e29b-41d4-a716-446655440001', 'ATO', NOW() - (random() * interval '30 days')
FROM generate_series(1, 500);
```

---

## Logs de Acesso

### MT-LOGS-ACESSO - Logs de Login/Logout

| Campo | Valor |
|-------|-------|
| **ID** | MT-LOGS-ACESSO |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Periodo** | Ultimos 7 dias |
| **Total** | 245 logins |

#### Distribuicao

| Tipo | Quantidade |
|------|------------|
| Login Sucesso | 238 |
| Login Falha | 7 |
| Logout | 220 |

```sql
INSERT INTO access_logs (id, tenant_id, usuario_id, tipo, sucesso, ip_address, data)
VALUES
-- Logins bem-sucedidos
('750e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', 'LOGIN', true, '192.168.1.100', NOW() - interval '1 day'),
('750e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', 'LOGIN', true, '192.168.1.100', NOW() - interval '2 days'),
-- Login com falha
('750e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', 'LOGIN', false, '192.168.1.100', NOW() - interval '3 days'),
-- Logout
('750e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', 'LOGOUT', true, '192.168.1.100', NOW() - interval '1 day');

-- Script para popular mais logs
INSERT INTO access_logs (id, tenant_id, usuario_id, tipo, sucesso, ip_address, data)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440010',
  (ARRAY['LOGIN', 'LOGOUT'])[floor(random() * 2 + 1)],
  CASE WHEN random() > 0.03 THEN true ELSE false END, -- 97% sucesso
  '192.168.1.100',
  NOW() - (random() * interval '7 days')
FROM generate_series(1, 245);
```

---

## Relatorios Gerados (Historico)

### MT-RELATORIOS-HISTORICO - Relatorios Anteriores

| Campo | Valor |
|-------|-------|
| **ID** | MT-RELATORIOS-HISTORICO |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Quantidade** | 15 relatorios |

#### Exemplos

```sql
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at)
VALUES
-- Relatorio automatico diario
('850e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'ATIVIDADE_DIARIA', '2025-11-30', '2025-11-30', 'PDF', 245678, 'Sistema', 'ENVIADO', '2025-12-01 06:00:00'),
-- Relatorio manual semanal
('850e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'ACESSOS', '2025-11-24', '2025-11-30', 'EXCEL', 189234, 'Admin', 'CONCLUIDO', '2025-11-30 14:30:00'),
-- Relatorio com falha no envio
('850e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'ERROS', '2025-11-01', '2025-11-30', 'PDF', 156789, 'Sistema', 'FALHA_ENVIO', '2025-12-01 06:00:00');

-- Mais relatorios
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATIVIDADE_DIARIA', 'ACESSOS', 'ERROS'])[floor(random() * 3 + 1)],
  NOW() - interval '30 days',
  NOW() - interval '30 days',
  (ARRAY['PDF', 'EXCEL'])[floor(random() * 2 + 1)],
  floor(random() * 500000 + 100000),
  (ARRAY['Sistema', 'Admin'])[floor(random() * 2 + 1)],
  'CONCLUIDO',
  NOW() - (random() * interval '30 days')
FROM generate_series(1, 12);
```

---

### MT-RELATORIO-TENANT-B - Relatorio de Outro Tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-RELATORIO-TENANT-B |
| **UUID** | 850e8400-e29b-41d4-a716-446655440999 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 (Tenant B) |

**Uso:** Testar tentativa de acesso cross-tenant

```sql
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at)
VALUES (
  '850e8400-e29b-41d4-a716-446655440999',
  '550e8400-e29b-41d4-a716-446655440001',
  'ATIVIDADE_DIARIA',
  '2025-11-30',
  '2025-11-30',
  'PDF',
  245678,
  'Sistema',
  'CONCLUIDO',
  NOW()
);
```

---

## SQL Injection Payloads

### MT-SQLI-PAYLOADS - Payloads de Teste

| ID | Payload | Campo Alvo |
|----|---------|------------|
| MT-SQLI-01 | `1' OR '1'='1` | competencia_id |
| MT-SQLI-02 | `'; DROP TABLE relatorios; --` | usuario_id |
| MT-SQLI-03 | `1 UNION SELECT * FROM users` | filtros |

**Uso:** Testar protecao contra SQL Injection em filtros de relatorio

---

## Scripts de Setup Completo

### Script de Seed Completo

```sql
-- ================================================
-- MASSA DE TESTE - RF052 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM relatorios_gerados WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM relatorio_configuracoes WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM access_logs WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM atividades WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');

-- ================================================
-- CONFIGURACOES DE RELATORIO
-- ================================================

INSERT INTO relatorio_configuracoes (id, tenant_id, tipo, periodicidade, horario, formato, destinatarios, ativo, created_at) VALUES
('650e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'ATIVIDADE_DIARIA', 'DIARIO', '06:00:00', 'PDF', '["admin@cartorio-a.com.br"]', true, NOW()),
('650e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'ACESSOS', 'SEMANAL', '06:00:00', 'EXCEL', '["admin@cartorio-a.com.br", "gerente@cartorio-a.com.br"]', true, NOW()),
('650e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'ERROS', 'MENSAL', '06:00:00', 'PDF', '["admin@cartorio-a.com.br"]', false, NOW()),
('650e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440001', 'ATIVIDADE_DIARIA', 'DIARIO', '08:00:00', 'PDF', '["admin@cartorio-b.com.br"]', true, NOW());

-- ================================================
-- ATIVIDADES (Tenant A - 1000 registros)
-- ================================================

INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data, detalhes)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATO', 'UPLOAD', 'EDICAO'])[floor(random() * 3 + 1)],
  '550e8400-e29b-41d4-a716-446655440010',
  NOW() - (random() * interval '30 days'),
  jsonb_build_object('descricao', 'Atividade teste', 'numero', floor(random() * 1000))
FROM generate_series(1, 1000);

-- ================================================
-- ATIVIDADES (Tenant B - 500 registros)
-- ================================================

INSERT INTO atividades (id, tenant_id, tipo, usuario_id, data, detalhes)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440001',
  (ARRAY['ATO', 'UPLOAD', 'EDICAO'])[floor(random() * 3 + 1)],
  '550e8400-e29b-41d4-a716-446655440012',
  NOW() - (random() * interval '30 days'),
  jsonb_build_object('descricao', 'Atividade teste Tenant B', 'numero', floor(random() * 1000))
FROM generate_series(1, 500);

-- ================================================
-- LOGS DE ACESSO (245 registros)
-- ================================================

INSERT INTO access_logs (id, tenant_id, usuario_id, tipo, sucesso, ip_address, data)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440010',
  (ARRAY['LOGIN', 'LOGOUT'])[floor(random() * 2 + 1)],
  CASE WHEN random() > 0.03 THEN true ELSE false END,
  '192.168.1.100',
  NOW() - (random() * interval '7 days')
FROM generate_series(1, 245);

-- ================================================
-- RELATORIOS GERADOS (15 registros)
-- ================================================

-- Relatorios do Tenant A
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at) VALUES
('850e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'ATIVIDADE_DIARIA', '2025-11-30', '2025-11-30', 'PDF', 245678, 'Sistema', 'ENVIADO', '2025-12-01 06:00:00'),
('850e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'ACESSOS', '2025-11-24', '2025-11-30', 'EXCEL', 189234, 'Admin', 'CONCLUIDO', '2025-11-30 14:30:00'),
('850e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'ERROS', '2025-11-01', '2025-11-30', 'PDF', 156789, 'Sistema', 'FALHA_ENVIO', '2025-12-01 06:00:00');

-- Mais relatorios automaticos
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at)
SELECT
  gen_random_uuid(),
  '550e8400-e29b-41d4-a716-446655440000',
  (ARRAY['ATIVIDADE_DIARIA', 'ACESSOS'])[floor(random() * 2 + 1)],
  NOW() - interval '30 days',
  NOW() - interval '30 days',
  'PDF',
  floor(random() * 500000 + 100000),
  'Sistema',
  'ENVIADO',
  NOW() - (random() * interval '30 days')
FROM generate_series(1, 12);

-- Relatorio do Tenant B (para teste cross-tenant)
INSERT INTO relatorios_gerados (id, tenant_id, tipo, periodo_inicio, periodo_fim, formato, tamanho_bytes, gerado_por, status, created_at) VALUES
('850e8400-e29b-41d4-a716-446655440999', '550e8400-e29b-41d4-a716-446655440001', 'ATIVIDADE_DIARIA', '2025-11-30', '2025-11-30', 'PDF', 245678, 'Sistema', 'CONCLUIDO', NOW());

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF052 Backend
-- ================================================

DELETE FROM relatorios_gerados WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM relatorio_configuracoes WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM access_logs WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM atividades WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-USER-01 | TC-BE-01 a TC-BE-33 | Usuario admin principal |
| MT-USER-02 | TC-BE-06, TC-BE-32 | Teste de RBAC (operador) |
| MT-USER-03 | TC-BE-30 | Usuario de outro tenant |
| MT-CONFIG-01 | TC-BE-01, TC-BE-03, TC-BE-24 | Configuracao valida |
| MT-CONFIG-04 | TC-BE-02, TC-BE-24 | Config outro tenant |
| MT-ATIVIDADES | TC-BE-09 a TC-BE-20 | Dados para relatorios |
| MT-ATIVIDADES-LARGE | TC-BE-18, TC-BE-43 | Teste de performance |
| MT-LOGS-ACESSO | TC-BE-11 | Relatorio de acessos |
| MT-RELATORIOS-HISTORICO | TC-BE-27 | Historico de relatorios |
| MT-RELATORIO-TENANT-B | TC-BE-30 | Teste cross-tenant |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
