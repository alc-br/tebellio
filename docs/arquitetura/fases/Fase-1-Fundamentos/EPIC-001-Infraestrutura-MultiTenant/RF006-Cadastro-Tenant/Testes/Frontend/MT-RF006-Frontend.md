# Massa de Teste Frontend - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**TC Relacionado:** TC-RF006-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 12 | MT-FE-MOCK-* |
| Fixtures de Tenants | 5 | MT-FE-TENANT-* |
| Fixtures de Formulario | 4 | MT-FE-FORM-* |
| Handlers MSW | 1 | handlers.ts |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.
> Os dados de massa sao para configurar os mocks, nao para inserir no banco.

---

## Mocks de API - Listagem

### MT-FE-MOCK-EMPTY - Lista vazia

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-EMPTY |
| **Endpoint** | GET /admin/tenants |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "items": [],
  "totalCount": 0,
  "page": 1,
  "pageSize": 20
}
```

#### Configuracao MSW

```typescript
rest.get('/admin/tenants', (req, res, ctx) => {
  return res(ctx.json({
    items: [],
    totalCount: 0,
    page: 1,
    pageSize: 20
  }));
})
```

---

### MT-FE-MOCK-LIST - Lista com 5 tenants

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIST |
| **Endpoint** | GET /admin/tenants |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "items": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "cns": "CNS123",
      "razao_social": "Cartorio 1o Oficio de Notas",
      "cnpj": "12345678000101",
      "plano": "PROFESSIONAL",
      "status": "PENDING",
      "created_at": "2025-11-01T10:00:00Z"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440002",
      "cns": "CNS456",
      "razao_social": "Cartorio 2o Oficio de Notas",
      "cnpj": "98765432000199",
      "plano": "BASIC",
      "status": "ACTIVE",
      "created_at": "2025-11-05T14:30:00Z"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440003",
      "cns": "CNS789",
      "razao_social": "Cartorio de Registro Civil",
      "cnpj": "11122233000144",
      "plano": "ENTERPRISE",
      "status": "ACTIVE",
      "created_at": "2025-11-10T09:15:00Z"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440004",
      "cns": "CNS101",
      "razao_social": "Cartorio de Imoveis",
      "cnpj": "44455566000177",
      "plano": "PROFESSIONAL",
      "status": "SUSPENDED",
      "created_at": "2025-11-15T16:45:00Z"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440005",
      "cns": "CNS202",
      "razao_social": "Cartorio de Titulos e Documentos",
      "cnpj": "77788899000155",
      "plano": "BASIC",
      "status": "CANCELLED",
      "created_at": "2025-11-20T11:20:00Z"
    }
  ],
  "totalCount": 5,
  "page": 1,
  "pageSize": 20
}
```

---

### MT-FE-MOCK-FILTER-STATUS - Filtrado por status ACTIVE

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-FILTER-STATUS |
| **Endpoint** | GET /admin/tenants?status=ACTIVE |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "items": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440002",
      "cns": "CNS456",
      "razao_social": "Cartorio 2o Oficio de Notas",
      "cnpj": "98765432000199",
      "plano": "BASIC",
      "status": "ACTIVE",
      "created_at": "2025-11-05T14:30:00Z"
    },
    {
      "id": "550e8400-e29b-41d4-a716-446655440003",
      "cns": "CNS789",
      "razao_social": "Cartorio de Registro Civil",
      "cnpj": "11122233000144",
      "plano": "ENTERPRISE",
      "status": "ACTIVE",
      "created_at": "2025-11-10T09:15:00Z"
    }
  ],
  "totalCount": 2,
  "page": 1,
  "pageSize": 20
}
```

---

### MT-FE-MOCK-SEARCH - Busca por "CNS123"

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SEARCH |
| **Endpoint** | GET /admin/tenants?search=CNS123 |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "items": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "cns": "CNS123",
      "razao_social": "Cartorio 1o Oficio de Notas",
      "cnpj": "12345678000101",
      "plano": "PROFESSIONAL",
      "status": "PENDING",
      "created_at": "2025-11-01T10:00:00Z"
    }
  ],
  "totalCount": 1,
  "page": 1,
  "pageSize": 20
}
```

---

### MT-FE-MOCK-PAGINATION - Paginacao (50 registros)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-PAGINATION |
| **Endpoint** | GET /admin/tenants?page=2 |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Configuracao MSW

```typescript
rest.get('/admin/tenants', (req, res, ctx) => {
  const page = parseInt(req.url.searchParams.get('page') || '1');
  const pageSize = 20;
  const totalCount = 50;

  // Gerar 20 itens para a pagina atual
  const items = Array(pageSize).fill(null).map((_, i) => ({
    id: `550e8400-e29b-41d4-a716-4466554400${page}${i}`,
    cns: `CNS-P${page}-${i}`,
    razao_social: `Cartorio Pagina ${page} Item ${i}`,
    cnpj: `${page}${i}345678000101`,
    plano: 'BASIC',
    status: 'ACTIVE',
    created_at: new Date().toISOString()
  }));

  return res(ctx.json({
    items,
    totalCount,
    page,
    pageSize
  }));
})
```

---

## Mocks de API - Criacao

### MT-FE-MOCK-CEP - Consulta CEP

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CEP |
| **Endpoint** | GET /admin/cep/01310100 |
| **Status** | 200 OK |
| **Delay** | 300ms |

#### Response

```json
{
  "cep": "01310-100",
  "logradouro": "Avenida Paulista",
  "complemento": "ate 610 - lado par",
  "bairro": "Bela Vista",
  "cidade": "Sao Paulo",
  "uf": "SP"
}
```

#### Configuracao MSW

```typescript
rest.get('/admin/cep/:cep', async (req, res, ctx) => {
  const { cep } = req.params;

  await new Promise(r => setTimeout(r, 300)); // Simular latencia

  if (cep === '01310100' || cep === '01310-100') {
    return res(ctx.json({
      cep: '01310-100',
      logradouro: 'Avenida Paulista',
      complemento: 'ate 610 - lado par',
      bairro: 'Bela Vista',
      cidade: 'Sao Paulo',
      uf: 'SP'
    }));
  }

  // CEP nao encontrado
  return res(ctx.status(404), ctx.json({
    message: 'CEP nao encontrado'
  }));
})
```

---

### MT-FE-MOCK-CREATE-SUCCESS - Criacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-SUCCESS |
| **Endpoint** | POST /admin/tenants |
| **Status** | 201 Created |
| **Delay** | 0ms |

#### Request Esperado

```json
{
  "cnpj": "12345678000101",
  "razao_social": "Cartorio Teste",
  "nome_fantasia": "Cartorio Teste",
  "cns": "CNS123",
  "email": "teste@cartorio.com.br",
  "telefone": "11987654321",
  "cep": "01310100",
  "logradouro": "Avenida Paulista",
  "numero": "1000",
  "complemento": "Sala 100",
  "bairro": "Bela Vista",
  "cidade": "Sao Paulo",
  "uf": "SP",
  "plano": "BASIC",
  "observacoes": ""
}
```

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440099",
  "cns": "CNS123",
  "razao_social": "Cartorio Teste",
  "status": "PENDING",
  "created_at": "2025-12-01T10:00:00Z",
  "message": "Tenant criado com sucesso. Email de ativacao enviado."
}
```

---

### MT-FE-MOCK-CREATE-SLOW - Criacao com delay

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-SLOW |
| **Endpoint** | POST /admin/tenants |
| **Status** | 201 Created |
| **Delay** | 1000ms |

#### Configuracao MSW

```typescript
rest.post('/admin/tenants', async (req, res, ctx) => {
  await new Promise(r => setTimeout(r, 1000));

  return res(
    ctx.status(201),
    ctx.json({
      id: '550e8400-e29b-41d4-a716-446655440099',
      cns: 'CNS123',
      status: 'PENDING',
      message: 'Tenant criado com sucesso'
    })
  );
})
```

---

### MT-FE-MOCK-409-CNS - CNS duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-409-CNS |
| **Endpoint** | POST /admin/tenants |
| **Status** | 409 Conflict |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "conflict",
  "message": "CNS ja cadastrado na plataforma",
  "field": "cns",
  "code": "TENANT_CNS_DUPLICATE"
}
```

---

### MT-FE-MOCK-409-CNPJ - CNPJ duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-409-CNPJ |
| **Endpoint** | POST /admin/tenants |
| **Status** | 409 Conflict |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "conflict",
  "message": "CNPJ ja cadastrado na plataforma",
  "field": "cnpj",
  "code": "TENANT_CNPJ_DUPLICATE"
}
```

---

## Mocks de API - Visualizacao

### MT-FE-MOCK-TENANT-DETAIL - Detalhes do tenant

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TENANT-DETAIL |
| **Endpoint** | GET /admin/tenants/:id |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "cns": "CNS123",
  "cnpj": "12345678000101",
  "razao_social": "Cartorio 1o Oficio de Notas",
  "nome_fantasia": "Cartorio 1o Oficio",
  "email": "admin@cartorio.com.br",
  "telefone": "11987654321",
  "cep": "01310100",
  "logradouro": "Avenida Paulista",
  "numero": "1000",
  "complemento": "Sala 100",
  "bairro": "Bela Vista",
  "cidade": "Sao Paulo",
  "uf": "SP",
  "plano": "PROFESSIONAL",
  "max_storage": 500,
  "max_users": 20,
  "storage_used": 250,
  "storage_percentage": 50,
  "users_count": 10,
  "status": "PENDING",
  "observacoes": "Tenant criado para testes",
  "created_at": "2025-11-01T10:00:00Z",
  "created_by": "Super Admin",
  "updated_at": "2025-11-15T14:30:00Z",
  "updated_by": "Super Admin"
}
```

---

### MT-FE-MOCK-TENANT-WARNING - Tenant com alerta de storage

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TENANT-WARNING |
| **Endpoint** | GET /admin/tenants/:id |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440002",
  "cns": "CNS456",
  "razao_social": "Cartorio com Storage Alto",
  "plano": "PROFESSIONAL",
  "max_storage": 500,
  "max_users": 20,
  "storage_used": 425,
  "storage_percentage": 85,
  "users_count": 18,
  "status": "ACTIVE",
  "created_at": "2025-11-01T10:00:00Z"
}
```

---

### MT-FE-MOCK-TENANT-ACTIVE - Tenant ativo

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TENANT-ACTIVE |
| **Endpoint** | GET /admin/tenants/:id |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440003",
  "cns": "CNS789",
  "razao_social": "Cartorio Ativo",
  "status": "ACTIVE",
  "plano": "ENTERPRISE",
  "created_at": "2025-11-01T10:00:00Z"
}
```

---

## Mocks de API - Edicao

### MT-FE-MOCK-DOWNGRADE - Erro de downgrade

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-DOWNGRADE |
| **Endpoint** | PUT /admin/tenants/:id |
| **Status** | 400 Bad Request |
| **Delay** | 0ms |

#### Response

```json
{
  "error": "bad_request",
  "message": "Uso atual (15 usuarios) excede limite do plano BASIC (5 usuarios). Remova usuarios antes do downgrade.",
  "code": "DOWNGRADE_EXCEEDED_LIMIT"
}
```

---

### MT-FE-MOCK-UPDATE-SUCCESS - Atualizacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-UPDATE-SUCCESS |
| **Endpoint** | PUT /admin/tenants/:id |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "message": "Tenant atualizado com sucesso",
  "updated_at": "2025-12-01T15:30:00Z"
}
```

---

## Mocks de API - Ativacao

### MT-FE-MOCK-TOKEN-VALID - Token valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TOKEN-VALID |
| **Endpoint** | GET /tenants/activate/validate/:token |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Response

```json
{
  "valid": true,
  "tenant": {
    "id": "550e8400-e29b-41d4-a716-446655440001",
    "razao_social": "Cartorio 1o Oficio de Notas",
    "email": "admin@cartorio.com.br"
  }
}
```

---

### MT-FE-MOCK-ACTIVATE-SUCCESS - Ativacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-ACTIVATE-SUCCESS |
| **Endpoint** | POST /tenants/activate/:token |
| **Status** | 200 OK |
| **Delay** | 0ms |

#### Request Esperado

```json
{
  "password": "Senha@123",
  "password_confirmation": "Senha@123",
  "accept_terms": true
}
```

#### Response

```json
{
  "message": "Conta ativada com sucesso. Voce ja pode fazer login.",
  "tenant_id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440010"
}
```

---

## Fixtures de Tenants

### MT-FE-TENANT-PENDING - Tenant pendente

```typescript
export const tenantPending = {
  id: '550e8400-e29b-41d4-a716-446655440001',
  cns: 'CNS123',
  razao_social: 'Cartorio 1o Oficio de Notas',
  cnpj: '12345678000101',
  plano: 'PROFESSIONAL',
  status: 'PENDING',
  created_at: '2025-11-01T10:00:00Z'
};
```

---

### MT-FE-TENANT-ACTIVE - Tenant ativo

```typescript
export const tenantActive = {
  id: '550e8400-e29b-41d4-a716-446655440002',
  cns: 'CNS456',
  razao_social: 'Cartorio 2o Oficio de Notas',
  cnpj: '98765432000199',
  plano: 'BASIC',
  status: 'ACTIVE',
  created_at: '2025-11-05T14:30:00Z'
};
```

---

### MT-FE-TENANT-SUSPENDED - Tenant suspenso

```typescript
export const tenantSuspended = {
  id: '550e8400-e29b-41d4-a716-446655440004',
  cns: 'CNS101',
  razao_social: 'Cartorio Suspenso',
  cnpj: '44455566000177',
  plano: 'PROFESSIONAL',
  status: 'SUSPENDED',
  created_at: '2025-11-15T16:45:00Z'
};
```

---

### MT-FE-TENANT-CANCELLED - Tenant cancelado

```typescript
export const tenantCancelled = {
  id: '550e8400-e29b-41d4-a716-446655440005',
  cns: 'CNS202',
  razao_social: 'Cartorio Cancelado',
  cnpj: '77788899000155',
  plano: 'BASIC',
  status: 'CANCELLED',
  created_at: '2025-11-20T11:20:00Z'
};
```

---

### MT-FE-TENANT-ENTERPRISE - Tenant Enterprise

```typescript
export const tenantEnterprise = {
  id: '550e8400-e29b-41d4-a716-446655440003',
  cns: 'CNS789',
  razao_social: 'Cartorio Enterprise',
  cnpj: '11122233000144',
  plano: 'ENTERPRISE',
  status: 'ACTIVE',
  max_storage: null, // Ilimitado
  max_users: null, // Ilimitado
  created_at: '2025-11-10T09:15:00Z'
};
```

---

## Fixtures de Formulario

### MT-FE-FORM-VALID - Dados validos

```typescript
export const formDataValid = {
  cnpj: '12345678000101',
  razao_social: 'Cartorio Teste',
  nome_fantasia: 'Cartorio Teste',
  cns: 'CNS123',
  email: 'teste@cartorio.com.br',
  telefone: '11987654321',
  cep: '01310100',
  logradouro: 'Avenida Paulista',
  numero: '1000',
  complemento: 'Sala 100',
  bairro: 'Bela Vista',
  cidade: 'Sao Paulo',
  uf: 'SP',
  plano: 'BASIC',
  observacoes: ''
};
```

---

### MT-FE-FORM-MINIMAL - Apenas campos obrigatorios

```typescript
export const formDataMinimal = {
  cnpj: '12345678000101',
  razao_social: 'Cartorio Teste',
  cns: 'CNS123',
  email: 'teste@cartorio.com.br',
  cep: '01310100',
  logradouro: 'Avenida Paulista',
  numero: '1000',
  bairro: 'Bela Vista',
  cidade: 'Sao Paulo',
  uf: 'SP',
  plano: 'BASIC'
};
```

---

### MT-FE-FORM-INVALID-CNPJ - CNPJ invalido

```typescript
export const formDataInvalidCnpj = {
  cnpj: '12345678000100', // Digito verificador errado
  razao_social: 'Cartorio Teste',
  cns: 'CNS123',
  email: 'teste@cartorio.com.br',
  plano: 'BASIC'
};
```

---

### MT-FE-FORM-INVALID-EMAIL - Email invalido

```typescript
export const formDataInvalidEmail = {
  cnpj: '12345678000101',
  razao_social: 'Cartorio Teste',
  cns: 'CNS123',
  email: 'email-invalido', // Sem @
  plano: 'BASIC'
};
```

---

## Setup de Testes

### Arquivo handlers.ts

```typescript
// mocks/handlers.ts
import { rest } from 'msw';
import { tenantPending, tenantActive } from './fixtures';

export const handlers = [
  // Listagem
  rest.get('/admin/tenants', (req, res, ctx) => {
    const search = req.url.searchParams.get('search');
    const status = req.url.searchParams.get('status');

    let items = [tenantPending, tenantActive];

    // Filtros
    if (search) {
      items = items.filter(t =>
        t.cns.includes(search) ||
        t.razao_social.includes(search)
      );
    }

    if (status) {
      items = items.filter(t => t.status === status);
    }

    return res(ctx.json({
      items,
      totalCount: items.length,
      page: 1,
      pageSize: 20
    }));
  }),

  // Criar tenant
  rest.post('/admin/tenants', (req, res, ctx) => {
    const body = req.body as any;

    // Simular CNS duplicado
    if (body.cns === 'CNS-DUPLICADO') {
      return res(
        ctx.status(409),
        ctx.json({
          message: 'CNS ja cadastrado na plataforma',
          field: 'cns'
        })
      );
    }

    // Sucesso
    return res(
      ctx.status(201),
      ctx.json({
        id: '550e8400-e29b-41d4-a716-446655440099',
        cns: body.cns,
        status: 'PENDING',
        message: 'Tenant criado com sucesso'
      })
    );
  }),

  // Visualizar tenant
  rest.get('/admin/tenants/:id', (req, res, ctx) => {
    const { id } = req.params;

    if (id === '550e8400-e29b-41d4-a716-446655440001') {
      return res(ctx.json({
        ...tenantPending,
        max_storage: 500,
        storage_used: 250,
        storage_percentage: 50,
        users_count: 10
      }));
    }

    return res(ctx.status(404), ctx.json({
      message: 'Tenant nao encontrado'
    }));
  }),

  // Atualizar tenant
  rest.put('/admin/tenants/:id', (req, res, ctx) => {
    const body = req.body as any;

    // Simular erro de downgrade
    if (body.plano === 'BASIC' && body.users_count > 5) {
      return res(
        ctx.status(400),
        ctx.json({
          message: 'Uso atual excede limite do plano BASIC'
        })
      );
    }

    return res(ctx.json({
      id: req.params.id,
      message: 'Tenant atualizado com sucesso'
    }));
  }),

  // CEP
  rest.get('/admin/cep/:cep', async (req, res, ctx) => {
    await new Promise(r => setTimeout(r, 300));

    return res(ctx.json({
      logradouro: 'Avenida Paulista',
      bairro: 'Bela Vista',
      cidade: 'Sao Paulo',
      uf: 'SP'
    }));
  }),

  // Validar token de ativacao
  rest.get('/tenants/activate/validate/:token', (req, res, ctx) => {
    return res(ctx.json({
      valid: true,
      tenant: {
        razao_social: 'Cartorio Teste'
      }
    }));
  }),

  // Ativar tenant
  rest.post('/tenants/activate/:token', (req, res, ctx) => {
    return res(ctx.json({
      message: 'Conta ativada com sucesso'
    }));
  })
];
```

---

### Arquivo server.ts

```typescript
// mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

---

### setupTests.ts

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
| MT-FE-MOCK-EMPTY | TC-FE-01 | Lista vazia |
| MT-FE-MOCK-LIST | TC-FE-02 | Lista com dados |
| MT-FE-MOCK-FILTER-STATUS | TC-FE-03 | Filtro por status |
| MT-FE-MOCK-SEARCH | TC-FE-04 | Busca |
| MT-FE-MOCK-PAGINATION | TC-FE-05 | Paginacao |
| MT-FE-MOCK-CEP | TC-FE-08 | Busca CEP |
| MT-FE-MOCK-CREATE-SUCCESS | TC-FE-11 | Criacao bem-sucedida |
| MT-FE-MOCK-CREATE-SLOW | TC-FE-10 | Loading state |
| MT-FE-MOCK-409-CNS | TC-FE-13 | CNS duplicado |
| MT-FE-MOCK-TENANT-DETAIL | TC-FE-14, TC-FE-17 | Visualizacao |
| MT-FE-MOCK-TENANT-WARNING | TC-FE-15 | Alertas de uso |
| MT-FE-MOCK-TENANT-ACTIVE | TC-FE-16 | Tenant ativo |
| MT-FE-MOCK-DOWNGRADE | TC-FE-18 | Erro de downgrade |
| MT-FE-MOCK-UPDATE-SUCCESS | TC-FE-19 | Atualizacao |
| MT-FE-MOCK-TOKEN-VALID | TC-FE-20 | Token valido |
| MT-FE-MOCK-ACTIVATE-SUCCESS | TC-FE-22 | Ativacao |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
