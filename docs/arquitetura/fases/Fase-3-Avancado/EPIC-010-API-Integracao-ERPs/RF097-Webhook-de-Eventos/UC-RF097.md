# Casos de Uso - RF097

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF097 - Webhook de Eventos
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Cadastrar Webhook | Sistema externo registra endpoint |
| UC02 | Disparar Evento | Sistema envia notificacao de evento |
| UC03 | Gerenciar Webhooks | Admin visualiza e gerencia webhooks |
| UC04 | Retry de Webhook | Sistema retenta webhooks falhos |

---

## UC01 - Cadastrar Webhook

### Descricao
Sistema externo registra endpoint para receber notificacoes de eventos.

### Atores
- Sistema Externo (ERP)

### Pre-condicoes
- Token de acesso valido com escopo webhooks:manage
- Endpoint HTTPS acessivel

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente envia POST /api/v1/webhooks | - |
| 2 | - | Valida token e escopo |
| 3 | - | Valida URL do endpoint |
| 4 | - | Testa conectividade (opcional) |
| 5 | - | Gera secret para assinatura |
| 6 | - | Registra webhook |
| 7 | - | Retorna HTTP 201 Created |

### Endpoint Specification

```
┌─────────────────────────────────────────────────────────────────────────┐
│ POST /api/v1/webhooks                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Headers:                                                                │
│ ─────────────────────────────────────────────────────────────────────── │
│ Authorization: Bearer eyJhbGciOiJSUzI1NiIs...                          │
│ Content-Type: application/json                                          │
│                                                                         │
│ Request Body:                                                           │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "url": "https://erp.empresa.com.br/webhooks/ged",                    │
│   "description": "Webhook para sincronizacao com ERP",                 │
│   "events": [                                                           │
│     "book.created",                                                     │
│     "book.closed",                                                      │
│     "page.uploaded",                                                    │
│     "document.signed"                                                   │
│   ],                                                                    │
│   "headers": {                                                          │
│     "X-Custom-Header": "valor"                                         │
│   },                                                                    │
│   "active": true                                                        │
│ }                                                                       │
│                                                                         │
│ Response (201 Created):                                                 │
│ ─────────────────────────────────────────────────────────────────────── │
│ {                                                                       │
│   "id": "wh-550e8400-e29b-41d4-a716-446655440000",                     │
│   "url": "https://erp.empresa.com.br/webhooks/ged",                    │
│   "description": "Webhook para sincronizacao com ERP",                 │
│   "events": ["book.created", "book.closed", "page.uploaded", ...],     │
│   "secret": "whsec_a1b2c3d4e5f6g7h8i9j0...",                           │
│   "active": true,                                                       │
│   "created_at": "2025-11-30T10:00:00Z",                                │
│   "links": {                                                            │
│     "self": "/api/v1/webhooks/wh-550e8400...",                         │
│     "logs": "/api/v1/webhooks/wh-550e8400.../logs",                    │
│     "test": "/api/v1/webhooks/wh-550e8400.../test"                     │
│   }                                                                     │
│ }                                                                       │
│                                                                         │
│ ⚠ ATENCAO: O secret so e exibido UMA VEZ na criacao!                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Eventos Disponiveis

| Evento | Descricao | Payload |
|--------|-----------|---------|
| book.created | Livro criado | Book object |
| book.closed | Livro encerrado | Book object |
| page.uploaded | Pagina enviada | Page object |
| page.deleted | Pagina excluida | Page ID |
| document.created | Documento criado | Document object |
| document.signed | Documento assinado | Signature object |
| signature.verified | Assinatura verificada | Verification result |

### Validacoes

| Validacao | Requisito |
|-----------|-----------|
| URL | HTTPS obrigatorio |
| Eventos | Pelo menos 1 evento |
| Limite | Max 10 webhooks por cliente |

### Fluxos Alternativos

**FA01 - Teste de Conectividade**
- **Condicao:** Sistema testa antes de registrar
- **Acao:** Envia evento "ping" para validar

### Excecoes

**EX01 - URL Invalida**
- **Condicao:** URL nao e HTTPS ou inacessivel
- **Acao:** HTTP 400 Bad Request

**EX02 - Limite Atingido**
- **Condicao:** Mais de 10 webhooks
- **Acao:** HTTP 429 Too Many Requests

### Pos-condicoes
- Webhook registrado
- Secret gerado

### Regras de Negocio Aplicaveis
- RN-097.1: HTTPS obrigatorio para webhooks

---

## UC02 - Disparar Evento

### Descricao
Sistema envia notificacao para endpoints registrados quando evento ocorre.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Webhook ativo cadastrado
- Evento ocorreu no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Evento ocorre (ex: page.uploaded) |
| 2 | - | Busca webhooks inscritos |
| 3 | - | Monta payload do evento |
| 4 | - | Assina payload com HMAC |
| 5 | - | Envia POST para cada endpoint |
| 6 | - | Registra resultado |
| 7 | - | Agenda retry se falhou |

### Fluxo de Webhook

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Webhook Event Flow                                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Evento: page.uploaded]                                               │
│          │                                                              │
│          ▼                                                              │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Event Dispatcher                                                 │   │
│  │ ─────────────────────────────────────────────────────────────── │   │
│  │ 1. Busca webhooks para "page.uploaded"                          │   │
│  │ 2. Filtra apenas ativos                                         │   │
│  │ 3. Enfileira para processamento                                 │   │
│  └──────────────────────────┬──────────────────────────────────────┘   │
│                             │                                           │
│                             ▼                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Webhook Worker                                                   │   │
│  │ ─────────────────────────────────────────────────────────────── │   │
│  │ Para cada webhook:                                               │   │
│  │ 1. Monta payload JSON                                           │   │
│  │ 2. Calcula HMAC-SHA256 (secret + payload)                       │   │
│  │ 3. Envia POST com headers                                       │   │
│  │ 4. Aguarda resposta (timeout 30s)                               │   │
│  │ 5. Registra log                                                 │   │
│  └──────────────────────────┬──────────────────────────────────────┘   │
│                             │                                           │
│              ┌──────────────┴──────────────┐                           │
│              │                             │                            │
│              ▼                             ▼                            │
│  ┌─────────────────────┐       ┌─────────────────────┐                │
│  │ Sucesso (2xx)       │       │ Falha (4xx/5xx)     │                │
│  │ • Log: DELIVERED    │       │ • Log: FAILED       │                │
│  │ • Proximo evento    │       │ • Agenda retry      │                │
│  └─────────────────────┘       └─────────────────────┘                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Payload do Webhook

```json
POST https://erp.empresa.com.br/webhooks/ged
Content-Type: application/json
X-Webhook-ID: wh-550e8400...
X-Webhook-Event: page.uploaded
X-Webhook-Signature: sha256=a1b2c3d4e5f6...
X-Webhook-Timestamp: 1701345600

{
  "id": "evt-660f9500-f30c-52e5-b827-557766551111",
  "type": "page.uploaded",
  "created_at": "2025-11-30T10:45:00Z",
  "data": {
    "page": {
      "id": "pg-uuid",
      "book_id": "bk-uuid",
      "numero_folha": 123,
      "lado": "FRENTE",
      "arquivo": {
        "tamanho": 2456789,
        "formato": "TIFF",
        "hash_sha256": "abc123..."
      }
    },
    "book": {
      "id": "bk-uuid",
      "identificador": "NOTAS-45"
    }
  },
  "metadata": {
    "tenant_id": "cartorio-001",
    "client_id": "ged_client_abc123"
  }
}
```

### Verificacao de Assinatura (Receptor)

```python
# Exemplo de verificacao no sistema receptor
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    expected = hmac.new(
        secret.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(f"sha256={expected}", signature)

# Uso
is_valid = verify_webhook(
    payload=request.body,
    signature=request.headers['X-Webhook-Signature'],
    secret="whsec_a1b2c3d4..."
)
```

### Fluxos Alternativos

**FA01 - Multiplos Webhooks**
- **Condicao:** Varios endpoints para mesmo evento
- **Acao:** Sistema dispara em paralelo

### Excecoes

**EX01 - Timeout**
- **Condicao:** Endpoint nao responde em 30s
- **Acao:** Marca como falha, agenda retry

**EX02 - Erro 4xx/5xx**
- **Condicao:** Endpoint retorna erro
- **Acao:** Registra erro, agenda retry

### Pos-condicoes
- Evento entregue ou enfileirado para retry

### Regras de Negocio Aplicaveis
- RN-097.2: Assinatura HMAC-SHA256 obrigatoria

---

## UC03 - Gerenciar Webhooks

### Descricao
Administrador visualiza, edita e remove webhooks cadastrados.

### Atores
- Sistema Externo (ERP)
- Administrador

### Pre-condicoes
- Token com escopo webhooks:manage

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Cliente lista webhooks | - |
| 2 | - | Retorna webhooks cadastrados |
| 3 | Cliente edita/remove webhook | - |
| 4 | - | Aplica alteracao |
| 5 | - | Retorna confirmacao |

### Endpoints de Gerenciamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Endpoints de Gerenciamento de Webhooks                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ GET /api/v1/webhooks                                                    │
│ Lista todos os webhooks do cliente                                     │
│                                                                         │
│ GET /api/v1/webhooks/{id}                                               │
│ Obtem detalhes de um webhook                                           │
│                                                                         │
│ PATCH /api/v1/webhooks/{id}                                             │
│ Atualiza webhook (eventos, status, URL)                                │
│ Body: { "events": [...], "active": false }                             │
│                                                                         │
│ DELETE /api/v1/webhooks/{id}                                            │
│ Remove webhook                                                          │
│                                                                         │
│ POST /api/v1/webhooks/{id}/test                                         │
│ Envia evento de teste (ping)                                           │
│                                                                         │
│ GET /api/v1/webhooks/{id}/logs                                          │
│ Historico de entregas                                                   │
│ Query: ?status=failed&page=1&per_page=50                               │
│                                                                         │
│ POST /api/v1/webhooks/{id}/rotate-secret                                │
│ Gera novo secret (invalida anterior)                                   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Log de Entregas

```json
{
  "data": [
    {
      "id": "log-uuid-1",
      "webhook_id": "wh-uuid",
      "event_id": "evt-uuid",
      "event_type": "page.uploaded",
      "status": "DELIVERED",
      "http_status": 200,
      "response_time_ms": 245,
      "created_at": "2025-11-30T10:45:00Z"
    },
    {
      "id": "log-uuid-2",
      "webhook_id": "wh-uuid",
      "event_id": "evt-uuid-2",
      "event_type": "book.created",
      "status": "FAILED",
      "http_status": 500,
      "error": "Internal Server Error",
      "retry_count": 2,
      "next_retry_at": "2025-11-30T11:00:00Z",
      "created_at": "2025-11-30T10:30:00Z"
    }
  ],
  "pagination": {...}
}
```

### Pos-condicoes
- Webhooks gerenciados

### Regras de Negocio Aplicaveis
- RN-097.3: Logs de entrega por 30 dias

---

## UC04 - Retry de Webhook

### Descricao
Sistema retenta automaticamente webhooks que falharam.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Webhook falhou na entrega
- Tentativas restantes

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Identifica webhook falho |
| 2 | - | Verifica tentativas restantes |
| 3 | - | Calcula proximo retry (backoff) |
| 4 | - | Agenda nova tentativa |
| 5 | - | Executa retry |
| 6 | - | Atualiza status |

### Estrategia de Retry

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Exponential Backoff Strategy                                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Tentativa    Intervalo       Tempo Total                               │
│  ─────────────────────────────────────────────────────────────────────  │
│  1 (inicial)  -               0                                         │
│  2            1 minuto        1 minuto                                  │
│  3            5 minutos       6 minutos                                 │
│  4            15 minutos      21 minutos                                │
│  5            1 hora          1h 21min                                  │
│  6            4 horas         5h 21min                                  │
│  7            12 horas        17h 21min                                 │
│  8 (final)    24 horas        41h 21min                                 │
│                                                                         │
│  Apos 8 tentativas: webhook marcado como FAILED, alerta enviado        │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Status do Webhook

| Status | Descricao |
|--------|-----------|
| PENDING | Aguardando primeira entrega |
| DELIVERED | Entregue com sucesso |
| RETRYING | Em processo de retry |
| FAILED | Falhou apos todas tentativas |

### Acoes de Recuperacao

| Cenario | Acao |
|---------|------|
| Falha temporaria (5xx) | Retry automatico |
| Erro cliente (4xx) | Pausa webhook, alerta |
| Timeout repetido | Desativa webhook |
| Sucesso apos retry | Reseta contador |

### Fluxos Alternativos

**FA01 - Retry Manual**
- **Condicao:** Admin solicita reenvio
- **Acao:** Sistema reenvia evento especifico

### Excecoes

**EX01 - Webhook Desativado**
- **Condicao:** Admin desativou durante retry
- **Acao:** Cancela retries pendentes

### Pos-condicoes
- Evento entregue ou marcado como falho

### Regras de Negocio Aplicaveis
- RN-097.4: Retry com backoff exponencial

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-097.1 | RF090 | CN01-CN12 |
| UC02 | RN-097.2 | UC01 | CN13-CN28 |
| UC03 | RN-097.3 | UC01 | CN29-CN38 |
| UC04 | RN-097.4 | UC02 | CN39-CN50 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
