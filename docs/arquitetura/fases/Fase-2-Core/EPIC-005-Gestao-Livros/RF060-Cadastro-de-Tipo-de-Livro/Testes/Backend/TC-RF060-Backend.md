# Casos de Teste Backend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**CN Relacionado:** CN-RF060-Backend
**MT Relacionado:** MT-RF060-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Listagem | 5 | TC-BE-01 a TC-BE-05 |
| Criacao | 8 | TC-BE-06 a TC-BE-13 |
| Edicao | 6 | TC-BE-14 a TC-BE-19 |
| Ativacao/Desativacao | 4 | TC-BE-20 a TC-BE-23 |
| Seguranca | 5 | TC-BE-24 a TC-BE-28 |
| **TOTAL** | **28** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 28 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Listagem (UC01)

### TC-BE-01 - Listar tipos de livro por competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-01, MT-TIPOS-NOTAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 autenticado
- Tipos de livro MT-TIPOS-NOTAS cadastrados

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | GET /api/tipos-livro | competencia=NOTAS | HTTP 200 OK |
| 3 | Verificar quantidade | - | Exatamente 4 tipos (NOTAS, PROC, TEST, ATA) |
| 4 | Verificar tenant_id | - | Todos do mesmo tenant |

#### Request

```http
GET /api/tipos-livro?competencia=NOTAS
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-tipo-1",
      "tenant_id": "uuid-tenant-a",
      "codigo": "NOTAS",
      "nome": "Livro de Notas",
      "descricao": "Escrituras publicas",
      "competencia": "NOTAS",
      "prefixo": "NOT-",
      "sufixo": null,
      "paginacao": "FRENTE_VERSO",
      "folhas_por_livro": 200,
      "permite_sublivros": false,
      "cor_identificacao": "#1976d2",
      "status": "ATIVO",
      "livros_count": 5,
      "created_at": "2024-01-01T00:00:00Z"
    },
    // ... mais 3 tipos
  ],
  "totalCount": 4,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas tipos da competencia NOTAS retornados
- [ ] Todos pertencem ao tenant do usuario
- [ ] Tempo de resposta < 500ms

---

### TC-BE-02 - Filtrar tipos por status ativo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-01, MT-TIPOS-CIVIL |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/tipos-livro?competencia=CIVIL&status=ATIVO
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas tipos ativos na resposta
- [ ] Tipos inativos nao aparecem

---

## Testes de Criacao (UC02)

### TC-BE-06 - Criar tipo de livro com dados completos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario com permissao de configuracao
- Codigo "NOTAS" nao existe na competencia "NOTAS"

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/tipos-livro | Body completo | HTTP 201 Created |
| 3 | Verificar tenant_id | - | tenant_id = tenant do token |
| 4 | Verificar status padrao | - | status = ATIVO |
| 5 | GET /api/tipos-livro/{id} | - | Tipo criado acessivel |

#### Request

```http
POST /api/tipos-livro
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "NOTAS",
  "nome": "Livro de Notas",
  "descricao": "Escrituras publicas",
  "competencia": "NOTAS",
  "prefixo": "NOT-",
  "sufixo": "-2025",
  "paginacao": "FRENTE_VERSO",
  "folhas_por_livro": 200,
  "permite_sublivros": false,
  "cor_identificacao": "#1976d2"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Location: /api/tipos-livro/{id}
Content-Type: application/json

{
  "id": "uuid-novo-tipo",
  "tenant_id": "uuid-tenant-a",
  "codigo": "NOTAS",
  "nome": "Livro de Notas",
  "descricao": "Escrituras publicas",
  "competencia": "NOTAS",
  "prefixo": "NOT-",
  "sufixo": "-2025",
  "paginacao": "FRENTE_VERSO",
  "folhas_por_livro": 200,
  "permite_sublivros": false,
  "cor_identificacao": "#1976d2",
  "status": "ATIVO",
  "created_at": "2025-12-01T10:00:00Z",
  "created_by": "uuid-user"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] tenant_id injetado automaticamente
- [ ] Status padrao = ATIVO
- [ ] Todos os campos salvos corretamente
- [ ] Header Location com URL do recurso

---

### TC-BE-07 - Criar tipo com dados minimos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipos-livro
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "A",
  "nome": "Livro A",
  "competencia": "CIVIL",
  "paginacao": "SIMPLES"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Campos opcionais com valores padrao (null)
- [ ] permite_sublivros = false

---

### TC-BE-08 - Rejeitar codigo duplicado na mesma competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-USER-01, MT-TIPO-NOTAS-EXIST |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipo com codigo "NOTAS" ja existe na competencia "NOTAS"

#### Request

```http
POST /api/tipos-livro
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "NOTAS",
  "nome": "Outro Livro de Notas",
  "competencia": "NOTAS",
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Codigo ja utilizado nesta competencia",
  "code": "TIPO_LIVRO_CODIGO_DUPLICADO",
  "details": {
    "codigo": "NOTAS",
    "competencia": "NOTAS"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict retornado
- [ ] Mensagem descritiva de erro
- [ ] Tipo nao criado no banco

---

### TC-BE-09 - Rejeitar criacao sem campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipos-livro
Authorization: Bearer {token}
Content-Type: application/json

{
  "nome": "Livro sem codigo"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "validation_error",
  "message": "Campos obrigatorios ausentes",
  "errors": [
    {
      "field": "codigo",
      "message": "Campo obrigatorio"
    },
    {
      "field": "competencia",
      "message": "Campo obrigatorio"
    },
    {
      "field": "paginacao",
      "message": "Campo obrigatorio"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Lista de campos obrigatorios faltantes
- [ ] Nenhum tipo criado

---

## Testes de Edicao (UC03)

### TC-BE-14 - Editar campos permitidos (sem livros)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-USER-01, MT-TIPO-SEM-LIVROS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipo existe, sem livros criados

#### Request

```http
PUT /api/tipos-livro/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "nome": "Livro de Notas Atualizado",
  "descricao": "Nova descricao completa",
  "cor_identificacao": "#dc004e"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-tipo",
  "tenant_id": "uuid-tenant-a",
  "codigo": "NOTAS",
  "nome": "Livro de Notas Atualizado",
  "descricao": "Nova descricao completa",
  "cor_identificacao": "#dc004e",
  "updated_at": "2025-12-01T10:30:00Z",
  "updated_by": "uuid-user"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Campos atualizados corretamente
- [ ] codigo inalterado (imutavel)
- [ ] tenant_id inalterado
- [ ] Auditoria registrada (updated_by, updated_at)

---

### TC-BE-15 - Bloquear edicao de campos criticos com livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-USER-01, MT-TIPO-COM-LIVROS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipo possui livros criados

#### Request

```http
PUT /api/tipos-livro/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "validation_error",
  "message": "Nao e possivel alterar paginacao com livros existentes",
  "code": "TIPO_LIVRO_COM_LIVROS_BLOQUEIO",
  "details": {
    "livros_count": 5,
    "campos_bloqueados": ["paginacao", "prefixo", "sufixo"]
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem descritiva
- [ ] Campo nao atualizado
- [ ] Lista de campos bloqueados informada

---

### TC-BE-16 - Bloquear edicao de codigo (imutavel)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-USER-01, MT-TIPO-NOTAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/tipos-livro/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "NOVO_CODIGO"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Campo codigo e imutavel",
  "code": "CAMPO_IMUTAVEL"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] codigo permanece inalterado

---

## Testes de Ativacao/Desativacao (UC04)

### TC-BE-20 - Desativar tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-USER-01, MT-TIPO-NOTAS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/tipos-livro/{id}/desativar
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-tipo",
  "status": "INATIVO",
  "updated_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] status = INATIVO
- [ ] Tipo nao aparece em listagens para novos livros
- [ ] Livros existentes continuam funcionando

---

### TC-BE-21 - Ativar tipo inativo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-USER-01, MT-TIPO-INATIVO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/tipos-livro/{id}/ativar
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] status = ATIVO
- [ ] Tipo volta a aparecer em listagens

---

## Testes de Seguranca

### TC-BE-24 - Isolamento multi-tenant na listagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-01, MT-TIPOS-TENANT-A, MT-TIPOS-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipos existem no Tenant A (7 tipos) e Tenant B (5 tipos)

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login Tenant A | MT-USER-01 | Token do Tenant A |
| 2 | GET /api/tipos-livro | - | HTTP 200 |
| 3 | Verificar quantidade | - | Exatamente 7 tipos |
| 4 | Verificar tenant_id | - | Todos do Tenant A |
| 5 | Verificar ausencia | - | Nenhum tipo do Tenant B |

#### Criterios de Aprovacao
- [ ] Apenas tipos do Tenant A retornados
- [ ] Nenhum tipo do Tenant B na resposta
- [ ] Filtro WHERE tenant_id aplicado na query

---

### TC-BE-25 - Bloquear acesso cross-tenant por ID

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-USER-01, MT-TIPO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Tipo pertence ao Tenant B

#### Request

```http
GET /api/tipos-livro/{id-tipo-tenant-b}
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Log de Seguranca Esperado

```json
{
  "event_type": "CROSS_TENANT_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "tenant_id_recurso": "uuid-tenant-b",
  "recurso_tipo": "tipo_livro",
  "recurso_id": "uuid-tipo-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca CRITICO registrado

---

### TC-BE-26 - Bloquear forcagem de tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-30 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipos-livro
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "codigo": "A",
  "nome": "Livro A",
  "competencia": "CIVIL",
  "paginacao": "SIMPLES",
  "tenant_id": "uuid-tenant-b"
}
```

#### Response Esperado (Opcao 1 - Ignorar)

```http
HTTP/1.1 201 Created

{
  "tenant_id": "uuid-tenant-a",
  ...
}
```

#### Response Esperado (Opcao 2 - Rejeitar)

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Campo tenant_id nao permitido no body"
}
```

#### Criterios de Aprovacao
- [ ] Tipo criado com tenant_id do TOKEN
- [ ] OU requisicao rejeitada com HTTP 400
- [ ] tenant_id do body NUNCA usado

---

### TC-BE-27 - Prevenir SQL Injection

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/tipos-livro?codigo=A' OR '1'='1
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 ou 200 com resultado vazio
- [ ] Query parametrizada previne injection
- [ ] Nenhum dado de outro tenant exposto

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-USER-01, MT-TIPOS-NOTAS | RN-060.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-USER-01, MT-TIPOS-CIVIL | RN-060.1 | UC01 |
| TC-BE-06 | CN-BE-04 | MT-USER-01 | RN-060.2, RN-060.3 | UC02 |
| TC-BE-07 | CN-BE-05 | MT-USER-01 | RN-060.2 | UC02 |
| TC-BE-08 | CN-BE-11 | MT-USER-01, MT-TIPO-NOTAS-EXIST | RN-060.2 | UC02 |
| TC-BE-09 | CN-BE-12 | MT-USER-01 | RN-060.2 | UC02 |
| TC-BE-14 | CN-BE-07 | MT-USER-01, MT-TIPO-SEM-LIVROS | RN-060.4 | UC03 |
| TC-BE-15 | CN-BE-16 | MT-USER-01, MT-TIPO-COM-LIVROS | RN-060.4 | UC03 |
| TC-BE-16 | CN-BE-15 | MT-USER-01, MT-TIPO-NOTAS | RN-060.4 | UC03 |
| TC-BE-20 | CN-BE-09 | MT-USER-01, MT-TIPO-NOTAS | - | UC04 |
| TC-BE-21 | CN-BE-10 | MT-USER-01, MT-TIPO-INATIVO | - | UC04 |
| TC-BE-24 | CN-BE-28 | MT-USER-01, MT-TIPOS-* | RN-060.1 | UC01 |
| TC-BE-25 | CN-BE-29 | MT-USER-01, MT-TIPO-TENANT-B | RN-060.1 | UC01 |
| TC-BE-26 | CN-BE-30 | MT-USER-01 | RN-060.1 | UC02 |
| TC-BE-27 | CN-BE-31 | MT-USER-01 | RN-060.1 | UC01 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-06 | - | - | - |
| TC-BE-07 | - | - | - |
| TC-BE-08 | - | - | - |
| TC-BE-09 | - | - | - |
| TC-BE-14 | - | - | - |
| TC-BE-15 | - | - | - |
| TC-BE-16 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-24 | - | - | - |
| TC-BE-25 | - | - | - |
| TC-BE-26 | - | - | - |
| TC-BE-27 | - | - | - |

**Resumo:**
- Total: 28
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
