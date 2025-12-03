# Casos de Uso - RF091

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF091 - Endpoint CreateBook
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Criar Livro via API | Sistema externo cria novo livro |
| UC02 | Validar Dados do Livro | API valida campos obrigatorios |
| UC03 | Responder Criacao | API retorna dados do livro criado |

---

## UC01 - Criar Livro via API

### Descricao
Sistema externo (ERP) cria um novo livro digital atraves da API REST.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo books:write
- Dados do livro validados no sistema origem

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia POST /api/v1/books | - |
| 2 | - | Valida token de acesso |
| 3 | - | Verifica escopo books:write |
| 4 | - | Valida payload JSON |
| 5 | - | Verifica unicidade do livro |
| 6 | - | Cria livro no banco de dados |
| 7 | - | Gera estrutura de armazenamento |
| 8 | - | Retorna HTTP 201 Created |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ POST /api/v1/books                                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Content-Type: application/json                                          │
│ X-Request-ID: uuid (opcional, para rastreabilidade)                    │
│ X-Idempotency-Key: uuid (opcional, para requisicoes idempotentes)      │
│                                                                         │
│ Request Body:                                                           │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "competencia": "NOTAS",                                              │
│   "tipo_livro": "ESCRITURAS",                                          │
│   "numero_livro": 45,                                                   │
│   "ano": 2025,                                                          │
│   "total_folhas": 300,                                                  │
│   "data_abertura": "2025-01-15",                                       │
│   "observacoes": "Livro de escrituras publicas"                        │
│ }                                                                       │
│                                                                         │
│ Response (201 Created):                                                 │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "id": "550e8400-e29b-41d4-a716-446655440000",                        │
│   "competencia": "NOTAS",                                              │
│   "tipo_livro": "ESCRITURAS",                                          │
│   "numero_livro": 45,                                                   │
│   "identificador": "NOTAS-45",                                         │
│   "ano": 2025,                                                          │
│   "total_folhas": 300,                                                  │
│   "folhas_utilizadas": 0,                                              │
│   "data_abertura": "2025-01-15",                                       │
│   "status": "ABERTO",                                                   │
│   "created_at": "2025-11-30T10:30:00Z",                                │
│   "links": {                                                            │
│     "self": "/api/v1/books/550e8400-e29b-41d4-a716-446655440000",      │
│     "pages": "/api/v1/books/550e8400.../pages",                        │
│     "upload": "/api/v1/books/550e8400.../pages/upload"                 │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Campos do Request

| Campo | Tipo | Obrigatorio | Descricao |
|-------|------|-------------|-----------|
| competencia | string | Sim | NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS |
| tipo_livro | string | Sim | Tipo especifico por competencia |
| numero_livro | integer | Sim | Numero sequencial do livro |
| ano | integer | Sim | Ano de abertura |
| total_folhas | integer | Sim | Capacidade total de folhas |
| data_abertura | date | Sim | Data de abertura (ISO 8601) |
| observacoes | string | Nao | Observacoes adicionais |

### Tipos de Livro por Competencia

| Competencia | Tipos Validos |
|-------------|---------------|
| NOTAS | ESCRITURAS, PROCURACOES, SUBSTABELECIMENTOS |
| CIVIL | NASCIMENTO, CASAMENTO, OBITO, NATIMORTO |
| RTD | TITULOS_DOCUMENTOS, PESSOAS_JURIDICAS |
| PROTESTO | PROTESTOS |
| IMOVEIS | REGISTRO_GERAL, REGISTRO_AUXILIAR |

### Fluxos Alternativos

**FA01 - Livro com Numeracao Automatica**
- **Condicao:** numero_livro nao informado
- **Acao:** Sistema atribui proximo numero sequencial

### Excecoes

**EX01 - Token Invalido**
- **Condicao:** Token expirado ou invalido
- **Acao:** HTTP 401 Unauthorized

**EX02 - Escopo Insuficiente**
- **Condicao:** Token sem books:write
- **Acao:** HTTP 403 Forbidden

**EX03 - Livro Duplicado**
- **Condicao:** Combinacao competencia+numero+ano ja existe
- **Acao:** HTTP 409 Conflict

**EX04 - Dados Invalidos**
- **Condicao:** Campos obrigatorios ausentes ou invalidos
- **Acao:** HTTP 400 Bad Request

### Pos-condicoes
- Livro criado no sistema
- Estrutura de armazenamento preparada
- Evento de criacao registrado

### Regras de Negocio Aplicaveis
- RN-091.1: Validacao de campos obrigatorios

---

## UC02 - Validar Dados do Livro

### Descricao
API valida todos os campos antes de criar o livro.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Requisicao recebida
- Payload JSON parseado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Valida campos obrigatorios |
| 2 | - | Valida tipos de dados |
| 3 | - | Valida enums (competencia, tipo_livro) |
| 4 | - | Valida regras de negocio |
| 5 | - | Verifica unicidade |
| 6 | - | Retorna resultado da validacao |

### Regras de Validacao

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Validacoes do CreateBook                                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Campo: competencia                                                      │
│ ├── Tipo: string                                                        │
│ ├── Obrigatorio: Sim                                                    │
│ ├── Valores: [NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS]                    │
│ └── Erro: "Competencia invalida. Valores aceitos: ..."                 │
│                                                                         │
│ Campo: tipo_livro                                                       │
│ ├── Tipo: string                                                        │
│ ├── Obrigatorio: Sim                                                    │
│ ├── Validacao: Deve ser compativel com competencia                     │
│ └── Erro: "Tipo de livro invalido para competencia NOTAS"             │
│                                                                         │
│ Campo: numero_livro                                                     │
│ ├── Tipo: integer                                                       │
│ ├── Obrigatorio: Sim                                                    │
│ ├── Range: 1 - 99999                                                    │
│ └── Erro: "Numero do livro deve ser entre 1 e 99999"                  │
│                                                                         │
│ Campo: total_folhas                                                     │
│ ├── Tipo: integer                                                       │
│ ├── Obrigatorio: Sim                                                    │
│ ├── Range: 1 - 1000                                                     │
│ └── Erro: "Total de folhas deve ser entre 1 e 1000"                   │
│                                                                         │
│ Campo: data_abertura                                                    │
│ ├── Tipo: date (ISO 8601)                                              │
│ ├── Obrigatorio: Sim                                                    │
│ ├── Validacao: Nao pode ser futura                                     │
│ └── Erro: "Data de abertura nao pode ser futura"                      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Resposta de Erro de Validacao

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Dados invalidos no request",
    "details": [
      {
        "field": "competencia",
        "code": "INVALID_ENUM",
        "message": "Competencia invalida. Valores aceitos: NOTAS, CIVIL, RTD, PROTESTO, IMOVEIS"
      },
      {
        "field": "total_folhas",
        "code": "OUT_OF_RANGE",
        "message": "Total de folhas deve ser entre 1 e 1000"
      }
    ],
    "request_id": "req-123456"
  }
}
```

### Pos-condicoes
- Dados validados ou erros identificados

### Regras de Negocio Aplicaveis
- RN-091.2: Compatibilidade tipo_livro x competencia

---

## UC03 - Responder Criacao

### Descricao
API retorna resposta padronizada apos criacao do livro.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Livro criado com sucesso

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Monta objeto de resposta |
| 2 | - | Adiciona links HATEOAS |
| 3 | - | Define headers de resposta |
| 4 | - | Retorna HTTP 201 |

### Headers de Resposta

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /api/v1/books/550e8400-e29b-41d4-a716-446655440000
X-Request-ID: req-123456
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1701348000
```

### Codigos de Resposta

| Codigo | Situacao | Descricao |
|--------|----------|-----------|
| 201 | Sucesso | Livro criado |
| 400 | Erro cliente | Dados invalidos |
| 401 | Nao autenticado | Token invalido |
| 403 | Nao autorizado | Sem permissao |
| 409 | Conflito | Livro ja existe |
| 422 | Erro semantico | Regra de negocio violada |
| 429 | Rate limit | Muitas requisicoes |
| 500 | Erro servidor | Erro interno |

### Pos-condicoes
- Resposta enviada ao cliente

### Regras de Negocio Aplicaveis
- RN-091.3: Respostas REST padronizadas

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-091.1 | RF090 | CN01-CN15 |
| UC02 | RN-091.2 | UC01 | CN16-CN28 |
| UC03 | RN-091.3 | UC02 | CN29-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
