# Casos de Uso - RF095

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF095 - Endpoint SearchDocuments
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Buscar Documentos por Criterio | Sistema busca usando filtros |
| UC02 | Busca Full-Text | Sistema busca no conteudo OCR |
| UC03 | Busca Avancada | Sistema suporta queries complexas |

---

## UC01 - Buscar Documentos por Criterio

### Descricao
Sistema externo busca documentos usando filtros estruturados.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo documents:search
- Indices de busca atualizados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia GET /api/v1/search | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo documents:search |
| 4 | - | Parseia parametros de busca |
| 5 | - | Executa query no indice |
| 6 | - | Aplica paginacao |
| 7 | - | Retorna resultados |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ GET /api/v1/search                                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Accept: application/json                                                │
│                                                                         │
│ Query Parameters:                                                       │
│ ─────────────────────────────────────────────────────────────────────── │
│ q: string              - Termo de busca (full-text)                    │
│ competencia: string    - NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS          │
│ tipo_livro: string     - Tipo de livro                                 │
│ livro_id: uuid         - ID de livro especifico                        │
│ numero_ato: integer    - Numero do ato notarial                        │
│ data_inicio: date      - Data inicial (ISO 8601)                       │
│ data_fim: date         - Data final (ISO 8601)                         │
│ nome_parte: string     - Nome de parte envolvida                       │
│ cpf_cnpj: string       - CPF ou CNPJ de parte                          │
│ status: string         - ATIVO, ARQUIVADO, EXCLUIDO                    │
│ page: integer          - Pagina (default: 1)                           │
│ per_page: integer      - Itens por pagina (default: 20, max: 100)      │
│ sort: string           - Campo de ordenacao                            │
│ order: string          - ASC ou DESC (default: DESC)                   │
│                                                                         │
│ Exemplo:                                                                │
│ GET /api/v1/search?competencia=NOTAS&nome_parte=Silva                  │
│     &data_inicio=2025-01-01&data_fim=2025-11-30&page=1                 │
│                                                                         │
│ Response (200 OK):                                                      │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "query": {                                                            │
│     "competencia": "NOTAS",                                            │
│     "nome_parte": "Silva",                                             │
│     "data_inicio": "2025-01-01",                                       │
│     "data_fim": "2025-11-30"                                           │
│   },                                                                    │
│   "results": [                                                          │
│     {                                                                   │
│       "id": "doc-uuid-1",                                              │
│       "tipo": "ESCRITURA",                                             │
│       "numero_ato": 12345,                                              │
│       "livro": {                                                        │
│         "id": "book-uuid",                                             │
│         "identificador": "NOTAS-45"                                    │
│       },                                                                │
│       "folhas": {"inicio": 123, "fim": 127},                           │
│       "data_lavratura": "2025-06-15",                                  │
│       "partes": [                                                       │
│         {"nome": "JOAO DA SILVA", "tipo": "OUTORGANTE"},               │
│         {"nome": "MARIA SANTOS", "tipo": "OUTORGADA"}                  │
│       ],                                                                │
│       "resumo": "Escritura de compra e venda de imovel...",            │
│       "relevancia": 0.95,                                               │
│       "links": {                                                        │
│         "self": "/api/v1/documents/doc-uuid-1",                        │
│         "pages": "/api/v1/documents/doc-uuid-1/pages"                  │
│       }                                                                 │
│     },                                                                  │
│     ...                                                                 │
│   ],                                                                    │
│   "pagination": {                                                       │
│     "current_page": 1,                                                  │
│     "per_page": 20,                                                     │
│     "total_items": 156,                                                 │
│     "total_pages": 8                                                    │
│   },                                                                    │
│   "facets": {                                                           │
│     "tipo": [                                                           │
│       {"value": "ESCRITURA", "count": 89},                             │
│       {"value": "PROCURACAO", "count": 45},                            │
│       {"value": "SUBSTABELECIMENTO", "count": 22}                      │
│     ],                                                                  │
│     "ano": [                                                            │
│       {"value": 2025, "count": 120},                                   │
│       {"value": 2024, "count": 36}                                     │
│     ]                                                                   │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Campos de Filtro

| Campo | Operadores | Exemplo |
|-------|------------|---------|
| competencia | = | competencia=NOTAS |
| tipo_livro | = | tipo_livro=ESCRITURAS |
| numero_ato | =, >, <, >=, <= | numero_ato>=10000 |
| data | range | data_inicio=2025-01-01&data_fim=2025-12-31 |
| nome_parte | like | nome_parte=Silva |
| cpf_cnpj | = | cpf_cnpj=12345678901 |

### Fluxos Alternativos

**FA01 - Busca sem Filtros**
- **Condicao:** Apenas paginacao informada
- **Acao:** Sistema retorna documentos mais recentes

### Excecoes

**EX01 - Filtros Invalidos**
- **Condicao:** Combinacao invalida de parametros
- **Acao:** HTTP 400 Bad Request

**EX02 - Resultado Vazio**
- **Condicao:** Nenhum documento encontrado
- **Acao:** HTTP 200 com array vazio

### Pos-condicoes
- Resultados retornados
- Busca registrada em log

### Regras de Negocio Aplicaveis
- RN-095.1: Filtros por metadados estruturados

---

## UC02 - Busca Full-Text

### Descricao
Sistema busca termos no conteudo extraido por OCR.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Indice full-text atualizado (Elasticsearch)
- OCR processado para documentos

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia busca com parametro q | - |
| 2 | - | Normaliza e tokeniza query |
| 3 | - | Busca no indice Elasticsearch |
| 4 | - | Aplica ranking por relevancia |
| 5 | - | Destaca termos encontrados |
| 6 | - | Retorna resultados ordenados |

### Busca Full-Text

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Full-Text Search Architecture                                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Query: "compra venda imovel Silva"]                                  │
│              │                                                          │
│              ▼                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ Query Parser                                                      │  │
│  │ ─────────────────────────────────────────────────────────────────│  │
│  │ • Tokenizacao: ["compra", "venda", "imovel", "silva"]           │  │
│  │ • Normalizacao: lowercase, remocao de acentos                   │  │
│  │ • Stemming: "imovel" → "imov"                                   │  │
│  │ • Stop words: remove "de", "e", "o"                             │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│              │                                                          │
│              ▼                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ Elasticsearch                                                     │  │
│  │ ─────────────────────────────────────────────────────────────────│  │
│  │ Index: ged_documents                                             │  │
│  │ Analyzer: brazilian_analyzer                                     │  │
│  │                                                                   │  │
│  │ Query DSL:                                                        │  │
│  │ {                                                                 │  │
│  │   "multi_match": {                                               │  │
│  │     "query": "compra venda imovel silva",                       │  │
│  │     "fields": ["ocr_text^2", "resumo", "partes.nome"],          │  │
│  │     "type": "best_fields",                                       │  │
│  │     "fuzziness": "AUTO"                                          │  │
│  │   }                                                               │  │
│  │ }                                                                 │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│              │                                                          │
│              ▼                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │ Results with Highlights                                          │  │
│  │ ─────────────────────────────────────────────────────────────────│  │
│  │ {                                                                 │  │
│  │   "resumo": "Escritura de <em>compra</em> e <em>venda</em>...", │  │
│  │   "highlight": {                                                 │  │
│  │     "ocr_text": ["...outorgante JOAO DA <em>SILVA</em>..."]     │  │
│  │   }                                                               │  │
│  │ }                                                                 │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Resposta com Highlight

```json
{
  "results": [
    {
      "id": "doc-uuid",
      "relevancia": 0.95,
      "highlight": {
        "ocr_text": [
          "...ESCRITURA PUBLICA DE <mark>COMPRA</mark> E <mark>VENDA</mark>...",
          "...outorgante JOAO DA <mark>SILVA</mark>, brasileiro..."
        ],
        "resumo": [
          "Escritura de <mark>compra</mark> e <mark>venda</mark> de <mark>imovel</mark>..."
        ]
      }
    }
  ]
}
```

### Configuracoes de Busca

| Configuracao | Valor | Descricao |
|--------------|-------|-----------|
| Fuzziness | AUTO | Tolera erros de digitacao |
| Min match | 1 | Pelo menos 1 termo |
| Boost OCR | 2x | OCR mais relevante |
| Max results | 10000 | Limite de busca |

### Fluxos Alternativos

**FA01 - Busca Exata**
- **Condicao:** Query entre aspas
- **Acao:** Sistema busca frase exata

**FA02 - Operadores Booleanos**
- **Condicao:** Query com AND/OR/NOT
- **Acao:** Sistema interpreta logica booleana

### Excecoes

**EX01 - Indice Indisponivel**
- **Condicao:** Elasticsearch offline
- **Acao:** HTTP 503 Service Unavailable

### Pos-condicoes
- Resultados rankeados retornados

### Regras de Negocio Aplicaveis
- RN-095.2: Busca full-text com Elasticsearch

---

## UC03 - Busca Avancada

### Descricao
Sistema suporta queries complexas com operadores e agregacoes.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token com escopo documents:search

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia POST /api/v1/search/advanced | - |
| 2 | - | Valida query JSON |
| 3 | - | Converte para Elasticsearch DSL |
| 4 | - | Executa query |
| 5 | - | Processa agregacoes |
| 6 | - | Retorna resultados e facetas |

### Endpoint de Busca Avancada

```
┌─────────────────────────────────────────────────────────────────────────┐
│ POST /api/v1/search/advanced                                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Request Body:                                                           │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "query": {                                                            │
│     "bool": {                                                           │
│       "must": [                                                         │
│         {"match": {"ocr_text": "compra venda"}},                       │
│         {"term": {"competencia": "NOTAS"}}                             │
│       ],                                                                │
│       "filter": [                                                       │
│         {"range": {"data_lavratura": {"gte": "2025-01-01"}}}           │
│       ],                                                                │
│       "should": [                                                       │
│         {"match": {"partes.nome": "Silva"}}                            │
│       ],                                                                │
│       "must_not": [                                                     │
│         {"term": {"status": "EXCLUIDO"}}                               │
│       ]                                                                 │
│     }                                                                   │
│   },                                                                    │
│   "aggregations": {                                                     │
│     "por_tipo": {"terms": {"field": "tipo_documento"}},                │
│     "por_mes": {"date_histogram": {"field": "data", "interval": "month"}}│
│   },                                                                    │
│   "sort": [                                                             │
│     {"_score": "desc"},                                                 │
│     {"data_lavratura": "desc"}                                         │
│   ],                                                                    │
│   "from": 0,                                                            │
│   "size": 20,                                                           │
│   "highlight": {                                                        │
│     "fields": {"ocr_text": {}, "resumo": {}}                           │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
│ Response:                                                               │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "took": 45,                                                           │
│   "total": 1234,                                                        │
│   "results": [...],                                                     │
│   "aggregations": {                                                     │
│     "por_tipo": {                                                       │
│       "buckets": [                                                      │
│         {"key": "ESCRITURA", "doc_count": 567},                        │
│         {"key": "PROCURACAO", "doc_count": 345}                        │
│       ]                                                                 │
│     },                                                                  │
│     "por_mes": {                                                        │
│       "buckets": [                                                      │
│         {"key_as_string": "2025-01", "doc_count": 120},                │
│         {"key_as_string": "2025-02", "doc_count": 135}                 │
│       ]                                                                 │
│     }                                                                   │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Operadores Suportados

| Operador | Descricao | Exemplo |
|----------|-----------|---------|
| must | AND logico | Todos devem casar |
| should | OR logico | Pelo menos um |
| must_not | NOT logico | Nenhum deve casar |
| filter | Filtro sem score | Nao afeta relevancia |
| range | Intervalo | >= e <= |
| term | Exato | Sem analise |
| match | Full-text | Com analise |

### Tipos de Agregacao

| Agregacao | Uso |
|-----------|-----|
| terms | Contagem por categoria |
| date_histogram | Distribuicao temporal |
| range | Faixas de valores |
| stats | Estatisticas numericas |
| cardinality | Valores unicos |

### Fluxos Alternativos

**FA01 - Apenas Agregacoes**
- **Condicao:** size=0 na query
- **Acao:** Sistema retorna apenas facetas

### Excecoes

**EX01 - Query Invalida**
- **Condicao:** JSON mal formado
- **Acao:** HTTP 400 Bad Request

**EX02 - Query Muito Complexa**
- **Condicao:** Excede limites de profundidade
- **Acao:** HTTP 400 com mensagem explicativa

### Pos-condicoes
- Resultados e agregacoes retornados

### Regras de Negocio Aplicaveis
- RN-095.3: Queries avancadas com agregacoes

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-095.1 | RF090 | CN01-CN18 |
| UC02 | RN-095.2 | UC01 | CN19-CN32 |
| UC03 | RN-095.3 | UC02 | CN33-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
