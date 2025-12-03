# Massa de Teste Backend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**TC Relacionado:** TC-RF061-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-A, MT-TENANT-B |
| Usuarios | 3 | MT-USER-ADMIN, MT-USER-OPERADOR, MT-USER-B |
| Tipos de Livro | 3 | MT-TIPO-01 a MT-TIPO-03 |
| Series | 3 | MT-SERIE-01 a MT-SERIE-03 |
| Livros | 8 | MT-LIVRO-001 a MT-LIVRO-025 |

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

### MT-USER-OPERADOR - Operador sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-OPERADOR |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-A |
| **Email** | operador@cartorio-a.com.br |
| **Senha** | Oper@123 |
| **Roles** | ["Operador"] |

**Uso:** Testes de permissao (TC-BE-08)

---

## Tipos de Livro

### MT-TIPO-01 - Livro A (Nascimentos)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-A |
| **Nome** | Livro A - Nascimentos |
| **Codigo** | A |
| **Limite Folhas Padrao** | 500 |
| **Paginacao Padrao** | SIMPLES |
| **Status** | ATIVO |

```sql
INSERT INTO tipos_livro (id, tenant_id, nome, codigo, limite_folhas_padrao, paginacao_padrao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'Livro A - Nascimentos',
  'A',
  500,
  'SIMPLES',
  'ATIVO',
  '2024-01-01 00:00:00'
);
```

---

### MT-TIPO-02 - Livro B (Casamentos)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Nome** | Livro B - Casamentos |
| **Codigo** | B |
| **Paginacao Padrao** | FRENTE_VERSO |

---

### MT-TIPO-03 - Livro C (Obitos)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440012 |
| **Nome** | Livro C - Obitos |
| **Codigo** | C |

---

## Series

### MT-SERIE-01 - Serie SEDE (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440020 |
| **Tenant** | MT-TENANT-A |
| **Nome** | SEDE |
| **Codigo** | 001 |
| **Status** | ATIVA |
| **Livros** | 5 (001 a 025) |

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

### MT-SERIE-02 - Serie DISTRITO

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440021 |
| **Nome** | DISTRITO |
| **Livros** | 3 |

---

### MT-SERIE-NOVA - Serie sem livros

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-NOVA |
| **UUID** | 550e8400-e29b-41d4-a716-446655440099 |
| **Nome** | SERIE NOVA |
| **Livros** | 0 |

**Uso:** Testar criacao de primeiro livro (TC-BE-02)

---

## Livros

### MT-LIVROS-SERIE-01 - Livros da Serie SEDE (5 livros)

| ID | UUID | Numero | Tipo | Serie | Status |
|----|------|--------|------|-------|--------|
| MT-LIVRO-001 | 550e8400...100 | 1 | MT-TIPO-01 | MT-SERIE-01 | ENCERRADO |
| MT-LIVRO-005 | 550e8400...101 | 5 | MT-TIPO-01 | MT-SERIE-01 | ENCERRADO |
| MT-LIVRO-010 | 550e8400...102 | 10 | MT-TIPO-01 | MT-SERIE-01 | ENCERRADO |
| MT-LIVRO-020 | 550e8400...103 | 20 | MT-TIPO-01 | MT-SERIE-01 | ENCERRADO |
| MT-LIVRO-025 | 550e8400...104 | 25 | MT-TIPO-01 | MT-SERIE-01 | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at)
VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 1, 'ENCERRADO', 'SIMPLES', 500, 500, '2020-01-01', '2020-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 5, 'ENCERRADO', 'SIMPLES', 500, 500, '2021-01-01', '2021-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 10, 'ENCERRADO', 'SIMPLES', 500, 500, '2022-01-01', '2022-01-01'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 20, 'ENCERRADO', 'SIMPLES', 500, 500, '2023-01-01', '2023-01-01'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 25, 'ABERTO', 'SIMPLES', 500, 120, '2024-01-01', '2024-01-01');
```

---

### MT-LIVRO-025 - Livro 025 (Aberto, para testes)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-025 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Numero** | 25 |
| **Serie** | MT-SERIE-01 |
| **Status** | ABERTO |
| **Folhas Utilizadas** | 120 |
| **Limite Folhas** | 500 |
| **Total Atos** | 45 |

**Uso:** Testes de edicao, visualizacao, validacao de sequencia

---

### MT-LIVRO-ENCERRADO - Livro encerrado

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-ENCERRADO |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Numero** | 1 |
| **Status** | ENCERRADO |

**Uso:** Teste de bloqueio de edicao (TC-BE-15)

---

### MT-LIVRO-TENANT-B - Livro do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440199 |
| **Tenant** | MT-TENANT-B |
| **Numero** | 1 |

**Uso:** Testes de seguranca cross-tenant (TC-BE-17)

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF061 Backend
-- ================================================

-- Limpar dados existentes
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
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Operador"]', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'operador@cartorio-a.com.br', '$2b$12$hashedPassword', 'Operador Cartorio A', 'ATIVO', '["Operador"]', '2024-01-01 00:00:00');

-- ================================================
-- TIPOS DE LIVRO
-- ================================================

INSERT INTO tipos_livro (id, tenant_id, nome, codigo, limite_folhas_padrao, paginacao_padrao, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'Livro A - Nascimentos', 'A', 500, 'SIMPLES', 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440000', 'Livro B - Casamentos', 'B', 500, 'FRENTE_VERSO', 'ATIVO', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440012', '550e8400-e29b-41d4-a716-446655440000', 'Livro C - Obitos', 'C', 500, 'SIMPLES', 'ATIVO', '2024-01-01');

-- ================================================
-- SERIES
-- ================================================

INSERT INTO series (id, tenant_id, nome, codigo, status, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440020', '550e8400-e29b-41d4-a716-446655440000', 'SEDE', '001', 'ATIVA', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440021', '550e8400-e29b-41d4-a716-446655440000', 'DISTRITO', '002', 'ATIVA', '2024-01-01'),
('550e8400-e29b-41d4-a716-446655440099', '550e8400-e29b-41d4-a716-446655440000', 'SERIE NOVA', '003', 'ATIVA', '2024-01-01');

-- ================================================
-- LIVROS
-- ================================================

INSERT INTO livros (id, tenant_id, tipo_id, serie_id, numero, status, paginacao, limite_folhas, folhas_utilizadas, data_abertura, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 1, 'ENCERRADO', 'SIMPLES', 500, 500, '2020-01-01', '2020-01-01'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 5, 'ENCERRADO', 'SIMPLES', 500, 500, '2021-01-01', '2021-01-01'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 10, 'ENCERRADO', 'SIMPLES', 500, 500, '2022-01-01', '2022-01-01'),
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 20, 'ENCERRADO', 'SIMPLES', 500, 500, '2023-01-01', '2023-01-01'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440020', 25, 'ABERTO', 'SIMPLES', 500, 120, '2024-01-01', '2024-01-01');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-A | Todos | Tenant principal de testes |
| MT-TENANT-B | TC-BE-17 | Testes cross-tenant |
| MT-USER-ADMIN | TC-BE-01 a TC-BE-16 | Usuario com permissoes |
| MT-USER-OPERADOR | TC-BE-08 | Usuario sem permissao de abertura |
| MT-TIPO-01 | Maioria dos testes | Tipo principal de livro |
| MT-SERIE-01 | Maioria dos testes | Serie principal |
| MT-SERIE-NOVA | TC-BE-02 | Testar primeiro livro |
| MT-LIVRO-025 | TC-BE-06, TC-BE-07, TC-BE-13 | Livro aberto para testes |
| MT-LIVRO-ENCERRADO | TC-BE-15 | Testar bloqueio de edicao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
