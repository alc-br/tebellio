# Massa de Teste Backend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**TC Relacionado:** TC-RF007-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Super Admins | 1 | MT-SUPERADMIN-01 |
| Tenants para Suspensao | 3 | MT-TENANT-01 a MT-TENANT-03 |
| Tenants Suspensos | 2 | MT-TENANT-SUSP-01, MT-TENANT-SUSP-02 |
| Tenants para Arquivamento | 3 | MT-TENANT-ARCH-01 a MT-TENANT-ARCH-03 |
| Usuarios de Tenants Suspensos | 3 | MT-USER-SUSP-01 a MT-USER-SUSP-03 |
| Payloads de Suspensao | 6 | MT-PAYLOAD-01 a MT-PAYLOAD-06 |
| Tokens de Tenant Suspenso | 2 | MT-TOKEN-SUSP-01, MT-TOKEN-SUSP-02 |

---

## Super Admins

### MT-SUPERADMIN-01 - Super Admin Principal

| Campo | Valor |
|-------|-------|
| **ID** | MT-SUPERADMIN-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Email** | superadmin@gednotarial.com.br |
| **Senha** | SuperAdmin@123 |
| **Nome** | Super Administrador |
| **Roles** | ["SuperAdmin"] |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  'superadmin@gednotarial.com.br',
  '$2b$12$superAdminHashedPassword',
  'Super Administrador',
  '["SuperAdmin"]',
  'ATIVO',
  true,
  '2024-01-01 00:00:00'
);
```

---

## Tenants para Testes de Suspensao

### MT-TENANT-01 - Cartorio Ativo (Para Suspender)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio Teste Suspensao A |
| **CNPJ** | 11.222.333/0001-01 |
| **Status** | ACTIVE |
| **Plano** | PREMIUM |
| **Data Criacao** | 2024-01-01 |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio Teste Suspensao A',
  '11222333000101',
  'ACTIVE',
  'PREMIUM',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-02 - Cartorio Ativo com Usuarios Logados

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440002 |
| **Nome** | Cartorio Com Sessoes Ativas |
| **CNPJ** | 22.333.444/0001-02 |
| **Status** | ACTIVE |
| **Usuarios Ativos** | 3 |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440002',
  'Cartorio Com Sessoes Ativas',
  '22333444000102',
  'ACTIVE',
  'BASICO',
  '2024-02-01 00:00:00'
);

-- Usuarios do tenant
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles) VALUES
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440002', 'admin@sessoes.com.br', '$2b$12$hash1', 'Admin', 'ATIVO', '["Admin"]'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440002', 'user1@sessoes.com.br', '$2b$12$hash2', 'Usuario 1', 'ATIVO', '["Operador"]'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440002', 'user2@sessoes.com.br', '$2b$12$hash3', 'Usuario 2', 'ATIVO', '["Operador"]');
```

---

### MT-TENANT-03 - Cartorio Pending (Nao pode suspender diretamente)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440003 |
| **Status** | PENDING |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440003',
  'Cartorio Pending',
  '33444555000103',
  'PENDING',
  'BASICO',
  '2024-11-01 00:00:00'
);
```

---

## Tenants Ja Suspensos

### MT-TENANT-SUSP-01 - Cartorio Suspenso (Inadimplencia)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-SUSP-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Status** | SUSPENDED |
| **Suspenso Ha** | 30 dias |
| **Motivo** | Inadimplencia |

```sql
INSERT INTO tenants (
  id, nome, cnpj, status, plano,
  suspended_at, suspended_by, suspension_reason, suspension_notes,
  created_at
)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  'Cartorio Suspenso Inadimplente',
  '44555666000104',
  'SUSPENDED',
  'BASICO',
  NOW() - INTERVAL '30 days',
  '550e8400-e29b-41d4-a716-446655440100',
  'Inadimplencia',
  'Pagamento em atraso ha 90 dias',
  '2024-03-01 00:00:00'
);
```

---

### MT-TENANT-SUSP-02 - Cartorio Suspenso (Violacao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-SUSP-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Status** | SUSPENDED |
| **Suspenso Ha** | 15 dias |
| **Motivo** | Violacao de Termos |

```sql
INSERT INTO tenants (
  id, nome, cnpj, status, plano,
  suspended_at, suspended_by, suspension_reason, suspension_notes,
  created_at
)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  'Cartorio Suspenso Violacao',
  '55666777000105',
  'SUSPENDED',
  'PREMIUM',
  NOW() - INTERVAL '15 days',
  '550e8400-e29b-41d4-a716-446655440100',
  'Violacao de Termos',
  'Uso indevido da plataforma detectado em auditoria',
  '2024-04-01 00:00:00'
);
```

---

## Tenants para Arquivamento

### MT-TENANT-ARCH-01 - Tenant 89 dias (Nao elegivel)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-ARCH-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Status** | SUSPENDED |
| **Suspenso Ha** | 89 dias |

```sql
INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, suspension_reason, created_at
)
VALUES (
  '550e8400-e29b-41d4-a716-446655440020',
  'Tenant 89 Dias',
  '66777888000106',
  'SUSPENDED',
  NOW() - INTERVAL '89 days',
  'Inadimplencia',
  '2023-01-01 00:00:00'
);
```

---

### MT-TENANT-ARCH-02 - Tenant 91 dias (Elegivel)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-ARCH-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440021 |
| **Status** | SUSPENDED |
| **Suspenso Ha** | 91 dias |
| **Notificado** | Nao |

```sql
INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, suspension_reason, created_at
)
VALUES (
  '550e8400-e29b-41d4-a716-446655440021',
  'Tenant 91 Dias Elegivel',
  '77888999000107',
  'SUSPENDED',
  NOW() - INTERVAL '91 days',
  'Solicitacao do Cliente',
  '2023-02-01 00:00:00'
);
```

---

### MT-TENANT-ARCH-03 - Tenant 97 dias (Pronto para arquivar)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-ARCH-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440022 |
| **Status** | SUSPENDED |
| **Suspenso Ha** | 97 dias |
| **Notificado Em** | 7 dias atras |

```sql
INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, archival_notified_at,
  suspension_reason, created_at
)
VALUES (
  '550e8400-e29b-41d4-a716-446655440022',
  'Tenant Pronto Arquivamento',
  '88999000000108',
  'SUSPENDED',
  NOW() - INTERVAL '97 days',
  NOW() - INTERVAL '7 days',
  'Inadimplencia',
  '2023-03-01 00:00:00'
);

-- Documentos para teste de arquivamento
INSERT INTO documentos (id, tenant_id, nome, path, tamanho, created_at) VALUES
('doc-arch-01', '550e8400-e29b-41d4-a716-446655440022', 'escritura1.pdf', '/storage/escritura1.pdf', 102400, NOW() - INTERVAL '100 days'),
('doc-arch-02', '550e8400-e29b-41d4-a716-446655440022', 'escritura2.pdf', '/storage/escritura2.pdf', 204800, NOW() - INTERVAL '98 days'),
('doc-arch-03', '550e8400-e29b-41d4-a716-446655440022', 'procuracao1.pdf', '/storage/procuracao1.pdf', 51200, NOW() - INTERVAL '95 days');
```

---

## Usuarios de Tenants Suspensos

### MT-USER-SUSP-01 - Admin de Tenant Suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-SUSP-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440110 |
| **Tenant** | MT-TENANT-SUSP-01 |
| **Email** | admin@suspenso.com.br |
| **Senha** | Admin@123 |
| **Status** | ATIVO |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440110',
  '550e8400-e29b-41d4-a716-446655440010',
  'admin@suspenso.com.br',
  '$2b$12$hashedPassword',
  'Admin Cartorio Suspenso',
  'ATIVO',
  '["Admin", "Operador"]',
  '2024-03-01 00:00:00'
);
```

---

## Payloads de Suspensao

### MT-PAYLOAD-01 - Suspensao por Inadimplencia

```json
{
  "reason": "Inadimplencia",
  "notes": "Pagamento em atraso ha 90 dias. Notificado via email em 01/09/2025."
}
```

---

### MT-PAYLOAD-02 - Suspensao por Violacao de Termos

```json
{
  "reason": "Violacao de Termos",
  "notes": "Uso indevido da plataforma detectado. Violacao dos termos de uso clausula 5.2."
}
```

---

### MT-PAYLOAD-03 - Suspensao por Solicitacao do Cliente

```json
{
  "reason": "Solicitacao do Cliente",
  "notes": "Solicitado pelo titular via ticket #12345 em 20/11/2025."
}
```

---

### MT-PAYLOAD-04 - Suspensao Outro com Observacao

```json
{
  "reason": "Outro",
  "notes": "Intervencao tecnica necessaria para migracao de dados. Previsao de 48 horas."
}
```

---

### MT-PAYLOAD-05 - Suspensao SEM motivo (Invalido)

```json
{
  "notes": "Apenas observacao sem motivo especificado"
}
```

---

### MT-PAYLOAD-06 - Suspensao Outro SEM observacao (Invalido)

```json
{
  "reason": "Outro"
}
```

---

## Tokens de Tenant Suspenso

### MT-TOKEN-SUSP-01 - Token Valido de Tenant Suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-SUSP-01 |
| **Usuario** | MT-USER-SUSP-01 |
| **Tenant** | MT-TENANT-SUSP-01 (SUSPENDED) |
| **Validade** | 1 hora |

#### Payload

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440110",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440010",
  "email": "admin@suspenso.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1733054400,
  "exp": 1733058000
}
```

**Uso:** Para testar APIs GET (permitidas) e POST/PUT/DELETE (bloqueadas) em tenant suspenso.

---

### MT-TOKEN-SUSP-02 - Token de Usuario Comum (Nao Super Admin)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-SUSP-02 |
| **Tenant** | MT-TENANT-01 (ativo) |
| **Roles** | ["Operador"] |

#### Payload

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440120",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440001",
  "email": "operador@teste.com.br",
  "roles": ["Operador"],
  "iat": 1733054400,
  "exp": 1733058000
}
```

**Uso:** Testar tentativa de suspensao sem permissao de Super Admin.

---

## Livros para Testes de API

### Livros do Tenant Suspenso

```sql
-- Livros do MT-TENANT-SUSP-01 (para testes de leitura permitida)
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('livro-susp-01', '550e8400-e29b-41d4-a716-446655440010', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW() - INTERVAL '60 days'),
('livro-susp-02', '550e8400-e29b-41d4-a716-446655440010', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', NOW() - INTERVAL '50 days'),
('livro-susp-03', '550e8400-e29b-41d4-a716-446655440010', 3, 'NOTAS', 'ATAS', 'ABERTO', NOW() - INTERVAL '40 days');
```

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF007 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM documentos WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440021',
  '550e8400-e29b-41d4-a716-446655440022'
);

DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440010'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011'
) OR id = '550e8400-e29b-41d4-a716-446655440100';

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440003',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440021',
  '550e8400-e29b-41d4-a716-446655440022'
);

-- ================================================
-- SUPER ADMIN
-- ================================================

INSERT INTO users (id, email, password_hash, nome, roles, status, is_super_admin, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  'superadmin@gednotarial.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Super Administrador',
  '["SuperAdmin"]',
  'ATIVO',
  true,
  '2024-01-01 00:00:00'
);

-- ================================================
-- TENANTS ATIVOS (Para Suspender)
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio Teste Suspensao A', '11222333000101', 'ACTIVE', 'PREMIUM', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440002', 'Cartorio Com Sessoes Ativas', '22333444000102', 'ACTIVE', 'BASICO', '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440003', 'Cartorio Pending', '33444555000103', 'PENDING', 'BASICO', '2024-11-01 00:00:00');

-- ================================================
-- TENANTS SUSPENSOS
-- ================================================

INSERT INTO tenants (
  id, nome, cnpj, status, plano, suspended_at, suspended_by,
  suspension_reason, suspension_notes, created_at
) VALUES
(
  '550e8400-e29b-41d4-a716-446655440010',
  'Cartorio Suspenso Inadimplente',
  '44555666000104',
  'SUSPENDED',
  'BASICO',
  NOW() - INTERVAL '30 days',
  '550e8400-e29b-41d4-a716-446655440100',
  'Inadimplencia',
  'Pagamento em atraso ha 90 dias',
  '2024-03-01 00:00:00'
),
(
  '550e8400-e29b-41d4-a716-446655440011',
  'Cartorio Suspenso Violacao',
  '55666777000105',
  'SUSPENDED',
  'PREMIUM',
  NOW() - INTERVAL '15 days',
  '550e8400-e29b-41d4-a716-446655440100',
  'Violacao de Termos',
  'Uso indevido da plataforma',
  '2024-04-01 00:00:00'
);

-- ================================================
-- TENANTS PARA ARQUIVAMENTO
-- ================================================

INSERT INTO tenants (
  id, nome, cnpj, status, suspended_at, archival_notified_at,
  suspension_reason, created_at
) VALUES
(
  '550e8400-e29b-41d4-a716-446655440020',
  'Tenant 89 Dias',
  '66777888000106',
  'SUSPENDED',
  NOW() - INTERVAL '89 days',
  NULL,
  'Inadimplencia',
  '2023-01-01 00:00:00'
),
(
  '550e8400-e29b-41d4-a716-446655440021',
  'Tenant 91 Dias Elegivel',
  '77888999000107',
  'SUSPENDED',
  NOW() - INTERVAL '91 days',
  NULL,
  'Solicitacao do Cliente',
  '2023-02-01 00:00:00'
),
(
  '550e8400-e29b-41d4-a716-446655440022',
  'Tenant Pronto Arquivamento',
  '88999000000108',
  'SUSPENDED',
  NOW() - INTERVAL '97 days',
  NOW() - INTERVAL '7 days',
  'Inadimplencia',
  '2023-03-01 00:00:00'
);

-- ================================================
-- USUARIOS
-- ================================================

-- Usuarios do Tenant com Sessoes
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440002', 'admin@sessoes.com.br', '$2b$12$hash1', 'Admin Sessoes', 'ATIVO', '["Admin"]', '2024-02-01'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440002', 'user1@sessoes.com.br', '$2b$12$hash2', 'Usuario 1', 'ATIVO', '["Operador"]', '2024-02-01'),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440002', 'user2@sessoes.com.br', '$2b$12$hash3', 'Usuario 2', 'ATIVO', '["Operador"]', '2024-02-01');

-- Usuario de Tenant Suspenso
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440110', '550e8400-e29b-41d4-a716-446655440010', 'admin@suspenso.com.br', '$2b$12$hash4', 'Admin Suspenso', 'ATIVO', '["Admin"]', '2024-03-01');

-- ================================================
-- LIVROS
-- ================================================

INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('livro-susp-01', '550e8400-e29b-41d4-a716-446655440010', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', NOW() - INTERVAL '60 days'),
('livro-susp-02', '550e8400-e29b-41d4-a716-446655440010', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', NOW() - INTERVAL '50 days'),
('livro-susp-03', '550e8400-e29b-41d4-a716-446655440010', 3, 'NOTAS', 'ATAS', 'ABERTO', NOW() - INTERVAL '40 days');

-- ================================================
-- DOCUMENTOS (Para Arquivamento)
-- ================================================

INSERT INTO documentos (id, tenant_id, nome, path, tamanho, created_at) VALUES
('doc-arch-01', '550e8400-e29b-41d4-a716-446655440022', 'escritura1.pdf', '/storage/escritura1.pdf', 102400, NOW() - INTERVAL '100 days'),
('doc-arch-02', '550e8400-e29b-41d4-a716-446655440022', 'escritura2.pdf', '/storage/escritura2.pdf', 204800, NOW() - INTERVAL '98 days'),
('doc-arch-03', '550e8400-e29b-41d4-a716-446655440022', 'procuracao1.pdf', '/storage/procuracao1.pdf', 51200, NOW() - INTERVAL '95 days');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF007 Backend
-- ================================================

DELETE FROM documentos WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440021',
  '550e8400-e29b-41d4-a716-446655440022'
);

DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440010'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011'
) OR id = '550e8400-e29b-41d4-a716-446655440100';

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002',
  '550e8400-e29b-41d4-a716-446655440003',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440021',
  '550e8400-e29b-41d4-a716-446655440022'
);
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-SUPERADMIN-01 | Todos os TC-BE | Super Admin para operacoes |
| MT-TENANT-01 | TC-BE-01 a TC-BE-05 | Tenant ativo para suspender |
| MT-TENANT-02 | TC-BE-01, TC-BE-05 | Tenant com sessoes ativas |
| MT-TENANT-SUSP-01 | TC-BE-04, TC-BE-09, TC-BE-14 | Tenant ja suspenso |
| MT-TENANT-ARCH-01 a 03 | TC-BE-26, TC-BE-27 | Tenants para arquivamento |
| MT-USER-SUSP-01 | TC-BE-14 | Usuario de tenant suspenso |
| MT-TOKEN-SUSP-01 | TC-BE-20 a TC-BE-24 | APIs durante suspensao |
| MT-PAYLOAD-01 a 06 | TC-BE-01 a TC-BE-03 | Payloads de suspensao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
