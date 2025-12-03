# Cenarios de Teste Frontend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**UC Relacionado:** UC-RF016
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Interacao (Drag & Drop) | 5 | CN-FE-19 a CN-FE-23 |
| Acessibilidade | 3 | CN-FE-24 a CN-FE-26 |
| Responsividade | 4 | CN-FE-27 a CN-FE-30 |
| **TOTAL** | **30** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> API mockada com MSW (Mock Service Worker).
> Testamos COMO a interface REAGE, nao regras de negocio.

---

## UC01 - Interface de Selecao de Modo de Paginacao

### Cenarios Positivos

#### CN-FE-01 - Exibir opcoes de modo de paginacao na criacao de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Formulario de criar livro aberto
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente LivroForm
- **Resultado Esperado:**
  - Radio buttons ou select para modo_paginacao
  - Opcoes "SIMPLEX" e "DUPLEX" visiveis
  - Texto explicativo de cada modo
  - Icone ou ilustracao visual (opcional)

---

#### CN-FE-02 - Exibir explicacao visual do modo SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario seleciona modo SIMPLEX
- **Dados de Entrada:** Click no radio SIMPLEX
- **Acao:** Atualizar UI
- **Resultado Esperado:**
  - Texto: "1 folha = 1 pagina"
  - Diagrama visual (se implementado)
  - Tooltip com mais informacoes
  - Campo face oculto no futuro (nao aplicavel)

---

#### CN-FE-03 - Exibir explicacao visual do modo DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario seleciona modo DUPLEX
- **Dados de Entrada:** Click no radio DUPLEX
- **Acao:** Atualizar UI
- **Resultado Esperado:**
  - Texto: "1 folha = 2 paginas (frente e verso)"
  - Diagrama visual mostrando frente/verso
  - Indicacao de que face sera obrigatoria

---

## UC02 - Interface de Upload com Indicacao de Face

### Cenarios Positivos

#### CN-FE-04 - Exibir campo "Face" para livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario fazendo upload em livro DUPLEX
- **Dados de Entrada:** Context: livro.modo_paginacao = "DUPLEX"
- **Acao:** Renderizar componente UploadPaginaForm
- **Resultado Esperado:**
  - Campo "Face" visivel
  - Radio buttons: FRENTE / VERSO
  - Campo folha visivel
  - Calculo do numero da pagina exibido

---

#### CN-FE-05 - Ocultar campo "Face" para livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario fazendo upload em livro SIMPLEX
- **Dados de Entrada:** Context: livro.modo_paginacao = "SIMPLEX"
- **Acao:** Renderizar UploadPaginaForm
- **Resultado Esperado:**
  - Campo "Face" NAO visivel
  - Apenas campo folha visivel
  - Numero da pagina = numero da folha

---

#### CN-FE-06 - Calcular e exibir numero da pagina automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro DUPLEX, usuario digitando folha
- **Dados de Entrada:** folha=15, face=FRENTE
- **Acao:** Atualizar campo folha
- **Resultado Esperado:**
  - Texto exibido: "Sera a pagina 29"
  - Calculo em tempo real
  - Formatacao clara

---

#### CN-FE-07 - Preview de imagem antes do upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario selecionou arquivo
- **Dados de Entrada:** Arquivo de imagem valido
- **Acao:** Selecionar arquivo via input
- **Resultado Esperado:**
  - Thumbnail da imagem exibido
  - Nome do arquivo visivel
  - Tamanho do arquivo exibido
  - Botao "Remover" para cancelar

---

#### CN-FE-08 - Indicador de progresso de upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada com delay
- **Dados de Entrada:** MSW mock com progresso simulado
- **Acao:** Submeter upload
- **Resultado Esperado:**
  - Barra de progresso visivel
  - Percentual exibido (0% a 100%)
  - Spinner durante processamento
  - Mensagem "Enviando..." ou "Processando..."

---

## UC03 - Grid de Visualizacao de Paginas

### Cenarios Positivos

#### CN-FE-09 - Exibir grid de paginas em modo SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro SIMPLEX com 10 paginas
- **Dados de Entrada:** MSW mock retorna 10 paginas
- **Acao:** Renderizar componente PaginasGrid
- **Resultado Esperado:**
  - 10 cards de pagina exibidos
  - Cada card mostra: numero, thumbnail, acoes
  - Layout em grid responsivo
  - face = null (nao exibido)

---

#### CN-FE-10 - Exibir grid de paginas em modo DUPLEX (agrupado por folha)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro DUPLEX com 5 folhas completas
- **Dados de Entrada:** MSW mock retorna folhas com frente/verso
- **Acao:** Renderizar PaginasGrid modo DUPLEX
- **Resultado Esperado:**
  - 5 grupos de "Folha" exibidos
  - Cada grupo mostra: Folha X, FRENTE (pag Y), VERSO (pag Z)
  - Layout lado a lado para frente/verso
  - Indicacao visual de folha completa vs parcial

---

## Cenarios Negativos (Erros de UI)

#### CN-FE-11 - Exibir erro para face nao selecionada (DUPLEX)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX, campo face vazio
- **Dados de Entrada:** Usuario tenta submeter sem selecionar face
- **Acao:** Click em "Enviar"
- **Resultado Esperado:**
  - Mensagem de erro: "Selecione FRENTE ou VERSO"
  - Campo face destacado em vermelho
  - Formulario nao submetido
  - Foco vai para campo face

---

#### CN-FE-12 - Exibir erro para arquivo nao selecionado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario sem arquivo
- **Dados de Entrada:** Usuario tenta submeter sem arquivo
- **Acao:** Click em "Enviar"
- **Resultado Esperado:**
  - Mensagem: "Selecione um arquivo"
  - Area de upload destacada
  - Formulario nao submetido

---

#### CN-FE-13 - Exibir erro de API: VERSO sem FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 400
- **Dados de Entrada:** MSW mock: { error: "Insira a frente primeiro" }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast/alerta de erro visivel
  - Mensagem "Insira a frente primeiro"
  - Formulario permanece preenchido
  - Upload nao concluido

---

#### CN-FE-14 - Exibir erro de API: FRENTE duplicada

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** MSW mock retorna 400
- **Dados de Entrada:** { error: "Frente ja cadastrada" }
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Alerta: "Frente ja cadastrada para esta folha"
  - Sugestao: "Selecione VERSO ou outra folha"

---

#### CN-FE-15 - Exibir erro: arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Arquivo de 15MB selecionado
- **Dados de Entrada:** Validacao no frontend antes de enviar
- **Acao:** Selecionar arquivo grande
- **Resultado Esperado:**
  - Erro imediato: "Arquivo excede 10MB"
  - Upload bloqueado no frontend
  - Sugestao de comprimir imagem

---

#### CN-FE-16 - Exibir erro: tipo de arquivo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario seleciona arquivo .exe
- **Dados de Entrada:** Arquivo tipo invalido
- **Acao:** Validacao no input
- **Resultado Esperado:**
  - Erro: "Apenas imagens (JPG, PNG, PDF)"
  - Upload bloqueado
  - Input limpo

---

#### CN-FE-17 - Exibir erro de timeout de upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** MSW simula timeout (30s+)
- **Dados de Entrada:** N/A
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Mensagem: "Upload falhou. Tente novamente."
  - Botao "Tentar novamente" visivel
  - Progresso resetado

---

#### CN-FE-18 - Exibir estado de carregamento durante fetch de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** MSW com delay de 2s
- **Dados de Entrada:** N/A
- **Acao:** Carregar listagem de paginas
- **Resultado Esperado:**
  - Skeleton loading visivel
  - OU spinner centralizado
  - Mensagem "Carregando paginas..."

---

## Interacao (Drag & Drop)

#### CN-FE-19 - Reordenar paginas via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Interacao |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro SIMPLEX com 5 paginas
- **Dados de Entrada:** N/A
- **Acao:** Arrastar pagina 3 para posicao 1
- **Resultado Esperado:**
  - Pagina move visualmente
  - Nova ordem: [3, 1, 2, 4, 5]
  - Botao "Salvar ordem" aparece
  - Indicador de "nao salvo" visivel

---

#### CN-FE-20 - Confirmar nova ordem de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Interacao |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Ordem alterada via drag
- **Dados de Entrada:** MSW mock retorna sucesso
- **Acao:** Click em "Salvar ordem"
- **Resultado Esperado:**
  - Requisicao PATCH enviada
  - Toast: "Ordem atualizada"
  - Numeros de pagina recalculados
  - Botao "Salvar ordem" desaparece

---

#### CN-FE-21 - Cancelar reordenacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Interacao |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Ordem alterada mas nao salva
- **Dados de Entrada:** N/A
- **Acao:** Click em "Cancelar"
- **Resultado Esperado:**
  - Ordem volta ao estado original
  - Botao "Salvar ordem" desaparece
  - Nenhuma requisicao enviada

---

#### CN-FE-22 - Rotacionar imagem de pagina (90 graus)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Interacao |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Pagina com imagem
- **Dados de Entrada:** N/A
- **Acao:** Click em icone "Rotacionar"
- **Resultado Esperado:**
  - Imagem rotaciona 90 graus visualmente
  - CSS transform aplicado
  - Opcao de salvar rotacao (opcional)

---

#### CN-FE-23 - Marcar verso em branco via UI

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Interacao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Folha com frente, verso vazio
- **Dados de Entrada:** N/A
- **Acao:** Click em "Marcar verso em branco"
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - Ao confirmar, verso marcado visualmente
  - Indicador "EM BRANCO" exibido
  - MSW mock chamado

---

## Acessibilidade

#### CN-FE-24 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de upload aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos elementos
- **Resultado Esperado:**
  - Ordem: Folha -> Face -> Arquivo -> Enviar
  - Foco visivel em cada elemento
  - Todos campos acessiveis

---

#### CN-FE-25 - Labels e ARIA attributes no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Campos tem aria-label ou label associado
  - Erros tem aria-live="polite"
  - Radio buttons agrupados com role="radiogroup"
  - Campos obrigatorios: aria-required="true"

---

#### CN-FE-26 - Anuncio de upload completo para screen readers

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Upload concluido
- **Dados de Entrada:** N/A
- **Acao:** Upload completa com sucesso
- **Resultado Esperado:**
  - aria-live region anuncia: "Pagina X adicionada com sucesso"
  - Leitor de tela comunica mudanca

---

## Responsividade

#### CN-FE-27 - Layout do formulario em mobile (375px)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Responsividade |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport 375px
- **Dados de Entrada:** N/A
- **Acao:** Renderizar em mobile
- **Resultado Esperado:**
  - Campos empilhados verticalmente
  - Botoes com largura 100%
  - Inputs com tamanho adequado ao touch
  - Preview de imagem responsivo

---

#### CN-FE-28 - Grid de paginas em mobile

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Responsividade |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport mobile
- **Dados de Entrada:** N/A
- **Acao:** Visualizar grid de paginas
- **Resultado Esperado:**
  - 1-2 cards por linha (nao 4+)
  - Cards com tamanho adequado
  - Acoes acessiveis com dedos
  - Scroll vertical funciona

---

#### CN-FE-29 - Grid de paginas em tablet (768px)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Responsividade |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Viewport 768px
- **Dados de Entrada:** N/A
- **Acao:** Visualizar grid
- **Resultado Esperado:**
  - 3 cards por linha
  - Layout otimizado para tablet

---

#### CN-FE-30 - Grid de paginas em desktop (1920px)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Responsividade |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Viewport 1920px
- **Dados de Entrada:** N/A
- **Acao:** Visualizar grid
- **Resultado Esperado:**
  - 4-6 cards por linha
  - Espaco bem aproveitado
  - Nao muito espalhado

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework |
|---------|-----|-----------|------------|-----------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + RTL |
| CN-FE-04 | UC02 | Positivo | Critica | Jest + RTL |
| CN-FE-09 | UC05 | Positivo | Alta | Jest + MSW |
| CN-FE-11 | UC02 | Negativo | Critica | Jest + RTL |
| CN-FE-19 | UC05 | Interacao | Media | Jest + dnd-kit |
| CN-FE-24 | UC02 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-27 | UC02 | Responsividade | Alta | Jest + viewport |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
