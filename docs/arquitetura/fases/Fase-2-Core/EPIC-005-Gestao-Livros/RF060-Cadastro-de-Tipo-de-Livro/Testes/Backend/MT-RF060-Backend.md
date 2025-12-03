# Massa de Teste Backend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**TC Relacionado:** TC-RF060-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |
| Usuarios | 2 | MT-USER-01, MT-USER-02 |
| Tipos de Livro | 12 | MT-TIPO-01 a MT-TIPO-12 |
| Competencias | 3 | CIVIL, NOTAS, IMOVEIS |

---

## Tenants

### MT-TENANT-01 - Cartorio A (Principal)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio de Notas |
| **CNPJ** | 12.345.678/0001-01 |
| **Status** | ATIVO |
| **Tipos de Livro** | 7 |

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

### MT-TENANT-02 - Cartorio B (Secundario)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TENANT-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio de Notas |
| **CNPJ** | 98.765.432/0001-99 |
| **Status** | ATIVO |
| **Tipos de Livro** | 5 |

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

### MT-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio A |
| **Roles** | ["Admin", "Configurador"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Administrador Cartorio A',
  'ATIVO',
  '["Admin", "Configurador"]',
  '2024-01-01 00:00:00'
);
```

---

### MT-USER-02 - Admin Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | MT-TENANT-02 |
| **Email** | admin@cartorio-b.com.br |
| **Senha** | Admin@123 |
| **Nome** | Administrador Cartorio B |
| **Roles** | ["Admin"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440011',
  '550e8400-e29b-41d4-a716-446655440001',
  'admin@cartorio-b.com.br',
  '$2b$12$hashedPasswordB',
  'Administrador Cartorio B',
  'ATIVO',
  '["Admin"]',
  '2024-02-01 00:00:00'
);
```

---

## Tipos de Livro - Tenant A (7 tipos)

### MT-TIPO-01 - Livro A (CIVIL)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | A |
| **Nome** | Livro A |
| **Competencia** | CIVIL |
| **Paginacao** | SIMPLES |
| **Status** | ATIVO |

---

### MT-TIPO-02 - Livro B (CIVIL)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440101 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | B |
| **Nome** | Livro B |
| **Competencia** | CIVIL |
| **Paginacao** | SIMPLES |
| **Status** | ATIVO |

---

### MT-TIPO-03 - Livro C (CIVIL)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440102 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | C |
| **Nome** | Livro C |
| **Competencia** | CIVIL |
| **Paginacao** | SIMPLES |
| **Status** | ATIVO |

---

### MT-TIPO-04 - Livro de Notas (NOTAS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440103 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | NOTAS |
| **Nome** | Livro de Notas |
| **Descricao** | Escrituras publicas |
| **Competencia** | NOTAS |
| **Prefixo** | NOT- |
| **Paginacao** | FRENTE_VERSO |
| **Folhas por Livro** | 200 |
| **Cor** | #1976d2 |
| **Status** | ATIVO |
| **Livros Criados** | 5 |

---

### MT-TIPO-05 - Procuracoes (NOTAS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440104 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | PROC |
| **Nome** | Procuracoes |
| **Competencia** | NOTAS |
| **Paginacao** | SIMPLES |
| **Status** | ATIVO |

---

### MT-TIPO-06 - Testamentos (NOTAS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-06 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440105 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | TEST |
| **Nome** | Testamentos |
| **Competencia** | NOTAS |
| **Paginacao** | SIMPLES |
| **Status** | ATIVO |

---

### MT-TIPO-07 - Atas Notariais (NOTAS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-07 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440106 |
| **Tenant** | MT-TENANT-01 |
| **Codigo** | ATA |
| **Nome** | Atas Notariais |
| **Competencia** | NOTAS |
| **Paginacao** | SIMPLES |
| **Status** | INATIVO |

---

## Tipos de Livro - Tenant B (5 tipos)

### MT-TIPO-08 - Livro A Tenant B (CIVIL)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-08 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440107 |
| **Tenant** | MT-TENANT-02 |
| **Codigo** | A |
| **Nome** | Livro A |
| **Competencia** | CIVIL |
| **Status** | ATIVO |

---

### MT-TIPO-09 - Livro 2 (IMOVEIS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-09 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440108 |
| **Tenant** | MT-TENANT-02 |
| **Codigo** | 2 |
| **Nome** | Livro 2 |
| **Descricao** | Registro Geral |
| **Competencia** | IMOVEIS |
| **Paginacao** | FRENTE_VERSO |
| **Status** | ATIVO |

---

### MT-TIPO-10 - Livro 3 (IMOVEIS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-10 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440109 |
| **Tenant** | MT-TENANT-02 |
| **Codigo** | 3 |
| **Nome** | Livro 3 |
| **Competencia** | IMOVEIS |
| **Status** | ATIVO |

---

### MT-TIPO-11 - Livro 4 (IMOVEIS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-11 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440110 |
| **Tenant** | MT-TENANT-02 |
| **Codigo** | 4 |
| **Nome** | Livro 4 |
| **Competencia** | IMOVEIS |
| **Status** | ATIVO |

---

### MT-TIPO-12 - Livro 5 (IMOVEIS)

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-12 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440111 |
| **Tenant** | MT-TENANT-02 |
| **Codigo** | 5 |
| **Nome** | Livro 5 |
| **Competencia** | IMOVEIS |
| **Status** | ATIVO |

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF060 Backend
-- ================================================

-- Limpar dados existentes (ordem reversa por FK)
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
('550e8400-e29b-41d4-a716-446655440001', 'Cartorio do 2o Oficio de Notas', '98765432000199', 'ATIVO', 'BASICO', '2024-02-01 00:00:00');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440010', '550e8400-e29b-41d4-a716-446655440000', 'admin@cartorio-a.com.br', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH', 'Administrador Cartorio A', 'ATIVO', '["Admin", "Configurador"]', '2024-01-01 00:00:00'),
('550e8400-e29b-41d4-a716-446655440011', '550e8400-e29b-41d4-a716-446655440001', 'admin@cartorio-b.com.br', '$2b$12$hashedPasswordB', 'Administrador Cartorio B', 'ATIVO', '["Admin"]', '2024-02-01 00:00:00');

-- ================================================
-- TIPOS DE LIVRO - Tenant A (7 tipos)
-- ================================================

INSERT INTO tipos_livro (id, tenant_id, codigo, nome, descricao, competencia, prefixo, sufixo, paginacao, folhas_por_livro, permite_sublivros, cor_identificacao, status, created_at, created_by) VALUES
-- CIVIL
('550e8400-e29b-41d4-a716-446655440100', '550e8400-e29b-41d4-a716-446655440000', 'A', 'Livro A', 'Nascimentos', 'CIVIL', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440101', '550e8400-e29b-41d4-a716-446655440000', 'B', 'Livro B', 'Casamentos', 'CIVIL', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440102', '550e8400-e29b-41d4-a716-446655440000', 'C', 'Livro C', 'Obitos', 'CIVIL', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),

-- NOTAS
('550e8400-e29b-41d4-a716-446655440103', '550e8400-e29b-41d4-a716-446655440000', 'NOTAS', 'Livro de Notas', 'Escrituras publicas', 'NOTAS', 'NOT-', '-2025', 'FRENTE_VERSO', 200, false, '#1976d2', 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440104', '550e8400-e29b-41d4-a716-446655440000', 'PROC', 'Procuracoes', 'Procuracoes publicas', 'NOTAS', 'PROC-', NULL, 'SIMPLES', NULL, false, '#dc004e', 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440105', '550e8400-e29b-41d4-a716-446655440000', 'TEST', 'Testamentos', 'Testamentos publicos', 'NOTAS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010'),
('550e8400-e29b-41d4-a716-446655440106', '550e8400-e29b-41d4-a716-446655440000', 'ATA', 'Atas Notariais', 'Atas e constatacoes', 'NOTAS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'INATIVO', '2024-01-01 00:00:00', '550e8400-e29b-41d4-a716-446655440010');

-- ================================================
-- TIPOS DE LIVRO - Tenant B (5 tipos)
-- ================================================

INSERT INTO tipos_livro (id, tenant_id, codigo, nome, descricao, competencia, prefixo, sufixo, paginacao, folhas_por_livro, permite_sublivros, cor_identificacao, status, created_at, created_by) VALUES
-- CIVIL
('550e8400-e29b-41d4-a716-446655440107', '550e8400-e29b-41d4-a716-446655440001', 'A', 'Livro A', 'Nascimentos', 'CIVIL', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-02-01 00:00:00', '550e8400-e29b-41d4-a716-446655440011'),

-- IMOVEIS
('550e8400-e29b-41d4-a716-446655440108', '550e8400-e29b-41d4-a716-446655440001', '2', 'Livro 2', 'Registro Geral', 'IMOVEIS', NULL, NULL, 'FRENTE_VERSO', NULL, false, NULL, 'ATIVO', '2024-02-01 00:00:00', '550e8400-e29b-41d4-a716-446655440011'),
('550e8400-e29b-41d4-a716-446655440109', '550e8400-e29b-41d4-a716-446655440001', '3', 'Livro 3', 'Registro Auxiliar', 'IMOVEIS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-02-01 00:00:00', '550e8400-e29b-41d4-a716-446655440011'),
('550e8400-e29b-41d4-a716-446655440110', '550e8400-e29b-41d4-a716-446655440001', '4', 'Livro 4', 'Indicador Real', 'IMOVEIS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-02-01 00:00:00', '550e8400-e29b-41d4-a716-446655440011'),
('550e8400-e29b-41d4-a716-446655440111', '550e8400-e29b-41d4-a716-446655440001', '5', 'Livro 5', 'Indicador Pessoal', 'IMOVEIS', NULL, NULL, 'SIMPLES', NULL, false, NULL, 'ATIVO', '2024-02-01 00:00:00', '550e8400-e29b-41d4-a716-446655440011');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF060 Backend
-- ================================================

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
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-TENANT-01 | Todos | Tenant principal de testes |
| MT-TENANT-02 | TC-BE-24, TC-BE-25 | Tenant para testes cross-tenant |
| MT-USER-01 | Todos | Usuario principal de testes |
| MT-USER-02 | TC-BE-24, TC-BE-25 | Usuario de outro tenant |
| MT-TIPO-01 a MT-TIPO-03 | TC-BE-01, TC-BE-02 | Tipos CIVIL |
| MT-TIPO-04 a MT-TIPO-07 | TC-BE-01, TC-BE-02 | Tipos NOTAS |
| MT-TIPO-04 | TC-BE-15, TC-BE-20 | Tipo com livros criados |
| MT-TIPO-07 | TC-BE-21 | Tipo inativo |
| MT-TIPO-08 a MT-TIPO-12 | TC-BE-24, TC-BE-25 | Tipos do Tenant B |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
