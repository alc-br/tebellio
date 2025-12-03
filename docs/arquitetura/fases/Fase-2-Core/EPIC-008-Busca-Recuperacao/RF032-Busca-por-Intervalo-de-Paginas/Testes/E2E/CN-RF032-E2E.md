# Cenarios de Teste E2E - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032

---

## Resumo: 10 cenarios | Framework: Cypress

---

## Happy Path

### CN-E2E-01 - Busca por livro e pagina exata
1. Navegar para /busca
2. Abrir filtro "Livro e Pagina"
3. Digitar livro: "A-001"
4. Digitar pagina: "125"
5. Clicar "Buscar"
6. Verificar resultado da pagina 125

### CN-E2E-02 - Busca por intervalo de paginas
1. Definir livro: "A-001"
2. Definir intervalo: 100 a 150
3. Clicar "Buscar"
4. Verificar 51 resultados
5. Verificar ordenacao por pagina

### CN-E2E-03 - Autocomplete de livros
1. Clicar no campo "Livro"
2. Digitar "A"
3. Verificar dropdown com opcoes
4. Selecionar "A-001"

---

## Validacoes

### CN-E2E-04 - Erro quando inicio > fim
1. Definir inicio: 150
2. Definir fim: 100
3. Clicar "Buscar"
4. Verificar mensagem de erro

### CN-E2E-05 - Erro quando livro vazio
1. Definir apenas pagina: 125
2. Clicar "Buscar"
3. Verificar mensagem: "Livro e obrigatorio"

---

## Combinacoes

### CN-E2E-06 - Pagina + tipo de documento
1. Definir livro: "A-001"
2. Definir intervalo: 100-150
3. Aplicar filtro tipo: "NASCIMENTO"
4. Verificar resultados combinados

---

## Performance

### CN-E2E-07 - Busca por pagina < 2s
1. Buscar livro e pagina
2. Medir tempo ate resultados
3. Verificar < 2 segundos

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
