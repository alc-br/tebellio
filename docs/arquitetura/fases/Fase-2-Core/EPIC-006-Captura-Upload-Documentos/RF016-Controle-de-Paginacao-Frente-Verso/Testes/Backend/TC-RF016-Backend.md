# Casos de Teste Backend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**CN Relacionado:** CN-RF016-Backend
**MT Relacionado:** MT-RF016-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Modo de Paginacao | 5 | TC-BE-01 a TC-BE-05 |
| Insercao de Paginas | 10 | TC-BE-06 a TC-BE-15 |
| Validacao de Sequencia | 6 | TC-BE-16 a TC-BE-21 |
| Verso em Branco | 4 | TC-BE-22 a TC-BE-25 |
| Visualizacao e Listagem | 5 | TC-BE-26 a TC-BE-30 |
| Seguranca Multi-tenant | 5 | TC-BE-31 a TC-BE-35 |
| **TOTAL** | **35** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 35 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Modo de Paginacao (UC01)

### TC-BE-01 - Criar livro com modo SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-01, MT-TIPO-LIVRO-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 autenticado
- Tenant ativo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/livros | Body com modo_paginacao="SIMPLEX" | HTTP 201 Created |
| 3 | Verificar response | - | modo_paginacao = "SIMPLEX" |
| 4 | Consultar banco | livro_id | Campo modo_paginacao salvo |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 1,
  "tipo": "NOTAS",
  "competencia": "ESCRITURAS",
  "modo_paginacao": "SIMPLEX"
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-livro-1",
  "tenant_id": "uuid-tenant-a",
  "numero": 1,
  "tipo": "NOTAS",
  "modo_paginacao": "SIMPLEX",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] modo_paginacao = "SIMPLEX" no response
- [ ] Campo salvo no banco corretamente
- [ ] tenant_id injetado automaticamente

---

### TC-BE-02 - Criar livro com modo DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 2,
  "tipo": "NOTAS",
  "modo_paginacao": "DUPLEX"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] modo_paginacao = "DUPLEX"
- [ ] Livro criado no tenant correto

---

### TC-BE-03 - Herdar modo padrao do tipo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-USER-01, MT-TIPO-LIVRO-DUPLEX |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Tipo "ESCRITURAS" configurado com modo_paginacao_padrao = "DUPLEX"

#### Request

```http
POST /api/livros
Authorization: Bearer {token}
Content-Type: application/json

{
  "numero": 3,
  "tipo": "ESCRITURAS"
  // modo_paginacao omitido
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] modo_paginacao = "DUPLEX" (herdado)
- [ ] Campo preenchido automaticamente

---

### TC-BE-04 - Rejeitar modo de paginacao invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-20 |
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
  "numero": 99,
  "tipo": "NOTAS",
  "modo_paginacao": "INVALIDO"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Modo de paginacao invalido. Use SIMPLEX ou DUPLEX."
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem de erro clara
- [ ] Livro NAO criado

---

### TC-BE-05 - Bloquear alteracao de modo apos primeira pagina

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-LIVRO-01 (com 1 pagina) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro MT-LIVRO-01 tem 1 pagina cadastrada

#### Request

```http
PATCH /api/livros/{livro-id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "modo_paginacao": "DUPLEX"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Modo de paginacao nao pode ser alterado apos primeira pagina"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] modo_paginacao NAO alterado
- [ ] Validacao aplicada corretamente

---

## Testes de Insercao de Paginas (UC02)

### TC-BE-06 - Inserir pagina FRENTE em livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-LIVRO-DUPLEX-01, MT-FILE-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro DUPLEX criado
- Folha 1 vazia

#### Request

```http
POST /api/livros/{livro-id}/paginas
Authorization: Bearer {token}
Content-Type: multipart/form-data

folha=1
face=FRENTE
arquivo={imagem.jpg}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-pagina-1",
  "livro_id": "uuid-livro",
  "numero_pagina": 1,
  "folha": 1,
  "face": "FRENTE",
  "arquivo_url": "/uploads/tenant-a/livro-1/pagina-1.jpg",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] numero_pagina = 1 (calculado: (1-1)*2+1)
- [ ] face = "FRENTE"
- [ ] Arquivo salvo corretamente

---

### TC-BE-07 - Inserir pagina VERSO em livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-LIVRO-DUPLEX-01 (com frente), MT-FILE-02 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 1 ja tem FRENTE

#### Request

```http
POST /api/livros/{livro-id}/paginas
Authorization: Bearer {token}
Content-Type: multipart/form-data

folha=1
face=VERSO
arquivo={imagem-verso.jpg}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] numero_pagina = 2 (calculado: 1*2)
- [ ] face = "VERSO"
- [ ] Folha agora completa

---

### TC-BE-08 - Calcular numero da pagina automaticamente (folha 15)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=15
face=FRENTE
arquivo={imagem.jpg}
```

#### Criterios de Aprovacao
- [ ] numero_pagina = 29 (calculo: (15-1)*2+1)
- [ ] Calculo aplicado corretamente
- [ ] Validacao numerica

---

### TC-BE-09 - Inserir pagina em livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=1
arquivo={imagem.jpg}
// face omitido (nao aplicavel em SIMPLEX)
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] numero_pagina = 1 (sequencial)
- [ ] face = null
- [ ] 1 folha = 1 pagina

---

### TC-BE-10 - Rejeitar VERSO sem FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-LIVRO-DUPLEX-01 (folha vazia) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=1
face=VERSO
arquivo={imagem.jpg}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Insira a frente primeiro"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Pagina NAO criada
- [ ] Mensagem de erro clara

---

### TC-BE-11 - Rejeitar FRENTE duplicada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-LIVRO-DUPLEX-01 (folha com frente) |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Frente ja cadastrada para esta folha"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Pagina NAO criada

---

### TC-BE-12 - Rejeitar insercao em folha completa

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-LIVRO-DUPLEX-01 (folha completa) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem: "Folha completa"

---

### TC-BE-13 - Upload de arquivo tipo invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-40 |
| **Massa** | MT-FILE-INVALID (arquivo .exe) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=1
face=FRENTE
arquivo={malware.exe}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Apenas imagens sao permitidas (PNG, JPG, PDF)"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Upload bloqueado
- [ ] Validacao de tipo de arquivo

---

### TC-BE-14 - Upload de arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-FILE-LARGE (15MB) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] HTTP 413 Payload Too Large
- [ ] Mensagem: "Arquivo excede limite de 10MB"

---

### TC-BE-15 - Deteccao automatica de pagina em branco

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-FILE-BLANK (imagem branca) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas?detectar_branco=true

folha=1
face=FRENTE
arquivo={imagem-branca.jpg}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Campo pagina_em_branco = true
- [ ] Aviso no response

---

## Testes de Verso em Branco (UC04)

### TC-BE-22 - Marcar verso como EM_BRANCO

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LIVRO-DUPLEX-01 (folha com frente) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/livros/{livro-id}/paginas/folha/1/verso-branco
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-pagina-verso",
  "livro_id": "uuid-livro",
  "numero_pagina": 2,
  "folha": 1,
  "face": "VERSO",
  "estado": "EM_BRANCO",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] estado = "EM_BRANCO"
- [ ] Folha agora completa

---

### TC-BE-23 - Reverter verso em branco

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-LIVRO-DUPLEX-01 (verso em branco) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=1
face=VERSO
arquivo={imagem.jpg}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Estado atualizado para PREENCHIDO
- [ ] Arquivo inserido

---

### TC-BE-24 - Rejeitar marcar verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-LIVRO-DUPLEX-01 (folha vazia) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Insira a frente primeiro"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Verso em branco NAO marcado

---

## Testes de Visualizacao (UC05)

### TC-BE-26 - Listar paginas de livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-LIVRO-SIMPLEX-01 (10 paginas) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{livro-id}/paginas
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] 10 paginas retornadas
- [ ] face = null em todas
- [ ] Ordenacao por numero_pagina ASC

---

### TC-BE-27 - Listar paginas DUPLEX agrupadas por folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-LIVRO-DUPLEX-01 (5 folhas) |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{livro-id}/paginas?agrupar_por_folha=true
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] 5 grupos (folhas) retornados
- [ ] Cada grupo tem frente e verso

---

### TC-BE-28 - Buscar pagina especifica por numero

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{livro-id}/paginas/29
Authorization: Bearer {token}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Pagina 29 retornada
- [ ] Metadados completos

---

### TC-BE-29 - Reordenar paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-LIVRO-SIMPLEX-01 (5 paginas) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/livros/{livro-id}/paginas/reordenar
Authorization: Bearer {token}
Content-Type: application/json

{
  "nova_ordem": ["uuid-3", "uuid-1", "uuid-2", "uuid-5", "uuid-4"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Numeros de pagina atualizados
- [ ] Sequencia validada

---

### TC-BE-30 - Paginacao de listagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-LIVRO-SIMPLEX-LARGE (100 paginas) |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{livro-id}/paginas?page=2&pageSize=20
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] 20 paginas retornadas
- [ ] totalCount = 100
- [ ] Tempo < 500ms

---

## Testes de Seguranca Multi-tenant

### TC-BE-31 - Bloquear acesso a paginas de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-USER-01 (Tenant A), MT-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/{livro-id-tenant-b}/paginas
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Nenhum dado retornado
- [ ] Log de seguranca registrado

---

### TC-BE-32 - Bloquear criar pagina em livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-37 |
| **Massa** | MT-USER-01, MT-LIVRO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado
- [ ] Pagina NAO criada
- [ ] Log cross-tenant registrado

---

### TC-BE-33 - Validar tenant_id em todas as queries

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-33 |
| **Cenario** | CN-BE-38 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Todas queries incluem WHERE tenant_id = X
- [ ] Nenhuma query sem filtro

---

### TC-BE-34 - SQL Injection em parametro folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-34 |
| **Cenario** | CN-BE-39 |
| **Massa** | MT-SQLI-FOLHA |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/{livro-id}/paginas

folha=1' OR '1'='1
face=FRENTE
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Query parametrizada previne injection

---

### TC-BE-35 - Prevencao de Path Traversal

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-35 |
| **Cenario** | CN-BE-41 |
| **Massa** | MT-FILE-MALICIOUS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Nome do arquivo sanitizado
- [ ] Path traversal bloqueado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-USER-01 | RN-016.1 | UC01 |
| TC-BE-06 | CN-BE-04 | MT-LIVRO-DUPLEX-01 | RN-016.2 | UC02 |
| TC-BE-10 | CN-BE-16 | MT-LIVRO-DUPLEX-01 | RN-016.4 | UC03 |
| TC-BE-22 | CN-BE-09 | MT-LIVRO-DUPLEX-01 | RN-016.5 | UC04 |
| TC-BE-26 | CN-BE-11 | MT-LIVRO-SIMPLEX-01 | RN-016.6 | UC05 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
