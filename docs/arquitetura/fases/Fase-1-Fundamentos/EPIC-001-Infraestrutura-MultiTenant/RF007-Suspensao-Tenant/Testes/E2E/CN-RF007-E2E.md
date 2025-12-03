# Cenarios de Teste E2E - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**UC Relacionado:** UC-RF007
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 4 | CN-E2E-01 a CN-E2E-04 |
| Fluxos Criticos | 4 | CN-E2E-05 a CN-E2E-08 |
| Integracao Real | 3 | CN-E2E-09 a CN-E2E-11 |
| **TOTAL** | **11** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Suspender tenant completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant ativo com 3 usuarios online
  - Banco de dados limpo
- **Fluxo:**
  1. Super Admin acessa painel de tenants
  2. Busca tenant "Cartorio Teste"
  3. Clica em "Visualizar Detalhes"
  4. Clica em botao "Suspender Tenant"
  5. Modal de suspensao aparece
  6. Seleciona motivo "Inadimplencia"
  7. Preenche observacoes
  8. Marca checkbox de confirmacao
  9. Clica em "Suspender"
  10. Aguarda confirmacao
- **Resultado Esperado:**
  - Toast verde: "Cartorio suspenso com sucesso"
  - Badge do tenant muda para "SUSPENSO" (vermelho)
  - Botao "Suspender" desaparece
  - Botao "Reativar" aparece
  - Verificar DB: status = SUSPENDED
  - Verificar DB: suspended_at preenchido
  - Verificar Redis: 3 sessoes invalidadas
  - Email enfileirado na job queue

---

### CN-E2E-02 - Reativar tenant completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tenant suspenso ha 30 dias
  - Super Admin logado
- **Fluxo:**
  1. Super Admin acessa detalhes do tenant suspenso
  2. Clica em "Reativar Tenant"
  3. Modal mostra: dias suspenso, motivo original
  4. Preenche observacao de reativacao (opcional)
  5. Clica em "Reativar"
  6. Aguarda confirmacao
- **Resultado Esperado:**
  - Toast: "Cartorio reativado com sucesso"
  - Badge muda para "ATIVO" (verde)
  - Botao "Reativar" desaparece
  - Botao "Suspender" aparece
  - Verificar DB: status = ACTIVE
  - Verificar DB: suspended_at = NULL
  - Verificar DB: reactivated_at preenchido

---

### CN-E2E-03 - Login bloqueado para usuario de tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Tenant suspenso
  - Usuario do tenant com credenciais validas
- **Fluxo:**
  1. Acessar pagina de login
  2. Preencher email do usuario de tenant suspenso
  3. Preencher senha correta
  4. Clicar em "Entrar"
  5. Aguardar resposta
- **Resultado Esperado:**
  - Modal especial aparece
  - Titulo: "Acesso Bloqueado"
  - Mensagem: "Seu cartorio esta temporariamente suspenso"
  - Contato de suporte exibido (email, telefone)
  - Login NAO realizado
  - Usuario permanece na tela de login

---

### CN-E2E-04 - APIs GET permitidas, POST bloqueadas em tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04, UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Tenant suspenso
  - Token API valido (gerado antes da suspensao)
  - 5 livros existentes no tenant
- **Fluxo:**
  1. Fazer requisicao GET /api/v1/livros com token
  2. Verificar resposta (deve retornar 200)
  3. Verificar que 5 livros sao retornados
  4. Fazer requisicao POST /api/v1/livros com token
  5. Verificar resposta (deve retornar 403)
- **Resultado Esperado:**
  - GET retorna HTTP 200 OK
  - Lista de 5 livros retornada
  - POST retorna HTTP 403 Forbidden
  - Mensagem: "Tenant suspenso. Operacoes de escrita bloqueadas."
  - Nenhum livro criado no banco

---

## Fluxos Criticos

### CN-E2E-05 - Invalidacao de sessoes ao suspender

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - 3 usuarios do tenant logados simultaneamente
  - Cada um em navegador diferente/incognito
- **Fluxo:**
  1. Usuario 1, 2 e 3 fazem login
  2. Cada um navega para dashboard
  3. Super Admin suspende o tenant
  4. Cada usuario tenta navegar para outra pagina
  5. Verificar comportamento
- **Resultado Esperado:**
  - Todos os 3 usuarios recebem erro 403
  - Modal "Sessao encerrada" aparece
  - Mensagem: "Seu cartorio foi suspenso"
  - Usuarios forcados a logout
  - Redirecionamento para login

---

### CN-E2E-06 - Suspensao com usuarios criando dados simultaneamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01, UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario do tenant criando livro (formulario preenchido)
- **Fluxo:**
  1. Usuario inicia criacao de livro
  2. Durante preenchimento, Super Admin suspende tenant
  3. Usuario clica em "Salvar"
  4. Verificar resposta
- **Resultado Esperado:**
  - POST retorna 403
  - Mensagem de erro exibida
  - Livro NAO criado
  - Usuario informado da suspensao

---

### CN-E2E-07 - Reativar e usuarios podem logar imediatamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Tenant suspenso
  - Usuario tentou login (foi bloqueado)
- **Fluxo:**
  1. Usuario tenta login -> bloqueado
  2. Super Admin reativa tenant
  3. Usuario tenta login novamente (mesmas credenciais)
  4. Verificar acesso
- **Resultado Esperado:**
  - Login bem-sucedido
  - Token gerado
  - Dashboard carregado
  - Acesso total restaurado

---

### CN-E2E-08 - Job de arquivamento identifica tenant elegivel

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s (job simulado) |

- **Pre-condicao:**
  - Tenant suspenso ha 91 dias (mock de data)
  - Job de arquivamento configurado
- **Fluxo:**
  1. Executar job manualmente (via script)
  2. Verificar logs do job
  3. Verificar email enviado
- **Resultado Esperado:**
  - Job identifica tenant
  - Email de notificacao enviado ao Super Admin
  - Assunto: "Tenant sera arquivado em 7 dias"
  - Campo archival_notified_at preenchido no DB
  - Status permanece SUSPENDED (ainda nao arquivado)

---

## Integracao Real

### CN-E2E-09 - Fluxo completo: Suspender -> Tentar Login -> Reativar -> Login OK

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02, UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Tenant ativo
  - Usuario do tenant logado
- **Fluxo:**
  1. Usuario logado navega normalmente
  2. Super Admin suspende tenant
  3. Usuario tenta criar livro -> 403
  4. Usuario faz logout
  5. Usuario tenta login -> bloqueado
  6. Super Admin reativa tenant
  7. Usuario faz login -> sucesso
  8. Usuario cria livro -> sucesso
- **Resultado Esperado:**
  - Todas as transicoes funcionam
  - Bloqueios aplicados corretamente
  - Reativacao restaura acesso completo

---

### CN-E2E-10 - Verificar email de notificacao enviado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Email mock/staging configurado
- **Fluxo:**
  1. Super Admin suspende tenant
  2. Verificar job queue de emails
  3. Processar job de email
  4. Verificar inbox mock
- **Resultado Esperado:**
  - Email enfileirado
  - Destinatario: admin do tenant
  - Assunto: "Seu cartorio foi suspenso"
  - Conteudo: motivo, data, contato suporte
  - Status: enviado

---

### CN-E2E-11 - Logs de auditoria registrados em todas operacoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Banco de dados com tabela audit_logs
- **Fluxo:**
  1. Super Admin suspende tenant
  2. Consultar audit_logs
  3. Super Admin reativa tenant
  4. Consultar audit_logs novamente
- **Resultado Esperado:**
  - Log de suspensao: event_type=TENANT_SUSPENDED, severity=ALTO
  - Log de reativacao: event_type=TENANT_REACTIVATED, severity=MEDIO
  - Ambos contem: tenant_id, user_id, timestamp, motivo

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress |
| CN-E2E-02 | UC02 | Happy Path | Critica | Cypress |
| CN-E2E-03 | UC03 | Happy Path | Critica | Cypress |
| CN-E2E-04 | UC04, UC05 | Happy Path | Critica | Cypress + API |
| CN-E2E-05 | UC01 | Fluxo Critico | Critica | Cypress Multi |
| CN-E2E-06 | UC01, UC05 | Fluxo Critico | Alta | Cypress |
| CN-E2E-07 | UC02 | Fluxo Critico | Alta | Cypress |
| CN-E2E-08 | UC06 | Fluxo Critico | Alta | Node Script |
| CN-E2E-09 | UC01, UC02, UC03 | Integracao | Critica | Cypress |
| CN-E2E-10 | UC01 | Integracao | Media | Cypress + DB |
| CN-E2E-11 | UC01, UC02 | Integracao | Alta | Cypress + DB |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-007.1: Bloqueio de login | CN-E2E-03, CN-E2E-07 |
| RN-007.1: APIs GET permitidas | CN-E2E-04 |
| RN-007.1: POST/PUT/DELETE bloqueadas | CN-E2E-04, CN-E2E-06 |
| RN-007.2: Upload bloqueado | CN-E2E-04 (implicitamente) |
| RN-007.3: Arquivamento apos 90 dias | CN-E2E-08 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
