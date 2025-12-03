# Cenarios de Teste Frontend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**UC Relacionado:** UC-RF053
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 12 | CN-FE-01 a CN-FE-12 |
| Negativos (Erros de UI) | 8 | CN-FE-13 a CN-FE-20 |
| Borda (Comportamento Limite) | 5 | CN-FE-21 a CN-FE-25 |
| Acessibilidade | 3 | CN-FE-26 a CN-FE-28 |
| Performance Visual | 2 | CN-FE-29 a CN-FE-30 |
| **TOTAL** | **30** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> API mockada com MSW (Mock Service Worker).
> Foco em como a UI REAGE aos dados e estados.

---

## UC01 - Tela de Configuracao de Regras

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibicao da listagem de regras

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin logado, API mockada
- **Dados de Entrada:** Mock retorna 8 regras predefinidas
- **Acao:** Renderizar componente RegrasList
- **Resultado Esperado:**
  - Tabela com 8 regras exibida
  - Colunas: Nome, Tipo, Threshold, Acao, Status
  - Badge de status (Ativo/Inativo) colorido
  - Botao "Nova Regra" visivel
  - Toggle de ativo/inativo funcional

---

#### CN-FE-02 - Formulario de criacao de regra

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario clica em "Nova Regra"
- **Dados de Entrada:** N/A
- **Acao:** Renderizar modal de criacao
- **Resultado Esperado:**
  - Modal aberto com formulario
  - Select de tipo de regra (8 opcoes)
  - Campos dinamicos conforme tipo selecionado
  - Campo threshold numerico
  - Select de acao automatica
  - Checkbox "Ativar regra"
  - Botoes "Cancelar" e "Salvar"

---

#### CN-FE-03 - Campos dinamicos por tipo de regra

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de criacao aberto
- **Dados de Entrada:** Selecao de tipo BRUTE_FORCE
- **Acao:** Trocar tipo de regra no select
- **Resultado Esperado:**
  - Campos especificos para BRUTE_FORCE aparecem
  - "Tentativas Max" (numero)
  - "Janela de Tempo (min)" (numero)
  - "Duracao Bloqueio (min)" (numero)
  - Validacao de ranges aplicada

---

#### CN-FE-04 - Edicao de regra existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario clica em "Editar" em uma regra
- **Dados de Entrada:** Mock retorna dados da regra
- **Acao:** Abrir modal de edicao
- **Resultado Esperado:**
  - Modal aberto com dados preenchidos
  - Campos editaveis
  - Tipo de regra nao editavel (desabilitado)
  - Botao "Salvar Alteracoes"

---

#### CN-FE-05 - Toggle de ativar/desativar regra

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra ativa na listagem
- **Dados de Entrada:** Click no toggle
- **Acao:** Toggle switch clicado
- **Resultado Esperado:**
  - Requisicao PATCH mockada
  - Badge muda para "Inativo"
  - Toast de sucesso aparece
  - Linha da tabela fica com opacidade reduzida

---

## UC05 - Dashboard de Seguranca

### Cenarios Positivos

#### CN-FE-06 - Exibicao de indicadores principais

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Dashboard carregado, API mockada
- **Dados de Entrada:** Mock retorna metricas
- **Acao:** Renderizar DashboardSeguranca
- **Resultado Esperado:**
  - Card "Anomalias Abertas" com numero 27
  - Card "Criticas Pendentes" com numero 2 (vermelho)
  - Card "Usuarios Bloqueados" com numero 3
  - Card "Taxa Falsos Positivos" com 15%
  - Card "Tempo Medio Resolucao" com 45 min
  - Icones apropriados em cada card

---

#### CN-FE-07 - Grafico de anomalias por severidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Dashboard carregado
- **Dados de Entrada:** Mock: {CRITICA: 2, ALTA: 5, MEDIA: 12, BAIXA: 8}
- **Acao:** Renderizar widget de pizza
- **Resultado Esperado:**
  - Grafico de pizza exibido
  - 4 fatias com cores distintas
  - Legenda com cores e valores
  - Cores: Critica (vermelho), Alta (laranja), Media (amarelo), Baixa (azul)
  - Tooltip ao passar mouse

---

#### CN-FE-08 - Tabela de Top Regras Violadas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Dashboard carregado
- **Dados de Entrada:** Mock: BRUTE_FORCE (15), OFF_HOURS (8), MASS_DOWNLOAD (3)
- **Acao:** Renderizar widget
- **Resultado Esperado:**
  - Tabela ou lista ordenada
  - Nome da regra e quantidade
  - Barra de progresso visual
  - Top 5 regras mais violadas

---

#### CN-FE-09 - Mapa de ameacas (IPs suspeitos)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Dashboard carregado
- **Dados de Entrada:** Mock: IPs de Brasil, Russia, China
- **Acao:** Renderizar mapa mundial
- **Resultado Esperado:**
  - Mapa mundial exibido
  - Pins coloridos por severidade
  - Tooltip com detalhes ao passar mouse
  - Zoom e pan funcionais (opcional)

---

#### CN-FE-10 - Grafico de tendencia (ultimos 7 dias)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Dashboard carregado
- **Dados de Entrada:** Mock: 7 dias de dados
- **Acao:** Renderizar grafico de linha
- **Resultado Esperado:**
  - Grafico de linha com 7 pontos
  - Eixo X: datas
  - Eixo Y: quantidade de anomalias
  - Tooltip ao passar mouse
  - Linha de tendencia (opcional)

---

## UC04 - Listagem e Investigacao de Anomalias

### Cenarios Positivos

#### CN-FE-11 - Listagem de anomalias com filtros

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario navega para "Anomalias"
- **Dados de Entrada:** Mock retorna 20 anomalias
- **Acao:** Renderizar AnomaliasTable
- **Resultado Esperado:**
  - Tabela com 20 anomalias
  - Colunas: Data/Hora, Regra, Usuario, Severidade, Status
  - Badge de severidade colorido
  - Filtros: Severidade, Status, Periodo
  - Paginacao funcionando
  - Click na linha abre detalhes

---

#### CN-FE-12 - Painel de detalhes da anomalia

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clica em uma anomalia
- **Dados de Entrada:** Mock retorna detalhes completos
- **Acao:** Renderizar AnomaliDetalhes
- **Resultado Esperado:**
  - Modal ou painel lateral aberto
  - Resumo da anomalia (ID, severidade, regra)
  - Contexto do usuario (nome, email, perfil)
  - Timeline de eventos expandida
  - Detalhes tecnicos (IP, geolocalizacao)
  - Botoes de acao: "Falso Positivo", "Confirmar", "Bloquear"

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-13 - Validacao de threshold invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario de regra aberto
- **Dados de Entrada:** Threshold = -5
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Campo destacado em vermelho
  - Mensagem "Threshold deve ser maior que zero"
  - Botao "Salvar" permanece desabilitado
  - Formulario nao submetido

---

#### CN-FE-14 - Erro ao carregar dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna erro 500
- **Dados de Entrada:** Mock simula falha
- **Acao:** Carregar dashboard
- **Resultado Esperado:**
  - Mensagem de erro amigavel exibida
  - "Erro ao carregar metricas de seguranca"
  - Botao "Tentar novamente"
  - Cards exibem estado de erro

---

#### CN-FE-15 - Listagem vazia de anomalias

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Nenhuma anomalia no periodo
- **Dados de Entrada:** Mock retorna array vazio
- **Acao:** Renderizar tabela
- **Resultado Esperado:**
  - Estado vazio exibido
  - Icone de "Nenhuma anomalia"
  - Mensagem "Nenhuma anomalia detectada"
  - Sugestao de ajustar filtros

---

#### CN-FE-16 - Timeout ao processar resolucao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario resolve anomalia, API demora
- **Dados de Entrada:** Mock simula timeout (5+ segundos)
- **Acao:** Submeter resolucao
- **Resultado Esperado:**
  - Spinner de loading durante processamento
  - Apos timeout, mensagem de erro
  - "Operacao demorou muito. Tente novamente."
  - Formulario permanece preenchido

---

#### CN-FE-17 - Validacao de justificativa obrigatoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario marca como falso positivo
- **Dados de Entrada:** Campo justificativa vazio
- **Acao:** Tentar salvar
- **Resultado Esperado:**
  - Campo destacado em vermelho
  - Mensagem "Justificativa obrigatoria"
  - Botao "Salvar" desabilitado

---

#### CN-FE-18 - Notificacao de alerta em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario no dashboard, WebSocket mockado
- **Dados de Entrada:** Mock envia evento de nova anomalia critica
- **Acao:** Simular push de alerta
- **Resultado Esperado:**
  - Notificacao push aparece no canto superior direito
  - Badge vermelho de "Novo" no menu Anomalias
  - Som de alerta (opcional)
  - Click na notificacao abre detalhes

---

#### CN-FE-19 - Badge de contador de anomalias criticas

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** 2 anomalias criticas pendentes
- **Dados de Entrada:** Mock retorna contador
- **Acao:** Renderizar menu lateral
- **Resultado Esperado:**
  - Badge vermelho com numero "2" no item "Anomalias"
  - Badge visivel mesmo quando menu colapsado
  - Badge desaparece quando todas resolvidas

---

#### CN-FE-20 - Confirmacao antes de bloquear usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario seleciona "Bloquear Usuario"
- **Dados de Entrada:** Click no botao
- **Acao:** Abrir modal de confirmacao
- **Resultado Esperado:**
  - Modal de confirmacao exibido
  - Mensagem "Tem certeza que deseja bloquear?"
  - Detalhes do impacto (sessoes invalidadas)
  - Botoes "Cancelar" e "Confirmar Bloqueio"
  - Botao de confirmar em vermelho

---

## Cenarios de Borda

#### CN-FE-21 - Multiplas anomalias do mesmo usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** 5 anomalias do mesmo usuario
- **Dados de Entrada:** Mock retorna dados
- **Acao:** Exibir painel de detalhes
- **Resultado Esperado:**
  - Secao "Anomalias Relacionadas" visivel
  - Lista com 4 outras anomalias do usuario
  - Link "Ver todas" se houver mais

---

#### CN-FE-22 - Threshold com valor muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Formulario de regra
- **Dados de Entrada:** Threshold = 999999
- **Acao:** Salvar
- **Resultado Esperado:**
  - Validacao aceita ou rejeita conforme limite
  - Se aceito, aviso "Valor muito alto pode nao detectar anomalias"

---

#### CN-FE-23 - Dashboard sem dados (primeiro acesso)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant novo, sem anomalias
- **Dados de Entrada:** Mock retorna zeros
- **Acao:** Renderizar dashboard
- **Resultado Esperado:**
  - Cards exibem "0"
  - Graficos vazios com mensagem
  - "Nenhuma anomalia detectada ainda"
  - Call-to-action para configurar regras

---

#### CN-FE-24 - Filtro de data com periodo muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Filtro de periodo
- **Dados de Entrada:** Ultimos 365 dias
- **Acao:** Aplicar filtro
- **Resultado Esperado:**
  - Loading state prolongado
  - OU aviso "Periodo muito longo, considere reduzir"
  - Paginacao ajuda a lidar com volume

---

#### CN-FE-25 - Refresh automatico do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Dashboard aberto
- **Dados de Entrada:** Polling a cada 30 segundos
- **Acao:** Aguardar refresh
- **Resultado Esperado:**
  - Dados atualizados sem reload da pagina
  - Indicador visual de "Atualizado agora"
  - Nenhum flicker ou jump

---

## Cenarios de Acessibilidade

#### CN-FE-26 - Navegacao por teclado no dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-26 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Dashboard carregado
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar por elementos
- **Resultado Esperado:**
  - Ordem logica de tabulacao
  - Foco visivel em cada elemento
  - Cards, botoes e links acessiveis

---

#### CN-FE-27 - ARIA labels em graficos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-27 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Dashboard com graficos
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Graficos tem `role="img"`
  - `aria-label` descritivo
  - Leitores de tela conseguem interpretar

---

#### CN-FE-28 - Contraste de cores por severidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-28 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC04, UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Badges de severidade
- **Dados de Entrada:** Analise de contraste
- **Acao:** Verificar WCAG AA
- **Resultado Esperado:**
  - Contraste minimo 4.5:1
  - Cores distinguiveis para daltonicos
  - Icones adicionais alem de cores

---

## Cenarios de Performance Visual

#### CN-FE-29 - Tempo de renderizacao do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-29 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Primeira carga
- **Dados de Entrada:** N/A
- **Acao:** Medir tempo de renderizacao
- **Resultado Esperado:**
  - First Contentful Paint < 1.5s
  - Dashboard interativo em < 2s
  - Skeleton loading durante carga

---

#### CN-FE-30 - Responsividade da tabela em mobile

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-30 |
| **Categoria** | Performance |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Viewport mobile (375px)
- **Dados de Entrada:** N/A
- **Acao:** Renderizar em mobile
- **Resultado Esperado:**
  - Tabela responsiva (cards ou accordion)
  - Scroll horizontal funcional
  - Colunas priorizadas (ocultar menos importantes)

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework |
|---------|-----|-----------|------------|-----------|
| CN-FE-01 | UC01 | Positivo | Alta | Jest + React Testing Library |
| CN-FE-06 | UC05 | Positivo | Critica | Jest + MSW |
| CN-FE-11 | UC04 | Positivo | Critica | Jest + MSW |
| CN-FE-12 | UC04 | Positivo | Critica | Jest + MSW |
| CN-FE-13 | UC01 | Negativo | Alta | Jest + React Testing Library |
| CN-FE-14 | UC05 | Negativo | Alta | Jest + MSW |
| CN-FE-18 | UC03 | Positivo | Alta | Jest + WebSocket Mock |
| CN-FE-20 | UC04 | Negativo | Critica | Jest + React Testing Library |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
