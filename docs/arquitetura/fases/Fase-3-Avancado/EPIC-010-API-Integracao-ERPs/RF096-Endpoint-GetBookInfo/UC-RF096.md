# Casos de Uso - RF096

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF096 - Endpoint GetBookInfo
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Obter Informacoes do Livro | Sistema retorna dados completos do livro |
| UC02 | Listar Livros | Sistema lista livros com filtros |
| UC03 | Obter Estatisticas do Livro | Sistema retorna metricas do livro |

---

## UC01 - Obter Informacoes do Livro

### Descricao
Sistema externo consulta dados completos de um livro especifico.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo books:read
- Livro existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/books/{id} | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo books:read |
| 4 | - | Busca livro pelo ID |
| 5 | - | Carrega dados relacionados |
| 6 | - | Retorna HTTP 200 OK |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/books/{book_id}                                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Accept: application/json                                                │
│                                                                         │
│ Query Parameters (opcionais):                                           │
│ ─────────────────────────────────────────────────────────────────────── │
│ include_stats: boolean    - Incluir estatisticas (default: false)      │
│ include_terms: boolean    - Incluir termos abertura/encerramento       │
│ include_signatures: bool  - Incluir assinaturas do livro               │
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "id": "550e8400-e29b-41d4-a716-446655440000",                        │
│   "identificador": "NOTAS-45",                                         │
│   "competencia": "NOTAS",                                              │
│   "tipo_livro": "ESCRITURAS",                                          │
│   "numero_livro": 45,                                                   │
│   "ano": 2025,                                                          │
│   "status": "ABERTO",                                                   │
│   "folhas": {                                                           │
│     "total": 300,                                                       │
│     "utilizadas": 145,                                                  │
│     "disponiveis": 155,                                                 │
│     "inutilizadas": 2                                                   │
│   },                                                                    │
│   "documentos": {                                                       │
│     "total": 287,                                                       │
│     "por_tipo": {                                                       │
│       "ESCRITURA": 200,                                                 │
│       "PROCURACAO": 60,                                                 │
│       "SUBSTABELECIMENTO": 27                                           │
│     }                                                                   │
│   },                                                                    │
│   "datas": {                                                            │
│     "abertura": "2025-01-15",                                          │
│     "primeiro_ato": "2025-01-16",                                      │
│     "ultimo_ato": "2025-11-30",                                        │
│     "encerramento": null                                               │
│   },                                                                    │
│   "termo_abertura": {                                                   │
│     "assinado": true,                                                   │
│     "data_assinatura": "2025-01-15T10:00:00Z",                         │
│     "assinante": "MARIA SANTOS - Tabeliao"                             │
│   },                                                                    │
│   "termo_encerramento": null,                                          │
│   "observacoes": "Livro de escrituras publicas",                       │
│   "created_at": "2025-01-15T09:00:00Z",                                │
│   "updated_at": "2025-11-30T10:45:00Z",                                │
│   "links": {                                                            │
│     "self": "/api/v1/books/550e8400...",                               │
│     "pages": "/api/v1/books/550e8400.../pages",                        │
│     "documents": "/api/v1/books/550e8400.../documents",                │
│     "stats": "/api/v1/books/550e8400.../stats"                         │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Campos do Livro

| Campo | Tipo | Descricao |
|-------|------|-----------|
| identificador | string | Codigo unico (COMP-NUM) |
| competencia | enum | NOTAS, CIVIL, etc |
| tipo_livro | string | Tipo especifico |
| status | enum | ABERTO, ENCERRADO |
| folhas | object | Contadores de folhas |
| documentos | object | Contadores de documentos |
| datas | object | Datas importantes |

### Busca por Identificador

```
GET /api/v1/books/by-identifier/{identificador}

Exemplo:
GET /api/v1/books/by-identifier/NOTAS-45

Retorna o mesmo objeto que GET /books/{id}
```

### Fluxos Alternativos

**FA01 - Busca por Identificador**
- **Condicao:** Cliente nao tem UUID
- **Acao:** Usa endpoint por identificador

### Excecoes

**EX01 - Livro Nao Encontrado**
- **Condicao:** ID ou identificador invalido
- **Acao:** HTTP 404 Not Found

### Pos-condicoes
- Dados do livro retornados

### Regras de Negocio Aplicaveis
- RN-096.1: Dados completos do livro

---

## UC02 - Listar Livros

### Descricao
Sistema retorna lista de livros com filtros e paginacao.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo books:read

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/books | - |
| 2 | - | Valida token |
| 3 | - | Aplica filtros |
| 4 | - | Executa query |
| 5 | - | Aplica paginacao |
| 6 | - | Retorna lista |

### Endpoint de Listagem

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/books                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Query Parameters:                                                       │
│ ─────────────────────────────────────────────────────────────────────── │
│ competencia: string    - Filtrar por competencia                       │
│ tipo_livro: string     - Filtrar por tipo                              │
│ ano: integer           - Filtrar por ano                               │
│ status: string         - ABERTO, ENCERRADO, TODOS                      │
│ q: string              - Busca por identificador/numero                │
│ page: integer          - Pagina (default: 1)                           │
│ per_page: integer      - Itens por pagina (default: 20)                │
│ sort: string           - numero_livro, data_abertura, etc              │
│ order: string          - ASC ou DESC                                   │
│                                                                         │
│ Exemplo:                                                                │
│ GET /api/v1/books?competencia=NOTAS&status=ABERTO&ano=2025             │
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "data": [                                                             │
│     {                                                                   │
│       "id": "uuid-1",                                                   │
│       "identificador": "NOTAS-45",                                     │
│       "competencia": "NOTAS",                                          │
│       "tipo_livro": "ESCRITURAS",                                      │
│       "numero_livro": 45,                                               │
│       "ano": 2025,                                                      │
│       "status": "ABERTO",                                               │
│       "folhas_utilizadas": 145,                                         │
│       "total_folhas": 300,                                              │
│       "data_abertura": "2025-01-15"                                    │
│     },                                                                  │
│     {                                                                   │
│       "id": "uuid-2",                                                   │
│       "identificador": "NOTAS-44",                                     │
│       "competencia": "NOTAS",                                          │
│       "tipo_livro": "ESCRITURAS",                                      │
│       "numero_livro": 44,                                               │
│       "ano": 2024,                                                      │
│       "status": "ENCERRADO",                                            │
│       "folhas_utilizadas": 300,                                         │
│       "total_folhas": 300,                                              │
│       "data_abertura": "2024-01-10",                                   │
│       "data_encerramento": "2024-12-28"                                │
│     }                                                                   │
│   ],                                                                    │
│   "pagination": {                                                       │
│     "current_page": 1,                                                  │
│     "per_page": 20,                                                     │
│     "total_items": 45,                                                  │
│     "total_pages": 3                                                    │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Sem Filtros**
- **Condicao:** Nenhum filtro aplicado
- **Acao:** Sistema retorna todos (paginado)

### Excecoes

**EX01 - Filtro Invalido**
- **Condicao:** Parametro invalido
- **Acao:** HTTP 400 Bad Request

### Pos-condicoes
- Lista de livros retornada

### Regras de Negocio Aplicaveis
- RN-096.2: Listagem com paginacao

---

## UC03 - Obter Estatisticas do Livro

### Descricao
Sistema retorna metricas detalhadas de um livro.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token valido
- Livro existente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/books/{id}/stats | - |
| 2 | - | Valida token |
| 3 | - | Calcula estatisticas |
| 4 | - | Retorna metricas |

### Endpoint de Estatisticas

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/books/{book_id}/stats                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "book_id": "550e8400...",                                            │
│   "identificador": "NOTAS-45",                                         │
│   "periodo": {                                                          │
│     "inicio": "2025-01-15",                                            │
│     "fim": "2025-11-30",                                               │
│     "dias_ativos": 319                                                  │
│   },                                                                    │
│   "folhas": {                                                           │
│     "total": 300,                                                       │
│     "utilizadas": 145,                                                  │
│     "disponiveis": 153,                                                 │
│     "inutilizadas": 2,                                                  │
│     "percentual_uso": 48.33                                             │
│   },                                                                    │
│   "documentos": {                                                       │
│     "total": 287,                                                       │
│     "media_paginas_por_doc": 1.01,                                     │
│     "por_tipo": {                                                       │
│       "ESCRITURA": {"count": 200, "percentual": 69.7},                 │
│       "PROCURACAO": {"count": 60, "percentual": 20.9},                 │
│       "SUBSTABELECIMENTO": {"count": 27, "percentual": 9.4}            │
│     },                                                                  │
│     "por_mes": [                                                        │
│       {"mes": "2025-01", "count": 25},                                 │
│       {"mes": "2025-02", "count": 28},                                 │
│       {"mes": "2025-03", "count": 30}                                  │
│     ]                                                                   │
│   },                                                                    │
│   "assinaturas": {                                                      │
│     "total": 287,                                                       │
│     "pendentes": 3,                                                     │
│     "assinados": 284                                                    │
│   },                                                                    │
│   "armazenamento": {                                                    │
│     "total_bytes": 1456789012,                                         │
│     "total_formatado": "1.36 GB",                                      │
│     "media_por_pagina": "5.1 MB"                                       │
│   },                                                                    │
│   "previsao": {                                                         │
│     "taxa_uso_mensal": 14.5,                                           │
│     "meses_ate_encerramento": 10.5,                                    │
│     "data_estimada_encerramento": "2026-10-15"                         │
│   },                                                                    │
│   "calculated_at": "2025-11-30T10:45:00Z"                              │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Metricas Calculadas

| Metrica | Descricao |
|---------|-----------|
| percentual_uso | Folhas usadas / total |
| media_paginas_por_doc | Total paginas / docs |
| taxa_uso_mensal | Media de folhas/mes |
| data_estimada_encerramento | Projecao baseada em taxa |

### Fluxos Alternativos

**FA01 - Cache de Estatisticas**
- **Condicao:** Estatisticas recentes em cache
- **Acao:** Sistema retorna do cache (TTL 5 min)

### Excecoes

**EX01 - Livro Sem Dados**
- **Condicao:** Livro recem criado
- **Acao:** Retorna estatisticas zeradas

### Pos-condicoes
- Estatisticas calculadas e retornadas

### Regras de Negocio Aplicaveis
- RN-096.3: Estatisticas com cache

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-096.1 | RF090, RF091 | CN01-CN12 |
| UC02 | RN-096.2 | RF090 | CN13-CN22 |
| UC03 | RN-096.3 | UC01 | CN23-CN32 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
