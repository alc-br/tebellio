# Massa de Teste Frontend - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF052 - Relatorios de Atividade
**TC Relacionado:** TC-RF052-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 10 | MT-FE-MOCK-* |
| Contextos React | 1 | MT-FE-CONTEXT-RELATORIO |
| Dados de Formulario | 3 | MT-FE-FORM-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA com MSW (Mock Service Worker).**
> Os dados de massa sao para configurar os mocks, nao para inserir no banco.

---

## Mocks de API

### MT-FE-MOCK-CONFIG-SUCCESS - Criar configuracao com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CONFIG-SUCCESS |
| **Endpoint** | POST /api/relatorios/configuracoes |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "uuid-config-123",
  "tipo": "ATIVIDADE_DIARIA",
  "periodicidade": "DIARIO",
  "horario": "06:00",
  "formato": "PDF",
  "destinatarios": ["admin@cartorio.com.br"],
  "ativo": true,
  "proxima_execucao": "2025-12-02T06:00:00Z",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/relatorios/configuracoes', (req, res, ctx) => {
  return res(ctx.status(201), ctx.json({
    id: 'uuid-config-123',
    ...req.body,
    proxima_execucao: '2025-12-02T06:00:00Z'
  }));
})
```

---

### MT-FE-MOCK-GERAR-SUCCESS - Gerar relatorio com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-GERAR-SUCCESS |
| **Endpoint** | POST /api/relatorios/gerar |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "uuid-relatorio-456",
  "tipo": "ATIVIDADE_DIARIA",
  "status": "CONCLUIDO",
  "formato": "PDF",
  "tamanho_bytes": 245678,
  "download_url": "/api/relatorios/download/uuid-relatorio-456",
  "metricas": {
    "total_atos": 45,
    "total_uploads": 123,
    "usuarios_ativos": 8
  }
}
```

---

### MT-FE-MOCK-GERAR-DELAY - Gerar com delay (loading state)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-GERAR-DELAY |
| **Endpoint** | POST /api/relatorios/gerar |
| **Status** | 200 OK |
| **Delay** | 2000ms |

```typescript
rest.post('/api/relatorios/gerar', async (req, res, ctx) => {
  await new Promise(r => setTimeout(r, 2000));
  return res(ctx.json({ id: 'uuid-rel', status: 'CONCLUIDO' }));
})
```

---

### MT-FE-MOCK-DASHBOARD - Metricas do dashboard

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-DASHBOARD |
| **Endpoint** | GET /api/relatorios/dashboard/metricas |
| **Status** | 200 OK |

#### Response

```json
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
      "percentual": 75
    }
  }
}
```

---

### MT-FE-MOCK-GRAFICO - Dados do grafico de tendencia

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-GRAFICO |
| **Endpoint** | GET /api/relatorios/dashboard/tendencia |
| **Status** | 200 OK |

#### Response

```json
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
  ]
}
```

---

### MT-FE-MOCK-400 - Erro de validacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-400 |
| **Endpoint** | POST /api/relatorios/configuracoes |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "validation_error",
  "message": "Email invalido: email-invalido",
  "field": "destinatarios"
}
```

---

### MT-FE-MOCK-403 - Sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-403 |
| **Endpoint** | POST /api/relatorios/configuracoes |
| **Status** | 403 Forbidden |

#### Response

```json
{
  "error": "forbidden",
  "message": "Permissao negada. Apenas administradores podem configurar relatorios."
}
```

---

### MT-FE-MOCK-EMPTY - Relatorio sem dados

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-EMPTY |
| **Endpoint** | POST /api/relatorios/gerar |
| **Status** | 200 OK |

#### Response

```json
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

---

### MT-FE-MOCK-202 - Geracao em background

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-202 |
| **Endpoint** | POST /api/relatorios/gerar |
| **Status** | 202 Accepted |

#### Response

```json
{
  "id": "uuid-relatorio-large",
  "status": "PROCESSANDO",
  "mensagem": "Relatorio sera gerado em background. Voce sera notificado quando estiver pronto.",
  "status_url": "/api/relatorios/status/uuid-relatorio-large"
}
```

---

### MT-FE-MOCK-TIMEOUT - Erro de timeout

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIMEOUT |
| **Endpoint** | GET /api/relatorios/dashboard/metricas |
| **Status** | Network Error |

```typescript
rest.get('/api/relatorios/dashboard/metricas', (req, res, ctx) => {
  return res.networkError('Connection timed out');
})
```

---

## Dados de Formulario

### MT-FE-FORM-CONFIG-VALID - Configuracao valida

```typescript
export const formConfigValid = {
  tipo: 'ATIVIDADE_DIARIA',
  periodicidade: 'DIARIO',
  horario: '06:00',
  formato: 'PDF',
  destinatarios: ['admin@cartorio.com.br'],
  ativo: true
};
```

---

### MT-FE-FORM-GERAR-VALID - Dados de geracao validos

```typescript
export const formGerarValid = {
  tipo: 'ATIVIDADE_DIARIA',
  data_inicio: '2025-11-30',
  data_fim: '2025-11-30',
  formato: 'PDF',
  parametros: {
    incluir_graficos: true,
    nivel_detalhe: 'RESUMIDO'
  }
};
```

---

### MT-FE-FORM-INVALID - Dados invalidos

```typescript
export const formInvalid = {
  tipo: 'ATIVIDADE_DIARIA',
  data_inicio: '2025-12-31',
  data_fim: '2025-12-01', // Invalido: inicio > fim
  formato: 'PDF'
};
```

---

## Setup de Testes

### Arquivo de Handlers (MSW)

```typescript
// mocks/handlers-relatorios.ts
import { rest } from 'msw';

export const relatorioHandlers = [
  // Configuracoes - Sucesso
  rest.post('/api/relatorios/configuracoes', (req, res, ctx) => {
    return res(ctx.status(201), ctx.json({
      id: 'uuid-config-123',
      mensagem: 'Configuracao salva'
    }));
  }),

  // Gerar relatorio - Sucesso
  rest.post('/api/relatorios/gerar', (req, res, ctx) => {
    return res(ctx.json({
      id: 'uuid-relatorio-456',
      status: 'CONCLUIDO',
      download_url: '/download/relatorio.pdf'
    }));
  }),

  // Dashboard metricas
  rest.get('/api/relatorios/dashboard/metricas', (req, res, ctx) => {
    return res(ctx.json({
      kpis: {
        atos_hoje: { valor: 45, comparativo: '+12%' },
        usuarios_online: { valor: 3 }
      }
    }));
  }),

  // Grafico
  rest.get('/api/relatorios/dashboard/tendencia', (req, res, ctx) => {
    return res(ctx.json({
      pontos: [
        { data: '2025-12-01', valor: 45 }
      ]
    }));
  })
];
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-CONFIG-SUCCESS | TC-FE-02 | Criacao com sucesso |
| MT-FE-MOCK-GERAR-SUCCESS | TC-FE-09 | Geracao com sucesso |
| MT-FE-MOCK-GERAR-DELAY | TC-FE-08 | Teste de loading |
| MT-FE-MOCK-DASHBOARD | TC-FE-14 | Metricas do dashboard |
| MT-FE-MOCK-GRAFICO | TC-FE-15 | Dados de grafico |
| MT-FE-MOCK-400 | TC-FE-03 | Erro de validacao |
| MT-FE-MOCK-403 | TC-FE-19 | Erro de permissao |
| MT-FE-MOCK-EMPTY | TC-FE-20 | Relatorio vazio |
| MT-FE-MOCK-202 | TC-FE-21 | Processamento async |
| MT-FE-FORM-CONFIG-VALID | TC-FE-02 | Dados de formulario |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
