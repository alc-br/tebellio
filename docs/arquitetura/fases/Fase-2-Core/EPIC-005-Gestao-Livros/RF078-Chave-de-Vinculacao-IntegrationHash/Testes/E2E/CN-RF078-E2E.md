# Cenarios de Teste E2E - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**UC Relacionado:** UC-RF078
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos de Sincronizacao | 3 | CN-E2E-06 a CN-E2E-08 |
| Fluxos de Validacao | 3 | CN-E2E-09 a CN-E2E-11 |
| Integracao Real | 2 | CN-E2E-12 a CN-E2E-13 |
| **TOTAL** | **13** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Criar livro com integration_hash e visualizar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario autenticado no sistema
  - Tipo de livro e serie cadastrados
- **Fluxo:**
  1. Navegar para menu "Livros"
  2. Clicar em "Novo Livro"
  3. Preencher numero, tipo, serie
  4. Clicar em "Gerar Hash Automaticamente"
  5. Verificar hash gerado no campo
  6. Clicar em "Salvar"
  7. Aguardar confirmacao
  8. Abrir detalhes do livro criado
- **Resultado Esperado:**
  - Livro criado com sucesso
  - Hash UUID v4 gerado automaticamente
  - Hash visivel nos detalhes do livro
  - Botao "Copiar" funcional ao lado do hash
  - Hash salvo no banco de dados

---

### CN-E2E-02 - Criar livro SEM integration_hash (campo opcional)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario autenticado
- **Fluxo:**
  1. Navegar para "Novo Livro"
  2. Preencher campos obrigatorios (numero, tipo, serie)
  3. Deixar campo "Chave de Integracao" vazio
  4. Clicar em "Salvar"
  5. Verificar detalhes do livro
- **Resultado Esperado:**
  - Livro criado com sucesso
  - Campo integration_hash = NULL no banco
  - Detalhes exibem "N/A" ou "-" no campo hash
  - Nenhum erro de validacao

---

### CN-E2E-03 - Buscar livro por integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro com hash "a1b2c3d4-e5f6-4789-a012-345678901234" cadastrado
- **Fluxo:**
  1. Navegar para listagem de livros
  2. Localizar campo "Buscar por Hash de Integracao"
  3. Colar hash "a1b2c3d4-e5f6-4789-a012-345678901234"
  4. Aguardar resultado da busca
- **Resultado Esperado:**
  - Listagem filtra e exibe apenas 1 livro
  - Livro correto retornado
  - Hash exibido (truncado) na listagem
  - Tempo de busca < 2s

---

### CN-E2E-04 - Adicionar hash a livro existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro existente sem integration_hash
- **Fluxo:**
  1. Abrir listagem de livros
  2. Selecionar livro sem hash
  3. Clicar em "Editar"
  4. Clicar em "Gerar Hash Automaticamente"
  5. Verificar hash gerado
  6. Clicar em "Salvar"
  7. Verificar atualizacao
- **Resultado Esperado:**
  - Hash adicionado ao livro
  - Atualizacao refletida no banco
  - Detalhes exibem o novo hash
  - Toast de sucesso exibido

---

### CN-E2E-05 - Copiar hash para area de transferencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 5s |

- **Pre-condicao:**
  - Livro com hash visualizado
- **Fluxo:**
  1. Abrir detalhes de livro com hash
  2. Localizar campo "Chave de Integracao"
  3. Clicar no botao "Copiar" ao lado do hash
  4. Verificar feedback visual
  5. Colar em campo de texto externo (validacao manual ou via script)
- **Resultado Esperado:**
  - Hash copiado para clipboard
  - Toast "Hash copiado" exibido
  - Hash colado corresponde ao original
  - Funcionalidade cross-browser

---

## Fluxos de Sincronizacao

### CN-E2E-06 - Criar ato e verificar webhook com integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Sincronizacao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro com hash cadastrado
  - Webhook configurado para evento "ato.created"
  - Endpoint de webhook mockado/capturavel
- **Fluxo:**
  1. Navegar para livro com hash
  2. Clicar em "Novo Ato"
  3. Preencher dados do ato
  4. Salvar ato
  5. Capturar payload do webhook enviado
- **Resultado Esperado:**
  - Webhook disparado automaticamente
  - Payload contem campo "integration_hash"
  - Hash corresponde ao livro
  - Timestamp correto no payload

---

### CN-E2E-07 - Sincronizacao bidirecional: atualizar via hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Sincronizacao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro com hash no sistema GED
  - Endpoint de sincronismo /api/sync/livros disponivel
- **Fluxo:**
  1. Enviar requisicao POST /api/sync/livros com integration_hash
  2. Incluir atualizacoes no payload (ex: status="ENCERRADO")
  3. Verificar resposta da API
  4. Abrir detalhes do livro na UI
- **Resultado Esperado:**
  - Livro localizado pelo hash
  - Atualizacoes aplicadas
  - UI reflete mudancas
  - Log de integracao criado

---

### CN-E2E-08 - Tentar sincronizar com hash inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Sincronizacao |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Hash "99999999-9999-4999-9999-999999999999" nao existe
- **Fluxo:**
  1. Enviar POST /api/sync/livros com hash inexistente
  2. Verificar resposta
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Livro nao encontrado"
  - Log de erro registrado
  - Retry enfileirado (se aplicavel)

---

## Fluxos de Validacao

### CN-E2E-09 - Rejeitar hash duplicado no mesmo tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro com hash "a1b2c3d4-e5f6-4789-a012-345678901234" ja existe no Tenant A
- **Fluxo:**
  1. Usuario do Tenant A tenta criar novo livro
  2. Preenche formulario
  3. Insere hash "a1b2c3d4-e5f6-4789-a012-345678901234" (duplicado)
  4. Clica em "Salvar"
- **Resultado Esperado:**
  - Erro exibido: "Hash ja utilizado"
  - Formulario nao e submetido
  - Livro NAO criado
  - Campo hash destacado em vermelho

---

### CN-E2E-10 - Permitir mesmo hash em tenants diferentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Hash "d4e5f6a7-b8c9-4012-d345-678901234567" existe no Tenant A
  - Usuario do Tenant B autenticado
- **Fluxo:**
  1. Usuario do Tenant B cria novo livro
  2. Insere mesmo hash "d4e5f6a7-b8c9-4012-d345-678901234567"
  3. Salva livro
  4. Verifica criacao
  5. Usuario do Tenant A busca por hash (verificacao de isolamento)
- **Resultado Esperado:**
  - Livro criado com sucesso no Tenant B
  - Mesmo hash permitido entre tenants
  - Tenant A nao visualiza livro do Tenant B
  - Isolamento multi-tenant garantido

---

### CN-E2E-11 - Rejeitar formato de hash invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Validacao |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario no formulario de novo livro
- **Fluxo:**
  1. Preencher campos obrigatorios
  2. Digitar "abc-123-invalido" no campo hash
  3. Sair do campo (blur)
  4. Tentar salvar
- **Resultado Esperado:**
  - Validacao client-side exibe erro
  - Mensagem: "Formato invalido. Use UUID v4"
  - Botao "Salvar" desabilitado
  - Requisicao NAO enviada ao backend

---

## Integracao Real

### CN-E2E-12 - Verificar indice de busca por hash no banco

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Banco de dados com 10.000 livros
  - Hash "a1b2c3d4-e5f6-4789-a012-345678901234" em um livro
- **Fluxo:**
  1. Fazer busca por hash via API
  2. Medir tempo de resposta
  3. Executar EXPLAIN no banco
  4. Verificar uso de indice
- **Resultado Esperado:**
  - Tempo de resposta < 100ms
  - Indice (tenant_id, integration_hash) utilizado
  - Nenhum full table scan
  - Query otimizada

---

### CN-E2E-13 - Fluxo completo: criar -> vincular documentos -> buscar por hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02, UC04 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario autenticado
  - Sistema de arquivos configurado
- **Fluxo:**
  1. CRIAR: Criar novo livro com hash gerado
  2. Salvar e obter ID do livro
  3. VINCULAR: Criar ato no livro
  4. Anexar documento PDF ao ato
  5. BUSCAR: Buscar livro pelo hash
  6. Abrir detalhes e verificar ato e documento
  7. WEBHOOK: Verificar webhook disparado
- **Resultado Esperado:**
  - Livro criado com hash
  - Ato vinculado corretamente
  - Documento anexado e acessivel
  - Busca por hash retorna livro
  - Webhook contem hash e dados do ato
  - Integracao end-to-end funcional

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01, UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-03 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-04 | UC01 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-05 | UC02 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-06 | UC04 | Sincronizacao | Alta | Cypress + Webhook Mock |
| CN-E2E-07 | UC04 | Sincronizacao | Alta | Cypress/Playwright |
| CN-E2E-08 | UC04 | Sincronizacao | Media | Cypress/Playwright |
| CN-E2E-09 | UC01 | Validacao | Critica | Cypress/Playwright |
| CN-E2E-10 | UC03 | Validacao | Critica | Cypress + Multi-tenant |
| CN-E2E-11 | UC01 | Validacao | Alta | Cypress/Playwright |
| CN-E2E-12 | UC02 | Integracao | Alta | Cypress + DB Check |
| CN-E2E-13 | UC01, UC02, UC04 | Integracao | Critica | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-078.1: Hash opcional | CN-E2E-01, CN-E2E-02 |
| RN-078.2: Formato UUID | CN-E2E-01, CN-E2E-11 |
| RN-078.3: Busca indexada | CN-E2E-03, CN-E2E-12 |
| RN-078.4: Unicidade por tenant | CN-E2E-09, CN-E2E-10 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
