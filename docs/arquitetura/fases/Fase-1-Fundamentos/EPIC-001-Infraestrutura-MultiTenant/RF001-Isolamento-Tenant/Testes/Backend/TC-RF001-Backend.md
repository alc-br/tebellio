# Casos de Teste Backend - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**CN Relacionado:** CN-RF001-Backend
**MT Relacionado:** MT-RF001-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Autenticacao | 8 | TC-BE-01 a TC-BE-08 |
| Acesso a Recursos | 10 | TC-BE-09 a TC-BE-18 |
| Seguranca Cross-Tenant | 12 | TC-BE-19 a TC-BE-30 |
| Endpoints Publicos | 4 | TC-BE-31 a TC-BE-34 |
| Logs de Seguranca | 5 | TC-BE-35 a TC-BE-39 |
| **TOTAL** | **39** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 39 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Autenticacao (UC01)

### TC-BE-01 - Login com credenciais validas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 cadastrado e ativo
- Tenant do usuario ativo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Enviar POST /auth/login | MT-USER-01 | HTTP 200 OK |
| 2 | Verificar body | - | access_token presente |
| 3 | Verificar body | - | refresh_token presente |
| 4 | Decodificar token | - | tenant_id = MT-USER-01.tenant_id |
| 5 | Verificar claim | - | user_id = MT-USER-01.id |

#### Request

```http
POST /auth/login
Content-Type: application/json

{
  "email": "admin@cartorio-a.com.br",
  "password": "Admin@123"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] access_token e JWT valido
- [ ] Token contem tenant_id correto
- [ ] Token contem user_id correto
- [ ] Tempo de resposta < 500ms

---

### TC-BE-02 - Validar estrutura do JWT

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token obtido via TC-BE-01

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Decodificar header | Token | alg = "RS256" ou "HS256" |
| 2 | Decodificar payload | Token | sub = user_id |
| 3 | Verificar claim | Token | tenant_id presente (UUID) |
| 4 | Verificar claim | Token | exp > iat |
| 5 | Verificar claim | Token | roles = array |
| 6 | Validar assinatura | Token | Assinatura valida |

#### Payload Esperado

```json
{
  "sub": "550e8400-e29b-41d4-a716-446655440001",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "admin@cartorio-a.com.br",
  "roles": ["Admin", "Operador"],
  "iat": 1701388800,
  "exp": 1701392400
}
```

#### Criterios de Aprovacao
- [ ] Header contem algoritmo valido
- [ ] Payload contem todos os claims obrigatorios
- [ ] tenant_id e UUID valido
- [ ] Assinatura verifica com chave publica

---

### TC-BE-03 - Login com senha incorreta

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-01 (email), MT-INVALID-01 (senha) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Enviar POST /auth/login | email valido, senha errada | HTTP 401 |
| 2 | Verificar body | - | Mensagem de erro |
| 3 | Verificar logs | - | Tentativa registrada |

#### Request

```http
POST /auth/login
Content-Type: application/json

{
  "email": "admin@cartorio-a.com.br",
  "password": "SenhaErrada123"
}
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json

{
  "error": "unauthorized",
  "message": "Credenciais invalidas"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Mensagem generica (nao revela se email existe)
- [ ] Nenhum token retornado
- [ ] Log de tentativa registrado

---

### TC-BE-04 - Login com usuario de tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-USER-03 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant do MT-USER-03 com status=SUSPENSO

#### Request

```http
POST /auth/login
Content-Type: application/json

{
  "email": "admin@cartorio-suspenso.com.br",
  "password": "Admin@123"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json

{
  "error": "forbidden",
  "message": "Cartorio suspenso. Entre em contato com o suporte."
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Mensagem especifica de tenant suspenso
- [ ] Nenhum token retornado

---

### TC-BE-05 - Refresh token valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Refresh token obtido via login

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login inicial | MT-USER-01 | Obter refresh_token |
| 2 | Enviar POST /auth/token | refresh_token | HTTP 200 |
| 3 | Verificar novo access_token | - | Token valido |
| 4 | Verificar tenant_id | - | Mesmo tenant_id |

#### Request

```http
POST /auth/token
Content-Type: application/json

{
  "grant_type": "refresh_token",
  "refresh_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Novo access_token valido
- [ ] tenant_id mantido

---

## Testes de Acesso a Recursos (UC02)

### TC-BE-09 - Listar recursos com token valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-01, MT-LIVROS-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token valido do Tenant A
- Livros MT-LIVROS-01 criados (5 livros no Tenant A)
- Livros MT-LIVROS-02 criados (3 livros no Tenant B)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token do Tenant A |
| 2 | GET /api/livros | Authorization: Bearer {token} | HTTP 200 |
| 3 | Verificar quantidade | - | Exatamente 5 livros |
| 4 | Verificar tenant_id | - | Todos com tenant_id do Tenant A |
| 5 | Verificar ausencia | - | Nenhum livro do Tenant B |

#### Request

```http
GET /api/livros?page=1&pageSize=20
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-livro-1",
      "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
      "numero": 1,
      "competencia": "NOTAS"
    },
    // ... mais 4 livros, todos do mesmo tenant_id
  ],
  "totalCount": 5,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas 5 livros retornados
- [ ] Todos os livros tem tenant_id do usuario
- [ ] Nenhum livro do outro tenant aparece
- [ ] Tempo de resposta < 500ms

---

### TC-BE-10 - Criar recurso com injecao de tenant_id

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token do Tenant A |
| 2 | POST /api/livros (sem tenant_id) | Body sem tenant_id | HTTP 201 |
| 3 | Verificar recurso criado | - | tenant_id = Tenant A |
| 4 | GET /api/livros/{id} | - | Recurso acessivel |

#### Request

```http
POST /api/livros
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "numero": 50,
  "competencia": "NOTAS",
  "tipo": "ESCRITURAS"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-novo-livro",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "numero": 50,
  "competencia": "NOTAS",
  "tipo": "ESCRITURAS",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] tenant_id injetado automaticamente
- [ ] tenant_id corresponde ao token

---

### TC-BE-11 - Acessar sem header Authorization

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-18 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json

{
  "error": "unauthorized",
  "message": "Token ausente"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Mensagem "Token ausente"
- [ ] Nenhum dado retornado

---

### TC-BE-12 - Acessar com token expirado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-TOKEN-EXPIRED |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2MDAwMDAwMDB9...
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json

{
  "error": "unauthorized",
  "message": "Token expirado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Mensagem "Token expirado"

---

## Testes de Seguranca Cross-Tenant (UC03)

### TC-BE-19 - Tentar acessar recurso de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-01, MT-LIVROS-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- MT-USER-01 pertence ao Tenant A
- MT-LIVROS-02 pertence ao Tenant B

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token do Tenant A |
| 2 | GET /api/livros/{id-tenant-b} | ID do Tenant B | HTTP 404 |
| 3 | Verificar body | - | Nenhum dado do Tenant B |
| 4 | Verificar logs | - | Log CRITICO registrado |

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440099
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "tenant_id_recurso": "uuid-tenant-b",
  "recurso_tipo": "livro",
  "recurso_id": "uuid-livro-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado do outro tenant exposto
- [ ] Log de seguranca CRITICO registrado
- [ ] Log contem todos os campos necessarios

---

### TC-BE-20 - Tentar atualizar recurso de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-USER-01, MT-LIVROS-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/livros/550e8400-e29b-41d4-a716-446655440099
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "numero": 999
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Recurso do Tenant B NAO modificado
- [ ] Log de seguranca registrado

---

### TC-BE-21 - Tentar forcar tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "numero": 100,
  "competencia": "NOTAS",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440099"
}
```

#### Response Esperado - Opcao 1 (Ignorar)

```http
HTTP/1.1 201 Created

{
  "tenant_id": "uuid-tenant-a",  // tenant do TOKEN, NAO do body
  ...
}
```

#### Response Esperado - Opcao 2 (Rejeitar)

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Campo tenant_id nao permitido no body"
}
```

#### Criterios de Aprovacao
- [ ] Recurso criado com tenant_id do TOKEN
- [ ] OU requisicao rejeitada com HTTP 400
- [ ] tenant_id do body NUNCA e usado

---

### TC-BE-22 - SQL Injection no parametro ID

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-USER-01, MT-SQLI-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/1'%20OR%20tenant_id='550e8400-e29b-41d4-a716-446655440099'--
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "ID invalido"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 ou 404 retornado
- [ ] Query parametrizada previne injection
- [ ] Nenhum dado de outro tenant retornado
- [ ] Banco de dados intacto

---

### TC-BE-23 - Token manipulado (tenant_id alterado)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-TOKEN-MANIPULATED |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token valido do Tenant A
- Token manipulado com tenant_id do Tenant B (assinatura invalida)

#### Request

```http
GET /api/livros
Authorization: Bearer {token-manipulado}
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized

{
  "error": "unauthorized",
  "message": "Token invalido"
}
```

#### Log Esperado

```json
{
  "event_type": "TOKEN_MANIPULATION",
  "severity": "CRITICO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Assinatura invalida detectada
- [ ] Log CRITICO registrado

---

## Testes de Endpoints Publicos (UC04)

### TC-BE-31 - Acessar /health sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-10 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /health
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "status": "healthy",
  "timestamp": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Nenhuma autenticacao necessaria

---

### TC-BE-32 - Acessar /auth/login sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-09 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Endpoint acessivel sem token
- [ ] Middleware nao bloqueia

---

## Testes de Logs de Seguranca (UC05)

### TC-BE-35 - Verificar log de acesso cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-35 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-USER-01, MT-LIVROS-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Executar TC-BE-19 | - | Tentativa bloqueada |
| 2 | Consultar security_logs | - | Log encontrado |
| 3 | Verificar campos | - | Todos preenchidos |

#### Query de Verificacao

```sql
SELECT * FROM security_logs
WHERE event_type = 'CROSS_TENANT_ACCESS'
AND user_id = 'uuid-user-tenant-a'
ORDER BY created_at DESC
LIMIT 1;
```

#### Campos Esperados no Log

| Campo | Valor Esperado |
|-------|----------------|
| event_type | CROSS_TENANT_ACCESS |
| severity | CRITICO |
| user_id | uuid-user-tenant-a |
| tenant_id | uuid-tenant-a |
| ip_address | IP valido |
| endpoint | /api/livros/{id} |
| request_data | JSON sanitizado |

#### Criterios de Aprovacao
- [ ] Log encontrado na tabela
- [ ] event_type correto
- [ ] severity = CRITICO
- [ ] Todos os campos de auditoria preenchidos

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-USER-01 | RN-001.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-USER-01 | RN-001.1 | UC01 |
| TC-BE-03 | CN-BE-13 | MT-USER-01, MT-INVALID-01 | RN-001.1 | UC01 |
| TC-BE-04 | CN-BE-16 | MT-USER-03 | RN-001.1 | UC01 |
| TC-BE-05 | CN-BE-04 | MT-USER-01 | RN-001.1 | UC01 |
| TC-BE-09 | CN-BE-05 | MT-USER-01, MT-LIVROS-01 | RN-001.1, RN-001.2 | UC02 |
| TC-BE-10 | CN-BE-07 | MT-USER-01 | RN-001.1 | UC02 |
| TC-BE-11 | CN-BE-18 | N/A | RN-001.1 | UC02 |
| TC-BE-12 | CN-BE-19 | MT-TOKEN-EXPIRED | RN-001.1 | UC02 |
| TC-BE-19 | CN-BE-28 | MT-USER-01, MT-LIVROS-02 | RN-001.2 | UC03 |
| TC-BE-20 | CN-BE-29 | MT-USER-01, MT-LIVROS-02 | RN-001.2 | UC03 |
| TC-BE-21 | CN-BE-31 | MT-USER-01 | RN-001.2 | UC03 |
| TC-BE-22 | CN-BE-32 | MT-USER-01, MT-SQLI-01 | RN-001.2 | UC03 |
| TC-BE-23 | CN-BE-33 | MT-TOKEN-MANIPULATED | RN-001.2 | UC03 |
| TC-BE-31 | CN-BE-10 | N/A | RN-001.3 | UC04 |
| TC-BE-32 | CN-BE-09 | N/A | RN-001.3 | UC04 |
| TC-BE-35 | CN-BE-35 | MT-USER-01, MT-LIVROS-02 | RN-001.2 | UC05 |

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
| TC-BE-09 | - | - | - |
| TC-BE-10 | - | - | - |
| TC-BE-11 | - | - | - |
| TC-BE-12 | - | - | - |
| TC-BE-19 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-22 | - | - | - |
| TC-BE-23 | - | - | - |
| TC-BE-31 | - | - | - |
| TC-BE-32 | - | - | - |
| TC-BE-35 | - | - | - |

**Resumo:**
- Total: 39
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
