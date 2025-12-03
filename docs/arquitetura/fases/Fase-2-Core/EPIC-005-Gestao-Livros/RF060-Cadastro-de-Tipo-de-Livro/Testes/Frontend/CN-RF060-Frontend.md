# Cenarios de Teste Frontend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**UC Relacionado:** UC-RF060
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
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01 - Listar Tipos de Livro

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibicao da listagem de tipos de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado, pagina de tipos carregada
- **Dados de Entrada:** API mockada retorna 4 tipos da competencia NOTAS
- **Acao:** Renderizar componente TiposLivroList
- **Resultado Esperado:**
  - Tabela com 4 linhas visivel
  - Colunas: Codigo, Nome, Descricao, Prefixo, Status
  - Botao "Novo Tipo" visivel
  - Filtro por competencia funcionando
  - Indicador de status (badge verde/cinza)

---

#### CN-FE-02 - Filtro por competencia funcionando

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Usuario seleciona "CIVIL" no filtro
- **Acao:** Aplicar filtro
- **Resultado Esperado:**
  - API chamada com parametro competencia=CIVIL
  - Loading indicator visivel durante requisicao
  - Tabela atualizada com tipos CIVIL
  - URL atualizada com query string (?competencia=CIVIL)

---

#### CN-FE-03 - Filtro por status ativo/inativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Usuario alterna filtro de status
- **Acao:** Click em toggle "Mostrar Inativos"
- **Resultado Esperado:**
  - Checkbox marcado/desmarcado
  - API chamada com parametro status
  - Tipos inativos aparecem/desaparecem
  - Badge de status diferenciado (cinza para inativos)

---

#### CN-FE-04 - Estado de loading durante busca

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario na tela de listagem
- **Dados de Entrada:** API mockada com delay de 1s
- **Acao:** Carregar listagem
- **Resultado Esperado:**
  - Skeleton loader ou spinner visivel
  - Tabela desabilitada durante loading
  - Apos carga, skeleton desaparece
  - Transicao suave para conteudo real

---

## UC02 - Criar Tipo de Livro

### Cenarios Positivos

#### CN-FE-05 - Exibicao do formulario de criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clicou em "Novo Tipo"
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente TipoLivroForm
- **Resultado Esperado:**
  - Modal ou pagina de formulario abre
  - Campos obrigatorios marcados com asterisco (*)
  - Selects de Competencia e Paginacao com opcoes
  - Color picker para cor de identificacao
  - Botoes "Salvar" e "Cancelar" visiveis
  - Campos vazios por padrao

---

#### CN-FE-06 - Validacao visual de campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de criacao aberto
- **Dados de Entrada:** Usuario tenta salvar sem preencher campos obrigatorios
- **Acao:** Click no botao "Salvar"
- **Resultado Esperado:**
  - Campos obrigatorios vazios ficam com borda vermelha
  - Mensagens de erro aparecem abaixo dos campos:
    - "Codigo e obrigatorio"
    - "Nome e obrigatorio"
    - "Competencia e obrigatoria"
    - "Paginacao e obrigatoria"
  - Formulario nao e submetido
  - Foco vai para primeiro campo com erro

---

#### CN-FE-07 - Mascara e limitacao no campo codigo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Usuario digita no campo codigo
- **Acao:** Digitar "ABCDEFGHIJK" (11 caracteres)
- **Resultado Esperado:**
  - Campo aceita apenas 10 caracteres
  - 11o caractere nao e digitado
  - Contador "10/10" visivel abaixo do campo
  - Borda amarela indicando limite atingido

---

#### CN-FE-08 - Feedback visual de criacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Response mock com tipo criado
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Toast de sucesso aparece: "Tipo de livro criado com sucesso"
  - Modal fecha automaticamente
  - Listagem atualizada com novo tipo
  - Novo tipo destacado (animacao ou cor diferenciada)

---

## UC03 - Editar Tipo de Livro

### Cenarios Positivos

#### CN-FE-09 - Carregar formulario com dados existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario clicou em "Editar" em um tipo
- **Dados de Entrada:** API mockada retorna tipo existente
- **Acao:** Carregar formulario de edicao
- **Resultado Esperado:**
  - Modal/pagina de edicao abre
  - Campos preenchidos com dados atuais
  - Campo codigo desabilitado (imutavel)
  - Tooltip explicando: "Codigo nao pode ser alterado"
  - Botoes "Salvar" e "Cancelar" visiveis

---

#### CN-FE-10 - Bloquear edicao de campos criticos (com livros)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo possui livros criados (livros_count > 0)
- **Dados de Entrada:** Response com flag has_livros=true
- **Acao:** Renderizar formulario
- **Resultado Esperado:**
  - Campos criticos desabilitados:
    - Paginacao (readonly)
    - Prefixo (readonly)
    - Sufixo (readonly)
  - Tooltip explicando restricao: "Campo nao pode ser alterado com livros existentes"
  - Icone de informacao visivel ao lado dos campos
  - Campos editaveis normalmente: nome, descricao, cor

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-11 - Exibicao de erro para codigo duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 409 Conflict
- **Dados de Entrada:** Response mock: { message: "Codigo ja utilizado nesta competencia" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast de erro aparece em vermelho
  - Mensagem "Codigo ja utilizado nesta competencia" exibida
  - Campo codigo destacado em vermelho
  - Formulario permanece preenchido
  - Botao "Salvar" volta ao normal (desabilitado durante submit)

---

#### CN-FE-12 - Exibicao de erro de validacao do backend

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 400 Bad Request
- **Dados de Entrada:** Response com lista de erros de validacao
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Erros aparecem abaixo de cada campo correspondente
  - Campos com erro ficam com borda vermelha
  - Toast geral de erro: "Corrija os erros abaixo"
  - Lista de erros agrupada se houver multiplos erros

---

#### CN-FE-13 - Tratamento de timeout de requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada simula timeout (5+ segundos)
- **Dados de Entrada:** N/A
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Spinner permanece visivel
  - Apos timeout, modal de erro aparece
  - Mensagem "Tempo de resposta excedido. Tente novamente."
  - Botao "Tentar novamente"
  - Formulario permanece preenchido

---

#### CN-FE-14 - Tratamento de erro 403 (sem permissao)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 403 Forbidden
- **Dados de Entrada:** Response: { message: "Permissao negada" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Modal de erro aparece
  - Mensagem "Voce nao tem permissao para esta acao"
  - Botao "Fechar"
  - Usuario redirecionado para listagem

---

#### CN-FE-15 - Validacao de tamanho de campo em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Usuario digita no campo nome
- **Acao:** Digitar mais de 100 caracteres
- **Resultado Esperado:**
  - Contador de caracteres visivel: "100/100"
  - Ao atingir limite, borda fica amarela
  - Caracteres excedentes nao sao aceitos
  - Mensagem abaixo: "Limite de 100 caracteres"

---

## UC04 - Ativar/Desativar Tipo

### Cenarios Positivos

#### CN-FE-16 - Toggle de status na listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem carregada
- **Dados de Entrada:** Usuario clica no toggle de status
- **Acao:** Alterar status de ATIVO para INATIVO
- **Resultado Esperado:**
  - Modal de confirmacao aparece: "Desativar tipo de livro?"
  - Mensagem explicativa: "Novos livros nao poderao usar este tipo"
  - Botoes "Confirmar" e "Cancelar"
  - Apos confirmar:
    - API chamada (PATCH /tipos-livro/{id}/desativar)
    - Badge muda de verde para cinza
    - Toast de sucesso aparece

---

### Cenarios Negativos

#### CN-FE-17 - Erro ao desativar tipo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna erro
- **Dados de Entrada:** Response 500 Internal Server Error
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Toast de erro aparece
  - Mensagem "Erro ao desativar tipo"
  - Status permanece inalterado na UI
  - Toggle volta ao estado original

---

#### CN-FE-18 - Modal de confirmacao pode ser cancelado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Modal de confirmacao aberto
- **Dados de Entrada:** Usuario clica em "Cancelar"
- **Acao:** Cancelar acao
- **Resultado Esperado:**
  - Modal fecha
  - Nenhuma requisicao e feita
  - Status permanece inalterado
  - Toggle volta ao estado original

---

## Cenarios de Borda

#### CN-FE-19 - Campo descricao com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Usuario digita no campo descricao
- **Acao:** Digitar ate o limite de 500 caracteres
- **Resultado Esperado:**
  - Contador visivel: "500/500"
  - Campo aceita ate 500 caracteres
  - Texto adicional nao e aceito
  - Borda amarela quando proximo ao limite

---

#### CN-FE-20 - Multiplos cliques no botao Salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido
- **Dados de Entrada:** Multiplos clicks rapidos
- **Acao:** Clicar 5 vezes seguidas no botao
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce funciona corretamente
  - Loading indicator visivel

---

#### CN-FE-21 - Navegacao com formulario preenchido (dirty check)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario preenchido mas nao salvo
- **Dados de Entrada:** Usuario tenta fechar modal ou navegar
- **Acao:** Click em "X" ou voltar
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - Mensagem "Descartar alteracoes?"
  - Botoes "Descartar" e "Continuar Editando"
  - Formulario nao e fechado ate confirmacao

---

#### CN-FE-22 - Color picker funcionando

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Usuario clica no campo cor
- **Acao:** Selecionar cor
- **Resultado Esperado:**
  - Color picker abre
  - Cor selecionada atualiza preview
  - Valor hex atualizado no input
  - Preview da cor visivel ao lado do campo

---

#### CN-FE-23 - Listagem vazia (sem tipos cadastrados)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada retorna array vazio
- **Dados de Entrada:** Response: { items: [], totalCount: 0 }
- **Acao:** Renderizar listagem
- **Resultado Esperado:**
  - Mensagem de estado vazio aparece
  - Icone ilustrativo (ex: pasta vazia)
  - Texto: "Nenhum tipo de livro cadastrado"
  - Botao "Cadastrar primeiro tipo" em destaque
  - Sugestao: "Importe tipos padrao do CNJ"

---

## Cenarios de Acessibilidade

#### CN-FE-24 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos os elementos
- **Resultado Esperado:**
  - Ordem de tabulacao logica: Codigo -> Nome -> Descricao -> ...
  - Foco visivel em cada elemento
  - Botoes acessiveis via Tab
  - Enter no botao Salvar submete formulario
  - Esc fecha modal

---

#### CN-FE-25 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Campos tem aria-label ou <label> associado
  - Erros tem aria-live="polite"
  - Campos obrigatorios tem aria-required="true"
  - Modal tem aria-modal="true"
  - Botoes tem aria-label descritivo

---

#### CN-FE-26 - Contraste de cores

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tema padrao aplicado
- **Dados de Entrada:** Analise de contraste
- **Acao:** Verificar WCAG AA
- **Resultado Esperado:**
  - Contraste minimo 4.5:1 para texto
  - Contraste minimo 3:1 para elementos interativos
  - Badges de status com contraste adequado
  - Mensagens de erro visiveis para daltonicos

---

## Cenarios de Performance Visual

#### CN-FE-27 - Tempo de renderizacao da listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem com 100 tipos
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Tabela interativa em < 2s
  - Virtualizacao ativa para listas grandes
  - Nenhum layout shift durante carga

---

#### CN-FE-28 - Responsividade em telas pequenas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport mobile (375px)
- **Dados de Entrada:** N/A
- **Acao:** Renderizar formulario em mobile
- **Resultado Esperado:**
  - Formulario ocupa largura total
  - Campos empilhados verticalmente
  - Botoes com largura 100%
  - Teclado virtual nao cobre campos
  - Scroll funciona corretamente

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-02 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-03 | UC01 | Positivo | Media | Jest + React Testing Library |
| CN-FE-04 | UC01 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-05 | UC02 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-06 | UC02 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-07 | UC02 | Positivo | Media | Jest + userEvent |
| CN-FE-08 | UC02 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-09 | UC03 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-10 | UC03 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-11 | UC02 | Negativo | Critica | Jest + MSW (mock) |
| CN-FE-12 | UC02 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-13 | UC02 | Negativo | Media | Jest + MSW (mock) |
| CN-FE-14 | UC02 | Negativo | Alta | Jest + MSW (mock) |
| CN-FE-15 | UC02 | Negativo | Media | Jest + userEvent |
| CN-FE-16 | UC04 | Positivo | Media | Jest + React Testing Library |
| CN-FE-17 | UC04 | Negativo | Media | Jest + MSW (mock) |
| CN-FE-18 | UC04 | Negativo | Baixa | Jest + userEvent |
| CN-FE-19 | UC02 | Borda | Baixa | Jest + userEvent |
| CN-FE-20 | UC02 | Borda | Alta | Jest + React Testing Library |
| CN-FE-21 | UC02 | Borda | Media | Jest + React Testing Library |
| CN-FE-22 | UC02 | Borda | Baixa | Jest + React Testing Library |
| CN-FE-23 | UC01 | Borda | Media | Jest + React Testing Library |
| CN-FE-24 | UC02 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-25 | UC02 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-26 | UC02 | Acessibilidade | Baixa | Lighthouse |
| CN-FE-27 | UC01 | Performance | Media | Lighthouse |
| CN-FE-28 | UC02 | Performance | Alta | Jest + viewport testing |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
