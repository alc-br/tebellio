# Cenarios de Teste - Backend API - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Casos de Uso:** UC01, UC02, UC03, UC04, UC05

---

## Indice

- [API de Consulta de Logs](#api-de-consulta-de-logs)
- [API de Detalhe de Log](#api-de-detalhe-de-log)
- [API de Exportacao](#api-de-exportacao)
- [API de Historico de Entidade](#api-de-historico-de-entidade)
- [API de Filtros Salvos](#api-de-filtros-salvos)

---

## API de Consulta de Logs

### CN-BACK-001: Consulta Simples de Logs
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_READ
- Logs existentes no banco

**Entrada:**
```http
GET /api/v1/audit/logs
Authorization: Bearer {token}
```

**Processamento:**
- Valida token e permissoes
- Aplica filtro default (ultimas 24h)
- Ordena por timestamp DESC
- Pagina resultados (20 por pagina)

**Saida Esperada:**
```json
{
  "data": [
    {
      "id": "uuid",
      "timestamp": "2025-12-01T10:00:00Z",
      "user_id": "uuid",
      "user_name": "Joao Silva",
      "action": "UPDATE",
      "resource_type": "livro",
      "resource_id": "uuid",
      "status": "SUCCESS",
      "ip_address": "192.168.1.100"
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total_records": 150,
    "total_pages": 8
  },
  "filters_applied": {
    "date_from": "2025-11-30T10:00:00Z",
    "date_to": "2025-12-01T10:00:00Z"
  }
}
```

**Status Code:** 200 OK

---

### CN-BACK-002: Filtro por Periodo Customizado
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado
- Logs no periodo solicitado

**Entrada:**
```http
GET /api/v1/audit/logs?date_from=2025-11-01T00:00:00Z&date_to=2025-11-30T23:59:59Z
Authorization: Bearer {token}
```

**Processamento:**
- Valida datas (formato ISO 8601)
- Verifica periodo maximo (90 dias)
- Busca logs no periodo

**Saida Esperada:**
- Lista de logs filtrados
- Status 200 OK

**Validacoes:**
- date_from <= date_to
- periodo <= 90 dias

---

### CN-BACK-003: Filtro por Usuario
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado
- Usuarios existentes

**Entrada:**
```http
GET /api/v1/audit/logs?user_id=uuid-do-usuario
Authorization: Bearer {token}
```

**Processamento:**
- Valida UUID do usuario
- Busca logs do usuario especifico
- Retorna resultado paginado

**Saida Esperada:**
- Logs apenas do usuario filtrado
- Status 200 OK

---

### CN-BACK-004: Filtro por Multiplas Acoes
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado

**Entrada:**
```http
GET /api/v1/audit/logs?actions=CREATE,UPDATE,DELETE
Authorization: Bearer {token}
```

**Processamento:**
- Parse array de acoes
- Valida acoes permitidas
- Busca logs com acoes IN (list)

**Saida Esperada:**
- Logs apenas das acoes especificadas
- Status 200 OK

**Acoes Validas:**
- CREATE, READ, UPDATE, DELETE
- LOGIN, LOGOUT, LOGIN_FAILED
- EXPORT, IMPORT
- CONFIG_CHANGE
- ACCESS_DENIED

---

### CN-BACK-005: Filtro por Tipo de Recurso
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?resource_type=livro
Authorization: Bearer {token}
```

**Processamento:**
- Valida tipo de recurso
- Busca logs do tipo especificado

**Saida Esperada:**
- Logs apenas do tipo de recurso filtrado
- Status 200 OK

---

### CN-BACK-006: Filtro Combinado
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?user_id=uuid&actions=UPDATE,DELETE&resource_type=livro&status=SUCCESS
Authorization: Bearer {token}
```

**Processamento:**
- Aplica todos os filtros (AND)
- Busca com query otimizada

**Saida Esperada:**
- Logs que atendem TODOS os filtros
- Status 200 OK

---

### CN-BACK-007: Paginacao Basica
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?page=2&page_size=50
Authorization: Bearer {token}
```

**Processamento:**
- Valida page >= 1
- Valida page_size (min: 10, max: 100)
- Calcula offset: (page - 1) * page_size
- Retorna registros paginados

**Saida Esperada:**
```json
{
  "data": [...],
  "pagination": {
    "page": 2,
    "page_size": 50,
    "total_records": 500,
    "total_pages": 10
  }
}
```

**Status Code:** 200 OK

---

### CN-BACK-008: Ordenacao por Campo
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?sort_by=user_name&sort_order=asc
Authorization: Bearer {token}
```

**Processamento:**
- Valida campo de ordenacao
- Valida ordem (asc/desc)
- Aplica ORDER BY

**Saida Esperada:**
- Logs ordenados conforme solicitado
- Status 200 OK

**Campos Ordenáveis:**
- timestamp, user_name, action, resource_type, status

---

### CN-BACK-009: Busca Global por Texto
**UC Relacionado:** UC01 - FA01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?search=192.168.1.100
Authorization: Bearer {token}
```

**Processamento:**
- Busca em campos: user_name, ip_address, resource_id
- Usa LIKE ou full-text search
- Retorna matches

**Saida Esperada:**
- Logs que contem o texto buscado
- Status 200 OK

---

### CN-BACK-010: Periodo Muito Amplo (Warning)
**UC Relacionado:** UC01 - EX01
**Prioridade:** Media
**Tipo:** Validacao

**Entrada:**
```http
GET /api/v1/audit/logs?date_from=2025-01-01&date_to=2025-12-01
Authorization: Bearer {token}
```

**Processamento:**
- Detecta periodo > 90 dias
- Retorna erro 400

**Saida Esperada:**
```json
{
  "error": {
    "code": "PERIOD_TOO_LARGE",
    "message": "Periodo maximo de consulta e 90 dias. Use a API de exportacao para periodos maiores.",
    "max_days": 90,
    "requested_days": 335
  }
}
```

**Status Code:** 400 Bad Request

---

### CN-BACK-011: Muitos Resultados (Limit)
**UC Relacionado:** UC01 - EX02
**Prioridade:** Media
**Tipo:** Performance

**Entrada:**
```http
GET /api/v1/audit/logs?date_from=2025-01-01
Authorization: Bearer {token}
```

**Processamento:**
- Query retorna > 10.000 registros
- Limita resultado a 10.000
- Adiciona warning no response

**Saida Esperada:**
```json
{
  "data": [...],
  "pagination": {...},
  "warnings": [
    {
      "code": "RESULT_TRUNCATED",
      "message": "Consulta retornou mais de 10.000 registros. Resultado limitado. Refine os filtros ou use exportacao."
    }
  ]
}
```

**Status Code:** 200 OK

---

### CN-BACK-012: Sem Resultados
**UC Relacionado:** UC01 - EX03
**Prioridade:** Baixa
**Tipo:** Edge Case

**Entrada:**
```http
GET /api/v1/audit/logs?user_id=uuid-inexistente
Authorization: Bearer {token}
```

**Processamento:**
- Query nao retorna resultados
- Retorna array vazio

**Saida Esperada:**
```json
{
  "data": [],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total_records": 0,
    "total_pages": 0
  }
}
```

**Status Code:** 200 OK

---

### CN-BACK-013: Filtro por IP
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?ip_address=192.168.1.100
Authorization: Bearer {token}
```

**Processamento:**
- Valida formato de IP
- Busca logs do IP especifico

**Saida Esperada:**
- Logs do IP filtrado
- Status 200 OK

---

### CN-BACK-014: Filtro por Sessao
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?session_id=uuid-sessao
Authorization: Bearer {token}
```

**Processamento:**
- Valida UUID da sessao
- Busca logs da sessao

**Saida Esperada:**
- Logs da sessao especifica
- Status 200 OK

---

### CN-BACK-015: Filtro por Severidade
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?severity=ERROR
Authorization: Bearer {token}
```

**Processamento:**
- Valida severidade (INFO, WARNING, ERROR, CRITICAL)
- Busca logs com severidade

**Saida Esperada:**
- Logs da severidade filtrada
- Status 200 OK

---

### CN-BACK-016: Consulta sem Autenticacao
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Seguranca

**Entrada:**
```http
GET /api/v1/audit/logs
```

**Processamento:**
- Detecta ausencia de token
- Retorna erro 401

**Saida Esperada:**
```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Token de autenticacao nao fornecido"
  }
}
```

**Status Code:** 401 Unauthorized

---

### CN-BACK-017: Usuario sem Permissao
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Seguranca

**Pre-condicao:**
- Usuario autenticado SEM permissao AUDIT_READ

**Entrada:**
```http
GET /api/v1/audit/logs
Authorization: Bearer {token-sem-permissao}
```

**Processamento:**
- Valida permissoes
- Detecta falta de AUDIT_READ
- Retorna erro 403

**Saida Esperada:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Usuario nao possui permissao para consultar logs de auditoria",
    "required_permission": "AUDIT_READ"
  }
}
```

**Status Code:** 403 Forbidden

---

### CN-BACK-018: Parametros Invalidos
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Validacao

**Entrada:**
```http
GET /api/v1/audit/logs?page=-1&page_size=1000
Authorization: Bearer {token}
```

**Processamento:**
- Valida parametros
- Detecta valores invalidos
- Retorna erro 400

**Saida Esperada:**
```json
{
  "error": {
    "code": "INVALID_PARAMETERS",
    "message": "Parametros invalidos",
    "details": [
      {
        "field": "page",
        "error": "Deve ser maior ou igual a 1"
      },
      {
        "field": "page_size",
        "error": "Deve estar entre 10 e 100"
      }
    ]
  }
}
```

**Status Code:** 400 Bad Request

---

### CN-BACK-019: Formato de Data Invalido
**UC Relacionado:** UC01
**Prioridade:** Media
**Tipo:** Validacao

**Entrada:**
```http
GET /api/v1/audit/logs?date_from=2025-13-45
Authorization: Bearer {token}
```

**Processamento:**
- Tenta parse de data
- Detecta formato invalido
- Retorna erro 400

**Saida Esperada:**
```json
{
  "error": {
    "code": "INVALID_DATE_FORMAT",
    "message": "Formato de data invalido. Use ISO 8601 (YYYY-MM-DDTHH:mm:ssZ)"
  }
}
```

**Status Code:** 400 Bad Request

---

### CN-BACK-020: Performance com Indices
**UC Relacionado:** UC01
**Prioridade:** Alta
**Tipo:** Performance

**Pre-condicao:**
- 100.000 logs no banco
- Indices criados

**Entrada:**
```http
GET /api/v1/audit/logs?date_from=2025-11-01&user_id=uuid&action=UPDATE
Authorization: Bearer {token}
```

**Processamento:**
- Query utiliza indices
- Tempo de resposta < 500ms

**Saida Esperada:**
- Resposta em tempo aceitavel
- Status 200 OK

**Metricas:**
- Query time < 200ms
- Total response time < 500ms

---

## API de Detalhe de Log

### CN-BACK-021: Buscar Log por ID
**UC Relacionado:** UC02
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_READ
- Log existe no banco

**Entrada:**
```http
GET /api/v1/audit/logs/{log_id}
Authorization: Bearer {token}
```

**Processamento:**
- Valida UUID
- Busca log completo
- Inclui old_values e new_values

**Saida Esperada:**
```json
{
  "id": "uuid",
  "timestamp": "2025-12-01T10:00:00Z",
  "timestamp_local": "2025-12-01T07:00:00-03:00",
  "severity": "INFO",
  "status": "SUCCESS",
  "user": {
    "id": "uuid",
    "name": "Joao Silva",
    "email": "joao@email.com",
    "profile": "Tabeliao"
  },
  "session": {
    "id": "uuid",
    "ip_address": "192.168.1.100",
    "user_agent": "Mozilla/5.0...",
    "device": "Desktop - Chrome 120"
  },
  "action": "UPDATE",
  "resource": {
    "type": "livro",
    "id": "uuid",
    "name": "Livro de Notas 001"
  },
  "changes": {
    "old_values": {
      "status": "ABERTO",
      "folhas_usadas": 150
    },
    "new_values": {
      "status": "ENCERRADO",
      "folhas_usadas": 200
    }
  },
  "metadata": {
    "request_id": "uuid",
    "duration_ms": 120,
    "hash": "sha256-hash",
    "signature_valid": true
  }
}
```

**Status Code:** 200 OK

---

### CN-BACK-022: Log Nao Encontrado
**UC Relacionado:** UC02
**Prioridade:** Media
**Tipo:** Edge Case

**Entrada:**
```http
GET /api/v1/audit/logs/uuid-inexistente
Authorization: Bearer {token}
```

**Processamento:**
- Busca log
- Nao encontra
- Retorna 404

**Saida Esperada:**
```json
{
  "error": {
    "code": "LOG_NOT_FOUND",
    "message": "Log de auditoria nao encontrado"
  }
}
```

**Status Code:** 404 Not Found

---

### CN-BACK-023: Validacao de Integridade (Hash)
**UC Relacionado:** UC02 - EX02
**Prioridade:** Alta
**Tipo:** Seguranca

**Pre-condicao:**
- Log com hash invalido no banco

**Entrada:**
```http
GET /api/v1/audit/logs/{log_id}
Authorization: Bearer {token}
```

**Processamento:**
- Busca log
- Calcula hash dos dados
- Compara com hash armazenado
- Detecta divergencia

**Saida Esperada:**
```json
{
  "id": "uuid",
  "timestamp": "...",
  "...": "...",
  "metadata": {
    "hash": "sha256-hash-armazenado",
    "hash_calculated": "sha256-hash-calculado",
    "signature_valid": false
  },
  "warnings": [
    {
      "code": "INTEGRITY_CHECK_FAILED",
      "message": "Hash de integridade nao confere. Possivel adulteracao.",
      "severity": "CRITICAL"
    }
  ]
}
```

**Status Code:** 200 OK (com warning)

---

### CN-BACK-024: Log com Geolocalizacao de IP
**UC Relacionado:** UC02
**Prioridade:** Baixa
**Tipo:** Funcional

**Pre-condicao:**
- Servico de geolocalizacao disponivel

**Entrada:**
```http
GET /api/v1/audit/logs/{log_id}
Authorization: Bearer {token}
```

**Processamento:**
- Busca log
- Enriquece IP com geolocation

**Saida Esperada:**
```json
{
  "...": "...",
  "session": {
    "ip_address": "192.168.1.100",
    "geo": {
      "country": "BR",
      "region": "SP",
      "city": "Sao Paulo",
      "timezone": "America/Sao_Paulo"
    }
  }
}
```

**Status Code:** 200 OK

---

### CN-BACK-025: Log Arquivado (Cold Storage)
**UC Relacionado:** UC02 - EX01
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicao:**
- Log em cold storage (> 1 ano)

**Entrada:**
```http
GET /api/v1/audit/logs/{log_id}
Authorization: Bearer {token}
```

**Processamento:**
- Detecta log em cold storage
- Inicia restauracao
- Retorna status 202

**Saida Esperada:**
```json
{
  "status": "RESTORING",
  "message": "Log esta sendo restaurado do arquivo. Aguarde alguns minutos.",
  "estimated_time_seconds": 300,
  "check_url": "/api/v1/audit/logs/{log_id}/restore-status"
}
```

**Status Code:** 202 Accepted

---

## API de Exportacao

### CN-BACK-026: Exportar em CSV
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_EXPORT

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token}
Content-Type: application/json

{
  "format": "csv",
  "filters": {
    "date_from": "2025-11-01",
    "date_to": "2025-11-30"
  },
  "fields": ["timestamp", "user_name", "action", "resource_type", "status"]
}
```

**Processamento:**
- Valida permissao AUDIT_EXPORT
- Valida filtros
- Cria job de exportacao
- Retorna job ID

**Saida Esperada:**
```json
{
  "export_id": "uuid",
  "status": "PROCESSING",
  "format": "csv",
  "estimated_records": 1500,
  "estimated_time_seconds": 30,
  "status_url": "/api/v1/audit/exports/{export_id}/status",
  "download_url": null
}
```

**Status Code:** 202 Accepted

---

### CN-BACK-027: Exportar em JSON
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token}
Content-Type: application/json

{
  "format": "json",
  "filters": {...},
  "fields": ["*"],
  "include_changes": true
}
```

**Processamento:**
- Cria job de exportacao JSON
- Inclui old_values e new_values

**Saida Esperada:**
- Export job criado
- Status 202 Accepted

---

### CN-BACK-028: Status de Exportacao
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Exportacao em andamento

**Entrada:**
```http
GET /api/v1/audit/exports/{export_id}/status
Authorization: Bearer {token}
```

**Processamento:**
- Busca status do job
- Retorna progresso

**Saida Esperada:**
```json
{
  "export_id": "uuid",
  "status": "COMPLETED",
  "format": "csv",
  "total_records": 1500,
  "file_size_bytes": 245000,
  "created_at": "2025-12-01T10:00:00Z",
  "completed_at": "2025-12-01T10:00:30Z",
  "download_url": "/api/v1/audit/exports/{export_id}/download",
  "expires_at": "2025-12-02T10:00:00Z"
}
```

**Status Code:** 200 OK

---

### CN-BACK-029: Download de Exportacao
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Exportacao completa

**Entrada:**
```http
GET /api/v1/audit/exports/{export_id}/download
Authorization: Bearer {token}
```

**Processamento:**
- Valida permissao
- Valida expiracao
- Retorna arquivo

**Saida Esperada:**
- Arquivo CSV/JSON
- Headers:
  - Content-Type: text/csv ou application/json
  - Content-Disposition: attachment; filename="logs-export-2025-12-01.csv"

**Status Code:** 200 OK

---

### CN-BACK-030: Exportacao Grande (Background)
**UC Relacionado:** UC03 - FA02
**Prioridade:** Media
**Tipo:** Performance

**Pre-condicao:**
- Query retorna > 10.000 registros

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token}
Content-Type: application/json

{
  "format": "csv",
  "filters": {
    "date_from": "2025-01-01",
    "date_to": "2025-11-30"
  }
}
```

**Processamento:**
- Detecta volume alto
- Cria job background
- Agenda processamento

**Saida Esperada:**
```json
{
  "export_id": "uuid",
  "status": "QUEUED",
  "estimated_records": 50000,
  "estimated_time_seconds": 600,
  "notification": {
    "email": true,
    "email_address": "user@email.com"
  }
}
```

**Status Code:** 202 Accepted

---

### CN-BACK-031: Limite de Exportacao Excedido
**UC Relacionado:** UC03 - EX01
**Prioridade:** Media
**Tipo:** Validacao

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token}
Content-Type: application/json

{
  "format": "csv",
  "filters": {
    "date_from": "2020-01-01",
    "date_to": "2025-12-01"
  }
}
```

**Processamento:**
- Estima numero de registros
- Detecta > 100.000 registros
- Retorna erro 400

**Saida Esperada:**
```json
{
  "error": {
    "code": "EXPORT_LIMIT_EXCEEDED",
    "message": "Exportacao excede limite de 100.000 registros. Refine os filtros.",
    "limit": 100000,
    "estimated": 250000
  }
}
```

**Status Code:** 400 Bad Request

---

### CN-BACK-032: Exportacao sem Permissao
**UC Relacionado:** UC03
**Prioridade:** Alta
**Tipo:** Seguranca

**Pre-condicao:**
- Usuario SEM permissao AUDIT_EXPORT

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token-sem-permissao}
```

**Processamento:**
- Valida permissao
- Detecta falta de AUDIT_EXPORT
- Retorna 403

**Saida Esperada:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Usuario nao possui permissao para exportar logs",
    "required_permission": "AUDIT_EXPORT"
  }
}
```

**Status Code:** 403 Forbidden

---

### CN-BACK-033: Exportacao com Compactacao
**UC Relacionado:** UC03
**Prioridade:** Baixa
**Tipo:** Funcional

**Entrada:**
```http
POST /api/v1/audit/logs/export
Authorization: Bearer {token}
Content-Type: application/json

{
  "format": "json",
  "filters": {...},
  "compress": true
}
```

**Processamento:**
- Gera JSON
- Compacta em ZIP
- Retorna arquivo compactado

**Saida Esperada:**
- Arquivo .zip
- Content-Type: application/zip

**Status Code:** 202 Accepted

---

## API de Historico de Entidade

### CN-BACK-034: Buscar Historico de Recurso
**UC Relacionado:** UC04
**Prioridade:** Alta
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_READ
- Recurso existe

**Entrada:**
```http
GET /api/v1/audit/logs/resource/{resource_type}/{resource_id}/history
Authorization: Bearer {token}
```

**Processamento:**
- Valida resource_type e resource_id
- Busca todos os logs do recurso
- Ordena por timestamp ASC (cronologico)

**Saida Esperada:**
```json
{
  "resource": {
    "type": "livro",
    "id": "uuid",
    "current_name": "Livro de Notas 001"
  },
  "history": [
    {
      "id": "uuid",
      "timestamp": "2025-11-01T09:00:00Z",
      "action": "CREATE",
      "user_name": "Admin",
      "changes": {
        "new_values": {
          "nome": "Livro de Notas 1",
          "status": "ABERTO"
        }
      }
    },
    {
      "id": "uuid",
      "timestamp": "2025-11-15T14:30:00Z",
      "action": "UPDATE",
      "user_name": "Maria",
      "changes": {
        "old_values": {"nome": "Livro de Notas 1"},
        "new_values": {"nome": "Livro de Notas 001"}
      }
    },
    {
      "id": "uuid",
      "timestamp": "2025-12-01T10:00:00Z",
      "action": "UPDATE",
      "user_name": "Joao",
      "changes": {
        "old_values": {"status": "ABERTO", "folhas_usadas": 150},
        "new_values": {"status": "ENCERRADO", "folhas_usadas": 200}
      }
    }
  ],
  "total_changes": 3
}
```

**Status Code:** 200 OK

---

### CN-BACK-035: Historico de Recurso Inexistente
**UC Relacionado:** UC04
**Prioridade:** Media
**Tipo:** Edge Case

**Entrada:**
```http
GET /api/v1/audit/logs/resource/livro/uuid-inexistente/history
Authorization: Bearer {token}
```

**Processamento:**
- Busca logs
- Nao encontra nada
- Retorna array vazio

**Saida Esperada:**
```json
{
  "resource": {
    "type": "livro",
    "id": "uuid-inexistente"
  },
  "history": [],
  "total_changes": 0
}
```

**Status Code:** 200 OK

---

### CN-BACK-036: Historico de Recurso Deletado
**UC Relacionado:** UC04 - FA02
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicao:**
- Recurso foi deletado

**Entrada:**
```http
GET /api/v1/audit/logs/resource/livro/{uuid}/history
Authorization: Bearer {token}
```

**Processamento:**
- Busca historico completo
- Inclui evento de DELETE
- Marca recurso como deletado

**Saida Esperada:**
```json
{
  "resource": {
    "type": "livro",
    "id": "uuid",
    "deleted": true,
    "deleted_at": "2025-11-30T15:00:00Z"
  },
  "history": [
    {...},
    {
      "id": "uuid",
      "timestamp": "2025-11-30T15:00:00Z",
      "action": "DELETE",
      "user_name": "Admin",
      "changes": {
        "old_values": {...}
      }
    }
  ]
}
```

**Status Code:** 200 OK

---

### CN-BACK-037: Comparar Versoes de Recurso
**UC Relacionado:** UC04 - FA01
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs/resource/livro/{uuid}/diff?from_log={log_id_1}&to_log={log_id_2}
Authorization: Bearer {token}
```

**Processamento:**
- Busca os dois logs
- Calcula diff entre versoes
- Retorna mudancas

**Saida Esperada:**
```json
{
  "from": {
    "log_id": "uuid1",
    "timestamp": "2025-11-01T09:00:00Z",
    "values": {
      "nome": "Livro de Notas 1",
      "status": "ABERTO",
      "folhas_usadas": 100
    }
  },
  "to": {
    "log_id": "uuid2",
    "timestamp": "2025-12-01T10:00:00Z",
    "values": {
      "nome": "Livro de Notas 001",
      "status": "ENCERRADO",
      "folhas_usadas": 200
    }
  },
  "diff": {
    "nome": {
      "from": "Livro de Notas 1",
      "to": "Livro de Notas 001",
      "changed": true
    },
    "status": {
      "from": "ABERTO",
      "to": "ENCERRADO",
      "changed": true
    },
    "folhas_usadas": {
      "from": 100,
      "to": 200,
      "changed": true
    }
  }
}
```

**Status Code:** 200 OK

---

## API de Filtros Salvos

### CN-BACK-038: Salvar Filtro
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicao:**
- Usuario autenticado com permissao AUDIT_READ

**Entrada:**
```http
POST /api/v1/audit/saved-filters
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Erros de Hoje",
  "description": "Logs com status ERROR das ultimas 24h",
  "filters": {
    "status": "ERROR",
    "date_from": "{{today-24h}}",
    "date_to": "{{now}}"
  },
  "shared": false,
  "color": "#FF0000"
}
```

**Processamento:**
- Valida nome unico para o usuario
- Salva filtro no banco
- Retorna filtro criado

**Saida Esperada:**
```json
{
  "id": "uuid",
  "name": "Erros de Hoje",
  "description": "Logs com status ERROR das ultimas 24h",
  "filters": {...},
  "shared": false,
  "color": "#FF0000",
  "owner_id": "uuid-usuario",
  "created_at": "2025-12-01T10:00:00Z"
}
```

**Status Code:** 201 Created

---

### CN-BACK-039: Listar Filtros Salvos
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/saved-filters
Authorization: Bearer {token}
```

**Processamento:**
- Busca filtros do usuario
- Busca filtros compartilhados
- Retorna lista

**Saida Esperada:**
```json
{
  "data": [
    {
      "id": "uuid",
      "name": "Erros de Hoje",
      "description": "...",
      "filters": {...},
      "shared": false,
      "owner": "current"
    },
    {
      "id": "uuid",
      "name": "Alteracoes Criticas",
      "description": "...",
      "filters": {...},
      "shared": true,
      "owner": "admin@email.com"
    }
  ]
}
```

**Status Code:** 200 OK

---

### CN-BACK-040: Aplicar Filtro Salvo
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
GET /api/v1/audit/logs?saved_filter_id={filter_id}
Authorization: Bearer {token}
```

**Processamento:**
- Busca filtro salvo
- Aplica filtros do filtro salvo
- Processa variaveis ({{today}}, {{now}}, etc)
- Executa query

**Saida Esperada:**
- Logs filtrados conforme filtro salvo
- Status 200 OK

---

### CN-BACK-041: Atualizar Filtro Salvo
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Pre-condicao:**
- Usuario e dono do filtro

**Entrada:**
```http
PUT /api/v1/audit/saved-filters/{filter_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Erros Recentes",
  "filters": {...}
}
```

**Processamento:**
- Valida ownership
- Atualiza filtro
- Retorna filtro atualizado

**Saida Esperada:**
- Filtro atualizado
- Status 200 OK

---

### CN-BACK-042: Deletar Filtro Salvo
**UC Relacionado:** UC05
**Prioridade:** Media
**Tipo:** Funcional

**Entrada:**
```http
DELETE /api/v1/audit/saved-filters/{filter_id}
Authorization: Bearer {token}
```

**Processamento:**
- Valida ownership
- Deleta filtro

**Saida Esperada:**
```json
{
  "message": "Filtro deletado com sucesso"
}
```

**Status Code:** 200 OK

---

### CN-BACK-043: Compartilhar Filtro
**UC Relacionado:** UC05 - FA01
**Prioridade:** Baixa
**Tipo:** Funcional

**Entrada:**
```http
PATCH /api/v1/audit/saved-filters/{filter_id}/share
Authorization: Bearer {token}
Content-Type: application/json

{
  "shared": true
}
```

**Processamento:**
- Valida ownership
- Atualiza flag shared
- Retorna filtro atualizado

**Saida Esperada:**
- Filtro agora compartilhado
- Status 200 OK

---

### CN-BACK-044: Nome de Filtro Duplicado
**UC Relacionado:** UC05 - EX01
**Prioridade:** Media
**Tipo:** Validacao

**Pre-condicao:**
- Usuario ja tem filtro com mesmo nome

**Entrada:**
```http
POST /api/v1/audit/saved-filters
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Erros de Hoje",
  "filters": {...}
}
```

**Processamento:**
- Verifica nome unico
- Detecta duplicacao
- Retorna erro 409

**Saida Esperada:**
```json
{
  "error": {
    "code": "DUPLICATE_FILTER_NAME",
    "message": "Ja existe um filtro salvo com este nome"
  }
}
```

**Status Code:** 409 Conflict

---

## Performance e Escalabilidade

### CN-BACK-045: Indice em Timestamp
**Prioridade:** Alta
**Tipo:** Performance

**Pre-condicao:**
- 100.000+ logs no banco

**Teste:**
- Query por periodo (date_from, date_to)
- Verificar uso de indice

**Metricas:**
- Query time < 200ms
- Explain plan mostra uso de indice

---

### CN-BACK-046: Indice Composto
**Prioridade:** Alta
**Tipo:** Performance

**Pre-condicao:**
- Indices compostos criados

**Teste:**
- Query: timestamp + user_id + action
- Verificar uso de indice composto

**Metricas:**
- Query time < 300ms
- Indice composto utilizado

---

### CN-BACK-047: Paginacao com Cursor
**Prioridade:** Media
**Tipo:** Performance

**Entrada:**
```http
GET /api/v1/audit/logs?cursor={cursor_token}&page_size=20
Authorization: Bearer {token}
```

**Processamento:**
- Decodifica cursor
- Busca registros > cursor
- Retorna proxima pagina

**Saida Esperada:**
- Paginacao eficiente
- Sem OFFSET (evita lentidao em paginas altas)

---

### CN-BACK-048: Cache de Queries Frequentes
**Prioridade:** Baixa
**Tipo:** Performance

**Pre-condicao:**
- Redis configurado

**Teste:**
- Query default (ultimas 24h)
- Verificar cache hit/miss

**Metricas:**
- Cache hit rate > 80%
- Response time com cache < 100ms

---

### CN-BACK-049: Rate Limiting
**Prioridade:** Media
**Tipo:** Seguranca

**Pre-condicao:**
- Rate limiter configurado

**Teste:**
- Fazer 100 requests em 1 minuto

**Saida Esperada:**
```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Limite de requisicoes excedido. Tente novamente em 60 segundos.",
    "retry_after": 60
  }
}
```

**Status Code:** 429 Too Many Requests

---

### CN-BACK-050: Auditoria da API de Auditoria
**UC Relacionado:** UC01 - Pos-condicoes
**Prioridade:** Alta
**Tipo:** Auditoria

**Pre-condicao:**
- Toda consulta deve ser auditada

**Teste:**
- Fazer query de logs
- Verificar se query foi registrada no log

**Validacao:**
- Log criado com:
  - action: AUDIT_QUERY
  - user_id: usuario que consultou
  - filters_used: filtros aplicados
  - records_returned: numero de registros

---

## Matriz de Cobertura

| UC | Cenarios | Prioridade Alta | Prioridade Media | Prioridade Baixa |
|----|----------|----------------|------------------|------------------|
| UC01 | CN-BACK-001 a CN-BACK-020 | 10 | 8 | 2 |
| UC02 | CN-BACK-021 a CN-BACK-025 | 2 | 2 | 1 |
| UC03 | CN-BACK-026 a CN-BACK-033 | 4 | 3 | 1 |
| UC04 | CN-BACK-034 a CN-BACK-037 | 1 | 3 | 0 |
| UC05 | CN-BACK-038 a CN-BACK-044 | 0 | 7 | 0 |
| Performance | CN-BACK-045 a CN-BACK-050 | 3 | 2 | 1 |
| **TOTAL** | **50** | **20** | **25** | **5** |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - 50 cenarios backend |
