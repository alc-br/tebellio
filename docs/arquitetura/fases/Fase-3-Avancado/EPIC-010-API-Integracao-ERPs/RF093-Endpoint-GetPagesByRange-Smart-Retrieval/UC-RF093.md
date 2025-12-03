# Casos de Uso - RF093

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Buscar Paginas por Range | Sistema retorna paginas em intervalo |
| UC02 | Smart Retrieval | Sistema otimiza busca com cache |
| UC03 | Paginar Resultados | API implementa paginacao eficiente |

---

## UC01 - Buscar Paginas por Range

### Descricao
Sistema externo consulta paginas de um livro especificando intervalo de folhas.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo pages:read
- Livro existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/books/{id}/pages | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo pages:read |
| 4 | - | Valida parametros de range |
| 5 | - | Busca paginas no intervalo |
| 6 | - | Aplica paginacao |
| 7 | - | Retorna HTTP 200 OK |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/books/{book_id}/pages                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Accept: application/json                                                │
│                                                                         │
│ Query Parameters:                                                       │
│ ─────────────────────────────────────────────────────────────────────── │
│ folha_inicio: integer     - Folha inicial (obrigatorio)                │
│ folha_fim: integer        - Folha final (obrigatorio)                  │
│ lado: string              - FRENTE, VERSO, AMBOS (default: AMBOS)      │
│ include_content: boolean  - Incluir URL de download (default: false)   │
│ include_ocr: boolean      - Incluir texto OCR (default: false)         │
│ page: integer             - Pagina de resultados (default: 1)          │
│ per_page: integer         - Itens por pagina (default: 20, max: 100)   │
│                                                                         │
│ Exemplo:                                                                │
│ GET /api/v1/books/550e8400.../pages?folha_inicio=100&folha_fim=150     │
│     &lado=AMBOS&include_content=true&page=1&per_page=50                │
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "data": [                                                             │
│     {                                                                   │
│       "id": "uuid-1",                                                   │
│       "numero_folha": 100,                                              │
│       "lado": "FRENTE",                                                 │
│       "numero_pagina": 199,                                             │
│       "arquivo": {                                                      │
│         "formato": "TIFF",                                              │
│         "tamanho": 2456789,                                             │
│         "hash_sha256": "a1b2c3..."                                     │
│       },                                                                │
│       "created_at": "2025-11-30T10:00:00Z",                            │
│       "links": {                                                        │
│         "self": "/api/v1/pages/uuid-1",                                │
│         "download": "/api/v1/pages/uuid-1/download",                   │
│         "thumbnail": "/api/v1/pages/uuid-1/thumbnail"                  │
│       }                                                                 │
│     },                                                                  │
│     ...                                                                 │
│   ],                                                                    │
│   "pagination": {                                                       │
│     "current_page": 1,                                                  │
│     "per_page": 50,                                                     │
│     "total_items": 102,                                                 │
│     "total_pages": 3,                                                   │
│     "has_next": true,                                                   │
│     "has_prev": false                                                   │
│   },                                                                    │
│   "links": {                                                            │
│     "self": "/api/v1/books/.../pages?page=1&per_page=50",              │
│     "next": "/api/v1/books/.../pages?page=2&per_page=50",              │
│     "last": "/api/v1/books/.../pages?page=3&per_page=50"               │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Parametros de Filtro

| Parametro | Tipo | Default | Descricao |
|-----------|------|---------|-----------|
| folha_inicio | int | - | Primeira folha do range |
| folha_fim | int | - | Ultima folha do range |
| lado | enum | AMBOS | FRENTE, VERSO, AMBOS |
| include_content | bool | false | URLs de download |
| include_ocr | bool | false | Texto extraido |
| include_metadata | bool | true | Metadados completos |

### Fluxos Alternativos

**FA01 - Range Completo**
- **Condicao:** Sem folha_inicio e folha_fim
- **Acao:** Sistema retorna todas as paginas (paginado)

**FA02 - Com OCR**
- **Condicao:** include_ocr=true
- **Acao:** Sistema inclui texto extraido

### Excecoes

**EX01 - Range Invalido**
- **Condicao:** folha_inicio > folha_fim
- **Acao:** HTTP 400 Bad Request

**EX02 - Range Muito Grande**
- **Condicao:** Range > 500 folhas
- **Acao:** HTTP 400 com sugestao de reducao

### Pos-condicoes
- Paginas retornadas
- Rate limit consumido

### Regras de Negocio Aplicaveis
- RN-093.1: Range maximo de 500 folhas

---

## UC02 - Smart Retrieval

### Descricao
Sistema otimiza consultas usando cache e pre-fetching inteligente.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Request de paginas recebido
- Cache configurado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Verifica cache Redis |
| 2 | - | Se hit, retorna do cache |
| 3 | - | Se miss, busca do banco |
| 4 | - | Armazena em cache |
| 5 | - | Analisa padrao de acesso |
| 6 | - | Pre-carrega paginas adjacentes |

### Arquitetura de Cache

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Smart Retrieval - Cache Multi-Camada                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Request]                                                              │
│      │                                                                  │
│      ▼                                                                  │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ L1 Cache (Redis - Hot Data)                                     │   │
│  │ TTL: 5 minutos                                                   │   │
│  │ Conteudo: Metadados, thumbnails, URLs                           │   │
│  └───────────────────────────┬─────────────────────────────────────┘   │
│                              │ Miss                                     │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ L2 Cache (CDN Edge - Arquivos)                                  │   │
│  │ TTL: 1 hora                                                      │   │
│  │ Conteudo: Imagens, PDFs                                         │   │
│  └───────────────────────────┬─────────────────────────────────────┘   │
│                              │ Miss                                     │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Storage (S3/Azure Blob)                                         │   │
│  │ Persistencia: Permanente                                        │   │
│  │ Conteudo: Arquivos originais                                    │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Pre-fetch Inteligente:                                                │
│  ─────────────────────────────────────────────────────────────────────  │
│  • Se usuario busca folhas 100-110, pre-carrega 111-120               │
│  • Analisa padrao de navegacao (sequencial vs random)                 │
│  • Ajusta pre-fetch baseado em hora do dia                            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estrategias de Cache

| Cenario | Estrategia | TTL |
|---------|------------|-----|
| Metadados de pagina | Cache L1 | 5 min |
| Thumbnails | Cache L1 + CDN | 1 hora |
| Arquivos originais | CDN Edge | 1 hora |
| Resultados de busca | Cache L1 | 2 min |
| OCR texto | Cache L1 | 10 min |

### Invalidacao de Cache

| Evento | Acao |
|--------|------|
| Upload de pagina | Invalida cache do livro |
| Exclusao de pagina | Invalida entrada especifica |
| Atualizacao de livro | Invalida metadados |
| TTL expirado | Automatico |

### Pos-condicoes
- Dados retornados (cache ou origem)
- Cache atualizado

### Regras de Negocio Aplicaveis
- RN-093.2: Cache inteligente para performance

---

## UC03 - Paginar Resultados

### Descricao
API implementa paginacao cursor-based para grandes volumes.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Resultados disponiveis

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe parametros de paginacao |
| 2 | - | Limita resultados por pagina |
| 3 | - | Calcula totais |
| 4 | - | Gera links de navegacao |
| 5 | - | Retorna com metadados de paginacao |

### Modos de Paginacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Paginacao - Offset vs Cursor                                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Offset-based (padrao para ranges pequenos):                            │
│ ─────────────────────────────────────────────────────────────────────── │
│ GET /pages?page=3&per_page=20                                          │
│                                                                         │
│ Pros: Simples, permite ir para qualquer pagina                         │
│ Cons: Lento para offsets grandes, inconsistente com insercoes          │
│                                                                         │
│ {                                                                       │
│   "pagination": {                                                       │
│     "current_page": 3,                                                  │
│     "per_page": 20,                                                     │
│     "total_items": 500,                                                 │
│     "total_pages": 25                                                   │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
│ ═══════════════════════════════════════════════════════════════════════│
│                                                                         │
│ Cursor-based (para volumes grandes):                                   │
│ ─────────────────────────────────────────────────────────────────────── │
│ GET /pages?cursor=eyJpZCI6MTAwfQ&limit=20                              │
│                                                                         │
│ Pros: Performance constante, consistente                               │
│ Cons: Nao permite pular paginas                                        │
│                                                                         │
│ {                                                                       │
│   "data": [...],                                                        │
│   "cursors": {                                                          │
│     "next": "eyJpZCI6MTIwfQ",                                          │
│     "prev": "eyJpZCI6ODAsImRpciI6InByZXYifQ"                           │
│   },                                                                    │
│   "has_more": true                                                      │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Limites de Paginacao

| Parametro | Valor | Configuravel |
|-----------|-------|--------------|
| per_page default | 20 | Sim |
| per_page max | 100 | Nao |
| offset max | 10000 | Nao |

### Headers de Paginacao

```http
HTTP/1.1 200 OK
X-Total-Count: 500
X-Page: 3
X-Per-Page: 20
X-Total-Pages: 25
Link: </api/v1/pages?page=4>; rel="next",
      </api/v1/pages?page=2>; rel="prev",
      </api/v1/pages?page=1>; rel="first",
      </api/v1/pages?page=25>; rel="last"
```

### Pos-condicoes
- Resultados paginados

### Regras de Negocio Aplicaveis
- RN-093.3: Paginacao obrigatoria para listas

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-093.1 | RF090, RF092 | CN01-CN18 |
| UC02 | RN-093.2 | UC01 | CN19-CN28 |
| UC03 | RN-093.3 | UC01 | CN29-CN38 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
