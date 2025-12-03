# Cenarios de Teste Backend - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**UC Relacionado:** UC-RF053
**Tipo:** Backend (API/Engine)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Deteccao) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 10 | CN-BE-16 a CN-BE-25 |
| Borda (Limites) | 8 | CN-BE-26 a CN-BE-33 |
| Seguranca | 12 | CN-BE-34 a CN-BE-45 |
| Performance | 5 | CN-BE-46 a CN-BE-50 |
| **TOTAL** | **50** | - |

---

## UC01 - Configurar Regras de Deteccao

### Cenarios Positivos

#### CN-BE-01 - Criar regra de deteccao customizada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin autenticado
- **Dados de Entrada:** Configuracao de regra BRUTE_FORCE
- **Acao:** POST /api/anomalias/regras
- **Resultado Esperado:**
  - HTTP 201 Created
  - Regra criada com threshold configuravel
  - Regra ativa automaticamente
  - tenant_id injetado automaticamente

---

#### CN-BE-02 - Atualizar threshold de regra existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Regra BRUTE_FORCE ja existe
- **Dados de Entrada:** threshold de 5 para 7 tentativas
- **Acao:** PUT /api/anomalias/regras/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Threshold atualizado
  - Sistema passa a monitorar com novo valor
  - Log de alteracao registrado

---

#### CN-BE-03 - Desativar regra de deteccao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra ativa
- **Dados de Entrada:** status=INATIVO
- **Acao:** PATCH /api/anomalias/regras/{id}/status
- **Resultado Esperado:**
  - HTTP 200 OK
  - Regra desativada
  - Sistema para de monitorar essa regra
  - Historico de deteccoes mantido

---

#### CN-BE-04 - Configurar acao automatica para regra

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra criada
- **Dados de Entrada:** action=BLOQUEAR_USUARIO, duration=15min
- **Acao:** PUT /api/anomalias/regras/{id}/acoes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Acao automatica configurada
  - Duracao de bloqueio definida
  - Notificacoes configuradas

---

#### CN-BE-05 - Testar regra com dados historicos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA03 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra configurada, logs historicos existem
- **Dados de Entrada:** Periodo de teste: ultimos 7 dias
- **Acao:** POST /api/anomalias/regras/{id}/testar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Simulacao executada
  - Quantidade de anomalias que seriam detectadas retornada
  - Nenhuma acao automatica executada (modo dry-run)

---

## UC02 - Detectar Anomalia em Tempo Real

### Cenarios Positivos

#### CN-BE-06 - Detectar brute force (multiplas falhas de login)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra BRUTE_FORCE ativa (5 tentativas em 5 min)
- **Dados de Entrada:** 7 tentativas de login falhadas em 3 minutos
- **Acao:** Engine de deteccao processa eventos
- **Resultado Esperado:**
  - Anomalia detectada apos 5a tentativa
  - Severidade: CRITICA
  - Registro de anomalia criado
  - Threshold excedido documentado
  - Metadados: usuario, IP, timestamp

---

#### CN-BE-07 - Detectar mass download

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra MASS_DOWNLOAD ativa (50 docs em 10 min)
- **Dados de Entrada:** Usuario baixa 65 documentos em 8 minutos
- **Acao:** Engine monitora eventos de download
- **Resultado Esperado:**
  - Anomalia detectada apos 50o download
  - Severidade: ALTA
  - Lista de documentos baixados registrada
  - IP e sessao identificados

---

#### CN-BE-08 - Detectar acesso fora do horario

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Regra OFF_HOURS_ACCESS ativa (permitido 6h-22h)
- **Dados de Entrada:** Login as 23:30
- **Acao:** Engine verifica timestamp
- **Resultado Esperado:**
  - Anomalia detectada
  - Severidade: MEDIA
  - Horario do acesso registrado
  - Usuario e IP documentados

---

#### CN-BE-09 - Detectar IP de localizacao incomum

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Regra UNUSUAL_IP ativa, usuario acessa normalmente do Brasil
- **Dados de Entrada:** Login de IP da Russia
- **Acao:** Engine compara geolocalizacao
- **Resultado Esperado:**
  - Anomalia detectada
  - Severidade: ALTA
  - Pais de origem e destino comparados
  - Historico de IPs do usuario consultado

---

#### CN-BE-10 - Detectar sessoes multiplas simultaneas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra MULTIPLE_SESSIONS ativa (max 3)
- **Dados de Entrada:** Usuario abre 5 sessoes em dispositivos diferentes
- **Acao:** Engine conta sessoes ativas
- **Resultado Esperado:**
  - Anomalia detectada na 4a sessao
  - Severidade: MEDIA
  - IPs de todas as sessoes registrados
  - Dispositivos identificados (via User-Agent)

---

#### CN-BE-11 - Detectar tentativa de elevacao de privilegio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra PRIVILEGE_ESCALATION ativa
- **Dados de Entrada:** Usuario tenta acessar endpoint de admin sem permissao
- **Acao:** Engine monitora tentativas de acesso
- **Resultado Esperado:**
  - Anomalia detectada imediatamente
  - Severidade: CRITICA
  - Endpoint tentado documentado
  - Perfil atual e perfil necessario comparados

---

#### CN-BE-12 - Detectar exfiltracao de dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra DATA_EXFILTRATION ativa (>100 registros exportados)
- **Dados de Entrada:** Usuario exporta 250 registros de uma vez
- **Acao:** Engine monitora exportacoes
- **Resultado Esperado:**
  - Anomalia detectada
  - Severidade: CRITICA
  - Tipo de dados exportados registrado
  - Volume de dados documentado

---

#### CN-BE-13 - Detectar tentativa cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Regra CROSS_TENANT ativa
- **Dados de Entrada:** Usuario do Tenant A tenta acessar recurso do Tenant B
- **Acao:** Engine monitora tentativas cross-tenant
- **Resultado Esperado:**
  - Anomalia detectada imediatamente
  - Severidade: CRITICA
  - tenant_id do token vs tenant_id do recurso registrados
  - Log de seguranca adicional criado

---

#### CN-BE-14 - Classificacao automatica de severidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Regras com thresholds diferentes
- **Dados de Entrada:** Eventos com niveis variaveis de excesso
- **Acao:** Engine classifica severidade
- **Resultado Esperado:**
  - 50-70% threshold: BAIXA
  - 70-90% threshold: MEDIA
  - 90-100% threshold: ALTA
  - >100% threshold: CRITICA

---

#### CN-BE-15 - Enriquecimento de dados da anomalia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Anomalia detectada
- **Dados de Entrada:** Evento de login suspeito
- **Acao:** Engine enriquece dados
- **Resultado Esperado:**
  - Geolocalizacao do IP adicionada
  - User-Agent parseado (browser, OS)
  - Historico do usuario consultado
  - Contexto completo armazenado

---

## UC03 - Enviar Alerta de Anomalia

### Cenarios Positivos

#### CN-BE-16 - Enviar alerta por email (severidade critica)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Anomalia critica detectada, admin configurado
- **Dados de Entrada:** Anomalia BRUTE_FORCE critica
- **Acao:** Sistema dispara alerta
- **Resultado Esperado:**
  - Email enviado para admin
  - Template correto aplicado
  - Detalhes da anomalia no corpo
  - Links para investigacao incluidos
  - Envio registrado

---

#### CN-BE-17 - Enviar alerta por webhook

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Webhook configurado
- **Dados de Entrada:** Anomalia detectada
- **Acao:** Sistema chama webhook
- **Resultado Esperado:**
  - HTTP POST enviado ao webhook
  - JSON com estrutura padrao
  - Retry em caso de falha (3 tentativas)
  - Envio registrado

---

#### CN-BE-18 - Consolidar multiplos alertas similares

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** 5 anomalias similares em 10 minutos
- **Dados de Entrada:** Multiplas tentativas brute force do mesmo IP
- **Acao:** Sistema consolida alertas
- **Resultado Esperado:**
  - Unico alerta enviado
  - Resumo de todas as tentativas
  - Evita spam de notificacoes
  - Contador de ocorrencias incluido

---

#### CN-BE-19 - Escalar alerta nao reconhecido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Alerta critico enviado, nao reconhecido em 30 min
- **Dados de Entrada:** Anomalia critica sem acao
- **Acao:** Sistema escalona
- **Resultado Esperado:**
  - Notificacao enviada para Super Admin
  - Marcacao de escalonamento registrada
  - Timeline de respostas documentada

---

## UC04 - Investigar Anomalia

### Cenarios Positivos

#### CN-BE-20 - Recuperar detalhes completos da anomalia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Anomalia existe
- **Dados de Entrada:** GET /api/anomalias/{id}
- **Acao:** Buscar anomalia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados completos retornados
  - Timeline de eventos incluida
  - Contexto do usuario presente
  - Isolamento de tenant aplicado

---

#### CN-BE-21 - Marcar anomalia como falso positivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Anomalia em investigacao
- **Dados de Entrada:** PATCH /api/anomalias/{id}/resolucao
- **Acao:** Marcar como falso positivo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para FALSO_POSITIVO
  - Justificativa obrigatoria registrada
  - Modelo de ML ajustado (opcional)
  - Admin que marcou documentado

---

#### CN-BE-22 - Confirmar incidente e bloquear usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Anomalia confirmada como ataque real
- **Dados de Entrada:** Decisao: CONFIRMAR_INCIDENTE, acao: BLOQUEAR_USUARIO
- **Acao:** POST /api/anomalias/{id}/acoes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Usuario bloqueado
  - Sessoes invalidadas
  - Notificacao enviada ao usuario
  - Resolucao registrada

---

#### CN-BE-23 - Correlacionar anomalias relacionadas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Multiplas anomalias do mesmo usuario
- **Dados de Entrada:** GET /api/anomalias/{id}/correlacionadas
- **Acao:** Buscar anomalias relacionadas
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de anomalias correlacionadas
  - Criterios de correlacao: usuario, IP, janela temporal
  - Padroes identificados

---

## UC05 - Visualizar Dashboard de Seguranca

### Cenarios Positivos

#### CN-BE-24 - Recuperar metricas do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin autenticado
- **Dados de Entrada:** GET /api/anomalias/dashboard
- **Acao:** Buscar metricas
- **Resultado Esperado:**
  - HTTP 200 OK
  - Total de anomalias abertas
  - Anomalias por severidade
  - Top regras violadas
  - Taxa de falsos positivos
  - Tempo medio de resolucao

---

#### CN-BE-25 - Filtrar anomalias por periodo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Anomalias existem
- **Dados de Entrada:** GET /api/anomalias?startDate=2025-11-01&endDate=2025-11-30
- **Acao:** Filtrar por periodo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas anomalias do periodo retornadas
  - Paginacao funcionando
  - Filtro de tenant aplicado

---

## UC06 - Bloquear Acesso Automatico

### Cenarios Positivos

#### CN-BE-26 - Bloquear usuario automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |

- **Pre-condicao:** Anomalia critica, acao automatica configurada
- **Dados de Entrada:** BRUTE_FORCE detectado, acao=BLOQUEAR_USUARIO
- **Acao:** Sistema executa bloqueio
- **Resultado Esperado:**
  - Usuario bloqueado por 15 minutos
  - Sessoes ativas invalidadas
  - Registro de bloqueio criado
  - Notificacao enviada ao usuario e admin

---

#### CN-BE-27 - Bloquear IP automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Anomalia critica, acao=BLOQUEAR_IP
- **Dados de Entrada:** IP 192.168.1.100 envolvido em ataque
- **Acao:** Sistema adiciona IP a blocklist
- **Resultado Esperado:**
  - IP adicionado a tabela de bloqueio
  - Duracao do bloqueio definida
  - Proximas tentativas desse IP rejeitadas
  - Log de bloqueio registrado

---

#### CN-BE-28 - Requerer MFA em comportamento suspeito

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Anomalia media, acao=REQUERER_MFA
- **Dados de Entrada:** UNUSUAL_IP detectado
- **Acao:** Sistema marca usuario para MFA
- **Resultado Esperado:**
  - Flag MFA_REQUIRED ativada para usuario
  - Proximo login exige verificacao adicional
  - Notificacao enviada ao usuario
  - Validade da flag: 24 horas

---

#### CN-BE-29 - Desbloqueio automatico apos duracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario bloqueado temporariamente (15 min)
- **Dados de Entrada:** Job de desbloqueio executado
- **Acao:** Sistema verifica bloqueios expirados
- **Resultado Esperado:**
  - Usuario desbloqueado automaticamente
  - Flag de bloqueio removida
  - Log de desbloqueio registrado
  - Usuario pode fazer login novamente

---

## Cenarios Negativos (Validacoes)

#### CN-BE-30 - Criar regra com threshold invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tentativa de criar regra
- **Dados de Entrada:** threshold=-5 (negativo)
- **Acao:** POST /api/anomalias/regras
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Threshold deve ser maior que zero"
  - Regra nao criada

---

#### CN-BE-31 - Atualizar regra de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, regra do Tenant B
- **Dados de Entrada:** PUT /api/anomalias/regras/{id-tenant-b}
- **Acao:** Tentar atualizar regra de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Regra nao modificada
  - Log de seguranca registrado

---

#### CN-BE-32 - Marcar anomalia sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Tentativa de resolver anomalia
- **Dados de Entrada:** Decisao sem campo justificativa
- **Acao:** PATCH /api/anomalias/{id}/resolucao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Justificativa obrigatoria"
  - Anomalia nao resolvida

---

#### CN-BE-33 - Acessar anomalia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, anomalia do Tenant B
- **Dados de Entrada:** GET /api/anomalias/{id-tenant-b}
- **Acao:** Tentar acessar anomalia de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO registrado

---

## Cenarios de Borda

#### CN-BE-34 - Deteccao com threshold exatamente no limite

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra com threshold=5
- **Dados de Entrada:** Exatamente 5 tentativas
- **Acao:** Engine verifica threshold
- **Resultado Esperado:**
  - Anomalia NAO detectada (apenas apos exceder)
  - OU detectada se regra for >= ao inves de >
  - Comportamento documentado e consistente

---

#### CN-BE-35 - Multiplas anomalias simultaneas do mesmo usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario viola multiplas regras ao mesmo tempo
- **Dados de Entrada:** BRUTE_FORCE + UNUSUAL_IP + OFF_HOURS
- **Acao:** Engine processa eventos
- **Resultado Esperado:**
  - 3 anomalias separadas criadas
  - OU 1 anomalia com multiplas regras violadas
  - Correlacao entre anomalias mantida
  - Severidade mais alta prevalece

---

#### CN-BE-36 - Janela temporal de contagem expirada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Regra com janela de 5 minutos
- **Dados de Entrada:** 4 tentativas em 4 min, pausa de 2 min, 2 tentativas
- **Acao:** Engine verifica contadores
- **Resultado Esperado:**
  - Contador resetado apos janela expirar
  - Contagem reinicia do zero
  - Anomalia nao detectada

---

#### CN-BE-37 - Evento sem metadados completos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** Evento de login sem IP
- **Dados de Entrada:** Evento incompleto
- **Acao:** Engine tenta processar
- **Resultado Esperado:**
  - Evento registrado com flag de dados incompletos
  - Anomalia criada mas marcada para revisao manual
  - Enriquecimento parcial aplicado
  - Nao bloqueia pipeline de deteccao

---

## Cenarios de Seguranca

#### CN-BE-38 - Isolamento multi-tenant em deteccoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Anomalias de Tenant A e B
- **Dados de Entrada:** Usuario do Tenant A consulta anomalias
- **Acao:** GET /api/anomalias
- **Resultado Esperado:**
  - Apenas anomalias do Tenant A retornadas
  - Nenhuma anomalia do Tenant B visivel
  - Filtro de tenant aplicado automaticamente
  - Query inclui WHERE tenant_id

---

#### CN-BE-39 - Prevenir race condition em contadores

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Multiplas requisicoes simultaneas
- **Dados de Entrada:** 10 logins falhados ao mesmo tempo
- **Acao:** Engine incrementa contador
- **Resultado Esperado:**
  - Contador incrementado corretamente (atomic operation)
  - Nenhuma contagem perdida
  - Lock otimista ou pessimista aplicado
  - Deteccao consistente

---

#### CN-BE-40 - Validar permissoes para configurar regras

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com perfil Operador (sem permissao de seguranca)
- **Dados de Entrada:** Tentativa de criar regra
- **Acao:** POST /api/anomalias/regras
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Permissao insuficiente"
  - Apenas Admin pode configurar regras

---

#### CN-BE-41 - Prevenir bloqueio do ultimo admin

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario e unico admin do tenant
- **Dados de Entrada:** Anomalia critica detectada para esse admin
- **Acao:** Sistema tenta bloquear
- **Resultado Esperado:**
  - Bloqueio NAO executado
  - Alerta enviado ao Super Admin
  - Log de tentativa de bloqueio registrado
  - Admin pode continuar operando

---

#### CN-BE-42 - Sanitizar dados em alertas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Anomalia com dados sensiveis
- **Dados de Entrada:** Senha em plain text no log
- **Acao:** Sistema cria alerta
- **Resultado Esperado:**
  - Dados sensiveis mascarados
  - Senhas nunca incluidas em alertas
  - IPs parcialmente mascarados (192.168.*.*)
  - LGPD/GDPR compliance mantido

---

## Cenarios de Performance

#### CN-BE-43 - Latencia do engine de deteccao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Sistema sob carga normal
- **Dados de Entrada:** 1000 eventos/segundo
- **Acao:** Engine processa eventos
- **Resultado Esperado:**
  - Latencia media < 50ms por evento
  - P95 < 100ms
  - P99 < 200ms
  - Nenhum evento perdido

---

#### CN-BE-44 - Throughput de deteccoes simultaneas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** 10 tenants ativos, 50 regras
- **Dados de Entrada:** Pico de eventos (5000/seg)
- **Acao:** Engine processa em paralelo
- **Resultado Esperado:**
  - Sistema escala horizontalmente
  - Fila de eventos nao excede 10000
  - Tempo de processamento estavel
  - Recursos (CPU/memoria) dentro do limite

---

#### CN-BE-45 - Performance de queries de dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** 100.000 anomalias no banco
- **Dados de Entrada:** GET /api/anomalias/dashboard
- **Acao:** Calcular metricas
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Queries otimizadas com indices
  - Cache de metricas (TTL 1 min)
  - Paginacao para listagens

---

#### CN-BE-46 - Retencao e limpeza de anomalias antigas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-46 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Anomalias com mais de 90 dias
- **Dados de Entrada:** Job de limpeza executado
- **Acao:** Sistema arquiva ou deleta anomalias antigas
- **Resultado Esperado:**
  - Anomalias antigas arquivadas (storage barato)
  - OU deletadas conforme politica de retencao
  - Metricas agregadas mantidas
  - Performance de queries nao degradada

---

#### CN-BE-47 - Escalonamento de alertas sob carga

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-47 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 100 anomalias detectadas simultaneamente
- **Dados de Entrada:** Pico de deteccoes
- **Acao:** Sistema enfileira alertas
- **Resultado Esperado:**
  - Alertas processados por fila (RabbitMQ/SQS)
  - Priorizacao por severidade (critica primeiro)
  - Nenhum alerta perdido
  - SLA de envio: critico <1min, alta <5min

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | RN |
|---------|-----|-----------|------------|-----|
| CN-BE-01 | UC01 | Positivo | Alta | RN-053.1 |
| CN-BE-02 | UC01 | Positivo | Alta | RN-053.1 |
| CN-BE-06 | UC02 | Positivo | Critica | RN-053.2 |
| CN-BE-07 | UC02 | Positivo | Critica | RN-053.2 |
| CN-BE-13 | UC02 | Positivo | Critica | RN-053.2 |
| CN-BE-16 | UC03 | Positivo | Critica | RN-053.3 |
| CN-BE-20 | UC04 | Positivo | Alta | RN-053.4 |
| CN-BE-22 | UC04 | Positivo | Critica | RN-053.4 |
| CN-BE-26 | UC06 | Positivo | Critica | RN-053.4 |
| CN-BE-38 | UC02 | Seguranca | Critica | RN-001.2 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
