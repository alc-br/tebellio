# Casos de Teste Backend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**CN Relacionado:** CN-RF078-Backend
**MT Relacionado:** MT-RF078-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Criacao com Hash | 6 | TC-BE-01 a TC-BE-06 |
| Busca por Hash | 5 | TC-BE-07 a TC-BE-11 |
| Validacao de Unicidade | 5 | TC-BE-12 a TC-BE-16 |
| Sincronizacao | 4 | TC-BE-17 a TC-BE-20 |
| Seguranca | 5 | TC-BE-21 a TC-BE-25 |
| **TOTAL** | **25** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 25 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Criacao com Hash (UC01)

### TC-BE-01 - Criar livro com integration_hash valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-01, MT-HASH-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 autenticado
- Tipo de livro e serie validos

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/livros | MT-HASH-01 | HTTP 201 Created |
| 3 | Verificar response | - | integration_hash presente |
| 4 | Verificar tenant_id | - | tenant_id = token tenant_id |
| 5 | Consultar banco | - | Hash salvo corretamente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie_id": "550e8400-e29b-41d4-a716-446655440300",
  "numero": "001",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-novo-livro",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "tipo_livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie_id": "550e8400-e29b-41d4-a716-446655440300",
  "numero": "001",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234",
  "status": "ABERTO",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] integration_hash salvo no banco
- [ ] Hash retornado no response
- [ ] tenant_id injetado automaticamente
- [ ] Formato UUID validado

---

### TC-BE-02 - Criar livro sem integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie_id": "550e8400-e29b-41d4-a716-446655440300",
  "numero": "002"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-novo-livro",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "numero": "002",
  "integration_hash": null,
  "status": "ABERTO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] integration_hash = NULL no banco
- [ ] Campo opcional aceito como vazio
- [ ] Livro criado normalmente

---

### TC-BE-03 - Atualizar livro adicionando hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-LIVRO-SEM-HASH, MT-HASH-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro MT-LIVRO-SEM-HASH existe sem integration_hash

#### Request

```http
PUT /api/livros/{id-livro-sem-hash}
Authorization: Bearer {token}
Content-Type: application/json

{
  "integration_hash": "b2c3d4e5-f6a7-4890-b123-456789012345"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-livro",
  "integration_hash": "b2c3d4e5-f6a7-4890-b123-456789012345",
  "updated_at": "2025-12-01T10:05:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Hash adicionado ao livro
- [ ] Unicidade verificada no tenant
- [ ] Formato UUID validado

---

### TC-BE-04 - Rejeitar hash invalido (nao-UUID)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-01, MT-HASH-INVALID-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie_id": "550e8400-e29b-41d4-a716-446655440300",
  "numero": "003",
  "integration_hash": "abc-123-invalido"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "validation_error",
  "message": "Formato de hash invalido",
  "field": "integration_hash"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem de erro clara
- [ ] Livro NAO criado
- [ ] Validacao UUID funcionando

---

### TC-BE-05 - Rejeitar hash duplicado no tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-USER-01, MT-LIVRO-01 (hash existente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro MT-LIVRO-01 com hash "a1b2c3d4-e5f6-4789-a012-345678901234" no Tenant A

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie_id": "550e8400-e29b-41d4-a716-446655440300",
  "numero": "004",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Hash ja utilizado",
  "field": "integration_hash"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Constraint de unicidade ativo
- [ ] Livro NAO criado
- [ ] Mensagem clara

---

### TC-BE-06 - Permitir mesmo hash em tenants diferentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-USER-02 (Tenant B), MT-HASH-01 (existe em Tenant A) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Hash "a1b2c3d4-e5f6-4789-a012-345678901234" existe no Tenant A
- Usuario MT-USER-02 pertence ao Tenant B

#### Request

```http
POST /api/livros
Authorization: Bearer {token-tenant-b}
Content-Type: application/json

{
  "tipo_livro_id": "uuid-tipo",
  "serie_id": "uuid-serie",
  "numero": "001",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] Livro criado com sucesso no Tenant B
- [ ] Mesmo hash permitido entre tenants
- [ ] Unicidade por tenant funcionando

---

## Testes de Busca por Hash (UC02)

### TC-BE-07 - Buscar livro por hash existente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-01, MT-LIVRO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro MT-LIVRO-01 com hash "a1b2c3d4-e5f6-4789-a012-345678901234" no Tenant A

#### Request

```http
GET /api/livros/by-hash/a1b2c3d4-e5f6-4789-a012-345678901234
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-livro-01",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "numero": "001",
  "tipo": "Livro A",
  "serie": "SEDE",
  "status": "ABERTO",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Dados completos do livro retornados
- [ ] tenant_id corresponde ao usuario
- [ ] Tempo de resposta < 100ms

---

### TC-BE-08 - Hash nao encontrado no tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-USER-01, MT-HASH-INEXISTENTE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/by-hash/99999999-9999-4999-9999-999999999999
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found",
  "message": "Livro nao encontrado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado retornado
- [ ] Mensagem adequada

---

### TC-BE-09 - Busca cross-tenant bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-01 (Tenant A), MT-LIVRO-02 (Tenant B) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com hash "b2c3d4e5-f6a7-4890-b123-456789012345" existe no Tenant B
- Usuario do Tenant A tenta buscar

#### Request

```http
GET /api/livros/by-hash/b2c3d4e5-f6a7-4890-b123-456789012345
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found",
  "message": "Livro nao encontrado"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_HASH_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "integration_hash": "b2c3d4e5-f6a7-4890-b123-456789012345",
  "tenant_id_recurso": "uuid-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca registrado
- [ ] Filtro tenant_id aplicado

---

### TC-BE-10 - Hash mal formatado rejeitado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-USER-01, MT-HASH-INVALID-02 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/by-hash/abc-123-invalido
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Hash invalido"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao antes da query
- [ ] Mensagem clara

---

### TC-BE-11 - Performance de busca por hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-USER-01, MT-LIVRO-01, MT-LOAD-DATA |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 100.000 livros no banco (carga de teste)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | GET /api/livros/by-hash/{hash} | Hash valido | HTTP 200 |
| 2 | Medir tempo de resposta | - | < 100ms |
| 3 | Verificar explain plan | - | Indice usado |
| 4 | Verificar logs de DB | - | Nenhum table scan |

#### Criterios de Aprovacao
- [ ] Tempo < 100ms
- [ ] Indice (tenant_id, integration_hash) usado
- [ ] Nenhum full table scan
- [ ] Performance constante

---

## Testes de Validacao de Unicidade (UC03)

### TC-BE-12 - Atualizar hash do proprio livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro ID=MT-LIVRO-01 com hash "a1b2c3d4-e5f6-4789-a012-345678901234"

#### Request

```http
PUT /api/livros/{id-livro-01}
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": "001-A",
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Atualizacao aceita
- [ ] Hash proprio nao causa conflito
- [ ] Outros campos atualizados

---

### TC-BE-13 - Constraint de banco valida unicidade

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-TENANT-01, MT-HASH-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Query de Teste

```sql
-- Tentar inserir hash duplicado diretamente
INSERT INTO livros (id, tenant_id, numero, integration_hash)
VALUES (
  uuid_generate_v4(),
  '550e8400-e29b-41d4-a716-446655440000',
  '999',
  'a1b2c3d4-e5f6-4789-a012-345678901234'  -- Hash ja existe
);
```

#### Resultado Esperado

```
ERROR: duplicate key value violates unique constraint "uq_livro_integration_hash"
DETAIL: Key (tenant_id, integration_hash)=(550e8400-e29b-41d4-a716-446655440000, a1b2c3d4-e5f6-4789-a012-345678901234) already exists.
```

#### Criterios de Aprovacao
- [ ] Constraint bloqueia insert
- [ ] Erro de violacao retornado
- [ ] Integridade mantida
- [ ] API nao burla regra

---

## Testes de Sincronizacao (UC04)

### TC-BE-17 - Webhook inclui integration_hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LIVRO-01, MT-ATO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Webhook configurado para evento "ato.created"
- Livro com integration_hash

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar novo ato | Ato no livro MT-LIVRO-01 | Evento disparado |
| 2 | Capturar webhook | - | Payload recebido |
| 3 | Verificar payload | - | integration_hash presente |
| 4 | Validar estrutura | - | JSON valido |

#### Payload Esperado

```json
{
  "event": "ato.created",
  "timestamp": "2025-12-01T10:00:00Z",
  "livro": {
    "id": "uuid-livro",
    "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234",
    "numero": "001"
  },
  "ato": {
    "numero": "001",
    "tipo": "Nascimento"
  }
}
```

#### Criterios de Aprovacao
- [ ] Webhook enviado
- [ ] integration_hash incluido no payload
- [ ] ERP pode localizar livro
- [ ] Timestamp correto

---

### TC-BE-18 - Sincronismo por hash funciona

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/sync/livros
Authorization: Bearer {integration-token}
Content-Type: application/json

{
  "integration_hash": "a1b2c3d4-e5f6-4789-a012-345678901234",
  "updates": {
    "status": "ENCERRADO",
    "data_encerramento": "2025-12-01"
  }
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "success": true,
  "livro_id": "uuid-livro",
  "updated_fields": ["status", "data_encerramento"],
  "sync_timestamp": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] Livro localizado pelo hash
- [ ] Atualizacao aplicada
- [ ] Log de integracao registrado
- [ ] Response confirmatorio

---

## Testes de Seguranca (UC03)

### TC-BE-21 - SQL Injection via hash bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-USER-01, MT-SQLI-HASH |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/by-hash/' OR '1'='1'--
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Hash invalido"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Query parametrizada protege
- [ ] Nenhum dado vazado
- [ ] Log de tentativa registrado

---

### TC-BE-22 - Log de auditoria em alteracao de hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-30 |
| **Massa** | MT-LIVRO-01, MT-HASH-02 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | PUT alterando hash | Novo hash | HTTP 200 |
| 2 | Consultar audit_logs | - | Log encontrado |
| 3 | Verificar campos | - | Todos preenchidos |

#### Log Esperado

```json
{
  "event_type": "INTEGRATION_HASH_UPDATED",
  "user_id": "uuid-user",
  "livro_id": "uuid-livro",
  "hash_antigo": "a1b2c3d4-e5f6-4789-a012-345678901234",
  "hash_novo": "b2c3d4e5-f6a7-4890-b123-456789012345",
  "timestamp": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] Log criado
- [ ] Todos os campos preenchidos
- [ ] Rastreabilidade completa

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-USER-01, MT-HASH-01 | RN-078.1, RN-078.2 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-USER-01 | RN-078.1 | UC01 |
| TC-BE-03 | CN-BE-03 | MT-LIVRO-SEM-HASH, MT-HASH-02 | RN-078.2 | UC01 |
| TC-BE-04 | CN-BE-13 | MT-USER-01, MT-HASH-INVALID-01 | RN-078.2 | UC01 |
| TC-BE-05 | CN-BE-14 | MT-USER-01, MT-LIVRO-01 | RN-078.4 | UC01 |
| TC-BE-06 | CN-BE-07 | MT-USER-02, MT-HASH-01 | RN-078.4 | UC03 |
| TC-BE-07 | CN-BE-05 | MT-USER-01, MT-LIVRO-01 | RN-078.3 | UC02 |
| TC-BE-08 | CN-BE-17 | MT-USER-01, MT-HASH-INEXISTENTE | RN-078.3 | UC02 |
| TC-BE-09 | CN-BE-28 | MT-USER-01, MT-LIVRO-02 | RN-078.3 | UC02 |
| TC-BE-11 | CN-BE-36 | MT-USER-01, MT-LOAD-DATA | RN-078.3 | UC02 |
| TC-BE-17 | CN-BE-09 | MT-LIVRO-01, MT-ATO-01 | RN-078.3 | UC04 |
| TC-BE-21 | CN-BE-31 | MT-USER-01, MT-SQLI-HASH | RN-078.2 | UC03 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |
| TC-BE-04 | - | - | - |
| TC-BE-05 | - | - | - |

**Resumo:**
- Total: 25
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
