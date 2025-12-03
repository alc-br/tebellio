# Casos de Teste Backend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**CN Relacionado:** CN-RF010-Backend
**MT Relacionado:** MT-RF010-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| CRUD Tipologias | 12 | TC-BE-01 a TC-BE-12 |
| Metadados Dinamicos | 6 | TC-BE-13 a TC-BE-18 |
| Associacao Competencias | 4 | TC-BE-19 a TC-BE-22 |
| Conversao de Tipos | 5 | TC-BE-23 a TC-BE-27 |
| Seguranca Cross-Tenant | 6 | TC-BE-28 a TC-BE-33 |
| **TOTAL** | **33** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 33 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de CRUD Tipologias

### TC-BE-01 - Criar tipologia de ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TIPO-ATO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario admin autenticado (MT-USER-ADMIN)
- Tenant ativo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Autenticar | MT-USER-ADMIN | Token obtido |
| 2 | POST /api/tipologias | MT-TIPO-ATO-01 | HTTP 201 Created |
| 3 | Verificar response | - | Tipologia criada com ID |
| 4 | Verificar tenant_id | - | tenant_id = tenant do token |
| 5 | Verificar categoria | - | categoria = "ATO_LIVRO" |

#### Request

```http
POST /api/tipologias
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "ATO_NASCIMENTO",
  "nome": "Ato de Nascimento",
  "categoria": "ATO_LIVRO",
  "descricao": "Registro de nascimento",
  "ativo": true
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-tipologia",
  "tenant_id": "uuid-tenant",
  "codigo": "ATO_NASCIMENTO",
  "nome": "Ato de Nascimento",
  "categoria": "ATO_LIVRO",
  "descricao": "Registro de nascimento",
  "ativo": true,
  "metadados": [],
  "competencias": [],
  "created_at": "2025-12-01T10:00:00Z",
  "updated_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Tipologia criada com tenant_id correto
- [ ] Categoria ATO_LIVRO validada
- [ ] ID gerado automaticamente
- [ ] Timestamps preenchidos

---

### TC-BE-02 - Listar tipologias filtradas por categoria

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-TIPOLOGIAS-MIX |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 3 tipologias ATO_LIVRO no tenant
- 2 tipologias DOCUMENTO_PASTA no tenant

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Autenticar | MT-USER-ADMIN | Token obtido |
| 2 | GET /api/tipologias?categoria=ATO_LIVRO | - | HTTP 200 OK |
| 3 | Contar resultados | - | Exatamente 3 tipologias |
| 4 | Verificar categorias | - | Todas = "ATO_LIVRO" |
| 5 | Verificar tenant | - | Todas do mesmo tenant |

#### Request

```http
GET /api/tipologias?categoria=ATO_LIVRO&page=1&pageSize=20
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-1",
      "codigo": "ATO_NASCIMENTO",
      "nome": "Ato de Nascimento",
      "categoria": "ATO_LIVRO",
      "ativo": true
    },
    {
      "id": "uuid-2",
      "codigo": "ATO_CASAMENTO",
      "nome": "Ato de Casamento",
      "categoria": "ATO_LIVRO",
      "ativo": true
    },
    {
      "id": "uuid-3",
      "codigo": "ATO_OBITO",
      "nome": "Ato de Obito",
      "categoria": "ATO_LIVRO",
      "ativo": true
    }
  ],
  "totalCount": 3,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas 3 tipologias ATO_LIVRO
- [ ] Nenhuma DOCUMENTO_PASTA na resposta
- [ ] Filtro aplicado corretamente
- [ ] Isolamento de tenant funciona

---

### TC-BE-03 - Criar tipologia com codigo duplicado (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-TIPO-ATO-01 (existente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipologia com codigo "ATO_NASCIMENTO" ja existe no tenant

#### Request

```http
POST /api/tipologias
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "ATO_NASCIMENTO",
  "nome": "Outro Ato de Nascimento",
  "categoria": "ATO_LIVRO"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Codigo de tipologia ja existe neste tenant",
  "code": "TIPOLOGIA_CODIGO_DUPLICADO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Mensagem de erro clara
- [ ] Constraint unique validada
- [ ] Recurso NAO criado

---

### TC-BE-04 - Atualizar nome de tipologia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-TIPO-ATO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/tipologias/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "nome": "Ato de Nascimento - Atualizado",
  "descricao": "Nova descricao"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-tipologia",
  "codigo": "ATO_NASCIMENTO",
  "nome": "Ato de Nascimento - Atualizado",
  "descricao": "Nova descricao",
  "updated_at": "2025-12-01T11:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Nome atualizado
- [ ] tenant_id permanece inalterado
- [ ] updated_at modificado

---

### TC-BE-05 - Desativar tipologia sem documentos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-TIPO-SEM-USO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipologia sem documentos vinculados

#### Request

```http
PATCH /api/tipologias/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "ativo": false
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-tipologia",
  "ativo": false,
  "updated_at": "2025-12-01T11:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Campo ativo = false
- [ ] Tipologia nao aparece em listagens ativas
- [ ] Recurso NAO excluido (soft delete)

---

### TC-BE-06 - Tentar excluir tipologia em uso (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-TIPO-EM-USO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipologia possui 5 documentos vinculados

#### Request

```http
DELETE /api/tipologias/{id}
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Nao e possivel excluir tipologia em uso",
  "code": "TIPOLOGIA_EM_USO",
  "details": {
    "documentos_vinculados": 5
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Contagem de documentos retornada
- [ ] Recurso NAO excluido

---

## Testes de Metadados Dinamicos

### TC-BE-13 - Adicionar metadado customizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-TIPO-ATO-01, MT-METADADO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipologias/{id}/metadados
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo": "numero_protocolo",
  "tipo": "texto",
  "obrigatorio": true,
  "descricao": "Numero do protocolo de entrada",
  "mascara": "####/####"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-metadado",
  "campo": "numero_protocolo",
  "tipo": "texto",
  "obrigatorio": true,
  "descricao": "Numero do protocolo de entrada",
  "mascara": "####/####",
  "ordem": 1
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Metadado adicionado
- [ ] Schema de validacao atualizado

---

### TC-BE-14 - Configurar campo select com opcoes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-TIPO-ATO-01, MT-METADADO-SELECT |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipologias/{id}/metadados
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo": "estado_civil",
  "tipo": "select",
  "obrigatorio": true,
  "opcoes": ["Solteiro", "Casado", "Divorciado", "Viuvo"]
}
```

#### Criterios de Aprovacao
- [ ] Campo select criado
- [ ] Opcoes armazenadas
- [ ] Validacao impede valores fora das opcoes

---

### TC-BE-15 - Adicionar metadado com tipo invalido (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-23 |
| **Massa** | MT-TIPO-ATO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipologias/{id}/metadados
Authorization: Bearer {token}
Content-Type: application/json

{
  "campo": "campo_teste",
  "tipo": "tipo_invalido",
  "obrigatorio": false
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Tipo deve ser: texto, numero, data, select, multi-select, boolean",
  "code": "TIPO_METADADO_INVALIDO"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Enum validation funciona

---

## Testes de Associacao com Competencias

### TC-BE-19 - Associar competencia a tipologia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-TIPO-ATO-01, MT-COMPETENCIA-NOTAS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipologias/{id}/competencias
Authorization: Bearer {token}
Content-Type: application/json

{
  "competencia_id": "uuid-competencia-notas"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "message": "Competencia associada com sucesso",
  "tipologia_id": "uuid-tipologia",
  "competencia_id": "uuid-competencia-notas"
}
```

#### Criterios de Aprovacao
- [ ] Associacao criada
- [ ] Relacao na tabela pivot
- [ ] Tipologia disponivel na competencia

---

### TC-BE-20 - Associar mesma competencia duas vezes (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-30 |
| **Massa** | MT-TIPO-ATO-01, MT-COMPETENCIA-NOTAS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Competencia ja associada

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Competencia ja associada a esta tipologia"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Constraint unique funciona

---

## Testes de Conversao de Tipos

### TC-BE-23 - Converter documento de pasta para ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-DOC-PASTA-01, MT-TIPO-ATO-01, MT-LIVRO-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Documento classificado como DOCUMENTO_PASTA
- Livro com paginas disponiveis

#### Request

```http
POST /api/documentos/{id}/converter-tipo
Authorization: Bearer {token}
Content-Type: application/json

{
  "nova_tipologia_id": "uuid-ato-nascimento",
  "livro_id": "uuid-livro",
  "pagina": 10,
  "justificativa": "Documento classificado incorretamente, deve ser ato de livro"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "message": "Tipo convertido com sucesso",
  "documento_id": "uuid-documento",
  "tipo_anterior": "DOC_COMPROVANTE",
  "tipo_novo": "ATO_NASCIMENTO",
  "livro_id": "uuid-livro",
  "pagina": 10
}
```

#### Criterios de Aprovacao
- [ ] Tipologia alterada
- [ ] Vinculacao a livro criada
- [ ] Log de auditoria registrado
- [ ] Justificativa armazenada

---

### TC-BE-24 - Converter ato assinado (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-ATO-ASSINADO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Ato de livro com assinatura digital

#### Response Esperado

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json

{
  "error": "forbidden",
  "message": "Nao e possivel converter ato assinado",
  "code": "ATO_ASSINADO_NAO_CONVERSIVEL"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Documento permanece inalterado

---

## Testes de Seguranca Cross-Tenant

### TC-BE-28 - Tentar acessar tipologia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-USER-TENANT-A, MT-TIPO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Tipologia pertence ao Tenant B

#### Request

```http
GET /api/tipologias/{id-tenant-b}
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
  "recurso_tipo": "tipologia"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca CRITICO registrado

---

### TC-BE-29 - Forcar tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-USER-TENANT-A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/tipologias
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "codigo": "ATO_TESTE",
  "nome": "Ato Teste",
  "categoria": "ATO_LIVRO",
  "tenant_id": "uuid-tenant-b"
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
- [ ] Tipologia criada com tenant_id do TOKEN
- [ ] OU requisicao rejeitada
- [ ] tenant_id do body NUNCA usado

---

### TC-BE-30 - Listagem isolada por tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-TIPOLOGIAS-MULTI-TENANT |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tenant A: 5 tipologias
- Tenant B: 3 tipologias

#### Request

```http
GET /api/tipologias
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [ /* 5 tipologias do Tenant A */ ],
  "totalCount": 5
}
```

#### Criterios de Aprovacao
- [ ] Apenas 5 tipologias retornadas
- [ ] Todas com tenant_id do Tenant A
- [ ] Nenhuma tipologia do Tenant B

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-TIPO-ATO-01 | RN-010.3 | UC03 |
| TC-BE-02 | CN-BE-02 | MT-TIPOLOGIAS-MIX | RN-010.1 | UC01 |
| TC-BE-03 | CN-BE-16 | MT-TIPO-ATO-01 | RN-010.3 | UC03 |
| TC-BE-04 | CN-BE-09 | MT-TIPO-ATO-01 | RN-010.3 | UC03 |
| TC-BE-05 | CN-BE-10 | MT-TIPO-SEM-USO | RN-010.3 | UC03 |
| TC-BE-06 | CN-BE-19 | MT-TIPO-EM-USO | RN-010.3 | UC03 |
| TC-BE-13 | CN-BE-14 | MT-METADADO-01 | RN-010.3 | UC03 |
| TC-BE-14 | CN-BE-15 | MT-METADADO-SELECT | RN-010.3 | UC03 |
| TC-BE-23 | CN-BE-12 | MT-DOC-PASTA-01 | RN-010.3 | UC04 |
| TC-BE-28 | CN-BE-34 | MT-TIPO-TENANT-B | RN-001.2 | UC03 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
