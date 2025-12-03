# Massa de Teste Frontend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**TC Relacionado:** TC-RF060-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 8 | MT-FE-MOCK-* |
| Dados de Formulario | 4 | MT-FE-FORM-* |
| Tipos de Teste | 3 | Tipos mockados |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.
> Os dados de massa sao para configurar os mocks, nao para inserir no banco.

---

## Mocks de API

### MT-FE-MOCK-LIST-NOTAS - Listagem competencia NOTAS

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIST-NOTAS |
| **Endpoint** | GET /api/tipos-livro?competencia=NOTAS |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "items": [
    {
      "id": "uuid-tipo-1",
      "tenant_id": "uuid-tenant-a",
      "codigo": "NOTAS",
      "nome": "Livro de Notas",
      "descricao": "Escrituras publicas",
      "competencia": "NOTAS",
      "prefixo": "NOT-",
      "paginacao": "FRENTE_VERSO",
      "status": "ATIVO",
      "livros_count": 5
    },
    {
      "id": "uuid-tipo-2",
      "codigo": "PROC",
      "nome": "Procuracoes",
      "competencia": "NOTAS",
      "status": "ATIVO",
      "livros_count": 0
    },
    {
      "id": "uuid-tipo-3",
      "codigo": "TEST",
      "nome": "Testamentos",
      "competencia": "NOTAS",
      "status": "ATIVO",
      "livros_count": 0
    },
    {
      "id": "uuid-tipo-4",
      "codigo": "ATA",
      "nome": "Atas Notariais",
      "competencia": "NOTAS",
      "status": "INATIVO",
      "livros_count": 0
    }
  ],
  "totalCount": 4,
  "page": 1,
  "pageSize": 20
}
```

#### Configuracao MSW

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/tipos-livro', (req, res, ctx) => {
    const competencia = req.url.searchParams.get('competencia');

    if (competencia === 'NOTAS') {
      return res(
        ctx.status(200),
        ctx.json({
          items: [
            {
              id: 'uuid-tipo-1',
              codigo: 'NOTAS',
              nome: 'Livro de Notas',
              competencia: 'NOTAS',
              status: 'ATIVO',
              livros_count: 5
            },
            // ... mais 3 tipos
          ],
          totalCount: 4
        })
      );
    }

    // Outros filtros...
  })
];
```

---

### MT-FE-MOCK-LIST-CIVIL - Listagem competencia CIVIL

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIST-CIVIL |
| **Endpoint** | GET /api/tipos-livro?competencia=CIVIL |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "uuid-tipo-5",
      "codigo": "A",
      "nome": "Livro A",
      "descricao": "Nascimentos",
      "competencia": "CIVIL",
      "status": "ATIVO"
    },
    {
      "id": "uuid-tipo-6",
      "codigo": "B",
      "nome": "Livro B",
      "descricao": "Casamentos",
      "competencia": "CIVIL",
      "status": "ATIVO"
    },
    {
      "id": "uuid-tipo-7",
      "codigo": "C",
      "nome": "Livro C",
      "descricao": "Obitos",
      "competencia": "CIVIL",
      "status": "ATIVO"
    }
  ],
  "totalCount": 3
}
```

---

### MT-FE-MOCK-CREATE-SUCCESS - Criacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-SUCCESS |
| **Endpoint** | POST /api/tipos-livro |
| **Status** | 201 Created |
| **Delay** | 0ms |

#### Request Esperado

```json
{
  "codigo": "NOTAS",
  "nome": "Livro de Notas",
  "descricao": "Escrituras publicas",
  "competencia": "NOTAS",
  "prefixo": "NOT-",
  "paginacao": "FRENTE_VERSO"
}
```

#### Response

```json
{
  "id": "uuid-novo-tipo",
  "tenant_id": "uuid-tenant-a",
  "codigo": "NOTAS",
  "nome": "Livro de Notas",
  "descricao": "Escrituras publicas",
  "competencia": "NOTAS",
  "prefixo": "NOT-",
  "paginacao": "FRENTE_VERSO",
  "status": "ATIVO",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/tipos-livro', async (req, res, ctx) => {
  const body = await req.json();

  return res(
    ctx.status(201),
    ctx.json({
      id: 'uuid-novo-tipo',
      tenant_id: 'uuid-tenant-a',
      ...body,
      status: 'ATIVO',
      created_at: new Date().toISOString()
    })
  );
})
```

---

### MT-FE-MOCK-CREATE-409 - Codigo duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-409 |
| **Endpoint** | POST /api/tipos-livro |
| **Status** | 409 Conflict |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "conflict",
  "message": "Codigo ja utilizado nesta competencia",
  "code": "TIPO_LIVRO_CODIGO_DUPLICADO",
  "details": {
    "codigo": "NOTAS",
    "competencia": "NOTAS"
  }
}
```

#### Configuracao MSW

```typescript
rest.post('/api/tipos-livro', async (req, res, ctx) => {
  const body = await req.json();

  if (body.codigo === 'NOTAS') {
    return res(
      ctx.status(409),
      ctx.json({
        error: 'conflict',
        message: 'Codigo ja utilizado nesta competencia',
        code: 'TIPO_LIVRO_CODIGO_DUPLICADO'
      })
    );
  }

  return res(ctx.status(201), ctx.json({ ...body }));
})
```

---

### MT-FE-MOCK-CREATE-400 - Validacao de campos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-400 |
| **Endpoint** | POST /api/tipos-livro |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "validation_error",
  "message": "Campos obrigatorios ausentes",
  "errors": [
    {
      "field": "codigo",
      "message": "Campo obrigatorio"
    },
    {
      "field": "nome",
      "message": "Campo obrigatorio"
    },
    {
      "field": "competencia",
      "message": "Campo obrigatorio"
    }
  ]
}
```

---

### MT-FE-MOCK-UPDATE-SUCCESS - Edicao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-UPDATE-SUCCESS |
| **Endpoint** | PUT /api/tipos-livro/{id} |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "uuid-tipo-1",
  "codigo": "NOTAS",
  "nome": "Livro de Notas Atualizado",
  "descricao": "Nova descricao",
  "updated_at": "2025-12-01T10:30:00Z"
}
```

---

### MT-FE-MOCK-DESATIVAR-SUCCESS - Desativacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-DESATIVAR-SUCCESS |
| **Endpoint** | PATCH /api/tipos-livro/{id}/desativar |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "uuid-tipo-1",
  "status": "INATIVO",
  "updated_at": "2025-12-01T10:00:00Z"
}
```

---

### MT-FE-MOCK-TIMEOUT - Timeout de rede

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIMEOUT |
| **Endpoint** | POST /api/tipos-livro |
| **Status** | Network Error |
| **Delay** | 30000ms |

#### Configuracao MSW

```typescript
rest.post('/api/tipos-livro', async (req, res, ctx) => {
  await new Promise(resolve => setTimeout(resolve, 30000));
  return res.networkError('Connection timed out');
})
```

---

## Dados de Formulario

### MT-FE-FORM-VALID - Dados validos completos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-VALID |
| **Tipo** | Formulario |

```typescript
export const formDataValid = {
  codigo: 'NOTAS',
  nome: 'Livro de Notas',
  descricao: 'Escrituras publicas',
  competencia: 'NOTAS',
  prefixo: 'NOT-',
  sufixo: '-2025',
  paginacao: 'FRENTE_VERSO',
  folhas_por_livro: 200,
  permite_sublivros: false,
  cor_identificacao: '#1976d2'
};
```

---

### MT-FE-FORM-MINIMAL - Dados minimos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-MINIMAL |
| **Tipo** | Formulario |

```typescript
export const formDataMinimal = {
  codigo: 'A',
  nome: 'Livro A',
  competencia: 'CIVIL',
  paginacao: 'SIMPLES'
};
```

---

### MT-FE-FORM-INVALID - Dados invalidos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-INVALID |
| **Tipo** | Formulario |

```typescript
export const formDataInvalid = {
  codigo: '', // vazio - obrigatorio
  nome: '', // vazio - obrigatorio
  descricao: 'A'.repeat(501), // > 500 caracteres
  competencia: '', // vazio - obrigatorio
  paginacao: '' // vazio - obrigatorio
};
```

---

### MT-FE-FORM-LONG - Dados com tamanhos maximos

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FORM-LONG |
| **Tipo** | Formulario |

```typescript
export const formDataLong = {
  codigo: 'ABCDEFGHIJ', // 10 caracteres (limite)
  nome: 'A'.repeat(100), // 100 caracteres (limite)
  descricao: 'A'.repeat(500), // 500 caracteres (limite)
  competencia: 'NOTAS',
  paginacao: 'SIMPLES'
};
```

---

## Tipos Mockados

### MT-FE-TIPO-SEM-LIVROS - Tipo sem livros criados

```typescript
export const tipoSemLivros = {
  id: 'uuid-tipo-novo',
  codigo: 'PROC',
  nome: 'Procuracoes',
  descricao: 'Procuracoes publicas',
  competencia: 'NOTAS',
  paginacao: 'SIMPLES',
  status: 'ATIVO',
  livros_count: 0,
  created_at: '2025-12-01T09:00:00Z'
};
```

---

### MT-FE-TIPO-COM-LIVROS - Tipo com livros (campos bloqueados)

```typescript
export const tipoComLivros = {
  id: 'uuid-tipo-1',
  codigo: 'NOTAS',
  nome: 'Livro de Notas',
  descricao: 'Escrituras publicas',
  competencia: 'NOTAS',
  prefixo: 'NOT-',
  paginacao: 'FRENTE_VERSO',
  folhas_por_livro: 200,
  status: 'ATIVO',
  livros_count: 5,
  created_at: '2024-01-01T00:00:00Z'
};
```

---

### MT-FE-TIPO-INATIVO - Tipo inativo

```typescript
export const tipoInativo = {
  id: 'uuid-tipo-4',
  codigo: 'ATA',
  nome: 'Atas Notariais',
  competencia: 'NOTAS',
  paginacao: 'SIMPLES',
  status: 'INATIVO',
  livros_count: 0
};
```

---

## Setup de Testes

### Arquivo de Setup (Jest)

```typescript
// setupTests.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

// Inicia MSW antes de todos os testes
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));

// Reseta handlers apos cada teste
afterEach(() => server.resetHandlers());

// Fecha servidor apos todos os testes
afterAll(() => server.close());
```

### Arquivo de Handlers (MSW)

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  // Listagem de tipos
  rest.get('/api/tipos-livro', (req, res, ctx) => {
    const competencia = req.url.searchParams.get('competencia');

    if (competencia === 'NOTAS') {
      return res(ctx.status(200), ctx.json({
        items: [
          { id: 'uuid-1', codigo: 'NOTAS', nome: 'Livro de Notas', competencia: 'NOTAS', status: 'ATIVO' },
          { id: 'uuid-2', codigo: 'PROC', nome: 'Procuracoes', competencia: 'NOTAS', status: 'ATIVO' },
          { id: 'uuid-3', codigo: 'TEST', nome: 'Testamentos', competencia: 'NOTAS', status: 'ATIVO' },
          { id: 'uuid-4', codigo: 'ATA', nome: 'Atas', competencia: 'NOTAS', status: 'INATIVO' }
        ],
        totalCount: 4
      }));
    }

    if (competencia === 'CIVIL') {
      return res(ctx.status(200), ctx.json({
        items: [
          { id: 'uuid-5', codigo: 'A', nome: 'Livro A', competencia: 'CIVIL', status: 'ATIVO' },
          { id: 'uuid-6', codigo: 'B', nome: 'Livro B', competencia: 'CIVIL', status: 'ATIVO' },
          { id: 'uuid-7', codigo: 'C', nome: 'Livro C', competencia: 'CIVIL', status: 'ATIVO' }
        ],
        totalCount: 3
      }));
    }

    return res(ctx.status(200), ctx.json({ items: [], totalCount: 0 }));
  }),

  // Criacao de tipo
  rest.post('/api/tipos-livro', async (req, res, ctx) => {
    const body = await req.json();

    // Simular erro de codigo duplicado
    if (body.codigo === 'NOTAS' && body.simulate_conflict) {
      return res(ctx.status(409), ctx.json({
        message: 'Codigo ja utilizado nesta competencia'
      }));
    }

    return res(ctx.status(201), ctx.json({
      id: 'uuid-novo-tipo',
      tenant_id: 'uuid-tenant-a',
      ...body,
      status: 'ATIVO',
      created_at: new Date().toISOString()
    }));
  }),

  // Edicao de tipo
  rest.put('/api/tipos-livro/:id', async (req, res, ctx) => {
    const { id } = req.params;
    const body = await req.json();

    return res(ctx.status(200), ctx.json({
      id,
      ...body,
      updated_at: new Date().toISOString()
    }));
  }),

  // Desativar tipo
  rest.patch('/api/tipos-livro/:id/desativar', (req, res, ctx) => {
    const { id } = req.params;

    return res(ctx.status(200), ctx.json({
      id,
      status: 'INATIVO',
      updated_at: new Date().toISOString()
    }));
  }),

  // Ativar tipo
  rest.patch('/api/tipos-livro/:id/ativar', (req, res, ctx) => {
    const { id } = req.params;

    return res(ctx.status(200), ctx.json({
      id,
      status: 'ATIVO',
      updated_at: new Date().toISOString()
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

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-LIST-NOTAS | TC-FE-01 | Listagem de tipos NOTAS |
| MT-FE-MOCK-LIST-CIVIL | TC-FE-02 | Filtro por competencia |
| MT-FE-MOCK-CREATE-SUCCESS | TC-FE-08 | Criacao bem-sucedida |
| MT-FE-MOCK-CREATE-409 | TC-FE-09 | Erro de codigo duplicado |
| MT-FE-MOCK-CREATE-400 | TC-FE-07 | Validacao de campos |
| MT-FE-MOCK-UPDATE-SUCCESS | TC-FE-13, TC-FE-14 | Edicao de tipo |
| MT-FE-MOCK-DESATIVAR-SUCCESS | TC-FE-17 | Desativacao de tipo |
| MT-FE-TIPO-SEM-LIVROS | TC-FE-13 | Tipo editavel |
| MT-FE-TIPO-COM-LIVROS | TC-FE-14 | Tipo com restricoes |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
