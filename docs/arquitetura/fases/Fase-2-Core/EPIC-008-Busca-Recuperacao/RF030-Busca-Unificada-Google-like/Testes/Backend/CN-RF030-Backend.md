# Cenarios de Teste Backend - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**UC Relacionado:** UC-RF030
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path | 6 | CN-BE-01 a CN-BE-06 |
| Busca Avancada | 5 | CN-BE-07 a CN-BE-11 |
| Autocomplete | 4 | CN-BE-12 a CN-BE-15 |
| Ranqueamento | 4 | CN-BE-16 a CN-BE-19 |
| Isolamento Multi-tenant | 4 | CN-BE-20 a CN-BE-23 |
| Performance | 3 | CN-BE-24 a CN-BE-26 |
| **TOTAL** | **26** | - |

---

## Principio de Separacao Backend

> **Backend testa APENAS a API e Elasticsearch.**
> Foco em queries, ranking, filtros, isolamento tenant.
> Usa banco real + Elasticsearch.
> Frontend nao e testado aqui.

---

## Happy Path

### CN-BE-01 - Busca simples por termo unico

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:**
  - Elasticsearch com dados indexados
  - Usuario autenticado (tenant_id no token)
- **Entrada:**
  - GET /api/search?q=joao
  - Header: Authorization: Bearer {token}
- **Processamento:**
  - Parser extrai termo "joao"
  - Query Elasticsearch multi-match
  - Filtro WHERE tenant_id = {do_token}
  - Ranqueamento por relevancia
- **Saida Esperada:**
  ```json
  {
    "query": "joao",
    "total": 234,
    "took_ms": 45,
    "items": [
      {
        "id": "uuid-1",
        "numero": "12345",
        "tipo": "NASCIMENTO",
        "nome": "Joao da Silva Santos",
        "data": "2024-01-15",
        "livro": "A-001",
        "pagina": 125,
        "score": 0.98,
        "highlight": "nasceu <em>Joao</em> da Silva Santos..."
      }
    ]
  }
  ```

---

### CN-BE-02 - Busca com multiplos termos (AND implicito)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:**
  - Elasticsearch indexado
- **Entrada:**
  - GET /api/search?q=joao silva
- **Processamento:**
  - Parser: ["joao", "silva"]
  - Query: match "joao" AND match "silva"
  - Filtro tenant_id
- **Saida Esperada:**
  - total: registros com AMBOS termos
  - Documentos com "Joao Silva" ranqueados mais alto

---

### CN-BE-03 - Busca por frase exata

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q="joao da silva"
- **Processamento:**
  - Parser identifica aspas
  - Query: match_phrase
- **Saida Esperada:**
  - Apenas matches de "joao da silva" na ordem exata
  - score mais alto para matches exatos

---

### CN-BE-04 - Busca sem resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?q=xyzabc123
- **Saida Esperada:**
  ```json
  {
    "query": "xyzabc123",
    "total": 0,
    "items": [],
    "suggestions": ["xyz", "abc"]
  }
  ```

---

### CN-BE-05 - Busca vazia retorna documentos recentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?q=
- **Saida Esperada:**
  - total: 20 (paginado)
  - items: ordenados por data_criacao DESC
  - filtrado por tenant_id

---

### CN-BE-06 - Paginacao de resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao&page=2&size=20
- **Saida Esperada:**
  ```json
  {
    "total": 234,
    "page": 2,
    "size": 20,
    "items": [...], // 20 items
    "has_next": true,
    "has_previous": true
  }
  ```

---

## Busca Avancada

### CN-BE-07 - Operador AND explicito

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Busca Avancada |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao AND silva
- **Processamento:**
  - Parser: {operator: "AND", terms: ["joao", "silva"]}
  - Query Elasticsearch:
    ```json
    {
      "bool": {
        "must": [
          {"match": {"nome": "joao"}},
          {"match": {"nome": "silva"}}
        ]
      }
    }
    ```
- **Saida Esperada:**
  - Apenas docs com AMBOS termos

---

### CN-BE-08 - Operador OR

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Busca Avancada |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao OR jose
- **Saida Esperada:**
  - Docs com "joao" OU "jose"

---

### CN-BE-09 - Operador NOT

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Busca Avancada |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao NOT silva
- **Query:**
  ```json
  {
    "bool": {
      "must": [{"match": {"nome": "joao"}}],
      "must_not": [{"match": {"nome": "silva"}}]
    }
  }
  ```

---

### CN-BE-10 - Busca por campo especifico

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Busca Avancada |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=nome:joao
- **Query:**
  ```json
  {
    "match": {"nome": "joao"}
  }
  ```
- **Saida Esperada:**
  - Busca APENAS no campo "nome"

---

### CN-BE-11 - Busca com wildcard

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Busca Avancada |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?q=joa*
- **Query:**
  ```json
  {
    "wildcard": {"nome": "joa*"}
  }
  ```
- **Saida Esperada:**
  - Matches: joao, joana, joaquim, etc.

---

## Autocomplete

### CN-BE-12 - Sugestoes de nomes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Autocomplete |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search/suggest?q=joa&min_length=3
- **Processamento:**
  - Elasticsearch completion suggester
  - Filtro por tenant_id
- **Saida Esperada:**
  ```json
  {
    "suggestions": [
      {"text": "joao da silva santos", "score": 5},
      {"text": "joao carlos pereira", "score": 3},
      {"text": "joana maria oliveira", "score": 2}
    ]
  }
  ```

---

### CN-BE-13 - Autocomplete com min 3 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Autocomplete |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search/suggest?q=jo
- **Saida Esperada:**
  ```json
  {
    "suggestions": [],
    "message": "Minimo 3 caracteres"
  }
  ```

---

### CN-BE-14 - Autocomplete sem sugestoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Autocomplete |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Baixa |

- **Entrada:**
  - GET /api/search/suggest?q=xyz
- **Saida Esperada:**
  ```json
  {
    "suggestions": []
  }
  ```

---

### CN-BE-15 - Autocomplete com debounce

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Autocomplete |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Teste:**
  - Enviar 5 requests em 200ms
- **Saida Esperada:**
  - Apenas ultima request processada
  - Anteriores canceladas

---

## Ranqueamento

### CN-BE-16 - Relevancia por peso de campo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Ranqueamento |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?q=joao
- **Query com Boost:**
  ```json
  {
    "multi_match": {
      "query": "joao",
      "fields": ["nome^5", "conteudo_ocr^3", "numero_registro^4"]
    }
  }
  ```
- **Saida Esperada:**
  - Match em "nome" ranqueado mais alto que em "conteudo_ocr"

---

### CN-BE-17 - Boost por tipo prioritario

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Ranqueamento |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Query:**
  - Nascimentos recebem boost de 1.5
- **Saida Esperada:**
  - Certidoes de nascimento aparecem primeiro

---

### CN-BE-18 - Boost por recencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Ranqueamento |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Query:**
  - function_score com decay por data
- **Saida Esperada:**
  - Documentos de 2024 ranqueados mais alto que 2020

---

### CN-BE-19 - Score minimo para relevancia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Ranqueamento |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Query:**
  - min_score: 0.5
- **Saida Esperada:**
  - Resultados com score < 0.5 nao retornados

---

## Isolamento Multi-tenant

### CN-BE-20 - Busca retorna apenas docs do tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Setup:**
  - Tenant A: 100 docs
  - Tenant B: 50 docs
- **Entrada:**
  - Token do Tenant A
  - GET /api/search?q=*
- **Saida Esperada:**
  - total: 100 (apenas Tenant A)

---

### CN-BE-21 - Autocomplete isolado por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Setup:**
  - Tenant A tem "Joao Silva"
  - Tenant B tem "Joao Santos"
- **Entrada:**
  - Token Tenant A
  - GET /api/search/suggest?q=joao
- **Saida Esperada:**
  - Sugestoes apenas de Tenant A

---

### CN-BE-22 - Tentativa de acesso cross-tenant bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Setup:**
  - Doc UUID-123 pertence ao Tenant B
- **Entrada:**
  - Token Tenant A
  - GET /api/documents/UUID-123
- **Saida Esperada:**
  - HTTP 404 (nao 403, para nao revelar existencia)

---

### CN-BE-23 - Log de seguranca em tentativa cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Acao:**
  - Mesmo cenario CN-BE-22
- **Verificacao:**
  - SELECT * FROM security_logs WHERE event_type='CROSS_TENANT_ACCESS'
  - Log deve existir com severity='CRITICO'

---

## Performance

### CN-BE-24 - Busca simples responde em < 100ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao
- **Saida Esperada:**
  - took_ms < 100

---

### CN-BE-25 - Busca complexa responde em < 500ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=(joao OR jose) AND tipo:NASCIMENTO AND data:[2024-01-01 TO 2024-12-31]
- **Saida Esperada:**
  - took_ms < 500

---

### CN-BE-26 - Autocomplete responde em < 50ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search/suggest?q=joa
- **Saida Esperada:**
  - took_ms < 50

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Elasticsearch Feature |
|---------|-----|-----------|------------|----------------------|
| CN-BE-01 | UC01 | Happy Path | Critica | multi_match |
| CN-BE-07 | UC02 | Avancada | Alta | bool.must |
| CN-BE-12 | UC03 | Autocomplete | Alta | completion |
| CN-BE-16 | UC04 | Ranking | Critica | field boosting |
| CN-BE-20 | UC01 | Isolamento | Critica | filter.term |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios que Cobrem |
|------------------|---------------------|
| RN-030.1: Busca unificada | CN-BE-01, CN-BE-02, CN-BE-03 |
| RN-030.2: Operadores | CN-BE-07, CN-BE-08, CN-BE-09 |
| RN-030.3: Autocomplete | CN-BE-12, CN-BE-13, CN-BE-14 |
| RN-030.4: Ranqueamento | CN-BE-16, CN-BE-17, CN-BE-18 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
