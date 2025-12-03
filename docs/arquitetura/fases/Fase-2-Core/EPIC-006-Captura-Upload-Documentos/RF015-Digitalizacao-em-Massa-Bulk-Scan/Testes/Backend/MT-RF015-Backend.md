# Massa de Teste Backend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**TC Relacionado:** TC-RF015-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Usuarios | 2 | MT-BE-USER-01, MT-BE-USER-02 |
| Livros | 3 | MT-BE-LIVRO-01 a MT-BE-LIVRO-03 |
| PDFs de Teste | 8 | MT-BE-PDF-* |
| Jobs | 5 | MT-BE-JOB-* |
| Tenants | 2 | Tenant A, Tenant B |

---

## Usuarios

### MT-BE-USER-01 - Admin Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-USER-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 (Tenant A) |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Operador", "BulkUpload"] |

---

### MT-BE-USER-02 - Operador Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-USER-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440011 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 (Tenant B) |
| **Email** | operador@cartorio-b.com.br |
| **Senha** | Oper@123 |
| **Roles** | ["Operador", "BulkUpload"] |

---

## Livros

### MT-BE-LIVRO-01 - Livro Tenant A (Aberto)

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-LIVRO-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440100 |
| **Tenant** | Tenant A |
| **Numero** | 1 |
| **Tipo** | ESCRITURAS |
| **Status** | ABERTO |
| **Paginas Atuais** | 50 |

```sql
INSERT INTO livros (id, tenant_id, numero, tipo, status, paginas_count)
VALUES ('550e8400-e29b-41d4-a716-446655440100',
        '550e8400-e29b-41d4-a716-446655440000',
        1, 'ESCRITURAS', 'ABERTO', 50);
```

---

### MT-BE-LIVRO-02 - Livro Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-LIVRO-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440999 |
| **Tenant** | Tenant B |
| **Numero** | 1 |
| **Status** | ABERTO |

**Uso:** Testar bloqueio cross-tenant (TC-BE-05)

---

## PDFs de Teste

### MT-BE-PDF-150 - PDF com 150 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-150 |
| **Arquivo** | livro-completo-150.pdf |
| **Tamanho** | 25 MB |
| **Paginas** | 150 |
| **Formato** | A4, 300 DPI |

**Geracao:**
```bash
# Script para gerar PDF de teste
convert -density 300 -size 2480x3508 \
  xc:white -pointsize 72 -annotate +100+100 'Pagina %d' \
  livro-completo-150.pdf
```

**Uso:** TC-BE-01, TC-BE-09

---

### MT-BE-PDF-50 - PDF com 50 paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-50 |
| **Arquivo** | livro-parte-50.pdf |
| **Tamanho** | 8 MB |
| **Paginas** | 50 |

**Uso:** TC-BE-02

---

### MT-BE-PDF-600MB - PDF muito grande

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-600MB |
| **Arquivo** | livro-muito-grande.pdf |
| **Tamanho** | 600 MB (excede limite de 500 MB) |
| **Paginas** | 2500 |

**Uso:** TC-BE-03 (testar rejeicao)

---

### MT-BE-PDF-CORRUPT - PDF corrompido

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-CORRUPT |
| **Arquivo** | livro-corrompido.pdf |
| **Tamanho** | 5 MB |
| **Status** | Arquivo corrompido propositalmente |

**Geracao:**
```bash
# Corromper PDF
dd if=/dev/urandom of=livro-corrompido.pdf bs=1M count=5
```

**Uso:** TC-BE-04

---

### MT-BE-PDF-ROTATED - PDF com paginas rotacionadas

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-ROTATED |
| **Arquivo** | livro-rotacionado.pdf |
| **Paginas** | 20 |
| **Descricao** | Paginas com orientacoes variadas (0, 90, 180, 270 graus) |

**Uso:** TC-BE-10

---

### MT-BE-PDF-BLANK-PAGES - PDF com paginas brancas

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-BLANK-PAGES |
| **Arquivo** | livro-com-brancas.pdf |
| **Paginas** | 10 (2 brancas) |
| **Descricao** | Paginas 3 e 7 sao completamente brancas |

**Uso:** TC-BE-11

---

### MT-BE-PDF-PROTECTED - PDF protegido

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-PROTECTED |
| **Arquivo** | livro-protegido.pdf |
| **Senha** | senha123 |
| **Paginas** | 50 |

**Uso:** TC-BE-21

---

### MT-BE-PDF-2000 - PDF no limite

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-PDF-2000 |
| **Arquivo** | livro-limite.pdf |
| **Paginas** | 2000 (exatamente no limite) |
| **Tamanho** | 450 MB |

**Uso:** Testes de borda

---

## Jobs de Teste

### MT-BE-JOB-QUEUED - Job na fila

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-JOB-QUEUED |
| **UUID** | bulk-job-queued-001 |
| **Tenant** | Tenant A |
| **Status** | QUEUED |
| **PDF** | MT-BE-PDF-150 |
| **Livro** | MT-BE-LIVRO-01 |

```sql
INSERT INTO bulk_jobs (id, tenant_id, livro_id, status, total_pages, config)
VALUES ('bulk-job-queued-001',
        '550e8400-e29b-41d4-a716-446655440000',
        '550e8400-e29b-41d4-a716-446655440100',
        'QUEUED', 150,
        '{"pagina_inicial": 51, "modo": "SIMPLEX"}');
```

**Uso:** TC-BE-09

---

### MT-BE-JOB-PROCESSING - Job em processamento

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-JOB-PROCESSING |
| **UUID** | bulk-job-processing-002 |
| **Status** | PROCESSING |
| **Progresso** | 65% |
| **Paginas Processadas** | 65 de 100 |

```sql
INSERT INTO bulk_jobs (id, tenant_id, status, progress, pages_processed, total_pages)
VALUES ('bulk-job-processing-002',
        '550e8400-e29b-41d4-a716-446655440000',
        'PROCESSING', 65, 65, 100);
```

**Uso:** TC-BE-24, TC-BE-25

---

### MT-BE-JOB-REVIEWING - Job aguardando revisao

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-JOB-REVIEWING |
| **UUID** | bulk-job-reviewing-003 |
| **Status** | REVIEWING |
| **Paginas Extraidas** | 100 |

```sql
INSERT INTO bulk_jobs (id, tenant_id, status, total_pages)
VALUES ('bulk-job-reviewing-003',
        '550e8400-e29b-41d4-a716-446655440000',
        'REVIEWING', 100);

-- Criar paginas para revisao
INSERT INTO bulk_pages (id, job_id, ordem, thumbnail_url, status)
SELECT
  'page-' || LPAD(generate_series::text, 3, '0'),
  'bulk-job-reviewing-003',
  generate_series,
  '/storage/thumbnails/page-' || LPAD(generate_series::text, 3, '0') || '.jpg',
  'PENDING'
FROM generate_series(1, 100);
```

**Uso:** TC-BE-15, TC-BE-16, TC-BE-17, TC-BE-20, TC-BE-21

---

### MT-BE-JOB-TENANT-B - Job do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-JOB-TENANT-B |
| **UUID** | bulk-job-tenant-b-999 |
| **Tenant** | Tenant B |
| **Status** | REVIEWING |

```sql
INSERT INTO bulk_jobs (id, tenant_id, status)
VALUES ('bulk-job-tenant-b-999',
        '550e8400-e29b-41d4-a716-446655440001',
        'REVIEWING');
```

**Uso:** TC-BE-30 (testar bloqueio cross-tenant)

---

### MT-BE-JOB-COMPLETED - Job completo

| Campo | Valor |
|-------|-------|
| **ID** | MT-BE-JOB-COMPLETED |
| **UUID** | bulk-job-completed-004 |
| **Status** | COMPLETED |
| **Paginas Criadas** | 100 |

**Uso:** Consultas de historico

---

## Scripts de Setup

### Script Completo

```sql
-- ================================================
-- MASSA DE TESTE - RF015 Backend
-- ================================================

-- Limpar dados anteriores
DELETE FROM bulk_pages WHERE job_id LIKE 'bulk-job-%';
DELETE FROM bulk_jobs WHERE id LIKE 'bulk-job-%';

-- ================================================
-- JOBS DE TESTE
-- ================================================

-- Job QUEUED
INSERT INTO bulk_jobs (id, tenant_id, livro_id, user_id, status, total_pages, config, created_at)
VALUES ('bulk-job-queued-001',
        '550e8400-e29b-41d4-a716-446655440000',
        '550e8400-e29b-41d4-a716-446655440100',
        '550e8400-e29b-41d4-a716-446655440010',
        'QUEUED', 150,
        '{"pagina_inicial": 51, "modo": "SIMPLEX", "auto_rotate": false}',
        NOW());

-- Job PROCESSING
INSERT INTO bulk_jobs (id, tenant_id, user_id, status, progress, pages_processed, total_pages, created_at)
VALUES ('bulk-job-processing-002',
        '550e8400-e29b-41d4-a716-446655440000',
        '550e8400-e29b-41d4-a716-446655440010',
        'PROCESSING', 65, 65, 100, NOW());

-- Job REVIEWING (com paginas)
INSERT INTO bulk_jobs (id, tenant_id, livro_id, user_id, status, total_pages, created_at)
VALUES ('bulk-job-reviewing-003',
        '550e8400-e29b-41d4-a716-446655440000',
        '550e8400-e29b-41d4-a716-446655440100',
        '550e8400-e29b-41d4-a716-446655440010',
        'REVIEWING', 100, NOW());

-- Paginas do job REVIEWING
INSERT INTO bulk_pages (id, job_id, ordem, thumbnail_url, hash_sha256, width, height, file_size, status, created_at)
SELECT
  'page-' || LPAD(gs::text, 3, '0'),
  'bulk-job-reviewing-003',
  gs,
  '/storage/thumbnails/bulk-job-reviewing-003/page-' || LPAD(gs::text, 3, '0') || '.jpg',
  md5(random()::text),
  2480,
  3508,
  250000,
  'PENDING',
  NOW()
FROM generate_series(1, 100) gs;

-- Job do Tenant B
INSERT INTO bulk_jobs (id, tenant_id, user_id, status, total_pages, created_at)
VALUES ('bulk-job-tenant-b-999',
        '550e8400-e29b-41d4-a716-446655440001',
        '550e8400-e29b-41d4-a716-446655440011',
        'REVIEWING', 50, NOW());

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Script de Teardown

```sql
-- ================================================
-- TEARDOWN - RF015 Backend
-- ================================================

DELETE FROM bulk_pages WHERE job_id LIKE 'bulk-job-%';
DELETE FROM bulk_jobs WHERE id LIKE 'bulk-job-%';
DELETE FROM security_logs WHERE event_type = 'BULK_UPLOAD';
```

---

## Configuracao de Arquivos

### Diretorio de Testes

```
tests/
  fixtures/
    pdfs/
      livro-completo-150.pdf
      livro-parte-50.pdf
      livro-muito-grande.pdf
      livro-corrompido.pdf
      livro-rotacionado.pdf
      livro-com-brancas.pdf
      livro-protegido.pdf
      livro-limite.pdf
```

### Geracao Automatica de PDFs

```javascript
// tests/setup/generate-test-pdfs.js
const PDFDocument = require('pdfkit');
const fs = require('fs');

function generatePDF(pages, filename) {
  const doc = new PDFDocument({ size: 'A4' });
  doc.pipe(fs.createWriteStream(filename));

  for (let i = 1; i <= pages; i++) {
    if (i > 1) doc.addPage();
    doc.fontSize(48).text(`Página ${i}`, 100, 100);
  }

  doc.end();
}

// Gerar PDFs de teste
generatePDF(150, 'fixtures/pdfs/livro-completo-150.pdf');
generatePDF(50, 'fixtures/pdfs/livro-parte-50.pdf');
generatePDF(2000, 'fixtures/pdfs/livro-limite.pdf');
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-BE-USER-01 | TC-BE-01 a TC-BE-30 | Usuario principal de testes |
| MT-BE-USER-02 | TC-BE-30 | Usuario de outro tenant |
| MT-BE-LIVRO-01 | TC-BE-01, TC-BE-20 | Livro destino para upload |
| MT-BE-LIVRO-02 | TC-BE-05 | Livro de outro tenant (bloqueio) |
| MT-BE-PDF-150 | TC-BE-01, TC-BE-09 | Upload e split basico |
| MT-BE-PDF-600MB | TC-BE-03 | Testar rejeicao de arquivo grande |
| MT-BE-PDF-CORRUPT | TC-BE-04 | Testar validacao de PDF |
| MT-BE-JOB-QUEUED | TC-BE-09 | Split de paginas |
| MT-BE-JOB-PROCESSING | TC-BE-24, TC-BE-25 | Status e cancelamento |
| MT-BE-JOB-REVIEWING | TC-BE-15 a TC-BE-21 | Revisao e numeracao |
| MT-BE-JOB-TENANT-B | TC-BE-30 | Bloqueio cross-tenant |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
