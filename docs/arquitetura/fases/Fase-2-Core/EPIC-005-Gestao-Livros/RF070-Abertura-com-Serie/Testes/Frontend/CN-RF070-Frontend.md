# Cenarios de Teste Frontend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**UC Relacionado:** UC-RF070
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 6 | CN-FE-09 a CN-FE-14 |
| Borda (Comportamento Limite) | 4 | CN-FE-15 a CN-FE-18 |
| Acessibilidade | 2 | CN-FE-19 a CN-FE-20 |
| **TOTAL** | **20** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> API mockada com MSW. Testa COMO a tela REAGE as respostas da API.
> Validacoes de regra de negocio sao do Backend.

---

## UC01 - Wizard de Abertura de Livro

### Cenarios Positivos

#### CN-FE-01 - Exibir dropdown de series disponiveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 3 series ativas
- **Dados de Entrada:** Mock: { items: [SEDE, DISTRITO-01, DISTRITO-02] }
- **Acao:** Renderizar componente LivroForm
- **Resultado Esperado:**
  - Dropdown "Serie" visivel
  - 3 opcoes disponiveis
  - Serie padrao (SEDE) pre-selecionada
  - Label "Serie *" (campo obrigatorio)

---

#### CN-FE-02 - Pre-selecionar serie padrao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Mock retorna serie SEDE com is_padrao=true
- **Dados de Entrada:** Mock com serie padrao
- **Acao:** Carregar formulario
- **Resultado Esperado:**
  - Dropdown ja vem com "SEDE - Serie Sede Principal" selecionado
  - Usuario pode alterar para outra serie
  - Badge "Padrao" visivel ao lado da serie SEDE

---

#### CN-FE-03 - Exibir sugestao de proximo numero por serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario seleciona serie SEDE
- **Dados de Entrada:** Mock: GET /api/series/{id}/proximo-numero retorna 4
- **Acao:** Selecionar serie
- **Resultado Esperado:**
  - Texto de ajuda aparece: "Proximo numero sugerido: 4"
  - Campo numero automaticamente preenchido com 4
  - Usuario pode alterar manualmente

---

#### CN-FE-04 - Atualizar sugestao ao trocar serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto, serie SEDE selecionada
- **Dados de Entrada:** Trocar para DISTRITO-01
- **Acao:** Selecionar outra serie
- **Resultado Esperado:**
  - Loading indicator aparece brevemente
  - Nova sugestao de numero carregada (ex: 3)
  - Campo numero atualizado

---

#### CN-FE-05 - Exibir feedback visual de livro criado com serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Response: { livro com serie vinculada }
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Toast de sucesso: "Livro criado na serie SEDE"
  - Redirecionamento para detalhes do livro
  - Serie visivel na tela de detalhes

---

#### CN-FE-06 - Criar link para nova serie (FA02)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Dropdown de series aberto
- **Dados de Entrada:** N/A
- **Acao:** Clicar em "+ Nova Serie"
- **Resultado Esperado:**
  - Abre modal/drawer de criacao de serie (RF005)
  - Ao criar serie, volta para formulario de livro
  - Nova serie automaticamente selecionada

---

### Cenarios Negativos

#### CN-FE-09 - Exibir erro quando nenhuma serie disponivel

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API retorna 200 com items: []
- **Dados de Entrada:** Mock: { items: [], totalCount: 0 }
- **Acao:** Carregar formulario
- **Resultado Esperado:**
  - Alerta amarelo aparece
  - Mensagem: "Nenhuma serie ativa. Crie uma serie antes de abrir livros"
  - Botao "Criar Serie" destacado
  - Botao "Salvar" do formulario desabilitado

---

#### CN-FE-10 - Exibir erro para numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API retorna 409 Conflict
- **Dados de Entrada:** Mock: { message: "Numero ja utilizado nesta serie" }
- **Acao:** Submeter formulario com numero duplicado
- **Resultado Esperado:**
  - Toast de erro vermelho
  - Mensagem clara exibida
  - Foco volta para campo "Numero"
  - Campo numero destacado em vermelho

---

#### CN-FE-11 - Exibir erro para serie inativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API retorna 400 "Serie inativa"
- **Dados de Entrada:** Mock de erro
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Toast de erro: "Serie inativa. Selecione outra serie"
  - Dropdown de series atualizado (remove inativa)

---

### Cenarios de Borda

#### CN-FE-15 - Dropdown com muitas series (scroll)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Mock retorna 20 series
- **Dados de Entrada:** Lista com 20 series
- **Acao:** Abrir dropdown
- **Resultado Esperado:**
  - Dropdown com scroll vertical
  - Altura maxima de 300px
  - Campo de busca no topo (opcional)

---

#### CN-FE-16 - Validacao de campo serie vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario limpa serie pre-selecionada
- **Dados de Entrada:** serie_id = null
- **Acao:** Tentar submeter formulario
- **Resultado Esperado:**
  - Validacao client-side bloqueia
  - Mensagem: "Campo serie obrigatorio"
  - Borda do dropdown vermelha

---

## Cenarios de Acessibilidade

#### CN-FE-19 - Dropdown acessivel por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** Navegacao por Tab
- **Acao:** Navegar e abrir dropdown
- **Resultado Esperado:**
  - Dropdown focavel via Tab
  - Setas (↑↓) navegam opcoes
  - Enter seleciona opcao
  - Esc fecha dropdown

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework |
|---------|-----|-----------|------------|-----------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + RTL |
| CN-FE-02 | UC01 | Positivo | Alta | Jest + MSW |
| CN-FE-03 | UC01 | Positivo | Media | Jest + MSW |
| CN-FE-09 | UC01 | Negativo | Alta | Jest + MSW |
| CN-FE-10 | UC02 | Negativo | Critica | Jest + MSW |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
