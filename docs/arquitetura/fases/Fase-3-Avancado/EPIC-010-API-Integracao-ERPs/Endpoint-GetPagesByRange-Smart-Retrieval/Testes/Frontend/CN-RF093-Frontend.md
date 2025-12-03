# Cenarios de Teste Frontend - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**UC Relacionado:** UC-RF093
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 6 | CN-FE-09 a CN-FE-14 |
| Borda (Comportamento Limite) | 4 | CN-FE-15 a CN-FE-18 |
| Acessibilidade | 3 | CN-FE-19 a CN-FE-21 |
| **TOTAL** | **21** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas com MSW).

---

## Foco do Teste Frontend

**Scroll infinito mockado, placeholders, cache client-side**

---

## Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Renderizacao do componente principal

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado, componente montado
- **Dados de Entrada:** API mockada (MSW) retorna dados validos
- **Acao:** Renderizar componente
- **Resultado Esperado:**
  - Componente renderizado sem erros
  - Elementos principais visiveis
  - Estados iniciais corretos
  - Loading state funciona

---

#### CN-FE-02 - Estado de loading durante requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Componente montado
- **Dados de Entrada:** MSW com delay de 1s
- **Acao:** Executar acao que dispara requisicao
- **Resultado Esperado:**
  - Skeleton loader ou spinner visivel
  - Botoes desabilitados durante loading
  - Transicao suave para conteudo
  - Loading state gerenciado corretamente

---

#### CN-FE-03 a CN-FE-08 - [Estados visuais adicionais]

_Cenarios cobrindo diferentes estados da UI: sucesso, vazio, interacoes, etc._

---

## Cenarios Negativos (Erros de UI)

#### CN-FE-09 - Exibicao de erro da API

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna erro
- **Dados de Entrada:** MSW retorna HTTP 400 com mensagem de erro
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast ou modal de erro aparece
  - Mensagem descritiva exibida
  - Estado da UI revertido
  - Usuario pode tentar novamente

---

#### CN-FE-10 a CN-FE-14 - [Cenarios de erro adicionais]

_Cenarios cobrindo timeout, 403, 404, 500, etc._

---

## Cenarios de Borda

#### CN-FE-15 - Multiplos cliques no botao de acao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario ou acao disponivel
- **Dados de Entrada:** Multiplos clicks rapidos
- **Acao:** Clicar 5 vezes seguidas
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce/throttle funciona
  - UI responsiva

---

## Cenarios de Acessibilidade

#### CN-FE-19 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada** Navegacao via Tab/Enter/Esc
- **Acao:** Navegar usando apenas teclado
- **Resultado Esperado:**
  - Ordem de tabulacao logica
  - Foco visivel em cada elemento
  - Atalhos de teclado funcionam
  - Escape fecha modals

---

#### CN-FE-20 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Elementos tem aria-label adequados
  - Erros tem aria-live="polite"
  - Botoes tem aria-label descritivo
  - Estrutura semantica correta

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Framework Sugerido |
|---------|-----|-----------|-------------------|
| CN-FE-01 | UC01 | Positivo | Jest + React Testing Library + MSW |
| CN-FE-02 | UC01 | Positivo | Jest + React Testing Library + MSW |
| CN-FE-09 | UC01 | Negativo | Jest + React Testing Library + MSW |
| CN-FE-19 | UC01 | Acessibilidade | Jest + jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
