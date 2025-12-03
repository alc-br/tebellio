# Massa de Teste Frontend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**TC Relacionado:** TC-RF070-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API - Series | 4 | MT-FE-MOCK-SERIES-* |
| Mocks de API - Livros | 3 | MT-FE-MOCK-LIVROS-* |
| Dados de Formulario | 2 | MT-FE-FORM-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW para simular respostas da API.

---

## Mocks de API - Series

### MT-FE-MOCK-SERIES-SUCCESS - Listagem de series

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/series', (req, res, ctx) => {
    const competencia = req.url.searchParams.get('competencia_id');

    return res(ctx.json({
      items: [
        {
          id: '550e8400-e29b-41d4-a716-446655440200',
          codigo: 'SEDE',
          nome: 'Serie Sede Principal',
          is_padrao: true,
          status: 'ATIVO'
        },
        {
          id: '550e8400-e29b-41d4-a716-446655440201',
          codigo: 'DISTRITO-01',
          nome: 'Serie Distrito 01',
          is_padrao: false,
          status: 'ATIVO'
        },
        {
          id: '550e8400-e29b-41d4-a716-446655440202',
          codigo: 'DISTRITO-02',
          nome: 'Serie Distrito 02',
          is_padrao: false,
          status: 'ATIVO'
        }
      ],
      totalCount: 3
    }));
  })
];
```

---

### MT-FE-MOCK-SERIES-EMPTY - Nenhuma serie disponivel

```typescript
rest.get('/api/series', (req, res, ctx) => {
  return res(ctx.json({
    items: [],
    totalCount: 0
  }));
})
```

**Uso:** Testar alerta de "sem series ativas"

---

### MT-FE-MOCK-PROXIMO-NUMERO - Sugestao de numero

```typescript
rest.get('/api/series/:id/proximo-numero', (req, res, ctx) => {
  const { id } = req.params;
  const tipo = req.url.searchParams.get('tipo_livro_id');

  return res(ctx.json({
    proximo_numero: 4,
    serie_id: id,
    tipo_livro_id: tipo,
    ultimo_numero_usado: 3
  }));
})
```

---

### MT-FE-MOCK-CREATE-LIVRO-SUCCESS - Criar livro com serie

```typescript
rest.post('/api/livros', (req, res, ctx) => {
  const body = req.body as any;

  return res(
    ctx.status(201),
    ctx.json({
      id: 'uuid-novo-livro',
      numero: body.numero,
      serie_id: body.serie_id,
      serie: {
        id: body.serie_id,
        codigo: 'SEDE',
        nome: 'Serie Sede Principal'
      },
      storage_path: '/tenant-a/CIVIL/SEDE/LIVRO_A/001/',
      created_at: new Date().toISOString()
    })
  );
})
```

---

### MT-FE-MOCK-409-DUPLICADO - Numero duplicado na serie

```typescript
rest.post('/api/livros', (req, res, ctx) => {
  return res(
    ctx.status(409),
    ctx.json({
      error: 'conflict',
      message: 'Numero ja utilizado nesta serie',
      code: 'NUMERO_DUPLICADO',
      details: {
        serie: 'SEDE',
        numero: 1,
        tipo: 'LIVRO_A'
      }
    })
  );
})
```

---

### MT-FE-MOCK-400-SERIE-INATIVA - Serie inativa

```typescript
rest.post('/api/livros', (req, res, ctx) => {
  return res(
    ctx.status(400),
    ctx.json({
      error: 'bad_request',
      message: 'Serie inativa',
      code: 'SERIE_INATIVA'
    })
  );
})
```

---

## Dados de Formulario

### MT-FE-FORM-VALID - Dados validos

```typescript
export const formDataValid = {
  numero: 1,
  tipo_livro_id: 'uuid-tipo-livro-a',
  competencia_id: 'uuid-competencia-civil',
  serie_id: '550e8400-e29b-41d4-a716-446655440200'
};
```

---

### MT-FE-FORM-SEM-SERIE - Dados sem serie

```typescript
export const formDataSemSerie = {
  numero: 1,
  tipo_livro_id: 'uuid-tipo-livro-a',
  competencia_id: 'uuid-competencia-civil',
  serie_id: null // Serie nao selecionada
};
```

---

## Setup de Testes

```typescript
// setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-SERIES-SUCCESS | TC-FE-01, TC-FE-02 | Listar series disponiveis |
| MT-FE-MOCK-SERIES-EMPTY | TC-FE-09 | Testar estado sem series |
| MT-FE-MOCK-PROXIMO-NUMERO | TC-FE-03 | Sugestao de numero |
| MT-FE-MOCK-409-DUPLICADO | TC-FE-10 | Erro de numero duplicado |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
