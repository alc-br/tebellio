# Casos de Teste Backend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**CN Relacionado:** CN-RF072-Backend
**MT Relacionado:** MT-RF072-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Insercao Simplex | 5 | TC-BE-01 a TC-BE-05 |
| Insercao Duplex | 8 | TC-BE-06 a TC-BE-13 |
| Deteccao de Lacunas | 6 | TC-BE-14 a TC-BE-19 |
| Correcao de Sequencia | 4 | TC-BE-20 a TC-BE-23 |
| Seguranca | 3 | TC-BE-24 a TC-BE-26 |
| **TOTAL** | **26** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 26 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Insercao Simplex (UC01)

### TC-BE-01 - Inserir primeira pagina em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Livro MT-LIVRO-SIMPLEX-01 configurado como SIMPLEX
- Livro sem paginas

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | POST /api/paginas | MT-PAGINA-SIMPLEX-01 | HTTP 201 Created |
| 2 | Verificar response | - | numero_pagina = 1 |
| 3 | Verificar response | - | numero_folha = 1 |
| 4 | Verificar response | - | lado = "FRENTE" |
| 5 | Verificar DB | - | tenant_id correto |

#### Request

```http
POST /api/paginas
Authorization: Bearer {token}
Content-Type: multipart/form-data

livro_id: "550e8400-e29b-41d4-a716-446655440200"
imagem: [file]
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-pagina-1",
  "livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "numero_pagina": 1,
  "numero_folha": 1,
  "lado": "FRENTE",
  "sequencia_valida": true,
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Numero de pagina = 1
- [ ] Numero de folha = 1
- [ ] Lado = FRENTE
- [ ] tenant_id injetado corretamente

---

### TC-BE-02 - Inserir paginas sequenciais em simplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro simplex com paginas 1, 2, 3

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | POST /api/paginas | Nova imagem | HTTP 201 Created |
| 2 | Verificar response | - | numero_pagina = 4 |
| 3 | Verificar response | - | numero_folha = 4 |
| 4 | GET /api/paginas | livro_id | Total = 4 paginas |

#### Criterios de Aprovacao
- [ ] Pagina 4 criada automaticamente
- [ ] Calculo de folha correto (folha = pagina)
- [ ] Sequencia mantida

---

### TC-BE-03 - Rejeitar verso em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/paginas
Authorization: Bearer {token}
Content-Type: multipart/form-data

livro_id: "550e8400-e29b-41d4-a716-446655440200"
lado: "VERSO"
imagem: [file]
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "bad_request",
  "message": "Livro simplex nao aceita verso",
  "code": "PAG_001"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Mensagem clara sobre simplex
- [ ] Pagina NAO criada no DB

---

### TC-BE-04 - Rejeitar pagina duplicada

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Pagina 5 ja existe no livro

#### Request

```http
POST /api/paginas
Content-Type: application/json

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440200",
  "numero_pagina": 5
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "conflict",
  "message": "Numero de pagina ja existe",
  "sugestao": {
    "proxima_disponivel": 6
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Sugestao de proximo numero
- [ ] Pagina duplicada NAO criada

---

### TC-BE-05 - Consultar proxima pagina disponivel

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-LIVRO-SIMPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440200/proxima-pagina
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "numero_pagina": 4,
  "numero_folha": 4,
  "lado": "FRENTE"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Calculo correto do proximo numero
- [ ] Tempo de resposta < 200ms

---

## Testes de Insercao Duplex (UC02)

### TC-BE-06 - Inserir primeira frente em livro duplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/paginas
Content-Type: multipart/form-data

livro_id: "550e8400-e29b-41d4-a716-446655440201"
lado: "FRENTE"
imagem: [file]
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-pagina",
  "numero_pagina": 1,
  "numero_folha": 1,
  "lado": "FRENTE",
  "estado_folha": "PARCIAL"
}
```

#### Criterios de Aprovacao
- [ ] Pagina 1 (impar) criada
- [ ] Estado da folha = PARCIAL
- [ ] Aguardando verso

---

### TC-BE-07 - Inserir verso completando folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 1 com frente (pagina 1), sem verso

#### Request

```http
POST /api/paginas
Content-Type: multipart/form-data

livro_id: "550e8400-e29b-41d4-a716-446655440201"
numero_folha: 1
lado: "VERSO"
imagem: [file]
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-pagina",
  "numero_pagina": 2,
  "numero_folha": 1,
  "lado": "VERSO",
  "estado_folha": "COMPLETA"
}
```

#### Criterios de Aprovacao
- [ ] Pagina 2 (par) criada
- [ ] Estado da folha atualizado para COMPLETA
- [ ] Folha tem frente E verso

---

### TC-BE-08 - Marcar verso como em branco

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 3 com frente, sem verso

#### Request

```http
POST /api/paginas
Content-Type: application/json

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440201",
  "numero_folha": 3,
  "lado": "VERSO",
  "verso_em_branco": true
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-pagina",
  "numero_pagina": 6,
  "numero_folha": 3,
  "lado": "VERSO",
  "verso_em_branco": true,
  "estado_folha": "VERSO_EM_BRANCO"
}
```

#### Criterios de Aprovacao
- [ ] Verso criado sem imagem
- [ ] verso_em_branco = true
- [ ] Permite avancar para folha 4

---

### TC-BE-09 - Rejeitar verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 5 sem frente

#### Request

```http
POST /api/paginas

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440201",
  "numero_folha": 5,
  "lado": "VERSO"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Insira a frente primeiro",
  "code": "PAG_002"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Verso NAO criado
- [ ] Mensagem clara

---

### TC-BE-10 - Alertar sobre lacuna ao pular folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Ultima folha completa = 3

#### Request

```http
POST /api/paginas

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440201",
  "numero_folha": 5,
  "lado": "FRENTE"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Lacuna detectada: folha 4 faltante",
  "lacuna": {
    "numero_folha": 4,
    "tipo": "FOLHA_FALTANTE"
  },
  "warning": true
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Lacuna identificada
- [ ] warning flag presente

---

### TC-BE-11 - Calcular proxima pagina em duplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folhas 1 e 2 completas (paginas 1-4)

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440201/proxima-pagina
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "numero_pagina": 5,
  "numero_folha": 3,
  "lado": "FRENTE",
  "calculo": "(3-1)*2+1 = 5"
}
```

#### Criterios de Aprovacao
- [ ] Calculo correto: folha 3, frente = 5
- [ ] Formula aplicada corretamente
- [ ] Resposta < 200ms

---

### TC-BE-12 - Rejeitar frente duplicada na folha

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 2 ja tem frente (pagina 3)

#### Request

```http
POST /api/paginas

{
  "livro_id": "550e8400-e29b-41d4-a716-446655440201",
  "numero_folha": 2,
  "lado": "FRENTE"
}
```

#### Response Esperado

```http
HTTP/1.1 409 Conflict

{
  "error": "conflict",
  "message": "Folha ja possui frente"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 409 retornado
- [ ] Segunda frente NAO criada

---

### TC-BE-13 - Validar sequencia par/impar

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-LIVRO-DUPLEX-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|--------------------|
| 1 | Criar frente folha 1 | numero_pagina = 1 (impar) |
| 2 | Criar verso folha 1 | numero_pagina = 2 (par) |
| 3 | Criar frente folha 2 | numero_pagina = 3 (impar) |
| 4 | Criar verso folha 2 | numero_pagina = 4 (par) |

#### Criterios de Aprovacao
- [ ] Frentes sempre impares
- [ ] Versos sempre pares
- [ ] Formula matematica validada

---

## Testes de Deteccao de Lacunas (UC03)

### TC-BE-14 - Detectar pagina faltante

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-COM-LACUNAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com paginas 1, 2, 3, 5 (falta pagina 4)

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440202/verificar-integridade
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "status": "INCONSISTENCIAS",
  "total_paginas": 4,
  "paginas_validas": 4,
  "lacunas": [
    {
      "tipo": "PAGINA_FALTANTE",
      "numero_pagina": 4,
      "severidade": "ALTA"
    }
  ],
  "recomendacoes": [
    "Digitalizar pagina 4"
  ]
}
```

#### Criterios de Aprovacao
- [ ] Lacuna detectada corretamente
- [ ] Severidade = ALTA
- [ ] Recomendacao fornecida

---

### TC-BE-15 - Detectar verso faltante em duplex

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-LIVRO-COM-LACUNAS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Folha 5 com frente (pag 9), sem verso (pag 10)

#### Response Esperado

```json
{
  "status": "INCONSISTENCIAS",
  "lacunas": [
    {
      "tipo": "VERSO_FALTANTE",
      "numero_pagina": 10,
      "numero_folha": 5,
      "severidade": "MEDIA"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] Verso faltante detectado
- [ ] Severidade = MEDIA
- [ ] Numero de folha correto

---

### TC-BE-16 - Detectar duplicidade

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-LIVRO-DUPLICADO |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Duas paginas com numero 7 (corrompido)

#### Response Esperado

```json
{
  "status": "INCONSISTENCIAS",
  "lacunas": [
    {
      "tipo": "DUPLICIDADE",
      "numero_pagina": 7,
      "ids": ["uuid-1", "uuid-2"],
      "severidade": "CRITICA"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] Duplicidade detectada
- [ ] Severidade = CRITICA
- [ ] IDs das paginas duplicadas listados

---

### TC-BE-17 - Relatorio de integridade completo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-LIVRO-COM-LACUNAS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/livros/550e8400-e29b-41d4-a716-446655440202/relatorio-integridade
Accept: application/json
```

#### Response Esperado

```json
{
  "livro": {
    "id": "550e8400-e29b-41d4-a716-446655440202",
    "numero": 1,
    "tipo": "DUPLEX"
  },
  "verificacao": {
    "data": "2025-12-01T10:00:00Z",
    "total_paginas": 50,
    "paginas_validas": 48,
    "inconsistencias": 2
  },
  "lacunas": [
    {
      "tipo": "PAGINA_FALTANTE",
      "numero": 15,
      "severidade": "ALTA"
    },
    {
      "tipo": "VERSO_FALTANTE",
      "numero_folha": 22,
      "severidade": "MEDIA"
    }
  ],
  "recomendacoes": [
    "Digitalizar pagina 15",
    "Inserir verso da folha 22 ou marcar em branco"
  ]
}
```

#### Criterios de Aprovacao
- [ ] Relatorio completo gerado
- [ ] Todas as lacunas listadas
- [ ] Recomendacoes fornecidas
- [ ] Formato JSON ou PDF

---

### TC-BE-18 - Livro sem paginas retorna vazio

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-LIVRO-VAZIO |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```json
{
  "status": "SEM_PAGINAS",
  "total_paginas": 0,
  "lacunas": []
}
```

#### Criterios de Aprovacao
- [ ] Status = SEM_PAGINAS
- [ ] Nenhuma lacuna reportada
- [ ] HTTP 200 OK

---

### TC-BE-19 - Livro integro sem lacunas

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-INTEGRO |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com paginas 1-50 sequenciais, sem lacunas

#### Response Esperado

```json
{
  "status": "INTEGRO",
  "total_paginas": 50,
  "paginas_validas": 50,
  "lacunas": []
}
```

#### Criterios de Aprovacao
- [ ] Status = INTEGRO
- [ ] Nenhuma lacuna encontrada
- [ ] Validacao positiva

---

## Testes de Correcao (UC04)

### TC-BE-20 - Inserir pagina faltante

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-LIVRO-COM-LACUNAS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Livro com lacuna na pagina 15

#### Request

```http
POST /api/paginas
Content-Type: multipart/form-data

livro_id: "550e8400-e29b-41d4-a716-446655440202"
numero_pagina: 15
imagem: [file]
justificativa: "Pagina encontrada e digitalizada"
```

#### Response Esperado

```http
HTTP/1.1 201 Created

{
  "id": "uuid-pagina-15",
  "numero_pagina": 15,
  "correcao": true,
  "auditoria_id": "uuid-auditoria"
}
```

#### Criterios de Aprovacao
- [ ] Pagina 15 criada
- [ ] Lacuna resolvida
- [ ] Auditoria registrada
- [ ] Justificativa salva

---

### TC-BE-21 - Renumerar pagina

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-PAGINA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/paginas/uuid-pagina/renumerar
Content-Type: application/json

{
  "novo_numero": 20,
  "justificativa": "Correcao de numeracao incorreta"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-pagina",
  "numero_antigo": 19,
  "numero_novo": 20,
  "auditoria_id": "uuid-auditoria"
}
```

#### Criterios de Aprovacao
- [ ] Numero alterado
- [ ] Auditoria completa
- [ ] Justificativa obrigatoria

---

### TC-BE-22 - Rejeitar correcao sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-PAGINA-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/paginas/uuid-pagina/renumerar
Content-Type: application/json

{
  "novo_numero": 20
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Justificativa obrigatoria para correcao"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Correcao NAO aplicada
- [ ] Mensagem clara

---

### TC-BE-23 - Marcar lacuna como intencional

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-LIVRO-COM-LACUNAS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/livros/550e8400-e29b-41d4-a716-446655440202/lacunas/ignorar
Content-Type: application/json

{
  "numero_pagina": 15,
  "justificativa": "Pagina nao existe no livro original"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "lacuna_ignorada": true,
  "numero_pagina": 15,
  "justificativa_salva": true
}
```

#### Criterios de Aprovacao
- [ ] Lacuna marcada como intencional
- [ ] Nao aparece mais em relatorios
- [ ] Justificativa registrada

---

## Testes de Seguranca

### TC-BE-24 - Isolamento multi-tenant em paginacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-28 |
| **Massa** | MT-USER-TENANT-A, MT-PAGINA-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Pagina do Tenant B

#### Request

```http
GET /api/paginas/uuid-pagina-tenant-b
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

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado exposto
- [ ] Log de seguranca registrado

---

### TC-BE-25 - Validacao de tenant_id em livro

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-USER-TENANT-A, MT-LIVRO-TENANT-A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|--------------------|
| 1 | Criar pagina | tenant_id = Tenant A |
| 2 | Verificar DB | tenant_id correto |
| 3 | Tentar forcar outro tenant no body | Ignorado |

#### Criterios de Aprovacao
- [ ] tenant_id sempre do token
- [ ] Nao aceita override via body
- [ ] Validacao automatica

---

### TC-BE-26 - SQL Injection em numero de pagina

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-30 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/paginas?numero_pagina=1' OR '1'='1
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "bad_request",
  "message": "Parametro invalido"
}
```

#### Criterios de Aprovacao
- [ ] Query parametrizada protege
- [ ] Nenhum dado vazado
- [ ] HTTP 400 retornado

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-LIVRO-SIMPLEX-01 | RN-072.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-LIVRO-SIMPLEX-01 | RN-072.1 | UC01 |
| TC-BE-03 | CN-BE-13 | MT-LIVRO-SIMPLEX-01 | RN-072.1 | UC01 |
| TC-BE-04 | CN-BE-14 | MT-LIVRO-SIMPLEX-01 | RN-072.1 | UC01 |
| TC-BE-05 | CN-BE-03 | MT-LIVRO-SIMPLEX-01 | RN-072.1 | UC01 |
| TC-BE-06 | CN-BE-04 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-07 | CN-BE-05 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-08 | CN-BE-06 | MT-LIVRO-DUPLEX-01 | RN-072.3 | UC02 |
| TC-BE-09 | CN-BE-15 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-10 | CN-BE-16 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-11 | CN-BE-07 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-12 | CN-BE-17 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-13 | CN-BE-07 | MT-LIVRO-DUPLEX-01 | RN-072.2 | UC02 |
| TC-BE-14 | CN-BE-08 | MT-LIVRO-COM-LACUNAS | RN-072.4 | UC03 |
| TC-BE-15 | CN-BE-09 | MT-LIVRO-COM-LACUNAS | RN-072.4 | UC03 |
| TC-BE-16 | CN-BE-10 | MT-LIVRO-DUPLICADO | RN-072.4 | UC03 |
| TC-BE-17 | CN-BE-11 | MT-LIVRO-COM-LACUNAS | RN-072.4 | UC03 |
| TC-BE-18 | CN-BE-18 | MT-LIVRO-VAZIO | RN-072.4 | UC03 |
| TC-BE-19 | CN-BE-08 | MT-LIVRO-INTEGRO | RN-072.4 | UC03 |
| TC-BE-20 | CN-BE-12 | MT-LIVRO-COM-LACUNAS | RN-072.4 | UC04 |
| TC-BE-21 | CN-BE-19 | MT-PAGINA-01 | RN-072.4 | UC04 |
| TC-BE-22 | CN-BE-19 | MT-PAGINA-01 | RN-072.4 | UC04 |
| TC-BE-23 | CN-BE-08 | MT-LIVRO-COM-LACUNAS | RN-072.4 | UC04 |
| TC-BE-24 | CN-BE-28 | MT-USER-TENANT-A | - | Todos |
| TC-BE-25 | CN-BE-29 | MT-USER-TENANT-A | - | UC01, UC02 |
| TC-BE-26 | CN-BE-30 | N/A | - | UC01 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-03 | - | - | - |
| (... todos os testes ...) | - | - | - |

**Resumo:**
- Total: 26
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
