# Cenarios de Teste E2E - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF053 - Deteccao de Anomalias
**UC Relacionado:** UC-RF053
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 5 | CN-E2E-07 a CN-E2E-11 |
| Integracao Real | 4 | CN-E2E-12 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Frontend + Backend + Banco de Dados + Engine de Deteccao.
> Nenhum mock - ambiente real ou staging.

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Configurar regra de brute force e detectar anomalia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Sistema rodando (Frontend + Backend + DB)
  - Usuario admin logado
  - Nenhuma regra BRUTE_FORCE ativa
- **Fluxo:**
  1. Admin acessa "Seguranca > Regras de Deteccao"
  2. Clica em "Nova Regra"
  3. Seleciona tipo "BRUTE_FORCE"
  4. Define threshold: 3 tentativas em 2 minutos
  5. Define acao: "Bloquear Usuario por 10 minutos"
  6. Clica em "Salvar"
  7. Fazer logout
  8. Tentar login com senha errada 4 vezes em sequencia
  9. Verificar que anomalia foi detectada
  10. Verificar que usuario foi bloqueado
- **Resultado Esperado:**
  - Regra criada e ativa
  - Apos 3a tentativa, anomalia registrada no banco
  - Usuario bloqueado automaticamente
  - Admin recebe notificacao de alerta
  - Dashboard mostra anomalia critica

---

### CN-E2E-02 - Detectar mass download e receber alerta

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Regra MASS_DOWNLOAD ativa (threshold: 10 downloads em 5 min)
  - Usuario com 20 documentos disponiveis
  - Email de admin configurado
- **Fluxo:**
  1. Usuario faz login
  2. Acessa listagem de documentos
  3. Baixa 15 documentos em sequencia (loop)
  4. Verificar que anomalia foi criada apos 10o download
  5. Admin verifica email recebido
  6. Admin acessa dashboard de seguranca
  7. Verifica anomalia listada
- **Resultado Esperado:**
  - Anomalia detectada apos 10o download
  - Email enviado ao admin com detalhes
  - Dashboard mostra anomalia com severidade ALTA
  - Lista de documentos baixados registrada

---

### CN-E2E-03 - Investigar anomalia e marcar como falso positivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Anomalia BRUTE_FORCE detectada
  - Admin logado
- **Fluxo:**
  1. Admin acessa "Seguranca > Anomalias"
  2. Clica na anomalia de brute force
  3. Painel de detalhes abre
  4. Admin verifica timeline de eventos
  5. Verifica contexto do usuario
  6. Clica em "Marcar como Falso Positivo"
  7. Preenche justificativa: "Usuario esqueceu senha, confirmado por telefone"
  8. Clica em "Salvar"
  9. Verifica que status mudou para "Resolvida"
- **Resultado Esperado:**
  - Anomalia marcada como FALSO_POSITIVO no banco
  - Justificativa registrada
  - Usuario desbloqueado automaticamente
  - Admin que resolveu documentado
  - Dashboard atualizado (anomalias abertas -1)

---

### CN-E2E-04 - Detectar acesso fora do horario

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Regra OFF_HOURS_ACCESS ativa (permitido: 8h-18h)
  - Horario atual: 20h (ou mockado para 20h)
- **Fluxo:**
  1. Usuario faz login as 20h
  2. Sistema detecta horario fora da janela permitida
  3. Login e permitido mas anomalia e criada
  4. Admin verifica dashboard
  5. Anomalia visivel com severidade MEDIA
- **Resultado Esperado:**
  - Login bem-sucedido
  - Anomalia criada com horario documentado
  - Severidade: MEDIA
  - Alerta enviado ao admin

---

### CN-E2E-05 - Dashboard exibe metricas em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - 3 anomalias criticas pendentes
  - 5 anomalias de severidade ALTA
  - 2 usuarios bloqueados
  - Admin logado
- **Fluxo:**
  1. Admin acessa "Seguranca > Dashboard"
  2. Verifica indicadores principais
  3. Verifica grafico de pizza (anomalias por severidade)
  4. Verifica Top Regras Violadas
  5. Verifica grafico de tendencia (ultimos 7 dias)
- **Resultado Esperado:**
  - Card "Criticas Pendentes" mostra: 3
  - Grafico de pizza: CRITICA: 3, ALTA: 5
  - Top regras: BRUTE_FORCE em primeiro
  - Todos os dados sincronizados com banco

---

### CN-E2E-06 - Bloquear usuario manualmente apos investigacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04, UC06 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:**
  - Anomalia confirmada como ataque real
  - Admin logado
- **Fluxo:**
  1. Admin acessa detalhes da anomalia
  2. Clica em "Confirmar Incidente"
  3. Seleciona acao: "Bloquear Usuario Permanentemente"
  4. Preenche justificativa: "Tentativa confirmada de invasao"
  5. Modal de confirmacao aparece
  6. Clica em "Confirmar Bloqueio"
  7. Verifica que usuario foi bloqueado
  8. Tenta fazer login com esse usuario
- **Resultado Esperado:**
  - Usuario bloqueado permanentemente
  - Todas as sessoes invalidadas
  - Login bloqueado com mensagem adequada
  - Notificacao enviada ao usuario
  - Anomalia resolvida com decisao documentada

---

## Fluxos Criticos

### CN-E2E-07 - Deteccao em tempo real com notificacao push

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Admin com dashboard aberto
  - WebSocket conectado
  - Outro usuario vai disparar anomalia
- **Fluxo:**
  1. Admin mantem dashboard aberto
  2. Outro usuario (em outra sessao) dispara brute force
  3. Verificar notificacao push aparece no dashboard
  4. Verificar badge vermelho "Novo" no menu Anomalias
  5. Clicar na notificacao
  6. Painel de detalhes abre automaticamente
- **Resultado Esperado:**
  - Notificacao push aparece em < 2 segundos
  - Badge atualizado em tempo real
  - Click abre detalhes da anomalia
  - Dashboard atualiza contador de anomalias

---

### CN-E2E-08 - Isolamento multi-tenant em deteccoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario do Tenant A dispara anomalia
  - Usuario do Tenant B dispara anomalia
  - Admin do Tenant A logado
- **Fluxo:**
  1. Usuario A dispara brute force (Tenant A)
  2. Usuario B dispara brute force (Tenant B)
  3. Admin A acessa listagem de anomalias
  4. Verifica que apenas anomalia do Tenant A aparece
  5. Verifica diretamente no banco: tenant_id correto
- **Resultado Esperado:**
  - Admin A ve apenas anomalias do Tenant A
  - Nenhuma anomalia do Tenant B visivel
  - Isolamento garantido em todos os niveis
  - Query WHERE tenant_id aplicada

---

### CN-E2E-09 - Bloqueio automatico previne acesso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Regra BRUTE_FORCE com bloqueio automatico (5 tentativas)
- **Fluxo:**
  1. Usuario tenta login com senha errada 6 vezes
  2. Apos 5a tentativa, usuario bloqueado automaticamente
  3. Tentar 6a tentativa
  4. Verificar mensagem de bloqueio
  5. Aguardar duracao do bloqueio (15 min ou reduzido para teste)
  6. Tentar login novamente apos desbloqueio
- **Resultado Esperado:**
  - Usuario bloqueado apos 5a tentativa
  - Mensagem: "Usuario bloqueado por motivo de seguranca"
  - Duracao do bloqueio informada
  - Apos expiracao, login funciona normalmente

---

### CN-E2E-10 - Correlacao de multiplas anomalias do mesmo usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 40s |

- **Pre-condicao:**
  - Usuario dispara multiplas anomalias
  - BRUTE_FORCE + UNUSUAL_IP + OFF_HOURS
- **Fluxo:**
  1. Usuario tenta brute force (anomalia 1)
  2. Login de IP da Russia (anomalia 2)
  3. Login as 23h (anomalia 3)
  4. Admin acessa detalhes de qualquer anomalia
  5. Verifica secao "Anomalias Relacionadas"
  6. Verifica lista das outras 2 anomalias do usuario
- **Resultado Esperado:**
  - 3 anomalias separadas criadas
  - Correlacao por usuario_id
  - Secao "Anomalias Relacionadas" visivel
  - Links funcionais para outras anomalias

---

### CN-E2E-11 - Escalamento de alerta nao reconhecido

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 35s (com delay) |

- **Pre-condicao:**
  - Anomalia critica criada
  - Escalonamento configurado para 5 minutos (reduzido para teste)
  - Super Admin configurado
- **Fluxo:**
  1. Anomalia critica detectada
  2. Alerta enviado ao admin do tenant
  3. Admin nao reconhece/resolve (aguardar 5 min)
  4. Sistema escalona para Super Admin
  5. Super Admin recebe email de escalonamento
  6. Verificar marcacao de escalonamento na anomalia
- **Resultado Esperado:**
  - Email de escalonamento enviado ao Super Admin
  - Marcacao "ESCALONADA" na anomalia
  - Timeline registra escalonamento
  - Super Admin pode resolver

---

## Integracao Real

### CN-E2E-12 - Engine de deteccao processa eventos em paralelo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - 5 usuarios diferentes
  - Cada um dispara evento simultaneamente
- **Fluxo:**
  1. 5 usuarios fazem login simultaneamente
  2. Cada um dispara anomalias diferentes
  3. Engine processa todos os eventos
  4. Verificar que todas as 5 anomalias foram criadas
  5. Verificar que nenhuma foi perdida
- **Resultado Esperado:**
  - 5 anomalias criadas
  - Contadores corretos
  - Nenhum evento perdido
  - Sem race conditions

---

### CN-E2E-13 - Persistencia de deteccoes em alta carga

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 120s |

- **Pre-condicao:**
  - Script de carga rodando
  - 100 eventos/segundo
- **Fluxo:**
  1. Executar script que gera 1000 eventos
  2. Aguardar processamento completo
  3. Verificar banco de dados
  4. Contar anomalias criadas
  5. Verificar integridade dos dados
- **Resultado Esperado:**
  - Todas as anomalias persistidas corretamente
  - Nenhum dado corrompido
  - Performance aceitavel (< 100ms por evento)

---

### CN-E2E-14 - Desbloqueio automatico apos expiracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s (com duracao reduzida) |

- **Pre-condicao:**
  - Usuario bloqueado temporariamente por 1 minuto (reduzido para teste)
  - Job de desbloqueio rodando
- **Fluxo:**
  1. Usuario bloqueado por anomalia
  2. Aguardar 1 minuto
  3. Job de desbloqueio executa
  4. Tentar login
  5. Verificar que login funciona
- **Resultado Esperado:**
  - Usuario desbloqueado automaticamente
  - Flag de bloqueio removida do banco
  - Log de desbloqueio registrado
  - Login bem-sucedido

---

### CN-E2E-15 - Fluxo completo: Deteccao -> Alerta -> Investigacao -> Resolucao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC03, UC04 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Sistema completo rodando
  - Admin logado com dashboard aberto
- **Fluxo:**
  1. Usuario dispara brute force
  2. Engine detecta anomalia
  3. Anomalia criada no banco
  4. Alerta enviado por email
  5. Notificacao push aparece no dashboard do admin
  6. Admin clica na notificacao
  7. Painel de detalhes abre
  8. Admin marca como falso positivo
  9. Usuario desbloqueado
  10. Dashboard atualizado
- **Resultado Esperado:**
  - Fluxo completo funciona de ponta a ponta
  - Cada componente integrado corretamente
  - Latencia total < 5 segundos (deteccao -> alerta)
  - Dados consistentes em todos os niveis

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC01, UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC02, UC03 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC04 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-07 | UC02, UC03 | Critico | Alta | Cypress + WebSocket |
| CN-E2E-08 | UC02 | Critico | Critica | Cypress + DB Check |
| CN-E2E-09 | UC06 | Critico | Critica | Cypress/Playwright |
| CN-E2E-15 | UC02, UC03, UC04 | Integracao | Critica | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-053.1: Thresholds configuraveis | CN-E2E-01 |
| RN-053.2: Deteccao em tempo real | CN-E2E-02, CN-E2E-07, CN-E2E-12 |
| RN-053.3: Alertas em tempo real | CN-E2E-02, CN-E2E-07 |
| RN-053.4: Todas anomalias investigadas | CN-E2E-03, CN-E2E-06 |
| RN-053.4: Acoes automaticas em casos criticos | CN-E2E-09 |
| RN-001.2: Isolamento multi-tenant | CN-E2E-08 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
