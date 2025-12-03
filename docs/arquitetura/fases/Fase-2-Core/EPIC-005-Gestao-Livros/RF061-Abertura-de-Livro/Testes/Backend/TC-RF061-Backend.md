# Casos de Teste Backend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**CN Relacionado:** CN-RF061-Backend
**MT Relacionado:** MT-RF061-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Criacao de Livros | 8 | TC-BE-01 a TC-BE-08 |
| Listagem e Visualizacao | 4 | TC-BE-09 a TC-BE-12 |
| Edicao de Livros | 4 | TC-BE-13 a TC-BE-16 |
| Validacoes e Seguranca | 8 | TC-BE-17 a TC-BE-24 |
| Integracao | 4 | TC-BE-25 a TC-BE-28 |
| **TOTAL** | **28** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 28 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Criacao de Livros (UC02)

### TC-BE-01 - Criar livro com numeracao automatica

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-TIPO-01, MT-SERIE-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado com role "Admin"
- Tipo de livro cadastrado (MT-TIPO-01)
- Serie cadastrada (MT-SERIE-01)
- Ultimo livro da serie = 025

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-ADMIN | Token JWT valido |
| 2 | POST /api/livros | Body sem numero | HTTP 201 Created |
| 3 | Verificar response | - | numero = 026 (auto) |
| 4 | Verificar status | - | status = ABERTO |
| 5 | Verificar tenant_id | - | tenant_id do token |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "paginacao": "SIMPLES",
  "limite_folhas": 500
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-novo-livro",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "numero": 26,
  "status": "ABERTO",
  "paginacao": "SIMPLES",
  "limite_folhas": 500,
  "folhas_utilizadas": 0,
  "data_abertura": "2025-12-01T10:00:00Z",
  "termo_abertura_status": "PENDENTE",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Numero = 026 (sequencial)
- [ ] status = ABERTO
- [ ] tenant_id correto
- [ ] Termo de Abertura iniciado

---

### TC-BE-02 - Criar primeiro livro de uma serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-TIPO-01, MT-SERIE-NOVA |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Serie sem livros cadastrados

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440099",
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "numero": 1,
  "status": "ABERTO",
  ...
}
```

#### Criterios de Aprovacao
- [ ] Numero = 1 (primeiro)
- [ ] HTTP 201 retornado

---

### TC-BE-03 - Criar livro com numeracao manual

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-TIPO-01, MT-SERIE-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Ultimo livro = 025

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "numero": 30,
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "numero": 30,
  "warnings": ["Numeracao manual fora de sequencia"],
  ...
}
```

#### Criterios de Aprovacao
- [ ] Numero = 30 (respeitado)
- [ ] Warning retornado

---

### TC-BE-04 - Criar livro com paginacao FRENTE_VERSO

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-TIPO-01, MT-SERIE-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "paginacao": "FRENTE_VERSO"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "paginacao": "FRENTE_VERSO",
  ...
}
```

#### Criterios de Aprovacao
- [ ] paginacao = FRENTE_VERSO
- [ ] Calculo de folhas configurado (1 folha = 2 paginas)

---

### TC-BE-05 - Criar livro sem tipo_id (erro)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-11 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "tipo_id obrigatorio",
  "field": "tipo_id"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem clara

---

### TC-BE-06 - Criar livro com numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-LIVRO-025 (existente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro 025 ja existe na serie

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "numero": 25,
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "duplicate_number",
  "message": "Numero ja utilizado nesta serie",
  "existing_livro_id": "uuid-livro-025"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Mensagem especifica de duplicacao

---

### TC-BE-07 - Abrir novo livro com anterior aberto (erro)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-LIVRO-025 (ABERTO) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro 025 da serie com status=ABERTO

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "numero": 26,
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "previous_book_open",
  "message": "Feche o livro anterior (025) antes de abrir novo",
  "open_livro_id": "uuid-livro-025",
  "open_livro_numero": 25
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Mensagem indica livro anterior

---

### TC-BE-08 - Criar livro sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-USER-OPERADOR (sem role Admin) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario com role "Operador" (sem permissao de abertura)

#### Request

```http
POST /api/livros
Authorization: Bearer {token-operador}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "550e8400-e29b-41d4-a716-446655440020",
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Sem permissao para abrir livros",
  "required_role": "Admin"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Mensagem de permissao

---

## Testes de Listagem e Visualizacao (UC01, UC03)

### TC-BE-09 - Listar livros com filtro por serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-LIVROS-SERIE-01 (5 livros) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 5 livros na serie 01
- 3 livros na serie 02

#### Request

```http
GET /api/livros?serie_id=550e8400-e29b-41d4-a716-446655440020
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    { "numero": 1, "serie_id": "...020", ... },
    { "numero": 2, "serie_id": "...020", ... },
    { "numero": 3, "serie_id": "...020", ... },
    { "numero": 4, "serie_id": "...020", ... },
    { "numero": 5, "serie_id": "...020", ... }
  ],
  "totalCount": 5,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] Apenas 5 livros retornados
- [ ] Todos da serie especificada
- [ ] Ordenados por numero ASC

---

### TC-BE-10 - Visualizar detalhes de livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-025 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440100
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "550e8400-e29b-41d4-a716-446655440100",
  "numero": 25,
  "tipo": { "id": "...", "nome": "Livro A" },
  "serie": { "id": "...", "nome": "SEDE" },
  "status": "ABERTO",
  "paginacao": "SIMPLES",
  "limite_folhas": 500,
  "folhas_utilizadas": 120,
  "total_atos": 45,
  "primeiro_ato_data": "2025-01-15",
  "ultimo_ato_data": "2025-11-30",
  "termo_abertura": {
    "status": "GERADO",
    "url": "/api/documentos/termo-123.pdf"
  }
}
```

#### Criterios de Aprovacao
- [ ] Todos os campos retornados
- [ ] Estatisticas corretas
- [ ] Links funcionais

---

## Testes de Edicao (UC04)

### TC-BE-13 - Editar observacoes de livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-025 (ABERTO) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/livros/550e8400-e29b-41d4-a716-446655440100
Authorization: Bearer {token}
Content-Type: application/json

{
  "observacoes": "Livro com observacoes atualizadas"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "550e8400-e29b-41d4-a716-446655440100",
  "observacoes": "Livro com observacoes atualizadas",
  "updated_at": "2025-12-01T10:05:00Z"
}
```

#### Criterios de Aprovacao
- [ ] observacoes atualizado
- [ ] updated_at atualizado
- [ ] Log de auditoria criado

---

### TC-BE-14 - Aumentar limite de folhas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LIVRO-025 (folhas_utilizadas=250) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com limite_folhas=300, folhas_utilizadas=250

#### Request

```http
PUT /api/livros/550e8400-e29b-41d4-a716-446655440100
Authorization: Bearer {token}
Content-Type: application/json

{
  "limite_folhas": 500
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "limite_folhas": 500,
  "folhas_utilizadas": 250
}
```

#### Criterios de Aprovacao
- [ ] limite_folhas = 500
- [ ] Validacao: novo limite > folhas_utilizadas

---

### TC-BE-15 - Tentar editar livro encerrado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-LIVRO-ENCERRADO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com status=ENCERRADO

#### Request

```http
PUT /api/livros/uuid-livro-encerrado
Authorization: Bearer {token}
Content-Type: application/json

{
  "observacoes": "Tentativa de edicao"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "book_closed",
  "message": "Livro encerrado nao pode ser editado"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Livro NAO modificado

---

### TC-BE-16 - Tentar alterar numero (imutavel)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-LIVRO-025 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/livros/550e8400-e29b-41d4-a716-446655440100
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 30
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "immutable_field",
  "message": "Numero do livro e imutavel",
  "field": "numero"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Numero NAO alterado

---

## Testes de Seguranca Cross-Tenant

### TC-BE-17 - Tentar criar livro em serie de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-TENANT-A, MT-SERIE-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Serie do Tenant B

#### Request

```http
POST /api/livros
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo_id": "550e8400-e29b-41d4-a716-446655440010",
  "serie_id": "uuid-serie-tenant-b",
  "paginacao": "SIMPLES"
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Serie nao encontrada"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_LIVRO",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id_token": "uuid-tenant-a",
  "tenant_id_recurso": "uuid-tenant-b",
  "recurso_tipo": "serie"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado do Tenant B exposto
- [ ] Log de seguranca criado

---

## Testes de Integracao

### TC-BE-25 - Integracao com RF060 (Tipo de Livro)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-TIPO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar tipo de livro | RF060 | Tipo cadastrado |
| 2 | Criar livro com tipo | tipo_id | Livro criado |
| 3 | Verificar vinculo | - | tipo_id correto |
| 4 | Verificar configuracoes | - | Limite padrao aplicado |

#### Criterios de Aprovacao
- [ ] Tipo vinculado corretamente
- [ ] Configuracoes do tipo aplicadas

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-TIPO-01, MT-SERIE-01 | RN-061.1, RN-061.2 | UC02 |
| TC-BE-02 | CN-BE-02 | MT-SERIE-NOVA | RN-061.2 | UC02 |
| TC-BE-03 | CN-BE-03 | MT-TIPO-01 | RN-061.2 | UC02 |
| TC-BE-04 | CN-BE-04 | MT-TIPO-01 | RN-061.3 | UC02, UC05 |
| TC-BE-05 | CN-BE-11 | N/A | RN-061.1 | UC02 |
| TC-BE-06 | CN-BE-13 | MT-LIVRO-025 | RN-061.2 | UC02 |
| TC-BE-07 | CN-BE-15 | MT-LIVRO-025 | RN-061.2 | UC02 |
| TC-BE-08 | CN-BE-18 | MT-USER-OPERADOR | - | UC02 |
| TC-BE-09 | CN-BE-06 | MT-LIVROS-SERIE-01 | RN-061.1 | UC01 |
| TC-BE-10 | CN-BE-07 | MT-LIVRO-025 | - | UC03 |
| TC-BE-13 | CN-BE-08 | MT-LIVRO-025 | RN-061.4 | UC04 |
| TC-BE-14 | CN-BE-09 | MT-LIVRO-025 | RN-061.4 | UC04 |
| TC-BE-15 | CN-BE-19 | MT-LIVRO-ENCERRADO | RN-061.4 | UC04 |
| TC-BE-16 | CN-BE-20 | MT-LIVRO-025 | RN-061.4 | UC04 |
| TC-BE-17 | CN-BE-28 | MT-SERIE-TENANT-B | - | UC02 |
| TC-BE-25 | CN-BE-36 | MT-TIPO-01 | - | UC02 |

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
| TC-BE-06 | - | - | - |
| TC-BE-07 | - | - | - |
| TC-BE-08 | - | - | - |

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
