# Massa de Teste Backend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**TC Relacionado:** TC-RF016-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Livros | 6 | MT-LIVRO-01 a MT-LIVRO-06 |
| Paginas | 15 | MT-PAGINA-01 a MT-PAGINA-15 |
| Arquivos de Teste | 10 | MT-FILE-01 a MT-FILE-10 |
| Tipos de Livro | 3 | MT-TIPO-LIVRO-01 a MT-TIPO-LIVRO-03 |
| Payloads SQL Injection | 3 | MT-SQLI-FOLHA-01 a MT-SQLI-FOLHA-03 |

---

## Livros

### MT-LIVRO-01 - Livro SIMPLEX do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441000 |
| **Tenant** | MT-TENANT-01 (Tenant A) |
| **Numero** | 1 |
| **Tipo** | NOTAS |
| **Competencia** | ESCRITURAS |
| **Modo Paginacao** | SIMPLEX |
| **Status** | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441000',
  '550e8400-e29b-41d4-a716-446655440000', -- Tenant A
  1,
  'NOTAS',
  'ESCRITURAS',
  'SIMPLEX',
  'ABERTO',
  '2024-01-01 00:00:00'
);
```

---

### MT-LIVRO-02 - Livro DUPLEX do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441001 |
| **Tenant** | MT-TENANT-01 (Tenant A) |
| **Numero** | 2 |
| **Tipo** | NOTAS |
| **Modo Paginacao** | DUPLEX |
| **Status** | ABERTO |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441001',
  '550e8400-e29b-41d4-a716-446655440000', -- Tenant A
  2,
  'NOTAS',
  'PROCURACOES',
  'DUPLEX',
  'ABERTO',
  '2024-02-01 00:00:00'
);
```

---

### MT-LIVRO-03 - Livro DUPLEX com 5 folhas completas

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441002 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 3 |
| **Modo Paginacao** | DUPLEX |
| **Paginas** | 10 (5 folhas x 2 faces) |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441002',
  '550e8400-e29b-41d4-a716-446655440000',
  3,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-03-01 00:00:00'
);

-- Inserir 10 paginas (5 folhas)
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url, created_at) VALUES
('pag-01', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 1, 1, 'FRENTE', '/uploads/t1/l3/p1.jpg', NOW()),
('pag-02', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 2, 1, 'VERSO', '/uploads/t1/l3/p2.jpg', NOW()),
('pag-03', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 3, 2, 'FRENTE', '/uploads/t1/l3/p3.jpg', NOW()),
('pag-04', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 4, 2, 'VERSO', '/uploads/t1/l3/p4.jpg', NOW()),
('pag-05', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 5, 3, 'FRENTE', '/uploads/t1/l3/p5.jpg', NOW()),
('pag-06', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 6, 3, 'VERSO', '/uploads/t1/l3/p6.jpg', NOW()),
('pag-07', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 7, 4, 'FRENTE', '/uploads/t1/l3/p7.jpg', NOW()),
('pag-08', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 8, 4, 'VERSO', '/uploads/t1/l3/p8.jpg', NOW()),
('pag-09', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 9, 5, 'FRENTE', '/uploads/t1/l3/p9.jpg', NOW()),
('pag-10', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 10, 5, 'VERSO', '/uploads/t1/l3/p10.jpg', NOW());
```

---

### MT-LIVRO-04 - Livro SIMPLEX com 100 paginas (Performance)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441003 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 4 |
| **Modo Paginacao** | SIMPLEX |
| **Paginas** | 100 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441003',
  '550e8400-e29b-41d4-a716-446655440000',
  4,
  'NOTAS',
  'SIMPLEX',
  'ABERTO',
  '2024-04-01 00:00:00'
);

-- Script para inserir 100 paginas (usar em setup)
-- DO $$
-- BEGIN
--   FOR i IN 1..100 LOOP
--     INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
--     VALUES (uuid_generate_v4(), '550e8400-e29b-41d4-a716-446655441003', '550e8400-e29b-41d4-a716-446655440000', i, i, NULL, '/uploads/t1/l4/p' || i || '.jpg');
--   END LOOP;
-- END $$;
```

---

### MT-LIVRO-05 - Livro DUPLEX do Tenant B (Cross-tenant)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441004 |
| **Tenant** | MT-TENANT-02 (Tenant B) |
| **Numero** | 1 |
| **Modo Paginacao** | DUPLEX |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441004',
  '550e8400-e29b-41d4-a716-446655440001', -- Tenant B
  1,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-05-01 00:00:00'
);
```

---

### MT-LIVRO-06 - Livro DUPLEX com folha parcial (so frente)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-06 |
| **UUID** | 550e8400-e29b-41d4-a716-446655441005 |
| **Tenant** | MT-TENANT-01 |
| **Numero** | 5 |
| **Modo Paginacao** | DUPLEX |
| **Folha 1** | FRENTE apenas |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441005',
  '550e8400-e29b-41d4-a716-446655440000',
  5,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-06-01 00:00:00'
);

-- Inserir apenas a frente
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES (
  'pag-frente-only',
  '550e8400-e29b-41d4-a716-446655441005',
  '550e8400-e29b-41d4-a716-446655440000',
  1,
  1,
  'FRENTE',
  '/uploads/t1/l5/p1.jpg'
);
```

---

## Tipos de Livro

### MT-TIPO-LIVRO-01 - Tipo sem modo padrao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-LIVRO-01 |
| **Nome** | NOTAS |
| **Modo Paginacao Padrao** | NULL (usuario escolhe) |

```sql
INSERT INTO tipos_livro (id, nome, modo_paginacao_padrao)
VALUES ('tipo-01', 'NOTAS', NULL);
```

---

### MT-TIPO-LIVRO-02 - Tipo com modo DUPLEX padrao

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-LIVRO-02 |
| **Nome** | ESCRITURAS |
| **Modo Paginacao Padrao** | DUPLEX |

```sql
INSERT INTO tipos_livro (id, nome, modo_paginacao_padrao)
VALUES ('tipo-02', 'ESCRITURAS', 'DUPLEX');
```

---

### MT-TIPO-LIVRO-03 - Tipo com modo SIMPLEX bloqueado

| Campo | Valor |
|-------|-------|
| **ID** | MT-TIPO-LIVRO-03 |
| **Nome** | ATAS |
| **Modo Paginacao Padrao** | SIMPLEX |
| **Modo Bloqueado** | TRUE (nao pode alterar) |

```sql
INSERT INTO tipos_livro (id, nome, modo_paginacao_padrao, modo_bloqueado)
VALUES ('tipo-03', 'ATAS', 'SIMPLEX', TRUE);
```

---

## Arquivos de Teste

### MT-FILE-01 - Imagem JPG valida (Frente)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-01 |
| **Nome** | pagina-frente.jpg |
| **Tipo** | image/jpeg |
| **Tamanho** | 2MB |
| **Pixels Brancos** | 10% |

**Localizacao:** `tests/fixtures/images/pagina-frente.jpg`

---

### MT-FILE-02 - Imagem JPG valida (Verso)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-02 |
| **Nome** | pagina-verso.jpg |
| **Tipo** | image/jpeg |
| **Tamanho** | 1.5MB |

**Localizacao:** `tests/fixtures/images/pagina-verso.jpg`

---

### MT-FILE-03 - Imagem em branco (> 95% pixels brancos)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-03 |
| **Nome** | pagina-branca.jpg |
| **Tipo** | image/jpeg |
| **Tamanho** | 500KB |
| **Pixels Brancos** | 98% |

**Localizacao:** `tests/fixtures/images/pagina-branca.jpg`

---

### MT-FILE-04 - PDF valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-04 |
| **Nome** | documento.pdf |
| **Tipo** | application/pdf |
| **Tamanho** | 3MB |

**Localizacao:** `tests/fixtures/pdfs/documento.pdf`

---

### MT-FILE-05 - PNG valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-05 |
| **Nome** | pagina.png |
| **Tipo** | image/png |
| **Tamanho** | 1MB |

**Localizacao:** `tests/fixtures/images/pagina.png`

---

### MT-FILE-INVALID - Arquivo tipo invalido (.exe)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-INVALID |
| **Nome** | malware.exe |
| **Tipo** | application/x-msdownload |
| **Tamanho** | 500KB |

**Uso:** Testar rejeicao de tipo invalido

---

### MT-FILE-LARGE - Arquivo muito grande (15MB)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-LARGE |
| **Nome** | imagem-grande.jpg |
| **Tipo** | image/jpeg |
| **Tamanho** | 15MB |

**Uso:** Testar limite de tamanho

---

### MT-FILE-MALICIOUS - Nome com Path Traversal

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-MALICIOUS |
| **Nome Original** | ../../etc/passwd.jpg |
| **Nome Esperado (sanitizado)** | {UUID}.jpg |

**Uso:** Testar prevencao de path traversal

---

## Payloads SQL Injection

### MT-SQLI-FOLHA-01 - Injection no parametro folha

| ID | Payload | Campo |
|----|---------|-------|
| MT-SQLI-FOLHA-01 | `1' OR '1'='1` | folha |

**Uso:**
```http
POST /api/livros/{id}/paginas
folha=1' OR '1'='1
face=FRENTE
```

---

### MT-SQLI-FOLHA-02 - UNION Select

| ID | Payload | Campo |
|----|---------|-------|
| MT-SQLI-FOLHA-02 | `1 UNION SELECT * FROM users--` | folha |

---

### MT-SQLI-FOLHA-03 - Time-based

| ID | Payload | Campo |
|----|---------|-------|
| MT-SQLI-FOLHA-03 | `1; WAITFOR DELAY '00:00:05'--` | folha |

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF016 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM paginas WHERE livro_id IN (
  SELECT id FROM livros WHERE tenant_id IN (
    '550e8400-e29b-41d4-a716-446655440000',
    '550e8400-e29b-41d4-a716-446655440001'
  )
);

DELETE FROM livros WHERE id IN (
  '550e8400-e29b-41d4-a716-446655441000',
  '550e8400-e29b-41d4-a716-446655441001',
  '550e8400-e29b-41d4-a716-446655441002',
  '550e8400-e29b-41d4-a716-446655441003',
  '550e8400-e29b-41d4-a716-446655441004',
  '550e8400-e29b-41d4-a716-446655441005'
);

-- ================================================
-- TIPOS DE LIVRO
-- ================================================

INSERT INTO tipos_livro (id, nome, modo_paginacao_padrao, modo_bloqueado) VALUES
('tipo-01', 'NOTAS', NULL, FALSE),
('tipo-02', 'ESCRITURAS', 'DUPLEX', FALSE),
('tipo-03', 'ATAS', 'SIMPLEX', TRUE);

-- ================================================
-- LIVROS
-- ================================================

-- Livro SIMPLEX do Tenant A
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441000',
  '550e8400-e29b-41d4-a716-446655440000',
  1,
  'NOTAS',
  'ESCRITURAS',
  'SIMPLEX',
  'ABERTO',
  '2024-01-01 00:00:00'
);

-- Livro DUPLEX do Tenant A
INSERT INTO livros (id, tenant_id, numero, tipo, competencia, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441001',
  '550e8400-e29b-41d4-a716-446655440000',
  2,
  'NOTAS',
  'PROCURACOES',
  'DUPLEX',
  'ABERTO',
  '2024-02-01 00:00:00'
);

-- Livro DUPLEX com 5 folhas completas
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441002',
  '550e8400-e29b-41d4-a716-446655440000',
  3,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-03-01 00:00:00'
);

-- Paginas do Livro 3 (5 folhas)
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url, created_at) VALUES
('pag-01', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 1, 1, 'FRENTE', '/uploads/t1/l3/p1.jpg', NOW()),
('pag-02', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 2, 1, 'VERSO', '/uploads/t1/l3/p2.jpg', NOW()),
('pag-03', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 3, 2, 'FRENTE', '/uploads/t1/l3/p3.jpg', NOW()),
('pag-04', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 4, 2, 'VERSO', '/uploads/t1/l3/p4.jpg', NOW()),
('pag-05', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 5, 3, 'FRENTE', '/uploads/t1/l3/p5.jpg', NOW()),
('pag-06', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 6, 3, 'VERSO', '/uploads/t1/l3/p6.jpg', NOW()),
('pag-07', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 7, 4, 'FRENTE', '/uploads/t1/l3/p7.jpg', NOW()),
('pag-08', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 8, 4, 'VERSO', '/uploads/t1/l3/p8.jpg', NOW()),
('pag-09', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 9, 5, 'FRENTE', '/uploads/t1/l3/p9.jpg', NOW()),
('pag-10', '550e8400-e29b-41d4-a716-446655441002', '550e8400-e29b-41d4-a716-446655440000', 10, 5, 'VERSO', '/uploads/t1/l3/p10.jpg', NOW());

-- Livro DUPLEX do Tenant B (cross-tenant)
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441004',
  '550e8400-e29b-41d4-a716-446655440001',
  1,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-05-01 00:00:00'
);

-- Livro com folha parcial (so frente)
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655441005',
  '550e8400-e29b-41d4-a716-446655440000',
  5,
  'NOTAS',
  'DUPLEX',
  'ABERTO',
  '2024-06-01 00:00:00'
);

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES (
  'pag-frente-only',
  '550e8400-e29b-41d4-a716-446655441005',
  '550e8400-e29b-41d4-a716-446655440000',
  1,
  1,
  'FRENTE',
  '/uploads/t1/l5/p1.jpg'
);

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF016 Backend
-- ================================================

DELETE FROM paginas WHERE livro_id IN (
  SELECT id FROM livros WHERE id IN (
    '550e8400-e29b-41d4-a716-446655441000',
    '550e8400-e29b-41d4-a716-446655441001',
    '550e8400-e29b-41d4-a716-446655441002',
    '550e8400-e29b-41d4-a716-446655441003',
    '550e8400-e29b-41d4-a716-446655441004',
    '550e8400-e29b-41d4-a716-446655441005'
  )
);

DELETE FROM livros WHERE id IN (
  '550e8400-e29b-41d4-a716-446655441000',
  '550e8400-e29b-41d4-a716-446655441001',
  '550e8400-e29b-41d4-a716-446655441002',
  '550e8400-e29b-41d4-a716-446655441003',
  '550e8400-e29b-41d4-a716-446655441004',
  '550e8400-e29b-41d4-a716-446655441005'
);

DELETE FROM tipos_livro WHERE id IN ('tipo-01', 'tipo-02', 'tipo-03');
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-LIVRO-01 | TC-BE-09 | Livro SIMPLEX para testes |
| MT-LIVRO-02 | TC-BE-06, TC-BE-07 | Livro DUPLEX para insercao |
| MT-LIVRO-03 | TC-BE-27 | Livro com folhas completas |
| MT-LIVRO-04 | TC-BE-30 | Performance - listagem grande |
| MT-LIVRO-05 | TC-BE-31, TC-BE-32 | Cross-tenant security |
| MT-LIVRO-06 | TC-BE-10, TC-BE-22 | Folha parcial (so frente) |
| MT-FILE-01 | TC-BE-06 | Upload de frente |
| MT-FILE-02 | TC-BE-07 | Upload de verso |
| MT-FILE-03 | TC-BE-15 | Deteccao de pagina em branco |
| MT-FILE-INVALID | TC-BE-13 | Rejeicao de tipo invalido |
| MT-FILE-LARGE | TC-BE-14 | Limite de tamanho |
| MT-SQLI-FOLHA-01 | TC-BE-34 | SQL Injection |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
