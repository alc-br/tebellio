# Casos de Uso - RF052

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF052 - Relatorios de Atividade
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Configurar Relatorio Automatico | Admin configura geracao periodica |
| UC02 | Gerar Relatorio sob Demanda | Admin gera relatorio imediato |
| UC03 | Visualizar Dashboard de Atividade | Admin visualiza metricas em tempo real |
| UC04 | Receber Relatorio por Email | Sistema envia relatorio automatico |
| UC05 | Consultar Relatorios Gerados | Admin acessa historico de relatorios |

---

## UC01 - Configurar Relatorio Automatico

### Descricao
Administrador configura a geracao automatica de relatorios de atividade com periodicidade definida.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de configuracao
- Tenant ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Relatorios" | - |
| 2 | - | Exibe lista de relatorios disponiveis |
| 3 | Seleciona relatorio para configurar | - |
| 4 | - | Exibe formulario de configuracao |
| 5 | Define periodicidade | - |
| 6 | Define destinatarios | - |
| 7 | Configura parametros especificos | - |
| 8 | Ativa relatorio | - |
| 9 | Clica em "Salvar" | - |
| 10 | - | Valida e salva configuracao |
| 11 | - | Agenda proxima execucao |

### Tipos de Relatorios Disponiveis

| Relatorio | Descricao | Metricas |
|-----------|-----------|----------|
| Atividade Diaria | Resumo das operacoes do dia | Atos, uploads, acessos |
| Acessos | Logins e tentativas | Logins, falhas, IPs |
| Uploads | Documentos carregados | Quantidade, tamanho, tipos |
| Erros | Erros e excecoes | Frequencia, tipos, impacto |
| Usuarios | Atividade por usuario | Acoes, tempo online |
| Seguranca | Eventos de seguranca | Bloqueios, alertas |

### Campos de Configuracao

| Campo | Tipo | Opcoes |
|-------|------|--------|
| Relatorio | Select | Lista de relatorios |
| Periodicidade | Select | Diario, Semanal, Mensal |
| Dia/Hora | Time | Quando executar |
| Formato | Select | PDF, Excel, HTML |
| Destinatarios | Multi-email | Lista de emails |
| Competencia | Select | Todas ou especifica |
| Ativo | Toggle | Ligado/Desligado |

### Periodicidades

| Tipo | Execucao | Dados Incluidos |
|------|----------|-----------------|
| Diario | 06:00 do dia seguinte | Ultimas 24 horas |
| Semanal | Segunda-feira 06:00 | Semana anterior (seg-dom) |
| Mensal | Dia 1, 06:00 | Mes anterior completo |

### Fluxos Alternativos

**FA01 - Testar Configuracao**
- **Condicao:** Admin clica em "Testar"
- **Acao:** Sistema gera relatorio de teste e envia

**FA02 - Duplicar Configuracao**
- **Condicao:** Admin duplica relatorio existente
- **Acao:** Sistema cria copia com novos destinatarios

**FA03 - Pausar Relatorio**
- **Condicao:** Admin desativa relatorio temporariamente
- **Acao:** Sistema para de gerar ate reativacao

### Excecoes

**EX01 - Email Invalido**
- **Condicao:** Destinatario com email invalido
- **Acao:** Sistema exibe erro de validacao

**EX02 - Sem Destinatarios**
- **Condicao:** Lista de destinatarios vazia
- **Acao:** Sistema exige ao menos um destinatario

### Pos-condicoes
- Configuracao salva
- Proxima execucao agendada

### Regras de Negocio Aplicaveis
- RN-052.1: Relatorios podem ser programados

---

## UC02 - Gerar Relatorio sob Demanda

### Descricao
Administrador gera relatorio de atividade imediatamente com parametros customizados.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de relatorios
- Dados disponiveis para o periodo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Relatorios > Gerar" | - |
| 2 | - | Exibe opcoes de relatorios |
| 3 | Seleciona tipo de relatorio | - |
| 4 | - | Exibe formulario de parametros |
| 5 | Define periodo | - |
| 6 | Define filtros (competencia, usuario) | - |
| 7 | Seleciona formato de saida | - |
| 8 | Clica em "Gerar" | - |
| 9 | - | Processa relatorio |
| 10 | - | Exibe preview ou oferece download |

### Parametros do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Tipo Relatorio | Select | Sim |
| Data Inicio | Date | Sim |
| Data Fim | Date | Sim |
| Competencia | Select | Nao (todas) |
| Usuario | Select | Nao (todos) |
| Formato | Select | Sim |
| Incluir Graficos | Checkbox | Nao |
| Nivel Detalhe | Select | Resumido/Detalhado |

### Formatos de Saida

| Formato | Descricao | Uso |
|---------|-----------|-----|
| PDF | Documento formatado | Arquivo, impressao |
| Excel | Planilha com dados | Analise, manipulacao |
| HTML | Pagina web | Visualizacao online |
| CSV | Dados brutos | Integracao, BI |

### Conteudo por Tipo de Relatorio

#### Relatorio de Atividade

| Secao | Conteudo |
|-------|----------|
| Resumo | Totais do periodo |
| Atos | Atos lavrados por competencia |
| Uploads | Documentos carregados |
| Usuarios | Top usuarios por atividade |
| Graficos | Evolucao diaria, por tipo |

#### Relatorio de Acessos

| Secao | Conteudo |
|-------|----------|
| Logins | Total de logins |
| Falhas | Tentativas falhadas |
| Usuarios | Logins por usuario |
| Horarios | Distribuicao por horario |
| Dispositivos | Tipos de dispositivos |

#### Relatorio de Erros

| Secao | Conteudo |
|-------|----------|
| Resumo | Total de erros |
| Por Tipo | Distribuicao por tipo |
| Impacto | Severidade dos erros |
| Tendencia | Evolucao no periodo |
| Top Erros | Erros mais frequentes |

### Fluxos Alternativos

**FA01 - Periodo Predefinido**
- **Condicao:** Admin seleciona "Hoje", "Semana", etc.
- **Acao:** Sistema preenche datas automaticamente

**FA02 - Enviar por Email**
- **Condicao:** Admin marca "Enviar por email"
- **Acao:** Sistema envia para destinatarios selecionados

**FA03 - Salvar Parametros**
- **Condicao:** Admin clica em "Salvar como modelo"
- **Acao:** Sistema salva para uso futuro

### Excecoes

**EX01 - Periodo Muito Longo**
- **Condicao:** Periodo > 1 ano
- **Acao:** Sistema alerta sobre tempo de geracao

**EX02 - Sem Dados**
- **Condicao:** Nenhum dado no periodo
- **Acao:** Sistema informa e sugere outro periodo

**EX03 - Timeout**
- **Condicao:** Geracao excede tempo limite
- **Acao:** Sistema oferece geracao em background

### Pos-condicoes
- Relatorio gerado
- Disponivel para download
- Geracao registrada no log

### Regras de Negocio Aplicaveis
- RN-052.2: Relatorios sob demanda disponiveis

---

## UC03 - Visualizar Dashboard de Atividade

### Descricao
Administrador visualiza dashboard com metricas de atividade em tempo real.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de relatorios

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Dashboard > Atividade" | - |
| 2 | - | Carrega metricas em tempo real |
| 3 | - | Exibe cards com KPIs principais |
| 4 | - | Exibe graficos de tendencia |
| 5 | Admin seleciona periodo | Sistema atualiza dados |
| 6 | Admin filtra por competencia | Sistema filtra metricas |

### Cards de KPIs

| KPI | Descricao | Comparativo |
|-----|-----------|-------------|
| Atos Hoje | Atos lavrados hoje | vs ontem |
| Usuarios Online | Usuarios ativos agora | vs media |
| Uploads | Documentos do dia | vs media |
| Erros | Erros nas ultimas 24h | vs media |
| Storage | Espaco utilizado | % do limite |
| Tempo Medio | Tempo medio de operacao | vs SLA |

### Graficos do Dashboard

| Grafico | Tipo | Dados |
|---------|------|-------|
| Atividade por Hora | Linha | Operacoes por hora |
| Atos por Competencia | Pizza | Distribuicao por competencia |
| Top Usuarios | Barra Horizontal | Usuarios mais ativos |
| Erros Recentes | Lista | Ultimos erros |
| Tendencia Semanal | Area | Evolucao 7 dias |

### Widgets Personalizaveis

| Widget | Configuracoes |
|--------|---------------|
| Periodo | Hoje, 7 dias, 30 dias, customizado |
| Competencia | Todas ou especifica |
| Atualizacao | Tempo real, 5 min, manual |
| Visualizacao | Card, grafico, tabela |

### Fluxos Alternativos

**FA01 - Personalizar Dashboard**
- **Condicao:** Admin clica em "Personalizar"
- **Acao:** Sistema permite reorganizar e adicionar widgets

**FA02 - Drill-down**
- **Condicao:** Admin clica em metrica
- **Acao:** Sistema exibe detalhamento

**FA03 - Exportar Dashboard**
- **Condicao:** Admin clica em "Exportar"
- **Acao:** Sistema gera PDF do estado atual

### Excecoes

**EX01 - Dados Indisponiveis**
- **Condicao:** Sistema de metricas offline
- **Acao:** Dashboard exibe dados do cache com aviso

### Pos-condicoes
- Dashboard visualizado
- Metricas atualizadas

### Regras de Negocio Aplicaveis
- RN-052.3: Metricas em tempo real

---

## UC04 - Receber Relatorio por Email

### Descricao
Sistema envia automaticamente relatorios configurados para os destinatarios.

### Atores
- Sistema (job agendado)
- Destinatario (recebe email)

### Pre-condicoes
- Relatorio automatico configurado e ativo
- Horario de execucao atingido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Job de relatorios inicia |
| 2 | - | Identifica relatorios agendados |
| 3 | - | Coleta dados do periodo |
| 4 | - | Gera relatorio no formato configurado |
| 5 | - | Monta email com anexo |
| 6 | - | Envia para cada destinatario |
| 7 | - | Registra envio bem sucedido |
| 8 | Destinatario recebe email | - |
| 9 | Destinatario baixa anexo | - |

### Estrutura do Email

```
Assunto: [GED Notarial] Relatorio de Atividade Diaria - 30/11/2025

Prezado(a),

Segue em anexo o relatorio de atividade do periodo 29/11/2025.

Resumo:
- Atos lavrados: 45
- Uploads: 123
- Usuarios ativos: 8
- Erros: 2

Para detalhes completos, consulte o anexo.

Atenciosamente,
GED Notarial
---
Este email foi gerado automaticamente.
Para alterar configuracoes, acesse o sistema.
```

### Anexos

| Formato | Nome | Tamanho Tipico |
|---------|------|----------------|
| PDF | relatorio_atividade_20251130.pdf | 200-500 KB |
| Excel | relatorio_atividade_20251130.xlsx | 100-300 KB |

### Fluxos Alternativos

**FA01 - Relatorio Vazio**
- **Condicao:** Periodo sem atividade
- **Acao:** Sistema envia email informando ausencia de dados

**FA02 - Multiplos Relatorios**
- **Condicao:** Usuario configurou varios relatorios
- **Acao:** Sistema envia emails separados

### Excecoes

**EX01 - Falha no Envio**
- **Condicao:** Email nao pode ser entregue
- **Acao:** Sistema tenta reenvio, notifica admin apos 3 falhas

**EX02 - Geracao Falha**
- **Condicao:** Erro ao gerar relatorio
- **Acao:** Sistema notifica admin, tenta na proxima execucao

### Pos-condicoes
- Relatorio enviado
- Registro de envio salvo

### Regras de Negocio Aplicaveis
- RN-052.4: Envio automatico por email

---

## UC05 - Consultar Relatorios Gerados

### Descricao
Administrador acessa historico de relatorios gerados anteriormente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de relatorios
- Relatorios gerados anteriormente

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Relatorios > Historico" | - |
| 2 | - | Lista relatorios gerados |
| 3 | Filtra por tipo, periodo | Sistema aplica filtros |
| 4 | Seleciona relatorio | - |
| 5 | - | Exibe opcoes: visualizar, baixar, reenviar |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Data/Hora | Quando foi gerado |
| Tipo | Tipo do relatorio |
| Periodo | Periodo dos dados |
| Formato | PDF, Excel, etc. |
| Tamanho | Tamanho do arquivo |
| Gerado Por | Automatico ou usuario |
| Status | Sucesso, Falha |

### Retencao de Relatorios

| Tipo | Retencao | Observacao |
|------|----------|------------|
| Automaticos | 90 dias | Regeneraveis |
| Sob Demanda | 30 dias | Usuario pode salvar |
| Marcados | Indefinido | Relatorios importantes |

### Acoes Disponiveis

| Acao | Descricao |
|------|-----------|
| Visualizar | Abre preview inline |
| Download | Baixa arquivo |
| Reenviar | Envia para emails |
| Regenerar | Gera novamente |
| Marcar | Evita exclusao automatica |
| Excluir | Remove do historico |

### Fluxos Alternativos

**FA01 - Regenerar Relatorio**
- **Condicao:** Admin clica em "Regenerar"
- **Acao:** Sistema gera novamente com mesmos parametros

**FA02 - Reenviar por Email**
- **Condicao:** Admin clica em "Reenviar"
- **Acao:** Sistema envia para destinatarios selecionados

### Excecoes

**EX01 - Relatorio Expirado**
- **Condicao:** Arquivo ja foi removido
- **Acao:** Sistema oferece opcao de regenerar

### Pos-condicoes
- Relatorio acessado ou baixado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-052.1 | - | CN01-CN12 |
| UC02 | RN-052.2 | - | CN13-CN25 |
| UC03 | RN-052.3 | - | CN26-CN35 |
| UC04 | RN-052.4 | UC01 | CN36-CN45 |
| UC05 | - | UC01, UC02 | CN46-CN52 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
