# Casos de Teste Backend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**CN Relacionado:** CN-RF052-Backend
**MT Relacionado:** MT-RF052-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Configuracao de Relatorios | 8 | TC-BE-01 a TC-BE-08 |
| Geracao sob Demanda | 10 | TC-BE-09 a TC-BE-18 |
| Dashboard e Metricas | 5 | TC-BE-19 a TC-BE-23 |
| Envio Automatico | 4 | TC-BE-24 a TC-BE-27 |
| Seguranca e Isolamento | 6 | TC-BE-28 a TC-BE-33 |
| **TOTAL** | **33** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 33 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Configuracao de Relatorios (UC01)

### TC-BE-01 - Criar configuracao de relatorio diario

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-USER-01, MT-CONFIG-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario MT-USER-01 autenticado com role Admin
- Tenant ativo

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Obter token | MT-USER-01 | Token valido |
| 2 | POST /api/relatorios/configuracoes | MT-CONFIG-01 | HTTP 201 Created |
| 3 | Verificar response | - | ID da configuracao presente |
| 4 | Verificar tenant_id | - | tenant_id = usuario logado |
| 5 | Verificar proxima_execucao | - | Data/hora calculada |

#### Request

```http
POST /api/relatorios/configuracoes
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "horario": "06:00",
  "formato": "PDF",
  "destinatarios": ["admin@cartorio.com.br", "gerente@cartorio.com.br"],
  "ativo": true,
  "parametros": {
    "incluir_graficos": true,
    "nivel_detalhe": "RESUMIDO"
  }
}
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "uuid-config-123",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "horario": "06:00",
  "formato": "PDF",
  "destinatarios": ["admin@cartorio.com.br", "gerente@cartorio.com.br"],
  "ativo": true,
  "proxima_execucao": "2025-12-02T06:00:00Z",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 retornado
- [ ] Configuracao criada com tenant_id correto
- [ ] Proxima execucao calculada corretamente
- [ ] Job agendado no scheduler
- [ ] Tempo de resposta < 500ms

---

### TC-BE-02 - Listar configuracoes filtradas por tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-USER-01, MT-CONFIGS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A autenticado
- 3 configuracoes no Tenant A
- 2 configuracoes no Tenant B

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | GET /api/relatorios/configuracoes | Authorization header | HTTP 200 OK |
| 2 | Verificar quantidade | - | Exatamente 3 configuracoes |
| 3 | Verificar tenant_id | - | Todas do Tenant A |
| 4 | Verificar ausencia | - | Nenhuma do Tenant B |

#### Request

```http
GET /api/relatorios/configuracoes?page=1&pageSize=20
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "uuid-1",
      "tenant_id": "tenant-a-id",
      "tipo": "ATIVIDADE_DIARIA",
      "periodicidade": "DIARIO",
      "ativo": true
    },
    {
      "id": "uuid-2",
      "tenant_id": "tenant-a-id",
      "tipo": "ACESSOS",
      "periodicidade": "SEMANAL",
      "ativo": true
    },
    {
      "id": "uuid-3",
      "tenant_id": "tenant-a-id",
      "tipo": "ERROS",
      "periodicidade": "MENSAL",
      "ativo": false
    }
  ],
  "totalCount": 3,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas 3 configuracoes listadas
- [ ] Todas pertencem ao Tenant A
- [ ] Nenhuma configuracao do Tenant B presente

---

### TC-BE-03 - Atualizar configuracao existente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-USER-01, MT-CONFIG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PUT /api/relatorios/configuracoes/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "periodicidade": "SEMANAL",
  "horario": "08:00",
  "destinatarios": ["admin@cartorio.com.br", "novo@cartorio.com.br"]
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-config-123",
  "periodicidade": "SEMANAL",
  "horario": "08:00",
  "proxima_execucao": "2025-12-08T08:00:00Z",
  "updated_at": "2025-12-01T11:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Periodicidade atualizada
- [ ] Proxima execucao recalculada
- [ ] tenant_id permanece inalterado

---

### TC-BE-04 - Desativar configuracao de relatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-USER-01, MT-CONFIG-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
PATCH /api/relatorios/configuracoes/{id}/desativar
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-config-123",
  "ativo": false,
  "updated_at": "2025-12-01T12:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Campo ativo = false
- [ ] Job removido do scheduler
- [ ] Configuracao preservada

---

### TC-BE-05 - Testar configuracao antes de salvar

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-05 |
| **Massa** | MT-USER-01, MT-CONFIG-TEST |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/configuracoes/testar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "formato": "PDF",
  "destinatarios": ["teste@cartorio.com.br"]
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "mensagem": "Relatorio de teste enviado com sucesso",
  "destinatarios_enviados": ["teste@cartorio.com.br"],
  "preview_url": "/temp/relatorio-teste-123.pdf"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Email enviado
- [ ] Configuracao NAO salva permanentemente
- [ ] Preview disponivel temporariamente

---

### TC-BE-06 - Criar configuracao sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-USER-OPERADOR |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario com role "Operador" (sem Admin)

#### Request

```http
POST /api/relatorios/configuracoes
Authorization: Bearer {token-operador}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO"
}
```

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Permissao negada. Apenas administradores podem configurar relatorios."
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Mensagem de erro clara
- [ ] Nenhuma configuracao criada

---

### TC-BE-07 - Criar configuracao com email invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-USER-01, MT-CONFIG-INVALID |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/configuracoes
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "destinatarios": ["admin@cartorio.com.br", "email-invalido"]
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Email invalido: email-invalido",
  "field": "destinatarios[1]"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao de email funcionando
- [ ] Campo com erro identificado

---

### TC-BE-08 - Criar configuracao sem destinatarios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/configuracoes
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "destinatarios": []
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Ao menos um destinatario e obrigatorio",
  "field": "destinatarios"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao de array vazio

---

## Testes de Geracao sob Demanda (UC02)

### TC-BE-09 - Gerar relatorio de atividade em PDF

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Atividades registradas no periodo
- Usuario autenticado

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-30",
  "data_fim": "2025-11-30",
  "formato": "PDF",
  "parametros": {
    "incluir_graficos": true,
    "nivel_detalhe": "DETALHADO"
  }
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "uuid-relatorio-123",
  "tipo": "ATIVIDADE_DIARIA",
  "status": "CONCLUIDO",
  "formato": "PDF",
  "tamanho_bytes": 245678,
  "download_url": "/api/relatorios/download/uuid-relatorio-123",
  "expira_em": "2025-12-02T10:00:00Z",
  "metricas": {
    "total_atos": 45,
    "total_uploads": 123,
    "usuarios_ativos": 8,
    "total_erros": 2
  },
  "gerado_em": "2025-12-01T10:00:00Z"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Arquivo PDF gerado
- [ ] Dados apenas do tenant
- [ ] Metricas calculadas corretamente
- [ ] URL de download valida
- [ ] Tempo de geracao < 5s

---

### TC-BE-10 - Gerar relatorio em formato Excel

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-01",
  "data_fim": "2025-11-30",
  "formato": "EXCEL"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-relatorio-456",
  "formato": "EXCEL",
  "download_url": "/api/relatorios/download/uuid-relatorio-456",
  "tamanho_bytes": 189234,
  "abas": ["Resumo", "Atos por Dia", "Usuarios", "Graficos"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Arquivo .xlsx gerado
- [ ] Multiplas abas presentes
- [ ] Dados formatados corretamente

---

### TC-BE-11 - Gerar relatorio de acessos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-USER-01, MT-LOGS-ACESSO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ACESSOS",
  "data_inicio": "2025-11-24",
  "data_fim": "2025-11-30",
  "formato": "PDF"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-relatorio-789",
  "tipo": "ACESSOS",
  "metricas": {
    "total_logins": 245,
    "logins_sucesso": 238,
    "logins_falha": 7,
    "usuarios_unicos": 12,
    "horario_pico": "14:00-15:00"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Metricas de acesso calculadas
- [ ] Apenas logs do tenant
- [ ] Distribuicao por horario presente

---

### TC-BE-12 - Gerar relatorio com filtros customizados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-01",
  "data_fim": "2025-11-30",
  "formato": "PDF",
  "filtros": {
    "competencia_id": "uuid-competencia-notas",
    "usuario_id": "uuid-usuario-especifico"
  }
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-relatorio-abc",
  "filtros_aplicados": {
    "competencia": "NOTAS",
    "usuario": "Joao da Silva"
  },
  "metricas": {
    "total_atos": 12
  }
}
```

#### Criterios de Aprovacao
- [ ] Filtros aplicados corretamente
- [ ] Apenas dados da competencia
- [ ] Apenas atividades do usuario
- [ ] tenant_id sempre aplicado

---

### TC-BE-13 - Gerar relatorio com periodo invalido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-12-31",
  "data_fim": "2025-12-01",
  "formato": "PDF"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Data inicial deve ser anterior a data final",
  "field": "data_inicio"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao de periodo funcionando

---

### TC-BE-14 - Gerar relatorio com periodo muito longo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2023-01-01",
  "data_fim": "2025-12-31",
  "formato": "PDF"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Periodo maximo permitido: 365 dias",
  "field": "periodo"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Limite de periodo validado

---

### TC-BE-15 - Gerar relatorio sem dados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-22 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Periodo sem nenhuma atividade

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-01-01",
  "data_fim": "2025-01-01",
  "formato": "PDF"
}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "id": "uuid-relatorio-vazio",
  "status": "CONCLUIDO",
  "aviso": "Nenhum dado encontrado no periodo",
  "metricas": {
    "total_atos": 0,
    "total_uploads": 0
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado (relatorio vazio e valido)
- [ ] Aviso de dados vazios
- [ ] Relatorio gerado com secoes vazias

---

### TC-BE-16 - Gerar relatorio de outro tenant (cross-tenant)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-USER-01, MT-ATIVIDADES-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Dados existem no Tenant B

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token-tenant-a}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-30",
  "data_fim": "2025-11-30",
  "formato": "PDF"
}
```

#### Verificacao Adicional

Query deve incluir filtro de tenant:

```sql
SELECT * FROM atividades
WHERE tenant_id = 'tenant-a-id'
  AND data >= '2025-11-30'
  AND data <= '2025-11-30'
```

#### Criterios de Aprovacao
- [ ] Apenas dados do Tenant A retornados
- [ ] Nenhum dado do Tenant B incluido
- [ ] Query sempre filtra por tenant_id

---

### TC-BE-17 - Formato de relatorio nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-27 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Baixa |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-30",
  "data_fim": "2025-11-30",
  "formato": "DOCX"
}
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "validation_error",
  "message": "Formato nao suportado: DOCX",
  "formatos_validos": ["PDF", "EXCEL", "HTML", "CSV"]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Lista de formatos validos fornecida

---

### TC-BE-18 - Relatorio grande em background

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-26, CN-BE-43 |
| **Massa** | MT-USER-01, MT-ATIVIDADES-LARGE |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Dados muito grandes (>100k registros)

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2024-01-01",
  "data_fim": "2024-12-31",
  "formato": "EXCEL"
}
```

#### Response Esperado

```http
HTTP/1.1 202 Accepted

{
  "id": "uuid-relatorio-large",
  "status": "PROCESSANDO",
  "mensagem": "Relatorio sera gerado em background. Voce sera notificado quando estiver pronto.",
  "status_url": "/api/relatorios/status/uuid-relatorio-large"
}
```

#### Verificar Status

```http
GET /api/relatorios/status/uuid-relatorio-large
Authorization: Bearer {token}
```

```json
{
  "id": "uuid-relatorio-large",
  "status": "CONCLUIDO",
  "progresso": 100,
  "download_url": "/api/relatorios/download/uuid-relatorio-large"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 202 retornado inicialmente
- [ ] Processamento em background
- [ ] Status consultavel
- [ ] Notificacao quando concluir

---

## Testes de Dashboard e Metricas (UC03)

### TC-BE-19 - Obter metricas do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/relatorios/dashboard/metricas
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "kpis": {
    "atos_hoje": {
      "valor": 45,
      "comparativo": "+12%",
      "vs": "ontem"
    },
    "usuarios_online": {
      "valor": 3,
      "comparativo": "=",
      "vs": "media"
    },
    "uploads_hoje": {
      "valor": 123,
      "comparativo": "-5%",
      "vs": "ontem"
    },
    "erros_24h": {
      "valor": 2,
      "comparativo": "-50%",
      "vs": "media"
    },
    "storage_usado": {
      "valor": "45.2 GB",
      "percentual": 75,
      "limite": "60 GB"
    }
  },
  "data_referencia": "2025-12-01",
  "cache": {
    "gerado_em": "2025-12-01T10:00:00Z",
    "expira_em": "2025-12-01T10:05:00Z"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] KPIs calculados corretamente
- [ ] Apenas dados do tenant
- [ ] Tempo de resposta < 1s
- [ ] Cache funcionando (se aplicavel)

---

### TC-BE-20 - Obter dados de tendencia

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/relatorios/dashboard/tendencia?periodo=7d&metrica=atos
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "metrica": "atos",
  "periodo": "7d",
  "pontos": [
    { "data": "2025-11-25", "valor": 38 },
    { "data": "2025-11-26", "valor": 42 },
    { "data": "2025-11-27", "valor": 45 },
    { "data": "2025-11-28", "valor": 40 },
    { "data": "2025-11-29", "valor": 48 },
    { "data": "2025-11-30", "valor": 50 },
    { "data": "2025-12-01", "valor": 45 }
  ],
  "estatisticas": {
    "media": 44,
    "maximo": 50,
    "minimo": 38,
    "tendencia": "estavel"
  }
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Pontos do grafico corretos
- [ ] Dados agrupados por dia
- [ ] Apenas dados do tenant

---

### TC-BE-21 - Obter top usuarios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-USER-01, MT-ATIVIDADES |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/relatorios/dashboard/top-usuarios?limite=10
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "periodo": "hoje",
  "usuarios": [
    {
      "usuario_id": "uuid-1",
      "nome": "Joao da Silva",
      "total_acoes": 45,
      "tipos_acao": {
        "atos": 20,
        "uploads": 15,
        "edicoes": 10
      }
    },
    {
      "usuario_id": "uuid-2",
      "nome": "Maria Santos",
      "total_acoes": 38,
      "tipos_acao": {
        "atos": 18,
        "uploads": 12,
        "edicoes": 8
      }
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Top 10 usuarios listados
- [ ] Apenas usuarios do tenant
- [ ] Ordenado por total de acoes

---

### TC-BE-22 - Cache do dashboard funciona

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-44 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | GET /dashboard/metricas | X-Cache: MISS, tempo ~800ms |
| 2 | GET /dashboard/metricas (repetir) | X-Cache: HIT, tempo ~50ms |
| 3 | Aguardar 6 minutos | Cache expira |
| 4 | GET /dashboard/metricas | X-Cache: MISS novamente |

#### Criterios de Aprovacao
- [ ] Cache ativado
- [ ] Primeira requisicao mais lenta (MISS)
- [ ] Requisicoes subsequentes rapidas (HIT)
- [ ] Cache expira conforme TTL (5 minutos)

---

### TC-BE-23 - Dashboard com cache desatualizado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Cache regenerado automaticamente
- [ ] Metricas atualizadas
- [ ] Header X-Cache indica status

---

## Testes de Envio Automatico (UC04)

### TC-BE-24 - Job automatico envia relatorio

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-CONFIG-01, MT-ATIVIDADES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Configuracao ativa
- Horario de execucao atingido
- Dados disponiveis

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Aguardar horario agendado | Job inicia automaticamente |
| 2 | Job coleta dados | Dados do tenant filtrados |
| 3 | Job gera relatorio | PDF/Excel gerado |
| 4 | Job envia email | Email enviado para destinatarios |
| 5 | Job registra envio | Log de envio salvo |
| 6 | Job agenda proximo | Proxima execucao calculada |

#### Verificacoes

- [ ] Relatorio gerado automaticamente
- [ ] Email enviado para todos os destinatarios
- [ ] Anexo presente e valido
- [ ] Registro de envio salvo no banco
- [ ] Proxima execucao agendada corretamente

---

### TC-BE-25 - Estrutura do email enviado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-CONFIG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Email Esperado

```
De: noreply@gednotarial.com.br
Para: admin@cartorio.com.br
Assunto: [GED Notarial] Relatorio de Atividade Diaria - 30/11/2025

Prezado(a),

Segue em anexo o relatorio de atividade do periodo 30/11/2025.

Resumo:
- Atos lavrados: 45
- Uploads: 123
- Usuarios ativos: 8
- Erros: 2

Para detalhes completos, consulte o anexo.

Atenciosamente,
GED Notarial

---
Este email foi gerado automaticamente.
Para alterar configuracoes, acesse o sistema.
```

#### Criterios de Aprovacao
- [ ] Assunto contem tipo e data
- [ ] Corpo com resumo executivo
- [ ] Anexo presente
- [ ] Rodape com informacoes

---

### TC-BE-26 - Falha no envio de email com retry

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-25 |
| **Massa** | MT-CONFIG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Servidor de email indisponivel (simulado)

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Job tenta enviar | Falha capturada |
| 2 | Sistema agenda retry | Tentativa 1/3 |
| 3 | Retry apos 5 minutos | Tentativa 2/3 |
| 4 | Retry apos 15 minutos | Tentativa 3/3 |
| 5 | Todas as tentativas falharam | Admin notificado |

#### Criterios de Aprovacao
- [ ] Erro capturado sem quebrar job
- [ ] Retry agendado (max 3 tentativas)
- [ ] Admin notificado apos 3 falhas
- [ ] Relatorio salvo mesmo sem envio

---

### TC-BE-27 - Listar historico de envios

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-USER-01, MT-RELATORIOS-HISTORICO |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/relatorios/historico?page=1&pageSize=20
Authorization: Bearer {token}
```

#### Response Esperado

```http
HTTP/1.1 200 OK

{
  "items": [
    {
      "id": "uuid-rel-1",
      "tipo": "ATIVIDADE_DIARIA",
      "periodo": "30/11/2025",
      "formato": "PDF",
      "tamanho_bytes": 245678,
      "gerado_por": "Sistema",
      "gerado_em": "2025-12-01T06:00:00Z",
      "status": "ENVIADO"
    },
    {
      "id": "uuid-rel-2",
      "tipo": "ACESSOS",
      "periodo": "25/11/2025 - 30/11/2025",
      "formato": "EXCEL",
      "tamanho_bytes": 189234,
      "gerado_por": "Admin",
      "gerado_em": "2025-11-30T14:30:00Z",
      "status": "CONCLUIDO"
    }
  ],
  "totalCount": 45,
  "page": 1,
  "pageSize": 20
}
```

#### Criterios de Aprovacao
- [ ] HTTP 200 retornado
- [ ] Apenas relatorios do tenant
- [ ] Ordenado por data decrescente
- [ ] Paginacao funcional

---

## Testes de Seguranca e Isolamento (UC Multiplos)

### TC-BE-28 - Isolamento multi-tenant em queries

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-34 |
| **Massa** | MT-USER-01, MT-ATIVIDADES-MULTI-TENANT |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Dados de multiplos tenants no banco
- Query logging habilitado

#### Verificacao

```sql
-- Query gerada deve SEMPRE incluir filtro de tenant
SELECT * FROM atividades
WHERE tenant_id = 'tenant-a-id'
  AND data BETWEEN '2025-11-01' AND '2025-11-30'
```

#### Criterios de Aprovacao
- [ ] Todas as queries incluem WHERE tenant_id
- [ ] Nenhum dado de outro tenant retornado
- [ ] Impossivel bypass via parametros

---

### TC-BE-29 - SQL Injection em filtros

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-USER-01, MT-SQLI-PAYLOADS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/relatorios/gerar
Authorization: Bearer {token}
Content-Type: application/json

{
  "tipo": "ATIVIDADE_DIARIA",
  "data_inicio": "2025-11-30",
  "data_fim": "2025-11-30",
  "formato": "PDF",
  "filtros": {
    "competencia_id": "1' OR '1'='1"
  }
}
```

#### Criterios de Aprovacao
- [ ] Query parametrizada previne injection
- [ ] HTTP 400 ou dados vazios
- [ ] Nenhum dado vazado
- [ ] Log de tentativa registrado

---

### TC-BE-30 - Acessar relatorio de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-30 |
| **Cenario** | CN-BE-23 |
| **Massa** | MT-USER-01, MT-RELATORIO-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Usuario do Tenant A
- Relatorio pertence ao Tenant B

#### Request

```http
GET /api/relatorios/download/{id-relatorio-tenant-b}
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Relatorio nao encontrado"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-user-tenant-a",
  "tenant_id": "tenant-a-id",
  "recurso_tipo": "relatorio",
  "recurso_id": "uuid-relatorio-tenant-b",
  "recurso_tenant_id": "tenant-b-id"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado exposto
- [ ] Log de seguranca CRITICO registrado

---

### TC-BE-31 - Rate limiting em geracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-31 |
| **Cenario** | CN-BE-38 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1-5 | POST /gerar (5x em 1 min) | HTTP 200/202 |
| 6-10 | POST /gerar (mais 5x) | HTTP 429 Too Many Requests |
| 11 | Aguardar 1 minuto | Limite resetado |
| 12 | POST /gerar | HTTP 200 OK |

#### Response 429

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 60

{
  "error": "rate_limit_exceeded",
  "message": "Limite de 5 relatorios por minuto excedido",
  "retry_after": 60
}
```

#### Criterios de Aprovacao
- [ ] Primeiras 5 requisicoes: 200/202
- [ ] Seguintes: 429
- [ ] Header Retry-After presente
- [ ] Limite reseta apos 1 minuto

---

### TC-BE-32 - RBAC em endpoints de configuracao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-32 |
| **Cenario** | CN-BE-39 |
| **Massa** | MT-USER-OPERADOR |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Verificacoes

| Endpoint | Role Operador | Esperado |
|----------|---------------|----------|
| POST /configuracoes | Sem permissao | 403 |
| PUT /configuracoes | Sem permissao | 403 |
| DELETE /configuracoes | Sem permissao | 403 |
| POST /gerar | Com permissao | 200 |
| GET /historico | Com permissao | 200 |
| GET /dashboard | Com permissao | 200 |

#### Criterios de Aprovacao
- [ ] Endpoints de config bloqueados
- [ ] Endpoints de consulta permitidos
- [ ] RBAC funcionando corretamente

---

### TC-BE-33 - Logs de auditoria registrados

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-33 |
| **Cenario** | CN-BE-40 |
| **Massa** | MT-USER-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Operacoes a Auditar

- [ ] Criacao de configuracao
- [ ] Atualizacao de configuracao
- [ ] Desativacao de configuracao
- [ ] Geracao de relatorio
- [ ] Download de relatorio
- [ ] Tentativa cross-tenant

#### Query de Verificacao

```sql
SELECT * FROM audit_logs
WHERE user_id = 'uuid-user'
  AND tenant_id = 'tenant-id'
  AND action IN ('RELATORIO_CONFIG_CREATE', 'RELATORIO_GERAR', 'RELATORIO_DOWNLOAD')
ORDER BY created_at DESC;
```

#### Criterios de Aprovacao
- [ ] Todas as operacoes criticas logadas
- [ ] Campos completos: user_id, tenant_id, action, timestamp
- [ ] Logs consultaveis para auditoria

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-USER-01, MT-CONFIG-01 | RN-052.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-USER-01, MT-CONFIGS | RN-052.1 | UC01 |
| TC-BE-09 | CN-BE-06 | MT-USER-01, MT-ATIVIDADES | RN-052.2 | UC02 |
| TC-BE-16 | CN-BE-34 | MT-USER-01, MT-ATIVIDADES-MULTI | Isolamento | UC02 |
| TC-BE-19 | CN-BE-11 | MT-USER-01, MT-ATIVIDADES | RN-052.3 | UC03 |
| TC-BE-24 | CN-BE-14 | MT-CONFIG-01, MT-ATIVIDADES | RN-052.4 | UC04 |
| TC-BE-30 | CN-BE-23 | MT-USER-01, MT-RELATORIO-TENANT-B | Isolamento | UC05 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| ... | - | - | - |

**Resumo:**
- Total: 33
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
