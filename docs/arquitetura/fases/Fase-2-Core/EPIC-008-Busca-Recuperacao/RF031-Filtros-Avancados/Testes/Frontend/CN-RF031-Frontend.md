# Cenarios de Teste Frontend - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF031 - Filtros Avancados
**UC Relacionado:** UC-RF031
**Tipo:** Frontend (UI Mockada com MSW)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Componente FilterPanel | 6 | CN-FE-01 a CN-FE-06 |
| Filtros de Tipo | 4 | CN-FE-07 a CN-FE-10 |
| Filtros de Data | 5 | CN-FE-11 a CN-FE-15 |
| Filtros Multiplos | 4 | CN-FE-16 a CN-FE-19 |
| MSW Mocks | 2 | CN-FE-20 a CN-FE-21 |
| **TOTAL** | **21** | - |

---

## Principio de Separacao Frontend

> **Frontend testa APENAS componentes React/UI.**
> API e mockada com MSW.
> Foco em renderizacao, interacao, estado de filtros.
> Sem Elasticsearch real.

---

## Componente FilterPanel

### CN-FE-01 - FilterPanel renderiza corretamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | FilterPanel |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Componente:** `<FilterPanel />`
- **Verificacoes:**
  - Painel de filtros visivel
  - Secoes de filtros presentes: Tipo, Data, Livro
  - Botao "Aplicar Filtros"
  - Botao "Limpar Filtros"

### CN-FE-02 - Expandir/colapsar secoes

- **Acao:** User clica em "Tipo de Documento"
- **Verificacao:** Secao expande/colapsa

### CN-FE-03 - Contador de filtros ativos

- **Acao:** User seleciona 3 filtros
- **Verificacao:** Badge mostra "3 filtros ativos"

### CN-FE-04 - Botao limpar remove todos

- **Acao:** User clica "Limpar Filtros"
- **Verificacao:** Todos checkboxes desmarcados

### CN-FE-05 - Aplicar filtros chama callback

- **Acao:** User clica "Aplicar Filtros"
- **Verificacao:** onFilterChange chamado com filtros

### CN-FE-06 - Loading state durante aplicacao

- **Acao:** isLoading = true
- **Verificacao:** Botao desabilitado, spinner visivel

---

## Filtros de Tipo

### CN-FE-07 - Selecionar tipo de documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Filtros de Tipo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Acao:** User marca checkbox "Nascimento"
- **Verificacao:** Checkbox marcado, filtro adicionado

### CN-FE-08 - Multiplos tipos selecionados

- **Acao:** User marca "Nascimento" e "Casamento"
- **Verificacao:** Ambos checkboxes marcados

### CN-FE-09 - Desmarcar tipo

- **Acao:** User desmarca checkbox
- **Verificacao:** Filtro removido

### CN-FE-10 - Contador de tipos selecionados

- **Acao:** User marca 2 tipos
- **Verificacao:** "Tipo (2)" no header da secao

---

## Filtros de Data

### CN-FE-11 - Selecionar periodo predefinido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Filtros de Data |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Acao:** User seleciona "Ultimo mes"
- **Verificacao:** Radio marcado, datas calculadas

### CN-FE-12 - Selecionar intervalo personalizado

- **Acao:** User seleciona "Personalizado"
- **Verificacao:** Date pickers aparecem

### CN-FE-13 - Validacao de datas

- **Acao:** User define data_fim < data_inicio
- **Verificacao:** Mensagem de erro exibida

### CN-FE-14 - Limpar filtro de data

- **Acao:** User clica "Limpar datas"
- **Verificacao:** Date pickers limpos

### CN-FE-15 - Periodos predefinidos

- **Verificacao:**
  - Ultimo mes
  - Ultimo ano
  - Este ano
  - Personalizado

---

## Filtros Multiplos

### CN-FE-16 - Combinar tipo + data

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Filtros Multiplos |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Acao:** User seleciona "Nascimento" + "Ultimo mes"
- **Verificacao:** Ambos filtros aplicados

### CN-FE-17 - Tags de filtros ativos

- **Acao:** User aplica filtros
- **Verificacao:** Tags visiveis: "Nascimento", "Ultimo mes"

### CN-FE-18 - Remover tag individual

- **Acao:** User clica X na tag
- **Verificacao:** Filtro removido, resultados atualizados

### CN-FE-19 - Filtros persistem na URL

- **Acao:** User aplica filtros
- **Verificacao:** URL atualizada: ?tipo=NASCIMENTO&periodo=ultimo_mes

---

## MSW Mocks

### CN-FE-20 - Mock de busca com filtros

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | MSW |
| **UC Relacionado** | - |
| **Prioridade** | Critica |

- **Mock:**
  ```typescript
  rest.get('/api/search', (req, res, ctx) => {
    const tipo = req.url.searchParams.get('tipo');
    return res(ctx.json({
      total: 150,
      items: mockItemsFiltered(tipo),
      filters_applied: { tipo: [tipo] }
    }));
  });
  ```

### CN-FE-21 - Mock de agregacoes

- **Mock:**
  ```typescript
  rest.get('/api/search/facets', (req, res, ctx) => {
    return res(ctx.json({
      facets: {
        tipo: { NASCIMENTO: 150, CASAMENTO: 100 },
        ano: { 2024: 200, 2023: 50 }
      }
    }));
  });
  ```

---

## Matriz de Rastreabilidade

| Cenario | Componente | UC | Prioridade |
|---------|-----------|-----|-----------|
| CN-FE-01 | FilterPanel | UC01 | Critica |
| CN-FE-07 | FilterPanel | UC01 | Critica |
| CN-FE-11 | DateFilter | UC03 | Alta |
| CN-FE-16 | FilterPanel | UC02 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
