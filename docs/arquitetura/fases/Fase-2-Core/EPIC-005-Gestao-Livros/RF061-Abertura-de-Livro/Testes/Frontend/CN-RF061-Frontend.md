# Cenarios de Teste Frontend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**UC Relacionado:** UC-RF061
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 7 | CN-FE-09 a CN-FE-15 |
| Borda (Comportamento Limite) | 4 | CN-FE-16 a CN-FE-19 |
| Acessibilidade | 3 | CN-FE-20 a CN-FE-22 |
| **TOTAL** | **22** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual com API MOCKADA (MSW).**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API.

---

## UC02 - Wizard de Abertura de Livro

### Cenarios Positivos

#### CN-FE-01 - Exibicao inicial do wizard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com permissao de abertura
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente WizardAberturaLivro
- **Resultado Esperado:**
  - Steps do wizard visiveis (1. Tipo, 2. Serie, 3. Configuracoes)
  - Step 1 ativo
  - Botao "Proximo" habilitado
  - Lista de tipos carregada (mockada)

---

#### CN-FE-02 - Selecao de tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Wizard aberto, step 1
- **Dados de Entrada:** Click em "Livro A"
- **Acao:** Selecionar tipo
- **Resultado Esperado:**
  - Tipo "Livro A" destacado
  - Badge com codigo "A" visivel
  - Descricao do tipo exibida
  - Botao "Proximo" permanece habilitado

---

#### CN-FE-03 - Sugestao de numero automatico

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo e serie selecionados
- **Dados de Entrada:** API mock retorna ultimo numero = 025
- **Acao:** Carregar step 3 (Configuracoes)
- **Resultado Esperado:**
  - Campo numero preenchido com "26"
  - Label indica "Numero sugerido"
  - Input editavel (permite alteracao)
  - Helper text: "Ultimo livro: 025"

---

#### CN-FE-04 - Selecao de paginacao FRENTE_VERSO

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Step 3 configuracoes
- **Dados de Entrada:** Click em toggle FRENTE_VERSO
- **Acao:** Alternar paginacao
- **Resultado Esperado:**
  - Radio button FRENTE_VERSO selecionado
  - Preview visual atualizado (folha com frente e verso)
  - Helper text: "1 folha = 2 paginas"

---

#### CN-FE-05 - Loading durante criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario completo, API com delay
- **Dados de Entrada:** Click em "Criar Livro"
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Botao "Criar Livro" desabilitado
  - Spinner visivel no botao
  - Texto muda para "Criando..."
  - Steps do wizard bloqueados

---

#### CN-FE-06 - Feedback de sucesso e redirecionamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mock retorna 201 Created
- **Dados de Entrada:** Response com livro criado
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Toast de sucesso: "Livro 26 criado com sucesso"
  - Icone de check verde visivel
  - Redirecionamento para /livros/{id} apos 2s
  - Wizard fecha

---

### Cenarios Negativos

#### CN-FE-09 - Erro de numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mock retorna 409 Conflict
- **Dados de Entrada:** Response: { message: "Numero ja utilizado" }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Toast de erro vermelho
  - Mensagem "Numero ja utilizado nesta serie"
  - Foco retorna para campo numero
  - Campo numero destacado em vermelho
  - Wizard permanece aberto

---

#### CN-FE-10 - Erro de livro anterior aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mock retorna 409 com mensagem especifica
- **Dados de Entrada:** Response: { message: "Feche o livro anterior (025)..." }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Modal de alerta especial
  - Mensagem completa exibida
  - Link "Ver livro 025" clicavel
  - Botao "Entendi" fecha modal
  - Wizard permanece aberto

---

#### CN-FE-11 - Validacao de numero menor que ultimo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Ultimo numero = 025
- **Dados de Entrada:** Usuario digita "020"
- **Acao:** Blur no campo numero
- **Resultado Esperado:**
  - Borda vermelha no campo
  - Mensagem de erro abaixo: "Numero deve ser maior que 025"
  - Botao "Criar Livro" desabilitado
  - Helper text em vermelho

---

#### CN-FE-12 - Timeout de requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** API mock simula timeout (30s)
- **Dados de Entrada:** N/A
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Spinner permanece visivel
  - Apos timeout: Toast de erro
  - Mensagem "Servidor nao respondeu"
  - Botao "Tentar novamente" aparece
  - Wizard permanece aberto

---

## UC01 - Listagem de Livros

#### CN-FE-07 - Exibicao de cards de livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mock retorna lista de livros
- **Dados de Entrada:** 5 livros mockados
- **Acao:** Renderizar ListagemLivros
- **Resultado Esperado:**
  - 5 cards visiveis
  - Cada card exibe: numero, tipo, status, folhas
  - Badge de status colorido (Verde=ABERTO, Cinza=ENCERRADO)
  - Botao "Ver detalhes" em cada card

---

#### CN-FE-08 - Filtro por status

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Click em filtro "ABERTO"
- **Acao:** Aplicar filtro
- **Resultado Esperado:**
  - API chamada com query param ?status=ABERTO
  - Loading spinner durante filtragem
  - Lista atualizada mostra apenas livros ABERTOS
  - Contador atualizado "X livros encontrados"

---

## UC03 - Visualizacao de Livro

#### CN-FE-13 - Exibicao de detalhes completos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mock retorna dados do livro
- **Dados de Entrada:** Livro mockado com estatisticas
- **Acao:** Renderizar DetalhesLivro
- **Resultado Esperado:**
  - Header com numero e tipo
  - Badge de status
  - Abas: Geral, Estatisticas, Atos, Termos
  - Aba Geral ativa por padrao
  - Todos os campos preenchidos e formatados

---

## Cenarios de Borda

#### CN-FE-16 - Limite de caracteres em observacoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Campo observacoes focado
- **Dados de Entrada:** Digitacao de 500 caracteres
- **Acao:** Digitar ate o limite
- **Resultado Esperado:**
  - Contador de caracteres visivel: "500/500"
  - Cor vermelha quando atingir limite
  - Input bloqueia apos 500 caracteres
  - Helper text: "Limite atingido"

---

#### CN-FE-17 - Multiplos clicks no botao "Criar Livro"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido
- **Dados de Entrada:** 5 clicks rapidos
- **Acao:** Clicar repetidamente
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce funciona corretamente

---

## Cenarios de Acessibilidade

#### CN-FE-20 - Navegacao por teclado no wizard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Wizard aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos os elementos
- **Resultado Esperado:**
  - Ordem logica: Tipos -> Botao Proximo -> Series -> etc
  - Foco visivel em cada elemento
  - Enter avanca para proximo step
  - Escape fecha wizard com confirmacao

---

#### CN-FE-21 - Labels e ARIA no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Campos tem `aria-label` associado
  - Erros tem `aria-live="polite"`
  - Steps tem `aria-current="step"`
  - Botoes com `aria-disabled` quando desabilitados

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC02 | Positivo | Critica | Jest + React Testing Library + MSW |
| CN-FE-02 | UC02 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-03 | UC02 | Positivo | Alta | Jest + MSW |
| CN-FE-04 | UC05 | Positivo | Media | Jest + React Testing Library |
| CN-FE-05 | UC02 | Positivo | Alta | Jest + MSW (delay) |
| CN-FE-06 | UC02 | Positivo | Alta | Jest + MSW + Router |
| CN-FE-07 | UC01 | Positivo | Alta | Jest + MSW |
| CN-FE-08 | UC01 | Positivo | Media | Jest + MSW |
| CN-FE-09 | UC02 | Negativo | Critica | Jest + MSW (409) |
| CN-FE-10 | UC02 | Negativo | Alta | Jest + MSW (409) |
| CN-FE-11 | UC02 | Negativo | Alta | Jest + React Testing Library |
| CN-FE-12 | UC02 | Negativo | Media | Jest + MSW (timeout) |
| CN-FE-13 | UC03 | Positivo | Alta | Jest + MSW |
| CN-FE-16 | UC02 | Borda | Baixa | Jest + userEvent |
| CN-FE-17 | UC02 | Borda | Alta | Jest + userEvent |
| CN-FE-20 | UC02 | Acessibilidade | Media | Jest + userEvent |
| CN-FE-21 | UC02 | Acessibilidade | Media | Jest + jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
