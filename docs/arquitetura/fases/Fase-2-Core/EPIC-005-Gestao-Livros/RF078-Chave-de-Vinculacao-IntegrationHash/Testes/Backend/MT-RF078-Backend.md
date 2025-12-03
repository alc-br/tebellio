# Massa de Teste Backend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**TC Relacionado:** TC-RF078-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 2 | MT-USER-01, MT-USER-02 |
| Hashes Validos | 5 | MT-HASH-01 a MT-HASH-05 |
| Hashes Invalidos | 3 | MT-HASH-INVALID-01 a MT-HASH-INVALID-03 |
| Livros com Hash | 3 | MT-LIVRO-01 a MT-LIVRO-03 |
| Livros sem Hash | 2 | MT-LIVRO-SEM-HASH-01, MT-LIVRO-SEM-HASH-02 |
| Tipos de Livro | 2 | MT-TIPO-01, MT-TIPO-02 |
| Series | 2 | MT-SERIE-01, MT-SERIE-02 |
| Payloads SQL Injection | 3 | MT-SQLI-HASH-01 a MT-SQLI-HASH-03 |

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

## Usuarios

### MT-USER-01 - Admin Cartorio A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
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

### MT-USER-02 - Admin Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-02 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio B |
| **Status** | ATIVO |
| **Roles** | ["Admin"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440001',
  'admin@cartorio-b.com.br',
  '$2b$12$hashedPassword...',
  'Administrador Cartorio B',
  'ATIVO',
  '["Admin"]',
  '2024-02-01 00:00:00'
);
```

---

## Hashes Validos (UUID v4)

### MT-HASH-01

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-01 |
| **Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes positivos de criacao |

---

### MT-HASH-02

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-02 |
| **Hash** | b2c3d4e5-f6a7-4890-b123-456789012345 |
| **Formato** | UUID v4 valido |
| **Uso** | Atualizacao de livros existentes |

---

### MT-HASH-03

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-03 |
| **Hash** | c3d4e5f6-a7b8-4901-c234-567890123456 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de sincronizacao |

---

### MT-HASH-04

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-04 |
| **Hash** | d4e5f6a7-b8c9-4012-d345-678901234567 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes cross-tenant (mesmo hash em tenants diferentes) |

---

### MT-HASH-05

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-05 |
| **Hash** | e5f6a7b8-c9d0-4123-e456-789012345678 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de performance |

---

### MT-HASH-INEXISTENTE

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INEXISTENTE |
| **Hash** | 99999999-9999-4999-9999-999999999999 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de busca sem resultado (hash nao existe) |

---

## Hashes Invalidos

### MT-HASH-INVALID-01 - Formato Incorreto

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-01 |
| **Hash** | abc-123-invalido |
| **Formato** | Nao e UUID |
| **Uso** | Validacao de formato |
| **Resultado Esperado** | HTTP 400 - "Formato de hash invalido" |

---

### MT-HASH-INVALID-02 - UUID Sem Hifens

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-02 |
| **Hash** | a1b2c3d4e5f64789a012345678901234 |
| **Formato** | UUID sem hifens |
| **Uso** | Validacao de formato UUID |
| **Resultado Esperado** | HTTP 400 - "Formato de hash invalido" |

---

### MT-HASH-INVALID-03 - String Vazia

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-03 |
| **Hash** | "" (vazio) |
| **Formato** | String vazia |
| **Uso** | Validacao de campo vazio |
| **Resultado Esperado** | HTTP 400 ou tratado como NULL |

---

## Tipos de Livro

### MT-TIPO-01 - Livro A

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Nome** | Livro A |
| **Competencia** | NOTAS |
| **Status** | ATIVO |

```sql
INSERT INTO tipos_livro (id, nome, competencia, status)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  'Livro A',
  'NOTAS',
  'ATIVO'
);
```

---

### MT-TIPO-02 - Livro B

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Nome** | Livro B |
| **Competencia** | NOTAS |
| **Status** | ATIVO |

```sql
INSERT INTO tipos_livro (id, nome, competencia, status)
VALUES (
  '550e8400-e29b-41d4-a716-446655440201',
  'Livro B',
  'NOTAS',
  'ATIVO'
);
```

---

## Series

### MT-SERIE-01 - SEDE

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440300 |
| **Nome** | SEDE |
| **Tenant** | MT-TENANT-01 |
| **Status** | ATIVA |

```sql
INSERT INTO series (id, tenant_id, nome, status)
VALUES (
  '550e8400-e29b-41d4-a716-446655440300',
  '550e8400-e29b-41d4-a716-446655440000',
  'SEDE',
  'ATIVA'
);
```

---

### MT-SERIE-02 - FILIAL

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440301 |
| **Nome** | FILIAL |
| **Tenant** | MT-TENANT-02 |
| **Status** | ATIVA |

```sql
INSERT INTO series (id, tenant_id, nome, status)
VALUES (
  '550e8400-e29b-41d4-a716-446655440301',
  '550e8400-e29b-41d4-a716-446655440001',
  'FILIAL',
  'ATIVA'
);
```

---

## Livros com Integration Hash

### MT-LIVRO-01 - Livro com Hash no Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440400 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | MT-TIPO-01 |
| **Serie** | MT-SERIE-01 |
| **Numero** | 001 |
| **Integration Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |
| **Status** | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440400',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440300',
  '001',
  'a1b2c3d4-e5f6-4789-a012-345678901234',
  'ABERTO',
  '2024-01-01 00:00:00'
);
```

---

### MT-LIVRO-02 - Livro com Hash no Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440401 |
| **Tenant** | MT-TENANT-02 |
| **Tipo** | MT-TIPO-02 |
| **Serie** | MT-SERIE-02 |
| **Numero** | 001 |
| **Integration Hash** | b2c3d4e5-f6a7-4890-b123-456789012345 |
| **Status** | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440401',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440301',
  '001',
  'b2c3d4e5-f6a7-4890-b123-456789012345',
  'ABERTO',
  '2024-02-01 00:00:00'
);
```

---

### MT-LIVRO-03 - Livro com Hash Duplicado entre Tenants

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440402 |
| **Tenant** | MT-TENANT-02 |
| **Tipo** | MT-TIPO-02 |
| **Serie** | MT-SERIE-02 |
| **Numero** | 002 |
| **Integration Hash** | d4e5f6a7-b8c9-4012-d345-678901234567 |
| **Status** | ABERTO |
| **Observacao** | Mesmo hash pode existir no Tenant A (teste cross-tenant) |

```sql
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440402',
  '550e8400-e29b-41d4-a716-446655440001',
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440301',
  '002',
  'd4e5f6a7-b8c9-4012-d345-678901234567',
  'ABERTO',
  '2024-03-01 00:00:00'
);
```

---

## Livros SEM Integration Hash

### MT-LIVRO-SEM-HASH-01 - Livro Sem Hash (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-SEM-HASH-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440403 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | MT-TIPO-01 |
| **Serie** | MT-SERIE-01 |
| **Numero** | 002 |
| **Integration Hash** | NULL |
| **Status** | ABERTO |
| **Uso** | Teste de adicao de hash em livro existente |

```sql
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440403',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440300',
  '002',
  NULL,
  'ABERTO',
  '2024-01-15 00:00:00'
);
```

---

### MT-LIVRO-SEM-HASH-02 - Livro Sem Hash (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-SEM-HASH-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440404 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | MT-TIPO-01 |
| **Serie** | MT-SERIE-01 |
| **Numero** | 003 |
| **Integration Hash** | NULL |
| **Status** | ABERTO |
| **Uso** | Teste de multiplos livros sem hash |

```sql
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440404',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440300',
  '003',
  NULL,
  'ABERTO',
  '2024-01-20 00:00:00'
);
```

---

## Payloads SQL Injection

### MT-SQLI-HASH-01 - Injection Basico

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-HASH-01 | `' OR '1'='1'--` | Boolean injection |

**Uso:**
```http
GET /api/livros/by-hash/' OR '1'='1'--
```

**Resultado Esperado:** HTTP 400 Bad Request

---

### MT-SQLI-HASH-02 - UNION Select

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-HASH-02 | `' UNION SELECT * FROM users--` | UNION injection |

**Uso:**
```http
GET /api/livros/by-hash/' UNION SELECT * FROM users--
```

**Resultado Esperado:** HTTP 400 Bad Request

---

### MT-SQLI-HASH-03 - Time-based

| ID | Payload | Tipo |
|----|---------|------|
| MT-SQLI-HASH-03 | `'; WAITFOR DELAY '00:00:05'--` | Time-based |

**Uso:**
```http
GET /api/livros/by-hash/'; WAITFOR DELAY '00:00:05'--
```

**Resultado Esperado:** HTTP 400 Bad Request (bloqueio antes da query)

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF078 Backend
-- ================================================

-- Limpar dados existentes (ordem reversa por FK)
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM series WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tipos_livro WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440201'
);
DELETE FROM users WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tenants WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$hash', 'Admin A', 'ATIVO', '["Admin"]', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440001', 'admin@cartorio-b.com.br', '$2b$12$hash', 'Admin B', 'ATIVO', '["Admin"]', '2024-02-01');

-- ================================================
-- TIPOS DE LIVRO
-- ================================================

INSERT INTO tipos_livro (id, nome, competencia, status) VALUES
('550e8400-e29b-41d4-a716-446655440200', 'Livro A', 'NOTAS', 'ATIVO'),
('550e8400-e29b-41d4-a716-446655440201', 'Livro B', 'NOTAS', 'ATIVO');

-- ================================================
-- SERIES
-- ================================================

INSERT INTO series (id, tenant_id, nome, status) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', 'SEDE', 'ATIVA'),
('550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440001', 'FILIAL', 'ATIVA');

-- ================================================
-- LIVROS
-- ================================================

-- Livros com hash
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440400', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440300', '001', 'a1b2c3d4-e5f6-4789-a012-345678901234', 'ABERTO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440401', '550e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440301', '001', 'b2c3d4e5-f6a7-4890-b123-456789012345', 'ABERTO', '2024-02-01'),
('550e8400-e29b-41d4-a716-446655440402', '550e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440301', '002', 'd4e5f6a7-b8c9-4012-d345-678901234567', 'ABERTO', '2024-03-01');

-- Livros sem hash
INSERT INTO livros (id, tenant_id, tipo_livro_id, serie_id, numero, integration_hash, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440403', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440300', '002', NULL, 'ABERTO', '2024-01-15'),
('550e8400-e29b-41d4-a716-446655440404', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440300', '003', NULL, 'ABERTO', '2024-01-20');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | TC-BE-01 a TC-BE-25 | Tenant principal de testes |
| MT-TENANT-02 | TC-BE-06, TC-BE-09 | Tenant para testes cross-tenant |
| MT-USER-01 | TC-BE-01 a TC-BE-21 | Usuario principal de testes |
| MT-USER-02 | TC-BE-06 | Usuario de outro tenant |
| MT-HASH-01 | TC-BE-01, TC-BE-05, TC-BE-07 | Hash valido para criacao |
| MT-HASH-02 | TC-BE-03 | Hash para atualizacao |
| MT-HASH-INVALID-01 | TC-BE-04 | Hash com formato invalido |
| MT-LIVRO-01 | TC-BE-07, TC-BE-17 | Livro com hash para busca |
| MT-LIVRO-02 | TC-BE-09 | Livro de outro tenant |
| MT-LIVRO-SEM-HASH-01 | TC-BE-03 | Livro sem hash para atualizacao |
| MT-SQLI-HASH-01 | TC-BE-21 | Payload de SQL injection |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
