# Cenarios de Teste Backend - RF032

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF032 - Busca por Intervalo de Paginas
**UC Relacionado:** UC-RF032
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path | 5 | CN-BE-01 a CN-BE-05 |
| Intervalos Complexos | 4 | CN-BE-06 a CN-BE-09 |
| Validacoes | 4 | CN-BE-10 a CN-BE-13 |
| Combinacao com Filtros | 3 | CN-BE-14 a CN-BE-16 |
| Isolamento Multi-tenant | 2 | CN-BE-17 a CN-BE-18 |
| Performance | 2 | CN-BE-19 a CN-BE-20 |
| **TOTAL** | **20** | - |

---

## Principio de Separacao Backend

> **Backend testa APENAS a API e Elasticsearch.**
> Foco em queries de range de paginas, validacoes.
> Usa banco real + Elasticsearch.
> Frontend nao e testado aqui.

---

## Happy Path

### CN-BE-01 - Busca por pagina exata

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:**
  - Elasticsearch com dados indexados
  - Usuario autenticado
- **Entrada:**
  - GET /api/search?livro=A-001&pagina=125
- **Processamento:**
  - Query Elasticsearch:
  ```json
  {
    "bool": {
      "must": [
        {"term": {"livro": "A-001"}},
        {"term": {"pagina": 125}}
      ]
    }
  }
  ```
- **Saida Esperada:**
  ```json
  {
    "total": 1,
    "items": [
      {
        "id": "uuid-1",
        "livro": "A-001",
        "pagina": 125,
        "numero": "12345"
      }
    ]
  }
  ```

---

### CN-BE-02 - Busca por intervalo de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=100&pagina_fim=150
- **Query:**
  ```json
  {
    "bool": {
      "must": [
        {"term": {"livro": "A-001"}},
        {"range": {"pagina": {"gte": 100, "lte": 150}}}
      ]
    }
  }
  ```
- **Saida Esperada:**
  - Apenas documentos do livro A-001
  - Paginas entre 100 e 150

---

### CN-BE-03 - Busca todas paginas de um livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001
- **Saida Esperada:**
  - Todas paginas do livro A-001

---

### CN-BE-04 - Ordenacao por pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&sort=pagina&order=asc
- **Saida Esperada:**
  - Resultados ordenados por pagina ASC

---

### CN-BE-05 - Multiplos livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=A-001,A-002&pagina_inicio=100&pagina_fim=150
- **Saida Esperada:**
  - Documentos de A-001 e A-002
  - Paginas entre 100 e 150

---

## Intervalos Complexos

### CN-BE-06 - Intervalo grande (500 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Intervalos Complexos |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=1&pagina_fim=500
- **Saida Esperada:**
  - Todas paginas de 1 a 500

---

### CN-BE-07 - Pagina inicial > pagina final

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Intervalos Complexos |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=150&pagina_fim=100
- **Saida Esperada:**
  - HTTP 400 Bad Request
  - Erro: "pagina_inicio deve ser menor que pagina_fim"

---

### CN-BE-08 - Intervalo sem resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Intervalos Complexos |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=9000&pagina_fim=9999
- **Saida Esperada:**
  ```json
  {
    "total": 0,
    "items": []
  }
  ```

---

### CN-BE-09 - Apenas pagina inicio (ate o fim)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Intervalos Complexos |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=100
- **Saida Esperada:**
  - Todas paginas >= 100

---

## Validacoes

### CN-BE-10 - Livro obrigatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Validacoes |
| **UC Relacionado** | - |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?pagina=100
- **Saida Esperada:**
  - HTTP 400 Bad Request
  - Erro: "livro e obrigatorio ao buscar por pagina"

---

### CN-BE-11 - Pagina deve ser numero positivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Validacoes |
| **UC Relacionado** | - |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina=-5
- **Saida Esperada:**
  - HTTP 400 Bad Request
  - Erro: "pagina deve ser maior que 0"

---

### CN-BE-12 - Formato de livro invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Validacoes |
| **UC Relacionado** | - |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=INVALID&pagina=100
- **Saida Esperada:**
  - HTTP 400 Bad Request
  - Erro: "formato de livro invalido"

---

### CN-BE-13 - Limite de intervalo (max 1000 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Validacoes |
| **UC Relacionado** | - |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=1&pagina_fim=1001
- **Saida Esperada:**
  - HTTP 400 Bad Request
  - Erro: "intervalo maximo: 1000 paginas"

---

## Combinacao com Filtros

### CN-BE-14 - Pagina + tipo de documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Combinacao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=100&pagina_fim=150&tipo=NASCIMENTO

---

### CN-BE-15 - Pagina + busca textual

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Combinacao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?q=joao&livro=A-001&pagina_inicio=100&pagina_fim=150

---

### CN-BE-16 - Pagina + data

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Combinacao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=100&data_inicio=2024-01-01

---

## Isolamento Multi-tenant

### CN-BE-17 - Busca isolada por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Setup:**
  - Tenant A: Livro A-001
  - Tenant B: Livro A-001 (diferente)
- **Verificacao:**
  - Cada tenant ve apenas seus livros

---

### CN-BE-18 - Tentativa cross-tenant bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Saida Esperada:**
  - Nenhum vazamento de dados

---

## Performance

### CN-BE-19 - Busca exata < 50ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina=125
- **Saida Esperada:**
  - took_ms < 50

---

### CN-BE-20 - Intervalo grande < 200ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001&pagina_inicio=1&pagina_fim=500
- **Saida Esperada:**
  - took_ms < 200

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Feature |
|---------|-----|-----------|------------|---------|
| CN-BE-01 | UC01 | Happy Path | Critica | term filter |
| CN-BE-02 | UC01 | Happy Path | Critica | range filter |
| CN-BE-07 | UC01-FA01 | Validacao | Alta | input validation |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
