# Casos de Teste Backend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**CN Relacionado:** CN-RF070-Backend
**MT Relacionado:** MT-RF070-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Vinculacao Serie | 8 | TC-BE-01 a TC-BE-08 |
| Validacao Unicidade | 6 | TC-BE-09 a TC-BE-14 |
| Listagem e Filtros | 4 | TC-BE-15 a TC-BE-18 |
| Integracao RF005 | 6 | TC-BE-19 a TC-BE-24 |
| Transferencia Series | 3 | TC-BE-25 a TC-BE-27 |
| **TOTAL** | **27** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 27 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Vinculacao a Serie (UC01)

### TC-BE-01 - Criar livro vinculado a serie padrao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-SERIE-SEDE, MT-USER-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Serie SEDE ativa e marcada como padrao
- Usuario autenticado

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-ADMIN | Token valido |
| 2 | Buscar serie padrao | GET /api/series?default=true | Serie SEDE retornada |
| 3 | Criar livro | POST /api/livros | HTTP 201 Created |
| 4 | Verificar serie_id | Response body | serie_id = uuid da SEDE |
| 5 | Verificar storage_path | Response body | Path inclui codigo da serie |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "550e8400-e29b-41d4-a716-446655440200"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-livro-novo",
  "numero": 1,
  "tenant_id": "uuid-tenant-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "550e8400-e29b-41d4-a716-446655440200",
  "serie": {
    "id": "550e8400-e29b-41d4-a716-446655440200",
    "codigo": "SEDE",
    "nome": "Serie Sede Principal"
  },
  "tipo_livro_id": "uuid-tipo-livro-a",
  "storage_path": "/uuid-tenant-a/CIVIL/SEDE/LIVRO_A/001/",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] serie_id preenchido corretamente
- [ ] storage_path inclui codigo da serie
- [ ] Relacao com serie populada
- [ ] tenant_id injetado automaticamente

---

### TC-BE-02 - Listar series disponiveis para competencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-SERIES-CIVIL |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 3 series ativas na competencia CIVIL (SEDE, DISTRITO-01, DISTRITO-02)
- 1 serie inativa (DISTRITO-03)

#### Request

```http
GET /api/series?competencia_id=uuid-civil&status=ATIVO
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-sede",
      "codigo": "SEDE",
      "nome": "Serie Sede Principal",
      "is_padrao": true,
      "status": "ATIVO"
    },
    {
      "id": "uuid-distrito-01",
      "codigo": "DISTRITO-01",
      "nome": "Serie Distrito 01",
      "is_padrao": false,
      "status": "ATIVO"
    },
    {
      "id": "uuid-distrito-02",
      "codigo": "DISTRITO-02",
      "nome": "Serie Distrito 02",
      "is_padrao": false,
      "status": "ATIVO"
    }
  ],
  "totalCount": 3
}
```

#### Criterios de Aprovacao
- [ ] Apenas 3 series retornadas (ativas)
- [ ] Serie DISTRITO-03 (inativa) nao aparece
- [ ] Serie SEDE marcada com is_padrao=true
- [ ] Outras series com is_padrao=false

---

### TC-BE-03 - Sugerir proximo numero na serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-SERIE-SEDE, MT-LIVROS-SEDE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Serie SEDE possui livros: 1, 2, 3
- Usuario autenticado

#### Request

```http
GET /api/series/uuid-sede/proximo-numero?tipo_livro_id=uuid-livro-a
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "proximo_numero": 4,
  "serie_id": "uuid-sede",
  "tipo_livro_id": "uuid-livro-a",
  "ultimo_numero_usado": 3
}
```

#### Criterios de Aprovacao
- [ ] proximo_numero = 4
- [ ] Considera apenas livros do mesmo tipo
- [ ] Respeita isolamento de tenant

---

### TC-BE-04 - Criar livro sem serie_id (obrigatorio)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-USER-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Campo serie_id obrigatorio",
  "code": "SERIE_REQUIRED"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem clara sobre obrigatoriedade
- [ ] Livro nao criado

---

### TC-BE-05 - Criar livro com serie inexistente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-USER-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "uuid-fake-serie-123"
}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found",
  "message": "Serie nao encontrada",
  "code": "SERIE_NOT_FOUND"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Mensagem "Serie nao encontrada"
- [ ] Livro nao criado

---

## Testes de Validacao de Unicidade (UC02)

### TC-BE-09 - Permitir mesmo numero em series diferentes

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-SERIE-SEDE, MT-SERIE-DISTRITO01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Serie SEDE ja possui Livro A numero 1
- Serie DISTRITO-01 vazia

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar livro na SEDE | numero=1, serie=SEDE | HTTP 201 Created |
| 2 | Criar livro na DISTRITO-01 | numero=1, serie=DISTRITO-01 | HTTP 201 Created |
| 3 | Verificar ambos existem | GET /api/livros | 2 livros com numero 1 |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "uuid-distrito-01"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Livro criado com sucesso
- [ ] Dois livros com numero 1 em series diferentes
- [ ] Constraint UNIQUE respeitada

---

### TC-BE-10 - Bloquear numero duplicado na mesma serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-SERIE-SEDE, MT-LIVROS-SEDE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Serie SEDE ja possui Livro A numero 1

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "uuid-sede"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Numero ja utilizado nesta serie",
  "code": "NUMERO_DUPLICADO",
  "details": {
    "serie": "SEDE",
    "numero": 1,
    "tipo": "LIVRO_A"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict retornado
- [ ] Mensagem clara sobre duplicacao
- [ ] Detalhes da serie/numero conflitante
- [ ] Livro nao criado

---

## Testes de Listagem e Filtros (UC03)

### TC-BE-15 - Listar livros filtrando por serie

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LIVROS-MULTI-SERIES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 5 livros na serie SEDE
- 3 livros na serie DISTRITO-01
- Usuario autenticado

#### Request

```http
GET /api/livros?serie_id=uuid-sede
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    { "id": "uuid-1", "numero": 1, "serie_id": "uuid-sede" },
    { "id": "uuid-2", "numero": 2, "serie_id": "uuid-sede" },
    { "id": "uuid-3", "numero": 3, "serie_id": "uuid-sede" },
    { "id": "uuid-4", "numero": 4, "serie_id": "uuid-sede" },
    { "id": "uuid-5", "numero": 5, "serie_id": "uuid-sede" }
  ],
  "totalCount": 5
}
```

#### Criterios de Aprovacao
- [ ] Apenas 5 livros retornados
- [ ] Todos pertencem a serie SEDE
- [ ] Nenhum livro de DISTRITO-01 aparece

---

## Testes de Integracao RF005 (Series)

### TC-BE-19 - Criar serie e vincular livro imediatamente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-ADMIN |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar serie DISTRITO-03 | POST /api/series | HTTP 201 Created |
| 2 | Capturar serie_id | Response body | UUID da nova serie |
| 3 | Criar livro na serie | POST /api/livros | HTTP 201 Created |
| 4 | Verificar vinculo | GET /api/livros/{id} | serie_id correto |

#### Request 1 - Criar Serie

```http
POST /api/series
Authorization: Bearer {token}
Content-Type: application/json

{
  "codigo": "DISTRITO-03",
  "nome": "Serie Distrito 03",
  "competencia_id": "uuid-competencia-civil",
  "is_padrao": false
}
```

#### Request 2 - Criar Livro

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo_livro_id": "uuid-tipo-livro-a",
  "competencia_id": "uuid-competencia-civil",
  "serie_id": "{serie_id_capturado}"
}
```

#### Criterios de Aprovacao
- [ ] Serie criada com sucesso
- [ ] Livro vinculado a serie nova
- [ ] Relacionamento FK funcional

---

### TC-BE-20 - Desativar serie bloqueia novos livros

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-SERIE-TESTE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar serie TESTE | POST /api/series | HTTP 201 Created |
| 2 | Desativar serie | PUT /api/series/{id} | status=INATIVO |
| 3 | Tentar criar livro | POST /api/livros | HTTP 400 Bad Request |

#### Criterios de Aprovacao
- [ ] Serie desativada com sucesso
- [ ] Criacao de livro bloqueada
- [ ] Mensagem "Serie inativa"

---

### TC-BE-21 - Excluir serie com livros vinculados (bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-30 |
| **Massa** | MT-SERIE-SEDE, MT-LIVROS-SEDE |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Serie SEDE com 5 livros vinculados

#### Request

```http
DELETE /api/series/uuid-sede
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict
Content-Type: application/json

{
  "error": "conflict",
  "message": "Serie possui livros vinculados",
  "code": "SERIE_HAS_LIVROS",
  "details": {
    "quantidade_livros": 5
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 Conflict retornado
- [ ] Serie nao excluida
- [ ] Mensagem indica quantidade de livros

---

## Testes de Transferencia de Series (UC04)

### TC-BE-25 - Transferir livro entre series

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-SERIE-SEDE, MT-SERIE-DISTRITO01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro na serie SEDE
- Serie DISTRITO-01 disponivel

#### Request

```http
POST /api/livros/uuid-livro/transferir
Authorization: Bearer {token}
Content-Type: application/json

{
  "nova_serie_id": "uuid-distrito-01",
  "manter_numero": true,
  "justificativa": "Transferencia por reorganizacao administrativa"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-livro",
  "serie_id": "uuid-distrito-01",
  "serie_anterior_id": "uuid-sede",
  "storage_path": "/uuid-tenant/CIVIL/DISTRITO-01/LIVRO_A/001/",
  "transferido_em": "2025-12-01T11:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 OK retornado
- [ ] serie_id atualizado
- [ ] Historico de transferencia registrado
- [ ] storage_path recalculado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-SERIE-SEDE | RN-070.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-SERIES-CIVIL | RN-070.1 | UC01 |
| TC-BE-03 | CN-BE-03 | MT-LIVROS-SEDE | - | UC01 |
| TC-BE-04 | CN-BE-11 | MT-USER-ADMIN | RN-070.1 | UC01 |
| TC-BE-05 | CN-BE-12 | MT-USER-ADMIN | RN-070.1 | UC01 |
| TC-BE-09 | CN-BE-06 | MT-SERIES | RN-070.2 | UC02 |
| TC-BE-10 | CN-BE-14 | MT-LIVROS-SEDE | RN-070.2 | UC02 |
| TC-BE-15 | CN-BE-09 | MT-LIVROS-MULTI | RN-070.3 | UC03 |
| TC-BE-19 | CN-BE-28 | MT-USER-ADMIN | RF005 | UC01 |
| TC-BE-20 | CN-BE-29 | MT-SERIE-TESTE | RF005 | UC01 |
| TC-BE-21 | CN-BE-30 | MT-SERIE-SEDE | RF005 | UC01 |
| TC-BE-25 | CN-BE-32 | MT-SERIES | RN-005.4 | UC04 |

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
| TC-BE-15 | - | - | - |
| TC-BE-19 | - | - | - |
| TC-BE-20 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-25 | - | - | - |

**Resumo:**
- Total: 27
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
