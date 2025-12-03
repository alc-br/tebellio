# Cenarios de Teste Backend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**UC Relacionado:** UC-RF078
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 12 | CN-BE-01 a CN-BE-12 |
| Negativos (Validacoes) | 10 | CN-BE-13 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 8 | CN-BE-28 a CN-BE-35 |
| Performance | 3 | CN-BE-36 a CN-BE-38 |
| **TOTAL** | **38** | - |

---

## UC01 - Definir IntegrationHash

### Cenarios Positivos

#### CN-BE-01 - Criar livro com integration_hash via API

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado, tipo_livro e serie validos
- **Dados de Entrada:** payload com integration_hash UUID valido
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com integration_hash associado
  - Hash retornado no response
  - tenant_id injetado automaticamente
  - Hash unico no tenant verificado

---

#### CN-BE-02 - Criar livro sem integration_hash (opcional)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** payload sem campo integration_hash
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com integration_hash = NULL
  - Campo opcional aceito como vazio
  - Demais dados do livro salvos corretamente

---

#### CN-BE-03 - Atualizar livro adicionando integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro existente sem integration_hash
- **Dados de Entrada:** PUT com integration_hash UUID valido
- **Acao:** PUT /api/livros/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - integration_hash atualizado no livro
  - Hash validado (formato UUID)
  - Unicidade verificada no tenant

---

#### CN-BE-04 - Validar formato UUID v4

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** integration_hash = "550e8400-e29b-41d4-a716-446655440000"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - Hash aceito (formato correto)
  - Validacao de UUID passa
  - Versao 4 do UUID reconhecida
  - Livro criado com sucesso

---

### Cenarios Negativos

#### CN-BE-13 - Rejeitar hash invalido (nao-UUID)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** integration_hash = "abc-123-invalido"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Formato de hash invalido"
  - Livro NAO criado
  - Erro de validacao retornado

---

#### CN-BE-14 - Rejeitar hash duplicado no tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Hash "550e8400-e29b-41d4-a716-446655440000" ja existe no Tenant A
- **Dados de Entrada:** Mesmo hash para novo livro no Tenant A
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Hash ja utilizado"
  - Constraint de unicidade ativado
  - Livro NAO criado

---

#### CN-BE-15 - Rejeitar formato UUID invalido (hifens faltando)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** integration_hash = "550e8400e29b41d4a716446655440000" (sem hifens)
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Formato de hash invalido"
  - Validacao UUID rejeita formato incorreto

---

#### CN-BE-16 - Rejeitar string vazia como hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** integration_hash = ""
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Hash invalido ou vazio"
  - OU campo tratado como NULL (opcional vazio)

---

## UC02 - Buscar por IntegrationHash

### Cenarios Positivos

#### CN-BE-05 - Buscar livro por hash existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com hash "550e8400-e29b-41d4-a716-446655440000" no Tenant A
- **Dados de Entrada:** GET /api/livros/by-hash/{hash}
- **Acao:** Buscar por hash
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados completos do livro retornados
  - tenant_id do livro = tenant_id do usuario
  - Busca usa indice otimizado

---

#### CN-BE-06 - Busca indexada por tenant_id + hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Hash valido
- **Acao:** GET /api/livros/by-hash/{hash}
- **Resultado Esperado:**
  - Query usa indice composto (tenant_id, integration_hash)
  - Tempo de resposta < 100ms
  - Explain plan mostra uso de indice
  - Isolamento multi-tenant garantido

---

### Cenarios Negativos

#### CN-BE-17 - Hash nao encontrado no tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Hash nao existe no tenant do usuario
- **Dados de Entrada:** GET /api/livros/by-hash/{hash-inexistente}
- **Acao:** Buscar hash inexistente
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Livro nao encontrado"
  - Nenhum dado retornado

---

#### CN-BE-18 - Hash mal formatado na busca

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/livros/by-hash/abc-123-invalido
- **Acao:** Buscar com hash invalido
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Hash invalido"
  - Validacao de formato antes da query

---

## UC03 - Validar Unicidade de Hash

### Cenarios Positivos

#### CN-BE-07 - Mesmo hash em tenants diferentes (permitido)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Hash "550e8400-e29b-41d4-a716-446655440000" existe no Tenant A
- **Dados de Entrada:** Criar livro com mesmo hash no Tenant B
- **Acao:** POST /api/livros (Tenant B)
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com sucesso
  - Unicidade e por tenant (nao global)
  - Constraint permite duplicacao entre tenants

---

#### CN-BE-08 - Atualizar hash do proprio livro (permite)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro ID=123 tem hash "550e8400-e29b-41d4-a716-446655440000"
- **Dados de Entrada:** PUT /api/livros/123 com mesmo hash
- **Acao:** Atualizar outros campos do livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Atualizacao aceita (hash proprio)
  - Validacao nao bloqueia proprio hash
  - Demais campos atualizados

---

### Cenarios Negativos

#### CN-BE-19 - Violacao de constraint de unicidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Hash ja existe no tenant
- **Dados de Entrada:** Insert com hash duplicado
- **Acao:** Forcar insert no banco
- **Resultado Esperado:**
  - Erro de constraint UNIQUE
  - Mensagem clara de duplicacao
  - Rollback da transacao
  - Integridade mantida

---

## UC04 - Sincronizar com ERP

### Cenarios Positivos

#### CN-BE-09 - Webhook inclui integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Evento "ato.created" disparado
- **Dados de Entrada:** Livro com integration_hash definido
- **Acao:** Processar evento e gerar webhook
- **Resultado Esperado:**
  - Payload webhook contem integration_hash
  - Hash enviado ao ERP
  - ERP pode localizar livro pelo hash
  - Sincronismo bidirecional funcional

---

#### CN-BE-10 - Endpoint de sincronismo usa hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** ERP envia atualizacao com integration_hash
- **Dados de Entrada:** POST /api/sync/livros com hash
- **Acao:** Processar sincronismo
- **Resultado Esperado:**
  - Livro localizado pelo hash
  - Atualizacao aplicada corretamente
  - Resposta confirmando sincronismo
  - Log de integracao registrado

---

### Cenarios Negativos

#### CN-BE-20 - Sincronismo com hash inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** ERP envia hash que nao existe no GED
- **Dados de Entrada:** Sincronismo com hash desconhecido
- **Acao:** Tentar atualizar livro inexistente
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Erro registrado no log
  - Flag para criacao automatica (opcional)
  - Retry enfileirado

---

## Cenarios de Borda

#### CN-BE-23 - Hash NULL permitido (campo opcional)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** integration_hash = null (explicito)
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo salvo como NULL
  - Nenhum erro de validacao
  - Livro funcional sem hash

---

#### CN-BE-24 - Multiplos livros sem hash no mesmo tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant A
- **Dados de Entrada:** Criar 3 livros sem integration_hash
- **Acao:** POST /api/livros (3 vezes)
- **Resultado Esperado:**
  - Todos criados com sucesso
  - Todos com integration_hash = NULL
  - Constraint permite multiplos NULL
  - Nenhum conflito

---

#### CN-BE-25 - Atualizar hash para NULL

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com hash definido
- **Dados de Entrada:** PUT com integration_hash = null
- **Acao:** Remover hash do livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Hash removido (NULL)
  - Livro permanece funcional
  - Sincronismo ERP pode quebrar (alertar)

---

#### CN-BE-26 - Hash com letras maiusculas vs minusculas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Hash com letras maiusculas
- **Acao:** POST com "550E8400-E29B-41D4-A716-446655440000"
- **Resultado Esperado:**
  - Hash normalizado para lowercase
  - OU aceito em qualquer case (case-insensitive)
  - Busca funciona independente do case
  - Consistencia garantida

---

#### CN-BE-27 - Atualizar livro mantendo hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com hash definido
- **Dados de Entrada:** PUT sem campo integration_hash
- **Acao:** Atualizar outros campos
- **Resultado Esperado:**
  - HTTP 200 OK
  - integration_hash mantido (nao alterado)
  - Apenas campos enviados atualizados
  - Hash preservado

---

## Cenarios de Seguranca

#### CN-BE-28 - Busca cross-tenant bloqueada por hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Hash existe no Tenant B, usuario do Tenant A
- **Dados de Entrada:** GET /api/livros/by-hash/{hash-tenant-b}
- **Acao:** Tentar buscar hash de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B retornado
  - Filtro tenant_id aplicado
  - Log de seguranca registrado

---

#### CN-BE-29 - Constraint de banco impede duplicacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Hash duplicado no tenant
- **Dados de Entrada:** Insert direto no banco (bypass API)
- **Acao:** Forcar duplicacao
- **Resultado Esperado:**
  - Constraint UNIQUE bloqueia insert
  - Erro de violacao retornado
  - Integridade referencial mantida
  - API nao consegue burlar regra

---

#### CN-BE-30 - Log de auditoria em alteracao de hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro existente
- **Dados de Entrada:** PUT alterando integration_hash
- **Acao:** Atualizar hash
- **Resultado Esperado:**
  - Log de auditoria criado
  - Campos: user_id, livro_id, hash_antigo, hash_novo
  - Timestamp registrado
  - Rastreabilidade completa

---

#### CN-BE-31 - Injecao SQL via hash bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Hash = "' OR '1'='1'--"
- **Acao:** GET /api/livros/by-hash/{payload-sqli}
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Query parametrizada protege
  - Nenhum dado vazado
  - Log de tentativa de ataque

---

#### CN-BE-32 - Rate limiting em busca por hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** 100 buscas por hash em 1 minuto
- **Acao:** Flood de requisicoes
- **Resultado Esperado:**
  - Primeiras requisicoes processadas
  - Apos limite: HTTP 429 Too Many Requests
  - Rate limit por IP/usuario
  - Protecao contra enumeracao

---

#### CN-BE-33 - Validacao de permissao para alterar hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario com role "Operador" (sem permissao admin)
- **Dados de Entrada:** PUT alterando integration_hash
- **Acao:** Tentar alterar hash sem permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden (se regra aplicavel)
  - OU HTTP 200 (se todos podem alterar)
  - Permissoes verificadas
  - RBAC aplicado

---

#### CN-BE-34 - Hash nao exposto em logs sensiveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Qualquer operacao com hash
- **Dados de Entrada:** N/A
- **Acao:** Verificar logs de aplicacao
- **Resultado Esperado:**
  - Hash nao aparece em logs de debug
  - Apenas em logs de auditoria (protegidos)
  - Sanitizacao de dados sensiveis
  - LGPD/compliance mantido

---

#### CN-BE-35 - Token de sincronismo valida hash

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** ERP envia sincronismo
- **Dados de Entrada:** Request sem autenticacao valida
- **Acao:** Tentar sincronizar sem token
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Sincronismo bloqueado
  - Token de integracao validado
  - Webhook assinado verificado

---

## Cenarios de Performance

#### CN-BE-36 - Busca por hash otimizada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** 100.000 livros no banco
- **Dados de Entrada:** GET /api/livros/by-hash/{hash}
- **Acao:** Buscar hash
- **Resultado Esperado:**
  - Tempo de resposta < 100ms
  - Indice composto (tenant_id, integration_hash) usado
  - Explain plan otimizado
  - Nenhum full table scan

---

#### CN-BE-37 - Criacao de livro com hash nao degrada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Sistema sob carga normal
- **Dados de Entrada:** POST /api/livros com hash
- **Acao:** Criar 100 livros simultaneos
- **Resultado Esperado:**
  - Tempo medio < 300ms por criacao
  - Validacao de unicidade nao gera gargalo
  - Throughput mantido
  - Lock de banco minimo

---

#### CN-BE-38 - Constraint de unicidade performatico

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 50.000 livros por tenant
- **Dados de Entrada:** Criar livro com hash novo
- **Acao:** Verificar unicidade
- **Resultado Esperado:**
  - Validacao usa indice
  - Tempo de validacao < 10ms
  - Nenhum scan de tabela
  - Performance constante (O(log n))

---

## Matriz de Rastreabilidade

| Cenario | UC | Regra de Negocio | Prioridade |
|---------|-----|------------------|-----------|
| CN-BE-01 | UC01 | RN-078.1, RN-078.2 | Critica |
| CN-BE-02 | UC01 | RN-078.1 | Alta |
| CN-BE-03 | UC01 | RN-078.2 | Alta |
| CN-BE-04 | UC01 | RN-078.2 | Critica |
| CN-BE-05 | UC02 | RN-078.3 | Critica |
| CN-BE-06 | UC02 | RN-078.3 | Alta |
| CN-BE-07 | UC03 | RN-078.4 | Critica |
| CN-BE-08 | UC03 | RN-078.4 | Alta |
| CN-BE-09 | UC04 | RN-078.3 | Alta |
| CN-BE-10 | UC04 | RN-078.3 | Alta |
| CN-BE-13 | UC01 | RN-078.2 | Critica |
| CN-BE-14 | UC01 | RN-078.4 | Critica |
| CN-BE-28 | UC02 | RN-078.3 | Critica |
| CN-BE-29 | UC03 | RN-078.4 | Critica |
| CN-BE-36 | UC02 | RN-078.3 | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
