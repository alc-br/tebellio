# Casos de Uso - RF092

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF092 - Endpoint UploadPage
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Upload de Pagina via API | Sistema externo envia imagem de pagina |
| UC02 | Validar Arquivo de Pagina | API valida imagem enviada |
| UC03 | Processar Pagina Uploadada | Sistema processa e armazena pagina |
| UC04 | Upload em Lote | Sistema externo envia multiplas paginas |

---

## UC01 - Upload de Pagina via API

### Descricao
Sistema externo (ERP) envia imagem de pagina para um livro existente.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo pages:write
- Livro existente e aberto
- Folha disponivel no livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia POST /api/v1/books/{id}/pages | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo pages:write |
| 4 | - | Valida existencia do livro |
| 5 | - | Valida arquivo de imagem |
| 6 | - | Processa imagem |
| 7 | - | Armazena pagina |
| 8 | - | Atualiza contadores do livro |
| 9 | - | Retorna HTTP 201 Created |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ POST /api/v1/books/{book_id}/pages                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Content-Type: multipart/form-data                                       │
│ X-Request-ID: uuid (opcional)                                          │
│ X-Idempotency-Key: uuid (recomendado para retries)                     │
│                                                                         │
│ Request Body (multipart/form-data):                                     │
│ ─────────────────────────────────────────────────────────────────────── │
│ file: (binary) - Arquivo de imagem                                     │
│ metadata: {                                                             │
│   "numero_folha": 123,                                                  │
│   "lado": "FRENTE",                                                     │
│   "documento_id": "uuid" (opcional),                                   │
│   "numero_ato": 12345 (opcional),                                      │
│   "tipo_documento": "ESCRITURA" (opcional),                            │
│   "observacoes": "string" (opcional)                                   │
│ }                                                                       │
│                                                                         │
│ Response (201 Created):                                                 │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "id": "660f9500-f30c-52e5-b827-557766551111",                        │
│   "book_id": "550e8400-e29b-41d4-a716-446655440000",                   │
│   "numero_folha": 123,                                                  │
│   "lado": "FRENTE",                                                     │
│   "numero_pagina": 245,                                                 │
│   "arquivo": {                                                          │
│     "nome_original": "escritura_123_frente.tiff",                      │
│     "tamanho": 2456789,                                                 │
│     "formato": "TIFF",                                                  │
│     "hash_sha256": "a1b2c3d4e5f6..."                                   │
│   },                                                                    │
│   "processamento": {                                                    │
│     "status": "CONCLUIDO",                                             │
│     "dpi": 300,                                                         │
│     "dimensoes": {"largura": 2480, "altura": 3508}                     │
│   },                                                                    │
│   "created_at": "2025-11-30T10:45:00Z",                                │
│   "links": {                                                            │
│     "self": "/api/v1/pages/660f9500...",                               │
│     "download": "/api/v1/pages/660f9500.../download",                  │
│     "thumbnail": "/api/v1/pages/660f9500.../thumbnail"                 │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxo de Upload

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Fluxo de Upload de Pagina                                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Sistema Externo]                           [API GED]                  │
│        │                                         │                      │
│        │─── POST /books/{id}/pages ─────────────>│                      │
│        │    Content-Type: multipart/form-data    │                      │
│        │    file: (imagem TIFF/PDF)              │                      │
│        │    metadata: {...}                      │                      │
│        │                                         │                      │
│        │                                         │ 1. Valida token      │
│        │                                         │ 2. Valida livro      │
│        │                                         │ 3. Valida arquivo    │
│        │                                         │ 4. Calcula hash      │
│        │                                         │ 5. Armazena (S3)     │
│        │                                         │ 6. Processa OCR      │
│        │                                         │ 7. Gera thumbnail    │
│        │                                         │ 8. Atualiza DB       │
│        │                                         │                      │
│        │<── 201 Created ─────────────────────────│                      │
│        │    { page data }                        │                      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Formatos Aceitos

| Formato | MIME Type | Max Size | Obs |
|---------|-----------|----------|-----|
| TIFF | image/tiff | 50 MB | Preferido |
| PDF | application/pdf | 50 MB | Pagina unica |
| JPEG | image/jpeg | 20 MB | Qualidade alta |
| PNG | image/png | 30 MB | Sem compressao |

### Fluxos Alternativos

**FA01 - Upload Assincrono (arquivos grandes)**
- **Condicao:** Arquivo > 10 MB
- **Acao:** Sistema retorna 202 Accepted com URL de status

### Excecoes

**EX01 - Livro Nao Encontrado**
- **Condicao:** book_id invalido
- **Acao:** HTTP 404 Not Found

**EX02 - Livro Encerrado**
- **Condicao:** Livro ja foi encerrado
- **Acao:** HTTP 422 Unprocessable Entity

**EX03 - Folha Ocupada**
- **Condicao:** Folha/lado ja possui pagina
- **Acao:** HTTP 409 Conflict

**EX04 - Arquivo Invalido**
- **Condicao:** Formato nao suportado ou corrompido
- **Acao:** HTTP 400 Bad Request

### Pos-condicoes
- Pagina armazenada
- Hash calculado
- Livro atualizado

### Regras de Negocio Aplicaveis
- RN-092.1: Formatos aceitos para upload

---

## UC02 - Validar Arquivo de Pagina

### Descricao
API valida o arquivo de imagem antes do processamento.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Arquivo recebido no request

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Verifica tamanho do arquivo |
| 2 | - | Verifica formato (magic bytes) |
| 3 | - | Valida integridade |
| 4 | - | Verifica dimensoes minimas |
| 5 | - | Verifica DPI minimo |
| 6 | - | Retorna resultado |

### Validacoes de Arquivo

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Validacoes de Arquivo                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Tamanho:                                                                │
│ ├── Minimo: 10 KB                                                       │
│ ├── Maximo: 50 MB                                                       │
│ └── Erro: "Arquivo deve ter entre 10KB e 50MB"                         │
│                                                                         │
│ Formato:                                                                │
│ ├── Verificacao: Magic bytes (nao apenas extensao)                     │
│ ├── TIFF: 49 49 2A 00 ou 4D 4D 00 2A                                   │
│ ├── PDF: 25 50 44 46                                                    │
│ ├── JPEG: FF D8 FF                                                      │
│ ├── PNG: 89 50 4E 47                                                    │
│ └── Erro: "Formato de arquivo nao suportado"                           │
│                                                                         │
│ Dimensoes (pixels):                                                     │
│ ├── Minimo: 1000 x 1000                                                │
│ ├── Maximo: 10000 x 10000                                              │
│ └── Erro: "Dimensoes fora do intervalo permitido"                      │
│                                                                         │
│ DPI (para TIFF):                                                        │
│ ├── Minimo recomendado: 200 DPI                                        │
│ ├── Aviso se < 200 DPI                                                 │
│ └── Ideal: 300 DPI                                                     │
│                                                                         │
│ Integridade:                                                            │
│ ├── Arquivo nao corrompido                                             │
│ ├── Pode ser decodificado                                              │
│ └── Erro: "Arquivo corrompido ou ilegivel"                             │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Resposta de Erro

```json
{
  "error": {
    "code": "INVALID_FILE",
    "message": "Arquivo invalido",
    "details": [
      {
        "code": "FILE_TOO_LARGE",
        "message": "Arquivo excede o tamanho maximo de 50MB",
        "actual_size": 75000000,
        "max_size": 52428800
      }
    ]
  }
}
```

### Pos-condicoes
- Arquivo validado ou rejeitado

### Regras de Negocio Aplicaveis
- RN-092.2: Validacao de integridade de arquivo

---

## UC03 - Processar Pagina Uploadada

### Descricao
Sistema processa imagem apos validacao: armazenamento, OCR, thumbnail.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Arquivo validado
- Livro disponivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Calcula hash SHA-256 do arquivo |
| 2 | - | Armazena em storage (S3/Azure) |
| 3 | - | Gera thumbnail (preview) |
| 4 | - | Executa OCR (background) |
| 5 | - | Registra metadados no banco |
| 6 | - | Atualiza contadores do livro |
| 7 | - | Dispara webhook (se configurado) |

### Pipeline de Processamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Pipeline de Processamento de Pagina                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Arquivo Validado]                                                     │
│        │                                                                │
│        ▼                                                                │
│  ┌─────────────────┐                                                   │
│  │ 1. Hash SHA-256 │──────────────────────────────────────────────┐   │
│  └────────┬────────┘                                              │   │
│           │                                                        │   │
│           ▼                                                        │   │
│  ┌─────────────────┐                                              │   │
│  │ 2. Storage S3   │ ←── Armazena original                       │   │
│  │    (WORM)       │     + criptografia AES-256                   │   │
│  └────────┬────────┘                                              │   │
│           │                                                        │   │
│           ├─────────────────────────────────┐                     │   │
│           │                                 │                      │   │
│           ▼                                 ▼                      │   │
│  ┌─────────────────┐              ┌─────────────────┐             │   │
│  │ 3. Thumbnail    │              │ 4. OCR          │             │   │
│  │    (256px)      │              │    (Async)      │             │   │
│  └────────┬────────┘              └────────┬────────┘             │   │
│           │                                 │                      │   │
│           └─────────────┬───────────────────┘                     │   │
│                         │                                          │   │
│                         ▼                                          │   │
│               ┌─────────────────┐                                 │   │
│               │ 5. Registrar DB │ ←── Hash: ─────────────────────┘   │
│               │    Metadados    │                                     │
│               └────────┬────────┘                                     │
│                        │                                               │
│                        ▼                                               │
│               ┌─────────────────┐                                     │
│               │ 6. Webhook      │                                     │
│               │    (Opcional)   │                                     │
│               └─────────────────┘                                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Metadados Armazenados

```json
{
  "page_id": "uuid",
  "book_id": "uuid",
  "numero_folha": 123,
  "lado": "FRENTE",
  "arquivo": {
    "storage_path": "s3://ged-docs/tenant-001/2025/11/uuid.tiff",
    "nome_original": "escritura_123.tiff",
    "tamanho": 2456789,
    "formato": "TIFF",
    "hash_sha256": "a1b2c3d4...",
    "dpi": 300,
    "dimensoes": {"largura": 2480, "altura": 3508}
  },
  "thumbnail_path": "s3://ged-thumbs/uuid.jpg",
  "ocr": {
    "status": "PENDENTE",
    "texto": null
  },
  "created_at": "2025-11-30T10:45:00Z",
  "created_by": "api_client:erp-abc"
}
```

### Pos-condicoes
- Arquivo armazenado com redundancia
- Hash registrado
- Thumbnail gerado
- OCR enfileirado

### Regras de Negocio Aplicaveis
- RN-092.3: Processamento com hash SHA-256

---

## UC04 - Upload em Lote

### Descricao
Sistema externo envia multiplas paginas em uma unica requisicao.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token com escopo pages:write
- Livro existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia POST /api/v1/books/{id}/pages/batch | - |
| 2 | - | Valida token e livro |
| 3 | - | Valida cada arquivo |
| 4 | - | Processa arquivos em paralelo |
| 5 | - | Consolida resultados |
| 6 | - | Retorna relatorio de processamento |

### Endpoint de Batch

```
┌─────────────────────────────────────────────────────────────────────────┐
│ POST /api/v1/books/{book_id}/pages/batch                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Request Body (multipart/form-data):                                     │
│ ─────────────────────────────────────────────────────────────────────── │
│ files[0]: (binary) - Primeira imagem                                   │
│ files[1]: (binary) - Segunda imagem                                    │
│ files[N]: (binary) - N-esima imagem                                    │
│ metadata: [                                                             │
│   {"numero_folha": 123, "lado": "FRENTE"},                             │
│   {"numero_folha": 123, "lado": "VERSO"},                              │
│   {"numero_folha": 124, "lado": "FRENTE"}                              │
│ ]                                                                       │
│                                                                         │
│ Response (200 OK / 207 Multi-Status):                                   │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "total": 3,                                                           │
│   "sucesso": 2,                                                         │
│   "falhas": 1,                                                          │
│   "resultados": [                                                       │
│     {                                                                   │
│       "index": 0,                                                       │
│       "status": "SUCESSO",                                             │
│       "page_id": "uuid-1",                                             │
│       "numero_folha": 123,                                              │
│       "lado": "FRENTE"                                                  │
│     },                                                                  │
│     {                                                                   │
│       "index": 1,                                                       │
│       "status": "SUCESSO",                                             │
│       "page_id": "uuid-2",                                             │
│       "numero_folha": 123,                                              │
│       "lado": "VERSO"                                                   │
│     },                                                                  │
│     {                                                                   │
│       "index": 2,                                                       │
│       "status": "FALHA",                                               │
│       "erro": {                                                         │
│         "code": "DUPLICATE_PAGE",                                       │
│         "message": "Folha 124 FRENTE ja existe"                        │
│       }                                                                 │
│     }                                                                   │
│   ]                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Limites de Batch

| Parametro | Limite | Motivo |
|-----------|--------|--------|
| Max arquivos | 50 | Performance |
| Max tamanho total | 500 MB | Memoria |
| Timeout | 5 minutos | Conexao |

### Fluxos Alternativos

**FA01 - Processamento Assincrono**
- **Condicao:** > 20 arquivos
- **Acao:** Sistema retorna 202 e processa em background

### Excecoes

**EX01 - Limite Excedido**
- **Condicao:** Mais de 50 arquivos
- **Acao:** HTTP 413 Payload Too Large

### Pos-condicoes
- Paginas processadas
- Relatorio disponivel

### Regras de Negocio Aplicaveis
- RN-092.4: Limite de 50 paginas por batch

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-092.1 | RF090, RF091 | CN01-CN18 |
| UC02 | RN-092.2 | UC01 | CN19-CN30 |
| UC03 | RN-092.3 | UC02 | CN31-CN42 |
| UC04 | RN-092.4 | UC01 | CN43-CN55 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
