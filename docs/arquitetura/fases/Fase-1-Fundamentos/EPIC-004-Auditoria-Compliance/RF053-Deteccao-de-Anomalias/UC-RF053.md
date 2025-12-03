# Casos de Uso - RF053

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF053 - Deteccao de Anomalias
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Configurar Regras de Deteccao | Admin define regras de anomalia |
| UC02 | Detectar Anomalia em Tempo Real | Sistema identifica comportamento anomalo |
| UC03 | Enviar Alerta de Anomalia | Sistema notifica sobre anomalia detectada |
| UC04 | Investigar Anomalia | Admin analisa e trata anomalia |
| UC05 | Visualizar Dashboard de Seguranca | Admin monitora indicadores de seguranca |
| UC06 | Bloquear Acesso Automatico | Sistema bloqueia em casos criticos |

---

## UC01 - Configurar Regras de Deteccao

### Descricao
Administrador configura regras e thresholds para deteccao de comportamentos anomalos.

### Atores
- Administrador do Cartorio
- Super Admin

### Pre-condicoes
- Usuario logado com permissao de seguranca
- Sistema de deteccao ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Seguranca > Regras de Deteccao" | - |
| 2 | - | Lista regras existentes |
| 3 | Seleciona regra para configurar | - |
| 4 | - | Exibe formulario de configuracao |
| 5 | Ajusta thresholds | - |
| 6 | Define acoes automaticas | - |
| 7 | Clica em "Salvar" | - |
| 8 | - | Valida e salva configuracao |

### Regras Predefinidas

| Regra | Descricao | Threshold Padrao |
|-------|-----------|------------------|
| BRUTE_FORCE | Multiplas falhas de login | 5 falhas em 5 min |
| MASS_DOWNLOAD | Downloads em massa | 50 docs em 10 min |
| OFF_HOURS_ACCESS | Acesso fora do horario | Apos 22h ou antes 6h |
| UNUSUAL_IP | IP de localizacao incomum | Pais diferente |
| MULTIPLE_SESSIONS | Sessoes simultaneas | > 3 sessoes |
| PRIVILEGE_ESCALATION | Tentativa de elevacao | Qualquer tentativa |
| DATA_EXFILTRATION | Exportacao massiva | > 100 registros |
| CROSS_TENANT | Acesso entre tenants | Qualquer tentativa |

### Campos de Configuracao por Regra

#### BRUTE_FORCE

| Campo | Tipo | Padrao |
|-------|------|--------|
| Tentativas Max | Numero | 5 |
| Janela Tempo | Minutos | 5 |
| Acao | Select | Bloquear 15 min |
| Notificar | Multi-select | Admin, Usuario |

#### MASS_DOWNLOAD

| Campo | Tipo | Padrao |
|-------|------|--------|
| Downloads Max | Numero | 50 |
| Janela Tempo | Minutos | 10 |
| Acao | Select | Alerta |
| Notificar | Multi-select | Admin |

#### OFF_HOURS_ACCESS

| Campo | Tipo | Padrao |
|-------|------|--------|
| Horario Inicio | Time | 06:00 |
| Horario Fim | Time | 22:00 |
| Dias Permitidos | Multi-select | Seg-Sex |
| Acao | Select | Alerta |
| Excecoes | Multi-select | Usuarios isentos |

### Acoes Automaticas

| Acao | Descricao |
|------|-----------|
| ALERTA | Apenas notifica admin |
| ALERTA_USUARIO | Notifica admin e usuario |
| BLOQUEAR_SESSAO | Encerra sessao ativa |
| BLOQUEAR_USUARIO | Bloqueia usuario temporariamente |
| BLOQUEAR_IP | Bloqueia IP de origem |
| REQUERER_MFA | Exige autenticacao adicional |

### Fluxos Alternativos

**FA01 - Criar Regra Customizada**
- **Condicao:** Admin clica em "Nova Regra"
- **Acao:** Sistema exibe wizard de criacao de regra

**FA02 - Desativar Regra**
- **Condicao:** Admin desativa regra
- **Acao:** Sistema para de monitorar, mantem historico

**FA03 - Testar Regra**
- **Condicao:** Admin clica em "Testar"
- **Acao:** Sistema simula deteccao com dados historicos

### Excecoes

**EX01 - Threshold Invalido**
- **Condicao:** Valor fora do range permitido
- **Acao:** Sistema exibe erro de validacao

**EX02 - Regra em Conflito**
- **Condicao:** Nova regra conflita com existente
- **Acao:** Sistema alerta sobre sobreposicao

### Pos-condicoes
- Regra configurada e ativa
- Sistema monitora conforme configuracao

### Regras de Negocio Aplicaveis
- RN-053.1: Thresholds configuraveis

---

## UC02 - Detectar Anomalia em Tempo Real

### Descricao
Sistema monitora continuamente eventos e identifica comportamentos que violam regras configuradas.

### Atores
- Sistema (engine de deteccao)
- Usuario (origem do comportamento)

### Pre-condicoes
- Regras de deteccao configuradas
- Sistema de monitoramento ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario executa acao no sistema | - |
| 2 | - | Evento capturado pelo monitor |
| 3 | - | Atualiza contadores/metricas |
| 4 | - | Avalia evento contra regras |
| 5 | - | Threshold excedido detectado |
| 6 | - | Classifica severidade |
| 7 | - | Cria registro de anomalia |
| 8 | - | Dispara acoes configuradas |

### Pipeline de Deteccao

```
[EVENTO] -> [PARSER] -> [ENRIQUECIMENTO] -> [AVALIACAO] -> [DECISAO]
    |           |              |                |             |
    v           v              v                v             v
  Login    Extrai dados   Adiciona IP      Compara com    Alerta/
  Download  estruturados  geolocalizacao   thresholds     Bloqueia
  Acesso
```

### Metricas Monitoradas

| Metrica | Agregacao | Janela |
|---------|-----------|--------|
| Falhas de Login | Por usuario | 5 min |
| Downloads | Por sessao | 10 min |
| Requisicoes API | Por IP | 1 min |
| Alteracoes Config | Por usuario | 1 hora |
| Acessos por IP | Por IP | 24 horas |

### Classificacao de Severidade

| Severidade | Criterio | Acao |
|------------|----------|------|
| BAIXA | Threshold 50-70% | Log apenas |
| MEDIA | Threshold 70-90% | Alerta |
| ALTA | Threshold > 90% | Alerta + monitoramento |
| CRITICA | Threshold excedido | Alerta + acao automatica |

### Fluxos Alternativos

**FA01 - Falso Positivo**
- **Condicao:** Comportamento legitimo detectado como anomalia
- **Acao:** Admin pode marcar como falso positivo, ajusta modelo

**FA02 - Escalonamento**
- **Condicao:** Anomalia critica
- **Acao:** Sistema escalona para Super Admin

### Excecoes

**EX01 - Sistema Sobrecarregado**
- **Condicao:** Muitos eventos simultaneos
- **Acao:** Sistema prioriza eventos criticos, enfileira demais

**EX02 - Dados Incompletos**
- **Condicao:** Evento sem informacoes necessarias
- **Acao:** Sistema registra com flag para analise manual

### Pos-condicoes
- Anomalia registrada
- Acoes automaticas executadas
- Responsaveis notificados

### Regras de Negocio Aplicaveis
- RN-053.2: Deteccao em tempo real

---

## UC03 - Enviar Alerta de Anomalia

### Descricao
Sistema notifica administradores e usuarios sobre anomalias detectadas atraves de multiplos canais.

### Atores
- Sistema (disparador de alertas)
- Administrador (destinatario)
- Usuario (destinatario, se configurado)

### Pre-condicoes
- Anomalia detectada
- Destinatarios configurados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Anomalia criada pelo detector |
| 2 | - | Identifica regra violada |
| 3 | - | Busca destinatarios configurados |
| 4 | - | Monta mensagem de alerta |
| 5 | - | Envia por canais habilitados |
| 6 | - | Registra envio |
| 7 | Destinatario recebe notificacao | - |

### Canais de Notificacao

| Canal | Uso | Latencia |
|-------|-----|----------|
| Push (navegador) | Alertas em tempo real | Imediato |
| Email | Todos os alertas | 1-2 min |
| SMS | Alertas criticos | Imediato |
| Webhook | Integracao externa | Imediato |
| Slack/Teams | Equipes de operacao | Imediato |

### Estrutura do Alerta

```json
{
  "id": "alrt-uuid",
  "timestamp": "2025-11-30T14:35:00Z",
  "severity": "CRITICA",
  "rule": "BRUTE_FORCE",
  "description": "Multiplas tentativas de login falharam",
  "details": {
    "usuario": "joao@cartorio.com",
    "tentativas": 7,
    "ip": "192.168.1.100",
    "localizacao": "Sao Paulo, BR"
  },
  "action_taken": "Usuario bloqueado por 15 minutos",
  "link": "https://sistema.com/anomalias/alrt-uuid"
}
```

### Template de Email

```
[ALERTA DE SEGURANCA] Anomalia Detectada

Severidade: CRITICA
Regra: Multiplas Falhas de Login (BRUTE_FORCE)
Data/Hora: 30/11/2025 14:35:00

Detalhes:
- Usuario: joao@cartorio.com
- Tentativas: 7 falhas em 5 minutos
- IP de Origem: 192.168.1.100
- Localizacao: Sao Paulo, BR

Acao Tomada: Usuario bloqueado temporariamente

[Investigar] [Desbloquear] [Marcar Falso Positivo]
```

### Regras de Envio

| Severidade | Push | Email | SMS |
|------------|------|-------|-----|
| BAIXA | Nao | Consolidado | Nao |
| MEDIA | Sim | Imediato | Nao |
| ALTA | Sim | Imediato | Nao |
| CRITICA | Sim | Imediato | Sim |

### Fluxos Alternativos

**FA01 - Consolidar Alertas**
- **Condicao:** Multiplas anomalias similares em curto periodo
- **Acao:** Sistema agrupa em um unico alerta

**FA02 - Escalar Alerta**
- **Condicao:** Alerta nao reconhecido em 30 min
- **Acao:** Sistema notifica nivel superior

### Excecoes

**EX01 - Falha no Canal**
- **Condicao:** Canal de notificacao indisponivel
- **Acao:** Sistema tenta canais alternativos

**EX02 - Destinatario Indisponivel**
- **Condicao:** Nenhum admin configurado
- **Acao:** Sistema envia para Super Admin

### Pos-condicoes
- Alerta enviado por canais configurados
- Envio registrado no log

### Regras de Negocio Aplicaveis
- RN-053.3: Alertas em tempo real

---

## UC04 - Investigar Anomalia

### Descricao
Administrador analisa anomalia detectada, coleta evidencias e toma decisao sobre tratamento.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de seguranca
- Anomalia existe e nao foi tratada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa alerta recebido | - |
| 2 | - | Exibe painel de investigacao |
| 3 | - | Carrega contexto completo |
| 4 | Analisa timeline de eventos | - |
| 5 | Consulta logs relacionados | Sistema exibe logs |
| 6 | Decide acao a tomar | - |
| 7 | Registra decisao e justificativa | - |
| 8 | Executa acao (bloquear, liberar, etc) | - |
| 9 | - | Fecha anomalia com resolucao |

### Painel de Investigacao

#### Resumo da Anomalia

| Campo | Descricao |
|-------|-----------|
| ID | Identificador unico |
| Data/Hora | Quando foi detectada |
| Regra | Regra violada |
| Severidade | Nivel de risco |
| Status | Aberta, Em analise, Resolvida |

#### Contexto do Usuario

| Campo | Descricao |
|-------|-----------|
| Nome | Nome do usuario |
| Email | Email |
| Perfil | Perfis atribuidos |
| Historico | Anomalias anteriores |
| Status | Ativo, Bloqueado |

#### Timeline de Eventos

```
14:35:00 - Login falhou (senha incorreta)
14:35:15 - Login falhou (senha incorreta)
14:35:30 - Login falhou (senha incorreta)
14:35:45 - Login falhou (conta bloqueada)
14:36:00 - ALERTA: Brute Force detectado
14:36:01 - ACAO: Usuario bloqueado automaticamente
```

### Acoes de Resolucao

| Acao | Descricao |
|------|-----------|
| Confirmar Incidente | Valida como ataque real |
| Falso Positivo | Marca como deteccao incorreta |
| Desbloquear Usuario | Libera acesso |
| Manter Bloqueio | Confirma bloqueio |
| Escalar | Envia para nivel superior |
| Solicitar Info | Contata usuario para explicacao |

### Campos de Resolucao

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Decisao | Select | Sim |
| Justificativa | Textarea | Sim |
| Acao Adicional | Select | Nao |
| Anexos | Upload | Nao |

### Fluxos Alternativos

**FA01 - Correlacionar Anomalias**
- **Condicao:** Admin busca anomalias relacionadas
- **Acao:** Sistema exibe padroes e correlacoes

**FA02 - Bloquear IP**
- **Condicao:** Admin decide bloquear IP de origem
- **Acao:** Sistema adiciona IP a blocklist

### Excecoes

**EX01 - Anomalia Ja Resolvida**
- **Condicao:** Outro admin ja tratou
- **Acao:** Sistema informa resolucao anterior

### Pos-condicoes
- Anomalia resolvida e fechada
- Acoes registradas no historico
- Metricas atualizadas

### Regras de Negocio Aplicaveis
- RN-053.4: Todas as anomalias devem ser investigadas

---

## UC05 - Visualizar Dashboard de Seguranca

### Descricao
Administrador visualiza dashboard com indicadores de seguranca e anomalias em tempo real.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de seguranca

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Seguranca > Dashboard" | - |
| 2 | - | Carrega indicadores em tempo real |
| 3 | - | Exibe metricas e graficos |
| 4 | Admin interage com widgets | Sistema atualiza dados |

### Indicadores Principais

| Indicador | Descricao |
|-----------|-----------|
| Anomalias Abertas | Total de anomalias nao resolvidas |
| Severidade Critica | Anomalias criticas pendentes |
| Usuarios Bloqueados | Usuarios com bloqueio ativo |
| Taxa de Falsos Positivos | % de alertas incorretos |
| Tempo Medio Resolucao | Tempo para resolver anomalia |

### Widgets do Dashboard

#### Widget: Anomalias por Severidade

| Severidade | Quantidade |
|------------|------------|
| Critica | 2 |
| Alta | 5 |
| Media | 12 |
| Baixa | 8 |

#### Widget: Top Regras Violadas

| Regra | Ocorrencias |
|-------|-------------|
| BRUTE_FORCE | 15 |
| OFF_HOURS | 8 |
| MASS_DOWNLOAD | 3 |

#### Widget: Mapa de Ameacas

- Mapa mundial com IPs de origem
- Pontos coloridos por severidade
- Zoom em regioes

### Graficos

| Grafico | Tipo | Dados |
|---------|------|-------|
| Tendencia | Linha | Anomalias por dia |
| Por Tipo | Pizza | Distribuicao por regra |
| Por Usuario | Barra | Top usuarios com anomalias |
| Por Horario | Heat Map | Hora x Dia da semana |

### Fluxos Alternativos

**FA01 - Drill-down**
- **Condicao:** Admin clica em metrica
- **Acao:** Sistema exibe detalhamento

**FA02 - Exportar Dashboard**
- **Condicao:** Admin clica em "Exportar"
- **Acao:** Sistema gera PDF do estado atual

### Excecoes

Nenhuma

### Pos-condicoes
- Dashboard visualizado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC06 - Bloquear Acesso Automatico

### Descricao
Sistema bloqueia automaticamente acesso em casos de anomalias criticas.

### Atores
- Sistema (engine de deteccao)
- Usuario (bloqueado)

### Pre-condicoes
- Anomalia critica detectada
- Regra configurada para bloqueio automatico

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Anomalia critica detectada |
| 2 | - | Verifica regra de acao |
| 3 | - | Acao = BLOQUEAR configurada |
| 4 | - | Invalida sessoes ativas |
| 5 | - | Marca usuario como bloqueado |
| 6 | - | Registra motivo e duracao |
| 7 | - | Envia notificacao ao usuario |
| 8 | - | Envia alerta ao admin |
| 9 | Usuario tenta acessar | - |
| 10 | - | Exibe mensagem de bloqueio |

### Tipos de Bloqueio

| Tipo | Duracao | Desbloqueio |
|------|---------|-------------|
| Temporario | 15-60 min | Automatico |
| Prolongado | 24 horas | Automatico ou manual |
| Permanente | Indefinido | Apenas manual |

### Mensagem de Bloqueio

```
Acesso Temporariamente Bloqueado

Seu acesso foi bloqueado por motivo de seguranca.

Motivo: Multiplas tentativas de login falharam
Duracao: 15 minutos
Desbloqueio: 14:50:00

Se voce nao reconhece essa atividade, entre em
contato com o administrador.
```

### Registro de Bloqueio

| Campo | Descricao |
|-------|-----------|
| Usuario | Usuario bloqueado |
| Motivo | Regra que disparou |
| Inicio | Data/hora do bloqueio |
| Duracao | Tempo de bloqueio |
| IP | IP de origem |
| Automatico | Sim/Nao |
| Anomalia | Link para anomalia |

### Fluxos Alternativos

**FA01 - Bloqueio de IP**
- **Condicao:** Regra configurada para bloquear IP
- **Acao:** Sistema adiciona IP a blocklist

**FA02 - Requerer MFA**
- **Condicao:** Acao configurada como REQUERER_MFA
- **Acao:** Sistema exige verificacao adicional

**FA03 - Desbloqueio Antecipado**
- **Condicao:** Admin desbloqueia manualmente
- **Acao:** Sistema libera acesso, registra quem desbloqueou

### Excecoes

**EX01 - Usuario Administrador**
- **Condicao:** Anomalia envolve admin principal
- **Acao:** Sistema alerta Super Admin, nao bloqueia automaticamente

**EX02 - Ultimo Admin**
- **Condicao:** Usuario e unico admin do tenant
- **Acao:** Sistema alerta mas nao bloqueia, evita lockout

### Pos-condicoes
- Usuario bloqueado
- Sessoes invalidadas
- Notificacoes enviadas
- Registro completo no log

### Regras de Negocio Aplicaveis
- RN-053.4: Acoes automaticas em casos criticos

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-053.1 | - | CN01-CN15 |
| UC02 | RN-053.2 | UC01 | CN16-CN30 |
| UC03 | RN-053.3 | UC02 | CN31-CN42 |
| UC04 | RN-053.4 | UC02 | CN43-CN55 |
| UC05 | - | UC02 | CN56-CN62 |
| UC06 | RN-053.4 | UC01, UC02 | CN63-CN75 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
