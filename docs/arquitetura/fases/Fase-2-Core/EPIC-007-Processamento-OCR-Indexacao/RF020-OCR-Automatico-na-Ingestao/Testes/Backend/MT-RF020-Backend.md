# Massa de Teste Backend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**TC Relacionado:** TC-RF020-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Documentos | 10 | MT-DOC-01 a MT-DOC-10 |
| Jobs OCR | 5 | MT-JOB-01 a MT-JOB-05 |
| Configuracoes | 3 | MT-CONFIG-01 a MT-CONFIG-03 |
| Usuarios | 2 | MT-USER-01, MT-USER-02 |
| Tenants | 2 | MT-TENANT-01, MT-TENANT-02 |

---

## Documentos

### MT-DOC-01 - Imagem PNG Simples

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | PNG |
| **Tamanho** | 1.2 MB |
| **Resolucao** | 2480x3508 (A4, 300 DPI) |
| **Texto Esperado** | "Certidao de Nascimento\nJoao Silva\nData: 01/01/2000" |
| **Confidence Esperada** | > 85% |

```sql
INSERT INTO documentos (id, tenant_id, nome, tipo, tamanho, path, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  'certidao_nascimento.png',
  'PNG',
  1258291,
  '/storage/tenant-a/550e8400-e29b-41d4-a716-446655440200.png',
  '2025-12-01 10:00:00'
);
```

**Arquivo:** certidao_nascimento.png
- Qualidade: Alta
- Inclinacao: 0 graus
- Ruido: Minimo
- Ideal para teste de caminho feliz

---

### MT-DOC-02 - PDF Scaneado

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | PDF |
| **Paginas** | 1 |
| **Tamanho** | 2.5 MB |
| **Texto Esperado** | "Escritura Publica de Compra e Venda" |
| **Motor Recomendado** | AWS Textract |

---

### MT-DOC-03 - Imagem Inclinada

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440202 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | JPG |
| **Inclinacao** | 5 graus |
| **Ruido** | Alto |
| **Pre-processamento** | Necessario (deskew, binarizacao) |

---

### MT-DOC-04 - PDF Multipaginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440203 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | PDF |
| **Paginas** | 10 |
| **Tamanho** | 15 MB |
| **Uso** | Teste de processamento paralelo |

---

### MT-DOC-05 - PDF Pesquisavel

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440204 |
| **Tenant** | MT-TENANT-01 |
| **Tipo** | PDF |
| **Camada de Texto** | Sim |
| **Texto Esperado** | Extracao direta (sem OCR) |

---

### MT-DOC-06 - Imagem Baixa Qualidade

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-06 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440205 |
| **Tenant** | MT-TENANT-01 |
| **DPI** | 100 |
| **Qualidade** | Muito baixa |
| **Confidence Esperada** | < 50% |
| **Flag** | Revisao manual |

---

### MT-DOC-07 - Documento do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-07 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440206 |
| **Tenant** | MT-TENANT-02 |
| **Tipo** | PNG |
| **Uso** | Teste de isolamento cross-tenant |

---

### MT-DOC-CORRUPTED - Arquivo Corrompido

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-CORRUPTED |
| **UUID** | 550e8400-e29b-41d4-a716-446655440299 |
| **Tenant** | MT-TENANT-01 |
| **Status** | Corrompido |
| **Uso** | Teste de tratamento de erro |

---

## Jobs OCR

### MT-JOB-01 - Job Concluido

| Campo | Valor |
|-------|-------|
| **ID** | MT-JOB-01 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440300 |
| **Tenant** | MT-TENANT-01 |
| **Documento** | MT-DOC-01 |
| **Motor** | tesseract |
| **Status** | COMPLETED |
| **Confidence** | 87.5 |
| **Tempo** | 4.2s |

```sql
INSERT INTO ocr_jobs (id, tenant_id, documento_id, motor, status, confidence, tempo_processamento, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440300',
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440200',
  'tesseract',
  'COMPLETED',
  87.5,
  4.2,
  '2025-12-01 10:00:00'
);
```

---

### MT-JOB-02 - Job do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-JOB-02 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440399 |
| **Tenant** | MT-TENANT-02 |
| **Status** | COMPLETED |
| **Uso** | Teste cross-tenant |

---

### MT-JOB-03 - Job em Processamento

| Campo | Valor |
|-------|-------|
| **ID** | MT-JOB-03 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440301 |
| **Status** | PROCESSING |
| **Progresso** | 45% |

---

### MT-JOB-04 - Job Falhado

| Campo | Valor |
|-------|-------|
| **ID** | MT-JOB-04 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440302 |
| **Status** | FAILED |
| **Error Type** | TIMEOUT |

---

### MT-JOB-05 - Job Enfileirado

| Campo | Valor |
|-------|-------|
| **ID** | MT-JOB-05 |
| **UUID** | 550e8400-e29b-41d4-a716-446655440303 |
| **Status** | QUEUED |
| **Prioridade** | ALTA |

---

## Configuracoes

### MT-CONFIG-01 - Configuracao Tesseract

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-01 |
| **Tenant** | MT-TENANT-01 |
| **Motor Padrao** | tesseract |
| **Idiomas** | ["pt-BR"] |
| **Timeout** | 30s |
| **Retentativas** | 3 |

```sql
INSERT INTO ocr_config (tenant_id, motor_padrao, idiomas, timeout, retentativas)
VALUES (
  '550e8400-e29b-41d4-a716-446655440000',
  'tesseract',
  '["pt-BR"]',
  30,
  3
);
```

---

### MT-CONFIG-02 - Configuracao AWS Textract

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-02 |
| **Tenant** | MT-TENANT-01 |
| **Motor Padrao** | aws_textract |
| **AWS Region** | us-east-1 |
| **AWS Key** | AKIA... (mock) |

---

### MT-CONFIG-03 - Configuracao Invalida

| Campo | Valor |
|-------|-------|
| **ID** | MT-CONFIG-03 |
| **AWS Key** | INVALID_KEY |
| **Uso** | Teste de validacao |

---

## Usuarios

### MT-USER-01 - Usuario Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-01 |
| **Tenant** | MT-TENANT-01 |
| **Email** | admin@cartorio-a.com.br |
| **Roles** | ["Admin"] |

---

### MT-USER-02 - Usuario Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-02 |
| **Tenant** | MT-TENANT-02 |
| **Email** | admin@cartorio-b.com.br |
| **Roles** | ["Admin"] |

---

## Tenants

### MT-TENANT-01 - Cartorio A

| Campo | Valor |
|-------|-------|
| **UUID** | 550e8400-e29b-41d4-a716-446655440000 |
| **Nome** | Cartorio do 1o Oficio |
| **Status** | ATIVO |

---

### MT-TENANT-02 - Cartorio B

| Campo | Valor |
|-------|-------|
| **UUID** | 550e8400-e29b-41d4-a716-446655440001 |
| **Nome** | Cartorio do 2o Oficio |
| **Status** | ATIVO |

---

## Scripts de Setup

### Script Completo

```sql
-- Limpar dados
DELETE FROM ocr_results WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM ocr_jobs WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');
DELETE FROM documentos WHERE tenant_id IN ('550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440001');

-- Inserir documentos
INSERT INTO documentos (id, tenant_id, nome, tipo, tamanho, path, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440200', '550e8400-e29b-41d4-a716-446655440000', 'certidao_nascimento.png', 'PNG', 1258291, '/storage/tenant-a/cert.png', NOW()),
('550e8400-e29b-41d4-a716-446655440201', '550e8400-e29b-41d4-a716-446655440000', 'escritura.pdf', 'PDF', 2621440, '/storage/tenant-a/escr.pdf', NOW()),
('550e8400-e29b-41d4-a716-446655440206', '550e8400-e29b-41d4-a716-446655440001', 'doc_tenant_b.png', 'PNG', 1000000, '/storage/tenant-b/doc.png', NOW());

-- Inserir jobs
INSERT INTO ocr_jobs (id, tenant_id, documento_id, motor, status, confidence, created_at) VALUES
('550e8400-e29b-41d4-a716-446655440300', '550e8400-e29b-41d4-a716-446655440000', '550e8400-e29b-41d4-a716-446655440200', 'tesseract', 'COMPLETED', 87.5, NOW()),
('550e8400-e29b-41d4-a716-446655440399', '550e8400-e29b-41d4-a716-446655440001', '550e8400-e29b-41d4-a716-446655440206', 'tesseract', 'COMPLETED', 90.0, NOW());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-DOC-01 | TC-BE-01, TC-BE-05 | Documento padrao PNG |
| MT-DOC-02 | TC-BE-02 | PDF para AWS Textract |
| MT-DOC-03 | TC-BE-03 | Pre-processamento |
| MT-DOC-04 | TC-BE-04 | Multipaginas |
| MT-JOB-01 | TC-BE-18 | Consulta de status |
| MT-JOB-02 | TC-BE-26 | Cross-tenant |
| MT-CONFIG-01 | TC-BE-13 | Configuracao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
