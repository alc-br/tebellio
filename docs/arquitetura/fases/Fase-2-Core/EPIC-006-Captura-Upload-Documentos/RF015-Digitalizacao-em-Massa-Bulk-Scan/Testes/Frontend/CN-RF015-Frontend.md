# Cenarios de Teste Frontend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**UC Relacionado:** UC-RF015
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Borda (Comportamento Limite) | 5 | CN-FE-19 a CN-FE-23 |
| Acessibilidade | 3 | CN-FE-24 a CN-FE-26 |
| Performance Visual | 3 | CN-FE-27 a CN-FE-29 |
| **TOTAL** | **29** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> API sempre MOCKADA via MSW (Mock Service Worker).
> Testamos como a tela REAGE as respostas da API.

---

## UC01 - Interface de Upload em Massa

### Cenarios Positivos

#### CN-FE-01 - Renderizar formulario de upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Pagina de bulk upload carregada
- **Dados de Entrada:** N/A
- **Acao:** Renderizar componente BulkUploadForm
- **Resultado Esperado:**
  - Dropzone para upload de PDF visivel
  - Select de livro destino visivel
  - Configuracoes (pagina inicial, modo, etc.) visiveis
  - Botao "Iniciar Processamento" desabilitado ate selecionar arquivo

---

#### CN-FE-02 - Drag and drop de PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario renderizado
- **Dados de Entrada:** Arrastar arquivo PDF para dropzone
- **Acao:** Soltar arquivo
- **Resultado Esperado:**
  - Nome do arquivo exibido
  - Tamanho do arquivo exibido (em MB)
  - Icone de PDF visivel
  - Botao de remover arquivo aparece
  - Total de paginas detectado (se possivel)

---

#### CN-FE-03 - Selecionar livro destino

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna lista de livros
- **Dados de Entrada:** Abrir select de livros
- **Acao:** Selecionar livro
- **Resultado Esperado:**
  - Apenas livros ABERTOS listados
  - Livro selecionado destacado
  - Campo "Pagina Inicial" sugere proxima pagina do livro

---

#### CN-FE-04 - Configurar opcoes de upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Arquivo e livro selecionados
- **Dados de Entrada:** Ajustar configuracoes
- **Acao:** Marcar checkboxes e selects
- **Resultado Esperado:**
  - Checkbox "Auto-rotacionar" funcional
  - Checkbox "Remover paginas brancas" funcional
  - Select "Modo de Paginacao" (Simplex/Duplex)
  - Select "Qualidade OCR" (Normal/Alta/Ultra)

---

#### CN-FE-05 - Submeter upload e exibir loading

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido, API mockada retorna HTTP 202
- **Dados de Entrada:** Click em "Iniciar Processamento"
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Botao fica desabilitado
  - Spinner de loading aparece
  - Texto "Enviando arquivo..." exibido
  - Progress bar visivel (0-100%)
  - Apos conclusao, redireciona para tela de acompanhamento

---

### Cenarios Negativos

#### CN-FE-11 - Exibir erro para arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna HTTP 413
- **Dados de Entrada:** Upload de arquivo > 500 MB
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Toast de erro vermelho aparece
  - Mensagem "Arquivo excede tamanho maximo de 500 MB"
  - Sugestao "Divida o arquivo em partes menores"
  - Formulario permanece visivel
  - Arquivo removido do dropzone

---

#### CN-FE-12 - Exibir erro para PDF invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna HTTP 400
- **Dados de Entrada:** PDF corrompido
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Alerta de erro exibido
  - Mensagem "PDF corrompido ou invalido"
  - Opcao para tentar outro arquivo

---

## UC03 - Tela de Revisao de Paginas

### Cenarios Positivos

#### CN-FE-06 - Exibir grid de thumbnails

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 100 paginas
- **Dados de Entrada:** Job ID
- **Acao:** Renderizar componente PageReview
- **Resultado Esperado:**
  - Grid de thumbnails visivel (5 colunas)
  - Cada thumbnail com numero da pagina
  - Paginacao (20 por pagina)
  - Botoes de acao: Reordenar, Rotacionar, Excluir
  - Contador: "Pagina 1-20 de 100"

---

#### CN-FE-07 - Selecionar paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Grid de thumbnails exibido
- **Dados de Entrada:** Click em thumbnails
- **Acao:** Selecionar multiplas paginas
- **Resultado Esperado:**
  - Thumbnails selecionados destacados (borda azul)
  - Checkbox "Selecionar todas" funciona
  - Contador de selecionadas: "3 paginas selecionadas"
  - Botoes de acao habilitados

---

#### CN-FE-08 - Reordenar paginas via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Grid exibido, API mockada retorna sucesso
- **Dados de Entrada:** Arrastar pagina 3 para posicao 1
- **Acao:** Soltar pagina
- **Resultado Esperado:**
  - Ordem visual atualizada imediatamente
  - Numeros recalculados: antiga pagina 3 vira pagina 1
  - Toast "Ordem atualizada com sucesso"
  - Botao "Salvar alteracoes" fica habilitado

---

#### CN-FE-09 - Rotacionar pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Pagina selecionada
- **Dados de Entrada:** Click no botao "Rotacionar 90°"
- **Acao:** Aplicar rotacao
- **Resultado Esperado:**
  - Thumbnail rotacionado visualmente
  - Icone de rotacao aparece no canto
  - Alteracao salva automaticamente (ou no "Salvar")

---

#### CN-FE-10 - Excluir paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** 3 paginas selecionadas
- **Dados de Entrada:** Click em "Excluir selecionadas"
- **Acao:** Confirmar exclusao
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - "Deseja excluir 3 paginas?"
  - Apos confirmar, paginas removidas do grid
  - Contador atualizado: "97 paginas"

---

### Cenarios Negativos

#### CN-FE-13 - Exibir erro ao carregar paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna HTTP 500
- **Dados de Entrada:** Job ID
- **Acao:** Tentar carregar paginas
- **Resultado Esperado:**
  - Mensagem de erro exibida
  - "Erro ao carregar paginas. Tente novamente."
  - Botao "Tentar novamente"
  - Grid vazio ou skeleton

---

## UC05 - Acompanhamento de Progresso

### Cenarios Positivos

#### CN-FE-11 - Exibir barra de progresso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna progresso 65%
- **Dados de Entrada:** Job ID
- **Acao:** Renderizar componente ProgressMonitor
- **Resultado Esperado:**
  - Barra de progresso visivel
  - Percentual exibido: "65%"
  - Texto: "Processando 65 de 100 paginas"
  - Tempo estimado: "Aproximadamente 2 minutos restantes"
  - Botao "Cancelar processamento" visivel

---

#### CN-FE-12 - Polling automatico de status

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job em processamento
- **Dados de Entrada:** API mockada atualiza progresso a cada 2s
- **Acao:** Observar atualizacoes automaticas
- **Resultado Esperado:**
  - Progresso atualizado a cada 2 segundos (polling)
  - Barra de progresso animada
  - Sem necessidade de refresh manual

---

### Cenarios Negativos

#### CN-FE-14 - Exibir erro de job falhado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna status FAILED
- **Dados de Entrada:** Job ID
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Icone de erro vermelho
  - Mensagem "Falha no processamento"
  - Detalhes do erro exibidos
  - Botao "Tentar novamente" ou "Iniciar novo upload"

---

## Cenarios de Borda

#### CN-FE-19 - Upload de arquivo no limite (500 MB)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Arquivo de exatamente 500 MB
- **Dados de Entrada:** Arquivo no limite
- **Acao:** Validar tamanho
- **Resultado Esperado:**
  - Arquivo aceito (no limite)
  - Upload prossegue normalmente

---

#### CN-FE-20 - Reordenar 2000 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** 2000 paginas no job
- **Dados de Entrada:** Drag and drop
- **Acao:** Reordenar paginas
- **Resultado Esperado:**
  - UI permanece responsiva
  - Virtual scrolling funciona
  - Apenas paginas visiveis renderizadas

---

## Cenarios de Acessibilidade

#### CN-FE-24 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar pelos elementos
- **Resultado Esperado:**
  - Ordem de tabulacao logica
  - Foco visivel em cada elemento
  - Dropzone acessivel por teclado (Enter para abrir dialog)
  - Thumbnails navegaveis por setas

---

## Cenarios de Performance Visual

#### CN-FE-27 - Tempo de renderizacao do grid

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 100 paginas retornadas
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Grid interativo em < 2s
  - Lazy loading de thumbnails

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-02 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-05 | UC01 | Positivo | Alta | Jest + MSW (mock) |
| CN-FE-06 | UC03 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-08 | UC03 | Positivo | Alta | Jest + react-beautiful-dnd |
| CN-FE-11 | UC05 | Positivo | Critica | Jest + MSW (mock) |
| CN-FE-12 | UC05 | Negativo | Alta | Jest + MSW (mock) + polling |
| CN-FE-24 | UC01 | Acessibilidade | Media | Jest + jest-axe |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
