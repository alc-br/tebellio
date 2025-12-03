# Casos de Teste Backend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**CN Relacionado:** CN-RF002-Backend
**MT Relacionado:** MT-RF002-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listar Competencias | 5 | TC-BE-01 a TC-BE-05 |
| Criar Competencias | 10 | TC-BE-06 a TC-BE-15 |
| Editar Competencias | 6 | TC-BE-16 a TC-BE-21 |
| Ativar/Desativar | 4 | TC-BE-22 a TC-BE-25 |
| Configurar | 5 | TC-BE-26 a TC-BE-30 |
| Seguranca | 8 | TC-BE-31 a TC-BE-38 |
| **TOTAL** | **38** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 38 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Listagem (UC01)

### TC-BE-01 - Listar competencias do tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-COMPETENCIA-01, MT-COMPETENCIA-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 autenticado (Tenant A)
- Competencias MT-COMPETENCIA-01 e MT-COMPETENCIA-02 criadas (Tenant A)
- Competencia MT-COMPETENCIA-06 criada (Tenant B)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token do Tenant A |
| 2 | GET /api/competencias | Authorization: Bearer {token} | HTTP 200 OK |
| 3 | Verificar quantidade | - | Exatamente 2 competencias |
| 4 | Verificar tenant_id | - | Todos com tenant_id do Tenant A |
| 5 | Verificar ausencia | - | Nenhuma do Tenant B |

#### Request

```http
GET /api/competencias
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-comp-1",
      "tenant_id": "uuid-tenant-a",
      "tipo": "NOTAS",
      "nome": "Tabelionato de Notas",
      "status": "ATIVO",
      "livros_count": 5,
      "ultimo_ato": "2025-11-30T10:00:00Z",
      "configurada": true
    },
    {
      "id": "uuid-comp-2",
      "tenant_id": "uuid-tenant-a",
      "tipo": "CIVIL",
      "nome": "Registro Civil",
      "status": "ATIVO",
      "livros_count": 3,
      "ultimo_ato": null,
      "configurada": false
    }
  ],
  "totalCount": 2
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas 2 competencias retornadas
- [ ] Todos com tenant_id do usuario
- [ ] Nenhuma competencia do Tenant B
- [ ] Tempo de resposta < 500ms

---

### TC-BE-02 - Filtrar por status ativo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-COMPETENCIA-01 (ATIVO), MT-COMPETENCIA-03 (INATIVO) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/competencias?status=ATIVO
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {
      "id": "uuid-comp-1",
      "tipo": "NOTAS",
      "status": "ATIVO"
    }
  ],
  "totalCount": 1
}
```

#### Criterios de Aprovacao
- [ ] Apenas competencias com status=ATIVO
- [ ] Competencias inativas excluidas

---

### TC-BE-03 - Verificar indicadores calculados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Campo "livros_count" correto
- [ ] Campo "ultimo_ato" com data ou null
- [ ] Campo "configurada" baseado em validacao

---

## Testes de Criacao (UC02)

### TC-BE-06 - Criar competencia tipo NOTAS

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Token valido do Tenant A
- Tipo NOTAS ainda nao existe no Tenant A

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "NOTAS",
  "nome_personalizado": "Tabelionato de Notas",
  "responsavel_id": "uuid-user-admin",
  "campos_especificos": {
    "numero_tabelionato": "1o",
    "comarca": "Sao Paulo",
    "circunscricao": "Capital"
  },
  "observacoes": "Competencia principal do cartorio"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-novo",
  "tenant_id": "uuid-tenant-a",
  "tipo": "NOTAS",
  "nome": "Tabelionato de Notas",
  "status": "ATIVO",
  "responsavel_id": "uuid-user-admin",
  "campos_especificos": {
    "numero_tabelionato": "1o",
    "comarca": "Sao Paulo",
    "circunscricao": "Capital"
  },
  "observacoes": "Competencia principal do cartorio",
  "configurada": false,
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] tenant_id = tenant do token
- [ ] Status inicial = ATIVO
- [ ] ID gerado automaticamente
- [ ] Campos especificos salvos

---

### TC-BE-07 - Criar competencia tipo CIVIL

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "CIVIL",
  "responsavel_id": "uuid-user-admin",
  "campos_especificos": {
    "numero_rcpn": "01",
    "circunscricao": "1a Circunscricao",
    "subdistrito": "Centro"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] Campos especificos de CIVIL salvos
- [ ] Validacoes especificas de CIVIL aplicadas

---

### TC-BE-08 - Criar competencia tipo IMOVEIS

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "IMOVEIS",
  "responsavel_id": "uuid-user-admin",
  "campos_especificos": {
    "numero_ri": "01",
    "circunscricao": "1a",
    "comarca": "Sao Paulo"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] Campos obrigatorios de IMOVEIS validados

---

### TC-BE-09 - Criar com injecao de tenant_id (ignorado)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "RTD",
  "tenant_id": "uuid-tenant-b",
  "responsavel_id": "uuid-user-admin"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "tenant_id": "uuid-tenant-a"
}
```

#### Criterios de Aprovacao
- [ ] tenant_id do TOKEN usado
- [ ] tenant_id do body ignorado
- [ ] OU HTTP 400 rejeitando campo

---

### TC-BE-10 - Erro: Competencia duplicada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-COMPETENCIA-01 (NOTAS ja existe) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "NOTAS",
  "responsavel_id": "uuid-user-admin"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "conflict",
  "message": "Esta competencia ja existe no cartorio"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict
- [ ] Mensagem clara
- [ ] Competencia NAO criada

---

### TC-BE-11 - Erro: Campo tipo obrigatorio ausente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-17 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "responsavel_id": "uuid-user-admin"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Erros de validacao",
  "details": [
    {
      "field": "tipo",
      "message": "Campo obrigatorio"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Lista de erros de validacao

---

### TC-BE-12 - Erro: Tipo invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-18 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "TIPO_INVALIDO",
  "responsavel_id": "uuid-user-admin"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Tipo de competencia invalido",
  "allowed_types": ["NOTAS", "CIVIL", "RTD", "PROTESTO", "IMOVEIS"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Lista de tipos validos

---

### TC-BE-13 - Erro: Campos especificos obrigatorios ausentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-19 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "CIVIL",
  "responsavel_id": "uuid-user-admin",
  "campos_especificos": {}
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campos obrigatorios ausentes para tipo CIVIL",
  "missing_fields": ["numero_rcpn", "circunscricao"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Lista de campos obrigatorios ausentes

---

### TC-BE-14 - Erro: Sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-USER-02 (role Operador) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-operador}
Content-Type: application/json

{
  "tipo": "NOTAS",
  "responsavel_id": "uuid-user-admin"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Sem permissao para gerenciar competencias"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 Forbidden
- [ ] Mensagem de permissao negada

---

## Testes de Edicao (UC03)

### TC-BE-16 - Editar nome personalizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "nome_personalizado": "Novo Nome do Tabelionato"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-comp-1",
  "nome": "Novo Nome do Tabelionato",
  "tipo": "NOTAS"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Nome atualizado
- [ ] Tipo permanece inalterado

---

### TC-BE-17 - Editar responsavel

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-COMPETENCIA-01, MT-USER-03 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "responsavel_id": "uuid-user-novo"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Responsavel atualizado
- [ ] Email de notificacao enviado

---

### TC-BE-18 - Erro: Tentar editar tipo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "CIVIL"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campo 'tipo' nao pode ser alterado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Tipo permanece inalterado

---

### TC-BE-19 - Erro: Editar competencia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-22 |
| **Massa** | MT-USER-01, MT-COMPETENCIA-06 (Tenant B) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-tenant-b}
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "nome_personalizado": "Tentativa de edicao"
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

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
  "recurso_tipo": "competencia",
  "recurso_id": "uuid-comp-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 Not Found
- [ ] Competencia NAO atualizada
- [ ] Log de seguranca CRITICO

---

## Testes de Ativar/Desativar (UC04)

### TC-BE-22 - Desativar competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-COMPETENCIA-01, MT-COMPETENCIA-02 (ambas ativas) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/competencias/{uuid-comp-1}/desativar
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-comp-1",
  "status": "INATIVO",
  "usuarios_afetados": 3,
  "livros_inacessiveis": 5
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Status = INATIVO
- [ ] Usuarios perdem acesso
- [ ] Novos atos bloqueados

---

### TC-BE-23 - Ativar competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-COMPETENCIA-03 (inativa, configurada) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/competencias/{uuid-comp-3}/ativar
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-comp-3",
  "status": "ATIVO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Status = ATIVO

---

### TC-BE-24 - Erro: Desativar ultima competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-23 |
| **Massa** | MT-COMPETENCIA-01 (unica ativa) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/competencias/{uuid-comp-1}/desativar
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Cartorio deve ter ao menos uma competencia ativa"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Status permanece ATIVO

---

### TC-BE-25 - Erro: Ativar sem configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-24 |
| **Massa** | MT-COMPETENCIA-04 (inativa, nao configurada) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/competencias/{uuid-comp-4}/ativar
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Complete a configuracao antes de ativar",
  "pending_fields": ["campos_especificos.numero_tabelionato"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Lista de campos pendentes

---

## Testes de Configuracao (UC05)

### TC-BE-26 - Configurar numeracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}/configuracao
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "numeracao": {
    "formato": "SEQUENCIAL",
    "proximo_numero": 1,
    "prefixo": "NOT",
    "sufixo": "",
    "zerar_anualmente": true
  }
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "configuracao": {
    "numeracao": {
      "formato": "SEQUENCIAL",
      "proximo_numero": 1,
      "prefixo": "NOT",
      "sufixo": "",
      "zerar_anualmente": true
    }
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Configuracao salva

---

### TC-BE-27 - Configurar integracao API

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}/configuracao
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "integracao": {
    "api_habilitada": true,
    "webhook_url": "https://webhook.site/abc123"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] API key gerada
- [ ] Webhook URL validada

---

### TC-BE-28 - Restaurar configuracao padrao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias/{uuid-comp-1}/restaurar-padrao
Authorization: Bearer {token-tenant-a}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK
- [ ] Configuracoes resetadas

---

### TC-BE-29 - Erro: Proximo numero invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-25 |
| **Massa** | MT-COMPETENCIA-01 (ultimo ato: 100) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/competencias/{uuid-comp-1}/configuracao
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "numeracao": {
    "proximo_numero": 50
  }
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Numero invalido, menor que ultimo utilizado (100)"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Mensagem com numero atual

---

## Testes de Seguranca

### TC-BE-31 - Bloquear acesso cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-33 |
| **Massa** | MT-USER-01, MT-COMPETENCIA-06 (Tenant B) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/competencias/{uuid-comp-tenant-b}
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 Not Found
- [ ] Nenhum dado retornado
- [ ] Log de seguranca CRITICO

---

### TC-BE-32 - SQL Injection protegido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "NOTAS' OR '1'='1",
  "responsavel_id": "uuid-user-admin"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 Bad Request
- [ ] Query parametrizada protege
- [ ] Nenhum dado vazado

---

### TC-BE-33 - XSS sanitizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-33 |
| **Cenario** | CN-BE-37 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/competencias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "NOTAS",
  "nome_personalizado": "<script>alert('xss')</script>",
  "responsavel_id": "uuid-user-admin"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created
- [ ] Script sanitizado no banco
- [ ] Ao retornar, nao executa

---

### TC-BE-34 - Validar log de auditoria

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-34 |
| **Cenario** | CN-BE-40 |
| **Massa** | MT-COMPETENCIA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Query de Verificacao

```sql
SELECT * FROM audit_logs
WHERE entity_type = 'competencia'
AND entity_id = 'uuid-comp-1'
ORDER BY created_at DESC
LIMIT 1;
```

#### Criterios de Aprovacao
- [ ] Log registrado
- [ ] Todos os campos preenchidos
- [ ] Timestamp correto

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-COMPETENCIA-01 | RN-002.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-COMPETENCIA-01 | RN-002.1 | UC01 |
| TC-BE-06 | CN-BE-04 | MT-USER-01 | RN-002.1, RN-002.2 | UC02 |
| TC-BE-07 | CN-BE-05 | MT-USER-01 | RN-002.1, RN-002.2 | UC02 |
| TC-BE-10 | CN-BE-16 | MT-COMPETENCIA-01 | RN-002.1 | UC02 |
| TC-BE-16 | CN-BE-08 | MT-COMPETENCIA-01 | RN-002.2 | UC03 |
| TC-BE-22 | CN-BE-11 | MT-COMPETENCIA-01 | RN-002.3 | UC04 |
| TC-BE-24 | CN-BE-23 | MT-COMPETENCIA-01 | RN-002.3 | UC04 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-06 | - | - | - |
| TC-BE-07 | - | - | - |
| TC-BE-10 | - | - | - |
| TC-BE-16 | - | - | - |
| TC-BE-22 | - | - | - |

**Resumo:**
- Total: 38
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
