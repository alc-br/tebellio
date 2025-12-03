# Cenarios de Teste E2E - RF030

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF030

---

## Resumo: 15 cenarios | Framework: Cypress

---

## Happy Path

### CN-E2E-01 - Busca completa e visualizacao

- **Fluxo:**
  1. Navegar para /busca
  2. Digitar "joao silva"
  3. Clicar em Buscar
  4. Verificar lista de resultados
  5. Clicar no primeiro resultado
  6. Verificar documento aberto

### CN-E2E-02 - Autocomplete e selecao

- **Fluxo:**
  1. Digitar "joa"
  2. Aguardar dropdown
  3. Clicar em sugestao
  4. Verificar busca executada

### CN-E2E-03 - Paginacao de resultados

- **Fluxo:**
  1. Buscar termo com 100+ resultados
  2. Verificar pagina 1 de 5
  3. Clicar em Proxima
  4. Verificar pagina 2 carregada

---

## Filtros

### CN-E2E-06 - Aplicar filtro por tipo

- **Fluxo:**
  1. Buscar "*"
  2. Abrir painel de filtros
  3. Selecionar "NASCIMENTO"
  4. Verificar apenas nascimentos na lista

### CN-E2E-07 - Combinar busca + filtro

- **Fluxo:**
  1. Buscar "joao"
  2. Filtrar por tipo "NASCIMENTO"
  3. Filtrar por data "2024"
  4. Verificar resultados combinados

---

## Performance

### CN-E2E-12 - Busca responde em < 3s

- **Fluxo:**
  1. Buscar "joao"
  2. Medir tempo ate lista aparecer
  3. Verificar < 3 segundos

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
