# Massa de Teste Backend - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**TC Relacionado:** TC-RF001-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 3 | MT-TENANT-01 a MT-TENANT-03 |
| Usuarios | 5 | MT-USER-01 a MT-USER-05 |
| Livros | 8 | MT-LIVRO-01 a MT-LIVRO-08 |
| Tokens | 3 | MT-TOKEN-VALID, MT-TOKEN-EXPIRED, MT-TOKEN-MANIPULATED |
| SQL Injection Payloads | 5 | MT-SQLI-01 a MT-SQLI-05 |
| Credenciais Invalidas | 3 | MT-INVALID-01 a MT-INVALID-03 |

---

## Tenants

### MT-TENANT-01 - Cartorio A (Ativo)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |
| **Plano** | PREMIUM |
| **Data Criacao** | 2024-01-01 |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'Cartorio do 1o Oficio de Notas',
  '12345678000101',
  'ATIVO',
  'PREMIUM',
  '2024-01-01 00:00:00'
);
```

---

### MT-TENANT-02 - Cartorio B (Ativo)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |
| **Plano** | BASICO |
| **Data Criacao** | 2024-02-01 |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio de Notas',
  '98765432000199',
  'ATIVO',
  'BASICO',
  '2024-02-01 00:00:00'
);
```

---

### MT-TENANT-03 - Cartorio Suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440002 |
| **Nome** | Cartorio Suspenso Ltda |
| **CNPJ** | 11.111.111/0001-11 |
| **Status** | SUSPENSO |
| **Plano** | BASICO |
| **Data Criacao** | 2023-01-01 |
| **Motivo Suspensao** | Inadimplencia |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at, motivo_suspensao)
VALUES (
  '550e8400-e29b-41d4-a716-446655440002',
  'Cartorio Suspenso Ltda',
  '11111111000111',
  'SUSPENSO',
  'BASICO',
  '2023-01-01 00:00:00',
  'Inadimplencia'
);
```

---

## Usuarios

### MT-USER-01 - Admin Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Senha Hash** | $2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH |
| **Nome** | Administrador Cartorio A |
| **Status** | ATIVO |
| **Roles** | ["Admin", "Operador"] |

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
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-02 - Operador Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-02 |
| **Email** | operador@cartorio-b.com.br |
| **Senha** | Oper@123 |
| **Nome** | Operador Cartorio B |
| **Status** | ATIVO |
| **Roles** | ["Operador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440001',
  'operador@cartorio-b.com.br',
  '$2b$12$hashedPassword...',
  'Operador Cartorio B',
  'ATIVO',
  '["Operador"]',
  '2024-02-01 00:00:00'
);
```

---

### MT-USER-03 - Usuario Tenant Suspenso

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Tenant** | MT-TENANT-03 (SUSPENSO) |
| **Email** | admin@cartorio-suspenso.com.br |
| **Senha** | Admin@123 |
| **Nome** | Admin Cartorio Suspenso |
| **Status** | ATIVO |
| **Roles** | ["Admin"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440012',
  '550e8400-e29b-41d4-a716-446655440002',
  'admin@cartorio-suspenso.com.br',
  '$2b$12$hashedPassword...',
  'Admin Cartorio Suspenso',
  'ATIVO',
  '["Admin"]',
  '2023-01-01 00:00:00'
);
```

---

### MT-USER-04 - Usuario Inativo

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440013 |
| **Tenant** | MT-TENANT-01 |
| **Email** | inativo@cartorio-a.com.br |
| **Senha** | Senha@123 |
| **Nome** | Usuario Inativo |
| **Status** | INATIVO |
| **Roles** | ["Operador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440013',
  '550e8400-e29b-41d4-a716-446655440000',
  'inativo@cartorio-a.com.br',
  '$2b$12$hashedPassword...',
  'Usuario Inativo',
  'INATIVO',
  '["Operador"]',
  '2024-01-15 00:00:00'
);
```

---

### MT-USER-05 - Usuario Sem Tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440014 |
| **Tenant** | NULL |
| **Email** | orfao@sistema.com.br |
| **Senha** | Orfao@123 |
| **Nome** | Usuario Orfao |
| **Status** | ATIVO |
| **Roles** | ["Operador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440014',
  NULL,
  'orfao@sistema.com.br',
  '$2b$12$hashedPassword...',
  'Usuario Orfao',
  'ATIVO',
  '["Operador"]',
  '2024-03-01 00:00:00'
);
```

---

## Livros

### MT-LIVROS-01 - Livros do Tenant A (5 livros)

| ID | UUID | Tenant | Numero | Competencia | Tipo | Status |
|----|------|--------|--------|-------------|------|--------|
| MT-LIVRO-01 | uuid-livro-01 | MT-TENANT-01 | 1 | NOTAS | ESCRITURAS | ABERTO |
| MT-LIVRO-02 | uuid-livro-02 | MT-TENANT-01 | 2 | NOTAS | ESCRITURAS | ABERTO |
| MT-LIVRO-03 | uuid-livro-03 | MT-TENANT-01 | 3 | NOTAS | PROCURACOES | ABERTO |
| MT-LIVRO-04 | uuid-livro-04 | MT-TENANT-01 | 4 | NOTAS | ATAS | ABERTO |
| MT-LIVRO-05 | uuid-livro-05 | MT-TENANT-01 | 5 | NOTAS | ESCRITURAS | ENCERRADO |

```sql
-- Livros do Tenant A (MT-TENANT-01)
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 2, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-02-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 3, 'NOTAS', 'PROCURACOES', 'ABERTO', '2024-03-01'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 4, 'NOTAS', 'ATAS', 'ABERTO', '2024-04-01'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 5, 'NOTAS', 'ESCRITURAS', 'ENCERRADO', '2023-12-01');
```

---

### MT-LIVROS-02 - Livros do Tenant B (3 livros)

| ID | UUID | Tenant | Numero | Competencia | Tipo | Status |
|----|------|--------|--------|-------------|------|--------|
| MT-LIVRO-06 | uuid-livro-06 | MT-TENANT-02 | 1 | NOTAS | ESCRITURAS | ABERTO |
| MT-LIVRO-07 | uuid-livro-07 | MT-TENANT-02 | 2 | NOTAS | PROCURACOES | ABERTO |
| MT-LIVRO-08 | uuid-livro-08 | MT-TENANT-02 | 3 | NOTAS | ATAS | ABERTO |

```sql
-- Livros do Tenant B (MT-TENANT-02)
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440001', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-02-01'),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440001', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', '2024-03-01'),
('550e8400-e29b-41d4-a716-446655440107', '550e8400-e29b-41d4-a716-446655440001', 3, 'NOTAS', 'ATAS', 'ABERTO', '2024-04-01');
```

---

## Tokens

### MT-TOKEN-VALID - Token Valido do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-VALID |
| **Tipo** | access_token |
| **Usuario** | MT-USER-01 |
| **Tenant** | MT-TENANT-01 |
| **Validade** | 1 hora |

#### Payload

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1733050800,
  "exp": 1733054400
}
```

#### Token JWT (Exemplo)

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMTAiLCJ0ZW5hbnRfaWQiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMDAiLCJlbWFpbCI6ImFkbWluQGNhcnRvcmlvLWEuY29tLmJyIiwicm9sZXMiOlsiQWRtaW4iLCJPcGVyYWRvciJdLCJpYXQiOjE3MzMwNTA4MDAsImV4cCI6MTczMzA1NDQwMH0.signature
```

---

### MT-TOKEN-EXPIRED - Token Expirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-EXPIRED |
| **Tipo** | access_token |
| **Usuario** | MT-USER-01 |
| **Tenant** | MT-TENANT-01 |
| **Status** | EXPIRADO |

#### Payload

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1600000000,
  "exp": 1600003600
}
```

#### Token JWT

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMTAiLCJ0ZW5hbnRfaWQiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMDAiLCJlbWFpbCI6ImFkbWluQGNhcnRvcmlvLWEuY29tLmJyIiwicm9sZXMiOlsiQWRtaW4iLCJPcGVyYWRvciJdLCJpYXQiOjE2MDAwMDAwMDAsImV4cCI6MTYwMDAwMzYwMH0.expired_signature
```

**Nota:** Este token foi gerado em 2020 e ja expirou. Use para testar rejeicao de token expirado.

---

### MT-TOKEN-MANIPULATED - Token Manipulado

| Campo | Valor |
|-------|-------|
| **ID** | MT-TOKEN-MANIPULATED |
| **Tipo** | access_token |
| **Usuario Original** | MT-USER-01 (Tenant A) |
| **Tenant Adulterado** | MT-TENANT-02 |
| **Status** | INVALIDO (assinatura quebrada) |

#### Payload Adulterado

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440010",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440001",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1733050800,
  "exp": 1733054400
}
```

**Nota:** O tenant_id foi alterado de `...440000` (Tenant A) para `...440001` (Tenant B). A assinatura JWT torna-se invalida apos a adulteracao.

#### Token JWT Manipulado

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMTAiLCJ0ZW5hbnRfaWQiOiI1NTBlODQwMC1lMjliLTQxZDQtYTcxNi00NDY2NTU0NDAwMDEiLCJlbWFpbCI6ImFkbWluQGNhcnRvcmlvLWEuY29tLmJyIiwicm9sZXMiOlsiQWRtaW4iLCJPcGVyYWRvciJdLCJpYXQiOjE3MzMwNTA4MDAsImV4cCI6MTczMzA1NDQwMH0.invalid_signature
```

---

## SQL Injection Payloads

### MT-SQLI-01 - Injection no Parametro ID

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-01 | `1' OR tenant_id='550e8400-e29b-41d4-a716-446655440001'--` | ID Parameter |

**Uso:**
```http
GET /api/livros/1'%20OR%20tenant_id='550e8400-e29b-41d4-a716-446655440001'--
```

---

### MT-SQLI-02 - Injection no Body (Campo texto)

| ID | Payload | Campo |
|----|---------|-------|
| MT-SQLI-02 | `'; DELETE FROM livros WHERE '1'='1` | competencia |

**Uso:**
```json
{
  "numero": 999,
  "competencia": "'; DELETE FROM livros WHERE '1'='1"
}
```

---

### MT-SQLI-03 - UNION Select

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-03 | `' UNION SELECT * FROM users WHERE tenant_id='550e8400-e29b-41d4-a716-446655440001'--` | Query |

---

### MT-SQLI-04 - Bypass de filtro

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-04 | `1 OR 1=1` | Boolean |

---

### MT-SQLI-05 - Time-based

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-05 | `1' AND SLEEP(5)--` | Time-based |

---

## Credenciais Invalidas

### MT-INVALID-01 - Senha Errada

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | SenhaErrada123 |
| **Resultado Esperado** | HTTP 401 |

---

### MT-INVALID-02 - Email Inexistente

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-02 |
| **Email** | naoexiste@cartorio.com.br |
| **Senha** | QualquerSenha123 |
| **Resultado Esperado** | HTTP 401 |

---

### MT-INVALID-03 - Formato de Email Invalido

| Campo | Valor |
|-------|-------|
| **ID** | MT-INVALID-03 |
| **Email** | email-invalido |
| **Senha** | Senha@123 |
| **Resultado Esperado** | HTTP 400 |

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF001 Backend
-- ================================================

-- Limpar dados existentes (ordem reversa por FK)
DELETE FROM security_logs WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
) OR id = '550e8400-e29b-41d4-a716-446655440014';
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440002', 'Cartorio Suspenso Ltda', '11111111000111', 'SUSPENSO', 'BASICO', '2023-01-01 00:00:00');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Operador"]', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440001', 'operador@cartorio-b.com.br', '$2b$12$hashedPasswordB', 'Operador Cartorio B', 'ATIVO', '["Operador"]', '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440002', 'admin@cartorio-suspenso.com.br', '$2b$12$hashedPasswordC', 'Admin Cartorio Suspenso', 'ATIVO', '["Admin"]', '2023-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440013', '550e8400-e29b-41d4-a716-446655440000', 'inativo@cartorio-a.com.br', '$2b$12$hashedPasswordD', 'Usuario Inativo', 'INATIVO', '["Operador"]', '2024-01-15 00:00:00'),
('550e8400-e29b-41d4-a716-446655440014', NULL, 'orfao@sistema.com.br', '$2b$12$hashedPasswordE', 'Usuario Orfao', 'ATIVO', '["Operador"]', '2024-03-01 00:00:00');

-- ================================================
-- LIVROS
-- ================================================

-- Livros do Tenant A (5 livros)
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 2, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 3, 'NOTAS', 'PROCURACOES', 'ABERTO', '2024-03-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 4, 'NOTAS', 'ATAS', 'ABERTO', '2024-04-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 5, 'NOTAS', 'ESCRITURAS', 'ENCERRADO', '2023-12-01 00:00:00');

-- Livros do Tenant B (3 livros)
INSERT INTO livros (id, tenant_id, numero, competencia, tipo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440001', 1, 'NOTAS', 'ESCRITURAS', 'ABERTO', '2024-02-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440001', 2, 'NOTAS', 'PROCURACOES', 'ABERTO', '2024-03-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440107', '550e8400-e29b-41d4-a716-446655440001', 3, 'NOTAS', 'ATAS', 'ABERTO', '2024-04-01 00:00:00');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF001 Backend
-- ================================================

DELETE FROM security_logs WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);

DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
) OR id = '550e8400-e29b-41d4-a716-446655440014';

DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440002'
);
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | TC-BE-01 a TC-BE-35 | Tenant principal de testes |
| MT-TENANT-02 | TC-BE-19 a TC-BE-23 | Tenant para testes cross-tenant |
| MT-TENANT-03 | TC-BE-04 | Tenant suspenso |
| MT-USER-01 | TC-BE-01 a TC-BE-35 | Usuario principal de testes |
| MT-USER-02 | TC-BE-19 a TC-BE-23 | Usuario de outro tenant |
| MT-USER-03 | TC-BE-04 | Usuario de tenant suspenso |
| MT-USER-04 | TC-BE-15 | Usuario inativo |
| MT-USER-05 | TC-BE-17 | Usuario sem tenant |
| MT-LIVROS-01 | TC-BE-09, TC-BE-10 | Livros para listagem |
| MT-LIVROS-02 | TC-BE-19 a TC-BE-23 | Livros de outro tenant |
| MT-TOKEN-EXPIRED | TC-BE-12 | Token expirado |
| MT-TOKEN-MANIPULATED | TC-BE-23 | Token adulterado |
| MT-SQLI-01 a MT-SQLI-05 | TC-BE-22 | Payloads de SQL Injection |
| MT-INVALID-01 | TC-BE-03 | Senha errada |
| MT-INVALID-02 | TC-BE-14 | Email inexistente |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
