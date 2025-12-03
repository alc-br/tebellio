# Casos de Uso - RF094

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF094 - Endpoint GetSinglePage
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Buscar Pagina Individual | Sistema retorna dados de uma pagina |
| UC02 | Download de Arquivo | Sistema retorna arquivo da pagina |
| UC03 | Obter Thumbnail | Sistema retorna preview reduzido |

---

## UC01 - Buscar Pagina Individual

### Descricao
Sistema externo consulta dados completos de uma pagina especifica.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo pages:read
- Pagina existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/pages/{id} | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo pages:read |
| 4 | - | Busca pagina pelo ID |
| 5 | - | Monta resposta completa |
| 6 | - | Retorna HTTP 200 OK |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/pages/{page_id}                                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Accept: application/json                                                │
│                                                                         │
│ Query Parameters (opcionais):                                           │
│ ─────────────────────────────────────────────────────────────────────── │
│ include_ocr: boolean      - Incluir texto OCR (default: false)         │
│ include_signatures: bool  - Incluir assinaturas (default: false)       │
│ include_history: boolean  - Historico de alteracoes (default: false)   │
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "id": "660f9500-f30c-52e5-b827-557766551111",                        │
│   "book": {                                                             │
│     "id": "550e8400-e29b-41d4-a716-446655440000",                      │
│     "identificador": "NOTAS-45",                                       │
│     "competencia": "NOTAS"                                             │
│   },                                                                    │
│   "numero_folha": 123,                                                  │
│   "lado": "FRENTE",                                                     │
│   "numero_pagina": 245,                                                 │
│   "arquivo": {                                                          │
│     "nome_original": "escritura_123_frente.tiff",                      │
│     "tamanho": 2456789,                                                 │
│     "formato": "TIFF",                                                  │
│     "hash_sha256": "a1b2c3d4e5f6g7h8i9j0...",                         │
│     "dpi": 300,                                                         │
│     "dimensoes": {                                                      │
│       "largura": 2480,                                                  │
│       "altura": 3508                                                    │
│     }                                                                   │
│   },                                                                    │
│   "documento": {                                                        │
│     "id": "uuid",                                                       │
│     "numero_ato": 12345,                                                │
│     "tipo": "ESCRITURA"                                                 │
│   },                                                                    │
│   "status": "ATIVO",                                                    │
│   "created_at": "2025-11-30T10:45:00Z",                                │
│   "created_by": "usuario@cartorio.com.br",                             │
│   "links": {                                                            │
│     "self": "/api/v1/pages/660f9500...",                               │
│     "book": "/api/v1/books/550e8400...",                               │
│     "download": "/api/v1/pages/660f9500.../download",                  │
│     "thumbnail": "/api/v1/pages/660f9500.../thumbnail",                │
│     "next": "/api/v1/pages/660f9501...",                               │
│     "prev": "/api/v1/pages/660f94ff..."                                │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Resposta com OCR

```json
{
  "id": "660f9500...",
  "ocr": {
    "status": "CONCLUIDO",
    "confianca": 0.95,
    "idioma": "pt-BR",
    "texto": "ESCRITURA PUBLICA DE COMPRA E VENDA...",
    "blocos": [
      {
        "texto": "ESCRITURA PUBLICA",
        "confianca": 0.98,
        "coordenadas": {"x": 100, "y": 50, "w": 400, "h": 30}
      }
    ],
    "processado_em": "2025-11-30T10:50:00Z"
  }
}
```

### Busca Alternativa por Folha

```
GET /api/v1/books/{book_id}/pages/folha/{numero_folha}/{lado}

Exemplo:
GET /api/v1/books/550e8400.../pages/folha/123/FRENTE
```

### Fluxos Alternativos

**FA01 - Busca por Folha/Lado**
- **Condicao:** Cliente nao tem page_id
- **Acao:** Usa endpoint alternativo com book_id + folha + lado

### Excecoes

**EX01 - Pagina Nao Encontrada**
- **Condicao:** page_id invalido
- **Acao:** HTTP 404 Not Found

**EX02 - Acesso Negado**
- **Condicao:** Pagina de outro tenant
- **Acao:** HTTP 403 Forbidden

### Pos-condicoes
- Dados da pagina retornados

### Regras de Negocio Aplicaveis
- RN-094.1: Dados completos da pagina

---

## UC02 - Download de Arquivo

### Descricao
Sistema retorna o arquivo binario da pagina para download.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido
- Pagina existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/pages/{id}/download | - |
| 2 | - | Valida token |
| 3 | - | Verifica permissao |
| 4 | - | Gera URL assinada (presigned) |
| 5 | - | Redireciona ou retorna arquivo |

### Endpoint de Download

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/pages/{page_id}/download                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Query Parameters:                                                       │
│ ─────────────────────────────────────────────────────────────────────── │
│ formato: string    - ORIGINAL, PDF, JPEG (default: ORIGINAL)           │
│ qualidade: string  - ALTA, MEDIA, BAIXA (para JPEG)                    │
│ redirect: boolean  - Redirecionar para URL (default: true)             │
│                                                                         │
│ Response Option 1 (redirect=true):                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ HTTP/1.1 302 Found                                                      │
│ Location: https://storage.blob.core.windows.net/docs/...?sig=...       │
│ X-Download-Expires: 2025-11-30T11:00:00Z                               │
│                                                                         │
│ Response Option 2 (redirect=false):                                     │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "download_url": "https://storage.../...?sig=...",                    │
│   "expires_at": "2025-11-30T11:00:00Z",                                │
│   "formato": "TIFF",                                                    │
│   "tamanho": 2456789                                                    │
│ }                                                                       │
│                                                                         │
│ Response Option 3 (stream direto - arquivos pequenos):                 │
│ ─────────────────────────────────────────────────────────────────────── │
│ HTTP/1.1 200 OK                                                         │
│ Content-Type: image/tiff                                                │
│ Content-Disposition: attachment; filename="pagina_123_frente.tiff"     │
│ Content-Length: 2456789                                                 │
│ X-SHA256: a1b2c3d4e5f6...                                              │
│                                                                         │
│ (binary content)                                                        │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### URL Pre-assinada

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Presigned URL Flow                                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Cliente API]          [GED API]           [Cloud Storage]            │
│       │                     │                     │                     │
│       │── GET /download ───>│                     │                     │
│       │                     │                     │                     │
│       │                     │── Gera Presigned ──>│                     │
│       │                     │<── URL + Assinatura─│                     │
│       │                     │                     │                     │
│       │<── 302 Redirect ────│                     │                     │
│       │    Location: URL    │                     │                     │
│       │                     │                     │                     │
│       │─────────────────────────GET URL ─────────>│                     │
│       │<────────────────────────Binary ──────────│                     │
│                                                                         │
│  Beneficios:                                                            │
│  • Reduz carga no servidor API                                         │
│  • Download direto do storage (mais rapido)                            │
│  • URL expira em 15 minutos (seguranca)                                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Conversao de Formato

| Formato Origem | Formatos Destino |
|----------------|------------------|
| TIFF | ORIGINAL, PDF, JPEG |
| PDF | ORIGINAL, JPEG |
| JPEG | ORIGINAL |
| PNG | ORIGINAL, JPEG |

### Fluxos Alternativos

**FA01 - Conversao para PDF**
- **Condicao:** formato=PDF solicitado
- **Acao:** Sistema converte e retorna PDF

### Excecoes

**EX01 - Arquivo Nao Disponivel**
- **Condicao:** Arquivo em storage offline
- **Acao:** HTTP 503 Service Unavailable

### Pos-condicoes
- Arquivo disponibilizado
- Download registrado em audit

### Regras de Negocio Aplicaveis
- RN-094.2: URLs pre-assinadas com expiracao

---

## UC03 - Obter Thumbnail

### Descricao
Sistema retorna preview reduzido da pagina para visualizacao rapida.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token valido
- Pagina com thumbnail gerado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/pages/{id}/thumbnail | - |
| 2 | - | Valida token |
| 3 | - | Busca thumbnail em cache/CDN |
| 4 | - | Retorna imagem reduzida |

### Endpoint de Thumbnail

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/pages/{page_id}/thumbnail                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Query Parameters:                                                       │
│ ─────────────────────────────────────────────────────────────────────── │
│ tamanho: string  - PEQUENO (128px), MEDIO (256px), GRANDE (512px)     │
│ formato: string  - JPEG, PNG, WEBP (default: JPEG)                     │
│                                                                         │
│ Response:                                                               │
│ ─────────────────────────────────────────────────────────────────────── │
│ HTTP/1.1 200 OK                                                         │
│ Content-Type: image/jpeg                                                │
│ Content-Length: 15678                                                   │
│ Cache-Control: public, max-age=3600                                     │
│ ETag: "abc123"                                                          │
│                                                                         │
│ (binary thumbnail)                                                      │
│                                                                         │
│ OU (redirect para CDN):                                                 │
│                                                                         │
│ HTTP/1.1 302 Found                                                      │
│ Location: https://cdn.ged.com/thumbs/660f9500_256.jpg                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tamanhos de Thumbnail

| Tamanho | Dimensao | Uso |
|---------|----------|-----|
| PEQUENO | 128x128 | Listagens |
| MEDIO | 256x256 | Grids |
| GRANDE | 512x512 | Previews |

### Cache de Thumbnails

| Camada | TTL | Tipo |
|--------|-----|------|
| CDN | 1 dia | Edge |
| Browser | 1 hora | Local |
| API | 30 min | Redis |

### Fluxos Alternativos

**FA01 - Thumbnail Nao Gerado**
- **Condicao:** OCR ainda processando
- **Acao:** Sistema gera on-demand

### Excecoes

**EX01 - Thumbnail Indisponivel**
- **Condicao:** Erro na geracao
- **Acao:** HTTP 404 com fallback placeholder

### Pos-condicoes
- Thumbnail retornado
- Cache atualizado

### Regras de Negocio Aplicaveis
- RN-094.3: Thumbnails em cache CDN

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-094.1 | RF090, RF092 | CN01-CN12 |
| UC02 | RN-094.2 | UC01 | CN13-CN22 |
| UC03 | RN-094.3 | UC01 | CN23-CN30 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
