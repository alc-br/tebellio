# Massa de Teste E2E - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**TC Relacionado:** TC-RF016-E2E
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 3 | MT-E2E-USER-01 a MT-E2E-USER-03 |
| Livros | 6 | MT-E2E-LIVRO-01 a MT-E2E-LIVRO-06 |
| Arquivos (Fixtures) | 5 | MT-E2E-IMG-01 a MT-E2E-IMG-05 |
| Tenants | 2 | MT-E2E-TENANT-A, MT-E2E-TENANT-B |

---

## Principio

> **Ambiente REAL ou STAGING.**
> Dados criados via scripts SQL ou seeders.
> Arquivos reais em `tests/fixtures/`.

---

## Usuarios

### MT-E2E-USER-01 - Usuario do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-01 |
| **Email** | admin@tenant-a.com.br |
| **Senha** | Admin@123 |
| **Tenant** | MT-E2E-TENANT-A |
| **Role** | Admin |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles)
VALUES (
  'e2e-user-01',
  'e2e-tenant-a',
  'admin@tenant-a.com.br',
  '$2b$12$hashAdmin123',
  'Admin Tenant A',
  'ATIVO',
  '["Admin"]'
);
```

---

### MT-E2E-USER-02 - Usuario do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-E2E-USER-02 |
| **Email** | admin@tenant-b.com.br |
| **Senha** | Admin@123 |
| **Tenant** | MT-E2E-TENANT-B |
| **Role** | Admin |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles)
VALUES (
  'e2e-user-02',
  'e2e-tenant-b',
  'admin@tenant-b.com.br',
  '$2b$12$hashAdmin123',
  'Admin Tenant B',
  'ATIVO',
  '["Admin"]'
);
```

---

## Tenants

### MT-E2E-TENANT-A - Tenant A (Testes principais)

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano)
VALUES (
  'e2e-tenant-a',
  'Cartorio E2E Tenant A',
  '11111111000101',
  'ATIVO',
  'PREMIUM'
);
```

---

### MT-E2E-TENANT-B - Tenant B (Testes cross-tenant)

```sql
INSERT INTO tenants (id, nome, cnpj, status, plano)
VALUES (
  'e2e-tenant-b',
  'Cartorio E2E Tenant B',
  '22222222000102',
  'ATIVO',
  'BASICO'
);
```

---

## Livros

### MT-E2E-LIVRO-01 - Livro DUPLEX vazio (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-duplex-vazio |
| **Tenant** | e2e-tenant-a |
| **Numero** | 1 |
| **Modo** | DUPLEX |
| **Paginas** | 0 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-duplex-vazio',
  'e2e-tenant-a',
  1,
  'NOTAS',
  'DUPLEX',
  'ABERTO'
);
```

**Uso:** TC-E2E-01 (criar primeira pagina)

---

### MT-E2E-LIVRO-02 - Livro DUPLEX com folha 1 FRENTE (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-duplex-frente |
| **Tenant** | e2e-tenant-a |
| **Numero** | 2 |
| **Modo** | DUPLEX |
| **Paginas** | 1 (Folha 1 FRENTE) |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-duplex-frente',
  'e2e-tenant-a',
  2,
  'NOTAS',
  'DUPLEX',
  'ABERTO'
);

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES (
  'e2e-pag-frente-1',
  'e2e-livro-duplex-frente',
  'e2e-tenant-a',
  1,
  1,
  'FRENTE',
  '/uploads/e2e/frente-1.jpg'
);
```

**Uso:** TC-E2E-02 (adicionar VERSO), TC-E2E-04 (marcar verso em branco)

---

### MT-E2E-LIVRO-03 - Livro DUPLEX completo com 5 folhas (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-duplex-completo |
| **Tenant** | e2e-tenant-a |
| **Numero** | 3 |
| **Modo** | DUPLEX |
| **Paginas** | 10 (5 folhas completas) |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-duplex-completo',
  'e2e-tenant-a',
  3,
  'NOTAS',
  'DUPLEX',
  'ABERTO'
);

-- Inserir 10 paginas (5 folhas)
INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-p1', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 1, 1, 'FRENTE', '/uploads/e2e/p1.jpg'),
('e2e-p2', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 2, 1, 'VERSO', '/uploads/e2e/p2.jpg'),
('e2e-p3', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 3, 2, 'FRENTE', '/uploads/e2e/p3.jpg'),
('e2e-p4', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 4, 2, 'VERSO', '/uploads/e2e/p4.jpg'),
('e2e-p5', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 5, 3, 'FRENTE', '/uploads/e2e/p5.jpg'),
('e2e-p6', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 6, 3, 'VERSO', '/uploads/e2e/p6.jpg'),
('e2e-p7', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 7, 4, 'FRENTE', '/uploads/e2e/p7.jpg'),
('e2e-p8', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 8, 4, 'VERSO', '/uploads/e2e/p8.jpg'),
('e2e-p9', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 9, 5, 'FRENTE', '/uploads/e2e/p9.jpg'),
('e2e-p10', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 10, 5, 'VERSO', '/uploads/e2e/p10.jpg');
```

**Uso:** TC-E2E-05 (visualizacao agrupada), TC-E2E-13 (persistencia)

---

### MT-E2E-LIVRO-04 - Livro SIMPLEX com 5 paginas (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-simplex-5pags |
| **Tenant** | e2e-tenant-a |
| **Numero** | 4 |
| **Modo** | SIMPLEX |
| **Paginas** | 5 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-simplex-5pags',
  'e2e-tenant-a',
  4,
  'NOTAS',
  'SIMPLEX',
  'ABERTO'
);

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-s1', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 1, 1, NULL, '/uploads/e2e/s1.jpg'),
('e2e-s2', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 2, 2, NULL, '/uploads/e2e/s2.jpg'),
('e2e-s3', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 3, 3, NULL, '/uploads/e2e/s3.jpg'),
('e2e-s4', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 4, 4, NULL, '/uploads/e2e/s4.jpg'),
('e2e-s5', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 5, 5, NULL, '/uploads/e2e/s5.jpg');
```

**Uso:** TC-E2E-06 (reordenacao), TC-E2E-03

---

### MT-E2E-LIVRO-05 - Livro SIMPLEX com 1 pagina (Tenant A)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-com-pagina |
| **Tenant** | e2e-tenant-a |
| **Numero** | 5 |
| **Modo** | SIMPLEX |
| **Paginas** | 1 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-com-pagina',
  'e2e-tenant-a',
  5,
  'NOTAS',
  'SIMPLEX',
  'ABERTO'
);

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES (
  'e2e-p-lock',
  'e2e-livro-com-pagina',
  'e2e-tenant-a',
  1,
  1,
  NULL,
  '/uploads/e2e/lock.jpg'
);
```

**Uso:** TC-E2E-10 (bloquear alteracao de modo)

---

### MT-E2E-LIVRO-06 - Livro do Tenant B (Cross-tenant)

| Campo | Valor |
|-------|-------|
| **ID** | e2e-livro-tenant-b |
| **Tenant** | e2e-tenant-b |
| **Numero** | 1 |
| **Modo** | DUPLEX |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES (
  'e2e-livro-tenant-b',
  'e2e-tenant-b',
  1,
  'NOTAS',
  'DUPLEX',
  'ABERTO'
);

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-tb-p1', 'e2e-livro-tenant-b', 'e2e-tenant-b', 1, 1, 'FRENTE', '/uploads/e2e/tb-p1.jpg'),
('e2e-tb-p2', 'e2e-livro-tenant-b', 'e2e-tenant-b', 2, 1, 'VERSO', '/uploads/e2e/tb-p2.jpg');
```

**Uso:** TC-E2E-14, TC-E2E-15 (seguranca cross-tenant)

---

## Arquivos de Teste (Fixtures)

### MT-E2E-IMG-01 - Imagem FRENTE

**Arquivo:** `tests/fixtures/e2e/pagina-frente.jpg`

- Tamanho: 2MB
- Tipo: image/jpeg
- Dimensoes: 1200x1800px

**Criacao:**
```bash
# Criar imagem de teste com ImageMagick
convert -size 1200x1800 xc:white \
  -fill black -pointsize 100 -gravity center \
  -annotate +0+0 "FRENTE - PAG 1" \
  tests/fixtures/e2e/pagina-frente.jpg
```

---

### MT-E2E-IMG-02 - Imagem VERSO

**Arquivo:** `tests/fixtures/e2e/pagina-verso.jpg`

- Tamanho: 1.8MB
- Tipo: image/jpeg

```bash
convert -size 1200x1800 xc:white \
  -fill black -pointsize 100 -gravity center \
  -annotate +0+0 "VERSO - PAG 2" \
  tests/fixtures/e2e/pagina-verso.jpg
```

---

### MT-E2E-IMG-03 - Imagem generica (para SIMPLEX)

**Arquivo:** `tests/fixtures/e2e/pagina-generica.jpg`

- Tamanho: 1.5MB

```bash
convert -size 1200x1800 xc:white \
  -fill black -pointsize 80 -gravity center \
  -annotate +0+0 "PAGINA TESTE" \
  tests/fixtures/e2e/pagina-generica.jpg
```

---

### MT-E2E-FILE-LARGE - Arquivo muito grande (15MB)

**Arquivo:** `tests/fixtures/e2e/arquivo-grande.jpg`

- Tamanho: 15MB

```bash
convert -size 4000x6000 xc:white \
  -fill black -pointsize 200 -gravity center \
  -annotate +0+0 "ARQUIVO GRANDE" \
  tests/fixtures/e2e/arquivo-grande.jpg
```

**Uso:** TC-E2E-09 (limite de tamanho)

---

### MT-E2E-FILE-INVALID - Arquivo tipo invalido

**Arquivo:** `tests/fixtures/e2e/malware.exe`

```bash
echo "Fake EXE content" > tests/fixtures/e2e/malware.exe
```

**Uso:** Testar rejeicao de tipo invalido

---

## Scripts de Setup

### Script Completo de Setup E2E

```sql
-- ================================================
-- MASSA DE TESTE E2E - RF016
-- ================================================

-- Limpar dados E2E anteriores
DELETE FROM paginas WHERE livro_id LIKE 'e2e-%';
DELETE FROM livros WHERE id LIKE 'e2e-%';
DELETE FROM users WHERE id LIKE 'e2e-%';
DELETE FROM tenants WHERE id LIKE 'e2e-%';

-- ================================================
-- TENANTS
-- ================================================

INSERT INTO tenants (id, nome, cnpj, status, plano) VALUES
('e2e-tenant-a', 'Cartorio E2E Tenant A', '11111111000101', 'ATIVO', 'PREMIUM'),
('e2e-tenant-b', 'Cartorio E2E Tenant B', '22222222000102', 'ATIVO', 'BASICO');

-- ================================================
-- USUARIOS
-- ================================================

INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles) VALUES
('e2e-user-01', 'e2e-tenant-a', 'admin@tenant-a.com.br', '$2b$12$hashAdmin123', 'Admin Tenant A', 'ATIVO', '["Admin"]'),
('e2e-user-02', 'e2e-tenant-b', 'admin@tenant-b.com.br', '$2b$12$hashAdmin123', 'Admin Tenant B', 'ATIVO', '["Admin"]');

-- ================================================
-- LIVROS E PAGINAS
-- ================================================

-- Livro DUPLEX vazio
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-duplex-vazio', 'e2e-tenant-a', 1, 'NOTAS', 'DUPLEX', 'ABERTO');

-- Livro DUPLEX com folha 1 FRENTE
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-duplex-frente', 'e2e-tenant-a', 2, 'NOTAS', 'DUPLEX', 'ABERTO');

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES ('e2e-pag-frente-1', 'e2e-livro-duplex-frente', 'e2e-tenant-a', 1, 1, 'FRENTE', '/uploads/e2e/frente-1.jpg');

-- Livro DUPLEX completo (5 folhas)
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-duplex-completo', 'e2e-tenant-a', 3, 'NOTAS', 'DUPLEX', 'ABERTO');

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-p1', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 1, 1, 'FRENTE', '/uploads/e2e/p1.jpg'),
('e2e-p2', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 2, 1, 'VERSO', '/uploads/e2e/p2.jpg'),
('e2e-p3', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 3, 2, 'FRENTE', '/uploads/e2e/p3.jpg'),
('e2e-p4', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 4, 2, 'VERSO', '/uploads/e2e/p4.jpg'),
('e2e-p5', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 5, 3, 'FRENTE', '/uploads/e2e/p5.jpg'),
('e2e-p6', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 6, 3, 'VERSO', '/uploads/e2e/p6.jpg'),
('e2e-p7', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 7, 4, 'FRENTE', '/uploads/e2e/p7.jpg'),
('e2e-p8', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 8, 4, 'VERSO', '/uploads/e2e/p8.jpg'),
('e2e-p9', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 9, 5, 'FRENTE', '/uploads/e2e/p9.jpg'),
('e2e-p10', 'e2e-livro-duplex-completo', 'e2e-tenant-a', 10, 5, 'VERSO', '/uploads/e2e/p10.jpg');

-- Livro SIMPLEX com 5 paginas
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-simplex-5pags', 'e2e-tenant-a', 4, 'NOTAS', 'SIMPLEX', 'ABERTO');

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-s1', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 1, 1, NULL, '/uploads/e2e/s1.jpg'),
('e2e-s2', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 2, 2, NULL, '/uploads/e2e/s2.jpg'),
('e2e-s3', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 3, 3, NULL, '/uploads/e2e/s3.jpg'),
('e2e-s4', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 4, 4, NULL, '/uploads/e2e/s4.jpg'),
('e2e-s5', 'e2e-livro-simplex-5pags', 'e2e-tenant-a', 5, 5, NULL, '/uploads/e2e/s5.jpg');

-- Livro SIMPLEX com 1 pagina (para lock de modo)
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-com-pagina', 'e2e-tenant-a', 5, 'NOTAS', 'SIMPLEX', 'ABERTO');

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url)
VALUES ('e2e-p-lock', 'e2e-livro-com-pagina', 'e2e-tenant-a', 1, 1, NULL, '/uploads/e2e/lock.jpg');

-- Livro do Tenant B (cross-tenant)
INSERT INTO livros (id, tenant_id, numero, tipo, modo_paginacao, status)
VALUES ('e2e-livro-tenant-b', 'e2e-tenant-b', 1, 'NOTAS', 'DUPLEX', 'ABERTO');

INSERT INTO paginas (id, livro_id, tenant_id, numero_pagina, folha, face, arquivo_url) VALUES
('e2e-tb-p1', 'e2e-livro-tenant-b', 'e2e-tenant-b', 1, 1, 'FRENTE', '/uploads/e2e/tb-p1.jpg'),
('e2e-tb-p2', 'e2e-livro-tenant-b', 'e2e-tenant-b', 2, 1, 'VERSO', '/uploads/e2e/tb-p2.jpg');

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

### Script de Teardown

```sql
DELETE FROM paginas WHERE livro_id LIKE 'e2e-%';
DELETE FROM livros WHERE id LIKE 'e2e-%';
DELETE FROM users WHERE id LIKE 'e2e-%';
DELETE FROM tenants WHERE id LIKE 'e2e-%';
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-E2E-USER-01 | Todos | Usuario Tenant A |
| MT-E2E-LIVRO-01 | TC-E2E-01 | Livro vazio para testes |
| MT-E2E-LIVRO-02 | TC-E2E-02, TC-E2E-04 | Folha parcial |
| MT-E2E-LIVRO-03 | TC-E2E-05, TC-E2E-13 | Livro completo |
| MT-E2E-LIVRO-04 | TC-E2E-06 | Reordenacao |
| MT-E2E-LIVRO-05 | TC-E2E-10 | Lock de modo |
| MT-E2E-LIVRO-06 | TC-E2E-14, TC-E2E-15 | Cross-tenant |
| MT-E2E-IMG-01 | TC-E2E-01 | Upload FRENTE |
| MT-E2E-IMG-02 | TC-E2E-02 | Upload VERSO |
| MT-E2E-FILE-LARGE | TC-E2E-09 | Limite de tamanho |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
