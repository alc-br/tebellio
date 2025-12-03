# Cenarios de Teste E2E - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**UC Relacionado:** UC-RF052
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 4 | CN-E2E-07 a CN-E2E-10 |
| Integracao Real | 3 | CN-E2E-11 a CN-E2E-13 |
| Seguranca E2E | 2 | CN-E2E-14 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).
> Foco: Happy Path e fluxos criticos de negocio.

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Configurar relatorio automatico e verificar no banco

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario admin logado
  - Ambiente de teste configurado
- **Fluxo:**
  1. Acessar "Configuracoes > Relatorios"
  2. Clicar em "Nova Configuracao"
  3. Preencher tipo = "Atividade Diaria"
  4. Selecionar periodicidade = "Diario"
  5. Definir horario = "06:00"
  6. Adicionar destinatario
  7. Ativar configuracao
  8. Clicar em "Salvar"
  9. Verificar no banco de dados
- **Resultado Esperado:**
  - Configuracao criada com sucesso
  - Toast "Configuracao salva"
  - Registro no banco com tenant_id correto
  - Job agendado no scheduler
  - Proxima execucao calculada

---

### CN-E2E-02 - Gerar relatorio sob demanda e baixar PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario autenticado
  - Dados de atividade existem no periodo
- **Fluxo:**
  1. Navegar para "Relatorios > Gerar"
  2. Selecionar tipo = "Atividade Diaria"
  3. Definir periodo = "Hoje"
  4. Selecionar formato = "PDF"
  5. Clicar em "Gerar"
  6. Aguardar loading
  7. Visualizar preview
  8. Clicar em "Baixar PDF"
  9. Verificar download
- **Resultado Esperado:**
  - Relatorio gerado em < 10s
  - Preview com metricas visiveis
  - PDF baixado com sucesso
  - Arquivo valido e abrivel
  - Nome: relatorio_atividade_20251201.pdf

---

### CN-E2E-03 - Visualizar dashboard com metricas em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario autenticado
  - Atividades registradas no dia
- **Fluxo:**
  1. Acessar "Dashboard > Atividade"
  2. Verificar KPIs carregados
  3. Verificar graficos renderizados
  4. Selecionar periodo "7 dias"
  5. Verificar atualizacao dos graficos
- **Resultado Esperado:**
  - Dashboard carrega em < 2s
  - KPIs com valores corretos
  - Graficos renderizados
  - Comparativos visiveis
  - Atualizacao dinamica ao trocar periodo

---

### CN-E2E-04 - Job automatico envia relatorio por email

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s (com espera do job) |

- **Pre-condicao:**
  - Configuracao ativa com horario proximo
  - Servidor de email configurado (mock)
- **Fluxo:**
  1. Criar configuracao com horario em 1 minuto
  2. Aguardar execucao do job
  3. Verificar email enviado (inbox mock)
  4. Verificar anexo PDF
  5. Verificar registro de envio no banco
- **Resultado Esperado:**
  - Job executado no horario correto
  - Email enviado para destinatarios
  - Anexo PDF presente e valido
  - Corpo do email com resumo
  - Proxima execucao agendada

---

### CN-E2E-05 - Consultar historico de relatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Relatorios gerados anteriormente
- **Fluxo:**
  1. Acessar "Relatorios > Historico"
  2. Verificar listagem
  3. Filtrar por tipo
  4. Ordenar por data
  5. Clicar em "Download" de um relatorio
- **Resultado Esperado:**
  - Lista carregada com paginacao
  - Apenas relatorios do tenant visivel
  - Filtros funcionando
  - Download funciona

---

### CN-E2E-06 - Gerar relatorio com filtros customizados

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario autenticado
  - Multiplas competencias com dados
- **Fluxo:**
  1. Gerar relatorio
  2. Selecionar filtro "Competencia = NOTAS"
  3. Selecionar filtro "Usuario = Joao"
  4. Gerar
  5. Verificar metricas filtradas
- **Resultado Esperado:**
  - Apenas dados da competencia NOTAS
  - Apenas atividades do usuario Joao
  - Metricas calculadas corretamente
  - tenant_id sempre aplicado

---

## Fluxos Criticos

### CN-E2E-07 - Testar configuracao antes de salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario na tela de configuracao
- **Fluxo:**
  1. Preencher configuracao
  2. Clicar em "Testar"
  3. Aguardar geracao
  4. Verificar email de teste
  5. Verificar que configuracao NAO foi salva
- **Resultado Esperado:**
  - Relatorio de teste gerado
  - Email enviado
  - Configuracao nao salva permanentemente
  - Toast "Email de teste enviado"

---

### CN-E2E-08 - Erro ao configurar sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario com role "Operador" (sem Admin)
- **Fluxo:**
  1. Tentar acessar "Configuracoes"
  2. Verificar bloqueio
- **Resultado Esperado:**
  - Acesso negado
  - Mensagem "Permissao negada"
  - Redirect ou mensagem de erro

---

### CN-E2E-09 - Relatorio grande gerado em background

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 90s |

- **Pre-condicao:**
  - Periodo com muitos dados (1 ano)
- **Fluxo:**
  1. Gerar relatorio de 1 ano
  2. Verificar resposta 202 Accepted
  3. Aguardar notificacao
  4. Verificar status
  5. Baixar quando concluido
- **Resultado Esperado:**
  - Resposta imediata (202)
  - Processamento em background
  - Notificacao quando concluir
  - Download funciona

---

### CN-E2E-10 - Falha no envio de email com retry

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Servidor de email indisponivel (simulado)
  - Configuracao ativa
- **Fluxo:**
  1. Job tenta enviar
  2. Falha capturada
  3. Verificar retry agendado
  4. Verificar notificacao ao admin
- **Resultado Esperado:**
  - Erro nao quebra job
  - Retry agendado
  - Admin notificado apos 3 falhas
  - Relatorio salvo mesmo sem envio

---

## Integracao Real

### CN-E2E-11 - Isolamento multi-tenant em relatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Dados de multiplos tenants
  - Usuario do Tenant A logado
- **Fluxo:**
  1. Gerar relatorio
  2. Verificar metricas no preview
  3. Verificar dados no banco
  4. Confirmar tenant_id em todas as queries
- **Resultado Esperado:**
  - Apenas dados do Tenant A
  - Nenhum dado do Tenant B
  - Queries incluem WHERE tenant_id = X
  - Impossivel bypass

---

### CN-E2E-12 - Dashboard cache e performance

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Dashboard nunca acessado (cache limpo)
- **Fluxo:**
  1. Acessar dashboard (primeira vez)
  2. Medir tempo de carregamento
  3. Recarregar dashboard (cache)
  4. Medir tempo novamente
- **Resultado Esperado:**
  - Primeira carga: < 2s
  - Segunda carga: < 500ms (cache)
  - Metricas identicas
  - Header X-Cache: HIT na segunda

---

### CN-E2E-13 - CRUD completo de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 45s |

- **Pre-condicao:**
  - Usuario admin
- **Fluxo:**
  1. CREATE: Criar nova configuracao
  2. READ: Verificar na listagem
  3. UPDATE: Editar periodicidade
  4. DISABLE: Desativar configuracao
  5. DELETE: Excluir configuracao
- **Resultado Esperado:**
  - Todas as operacoes com sucesso
  - Dados corretos no banco
  - tenant_id preservado
  - Jobs agendados/removidos corretamente

---

## Seguranca E2E

### CN-E2E-14 - Bloqueio de acesso a configuracao de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A
  - Configuracao do Tenant B existe
- **Fluxo:**
  1. Tentar acessar URL direta: /relatorios/config/{id-tenant-b}
  2. Verificar bloqueio
- **Resultado Esperado:**
  - Erro 404 ou "Nao encontrado"
  - Nenhum dado do Tenant B exposto
  - Log de seguranca registrado

---

### CN-E2E-15 - Bloqueio de download de relatorio de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario do Tenant A
  - Relatorio do Tenant B existe
- **Fluxo:**
  1. Tentar baixar relatorio do Tenant B via URL
  2. Verificar bloqueio
- **Resultado Esperado:**
  - Erro 404
  - Download bloqueado
  - Log de tentativa cross-tenant

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Critica | Cypress + Email Mock |
| CN-E2E-11 | UC02 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-14 | UC01 | Seguranca | Critica | Cypress/Playwright |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
