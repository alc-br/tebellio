# Cenarios de Teste Backend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**UC Relacionado:** UC-RF052
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 6 | CN-BE-28 a CN-BE-33 |
| Seguranca | 8 | CN-BE-34 a CN-BE-41 |
| Performance | 4 | CN-BE-42 a CN-BE-45 |
| **TOTAL** | **45** | - |

---

## UC01 - Configurar Relatorio Automatico

### Cenarios Positivos

#### CN-BE-01 - Criar configuracao de relatorio automatico

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado com permissao de admin
- **Dados de Entrada:** Configuracao de relatorio diario
- **Acao:** POST /api/relatorios/configuracoes
- **Resultado Esperado:**
  - HTTP 201 Created
  - Configuracao criada com tenant_id do usuario
  - Proxima execucao agendada
  - Response contem ID da configuracao
  - Job agendado no scheduler

---

#### CN-BE-02 - Listar configuracoes de relatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado, configuracoes existem
- **Dados de Entrada:** N/A
- **Acao:** GET /api/relatorios/configuracoes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista apenas configuracoes do tenant do usuario
  - Nenhuma configuracao de outro tenant retornada
  - Campos: tipo, periodicidade, destinatarios, ativo, proxima_execucao

---

#### CN-BE-03 - Atualizar configuracao de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Configuracao pertence ao tenant do usuario
- **Dados de Entrada:** PUT /api/relatorios/configuracoes/{id}
- **Acao:** Atualizar periodicidade de diario para semanal
- **Resultado Esperado:**
  - HTTP 200 OK
  - Configuracao atualizada
  - Proxima execucao recalculada
  - tenant_id permanece inalterado

---

#### CN-BE-04 - Desativar configuracao de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA03 |
| **Prioridade** | Media |

- **Pre-condicao:** Configuracao ativa
- **Dados de Entrada:** PATCH /api/relatorios/configuracoes/{id}/desativar
- **Acao:** Desativar relatorio
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo ativo = false
  - Job removido do scheduler
  - Configuracao preservada para reativacao

---

#### CN-BE-05 - Testar configuracao antes de salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Configuracao valida
- **Dados de Entrada:** POST /api/relatorios/configuracoes/testar
- **Acao:** Gerar relatorio de teste
- **Resultado Esperado:**
  - HTTP 200 OK
  - Relatorio gerado com dados do periodo de teste
  - Email enviado para destinatarios
  - Nao salva configuracao permanente

---

## UC02 - Gerar Relatorio sob Demanda

### Cenarios Positivos

#### CN-BE-06 - Gerar relatorio de atividade sob demanda

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado, dados disponiveis no periodo
- **Dados de Entrada:** POST /api/relatorios/gerar { tipo, periodo, formato }
- **Acao:** Gerar relatorio de atividade diaria em PDF
- **Resultado Esperado:**
  - HTTP 200 OK ou 202 Accepted (async)
  - Relatorio gerado com dados apenas do tenant
  - Arquivo PDF disponivel para download
  - Registro de geracao salvo
  - Metricas calculadas corretamente

---

#### CN-BE-07 - Gerar relatorio de acessos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Logs de acesso existem
- **Dados de Entrada:** Relatorio de acessos, periodo 7 dias
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados de login/logout filtrados por tenant
  - Total de logins, falhas, usuarios unicos
  - Distribuicao por horario
  - Grafico de tendencia incluido

---

#### CN-BE-08 - Gerar relatorio em formato Excel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** formato = "EXCEL"
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - HTTP 200 OK
  - Arquivo .xlsx gerado
  - Multiplas abas (resumo, detalhes, graficos)
  - Formulas do Excel preservadas
  - Formatacao aplicada

---

#### CN-BE-09 - Gerar relatorio com filtros customizados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Filtros: competencia, usuario_id, periodo
- **Acao:** Gerar com filtros
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados filtrados conforme parametros
  - Apenas dados da competencia selecionada
  - Apenas atividades do usuario especificado
  - tenant_id sempre aplicado automaticamente

---

#### CN-BE-10 - Gerar relatorio de erros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Logs de erro existem
- **Dados de Entrada:** tipo = "ERROS", periodo = 30 dias
- **Acao:** Gerar relatorio de erros
- **Resultado Esperado:**
  - HTTP 200 OK
  - Total de erros por tipo
  - Distribuicao por severidade
  - Top 10 erros mais frequentes
  - Tendencia ao longo do periodo

---

## UC03 - Visualizar Dashboard de Atividade

### Cenarios Positivos

#### CN-BE-11 - Obter metricas do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/relatorios/dashboard/metricas
- **Acao:** Buscar metricas em tempo real
- **Resultado Esperado:**
  - HTTP 200 OK
  - KPIs: atos hoje, usuarios online, uploads, erros, storage
  - Comparativos vs periodo anterior
  - Metricas calculadas apenas do tenant
  - Tempo de resposta < 1s

---

#### CN-BE-12 - Obter dados de grafico de tendencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/relatorios/dashboard/tendencia?periodo=7d
- **Acao:** Buscar dados para grafico
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array de pontos com timestamp e valor
  - Dados agrupados por hora ou dia
  - Apenas dados do tenant
  - Formato pronto para renderizacao

---

#### CN-BE-13 - Obter top usuarios mais ativos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Atividades registradas
- **Dados de Entrada:** GET /api/relatorios/dashboard/top-usuarios
- **Acao:** Buscar ranking de usuarios
- **Resultado Esperado:**
  - HTTP 200 OK
  - Top 10 usuarios por quantidade de acoes
  - Apenas usuarios do tenant
  - Total de acoes por usuario
  - Periodo analisado (hoje/semana)

---

## UC04 - Receber Relatorio por Email

### Cenarios Positivos

#### CN-BE-14 - Job automatico envia relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Configuracao ativa, horario de execucao atingido
- **Dados de Entrada:** Job scheduler executa
- **Acao:** Sistema gera e envia relatorio
- **Resultado Esperado:**
  - Relatorio gerado automaticamente
  - Email enviado para todos os destinatarios
  - Anexo em PDF ou Excel
  - Registro de envio salvo
  - Proxima execucao agendada

---

#### CN-BE-15 - Verificar estrutura do email enviado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Email enviado
- **Dados de Entrada:** N/A
- **Acao:** Inspecionar email
- **Resultado Esperado:**
  - Assunto contem tipo e data do relatorio
  - Corpo com resumo executivo
  - Anexo presente e valido
  - Links para acessar sistema
  - Rodape com informacoes de contato

---

## UC05 - Consultar Relatorios Gerados

### Cenarios Positivos

#### CN-BE-16 - Listar historico de relatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Relatorios gerados anteriormente
- **Dados de Entrada:** GET /api/relatorios/historico
- **Acao:** Listar relatorios
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista apenas relatorios do tenant
  - Ordenado por data decrescente
  - Paginacao funcional
  - Campos: tipo, periodo, formato, tamanho, gerado_por, status

---

### Cenarios Negativos

#### CN-BE-17 - Criar configuracao sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem role Admin
- **Dados de Entrada:** POST /api/relatorios/configuracoes
- **Acao:** Tentar criar configuracao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Permissao negada"
  - Nenhuma configuracao criada

---

#### CN-BE-18 - Criar configuracao com destinatarios vazios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin
- **Dados de Entrada:** destinatarios = []
- **Acao:** POST /api/relatorios/configuracoes
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Ao menos um destinatario e obrigatorio"
  - Validacao de array vazio

---

#### CN-BE-19 - Criar configuracao com email invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin
- **Dados de Entrada:** destinatarios = ["email-invalido"]
- **Acao:** POST /api/relatorios/configuracoes
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Email invalido: email-invalido"
  - Validacao de formato de email

---

#### CN-BE-20 - Gerar relatorio com periodo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** data_inicio > data_fim
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Data inicial maior que data final"

---

#### CN-BE-21 - Gerar relatorio com periodo muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** periodo > 1 ano
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Periodo maximo: 365 dias"
  - Sugestao de reduzir periodo

---

#### CN-BE-22 - Gerar relatorio sem dados no periodo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** Periodo sem atividade
- **Dados de Entrada:** Periodo futuro ou sem dados
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 200 OK (relatorio vazio e valido)
  - Mensagem "Nenhum dado encontrado no periodo"
  - Relatorio gerado com secoes vazias

---

#### CN-BE-23 - Acessar relatorio de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Relatorio pertence a outro tenant
- **Dados de Entrada:** GET /api/relatorios/{id-outro-tenant}
- **Acao:** Tentar baixar relatorio
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado exposto
  - Log de seguranca registrado

---

#### CN-BE-24 - Atualizar configuracao de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Configuracao pertence a outro tenant
- **Dados de Entrada:** PUT /api/relatorios/configuracoes/{id-outro-tenant}
- **Acao:** Tentar atualizar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Configuracao nao modificada
  - Log de seguranca registrado

---

#### CN-BE-25 - Job falha ao enviar email

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Servidor de email indisponivel
- **Dados de Entrada:** Job executa
- **Acao:** Tentar enviar email
- **Resultado Esperado:**
  - Erro capturado
  - Retry agendado (max 3 tentativas)
  - Admin notificado apos 3 falhas
  - Relatorio salvo mesmo sem envio

---

#### CN-BE-26 - Timeout na geracao de relatorio grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Media |

- **Pre-condicao:** Relatorio muito grande (>100k registros)
- **Dados de Entrada:** Periodo com muitos dados
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Geracao em background
  - Webhook ou notificacao quando concluir
  - Status consultavel via GET /api/relatorios/status/{id}

---

#### CN-BE-27 - Formato de relatorio nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** formato = "DOCX" (nao suportado)
- **Acao:** POST /api/relatorios/gerar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Formato nao suportado"
  - Lista de formatos validos: PDF, EXCEL, HTML, CSV

---

## Cenarios de Borda

#### CN-BE-28 - Relatorio com competencia sem dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia selecionada sem atividade
- **Dados de Entrada:** competencia_id com 0 atos
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - HTTP 200 OK
  - Relatorio com secao da competencia vazia
  - Mensagem "Nenhuma atividade nesta competencia"

---

#### CN-BE-29 - Relatorio agendado no limite de execucoes simultaneas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** 10 relatorios agendados ao mesmo tempo
- **Dados de Entrada:** N/A
- **Acao:** Jobs executam simultaneamente
- **Resultado Esperado:**
  - Fila de processamento gerencia carga
  - Maximo de 5 em paralelo
  - Demais aguardam na fila
  - Todos executam com sucesso

---

#### CN-BE-30 - Configuracao com periodicidade no feriado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Relatorio mensal agendado para dia 1
- **Dados de Entrada:** Dia 1 e feriado
- **Acao:** Job tenta executar
- **Resultado Esperado:**
  - Job executa normalmente (nao respeita feriado)
  - OU transfere para proximo dia util (configurable)

---

#### CN-BE-31 - Relatorio com usuario deletado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Relatorio gerado por usuario que foi deletado
- **Dados de Entrada:** GET /api/relatorios/historico
- **Acao:** Listar relatorios
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo gerado_por exibe "Usuario Removido" ou similar
  - Relatorio ainda acessivel

---

#### CN-BE-32 - Dashboard com cache desatualizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Cache do dashboard com TTL expirado
- **Dados de Entrada:** GET /api/relatorios/dashboard/metricas
- **Acao:** Buscar metricas
- **Resultado Esperado:**
  - HTTP 200 OK
  - Cache regenerado automaticamente
  - Metricas atualizadas
  - Header com info de cache: "X-Cache: MISS"

---

#### CN-BE-33 - Relatorio com grafico sem dados suficientes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Apenas 1 dia de dados
- **Dados de Entrada:** Incluir graficos = true
- **Acao:** Gerar relatorio com graficos
- **Resultado Esperado:**
  - HTTP 200 OK
  - Grafico gerado com ponto unico
  - Mensagem "Dados insuficientes para tendencia"

---

## Cenarios de Seguranca

#### CN-BE-34 - Isolamento multi-tenant em queries de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Dados de multiplos tenants no banco
- **Dados de Entrada:** Gerar relatorio
- **Acao:** Verificar SQL gerado
- **Resultado Esperado:**
  - Todas as queries incluem WHERE tenant_id = X
  - Nenhum dado de outro tenant retornado
  - Impossivel bypass via parametros

---

#### CN-BE-35 - SQL Injection em filtros de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** competencia_id = "1' OR '1'='1"
- **Acao:** Tentar injection
- **Resultado Esperado:**
  - Query parametrizada previne injection
  - HTTP 400 Bad Request ou dados vazios
  - Nenhum dado vazado

---

#### CN-BE-36 - Path Traversal em download de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/relatorios/download?file=../../etc/passwd
- **Acao:** Tentar path traversal
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Caminho sanitizado
  - Apenas arquivos de relatorios permitidos

---

#### CN-BE-37 - Exposicao de dados sensiveis em email

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Relatorio contem dados de usuarios
- **Dados de Entrada:** N/A
- **Acao:** Verificar conteudo do email
- **Resultado Esperado:**
  - Apenas resumo executivo no corpo
  - Dados detalhados apenas no anexo
  - Senha do anexo (opcional)
  - Link expirado para download

---

#### CN-BE-38 - Rate limiting em geracao de relatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** 10 requisicoes em 1 minuto
- **Acao:** Gerar multiplos relatorios rapidamente
- **Resultado Esperado:**
  - Primeiras 5: HTTP 200/202
  - Seguintes: HTTP 429 Too Many Requests
  - Header Retry-After presente

---

#### CN-BE-39 - Validacao de RBAC em endpoints de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com role Operador (sem admin)
- **Dados de Entrada:** N/A
- **Acao:** Tentar acessar endpoints de config
- **Resultado Esperado:**
  - POST /configuracoes: 403 Forbidden
  - PUT /configuracoes: 403 Forbidden
  - POST /gerar: 200 OK (permitido)
  - GET /historico: 200 OK (permitido)

---

#### CN-BE-40 - Logs de auditoria em operacoes criticas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Operacao de relatorio executada
- **Dados de Entrada:** Qualquer acao de relatorio
- **Acao:** Verificar logs de auditoria
- **Resultado Esperado:**
  - Criacao de config: logado
  - Geracao de relatorio: logado
  - Download: logado
  - Campos: user_id, tenant_id, action, timestamp

---

#### CN-BE-41 - Prevencao de XSS em dados de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Dados contem script malicioso
- **Dados de Entrada:** Ato com descricao = "<script>alert('XSS')</script>"
- **Acao:** Gerar relatorio HTML
- **Resultado Esperado:**
  - Script sanitizado
  - Output: "&lt;script&gt;alert('XSS')&lt;/script&gt;"
  - Nenhum codigo executado no navegador

---

## Cenarios de Performance

#### CN-BE-42 - Tempo de geracao de relatorio pequeno

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Periodo de 7 dias, ~1000 registros
- **Dados de Entrada:** Relatorio de atividade
- **Acao:** Medir tempo de geracao
- **Resultado Esperado:**
  - Tempo < 5 segundos
  - Query otimizada com indices
  - Resposta sincrona

---

#### CN-BE-43 - Tempo de geracao de relatorio grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Periodo de 1 ano, >100k registros
- **Dados de Entrada:** Relatorio anual
- **Acao:** Gerar relatorio
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Processamento em background
  - Notificacao quando concluir
  - Tempo total < 60 segundos

---

#### CN-BE-44 - Performance do dashboard com cache

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Cache ativo
- **Dados de Entrada:** GET /dashboard/metricas
- **Acao:** Requisicoes repetidas
- **Resultado Esperado:**
  - Primeira requisicao: < 1s
  - Requisicoes subsequentes: < 100ms (cache)
  - Cache TTL = 5 minutos
  - Header X-Cache: HIT

---

#### CN-BE-45 - Consumo de memoria em relatorio grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Relatorio com 100k+ linhas
- **Dados de Entrada:** Formato Excel
- **Acao:** Gerar e monitorar memoria
- **Resultado Esperado:**
  - Streaming de dados (nao carrega tudo na RAM)
  - Pico de memoria < 500MB
  - Garbage collection eficiente

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-052.1 | - | CN-BE-01 a CN-BE-05 |
| UC02 | RN-052.2 | - | CN-BE-06 a CN-BE-10 |
| UC03 | RN-052.3 | - | CN-BE-11 a CN-BE-13 |
| UC04 | RN-052.4 | UC01 | CN-BE-14, CN-BE-15 |
| UC05 | - | UC01, UC02 | CN-BE-16 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
