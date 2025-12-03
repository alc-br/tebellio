# Cenarios de Teste Backend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**UC Relacionado:** UC-RF007
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 12 | CN-BE-11 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 8 | CN-BE-28 a CN-BE-35 |
| Job Automatico | 5 | CN-BE-36 a CN-BE-40 |
| **TOTAL** | **40** | - |

---

## UC01 - Suspender Tenant

### Cenarios Positivos

#### CN-BE-01 - Suspender tenant ativo com motivo de inadimplencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado, Tenant com status ACTIVE
- **Dados de Entrada:** tenant_id, motivo="Inadimplencia", observacoes="Atraso 90 dias"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tenant.status alterado para SUSPENDED
  - suspended_at preenchido com timestamp atual
  - suspended_by preenchido com user_id do admin
  - suspension_reason = "Inadimplencia"
  - suspension_notes = "Atraso 90 dias"
  - Todas as sessoes ativas do tenant invalidadas
  - Email de notificacao enfileirado
  - Log de auditoria registrado

---

#### CN-BE-02 - Suspender tenant com motivo "Violacao de Termos"

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado, Tenant ativo
- **Dados de Entrada:** motivo="Violacao de Termos", observacoes="Uso indevido detectado"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status = SUSPENDED
  - suspension_reason = "Violacao de Termos"
  - Email de notificacao enviado
  - Log de auditoria com severity=ALTO

---

#### CN-BE-03 - Suspender tenant com motivo "Solicitacao do Cliente"

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** motivo="Solicitacao do Cliente", observacoes="Pedido via ticket #12345"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status = SUSPENDED
  - suspension_reason = "Solicitacao do Cliente"
  - Email de confirmacao enviado

---

#### CN-BE-04 - Suspender tenant com motivo "Outro" e observacao obrigatoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** motivo="Outro", observacoes="Motivo especifico XYZ"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status = SUSPENDED
  - suspension_reason = "Outro"
  - suspension_notes preenchido
  - Validacao de observacao obrigatoria aplicada

---

#### CN-BE-05 - Invalidar todas as sessoes ativas ao suspender

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant com 5 usuarios logados (sessoes ativas)
- **Dados de Entrada:** Suspensao de tenant
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - Todas as 5 sessoes invalidadas
  - Tokens JWT adicionados a blacklist (ou Redis TTL zerado)
  - Proxima requisicao dos usuarios retorna 403

---

#### CN-BE-06 - Enviar email de notificacao ao suspender

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Servico de email operacional
- **Dados de Entrada:** Suspensao de tenant
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - Email enfileirado em job queue
  - Destinatario: admin do tenant
  - Assunto: "Cartorio suspenso"
  - Conteudo: motivo, data, contato suporte
  - Status de envio registrado

---

### Cenarios Negativos

#### CN-BE-11 - Tentar suspender sem motivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** Body sem campo "motivo"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo motivo e obrigatorio"
  - Tenant permanece ACTIVE

---

#### CN-BE-12 - Tentar suspender com motivo "Outro" sem observacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** motivo="Outro", observacoes=null
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Observacao obrigatoria para motivo Outro"
  - Tenant nao suspenso

---

#### CN-BE-13 - Tentar suspender tenant ja suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com status=SUSPENDED
- **Dados de Entrada:** Requisicao de suspensao
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tenant ja esta suspenso"
  - Dados de suspensao nao alterados

---

#### CN-BE-14 - Tentar suspender tenant cancelado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com status=CANCELLED
- **Dados de Entrada:** Requisicao de suspensao
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tenant cancelado nao pode ser suspenso"

---

#### CN-BE-15 - Tentar suspender sem permissao de Super Admin

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario comum autenticado (nao Super Admin)
- **Dados de Entrada:** Requisicao de suspensao
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Acesso negado. Apenas Super Admin."
  - Log de tentativa registrado

---

#### CN-BE-16 - Suspensao com falha no envio de email

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Servico de email indisponivel
- **Dados de Entrada:** Suspensao de tenant
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK (suspensao realizada)
  - Tenant suspenso normalmente
  - Alerta gerado: "Email nao enviado - reenvio necessario"
  - Job de retry agendado
  - Log de erro de email registrado

---

## UC02 - Reativar Tenant

### Cenarios Positivos

#### CN-BE-07 - Reativar tenant suspenso dentro do prazo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso ha 30 dias (dentro dos 90)
- **Dados de Entrada:** observacao="Pagamento regularizado"
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para ACTIVE
  - suspended_at = NULL
  - suspended_by = NULL
  - suspension_reason = NULL
  - suspension_notes = NULL
  - reactivated_at preenchido
  - reactivated_by preenchido
  - Email de reativacao enviado
  - Log de auditoria registrado

---

#### CN-BE-08 - Reativar tenant no limite dos 90 dias

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant suspenso ha 89 dias
- **Dados de Entrada:** Reativacao
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status = ACTIVE
  - Dados de cold storage nao afetados (ainda em hot storage)

---

### Cenarios Negativos

#### CN-BE-17 - Tentar reativar tenant nao suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com status=ACTIVE
- **Dados de Entrada:** Requisicao de reativacao
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Apenas tenants suspensos podem ser reativados"

---

#### CN-BE-18 - Tentar reativar tenant arquivado (CANCELLED)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com status=CANCELLED (arquivado)
- **Dados de Entrada:** Requisicao de reativacao
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tenant arquivado. Dados movidos para cold storage."
  - Indicacao de processo de recuperacao complexo

---

#### CN-BE-19 - Reativar sem permissao de Super Admin

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario comum (nao Super Admin)
- **Dados de Entrada:** Requisicao de reativacao
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Acesso negado"

---

## UC03 - Bloquear Acesso Usuario

### Cenarios Positivos

#### CN-BE-09 - Bloquear login de usuario de tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario pertence a tenant com status=SUSPENDED
- **Dados de Entrada:** email, senha corretos
- **Acao:** POST /auth/login
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Acesso bloqueado. Seu cartorio esta temporariamente suspenso."
  - Contato de suporte exibido
  - Nenhum token retornado
  - Log de tentativa registrado

---

### Cenarios Negativos

#### CN-BE-20 - Verificar que credenciais invalidas nao revelam suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario de tenant suspenso
- **Dados de Entrada:** email correto, senha ERRADA
- **Acao:** POST /auth/login
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem generica "Credenciais invalidas"
  - NAO revela que tenant esta suspenso
  - Nao expoe status do tenant

---

## UC04 - Permitir API Leitura

### Cenarios Positivos

#### CN-BE-10 - Permitir GET em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso, token API valido
- **Dados de Entrada:** GET /api/v1/livros
- **Acao:** Requisicao de listagem
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de livros retornada normalmente
  - Filtro de tenant aplicado
  - Nenhum bloqueio por status SUSPENDED

---

#### CN-BE-28 - Permitir download de documento em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** GET /api/v1/documentos/{id}/download
- **Acao:** Download de documento
- **Resultado Esperado:**
  - HTTP 200 OK
  - Arquivo retornado normalmente
  - Download permitido durante suspensao

---

## UC05 - Bloquear Operacoes Escrita

### Cenarios de Seguranca

#### CN-BE-29 - Bloquear POST em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** POST /api/v1/livros
- **Acao:** Tentar criar livro
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Tenant suspenso. Operacoes de escrita bloqueadas."
  - Code: "TENANT_SUSPENDED"
  - Suporte: email/telefone
  - Log de tentativa registrado

---

#### CN-BE-30 - Bloquear PUT em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** PUT /api/v1/livros/{id}
- **Acao:** Tentar atualizar livro
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem de tenant suspenso
  - Dados nao alterados

---

#### CN-BE-31 - Bloquear DELETE em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** DELETE /api/v1/livros/{id}
- **Acao:** Tentar deletar livro
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Recurso nao deletado
  - Log de tentativa bloqueada

---

#### CN-BE-32 - Bloquear upload em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** POST /api/v1/documentos/upload
- **Acao:** Tentar fazer upload
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Upload bloqueado
  - Arquivo nao salvo

---

#### CN-BE-33 - Validar middleware de verificacao de status

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** Qualquer metodo POST/PUT/DELETE
- **Acao:** Verificar execucao do middleware
- **Resultado Esperado:**
  - Middleware executa ANTES do controller
  - Status do tenant checado em TODA requisicao de escrita
  - Token valido + Tenant suspenso = 403
  - Token valido + Tenant ativo = Prossegue

---

#### CN-BE-34 - Validar que tenant cancelado tambem bloqueia escrita

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com status=CANCELLED
- **Dados de Entrada:** POST /api/v1/livros
- **Acao:** Tentar criar
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Tenant cancelado"

---

## UC06 - Arquivar Tenant

### Cenarios de Job Automatico

#### CN-BE-36 - Job identifica tenants elegiveis para arquivamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Job |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** 3 tenants suspensos: 89 dias, 91 dias, 100 dias
- **Dados de Entrada:** Job executado
- **Acao:** Query busca tenants com suspended_at < NOW() - 90 days
- **Resultado Esperado:**
  - 2 tenants identificados (91 e 100 dias)
  - Tenant de 89 dias NAO listado
  - Notificacao enviada ao Super Admin

---

#### CN-BE-37 - Job envia notificacao antes de arquivar

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Job |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant elegivel para arquivamento
- **Dados de Entrada:** Job executa dia 90 de suspensao
- **Acao:** Enviar notificacao
- **Resultado Esperado:**
  - Email enviado ao Super Admin
  - Assunto: "Tenant sera arquivado em 7 dias"
  - Link "Impedir arquivamento" funcional
  - Timer de 7 dias iniciado

---

#### CN-BE-38 - Arquivamento apos periodo de contestacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Job |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso ha 97 dias, contestacao nao acionada
- **Dados de Entrada:** Job executa no dia 97
- **Acao:** Arquivar tenant
- **Resultado Esperado:**
  - Documentos movidos para S3/Azure cold tier
  - Imagens movidas para cold storage
  - Metadados movidos para tabela de arquivo
  - Status alterado para CANCELLED
  - Log de arquivamento registrado
  - Relatorio enviado ao Super Admin

---

#### CN-BE-39 - Impedir arquivamento via contestacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Job |
| **UC Relacionado** | UC06 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant em periodo de contestacao
- **Dados de Entrada:** Super Admin clica em "Impedir arquivamento"
- **Acao:** POST /admin/tenants/{id}/prevent-archival
- **Resultado Esperado:**
  - Timer de arquivamento resetado
  - Tenant permanece SUSPENDED
  - Novo prazo de 90 dias iniciado
  - Log de contestacao registrado

---

#### CN-BE-40 - Reativacao cancela processo de arquivamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Job |
| **UC Relacionado** | UC06 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant em periodo de contestacao
- **Dados de Entrada:** Reativacao do tenant
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - Status = ACTIVE
  - Processo de arquivamento cancelado
  - Timer zerado
  - Job nao executa arquivamento

---

## Cenarios de Borda

#### CN-BE-23 - Suspender tenant com observacao maxima (500 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** observacoes com exatamente 500 caracteres
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Observacao aceita completamente
  - Nenhum truncamento

---

#### CN-BE-24 - Suspender tenant com observacao excedendo limite

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** observacoes com 501 caracteres
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Observacao excede limite de 500 caracteres"

---

#### CN-BE-25 - Suspender tenant com caracteres especiais na observacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Super Admin autenticado
- **Dados de Entrada:** observacoes="<script>alert('xss')</script>"
- **Acao:** POST /admin/tenants/{id}/suspend
- **Resultado Esperado:**
  - HTTP 200 OK
  - Observacao sanitizada/escapada
  - XSS prevenido
  - Dados salvos de forma segura

---

#### CN-BE-26 - Reativar tenant no mesmo segundo da suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tenant recem suspenso
- **Dados de Entrada:** Reativacao imediata
- **Acao:** POST /admin/tenants/{id}/reactivate
- **Resultado Esperado:**
  - HTTP 200 OK
  - Reativacao bem-sucedida
  - Nenhum erro de timing

---

#### CN-BE-27 - Job executado em tenant sem dados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC06 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tenant elegivel mas sem documentos/dados
- **Dados de Entrada:** Job de arquivamento
- **Acao:** Executar arquivamento
- **Resultado Esperado:**
  - Status = CANCELLED
  - Processo completa sem erros
  - Nenhuma movimentacao de dados (nao ha dados)
  - Log indica "0 arquivos movidos"

---

#### CN-BE-35 - Verificar logs de seguranca em suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Suspensao realizada
- **Dados de Entrada:** N/A
- **Acao:** Consultar tabela audit_logs
- **Resultado Esperado:**
  - Log com event_type="TENANT_SUSPENDED"
  - Log contem: tenant_id, user_id (Super Admin), motivo, timestamp
  - Severity="ALTO"
  - IP address do admin registrado

---

#### CN-BE-21 - Verificar que API de leitura retorna 403 para tenant cancelado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant com status=CANCELLED
- **Dados de Entrada:** GET /api/v1/livros
- **Acao:** Tentativa de leitura
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Tenant cancelado"
  - Nenhum dado retornado

---

#### CN-BE-22 - Token invalido verificado ANTES de status de suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** Token invalido/expirado
- **Acao:** POST /api/v1/livros
- **Resultado Esperado:**
  - HTTP 401 Unauthorized (NAO 403)
  - Mensagem "Token invalido"
  - Verificacao de token tem prioridade sobre verificacao de status

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios | Regras de Negocio | Prioridade |
|-------------|----------|-------------------|------------|
| UC01 - Suspender | CN-BE-01 a CN-BE-06, CN-BE-11 a CN-BE-16 | RN-007.3 | Critica |
| UC02 - Reativar | CN-BE-07, CN-BE-08, CN-BE-17 a CN-BE-19 | - | Alta |
| UC03 - Bloquear Login | CN-BE-09, CN-BE-20 | RN-007.1 | Critica |
| UC04 - APIs Leitura | CN-BE-10, CN-BE-21, CN-BE-28 | RN-007.1 | Alta |
| UC05 - Bloquear Escrita | CN-BE-29 a CN-BE-34 | RN-007.1, RN-007.2 | Critica |
| UC06 - Arquivar | CN-BE-36 a CN-BE-40 | RN-007.3 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
