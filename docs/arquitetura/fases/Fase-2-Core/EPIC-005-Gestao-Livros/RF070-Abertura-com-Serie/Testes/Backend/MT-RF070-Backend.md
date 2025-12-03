# Massa de Teste Backend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**TC Relacionado:** TC-RF070-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Series | 5 | MT-SERIE-01 a MT-SERIE-05 |
| Competencias | 2 | MT-COMPETENCIA-01 a MT-COMPETENCIA-02 |
| Tipos de Livro | 3 | MT-TIPO-LIVRO-A, B, C |
| Livros | 10 | MT-LIVRO-01 a MT-LIVRO-10 |
| Usuarios | 2 | Reusa MT-USER-01 e MT-USER-02 do RF001 |

---

## Series

### MT-SERIE-01 - Serie SEDE (Padrao)

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Codigo** | SEDE |
| **Nome** | Serie Sede Principal |
| **Competencia** | CIVIL (MT-COMPETENCIA-01) |
| **Tenant** | MT-TENANT-01 |
| **Status** | ATIVO |
| **Is_Padrao** | true |

```sql
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, status, is_padrao, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  'uuid-competencia-civil',
  'SEDE',
  'Serie Sede Principal',
  'ATIVO',
  true,
  NOW()
);
```

---

### MT-SERIE-02 - Serie DISTRITO-01

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Codigo** | DISTRITO-01 |
| **Nome** | Serie Distrito 01 |
| **Competencia** | CIVIL |
| **Tenant** | MT-TENANT-01 |
| **Status** | ATIVO |
| **Is_Padrao** | false |

```sql
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, status, is_padrao, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440000',
  'uuid-competencia-civil',
  'DISTRITO-01',
  'Serie Distrito 01',
  'ATIVO',
  false,
  NOW()
);
```

---

### MT-SERIE-03 - Serie DISTRITO-02

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440202 |
| **Codigo** | DISTRITO-02 |
| **Tenant** | MT-TENANT-01 |
| **Status** | ATIVO |
| **Is_Padrao** | false |

---

### MT-SERIE-04 - Serie DISTRITO-03 (Inativa)

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440203 |
| **Codigo** | DISTRITO-03 |
| **Tenant** | MT-TENANT-01 |
| **Status** | INATIVO |
| **Is_Padrao** | false |

**Uso:** Testar bloqueio de criacao de livros em serie inativa

---

### MT-SERIE-05 - Serie SEDE Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-SERIE-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440204 |
| **Codigo** | SEDE |
| **Tenant** | MT-TENANT-02 |
| **Status** | ATIVO |

**Uso:** Testar isolamento cross-tenant

---

## Livros com Series

### MT-LIVROS-SEDE - Livros da Serie SEDE (5 livros)

| ID | UUID | Numero | Serie | Tipo | Tenant |
|----|------|--------|-------|------|--------|
| MT-LIVRO-01 | uuid...300 | 1 | SEDE | LIVRO_A | Tenant A |
| MT-LIVRO-02 | uuid...301 | 2 | SEDE | LIVRO_A | Tenant A |
| MT-LIVRO-03 | uuid...302 | 3 | SEDE | LIVRO_A | Tenant A |
| MT-LIVRO-04 | uuid...303 | 4 | SEDE | LIVRO_B | Tenant A |
| MT-LIVRO-05 | uuid...304 | 5 | SEDE | LIVRO_A | Tenant A |

```sql
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440302', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 3, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/003/', NOW()),
('550e8400-e29b-41d4-a716-446655440303', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-b', 4, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_B/004/', NOW()),
('550e8400-e29b-41d4-a716-446655440304', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 5, 'ENCERRADO', '/tenant-a/CIVIL/SEDE/LIVRO_A/005/', NOW());
```

---

### MT-LIVROS-DISTRITO01 - Livros da Serie DISTRITO-01 (3 livros)

| ID | UUID | Numero | Serie | Tipo | Tenant |
|----|------|--------|-------|------|--------|
| MT-LIVRO-06 | uuid...305 | 1 | DISTRITO-01 | LIVRO_A | Tenant A |
| MT-LIVRO-07 | uuid...306 | 2 | DISTRITO-01 | LIVRO_A | Tenant A |
| MT-LIVRO-08 | uuid...307 | 1 | DISTRITO-01 | LIVRO_B | Tenant A |

**Nota:** Livro 1 existe tanto como LIVRO_A quanto LIVRO_B (tipos diferentes)

```sql
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440305', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440306', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440307', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-b', 1, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_B/001/', NOW());
```

---

## Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF070 Backend
-- ================================================

-- Limpar dados existentes (RF070 depende de RF005)
DELETE FROM livros WHERE serie_id IN (
  SELECT id FROM series WHERE tenant_id = '550e8400-e29b-41d4-a716-446655440000'
);
DELETE FROM series WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

-- ================================================
-- SERIES (RF005)
-- ================================================

-- Tenant A - Competencia CIVIL
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, status, is_padrao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', 'uuid-competencia-civil', 'SEDE', 'Serie Sede Principal', 'ATIVO', true, NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', 'uuid-competencia-civil', 'DISTRITO-01', 'Serie Distrito 01', 'ATIVO', false, NOW()),
('550e8400-e29b-41d4-a716-446655440202', '550e8400-e29b-41d4-a716-446655440000', 'uuid-competencia-civil', 'DISTRITO-02', 'Serie Distrito 02', 'ATIVO', false, NOW()),
('550e8400-e29b-41d4-a716-446655440203', '550e8400-e29b-41d4-a716-446655440000', 'uuid-competencia-civil', 'DISTRITO-03', 'Serie Distrito 03 (Inativa)', 'INATIVO', false, NOW());

-- Tenant B - Competencia CIVIL
INSERT INTO series (id, tenant_id, competencia_id, codigo, nome, status, is_padrao, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440204', '550e8400-e29b-41d4-a716-446655440001', 'uuid-competencia-civil', 'SEDE', 'Serie Sede Tenant B', 'ATIVO', true, NOW());

-- ================================================
-- LIVROS (RF070)
-- ================================================

-- Livros da Serie SEDE (Tenant A)
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440301', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440302', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 3, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_A/003/', NOW()),
('550e8400-e29b-41d4-a716-446655440303', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-b', 4, 'ABERTO', '/tenant-a/CIVIL/SEDE/LIVRO_B/004/', NOW()),
('550e8400-e29b-41d4-a716-446655440304', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440200', 'uuid-tipo-livro-a', 5, 'ENCERRADO', '/tenant-a/CIVIL/SEDE/LIVRO_A/005/', NOW());

-- Livros da Serie DISTRITO-01 (Tenant A)
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440305', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/001/', NOW()),
('550e8400-e29b-41d4-a716-446655440306', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-a', 2, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_A/002/', NOW()),
('550e8400-e29b-41d4-a716-446655440307', '550e8400-e29b-41d4-a716-446655440000', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440201', 'uuid-tipo-livro-b', 1, 'ABERTO', '/tenant-a/CIVIL/DISTRITO-01/LIVRO_B/001/', NOW());

-- Livros da Serie SEDE (Tenant B) - Para teste cross-tenant
INSERT INTO livros (id, tenant_id, competencia_id, serie_id, tipo_livro_id, numero, status, storage_path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440308', '550e8400-e29b-41d4-a716-446655440001', 'uuid-comp-civil', '550e8400-e29b-41d4-a716-446655440204', 'uuid-tipo-livro-a', 1, 'ABERTO', '/tenant-b/CIVIL/SEDE/LIVRO_A/001/', NOW());

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-SERIE-01 (SEDE) | TC-BE-01 a TC-BE-08 | Serie padrao principal |
| MT-SERIE-02 (DISTRITO-01) | TC-BE-09, TC-BE-15 | Serie secundaria para testes |
| MT-SERIE-03 (DISTRITO-02) | TC-BE-19 | Criacao e vinculacao |
| MT-SERIE-04 (INATIVA) | TC-BE-05, TC-BE-13 | Teste de serie inativa |
| MT-SERIE-05 (Tenant B) | TC-BE-17 | Teste cross-tenant |
| MT-LIVROS-SEDE | TC-BE-03, TC-BE-10, TC-BE-15 | Livros para testes de unicidade |
| MT-LIVROS-DISTRITO01 | TC-BE-09, TC-BE-15 | Livros em serie secundaria |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
