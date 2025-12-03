# Cenarios de Teste Frontend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**UC Relacionado:** UC-RF020
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 10 | CN-FE-01 a CN-FE-10 |
| Negativos (Erros de UI) | 8 | CN-FE-11 a CN-FE-18 |
| Borda (Comportamento Limite) | 5 | CN-FE-19 a CN-FE-23 |
| Acessibilidade | 3 | CN-FE-24 a CN-FE-26 |
| Performance Visual | 4 | CN-FE-27 a CN-FE-30 |
| **TOTAL** | **30** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de OCR e processamento sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas via MSW).

---

## UC01 - Status de OCR e Preview

### Cenarios Positivos

#### CN-FE-01 - Exibir status "Processando OCR"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento com OCR em processamento
- **Dados de Entrada:** MSW mock: { status: "PROCESSING", progresso: 45 }
- **Acao:** Renderizar componente DocumentoStatus
- **Resultado Esperado:**
  - Badge "Processando OCR" visivel
  - Barra de progresso em 45%
  - Spinner animado
  - Botao "Cancelar" habilitado

---

#### CN-FE-02 - Exibir preview de texto extraido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** OCR concluido
- **Dados de Entrada:** MSW mock: { status: "COMPLETED", texto: "Certidao de Nascimento..." }
- **Acao:** Renderizar TextoExtraidoPreview
- **Resultado Esperado:**
  - Texto exibido em componente de leitura
  - Scroll vertical disponivel
  - Botao "Editar Texto" visivel
  - Confidence badge (85%) exibido

---

#### CN-FE-03 - Editar texto extraido manualmente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Texto OCR exibido
- **Dados de Entrada:** Click em "Editar Texto"
- **Acao:** Abrir editor
- **Resultado Esperado:**
  - Editor de texto aparece
  - Texto carregado no editor
  - Botoes "Salvar" e "Cancelar" visiveis
  - Highlight de diferencas (se aplicavel)

---

#### CN-FE-04 - Salvar edicao manual de texto

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Texto editado
- **Dados de Entrada:** Alteracoes no texto
- **Acao:** Click em "Salvar"
- **Resultado Esperado:**
  - MSW intercepta PUT /api/ocr/results/{id}
  - Toast de sucesso aparece
  - Editor fecha
  - Preview atualizado com novo texto

---

#### CN-FE-05 - Exibir confidence score visual

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** OCR concluido
- **Dados de Entrada:** MSW mock: { confidence: 92.5 }
- **Acao:** Renderizar badge de confianca
- **Resultado Esperado:**
  - Badge verde se > 80%
  - Badge amarelo se 50-80%
  - Badge vermelho se < 50%
  - Percentual exibido
  - Tooltip com explicacao

---

#### CN-FE-06 - Indicador de revisao manual necessaria

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** OCR com baixa confianca
- **Dados de Entrada:** MSW mock: { confidence: 45, requires_review: true }
- **Acao:** Renderizar alerta
- **Resultado Esperado:**
  - Alerta amarelo visivel
  - Mensagem "Revisao manual recomendada"
  - Icone de atencao
  - Botao "Revisar Agora" destacado

---

#### CN-FE-07 - Historico de reprocessamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Documento reprocessado
- **Dados de Entrada:** MSW mock: historico com 2 processamentos
- **Acao:** Abrir historico
- **Resultado Esperado:**
  - Timeline de processamentos
  - Data, motor, confidence de cada um
  - Botao "Comparar" entre versoes
  - Versao atual destacada

---

#### CN-FE-08 - Botao "Reprocessar OCR"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento com OCR concluido
- **Dados de Entrada:** N/A
- **Acao:** Click em "Reprocessar OCR"
- **Resultado Esperado:**
  - Modal de configuracao aparece
  - Selecao de motor (Tesseract, AWS Textract)
  - Selecao de idioma
  - Botao "Confirmar Reprocessamento"

---

#### CN-FE-09 - Paginas processadas em multipaginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** PDF com 10 paginas
- **Dados de Entrada:** MSW mock: paginas_processadas: 5, paginas_total: 10
- **Acao:** Exibir progresso
- **Resultado Esperado:**
  - Indicador "5 de 10 paginas"
  - Barra de progresso em 50%
  - Lista de paginas com status individual
  - Check verde nas concluidas

---

#### CN-FE-10 - Notificacao de OCR concluido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** OCR em background
- **Dados de Entrada:** MSW mock: status muda para COMPLETED
- **Acao:** Polling ou WebSocket
- **Resultado Esperado:**
  - Notificacao toast aparece
  - Mensagem "OCR concluido com sucesso"
  - Link para visualizar resultado
  - Auto-close apos 5s

---

### Cenarios Negativos

#### CN-FE-11 - Exibir erro de OCR falhado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** OCR falhou
- **Dados de Entrada:** MSW mock: { status: "FAILED", error: "TIMEOUT" }
- **Acao:** Renderizar estado de erro
- **Resultado Esperado:**
  - Badge vermelho "Falha no OCR"
  - Mensagem de erro detalhada
  - Botao "Tentar Novamente"
  - Botao "Relatar Problema"

---

#### CN-FE-12 - Timeout de requisicao de status

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API lenta
- **Dados de Entrada:** MSW delay de 10s
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Spinner visivel durante espera
  - Mensagem "Verificando status..."
  - Timeout apos 30s
  - Mensagem de erro amigavel

---

#### CN-FE-13 - Motor OCR indisponivel (UI)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** AWS Textract offline
- **Dados de Entrada:** MSW mock: { error: "ENGINE_UNAVAILABLE" }
- **Acao:** Renderizar alerta
- **Resultado Esperado:**
  - Alerta amarelo
  - Mensagem "Motor OCR temporariamente indisponivel"
  - Sugestao de motor alternativo
  - Botao "Usar Tesseract"

---

#### CN-FE-14 - Validacao de texto vazio ao salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Editor aberto
- **Dados de Entrada:** Texto apagado completamente
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Validacao bloqueia
  - Mensagem "Texto nao pode estar vazio"
  - Botao "Salvar" desabilitado
  - Foco volta ao editor

---

#### CN-FE-15 - Erro ao carregar preview

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API retorna erro
- **Dados de Entrada:** MSW mock HTTP 500
- **Acao:** Tentar carregar preview
- **Resultado Esperado:**
  - Mensagem de erro
  - Botao "Recarregar"
  - Fallback para modo texto

---

#### CN-FE-16 - Confidence muito baixa (< 30%)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** OCR com qualidade ruim
- **Dados de Entrada:** MSW mock: { confidence: 25 }
- **Acao:** Exibir alerta critico
- **Resultado Esperado:**
  - Badge vermelho
  - Alerta destacado
  - Mensagem "Qualidade muito baixa"
  - Recomendacao de reprocessamento

---

#### CN-FE-17 - Cancelamento de job falha

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Job muito avancado
- **Dados de Entrada:** MSW mock HTTP 409 Conflict
- **Acao:** Tentar cancelar
- **Resultado Esperado:**
  - Mensagem "Job nao pode ser cancelado"
  - Explicacao: "Processamento quase concluido"

---

#### CN-FE-18 - Erro de permissao ao editar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem permissao
- **Dados de Entrada:** MSW mock HTTP 403
- **Acao:** Tentar editar texto
- **Resultado Esperado:**
  - Modal bloqueado
  - Mensagem "Sem permissao para editar"
  - Botao "Editar" desabilitado

---

## Cenarios de Borda

#### CN-FE-19 - Texto muito longo (> 10.000 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** OCR extraiu texto enorme
- **Dados de Entrada:** Texto de 15.000 caracteres
- **Acao:** Renderizar preview
- **Resultado Esperado:**
  - Scroll funcional
  - Performance mantida
  - Virtualizacao se necessario
  - Contador de caracteres

---

#### CN-FE-20 - Multiplos cliques em "Salvar"

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Editor aberto
- **Dados de Entrada:** 5 cliques rapidos
- **Acao:** Clicar multiplas vezes
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce funciona

---

#### CN-FE-21 - Documento com 100 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** PDF enorme
- **Dados de Entrada:** 100 paginas
- **Acao:** Exibir lista de paginas
- **Resultado Esperado:**
  - Lista paginada (10 por vez)
  - Ou virtualizacao
  - Performance mantida

---

#### CN-FE-22 - Offline durante processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** OCR em andamento
- **Dados de Entrada:** Rede cai
- **Acao:** Perder conexao
- **Resultado Esperado:**
  - Mensagem "Sem conexao"
  - Retry automatico ao reconectar
  - Estado preservado

---

#### CN-FE-23 - Comparar 2 versoes de texto

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** 2 processamentos
- **Dados de Entrada:** Click em "Comparar"
- **Acao:** Exibir diff
- **Resultado Esperado:**
  - Diff side-by-side
  - Highlight de diferencas
  - Vermelho: removido
  - Verde: adicionado

---

## Cenarios de Acessibilidade

#### CN-FE-24 - Navegacao por teclado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Componente renderizado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar elementos
- **Resultado Esperado:**
  - Ordem logica
  - Foco visivel
  - Todos botoes acessiveis

---

#### CN-FE-25 - ARIA labels em badges

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Status badges
- **Dados de Entrada:** Inspecao DOM
- **Acao:** Verificar ARIA
- **Resultado Esperado:**
  - aria-label="Status: Processando"
  - aria-live para mudancas
  - role="status"

---

#### CN-FE-26 - Contraste de cores em badges

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Badges visiveis
- **Dados de Entrada:** Analise WCAG
- **Acao:** Verificar contraste
- **Resultado Esperado:**
  - Contraste >= 4.5:1
  - Verde/vermelho com icones
  - Nao depende so de cor

---

## Cenarios de Performance Visual

#### CN-FE-27 - Tempo de renderizacao do preview

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Texto grande
- **Dados de Entrada:** 5.000 caracteres
- **Acao:** Renderizar preview
- **Resultado Esperado:**
  - Renderizacao < 500ms
  - Nenhum lag visivel

---

#### CN-FE-28 - Atualizacao em tempo real do progresso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** OCR em processamento
- **Dados de Entrada:** Polling a cada 2s
- **Acao:** Atualizar barra
- **Resultado Esperado:**
  - Animacao suave
  - Nenhum flicker
  - CPU < 10%

---

#### CN-FE-29 - Lazy loading de historico

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Historico grande
- **Dados de Entrada:** 50 processamentos
- **Acao:** Abrir historico
- **Resultado Esperado:**
  - Carrega primeiros 10
  - Scroll infinito
  - Performance mantida

---

#### CN-FE-30 - Responsividade em mobile

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport 375px
- **Dados de Entrada:** N/A
- **Acao:** Renderizar em mobile
- **Resultado Esperado:**
  - Layout empilhado
  - Botoes acessiveis
  - Texto legivel
  - Scroll funcional

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Framework |
|---------|-----|-----------|-----------|
| CN-FE-01 | UC01 | Positivo | Jest + RTL + MSW |
| CN-FE-02 | UC01 | Positivo | Jest + RTL + MSW |
| CN-FE-03 | UC01 | Positivo | Jest + RTL |
| CN-FE-11 | UC04 | Negativo | Jest + RTL + MSW |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
