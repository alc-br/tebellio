# Massa de Teste Frontend - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF078 - Chave de Vinculacao (IntegrationHash)
**TC Relacionado:** TC-RF078-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de Livro | 4 | MT-LIVRO-MOCK-01 a MT-LIVRO-MOCK-04 |
| Mocks de Lista | 2 | MT-LIVROS-LIST-MOCK-01, MT-LIVROS-LIST-MOCK-02 |
| Hashes Validos | 3 | MT-HASH-VALID-01 a MT-HASH-VALID-03 |
| Hashes Invalidos | 3 | MT-HASH-INVALID-01 a MT-HASH-INVALID-03 |
| Dados de Formulario | 2 | MT-LIVRO-FORM-DATA-01, MT-LIVRO-FORM-DATA-02 |
| Respostas de Erro API | 3 | MT-ERROR-400, MT-ERROR-409, MT-ERROR-500 |

---

## Mocks de Livro

### MT-LIVRO-MOCK-01 - Livro com Hash

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-MOCK-01 |
| **UUID** | uuid-livro-01 |
| **Numero** | 001 |
| **Integration Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |
| **Tipo** | Livro A |
| **Serie** | SEDE |
| **Status** | ABERTO |

#### Mock MSW

```typescript
import { rest } from 'msw';

export const livroComHashHandler = rest.get(
  '/api/livros/uuid-livro-01',
  (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'uuid-livro-01',
        numero: '001',
        tipo: 'Livro A',
        serie: 'SEDE',
        status: 'ABERTO',
        integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234',
      })
    );
  }
);
```

---

### MT-LIVRO-MOCK-02 - Livro SEM Hash

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-MOCK-02 |
| **UUID** | uuid-livro-02 |
| **Numero** | 002 |
| **Integration Hash** | null |
| **Tipo** | Livro B |
| **Status** | ABERTO |

#### Mock MSW

```typescript
export const livroSemHashHandler = rest.get(
  '/api/livros/uuid-livro-02',
  (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'uuid-livro-02',
        numero: '002',
        tipo: 'Livro B',
        status: 'ABERTO',
        integration_hash: null,
      })
    );
  }
);
```

---

### MT-LIVRO-MOCK-03 - Response de Criacao com Hash

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-MOCK-03 |
| **Tipo** | Response POST |
| **Status** | 201 Created |

#### Mock MSW

```typescript
export const criarLivroComHashHandler = rest.post(
  '/api/livros',
  async (req, res, ctx) => {
    const body = await req.json();

    return res(
      ctx.status(201),
      ctx.json({
        id: 'uuid-novo-livro',
        numero: body.numero,
        integration_hash: body.integration_hash || null,
        status: 'ABERTO',
        created_at: new Date().toISOString(),
      })
    );
  }
);
```

---

### MT-LIVRO-MOCK-04 - Response de Atualizacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-MOCK-04 |
| **Tipo** | Response PUT |
| **Status** | 200 OK |

#### Mock MSW

```typescript
export const atualizarLivroHandler = rest.put(
  '/api/livros/:id',
  async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();

    return res(
      ctx.status(200),
      ctx.json({
        id,
        ...body,
        updated_at: new Date().toISOString(),
      })
    );
  }
);
```

---

## Mocks de Lista

### MT-LIVROS-LIST-MOCK-01 - Lista com Hashes

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVROS-LIST-MOCK-01 |
| **Quantidade** | 3 livros |
| **Descricao** | 2 com hash, 1 sem hash |

#### Mock MSW

```typescript
export const livrosListaHandler = rest.get(
  '/api/livros',
  (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        items: [
          {
            id: 'uuid-1',
            numero: '001',
            integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234',
          },
          {
            id: 'uuid-2',
            numero: '002',
            integration_hash: 'b2c3d4e5-f6a7-4890-b123-456789012345',
          },
          {
            id: 'uuid-3',
            numero: '003',
            integration_hash: null,
          },
        ],
        totalCount: 3,
        page: 1,
        pageSize: 20,
      })
    );
  }
);
```

---

### MT-LIVROS-LIST-MOCK-02 - Lista Vazia (Busca sem Resultado)

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVROS-LIST-MOCK-02 |
| **Quantidade** | 0 livros |
| **Descricao** | Nenhum resultado para busca |

#### Mock MSW

```typescript
export const livrosListaVaziaHandler = rest.get(
  '/api/livros',
  (req, res, ctx) => {
    const hash = req.url.searchParams.get('hash');

    if (hash) {
      return res(
        ctx.status(200),
        ctx.json({
          items: [],
          totalCount: 0,
          page: 1,
          pageSize: 20,
        })
      );
    }
  }
);
```

---

## Hashes Validos

### MT-HASH-VALID-01

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-VALID-01 |
| **Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de validacao positiva |

---

### MT-HASH-VALID-02

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-VALID-02 |
| **Hash** | b2c3d4e5-f6a7-4890-b123-456789012345 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de atualizacao |

---

### MT-HASH-VALID-03

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-VALID-03 |
| **Hash** | c3d4e5f6-a7b8-4901-c234-567890123456 |
| **Formato** | UUID v4 valido |
| **Uso** | Testes de busca |

---

## Hashes Invalidos

### MT-HASH-INVALID-01 - Formato Incorreto

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-01 |
| **Hash** | abc-123-invalido |
| **Formato** | Nao e UUID |
| **Uso** | Validacao client-side |
| **Resultado Esperado** | Borda vermelha, erro exibido |

---

### MT-HASH-INVALID-02 - UUID Sem Hifens

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-02 |
| **Hash** | a1b2c3d4e5f64789a012345678901234 |
| **Formato** | UUID sem hifens |
| **Uso** | Validacao de formato |
| **Resultado Esperado** | Erro "Formato invalido. Use UUID v4" |

---

### MT-HASH-INVALID-03 - String Vazia

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-INVALID-03 |
| **Hash** | "" (vazio) |
| **Formato** | String vazia |
| **Uso** | Campo opcional vazio |
| **Resultado Esperado** | Aceito como NULL |

---

## Dados de Formulario

### MT-LIVRO-FORM-DATA-01 - Formulario Completo com Hash

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-FORM-DATA-01 |
| **Numero** | 001 |
| **Tipo Livro ID** | uuid-tipo-01 |
| **Serie ID** | uuid-serie-01 |
| **Integration Hash** | a1b2c3d4-e5f6-4789-a012-345678901234 |

#### Objeto de Teste

```typescript
export const formDataComHash = {
  numero: '001',
  tipo_livro_id: 'uuid-tipo-01',
  serie_id: 'uuid-serie-01',
  integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234',
};
```

---

### MT-LIVRO-FORM-DATA-02 - Formulario SEM Hash

| Campo | Valor |
|-------|-------|
| **ID** | MT-LIVRO-FORM-DATA-02 |
| **Numero** | 002 |
| **Tipo Livro ID** | uuid-tipo-02 |
| **Serie ID** | uuid-serie-02 |
| **Integration Hash** | (vazio) |

#### Objeto de Teste

```typescript
export const formDataSemHash = {
  numero: '002',
  tipo_livro_id: 'uuid-tipo-02',
  serie_id: 'uuid-serie-02',
  // integration_hash omitido
};
```

---

## Respostas de Erro API

### MT-ERROR-400 - Hash Invalido

| Campo | Valor |
|-------|-------|
| **ID** | MT-ERROR-400 |
| **Status** | 400 Bad Request |
| **Mensagem** | "Formato de hash invalido" |
| **Uso** | Teste de exibicao de erro |

#### Mock MSW

```typescript
export const errorHashInvalidoHandler = rest.post(
  '/api/livros',
  (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'validation_error',
        message: 'Formato de hash invalido',
        field: 'integration_hash',
      })
    );
  }
);
```

---

### MT-ERROR-409 - Hash Duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-ERROR-409 |
| **Status** | 409 Conflict |
| **Mensagem** | "Hash ja utilizado" |
| **Uso** | Teste de duplicacao |

#### Mock MSW

```typescript
export const errorHashDuplicadoHandler = rest.post(
  '/api/livros',
  (req, res, ctx) => {
    return res(
      ctx.status(409),
      ctx.json({
        error: 'conflict',
        message: 'Hash ja utilizado',
        field: 'integration_hash',
      })
    );
  }
);
```

---

### MT-ERROR-500 - Erro de Servidor

| Campo | Valor |
|-------|-------|
| **ID** | MT-ERROR-500 |
| **Status** | 500 Internal Server Error |
| **Mensagem** | "Erro ao processar requisicao" |
| **Uso** | Teste de erro generico |

#### Mock MSW

```typescript
export const errorServidorHandler = rest.get(
  '/api/livros/by-hash/:hash',
  (req, res, ctx) => {
    return res(
      ctx.status(500),
      ctx.json({
        error: 'internal_error',
        message: 'Erro ao processar requisicao',
      })
    );
  }
);
```

---

## Dados Auxiliares

### MT-HASH-WITH-SPACES - Hash com Espacos

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-WITH-SPACES |
| **Input** | " a1b2c3d4-e5f6-4789-a012-345678901234 \n" |
| **Output Esperado** | "a1b2c3d4-e5f6-4789-a012-345678901234" |
| **Uso** | Teste de trim automatico |

---

### MT-HASH-UPPERCASE - Hash em Maiusculas

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-UPPERCASE |
| **Input** | "A1B2C3D4-E5F6-4789-A012-345678901234" |
| **Output Esperado** | "a1b2c3d4-e5f6-4789-a012-345678901234" (normalizado) |
| **Uso** | Teste de normalizacao |

---

### MT-HASH-LONG - Hash Longo (Teste de Limite)

| Campo | Valor |
|-------|-------|
| **ID** | MT-HASH-LONG |
| **Input** | "a".repeat(50) |
| **Output Esperado** | Truncado em 36 caracteres |
| **Uso** | Teste de comprimento maximo |

---

## Setup de Testes

### Arquivo de Handlers MSW

```typescript
// src/mocks/handlers/livros.ts
import { rest } from 'msw';

export const livrosHandlers = [
  // GET - Detalhes
  rest.get('/api/livros/:id', (req, res, ctx) => {
    const { id } = req.params;

    if (id === 'uuid-livro-01') {
      return res(
        ctx.status(200),
        ctx.json({
          id: 'uuid-livro-01',
          numero: '001',
          integration_hash: 'a1b2c3d4-e5f6-4789-a012-345678901234',
        })
      );
    }

    if (id === 'uuid-livro-02') {
      return res(
        ctx.status(200),
        ctx.json({
          id: 'uuid-livro-02',
          numero: '002',
          integration_hash: null,
        })
      );
    }

    return res(ctx.status(404));
  }),

  // GET - Lista
  rest.get('/api/livros', (req, res, ctx) => {
    const hash = req.url.searchParams.get('hash');

    if (hash && hash !== 'a1b2c3d4-e5f6-4789-a012-345678901234') {
      return res(ctx.status(200), ctx.json({ items: [], totalCount: 0 }));
    }

    return res(
      ctx.status(200),
      ctx.json({
        items: [
          { id: 'uuid-1', numero: '001', integration_hash: 'a1b2c3d4-...' },
          { id: 'uuid-2', numero: '002', integration_hash: null },
        ],
        totalCount: 2,
      })
    );
  }),

  // POST - Criar
  rest.post('/api/livros', async (req, res, ctx) => {
    const body = await req.json();

    if (body.integration_hash === 'abc-123-invalido') {
      return res(
        ctx.status(400),
        ctx.json({ error: 'validation_error', message: 'Formato de hash invalido' })
      );
    }

    if (body.integration_hash === 'a1b2c3d4-e5f6-4789-a012-345678901234') {
      return res(
        ctx.status(409),
        ctx.json({ error: 'conflict', message: 'Hash ja utilizado' })
      );
    }

    return res(
      ctx.status(201),
      ctx.json({
        id: 'uuid-novo',
        ...body,
      })
    );
  }),
];
```

---

### Setup Global MSW

```typescript
// src/mocks/server.ts
import { setupServer } from 'msw/node';
import { livrosHandlers } from './handlers/livros';

export const server = setupServer(...livrosHandlers);
```

---

### Test Setup

```typescript
// src/setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-LIVRO-MOCK-01 | TC-FE-03 | Livro com hash para visualizacao |
| MT-LIVRO-MOCK-02 | TC-FE-08 | Livro sem hash na listagem |
| MT-LIVROS-LIST-MOCK-01 | TC-FE-08 | Lista com hashes variados |
| MT-LIVROS-LIST-MOCK-02 | TC-FE-10 | Busca sem resultados |
| MT-HASH-VALID-01 | TC-FE-05 | Validacao positiva |
| MT-HASH-INVALID-01 | TC-FE-06 | Validacao negativa |
| MT-ERROR-400 | TC-FE-06 | Erro de validacao |
| MT-ERROR-409 | TC-FE-10 | Erro de duplicacao |
| MT-HASH-WITH-SPACES | TC-FE-12 | Teste de trim |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
