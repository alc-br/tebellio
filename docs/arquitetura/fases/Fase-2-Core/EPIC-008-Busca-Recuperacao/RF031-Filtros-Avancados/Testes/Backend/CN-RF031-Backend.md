# Cenarios de Teste Backend - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF031 - Filtros Avancados
**UC Relacionado:** UC-RF031
**Tipo:** Backend (API + Elasticsearch)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path | 6 | CN-BE-01 a CN-BE-06 |
| Filtros Combinados | 5 | CN-BE-07 a CN-BE-11 |
| Filtros de Data | 4 | CN-BE-12 a CN-BE-15 |
| Filtros Avancados | 4 | CN-BE-16 a CN-BE-19 |
| Isolamento Multi-tenant | 3 | CN-BE-20 a CN-BE-22 |
| Performance | 2 | CN-BE-23 a CN-BE-24 |
| **TOTAL** | **24** | - |

---

## Principio de Separacao Backend

> **Backend testa APENAS a API e Elasticsearch.**
> Foco em filtros, queries complexas, agregacoes.
> Usa banco real + Elasticsearch.
> Frontend nao e testado aqui.

---

## Happy Path

### CN-BE-01 - Filtro por tipo de documento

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
  - GET /api/search?tipo=NASCIMENTO
  - Header: Authorization: Bearer {token}
- **Processamento:**
  - Query Elasticsearch com filtro term
  - Filtro WHERE tenant_id = {do_token}
- **Saida Esperada:**
  ```json
  {
    "total": 150,
    "items": [
      {
        "id": "uuid-1",
        "tipo": "NASCIMENTO",
        "nome": "Joao da Silva Santos",
        "numero": "12345"
      }
    ],
    "filters_applied": {
      "tipo": ["NASCIMENTO"]
    }
  }
  ```

---

### CN-BE-02 - Filtro por intervalo de datas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?data_inicio=2024-01-01&data_fim=2024-12-31
- **Query:**
  ```json
  {
    "range": {
      "data_registro": {
        "gte": "2024-01-01",
        "lte": "2024-12-31"
      }
    }
  }
  ```
- **Saida Esperada:**
  - Apenas documentos de 2024

---

### CN-BE-03 - Filtro por livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?livro=A-001
- **Saida Esperada:**
  - Apenas documentos do livro A-001

---

### CN-BE-04 - Filtro por competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?competencia=CIVIL
- **Saida Esperada:**
  - Apenas documentos da competencia CIVIL

---

### CN-BE-05 - Filtro multiplo (tipo + data)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO&data_inicio=2024-01-01&data_fim=2024-12-31
- **Query:**
  ```json
  {
    "bool": {
      "must": [
        {"term": {"tipo": "NASCIMENTO"}},
        {"range": {"data_registro": {"gte": "2024-01-01", "lte": "2024-12-31"}}}
      ]
    }
  }
  ```

---

### CN-BE-06 - Limpar filtros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search (sem parametros de filtro)
- **Saida Esperada:**
  - Todos documentos (paginados)
  - Sem filtros aplicados

---

## Filtros Combinados

### CN-BE-07 - Multiplos tipos (OR)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Filtros Combinados |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO,CASAMENTO
- **Query:**
  ```json
  {
    "terms": {
      "tipo": ["NASCIMENTO", "CASAMENTO"]
    }
  }
  ```

---

### CN-BE-08 - Tipo + Livro + Data

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Filtros Combinados |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO&livro=A-001&ano=2024

---

### CN-BE-09 - Serie + Competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Filtros Combinados |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?serie=SEDE&competencia=CIVIL

---

### CN-BE-10 - Todos filtros possiveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Filtros Combinados |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO&livro=A-001&data_inicio=2024-01-01&data_fim=2024-12-31&competencia=CIVIL&serie=SEDE

---

### CN-BE-11 - Filtros + busca textual

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Filtros Combinados |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Entrada:**
  - GET /api/search?q=joao&tipo=NASCIMENTO&ano=2024

---

## Filtros de Data

### CN-BE-12 - Data exata

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Filtros de Data |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search?data=2024-01-15

---

### CN-BE-13 - Ultimo mes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Filtros de Data |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?periodo=ultimo_mes
- **Processamento:**
  - Sistema calcula data_inicio = hoje - 30 dias

---

### CN-BE-14 - Ultimo ano

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Filtros de Data |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?periodo=ultimo_ano

---

### CN-BE-15 - Intervalo personalizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Filtros de Data |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?data_inicio=2024-03-15&data_fim=2024-06-20

---

## Filtros Avancados

### CN-BE-16 - Agregacao por tipo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Filtros Avancados |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search/aggregations?field=tipo
- **Saida Esperada:**
  ```json
  {
    "aggregations": {
      "tipo": {
        "NASCIMENTO": 150,
        "CASAMENTO": 80,
        "OBITO": 45
      }
    }
  }
  ```

---

### CN-BE-17 - Agregacao por ano

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Filtros Avancados |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Entrada:**
  - GET /api/search/aggregations?field=ano

---

### CN-BE-18 - Facetas multiplas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Filtros Avancados |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search/facets
- **Saida Esperada:**
  - Contagens para tipo, ano, livro, competencia

---

### CN-BE-19 - Histograma de datas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Filtros Avancados |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Query:**
  - date_histogram por mes

---

## Isolamento Multi-tenant

### CN-BE-20 - Filtros isolados por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Setup:**
  - Tenant A: 100 nascimentos
  - Tenant B: 50 nascimentos
- **Entrada:**
  - Token Tenant A
  - GET /api/search?tipo=NASCIMENTO
- **Saida Esperada:**
  - total: 100 (apenas Tenant A)

---

### CN-BE-21 - Agregacoes isoladas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Verificacao:**
  - Agregacoes mostram apenas dados do tenant

---

### CN-BE-22 - Tentativa cross-tenant bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Isolamento |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Saida Esperada:**
  - Nenhum dado de outro tenant vazado

---

## Performance

### CN-BE-23 - Filtros simples < 100ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO
- **Saida Esperada:**
  - took_ms < 100

---

### CN-BE-24 - Filtros complexos < 300ms

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Entrada:**
  - GET /api/search?tipo=NASCIMENTO,CASAMENTO&ano=2024&livro=A-001
- **Saida Esperada:**
  - took_ms < 300

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Elasticsearch Feature |
|---------|-----|-----------|------------|----------------------|
| CN-BE-01 | UC01 | Happy Path | Critica | term filter |
| CN-BE-02 | UC01 | Happy Path | Critica | range filter |
| CN-BE-07 | UC02 | Combinados | Alta | terms filter |
| CN-BE-16 | UC04 | Avancados | Alta | aggregations |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios que Cobrem |
|------------------|---------------------|
| RN-031.1: Filtros basicos | CN-BE-01, CN-BE-02, CN-BE-03 |
| RN-031.2: Filtros combinados | CN-BE-07, CN-BE-08, CN-BE-09 |
| RN-031.3: Agregacoes | CN-BE-16, CN-BE-17, CN-BE-18 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
