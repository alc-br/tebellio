# Casos de Teste Backend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**CN Relacionado:** CN-RF015-Backend
**MT Relacionado:** MT-RF015-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Upload de PDF | 8 | TC-BE-01 a TC-BE-08 |
| Split de Paginas | 6 | TC-BE-09 a TC-BE-14 |
| Revisao e Edicao | 5 | TC-BE-15 a TC-BE-19 |
| Numeracao | 4 | TC-BE-20 a TC-BE-23 |
| Processamento Background | 6 | TC-BE-24 a TC-BE-29 |
| Seguranca Cross-Tenant | 5 | TC-BE-30 a TC-BE-34 |
| **TOTAL** | **34** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 34 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Upload de PDF (UC01)

### TC-BE-01 - Upload de PDF com livro completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-BE-USER-01, MT-BE-LIVRO-01, MT-BE-PDF-150 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado (MT-BE-USER-01)
- Livro destino aberto (MT-BE-LIVRO-01)
- PDF de teste com 150 paginas (MT-BE-PDF-150)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token de autenticacao | MT-BE-USER-01 | Token valido |
| 2 | Preparar payload multipart | PDF + metadata | Payload montado |
| 3 | POST /api/bulk-upload | Authorization: Bearer {token} | HTTP 202 Accepted |
| 4 | Verificar response body | - | job_id retornado |
| 5 | Consultar job criado | GET /api/bulk-upload/{job_id} | Status = QUEUED |
| 6 | Verificar banco de dados | Query job por ID | tenant_id correto |

#### Request

```http
POST /api/bulk-upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

--boundary
Content-Disposition: form-data; name="file"; filename="livro-completo.pdf"
Content-Type: application/pdf

[PDF binary data]
--boundary
Content-Disposition: form-data; name="livro_id"

550e8400-e29b-41d4-a716-446655440100
--boundary
Content-Disposition: form-data; name="pagina_inicial"

1
--boundary
Content-Disposition: form-data; name="modo"

SIMPLEX
--boundary--
```

#### Response Esperado

```http
HTTP/1.1 202 Accepted
Content-Type: application/json

{
  "job_id": "bulk-job-12345",
  "status": "QUEUED",
  "total_pages": 150,
  "livro_id": "550e8400-e29b-41d4-a716-446655440100",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 202 retornado
- [ ] job_id e UUID valido
- [ ] Job criado no banco com status QUEUED
- [ ] tenant_id injetado automaticamente
- [ ] Arquivo salvo em storage temporario
- [ ] Tempo de resposta < 3 segundos

---

### TC-BE-02 - Upload com configuracoes customizadas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-BE-USER-01, MT-BE-PDF-50 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/bulk-upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

--boundary
Content-Disposition: form-data; name="file"; filename="livro-parte.pdf"
...
--boundary
Content-Disposition: form-data; name="config"
Content-Type: application/json

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440100",
  "pagina_inicial": 51,
  "modo": "DUPLEX",
  "auto_rotate": true,
  "remover_brancas": true,
  "qualidade_ocr": "ALTA"
}
--boundary--
```

#### Criterios de Aprovacao
- [ ] Configuracoes salvas no job
- [ ] Flags aplicadas no processamento
- [ ] Metadata de config acessivel

---

### TC-BE-03 - Rejeitar PDF muito grande

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-BE-PDF-600MB |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 413 Payload Too Large

{
  "error": "payload_too_large",
  "message": "Arquivo excede tamanho maximo de 500 MB",
  "max_size": 524288000,
  "file_size": 629145600,
  "suggestion": "Divida o arquivo em partes menores"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 413 retornado
- [ ] Arquivo nao salvo em storage
- [ ] Nenhum job criado
- [ ] Mensagem clara com orientacao

---

### TC-BE-04 - Rejeitar PDF corrompido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-BE-PDF-CORRUPT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_pdf",
  "message": "PDF corrompido ou invalido",
  "details": "Unable to read PDF structure"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao ocorre antes de salvar arquivo
- [ ] Mensagem descritiva do erro

---

### TC-BE-05 - Bloquear acesso a livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-BE-USER-01, MT-BE-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/bulk-upload
Authorization: Bearer {token-tenant-a}

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440999", // Tenant B
  ...
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Livro nao encontrado"
}
```

#### Verificacao de Log

```sql
SELECT * FROM security_logs
WHERE event_type = 'CROSS_TENANT_ACCESS'
AND user_id = '550e8400-e29b-41d4-a716-446655440010'
ORDER BY created_at DESC LIMIT 1;
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum job criado
- [ ] Log de seguranca CRITICO registrado
- [ ] Nenhum dado do Tenant B exposto

---

## Testes de Split de Paginas (UC02)

### TC-BE-09 - Split automatico de PDF

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-BE-JOB-QUEUED |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Job criado com status QUEUED
- Worker de split rodando

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Trigger worker manualmente | Job ID | Worker inicia processamento |
| 2 | Aguardar split completo | - | Status = SPLITTING |
| 3 | Verificar progresso | GET /api/bulk-upload/{job_id} | progresso = 0-100% |
| 4 | Aguardar conclusao | - | Status = REVIEWING |
| 5 | Verificar paginas criadas | Query DB | 100 paginas extraidas |
| 6 | Verificar thumbnails | - | Todos thumbnails gerados |

#### Query de Verificacao

```sql
SELECT COUNT(*) as total_pages,
       COUNT(thumbnail_url) as total_thumbnails,
       COUNT(hash_sha256) as total_hashes
FROM bulk_pages
WHERE job_id = '${JOB_ID}';
```

#### Criterios de Aprovacao
- [ ] 100 paginas extraidas
- [ ] Todos thumbnails gerados
- [ ] Todos hashes calculados
- [ ] Status atualizado para REVIEWING
- [ ] Tempo de processamento < 2 minutos

---

### TC-BE-10 - Split com auto-rotacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-BE-PDF-ROTATED |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Paginas corrigidas automaticamente
- [ ] Metadata de rotacao salva
- [ ] Qualidade preservada

---

### TC-BE-11 - Split com remocao de paginas brancas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-BE-PDF-BLANK-PAGES |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Apenas 8 paginas extraidas (10 - 2 brancas)
- [ ] Log de paginas removidas
- [ ] Flag blank_page_removed=true

---

## Testes de Revisao e Edicao (UC03)

### TC-BE-15 - Listar paginas para revisao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-BE-JOB-REVIEWING |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/bulk-upload/bulk-job-12345/pages?page=1&pageSize=20
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {
      "id": "page-001",
      "ordem": 1,
      "thumbnail_url": "/storage/thumbnails/page-001.jpg",
      "status": "PENDING",
      "width": 2480,
      "height": 3508
    },
    ...20 items
  ],
  "totalCount": 100,
  "page": 1,
  "pageSize": 20,
  "totalPages": 5
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas 20 paginas retornadas
- [ ] Paginacao funcionando
- [ ] Thumbnails como URLs (nao base64)

---

### TC-BE-16 - Reordenar paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-BE-JOB-REVIEWING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/bulk-upload/bulk-job-12345/reorder
Authorization: Bearer {token}

{
  "page_ids": [
    "page-003",
    "page-001",
    "page-002",
    "page-004",
    ...
  ]
}
```

#### Criterios de Aprovacao
- [ ] Ordem atualizada corretamente
- [ ] Campo 'ordem' recalculado
- [ ] Transacao atomica

---

### TC-BE-17 - Excluir paginas indesejaveis

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-BE-JOB-REVIEWING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
DELETE /api/bulk-upload/bulk-job-12345/pages
Authorization: Bearer {token}

{
  "page_ids": ["page-005", "page-010", "page-015"]
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "deleted": 3,
  "remaining": 97,
  "message": "3 paginas excluidas com sucesso"
}
```

#### Criterios de Aprovacao
- [ ] Paginas marcadas como DELETED
- [ ] Ordem recalculada
- [ ] Total de paginas atualizado

---

## Testes de Numeracao (UC04)

### TC-BE-20 - Numeracao sequencial simples (Simplex)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-BE-JOB-REVIEWING |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/bulk-upload/bulk-job-12345/confirm
Authorization: Bearer {token}

{
  "pagina_inicial": 51,
  "modo": "SIMPLEX"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "status": "COMPLETED",
  "pages_created": 100,
  "first_page": 51,
  "last_page": 150,
  "livro_id": "550e8400-e29b-41d4-a716-446655440100"
}
```

#### Query de Verificacao

```sql
SELECT numero_pagina, folha, lado
FROM paginas
WHERE livro_id = '550e8400-e29b-41d4-a716-446655440100'
AND numero_pagina BETWEEN 51 AND 150
ORDER BY numero_pagina;
```

#### Criterios de Aprovacao
- [ ] 100 paginas criadas
- [ ] Numeracao: 51, 52, 53... 150
- [ ] Todas vinculadas ao livro
- [ ] tenant_id aplicado

---

### TC-BE-21 - Numeracao duplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-BE-JOB-REVIEWING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/bulk-upload/bulk-job-12345/confirm

{
  "pagina_inicial": 51,
  "modo": "DUPLEX"
}
```

#### Criterios de Aprovacao
- [ ] Pagina 1 → Numero 51 (Folha 26 Frente)
- [ ] Pagina 2 → Numero 52 (Folha 26 Verso)
- [ ] Metadados de folha/lado corretos

---

## Testes de Processamento Background (UC05)

### TC-BE-24 - Consultar status do job

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-BE-JOB-PROCESSING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/bulk-upload/bulk-job-12345/status
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "job_id": "bulk-job-12345",
  "status": "PROCESSING",
  "progress": 65,
  "pages_processed": 65,
  "total_pages": 100,
  "estimated_time_remaining": 35,
  "created_at": "2025-12-01T10:00:00Z",
  "updated_at": "2025-12-01T10:02:00Z"
}
```

#### Criterios de Aprovacao
- [ ] Status atualizado em tempo real
- [ ] Progresso entre 0-100
- [ ] Tempo estimado calculado

---

### TC-BE-25 - Cancelar job em processamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-BE-JOB-PROCESSING |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/bulk-upload/bulk-job-12345/cancel
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] Status = CANCELLED
- [ ] Worker interrompido
- [ ] Recursos temporarios limpos

---

## Testes de Seguranca Cross-Tenant (UC03)

### TC-BE-30 - Bloquear acesso a job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-37 |
| **Massa** | MT-BE-USER-01, MT-BE-JOB-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/bulk-upload/bulk-job-tenant-b/status
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Job nao encontrado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca registrado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-BE-USER-01, MT-BE-PDF-150 | RN-015.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-BE-PDF-50 | RN-015.1 | UC01 |
| TC-BE-03 | CN-BE-17 | MT-BE-PDF-600MB | RN-015.1 | UC01 |
| TC-BE-04 | CN-BE-18 | MT-BE-PDF-CORRUPT | RN-015.1 | UC01 |
| TC-BE-05 | CN-BE-20 | MT-BE-LIVRO-TENANT-B | RN-015.1 | UC01 |
| TC-BE-09 | CN-BE-04 | MT-BE-JOB-QUEUED | RN-015.2 | UC02 |
| TC-BE-15 | CN-BE-07 | MT-BE-JOB-REVIEWING | RN-015.3 | UC03 |
| TC-BE-20 | CN-BE-11 | MT-BE-JOB-REVIEWING | RN-015.4 | UC04 |
| TC-BE-24 | CN-BE-14 | MT-BE-JOB-PROCESSING | RN-015.5 | UC05 |
| TC-BE-30 | CN-BE-37 | MT-BE-JOB-TENANT-B | RN-015.1 | UC05 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |
| TC-BE-04 | - | - | - |
| TC-BE-05 | - | - | - |
| TC-BE-09 | - | - | - |
| TC-BE-15 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-24 | - | - | - |
| TC-BE-30 | - | - | - |

**Resumo:**
- Total: 34
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
