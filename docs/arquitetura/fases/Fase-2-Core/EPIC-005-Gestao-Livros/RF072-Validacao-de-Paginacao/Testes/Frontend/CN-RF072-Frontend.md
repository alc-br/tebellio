# Cenarios de Teste Frontend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**UC Relacionado:** UC-RF072
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Borda (Comportamento Limite) | 4 | CN-FE-19 a CN-FE-22 |
| Acessibilidade | 3 | CN-FE-23 a CN-FE-25 |
| **TOTAL** | **25** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual com API MOCKADA (MSW).**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API.

---

## UC01 - Validar Insercao Simplex

### Cenarios Positivos

#### CN-FE-01 - Exibicao de formulario de upload de pagina simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro simplex aberto, API mock retorna configuracao
- **Dados de Entrada:** N/A
- **Acao:** Renderizar FormularioUploadPagina
- **Resultado Esperado:**
  - Campo de upload de imagem visivel
  - Label "Proxima pagina: 4" exibido
  - Toggle "Frente/Verso" desabilitado ou oculto
  - Helper text: "Livro simplex - apenas frente"
  - Botao "Inserir Pagina" habilitado

---

#### CN-FE-02 - Upload de pagina em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Formulario renderizado, imagem selecionada
- **Dados de Entrada:** Click em "Inserir Pagina", API mock retorna 201
- **Acao:** Submeter upload
- **Resultado Esperado:**
  - Progress bar durante upload (0% -> 100%)
  - Spinner visivel no botao
  - Botao desabilitado
  - Toast de sucesso: "Pagina 4 inserida com sucesso"
  - Formulario resetado para proxima insercao

---

#### CN-FE-03 - Preview da imagem antes de upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo de upload focado
- **Dados de Entrada:** Usuario seleciona arquivo JPG
- **Acao:** Carregar preview
- **Resultado Esperado:**
  - Thumbnail da imagem exibido
  - Nome do arquivo abaixo da imagem
  - Tamanho do arquivo exibido
  - Botao "Remover" visivel
  - Validacao de formato visual (checkmark verde)

---

### Cenarios Negativos

#### CN-FE-11 - Erro ao tentar marcar verso em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mock retorna 400 Bad Request
- **Dados de Entrada:** Response: { message: "Livro simplex nao aceita verso" }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Toast de erro vermelho
  - Mensagem "Livro simplex nao aceita verso"
  - Campo marcado em vermelho
  - Formulario permanece com dados
  - Foco retorna para campo de upload

---

#### CN-FE-12 - Erro de numero de pagina duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mock retorna 409 Conflict
- **Dados de Entrada:** Response: { message: "Numero de pagina ja existe" }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Modal de alerta especial
  - Mensagem "Pagina 5 ja existe"
  - Opcoes: "Sobrescrever" ou "Cancelar"
  - Botao "Sobrescrever" em destaque vermelho
  - Botao "Cancelar" em cinza

---

## UC02 - Validar Insercao Duplex

### Cenarios Positivos

#### CN-FE-04 - Selecao de frente ou verso em livro duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro duplex aberto, formulario renderizado
- **Dados de Entrada:** N/A
- **Acao:** Renderizar formulario duplex
- **Resultado Esperado:**
  - Toggle "Frente/Verso" visivel e habilitado
  - Radio button "Frente" selecionado por padrao
  - Helper text: "Proxima pagina esperada: Frente (pag 5)"
  - Preview visual: folha com frente destacada
  - Checkbox "Verso em branco" visivel

---

#### CN-FE-05 - Upload de verso completando folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Folha com frente, inserindo verso
- **Dados de Entrada:** Radio "Verso" selecionado, imagem carregada
- **Acao:** Submeter upload
- **Resultado Esperado:**
  - API chamada com lado="VERSO"
  - Toast: "Verso inserido - Folha 3 completa"
  - Icone de folha completa exibido
  - Preview visual atualizado (folha verde)
  - Formulario sugere proxima frente

---

#### CN-FE-06 - Marcar verso como em branco

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario duplex, lado="VERSO"
- **Dados de Entrada:** Check em "Verso em branco"
- **Acao:** Marcar checkbox
- **Resultado Esperado:**
  - Campo de upload desabilitado
  - Preview exibido com icone de pagina em branco
  - Helper text: "Verso sera marcado como em branco"
  - Botao muda para "Marcar como Branco"
  - Confirmacao antes de submeter

---

#### CN-FE-07 - Indicador visual de folha parcial

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** API mock retorna folha com frente, sem verso
- **Dados de Entrada:** Listagem de paginas
- **Acao:** Renderizar ListagemPaginas
- **Resultado Esperado:**
  - Card da folha exibe badge "PARCIAL"
  - Badge em amarelo
  - Icone de alerta ao lado
  - Tooltip: "Falta verso da folha 5"
  - Link "Inserir verso" clicavel

---

### Cenarios Negativos

#### CN-FE-13 - Erro ao tentar inserir verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mock retorna 400 Bad Request
- **Dados de Entrada:** Response: { message: "Insira a frente primeiro" }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Toast de erro vermelho
  - Mensagem "Insira a frente primeiro"
  - Radio "Verso" desabilitado temporariamente
  - Foco movido para radio "Frente"
  - Helper text em vermelho

---

#### CN-FE-14 - Alerta de lacuna ao pular folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mock retorna 400 com warning
- **Dados de Entrada:** Response: { message: "Lacuna detectada: folha 4 faltante", warning: true }
- **Acao:** Processar warning
- **Resultado Esperado:**
  - Modal de confirmacao amarelo
  - Mensagem completa exibida
  - Icone de alerta
  - Botoes: "Continuar Mesmo Assim" e "Corrigir"
  - Botao "Corrigir" em destaque
  - Ao confirmar, permite insercao

---

## UC03 - Detectar Lacunas de Paginacao

### Cenarios Positivos

#### CN-FE-08 - Exibicao de relatorio de integridade

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mock retorna relatorio com lacunas
- **Dados de Entrada:** Click em "Verificar Integridade"
- **Acao:** Exibir relatorio
- **Resultado Esperado:**
  - Modal com titulo "Relatorio de Integridade"
  - Status: "INCONSISTENCIAS ENCONTRADAS" em vermelho
  - Lista de lacunas agrupada por tipo
  - Badge de severidade colorido (Critica=vermelho, Alta=laranja, Media=amarelo)
  - Botao "Exportar PDF" visivel
  - Secao de recomendacoes exibida

---

#### CN-FE-09 - Visualizacao de lacuna na timeline

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Timeline de paginas renderizada
- **Dados de Entrada:** API retorna paginas com lacuna
- **Acao:** Renderizar TimelinePaginas
- **Resultado Esperado:**
  - Cards de paginas em ordem
  - Card vazio na posicao da lacuna
  - Card vazio com borda tracejada vermelha
  - Icone de alerta no card vazio
  - Botao "Inserir Pagina Faltante" no card
  - Tooltip com detalhes da lacuna

---

#### CN-FE-10 - Filtro de integridade na listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem de livros carregada
- **Dados de Entrada:** Click em filtro "Com Inconsistencias"
- **Acao:** Aplicar filtro
- **Resultado Esperado:**
  - API chamada com query ?tem_lacunas=true
  - Lista atualizada
  - Badge "X inconsistencias" em cada card
  - Badge vermelho se severidade critica
  - Contador: "Y livros com inconsistencias"

---

### Cenarios Negativos

#### CN-FE-15 - Relatorio de livro sem paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** API mock retorna status SEM_PAGINAS
- **Dados de Entrada:** Response: { status: "SEM_PAGINAS", lacunas: [] }
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Modal com icone de informacao
  - Mensagem "Livro ainda nao possui paginas"
  - Status em cinza
  - Botao "Inserir Primeira Pagina" em destaque
  - Nenhuma lacuna listada

---

## UC04 - Corrigir Sequencia de Paginas

### Cenarios Positivos

#### CN-FE-16 - Wizard de correcao de paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Lacuna detectada, click em "Corrigir"
- **Dados de Entrada:** N/A
- **Acao:** Abrir wizard de correcao
- **Resultado Esperado:**
  - Modal wizard com steps
  - Opcoes de correcao listadas (Inserir, Renumerar, Marcar Branco)
  - Radio buttons para cada opcao
  - Descricao de cada opcao exibida
  - Campo de justificativa obrigatorio
  - Contador de caracteres (0/500)
  - Preview do impacto da correcao

---

#### CN-FE-17 - Inserir pagina faltante

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Wizard de correcao, opcao "Inserir" selecionada
- **Dados de Entrada:** Imagem carregada, justificativa preenchida
- **Acao:** Submeter correcao
- **Resultado Esperado:**
  - API chamada: POST /api/paginas com numero_pagina=15
  - Toast: "Pagina 15 inserida - lacuna resolvida"
  - Auditoria registrada visivel
  - Timeline atualizada automaticamente
  - Card de lacuna substituido por card de pagina
  - Badge "Corrigido" temporario no card

---

### Cenarios Negativos

#### CN-FE-18 - Erro ao corrigir sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Wizard de correcao, justificativa vazia
- **Dados de Entrada:** Click em "Aplicar Correcao"
- **Acao:** Validar formulario
- **Resultado Esperado:**
  - Campo justificativa destacado em vermelho
  - Mensagem de erro abaixo: "Justificativa obrigatoria"
  - Botao "Aplicar Correcao" permanece desabilitado
  - Foco movido para campo de justificativa
  - Contador em vermelho

---

## Cenarios de Borda

#### CN-FE-19 - Upload de arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de upload
- **Dados de Entrada:** Arquivo de 50MB (limite: 10MB)
- **Acao:** Selecionar arquivo
- **Resultado Esperado:**
  - Validacao imediata no frontend
  - Toast de erro: "Arquivo muito grande (max: 10MB)"
  - Upload bloqueado
  - Campo de upload em vermelho
  - Sugestao de compressao exibida

---

#### CN-FE-20 - Livro com 1000+ paginas na timeline

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** API mock retorna 1000 paginas
- **Dados de Entrada:** N/A
- **Acao:** Renderizar timeline
- **Resultado Esperado:**
  - Paginacao da timeline ativa
  - Mostra 50 paginas por vez
  - Scroll infinito ou botao "Carregar mais"
  - Loading skeleton durante carregamento
  - Performance < 2s para renderizar

---

#### CN-FE-21 - Multiplos clicks em "Verificar Integridade"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Relatorio ainda carregando
- **Dados de Entrada:** 5 clicks rapidos no botao
- **Acao:** Clicar repetidamente
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Spinner visivel
  - Debounce funciona corretamente
  - Nao abre multiplos modais

---

#### CN-FE-22 - Formato de imagem invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo de upload focado
- **Dados de Entrada:** Arquivo .txt selecionado
- **Acao:** Tentar upload
- **Resultado Esperado:**
  - Validacao imediata
  - Toast: "Formato invalido. Use JPG, PNG ou PDF"
  - Preview nao exibido
  - Campo em vermelho
  - Arquivo nao aceito

---

## Cenarios de Acessibilidade

#### CN-FE-23 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de upload renderizado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar com teclado
- **Resultado Esperado:**
  - Ordem logica: Upload -> Radio Frente/Verso -> Checkbox -> Botao
  - Foco visivel em cada elemento
  - Enter no campo de upload abre dialogo de arquivo
  - Escape cancela upload em progresso
  - Atalhos documentados

---

#### CN-FE-24 - Labels e ARIA no relatorio de integridade

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Relatorio renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Lista de lacunas tem `role="list"`
  - Cada lacuna tem `role="listitem"`
  - Badges de severidade com `aria-label`
  - Modal tem `aria-labelledby` e `aria-describedby`
  - Botoes com `aria-label` descritivo

---

#### CN-FE-25 - Leitores de tela descrevem timeline

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Timeline renderizada, leitor de tela ativo
- **Dados de Entrada:** Navegacao com leitor de tela
- **Acao:** Percorrer timeline
- **Resultado Esperado:**
  - Cards de pagina anunciados: "Pagina 1, frente, folha 1"
  - Lacunas anunciadas: "Pagina 4 faltante, severidade alta"
  - Botoes com labels claros
  - Status de folha anunciado: "Folha 2 completa"
  - Navegacao intuitiva

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + React Testing Library + MSW |
| CN-FE-02 | UC01 | Positivo | Critica | Jest + MSW + userEvent |
| CN-FE-03 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-04 | UC02 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-05 | UC02 | Positivo | Alta | Jest + MSW |
| CN-FE-06 | UC02 | Positivo | Alta | Jest + userEvent |
| CN-FE-07 | UC02 | Positivo | Media | Jest + MSW |
| CN-FE-08 | UC03 | Positivo | Critica | Jest + MSW |
| CN-FE-09 | UC03 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-10 | UC03 | Positivo | Media | Jest + MSW |
| CN-FE-11 | UC01 | Negativo | Critica | Jest + MSW (400) |
| CN-FE-12 | UC01 | Negativo | Critica | Jest + MSW (409) |
| CN-FE-13 | UC02 | Negativo | Critica | Jest + MSW (400) |
| CN-FE-14 | UC02 | Negativo | Alta | Jest + MSW (400) |
| CN-FE-15 | UC03 | Negativo | Baixa | Jest + MSW |
| CN-FE-16 | UC04 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-17 | UC04 | Positivo | Critica | Jest + MSW |
| CN-FE-18 | UC04 | Negativo | Alta | Jest + userEvent |
| CN-FE-19 | UC01, UC02 | Borda | Media | Jest + React Testing Library |
| CN-FE-20 | UC03 | Borda | Media | Jest + MSW + Virtual Scroll |
| CN-FE-21 | UC03 | Borda | Alta | Jest + userEvent |
| CN-FE-22 | UC01, UC02 | Borda | Alta | Jest + React Testing Library |
| CN-FE-23 | UC01, UC02 | Acessibilidade | Media | Jest + userEvent |
| CN-FE-24 | UC03 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-25 | UC03 | Acessibilidade | Baixa | Jest + jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
