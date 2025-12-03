# Cenarios de Teste Frontend - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF030 - Busca Unificada (Google-like)
**UC Relacionado:** UC-RF030
**Tipo:** Frontend (UI Mockada com MSW)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Componente SearchBox | 6 | CN-FE-01 a CN-FE-06 |
| Autocomplete | 5 | CN-FE-07 a CN-FE-11 |
| Lista de Resultados | 6 | CN-FE-12 a CN-FE-17 |
| Paginacao | 3 | CN-FE-18 a CN-FE-20 |
| MSW Mocks | 2 | CN-FE-21 a CN-FE-22 |
| **TOTAL** | **22** | - |

---

## Principio de Separacao Frontend

> **Frontend testa APENAS componentes React/UI.**
> API e mockada com MSW.
> Foco em renderizacao, interacao, estado.
> Sem Elasticsearch real.

---

## Componente SearchBox

### CN-FE-01 - SearchBox renderiza corretamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | SearchBox |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Componente:** `<SearchBox />`
- **Verificacoes:**
  - Input de busca visivel
  - Placeholder correto
  - Botao "Buscar" presente
  - Icon de lupa visivel

### CN-FE-02 - Usuario digita no campo

- **Acao:** User digita "joao silva"
- **Verificacao:** Valor do input atualizado

### CN-FE-03 - Submit por Enter

- **Acao:** User pressiona Enter
- **Verificacao:** onSearch chamado com query

### CN-FE-04 - Submit por botao

- **Acao:** User clica em "Buscar"
- **Verificacao:** onSearch chamado

### CN-FE-05 - Botao limpar funciona

- **Acao:** User clica no X
- **Verificacao:** Input vazio

### CN-FE-06 - Loading state durante busca

- **Acao:** onSearch em andamento
- **Verificacao:** Spinner visivel, botao desabilitado

---

## Autocomplete

### CN-FE-07 - Dropdown de sugestoes aparece

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Autocomplete |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Setup:** MSW retorna 3 sugestoes
- **Acao:** User digita "joa"
- **Verificacao:** Dropdown com 3 items visivel

### CN-FE-08 - Navegar sugestoes com teclado

- **Acao:** User pressiona ArrowDown 2x
- **Verificacao:** 2a sugestao destacada

### CN-FE-09 - Selecionar sugestao com Enter

- **Acao:** User navega e pressiona Enter
- **Verificacao:** Input preenchido, busca executada

### CN-FE-10 - Selecionar sugestao com click

- **Acao:** User clica em sugestao
- **Verificacao:** Input preenchido

### CN-FE-11 - Fechar dropdown com Esc

- **Acao:** User pressiona Esc
- **Verificacao:** Dropdown oculto

---

## Lista de Resultados

### CN-FE-12 - Lista renderiza resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Resultados |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Setup:** MSW retorna 5 docs
- **Verificacao:** 5 cards visiveis

### CN-FE-13 - Card exibe dados corretos

- **Verificacao:**
  - Numero do documento
  - Tipo
  - Nome destacado (highlight)
  - Data
  - Livro/pagina

### CN-FE-14 - Highlight nos termos buscados

- **Query:** "joao"
- **Verificacao:** `<em>joao</em>` no nome

### CN-FE-15 - Click no card abre documento

- **Acao:** User clica no card
- **Verificacao:** navigate(`/documento/${id}`) chamado

### CN-FE-16 - Mensagem quando sem resultados

- **Setup:** MSW retorna total: 0
- **Verificacao:** "Nenhum resultado encontrado" visivel

### CN-FE-17 - Loading state na lista

- **Setup:** isLoading = true
- **Verificacao:** Skeletons visiveis

---

## Paginacao

### CN-FE-18 - Controles de paginacao visiveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Paginacao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Setup:** total: 100, page: 1
- **Verificacao:**
  - "Pagina 1 de 5"
  - Botao "Proxima" habilitado
  - Botao "Anterior" desabilitado

### CN-FE-19 - Click em Proxima

- **Acao:** User clica em "Proxima"
- **Verificacao:** onPageChange(2) chamado

### CN-FE-20 - Ultima pagina desabilita Proxima

- **Setup:** page: 5, totalPages: 5
- **Verificacao:** Botao "Proxima" desabilitado

---

## MSW Mocks

### CN-FE-21 - Mock de busca funciona

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | MSW |
| **UC Relacionado** | - |
| **Prioridade** | Critica |

- **Mock:**
  ```typescript
  rest.get('/api/search', (req, res, ctx) => {
    return res(ctx.json({
      total: 5,
      items: mockItems
    }));
  });
  ```
- **Verificacao:** Componente recebe dados mockados

### CN-FE-22 - Mock de autocomplete funciona

- **Mock:**
  ```typescript
  rest.get('/api/search/suggest', (req, res, ctx) => {
    return res(ctx.json({
      suggestions: [{ text: 'joao' }]
    }));
  });
  ```

---

## Matriz de Rastreabilidade

| Cenario | Componente | UC | Prioridade |
|---------|-----------|-----|-----------|
| CN-FE-01 | SearchBox | UC01 | Critica |
| CN-FE-07 | Autocomplete | UC03 | Alta |
| CN-FE-12 | ResultsList | UC04 | Critica |
| CN-FE-18 | Pagination | UC04 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
