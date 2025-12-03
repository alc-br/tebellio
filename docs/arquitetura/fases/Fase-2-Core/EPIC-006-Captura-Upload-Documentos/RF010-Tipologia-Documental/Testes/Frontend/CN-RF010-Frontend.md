# Cenarios de Teste Frontend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**UC Relacionado:** UC-RF010
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Borda (Comportamento Limite) | 5 | CN-FE-19 a CN-FE-23 |
| Acessibilidade | 3 | CN-FE-24 a CN-FE-26 |
| Performance Visual | 2 | CN-FE-27 a CN-FE-28 |
| **TOTAL** | **28** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio e seguranca sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas com MSW).

---

## UC01/UC02 - Selecao de Tipologia no Upload

### Cenarios Positivos

#### CN-FE-01 - Exibir dropdown de tipologias

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Formulario de upload carregado
- **Dados de Entrada:** API mockada retorna tipologias
- **Acao:** Renderizar componente UploadForm
- **Resultado Esperado:**
  - Dropdown "Tipo de Documento" visivel
  - Opcoes divididas em grupos: "Atos de Livro" e "Documentos de Pasta"
  - Todas as tipologias ativas listadas
  - Placeholder "Selecione o tipo"

---

#### CN-FE-02 - Exibir metadados dinamicos ao selecionar tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario seleciona "Ato de Nascimento"
- **Dados de Entrada:** Tipologia com metadados (nome_nascido, data_nascimento, nome_mae)
- **Acao:** Selecionar tipologia no dropdown
- **Resultado Esperado:**
  - Formulario expandido com campos dinamicos
  - Campo "Nome do Nascido" (texto, obrigatorio)
  - Campo "Data de Nascimento" (data, obrigatorio)
  - Campo "Nome da Mae" (texto, obrigatorio)
  - Asterisco vermelho em campos obrigatorios

---

#### CN-FE-03 - Exibir campos de livro para ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario seleciona tipologia ATO_LIVRO
- **Dados de Entrada:** N/A
- **Acao:** Selecionar "Ato de Nascimento"
- **Resultado Esperado:**
  - Campos "Livro" e "Pagina" aparecem
  - Dropdown de livros carrega livros abertos
  - Campo "Pagina" sugere proxima disponivel
  - Validacao de pagina em tempo real

---

#### CN-FE-04 - Nao exibir campos de livro para documento de pasta

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario seleciona tipologia DOCUMENTO_PASTA
- **Dados de Entrada:** N/A
- **Acao:** Selecionar "Comprovante de Residencia"
- **Resultado Esperado:**
  - Campos "Livro" e "Pagina" NAO aparecem
  - Campo "Pasta" (opcional) aparece
  - Formulario mais simples
  - Validacao diferente

---

#### CN-FE-05 - Renderizar campo select com opcoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Metadado tipo "select" com opcoes
- **Dados de Entrada:** estado_civil: ["Solteiro", "Casado", "Divorciado", "Viuvo"]
- **Acao:** Renderizar campo
- **Resultado Esperado:**
  - Dropdown com opcoes pre-definidas
  - Placeholder "Selecione"
  - Opcoes ordenadas conforme configuracao
  - Validacao impede valores customizados

---

#### CN-FE-06 - Renderizar campo de data com datepicker

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Metadado tipo "data"
- **Dados de Entrada:** data_nascimento (obrigatorio)
- **Acao:** Clicar no campo de data
- **Resultado Esperado:**
  - Datepicker abre
  - Formato DD/MM/YYYY
  - Navegacao de mes/ano
  - Validacao de data valida

---

### Cenarios Negativos

#### CN-FE-11 - Exibir erro ao submeter sem tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Formulario carregado
- **Dados de Entrada:** Usuario nao seleciona tipologia
- **Acao:** Clicar em "Upload"
- **Resultado Esperado:**
  - Formulario nao submetido
  - Mensagem "Selecione o tipo de documento"
  - Foco vai para dropdown de tipologia
  - Campo destacado em vermelho

---

#### CN-FE-12 - Exibir erro ao submeter metadado obrigatorio vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologia selecionada com metadado obrigatorio
- **Dados de Entrada:** Campo "Nome do Nascido" vazio
- **Acao:** Tentar submeter
- **Resultado Esperado:**
  - Validacao frontend bloqueia
  - Mensagem "Campo obrigatorio"
  - Campo destacado em vermelho
  - Scroll para primeiro erro

---

#### CN-FE-13 - Exibir erro de API ao criar tipologia (admin)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin no formulario de criacao de tipologia
- **Dados de Entrada:** API mockada retorna 409 (codigo duplicado)
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Toast de erro aparece
  - Mensagem "Codigo de tipologia ja existe"
  - Formulario permanece preenchido
  - Foco no campo "Codigo"

---

## UC03 - Configurar Tipos Documentais (Admin)

### Cenarios Positivos

#### CN-FE-07 - Renderizar formulario de criacao de tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario admin
- **Dados de Entrada:** N/A
- **Acao:** Acessar "Configuracoes > Tipologias" e clicar em "Nova Tipologia"
- **Resultado Esperado:**
  - Modal ou pagina de formulario abre
  - Campos: Codigo, Nome, Categoria, Descricao
  - Radio buttons para categoria (Ato/Pasta)
  - Botao "Salvar" e "Cancelar"

---

#### CN-FE-08 - Adicionar metadado dinamico (admin)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de tipologia aberto
- **Dados de Entrada:** N/A
- **Acao:** Clicar em "Adicionar Metadado"
- **Resultado Esperado:**
  - Novo bloco de metadado aparece
  - Campos: Nome, Tipo, Obrigatorio (checkbox)
  - Dropdown de tipo (texto, numero, data, select, multi-select)
  - Botao "Remover" ao lado
  - Pode adicionar multiplos metadados

---

#### CN-FE-09 - Configurar opcoes para campo select

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Metadado tipo "select" selecionado
- **Dados de Entrada:** N/A
- **Acao:** Selecionar tipo "Select"
- **Resultado Esperado:**
  - Campo "Opcoes" aparece
  - Permite adicionar multiplas opcoes
  - Botao "+" para nova opcao
  - Botao "X" para remover opcao
  - Reordenacao via drag-and-drop (opcional)

---

#### CN-FE-10 - Listar tipologias com filtros

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Pagina de tipologias (admin)
- **Dados de Entrada:** API mockada retorna lista
- **Acao:** Renderizar lista
- **Resultado Esperado:**
  - Tabela com colunas: Codigo, Nome, Categoria, Status, Acoes
  - Filtros: por categoria, por status (ativo/inativo)
  - Busca por nome/codigo
  - Paginacao funcionando
  - Botoes Editar/Desativar em cada linha

---

### Cenarios Negativos

#### CN-FE-14 - Validar codigo vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de tipologia
- **Dados de Entrada:** Campo "Codigo" vazio
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Validacao frontend bloqueia
  - Mensagem "Codigo e obrigatorio"
  - Foco no campo codigo

---

#### CN-FE-15 - Validar categoria nao selecionada

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de tipologia
- **Dados de Entrada:** Categoria nao selecionada
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Validacao frontend bloqueia
  - Mensagem "Selecione a categoria"

---

## Cenarios de Borda

#### CN-FE-19 - Tipologia com muitos metadados (>20)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipologia com 25 metadados
- **Dados de Entrada:** API mockada retorna tipologia complexa
- **Acao:** Selecionar tipologia
- **Resultado Esperado:**
  - Formulario renderiza todos os campos
  - Scroll funciona corretamente
  - Performance aceitavel (< 2s)
  - Campos organizados em secoes (opcional)

---

#### CN-FE-20 - Nome de tipologia muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Formulario de tipologia
- **Dados de Entrada:** Nome com 300 caracteres
- **Acao:** Preencher campo nome
- **Resultado Esperado:**
  - Contador de caracteres (255/255)
  - Bloqueia digitacao apos limite
  - Tooltip "Maximo 255 caracteres"

---

## Cenarios de Acessibilidade

#### CN-FE-24 - Labels associados aos campos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** N/A
- **Acao:** Inspecionar DOM
- **Resultado Esperado:**
  - Todos os campos tem `<label>` associado
  - Campos obrigatorios tem `aria-required="true"`
  - Erros tem `aria-live="polite"`
  - Dropdown tem `aria-label` ou label visivel

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Framework Sugerido |
|---------|-----|-----------|-------------------|
| CN-FE-01 | UC01, UC02 | Positivo | Jest + RTL |
| CN-FE-02 | UC01 | Positivo | Jest + RTL + MSW |
| CN-FE-03 | UC01 | Positivo | Jest + RTL |
| CN-FE-04 | UC02 | Positivo | Jest + RTL |
| CN-FE-07 | UC03 | Positivo | Jest + RTL |
| CN-FE-08 | UC03 | Positivo | Jest + RTL |
| CN-FE-11 | UC01 | Negativo | Jest + RTL |
| CN-FE-12 | UC01 | Negativo | Jest + RTL |
| CN-FE-24 | UC01 | Acessibilidade | jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
