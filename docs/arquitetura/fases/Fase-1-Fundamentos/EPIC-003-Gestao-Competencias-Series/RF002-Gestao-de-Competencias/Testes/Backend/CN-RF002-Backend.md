# Cenarios de Teste Backend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**UC Relacionado:** UC-RF002
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 5 | CN-BE-28 a CN-BE-32 |
| Seguranca | 10 | CN-BE-33 a CN-BE-42 |
| Performance | 3 | CN-BE-43 a CN-BE-45 |
| **TOTAL** | **45** | - |

---

## UC01 - Listar Competencias

### Cenarios Positivos

#### CN-BE-01 - Listar competencias do tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado com permissao de gestao de competencias
- **Dados de Entrada:** Authorization: Bearer {token}
- **Acao:** GET /api/competencias
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contendo APENAS competencias do tenant do token
  - Nenhuma competencia de outro tenant
  - Campos: id, tipo, nome, status, livros_count, ultimo_ato, configurada

---

#### CN-BE-02 - Listar com filtro de status ativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado, tenant possui competencias ativas e inativas
- **Dados de Entrada:** GET /api/competencias?status=ATIVO
- **Acao:** Listar com filtro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas competencias com status=ATIVO retornadas
  - Competencias inativas excluidas da resposta

---

#### CN-BE-03 - Verificar indicadores visuais calculados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado, competencias cadastradas
- **Dados de Entrada:** GET /api/competencias
- **Acao:** Listar competencias
- **Resultado Esperado:**
  - Campo "configurada": true/false baseado em validacao
  - Campo "livros_count": quantidade de livros vinculados
  - Campo "ultimo_ato": data do ultimo ato lavrado (ou null)

---

## UC02 - Criar Competencia

### Cenarios Positivos

#### CN-BE-04 - Criar competencia tipo NOTAS

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado, tipo NOTAS ainda nao existe no tenant
- **Dados de Entrada:**
  ```json
  {
    "tipo": "NOTAS",
    "nome_personalizado": "Tabelionato de Notas",
    "responsavel_id": "uuid-usuario",
    "campos_especificos": {
      "numero_tabelionato": "1o",
      "comarca": "Sao Paulo",
      "circunscricao": "Capital"
    }
  }
  ```
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Competencia criada com tenant_id do token
  - Status inicial: ATIVO
  - Campos especificos salvos corretamente
  - Response contém id gerado

---

#### CN-BE-05 - Criar competencia tipo CIVIL

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado, tipo CIVIL ainda nao existe no tenant
- **Dados de Entrada:**
  ```json
  {
    "tipo": "CIVIL",
    "responsavel_id": "uuid-usuario",
    "campos_especificos": {
      "numero_rcpn": "01",
      "circunscricao": "1a Circunscricao",
      "subdistrito": "Centro"
    }
  }
  ```
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Competencia criada com campos especificos de CIVIL
  - Validacoes especificas de CIVIL aplicadas

---

#### CN-BE-06 - Criar competencia tipo IMOVEIS

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado, tipo IMOVEIS ainda nao existe no tenant
- **Dados de Entrada:**
  ```json
  {
    "tipo": "IMOVEIS",
    "responsavel_id": "uuid-usuario",
    "campos_especificos": {
      "numero_ri": "01",
      "circunscricao": "1a",
      "comarca": "Sao Paulo"
    }
  }
  ```
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Competencia criada com campos obrigatorios de IMOVEIS

---

#### CN-BE-07 - Criar com nome personalizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Body com nome_personalizado="Meu Cartorio de Notas"
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo nome retorna o nome personalizado

---

### Cenarios Negativos

#### CN-BE-16 - Criar competencia duplicada no mesmo tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant ja possui competencia tipo NOTAS
- **Dados de Entrada:** Body com tipo="NOTAS"
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Esta competencia ja existe no cartorio"
  - Competencia NAO criada

---

#### CN-BE-17 - Criar sem campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Body sem campo "tipo"
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem de validacao listando campos obrigatorios
  - Detalhes: "tipo" is required

---

#### CN-BE-18 - Criar com tipo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Body com tipo="INVALIDO"
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tipo de competencia invalido"
  - Lista de tipos validos: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS

---

#### CN-BE-19 - Criar sem campos especificos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado, tipo CIVIL
- **Dados de Entrada:** Body tipo=CIVIL sem campos_especificos.numero_rcpn
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo obrigatorio ausente: numero_rcpn"

---

#### CN-BE-20 - Criar sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado SEM permissao de gestao de competencias
- **Dados de Entrada:** Body valido
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Sem permissao para gerenciar competencias"

---

## UC03 - Editar Competencia

### Cenarios Positivos

#### CN-BE-08 - Editar nome personalizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia existe no tenant
- **Dados de Entrada:** PUT /api/competencias/{id} com { "nome_personalizado": "Novo Nome" }
- **Acao:** Atualizar competencia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo nome atualizado
  - Tipo permanece inalterado (nao editavel)

---

#### CN-BE-09 - Editar responsavel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia existe, novo responsavel e usuario valido do tenant
- **Dados de Entrada:** PUT com { "responsavel_id": "uuid-novo-responsavel" }
- **Acao:** Atualizar responsavel
- **Resultado Esperado:**
  - HTTP 200 OK
  - Responsavel atualizado
  - Email de notificacao enviado ao novo responsavel

---

#### CN-BE-10 - Editar campos especificos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia tipo NOTAS existe
- **Dados de Entrada:** PUT com { "campos_especificos": { "comarca": "Nova Comarca" } }
- **Acao:** Atualizar campos especificos
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campos especificos atualizados
  - Log de auditoria registrado

---

### Cenarios Negativos

#### CN-BE-21 - Tentar editar tipo (campo nao editavel)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia tipo NOTAS existe
- **Dados de Entrada:** PUT com { "tipo": "CIVIL" }
- **Acao:** Tentar alterar tipo
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'tipo' nao pode ser alterado"
  - Tipo permanece inalterado

---

#### CN-BE-22 - Editar competencia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, competencia pertence ao Tenant B
- **Dados de Entrada:** PUT /api/competencias/{id-tenant-b}
- **Acao:** Tentar editar competencia de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Competencia NAO atualizada
  - Log de seguranca CRITICO registrado

---

## UC04 - Ativar/Desativar Competencia

### Cenarios Positivos

#### CN-BE-11 - Desativar competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - Fluxo Desativar |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant possui 2+ competencias ativas
- **Dados de Entrada:** PATCH /api/competencias/{id}/desativar
- **Acao:** Desativar competencia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para INATIVO
  - Usuarios perdem acesso a competencia
  - Novos atos bloqueados
  - Consulta de atos existentes permitida

---

#### CN-BE-12 - Ativar competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - Fluxo Ativar |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia inativa com configuracao completa
- **Dados de Entrada:** PATCH /api/competencias/{id}/ativar
- **Acao:** Ativar competencia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para ATIVO
  - Competencia disponivel para uso

---

### Cenarios Negativos

#### CN-BE-23 - Desativar ultima competencia ativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant possui apenas 1 competencia ativa
- **Dados de Entrada:** PATCH /api/competencias/{id}/desativar
- **Acao:** Tentar desativar unica competencia
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Cartorio deve ter ao menos uma competencia ativa"
  - Status permanece ATIVO

---

#### CN-BE-24 - Ativar competencia sem configuracao completa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia inativa sem campos obrigatorios preenchidos
- **Dados de Entrada:** PATCH /api/competencias/{id}/ativar
- **Acao:** Tentar ativar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Complete a configuracao antes de ativar"
  - Lista de campos pendentes

---

## UC05 - Configurar Competencia

### Cenarios Positivos

#### CN-BE-13 - Configurar numeracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia existe e esta ativa
- **Dados de Entrada:**
  ```json
  {
    "numeracao": {
      "formato": "SEQUENCIAL",
      "proximo_numero": 1,
      "prefixo": "NOT",
      "zerar_anualmente": true
    }
  }
  ```
- **Acao:** PUT /api/competencias/{id}/configuracao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Configuracao de numeracao salva

---

#### CN-BE-14 - Configurar integracao API

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia existe
- **Dados de Entrada:**
  ```json
  {
    "integracao": {
      "api_habilitada": true,
      "webhook_url": "https://webhook.site/abc123"
    }
  }
  ```
- **Acao:** PUT /api/competencias/{id}/configuracao
- **Resultado Esperado:**
  - HTTP 200 OK
  - API key gerada automaticamente
  - Webhook URL validada

---

#### CN-BE-15 - Restaurar configuracao padrao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia com configuracoes personalizadas
- **Dados de Entrada:** POST /api/competencias/{id}/restaurar-padrao
- **Acao:** Restaurar para valores default
- **Resultado Esperado:**
  - HTTP 200 OK
  - Configuracoes resetadas para valores padrao do tipo

---

### Cenarios Negativos

#### CN-BE-25 - Configurar com proximo numero invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia ja possui atos com numero 100
- **Dados de Entrada:** numeracao.proximo_numero = 50
- **Acao:** PUT /api/competencias/{id}/configuracao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Numero invalido, menor que ultimo utilizado (100)"

---

#### CN-BE-26 - Configurar com webhook_url invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia existe
- **Dados de Entrada:** webhook_url="url-invalida"
- **Acao:** PUT /api/competencias/{id}/configuracao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "URL de webhook invalida"

---

## Cenarios de Borda

#### CN-BE-28 - Criar 5 competencias (todas disponiveis)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant sem competencias
- **Dados de Entrada:** 5 requests POST com tipos diferentes
- **Acao:** Criar todas as 5 competencias
- **Resultado Esperado:**
  - Todas criadas com sucesso
  - Tentativa de criar 6a retorna erro "Todas competencias ja cadastradas"

---

#### CN-BE-29 - Nome personalizado com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** nome_personalizado com 100 caracteres (limite)
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Nome salvo completamente
  - Tentativa com 101 caracteres retorna validacao

---

#### CN-BE-30 - Observacoes com tamanho maximo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** observacoes com 500 caracteres
- **Acao:** POST /api/competencias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Observacoes salvas completamente

---

#### CN-BE-31 - Editar competencia desativada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia com status=INATIVO
- **Dados de Entrada:** PUT /api/competencias/{id}
- **Acao:** Tentar editar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Edicao permitida mesmo com status INATIVO

---

#### CN-BE-32 - Desativar competencia sem livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia sem livros vinculados
- **Dados de Entrada:** PATCH /api/competencias/{id}/desativar
- **Acao:** Desativar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Desativacao permitida sem avisos

---

## Cenarios de Seguranca

#### CN-BE-33 - Listar competencias de outro tenant via ID

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, competencia do Tenant B
- **Dados de Entrada:** GET /api/competencias/{id-tenant-b}
- **Acao:** Tentar acessar competencia de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B retornado
  - Log de seguranca CRITICO

---

#### CN-BE-34 - Deletar competencia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, competencia do Tenant B
- **Dados de Entrada:** DELETE /api/competencias/{id-tenant-b}
- **Acao:** Tentar deletar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Competencia NAO deletada
  - Log de seguranca CRITICO

---

#### CN-BE-35 - Forcar tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** POST com body contendo tenant_id do Tenant B
- **Acao:** Tentar forcar tenant_id
- **Resultado Esperado:**
  - HTTP 201 Created OU HTTP 400
  - Competencia criada com tenant_id do TOKEN (ignorando body)
  - Campo tenant_id do body rejeitado

---

#### CN-BE-36 - SQL Injection no parametro tipo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** tipo="NOTAS' OR '1'='1"
- **Acao:** Tentar SQL injection
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Query parametrizada previne injection
  - Nenhum dado vazado

---

#### CN-BE-37 - XSS no campo nome_personalizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** nome_personalizado="<script>alert('xss')</script>"
- **Acao:** Criar competencia
- **Resultado Esperado:**
  - HTTP 201 Created
  - Script sanitizado/escapado no banco
  - Ao retornar, nao executa script

---

#### CN-BE-38 - Validacao de permissoes por role

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC03, UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com role "Operador" (sem permissao de Admin)
- **Dados de Entrada:** POST /api/competencias
- **Acao:** Tentar criar competencia
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Sem permissao para gerenciar competencias"

---

#### CN-BE-39 - Rate limiting em criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** 10 requests POST em 1 minuto
- **Acao:** Tentar criar multiplas competencias rapidamente
- **Resultado Esperado:**
  - Primeiras 5 requisicoes: sucesso
  - Apos limite: HTTP 429 Too Many Requests

---

#### CN-BE-40 - Validar log de auditoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC03, UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia criada/editada/desativada
- **Dados de Entrada:** N/A
- **Acao:** Consultar tabela audit_logs
- **Resultado Esperado:**
  - Log registrado para cada operacao
  - Campos: user_id, tenant_id, action, entity_type, entity_id, changes

---

#### CN-BE-41 - Validar notificacao ao responsavel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia criada com responsavel
- **Dados de Entrada:** N/A
- **Acao:** Verificar email enviado
- **Resultado Esperado:**
  - Email de notificacao enviado ao responsavel
  - Conteudo: nome da competencia, link de acesso

---

#### CN-BE-42 - Timeout de requisicoes longas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Query complexa que demora > 30s
- **Dados de Entrada:** GET /api/competencias com filtros pesados
- **Acao:** Executar query longa
- **Resultado Esperado:**
  - HTTP 504 Gateway Timeout apos 30s
  - Conexao de BD liberada

---

## Cenarios de Performance

#### CN-BE-43 - Latencia de listagem com muitas competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com 5 competencias e 1000+ livros
- **Dados de Entrada:** GET /api/competencias
- **Acao:** Listar competencias com agregacoes
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Query usa indices de tenant_id
  - P95 < 800ms

---

#### CN-BE-44 - Throughput de criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Sistema sob carga normal
- **Dados de Entrada:** 100 requests POST simultaneas
- **Acao:** Criar competencias (diferentes tipos)
- **Resultado Esperado:**
  - Todas as requisicoes processadas
  - Tempo medio < 300ms por request

---

#### CN-BE-45 - Cache de configuracoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Configuracoes ja carregadas uma vez
- **Dados de Entrada:** GET /api/competencias/{id}/configuracao (2a vez)
- **Acao:** Buscar configuracao em cache
- **Resultado Esperado:**
  - Resposta em < 50ms (cache hit)
  - Nenhuma query ao banco de dados

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Cenarios de Teste |
|-------------|-------------------|-------------------|
| UC01 | RN-002.1 | CN-BE-01, CN-BE-02, CN-BE-03, CN-BE-33 |
| UC02 | RN-002.1, RN-002.2 | CN-BE-04 a CN-BE-07, CN-BE-16 a CN-BE-20 |
| UC03 | RN-002.2 | CN-BE-08 a CN-BE-10, CN-BE-21, CN-BE-22 |
| UC04 | RN-002.3 | CN-BE-11, CN-BE-12, CN-BE-23, CN-BE-24 |
| UC05 | RN-002.2 | CN-BE-13 a CN-BE-15, CN-BE-25, CN-BE-26 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
