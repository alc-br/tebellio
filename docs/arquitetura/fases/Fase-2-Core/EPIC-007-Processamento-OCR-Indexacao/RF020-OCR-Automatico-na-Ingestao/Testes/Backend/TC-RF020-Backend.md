# Casos de Teste Backend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**CN Relacionado:** CN-RF020-Backend
**MT Relacionado:** MT-RF020-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Processamento OCR | 12 | TC-BE-01 a TC-BE-12 |
| Configuracao | 5 | TC-BE-13 a TC-BE-17 |
| Fila e Monitoramento | 8 | TC-BE-18 a TC-BE-25 |
| Seguranca Cross-Tenant | 10 | TC-BE-26 a TC-BE-35 |
| Tratamento de Erros | 5 | TC-BE-36 a TC-BE-40 |
| **TOTAL** | **40** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 40 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Processamento OCR (UC01)

### TC-BE-01 - Processar imagem PNG com Tesseract

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-DOC-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Tesseract instalado e configurado
- Documento MT-DOC-01 disponivel
- Usuario com token valido

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Upload documento | MT-DOC-01 (PNG) | Documento salvo |
| 2 | POST /api/ocr/process | documento_id, motor="tesseract" | HTTP 202 Accepted |
| 3 | Verificar response | - | job_id retornado |
| 4 | GET /api/ocr/jobs/{job_id} | - | Status: QUEUED ou PROCESSING |
| 5 | Aguardar conclusao | - | Status: COMPLETED |
| 6 | Verificar resultado | - | Texto extraido corretamente |

#### Request

```http
POST /api/ocr/process
Authorization: Bearer {token}
Content-Type: application/json

{
  "documento_id": "550e8400-e29b-41d4-a716-446655440200",
  "motor": "tesseract",
  "idioma": "pt-BR",
  "pre_processamento": {
    "deskew": true,
    "binarizacao": true
  }
}
```

#### Response Esperado

```http
HTTP/1.1 202 Accepted
Content-Type: application/json

{
  "job_id": "550e8400-e29b-41d4-a716-446655440300",
  "status": "QUEUED",
  "documento_id": "550e8400-e29b-41d4-a716-446655440200",
  "motor": "tesseract",
  "created_at": "2025-12-01T10:00:00Z",
  "estimated_time": 5
}
```

#### Criterios de Aprovacao
- [ ] HTTP 202 retornado
- [ ] job_id valido gerado
- [ ] Job enfileirado com status QUEUED
- [ ] tenant_id aplicado ao job
- [ ] Motor Tesseract selecionado
- [ ] Texto extraido com confidence > 80%
- [ ] Tempo de processamento < 10s

---

### TC-BE-02 - Processar PDF com AWS Textract

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-DOC-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- AWS Textract configurado
- Credenciais AWS validas
- Documento PDF scaneado

#### Request

```http
POST /api/ocr/process
Authorization: Bearer {token}
Content-Type: application/json

{
  "documento_id": "550e8400-e29b-41d4-a716-446655440201",
  "motor": "aws_textract",
  "idioma": "pt-BR"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 202 retornado
- [ ] Chamada para AWS Textract bem-sucedida
- [ ] Texto extraido com alta confianca (> 90%)
- [ ] Custo de API registrado

---

### TC-BE-03 - Pre-processamento completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-DOC-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Imagem inclinada e com ruido

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Carregar imagem | MT-DOC-03 | Imagem carregada |
| 2 | Aplicar deskew | - | Inclinacao corrigida |
| 3 | Aplicar binarizacao | - | Imagem P&B |
| 4 | Remover ruido | - | Ruido removido |
| 5 | Normalizar DPI | - | DPI = 300 |
| 6 | Executar OCR | - | Texto extraido |

#### Criterios de Aprovacao
- [ ] Deskew aplicado (angulo corrigido)
- [ ] Binarizacao aplicada
- [ ] Ruido removido
- [ ] DPI normalizado para 300
- [ ] Texto extraido com qualidade melhorada

---

### TC-BE-04 - OCR multipaginas em paralelo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-DOC-04 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- PDF com 10 paginas
- Workers disponiveis

#### Criterios de Aprovacao
- [ ] Todas as 10 paginas processadas
- [ ] Processamento em paralelo confirmado
- [ ] Ordem das paginas preservada
- [ ] Tempo total < soma individual

---

### TC-BE-05 - Atualizar indice de busca

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-DOC-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Processar OCR | MT-DOC-01 | Texto extraido |
| 2 | Atualizar indice | - | Indice atualizado |
| 3 | Buscar por "Joao Silva" | - | Documento encontrado |
| 4 | Verificar tenant_id | - | Isolamento mantido |

#### Criterios de Aprovacao
- [ ] Indice fulltext atualizado
- [ ] Busca retorna documento
- [ ] tenant_id aplicado ao indice
- [ ] Busca cross-tenant bloqueada

---

## Testes de Configuracao (UC02)

### TC-BE-13 - Configurar motor OCR padrao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-CONFIG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/ocr/config
Authorization: Bearer {token-admin}
Content-Type: application/json

{
  "motor_padrao": "aws_textract",
  "idiomas": ["pt-BR", "en"],
  "qualidade_minima": 200,
  "timeout": 30,
  "retentativas": 3,
  "workers_paralelos": 8
}
```

#### Criterios de Aprovacao
- [ ] Configuracao salva
- [ ] tenant_id aplicado
- [ ] Proximos jobs usam nova config
- [ ] Validacao de credenciais executada

---

## Testes de Fila e Monitoramento (UC03)

### TC-BE-18 - Consultar status de job

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-JOB-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/ocr/jobs/550e8400-e29b-41d4-a716-446655440300
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "job_id": "550e8400-e29b-41d4-a716-446655440300",
  "status": "PROCESSING",
  "progresso": 45,
  "paginas_processadas": 5,
  "paginas_total": 10,
  "tempo_decorrido": 15,
  "eta": 18
}
```

---

### TC-BE-19 - Monitorar metricas de OCR

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-10 |
| **Massa** | N/A |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/ocr/metrics
Authorization: Bearer {token-admin}
```

#### Response Esperado

```json
{
  "queue_size": 23,
  "processing_jobs": 4,
  "completed_today": 1234,
  "failed_today": 12,
  "avg_processing_time": 2.3,
  "success_rate": 99.1,
  "pages_per_hour": 450
}
```

---

## Testes de Seguranca Cross-Tenant (UC03)

### TC-BE-26 - Bloquear acesso a job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-USER-01, MT-JOB-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario Tenant A
- Job do Tenant B

#### Request

```http
GET /api/ocr/jobs/550e8400-e29b-41d4-a716-446655440399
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

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_OCR",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "job_id_alvo": "uuid-job-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log CRITICO registrado
- [ ] tenant_id validado

---

## Testes de Tratamento de Erros (UC04)

### TC-BE-36 - Arquivo corrompido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-36 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-DOC-CORRUPTED |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/ocr/process
Authorization: Bearer {token}
Content-Type: application/json

{
  "documento_id": "550e8400-e29b-41d4-a716-446655440299"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "corrupted_file",
  "message": "Arquivo corrompido ou ilegivel"
}
```

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-DOC-01 | RN-020.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-DOC-02 | RN-020.1 | UC01 |
| TC-BE-03 | CN-BE-03 | MT-DOC-03 | RN-020.1 | UC01 |
| TC-BE-04 | CN-BE-04 | MT-DOC-04 | RN-020.1 | UC01 |
| TC-BE-05 | CN-BE-06 | MT-DOC-01 | RN-020.1 | UC01 |
| TC-BE-13 | CN-BE-11 | MT-CONFIG-01 | RN-020.2 | UC02 |
| TC-BE-18 | CN-BE-08 | MT-JOB-01 | RN-020.3 | UC03 |
| TC-BE-19 | CN-BE-10 | N/A | RN-020.3 | UC03 |
| TC-BE-26 | CN-BE-36 | MT-USER-01, MT-JOB-02 | RN-020.1 | UC03 |
| TC-BE-36 | CN-BE-16 | MT-DOC-CORRUPTED | RN-020.4 | UC04 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |

**Resumo:**
- Total: 40
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
