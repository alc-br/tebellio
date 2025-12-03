# Cenarios de Teste Frontend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**UC Relacionado:** UC-RF052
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
> API sempre MOCKADA com MSW.
> Foco em: como a tela REAGE as respostas da API.
> Backend: geracao de relatorios, queries, calculos, exportacao
> Frontend: interface de filtros, visualizacao, graficos, download, loading states

---

## UC01 - Tela de Configuracao de Relatorios

### Cenarios Positivos

#### CN-FE-01 - Exibicao inicial do formulario de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario admin logado
- **Dados de Entrada:** N/A
- **Acao:** Acessar pagina de configuracoes
- **Resultado Esperado:**
  - Formulario de configuracao visivel
  - Select de tipo de relatorio com opcoes
  - Select de periodicidade (Diario, Semanal, Mensal)
  - Campo de horario
  - Select de formato (PDF, Excel)
  - Campo multiplo de destinatarios
  - Toggle ativo/inativo
  - Botao "Salvar" habilitado

---

#### CN-FE-02 - Preencher formulario de relatorio diario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de configuracao carregado
- **Dados de Entrada:** Selecoes do usuario
- **Acao:** Preencher todos os campos
- **Resultado Esperado:**
  - Campos preenchidos corretamente
  - Validacao em tempo real funcionando
  - Preview do horario de envio exibido
  - Botao "Salvar" permanece habilitado

---

#### CN-FE-03 - Submeter configuracao com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 201 Created
- **Dados de Entrada:** Formulario valido
- **Acao:** Clicar em "Salvar"
- **Resultado Esperado:**
  - Loading state ativado
  - Toast de sucesso aparece
  - Mensagem "Configuracao salva com sucesso"
  - Proxima execucao exibida
  - Redirect para listagem de configuracoes

---

#### CN-FE-04 - Listar configuracoes existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna lista de configuracoes
- **Dados de Entrada:** GET /api/relatorios/configuracoes
- **Acao:** Acessar listagem
- **Resultado Esperado:**
  - Tabela com configuracoes carregada
  - Colunas: Tipo, Periodicidade, Destinatarios, Status, Proxima Execucao
  - Acoes: Editar, Desativar, Testar, Excluir
  - Paginacao funcional

---

#### CN-FE-05 - Testar configuracao antes de salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario preenchido
- **Dados de Entrada:** Click em "Testar"
- **Acao:** Enviar teste
- **Resultado Esperado:**
  - Modal de confirmacao aparece
  - Loading durante envio
  - Toast "Email de teste enviado"
  - Formulario nao e salvo

---

## UC02 - Tela de Geracao sob Demanda

### Cenarios Positivos

#### CN-FE-06 - Exibir formulario de geracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** N/A
- **Acao:** Acessar "Gerar Relatorio"
- **Resultado Esperado:**
  - Select de tipo de relatorio
  - Date pickers para inicio/fim
  - Opcoes de periodo predefinido (Hoje, Semana, Mes)
  - Filtros opcionais (competencia, usuario)
  - Select de formato
  - Checkbox "Incluir graficos"
  - Select de nivel de detalhe
  - Botao "Gerar" habilitado

---

#### CN-FE-07 - Gerar relatorio com loading

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada com delay de 2s
- **Dados de Entrada:** Formulario valido
- **Acao:** Click em "Gerar"
- **Resultado Esperado:**
  - Botao fica desabilitado
  - Spinner de loading visivel
  - Texto "Gerando relatorio..."
  - Progress bar animado
  - Apos 2s: relatorio gerado

---

#### CN-FE-08 - Exibir preview do relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Relatorio gerado com sucesso
- **Dados de Entrada:** Response mockado
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Card com resumo do relatorio
  - Metricas principais visiveis (Total Atos, Uploads, etc)
  - Botao "Baixar PDF" ou "Baixar Excel"
  - Botao "Enviar por Email"
  - Tamanho do arquivo exibido
  - Data de expiracao visivel

---

#### CN-FE-09 - Download de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Relatorio gerado
- **Dados de Entrada:** Click em "Baixar"
- **Acao:** Iniciar download
- **Resultado Esperado:**
  - Download iniciado
  - Nome do arquivo: relatorio_atividade_20251201.pdf
  - Toast "Download iniciado"
  - Arquivo salvo localmente (simulado no teste)

---

#### CN-FE-10 - Selecao de periodo predefinido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario de geracao carregado
- **Dados de Entrada:** Click em "Hoje"
- **Acao:** Selecionar periodo
- **Resultado Esperado:**
  - Data inicio = hoje
  - Data fim = hoje
  - Campos de data preenchidos automaticamente

---

## UC03 - Dashboard de Atividade

### Cenarios Positivos

#### CN-FE-11 - Carregar dashboard com metricas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna metricas
- **Dados de Entrada:** GET /dashboard/metricas
- **Acao:** Acessar dashboard
- **Resultado Esperado:**
  - Cards de KPIs carregados
  - Atos Hoje: 45 (+12% vs ontem)
  - Usuarios Online: 3
  - Uploads: 123 (-5%)
  - Erros: 2 (-50%)
  - Storage: 75% usado
  - Comparativos com icones (seta cima/baixo)

---

#### CN-FE-12 - Renderizar grafico de tendencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna pontos do grafico
- **Dados de Entrada:** Dados de 7 dias
- **Acao:** Renderizar grafico
- **Resultado Esperado:**
  - Grafico de linha renderizado
  - 7 pontos visiveis
  - Eixo X: datas
  - Eixo Y: valores
  - Tooltip ao passar mouse
  - Legenda visivel

---

### Cenarios Negativos

#### CN-FE-13 - Erro ao criar configuracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 400 Bad Request
- **Dados de Entrada:** Email invalido
- **Acao:** Submeter formulario
- **Resultado Esperado:**
  - Toast de erro aparece (vermelho)
  - Mensagem "Email invalido: email-invalido"
  - Campo de email destacado em vermelho
  - Botao "Salvar" volta a ficar habilitado
  - Formulario permanece preenchido

---

#### CN-FE-14 - Erro sem permissao (403)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API retorna 403 Forbidden
- **Dados de Entrada:** Usuario sem permissao
- **Acao:** Tentar criar configuracao
- **Resultado Esperado:**
  - Modal de erro aparece
  - Mensagem "Permissao negada"
  - Orientacao para contatar admin
  - Botao "Ok" fecha modal

---

#### CN-FE-15 - Erro ao gerar relatorio sem dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** API retorna relatorio vazio
- **Dados de Entrada:** Periodo sem dados
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - Card de aviso aparece
  - Mensagem "Nenhum dado encontrado no periodo selecionado"
  - Sugestao "Tente outro periodo"
  - Botao "Selecionar outro periodo"

---

#### CN-FE-16 - Validacao de periodo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario preenche datas
- **Dados de Entrada:** data_inicio > data_fim
- **Acao:** Sair do campo (blur)
- **Resultado Esperado:**
  - Borda vermelha no campo
  - Mensagem "Data inicial deve ser anterior a data final"
  - Botao "Gerar" fica desabilitado

---

#### CN-FE-17 - Timeout na geracao de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Media |

- **Pre-condicao:** API retorna 202 Accepted
- **Dados de Entrada:** Relatorio grande
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Mensagem "Relatorio sera gerado em background"
  - "Voce sera notificado quando estiver pronto"
  - Link para acompanhar status
  - Redirect para historico

---

#### CN-FE-18 - Dashboard com erro de conexao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** API offline (simulado)
- **Dados de Entrada:** Timeout
- **Acao:** Tentar carregar dashboard
- **Resultado Esperado:**
  - Skeleton loading por 3s
  - Card de erro aparece
  - Mensagem "Erro ao carregar metricas"
  - Botao "Tentar novamente"

---

## Cenarios de Borda

#### CN-FE-19 - Multiplos destinatarios

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo de destinatarios
- **Dados de Entrada:** 5 emails
- **Acao:** Adicionar multiplos destinatarios
- **Resultado Esperado:**
  - Tags de email criadas
  - Remocao individual funciona
  - Validacao por email
  - Maximo de 10 destinatarios

---

#### CN-FE-20 - Selecao de competencia sem dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Competencia sem atividade
- **Dados de Entrada:** Selecionar competencia
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - Aviso inline "Competencia sem atividade"
  - Relatorio gerado com secao vazia
  - Nao bloqueia geracao

---

#### CN-FE-21 - Dashboard em tela pequena (mobile)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Viewport 375px
- **Dados de Entrada:** N/A
- **Acao:** Renderizar dashboard
- **Resultado Esperado:**
  - Cards empilhados verticalmente
  - Graficos responsivos
  - Scroll horizontal desabilitado
  - Todos os elementos visiveis

---

#### CN-FE-22 - Relatorio com nome muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tipo de relatorio com nome grande
- **Dados de Entrada:** Nome > 50 caracteres
- **Acao:** Exibir na lista
- **Resultado Esperado:**
  - Texto truncado com "..."
  - Tooltip mostra nome completo ao hover

---

#### CN-FE-23 - Alternar entre formatos de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Relatorio gerado em PDF
- **Dados de Entrada:** Click em "Gerar em Excel"
- **Acao:** Regenerar em outro formato
- **Resultado Esperado:**
  - Nova geracao inicia
  - Formato atualizado
  - Download com extensao correta

---

## Cenarios de Acessibilidade

#### CN-FE-24 - Navegacao por teclado no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Formulario carregado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por todos os campos
- **Resultado Esperado:**
  - Ordem de tabulacao logica
  - Todos os campos acessiveis
  - Foco visivel em cada elemento
  - Dropdowns abrem com Enter/Space

---

#### CN-FE-25 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01, UC02, UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Componentes renderizados
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Todos os campos tem `aria-label`
  - Erros tem `aria-live="polite"`
  - Graficos tem `aria-label` descritivo
  - Botoes de acao tem `aria-describedby`

---

#### CN-FE-26 - Contraste de cores adequado

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Dashboard renderizado
- **Dados de Entrada:** Analise de contraste
- **Acao:** Verificar WCAG AA
- **Resultado Esperado:**
  - Contraste minimo 4.5:1 para texto
  - Cards com borda visivel
  - Graficos com cores distintas para daltonicos

---

## Cenarios de Performance Visual

#### CN-FE-27 - Tempo de renderizacao do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Primeira carga
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Dashboard interativo em < 2s
  - Graficos renderizados em < 3s
  - Nenhum layout shift

---

#### CN-FE-28 - Skeleton loading durante carregamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Dashboard carregando
- **Dados de Entrada:** API com delay
- **Acao:** Observar carregamento
- **Resultado Esperado:**
  - Skeleton dos cards aparece
  - Skeleton do grafico aparece
  - Transicao suave para dados reais
  - Sem "flash" de conteudo

---

#### CN-FE-29 - Lazy loading de graficos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Dashboard com multiplos graficos
- **Dados de Entrada:** Scroll na pagina
- **Acao:** Rolar para baixo
- **Resultado Esperado:**
  - Graficos carregam sob demanda
  - Apenas graficos visiveis renderizados
  - Performance mantida

---

#### CN-FE-30 - Responsividade da tabela de configuracoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport mobile (375px)
- **Dados de Entrada:** N/A
- **Acao:** Renderizar tabela
- **Resultado Esperado:**
  - Tabela responsiva (cards ou scroll horizontal)
  - Acoes visiveis
  - Sem overflow de texto

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-03 | UC01 | Positivo | Critica | Jest + MSW |
| CN-FE-06 | UC02 | Positivo | Critica | Jest + React Testing Library |
| CN-FE-07 | UC02 | Positivo | Alta | Jest + MSW |
| CN-FE-11 | UC03 | Positivo | Critica | Jest + MSW |
| CN-FE-12 | UC03 | Positivo | Alta | Jest + Chart.js mocks |
| CN-FE-13 | UC01 | Negativo | Critica | Jest + MSW |
| CN-FE-17 | UC02 | Negativo | Media | Jest + MSW |
| CN-FE-24 | UC01, UC02 | Acessibilidade | Media | Jest + jest-axe |
| CN-FE-27 | UC03 | Performance | Media | Lighthouse |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
