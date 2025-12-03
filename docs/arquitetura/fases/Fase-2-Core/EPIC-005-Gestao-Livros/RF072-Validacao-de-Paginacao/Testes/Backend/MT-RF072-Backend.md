# Massa de Teste Backend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**TC Relacionado:** TC-RF072-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-A, MT-TENANT-B |
| Usuarios | 2 | MT-USER-ADMIN, MT-USER-B |
| Tipos de Livro | 2 | MT-TIPO-SIMPLEX, MT-TIPO-DUPLEX |
| Series | 2 | MT-SERIE-01, MT-SERIE-02 |
| Livros | 6 | MT-LIVRO-SIMPLEX-* e MT-LIVRO-DUPLEX-* |
| Paginas | 20+ | MT-PAG-* |

---

## Tenants

### MT-TENANT-A - Cartorio A (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |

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

### MT-TENANT-B - Cartorio B

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio |
| **Status** | ATIVO |

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440001',
  'Cartorio do 2o Oficio',
  '98765432000199',
  'ATIVO',
  'BASICO',
  '2024-02-01 00:00:00'
);
```

---

## Usuarios

### MT-USER-ADMIN - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-ADMIN |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-A |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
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

### MT-USER-B - Usuario Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-B |

**Uso:** Testes de seguranca cross-tenant

---

## Tipos de Livro

### MT-TIPO-SIMPLEX - Livro Simplex

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-SIMPLEX |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-A |
| **Nome** | Livro A - Nascimentos |
| **Codigo** | A |
| **Paginacao Padrao** | SIMPLEX |
| **Limite Folhas Padrao** | 500 |
| **Status** | ATIVO |

```sql
INSERT INTO tipos_livro (id, tenant_id, nome, codigo, paginacao_padrao, limite_folhas_padrao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'Livro A - Nascimentos',
  'A',
  'SIMPLEX',
  500,
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

### MT-TIPO-DUPLEX - Livro Duplex

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-DUPLEX |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-A |
| **Nome** | Livro B - Casamentos |
| **Codigo** | B |
| **Paginacao Padrao** | DUPLEX |
| **Status** | ATIVO |

```sql
INSERT INTO tipos_livro (id, tenant_id, nome, codigo, paginacao_padrao, limite_folhas_padrao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440000',
  'Livro B - Casamentos',
  'B',
  'DUPLEX',
  500,
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

## Series

### MT-SERIE-01 - Serie SEDE

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Tenant** | MT-TENANT-A |
| **Nome** | SEDE |
| **Codigo** | 001 |
| **Status** | ATIVA |

```sql
INSERT INTO series (id, tenant_id, nome, codigo, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440020',
  '550e8400-e29b-41d4-a716-446655440000',
  'SEDE',
  '001',
  'ATIVA',
  '2024-01-01 00:00:00'
);
```

---

## Livros

### MT-LIVRO-SIMPLEX-VAZIO - Livro simplex sem paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-SIMPLEX-VAZIO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-A |
| **Tipo** | MT-TIPO-SIMPLEX |
| **Serie** | MT-SERIE-01 |
| **Numero** | 1 |
| **Status** | ABERTO |
| **Paginacao** | SIMPLEX |
| **Paginas** | 0 |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440100',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440020',
  1,
  'ABERTO',
  'SIMPLEX',
  500,
  0,
  '2024-01-01',
  '2024-01-01'
);
```

**Uso:** Testes CN-BE-01, TC-BE-01

---

### MT-LIVRO-SIMPLEX-3PAG - Livro simplex com 3 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-SIMPLEX-3PAG |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Numero** | 2 |
| **Status** | ABERTO |
| **Paginacao** | SIMPLEX |
| **Paginas** | 1, 2, 3 |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440101',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440020',
  2,
  'ABERTO',
  'SIMPLEX',
  500,
  3,
  '2024-01-01',
  '2024-01-01'
);
```

**Uso:** Testes CN-BE-02, CN-BE-03, TC-BE-02, TC-BE-03

---

### MT-LIVRO-DUPLEX-VAZIO - Livro duplex sem paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-DUPLEX-VAZIO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **Tipo** | MT-TIPO-DUPLEX |
| **Numero** | 3 |
| **Paginacao** | DUPLEX |
| **Paginas** | 0 |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440102',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  3,
  'ABERTO',
  'DUPLEX',
  500,
  0,
  '2024-01-01',
  '2024-01-01'
);
```

**Uso:** Testes CN-BE-04, TC-BE-04

---

### MT-LIVRO-DUPLEX-2FOLHAS - Livro duplex com 2 folhas completas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-DUPLEX-2FOLHAS |
| **UUID** | 550e8400-e29b-41d4-a716-446655440103 |
| **Numero** | 4 |
| **Paginacao** | DUPLEX |
| **Folhas** | Folha 1 (pag 1, 2), Folha 2 (pag 3, 4) |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440103',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  4,
  'ABERTO',
  'DUPLEX',
  500,
  2,
  '2024-01-01',
  '2024-01-01'
);
```

**Uso:** Testes CN-BE-07, TC-BE-07

---

### MT-LIVRO-DUPLEX-LACUNAS - Livro duplex com lacunas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-DUPLEX-LACUNAS |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Numero** | 5 |
| **Paginacao** | DUPLEX |
| **Paginas** | 1, 2, 3, 5 (falta pag 4 - verso da folha 2) |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440104',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440020',
  5,
  'ABERTO',
  'DUPLEX',
  500,
  3,
  '2024-01-01',
  '2024-01-01'
);
```

**Uso:** Testes CN-BE-08, CN-BE-09, TC-BE-08, TC-BE-09

---

### MT-LIVRO-TENANT-B - Livro do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440199 |
| **Tenant** | MT-TENANT-B |
| **Numero** | 1 |

**Uso:** Testes de seguranca cross-tenant (CN-BE-28, CN-BE-29, CN-BE-31, CN-BE-32)

---

## Paginas

### MT-PAG-SIMPLEX - Paginas do livro simplex (Livro 2)

```sql
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at)
VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 2, 2, 'FRENTE', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 3, 3, 'FRENTE', '/storage/page-3.jpg', '2024-01-01');
```

---

### MT-PAG-DUPLEX-2FOLHAS - Paginas do livro duplex (Livro 4)

```sql
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at)
VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 2, 1, 'VERSO', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440212', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 3, 2, 'FRENTE', '/storage/page-3.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440213', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 4, 2, 'VERSO', '/storage/page-4.jpg', '2024-01-01');
```

---

### MT-PAG-DUPLEX-LACUNAS - Paginas com lacuna (Livro 5)

```sql
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at)
VALUES
('550e8400-e29b-41d4-a716-446655440220', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440221', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 2, 1, 'VERSO', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440222', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 3, 2, 'FRENTE', '/storage/page-3.jpg', '2024-01-01');
-- Falta pagina 4 (verso da folha 2) - INTENCIONAL para testes de deteccao de lacunas
('550e8400-e29b-41d4-a716-446655440223', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 5, 3, 'FRENTE', '/storage/page-5.jpg', '2024-01-01');
```

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF072 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM paginas WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM livros WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM series WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);
DELETE FROM tipos_livro WHERE tenant_id IN (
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

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Cartorio do 1o Oficio de Notas', '12345678000101', 'ATIVO', 'PREMIUM', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01 00:00:00');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Operador"]', '2024-01-01 00:00:00');

-- ================================================
-- TIPOS DE LIVRO
-- ================================================

INSERT INTO tipos_livro (id, tenant_id, nome, codigo, paginacao_padrao, limite_folhas_padrao, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'Livro A - Nascimentos', 'A', 'SIMPLEX', 500, 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'Livro B - Casamentos', 'B', 'DUPLEX', 500, 'ATIVO', '2024-01-01');

-- ================================================
-- SERIES
-- ================================================

INSERT INTO series (id, tenant_id, nome, codigo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'SEDE', '001', 'ATIVA', '2024-01-01');

-- ================================================
-- LIVROS
-- ================================================

INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 1, 'ABERTO', 'SIMPLEX', 500, 0, '2024-01-01', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 2, 'ABERTO', 'SIMPLEX', 500, 3, '2024-01-01', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440020', 3, 'ABERTO', 'DUPLEX', 500, 0, '2024-01-01', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440020', 4, 'ABERTO', 'DUPLEX', 500, 2, '2024-01-01', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440020', 5, 'ABERTO', 'DUPLEX', 500, 3, '2024-01-01', '2024-01-01');

-- ================================================
-- PAGINAS
-- ================================================

-- Paginas do livro simplex (Livro 2)
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 2, 2, 'FRENTE', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440101', 3, 3, 'FRENTE', '/storage/page-3.jpg', '2024-01-01');

-- Paginas do livro duplex com 2 folhas (Livro 4)
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440210', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440211', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 2, 1, 'VERSO', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440212', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 3, 2, 'FRENTE', '/storage/page-3.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440213', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440103', 4, 2, 'VERSO', '/storage/page-4.jpg', '2024-01-01');

-- Paginas do livro duplex com lacunas (Livro 5)
INSERT INTO paginas (id, tenant_id, livro_id, numero_pagina, numero_folha, lado, imagem_url, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440220', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 1, 1, 'FRENTE', '/storage/page-1.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440221', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 2, 1, 'VERSO', '/storage/page-2.jpg', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440222', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 3, 2, 'FRENTE', '/storage/page-3.jpg', '2024-01-01'),
-- Pagina 4 (verso da folha 2) FALTANDO INTENCIONALMENTE
('550e8400-e29b-41d4-a716-446655440223', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440104', 5, 3, 'FRENTE', '/storage/page-5.jpg', '2024-01-01');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-A | Todos | Tenant principal de testes |
| MT-TENANT-B | TC-BE-28 a TC-BE-32 | Testes cross-tenant |
| MT-USER-ADMIN | Todos | Usuario com permissoes |
| MT-TIPO-SIMPLEX | TC-BE-01 a TC-BE-03, TC-BE-13, TC-BE-14 | Testes de paginacao simplex |
| MT-TIPO-DUPLEX | TC-BE-04 a TC-BE-12, TC-BE-15 a TC-BE-19 | Testes de paginacao duplex |
| MT-LIVRO-SIMPLEX-VAZIO | TC-BE-01 | Inserir primeira pagina simplex |
| MT-LIVRO-SIMPLEX-3PAG | TC-BE-02, TC-BE-03 | Inserir paginas sequenciais |
| MT-LIVRO-DUPLEX-VAZIO | TC-BE-04 | Inserir primeira frente duplex |
| MT-LIVRO-DUPLEX-2FOLHAS | TC-BE-07 | Calcular proxima pagina duplex |
| MT-LIVRO-DUPLEX-LACUNAS | TC-BE-08, TC-BE-09 | Detectar lacunas |
| MT-LIVRO-TENANT-B | TC-BE-28 a TC-BE-32 | Seguranca cross-tenant |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
