# Massa de Teste Frontend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**TC Relacionado:** TC-RF063-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 5 | MT-FE-MOCK-* |
| Dados de Livros | 4 | MT-FE-LIVRO-* |
| Contextos React | 1 | MT-FE-CONTEXT-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA com MSW.** Nao ha dados no banco.
> Os mocks simulam respostas do backend.

---

## Mocks de API

### MT-FE-MOCK-SUCCESS - Fechamento bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SUCCESS |
| **Endpoint** | POST /api/livros/{id}/fechar |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440100",
  "numero": 1,
  "status": "FECHADO",
  "data_encerramento": "2025-12-01T10:00:00Z",
  "motivo_fechamento": "ENCERRAMENTO_ANUAL",
  "observacao_fechamento": "Fechamento de 2024",
  "termo_encerramento_id": "550e8400-e29b-41d4-a716-446655440200"
}
```

#### Configuracao MSW

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.post('/api/livros/:id/fechar', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: req.params.id,
        status: 'FECHADO',
        data_encerramento: new Date().toISOString(),
        motivo_fechamento: req.body.motivo,
        termo_encerramento_id: '550e8400-e29b-41d4-a716-446655440200'
      })
    );
  })
];
```

---

### MT-FE-MOCK-RESUMO - Resumo de fechamento

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-RESUMO |
| **Endpoint** | GET /api/livros/{id}/resumo-fechamento |
| **Status** | 200 OK |

#### Response

```json
{
  "livro_id": "550e8400-e29b-41d4-a716-446655440100",
  "primeiro_ato": {
    "numero": 1,
    "data": "2024-01-15"
  },
  "ultimo_ato": {
    "numero": 500,
    "data": "2024-12-01"
  },
  "total_atos": 500,
  "folhas_utilizadas": 450,
  "folhas_em_branco": 50,
  "pendencias": []
}
```

---

### MT-FE-MOCK-PENDENCIAS - Erro de pendencias

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-PENDENCIAS |
| **Endpoint** | POST /api/livros/{id}/fechar |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "validation_error",
  "message": "Finalize os atos pendentes antes de fechar",
  "pendencias": {
    "atos_rascunho": [
      "550e8400-e29b-41d4-a716-446655440151",
      "550e8400-e29b-41d4-a716-446655440152"
    ]
  }
}
```

#### Configuracao MSW

```typescript
rest.post('/api/livros/:id/fechar', (req, res, ctx) => {
  return res(
    ctx.status(400),
    ctx.json({
      message: 'Finalize os atos pendentes antes de fechar',
      pendencias: {
        atos_rascunho: ['uuid-1', 'uuid-2']
      }
    })
  );
})
```

---

### MT-FE-MOCK-403 - Erro de permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-403 |
| **Endpoint** | POST /api/livros/{id}/fechar |
| **Status** | 403 Forbidden |

#### Response

```json
{
  "error": "forbidden",
  "message": "Apenas administradores podem fechar livros"
}
```

---

### MT-FE-MOCK-REABRIR - Reabertura bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-REABRIR |
| **Endpoint** | POST /api/livros/{id}/reabrir |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440101",
  "status": "ABERTO",
  "data_reabertura": "2025-12-01T11:00:00Z",
  "motivo_reabertura": "ERRO_FECHAMENTO",
  "termo_encerramento_invalidado": true
}
```

---

## Dados de Livros

### MT-FE-LIVRO-ABERTO - Livro aberto para fechar

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-LIVRO-ABERTO |
| **Tipo** | Objeto Mock |

```typescript
export const mockLivroAberto = {
  id: '550e8400-e29b-41d4-a716-446655440100',
  numero: 1,
  tipo: 'ESCRITURAS',
  competencia: 'NOTAS',
  status: 'ABERTO',
  total_folhas: 500,
  folhas_utilizadas: 450,
  total_atos: 500,
  data_abertura: '2024-01-01',
  pode_fechar: true,
  pode_reabrir: false
};
```

**Uso:** TC-FE-01, TC-FE-02, TC-FE-03

---

### MT-FE-LIVRO-FECHADO - Livro fechado

```typescript
export const mockLivroFechado = {
  id: '550e8400-e29b-41d4-a716-446655440101',
  numero: 2,
  status: 'FECHADO',
  data_encerramento: '2024-11-30',
  motivo_fechamento: 'ENCERRAMENTO_ANUAL',
  termo_encerramento_id: '550e8400-e29b-41d4-a716-446655440200',
  pode_fechar: false,
  pode_reabrir: true
};
```

**Uso:** TC-FE-07, TC-FE-11

---

### MT-FE-LIVRO-COM-PENDENCIAS - Livro com atos rascunho

```typescript
export const mockLivroComPendencias = {
  id: '550e8400-e29b-41d4-a716-446655440102',
  numero: 3,
  status: 'ABERTO',
  total_atos: 10,
  atos_rascunho: 2,
  pode_fechar: false,
  pendencias: {
    atos_rascunho: ['uuid-1', 'uuid-2']
  }
};
```

**Uso:** TC-FE-04

---

### MT-FE-LIVRO-ARQUIVADO - Livro arquivado

```typescript
export const mockLivroArquivado = {
  id: '550e8400-e29b-41d4-a716-446655440103',
  numero: 4,
  status: 'ARQUIVADO',
  data_arquivamento: '2023-12-01',
  pode_fechar: false,
  pode_reabrir: false
};
```

---

## Contexto React

### MT-FE-CONTEXT-LIVRO - Contexto de livro

```typescript
import React from 'react';

interface LivroContextValue {
  livro: {
    id: string;
    numero: number;
    status: 'ABERTO' | 'FECHADO' | 'ARQUIVADO';
    pode_fechar: boolean;
    pode_reabrir: boolean;
  } | null;
  fecharLivro: (dados: FecharLivroData) => Promise<void>;
  reabrirLivro: (dados: ReabrirLivroData) => Promise<void>;
  isLoading: boolean;
}

export const mockLivroContext: LivroContextValue = {
  livro: mockLivroAberto,
  fecharLivro: jest.fn(),
  reabrirLivro: jest.fn(),
  isLoading: false
};
```

---

## Setup de Testes

### Arquivo de Handlers MSW

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  // Resumo de fechamento
  rest.get('/api/livros/:id/resumo-fechamento', (req, res, ctx) => {
    return res(ctx.json({
      primeiro_ato: { numero: 1, data: '2024-01-15' },
      ultimo_ato: { numero: 500, data: '2024-12-01' },
      total_atos: 500,
      folhas_utilizadas: 450,
      folhas_em_branco: 50,
      pendencias: []
    }));
  }),

  // Fechar livro - Sucesso
  rest.post('/api/livros/:id/fechar', (req, res, ctx) => {
    const body = req.body as any;

    if (!body.motivo) {
      return res(ctx.status(400), ctx.json({
        message: 'Motivo obrigatorio'
      }));
    }

    return res(ctx.json({
      id: req.params.id,
      status: 'FECHADO',
      data_encerramento: new Date().toISOString(),
      motivo_fechamento: body.motivo
    }));
  }),

  // Reabrir livro
  rest.post('/api/livros/:id/reabrir', (req, res, ctx) => {
    const body = req.body as any;

    if (!body.justificativa) {
      return res(ctx.status(400), ctx.json({
        message: 'Justificativa obrigatoria'
      }));
    }

    return res(ctx.json({
      id: req.params.id,
      status: 'ABERTO',
      data_reabertura: new Date().toISOString()
    }));
  }),

  // Termo de encerramento
  rest.get('/api/termos/:id', (req, res, ctx) => {
    return res(ctx.json({
      id: req.params.id,
      livro_id: '550e8400-e29b-41d4-a716-446655440101',
      pdf_path: '/termos/termo-livro-1.pdf',
      status: 'PENDENTE_ASSINATURA'
    }));
  })
];
```

### Server MSW

```typescript
// mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### Setup de Testes

```typescript
// setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

## Fixtures

### livros.json

```json
{
  "livroAberto": {
    "id": "550e8400-e29b-41d4-a716-446655440100",
    "numero": 1,
    "status": "ABERTO",
    "total_atos": 500
  },
  "livroFechado": {
    "id": "550e8400-e29b-41d4-a716-446655440101",
    "numero": 2,
    "status": "FECHADO",
    "data_encerramento": "2024-11-30"
  }
}
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-SUCCESS | TC-FE-03 | Fechamento sucesso |
| MT-FE-MOCK-RESUMO | TC-FE-02 | Resumo |
| MT-FE-MOCK-PENDENCIAS | TC-FE-04 | Erro pendencias |
| MT-FE-LIVRO-ABERTO | TC-FE-01, TC-FE-02, TC-FE-03 | Livro aberto |
| MT-FE-LIVRO-FECHADO | TC-FE-07, TC-FE-11 | Livro fechado |
| MT-FE-LIVRO-COM-PENDENCIAS | TC-FE-04 | Validacao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
