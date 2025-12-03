# Cenarios de Teste Frontend - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032 - Busca por Intervalo de Paginas

---

## Resumo: 18 cenarios | Framework: Vitest + RTL + MSW

---

## Componente PageRangeFilter

### CN-FE-01 - Renderiza corretamente
- Input "Livro"
- Input "Pagina Inicial"
- Input "Pagina Final"
- Botao "Buscar"

### CN-FE-02 - Busca por pagina exata
- User digita livro: "A-001"
- User digita pagina: "125"
- User clica "Buscar"
- Verificar resultados da pagina 125

### CN-FE-03 - Busca por intervalo
- User define livro: "A-001"
- User define inicio: "100"
- User define fim: "150"
- Verificar resultados do intervalo

### CN-FE-04 - Validacao inicio > fim
- User define inicio: "150"
- User define fim: "100"
- Verificar erro: "Pagina inicial deve ser menor"

### CN-FE-05 - Validacao livro obrigatorio
- User define apenas pagina
- Verificar erro: "Livro e obrigatorio"

### CN-FE-06 - Autocomplete de livros
- User digita "A"
- Verificar dropdown com "A-001", "A-002"

### CN-FE-07 - Limpar filtro de pagina
- User clica "Limpar"
- Verificar inputs vazios

---

## Resultados com Pagina

### CN-FE-08 - Exibir livro e pagina nos resultados
- Verificar card mostra "Livro A-001, Pagina 125"

### CN-FE-09 - Highlight de pagina
- Pagina buscada destacada nos resultados

### CN-FE-10 - Ordenacao por pagina
- Resultados ordenados por pagina crescente

---

## MSW Mocks

### CN-FE-11 - Mock de busca por pagina

```typescript
rest.get('/api/search', (req, res, ctx) => {
  const livro = req.url.searchParams.get('livro');
  const pagina = req.url.searchParams.get('pagina');
  return res(ctx.json({
    total: 1,
    items: mockItemsByPage(livro, pagina)
  }));
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
