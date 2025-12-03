# Massa de Teste Frontend - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF002 - Gestao de Competencias
**TC Relacionado:** TC-RF002-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks API | 10 | MT-FE-MOCK-01 a MT-FE-MOCK-10 |
| Contextos | 2 | MT-FE-CONTEXT-01, MT-FE-CONTEXT-02 |

---

## Mocks MSW

### MT-FE-MOCK-01 - Listagem de competencias (sucesso)

```typescript
export const mockCompetenciasListagem = rest.get('/api/competencias', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      items: [
        {
          id: 'comp-1',
          tipo: 'NOTAS',
          nome: 'Tabelionato de Notas',
          status: 'ATIVO',
          configurada: true,
          livros_count: 5,
          ultimo_ato: '2025-11-30T10:00:00Z'
        },
        {
          id: 'comp-2',
          tipo: 'CIVIL',
          nome: 'Registro Civil',
          status: 'ATIVO',
          configurada: false,
          livros_count: 0,
          ultimo_ato: null
        }
      ],
      totalCount: 2
    })
  );
});
```

---

### MT-FE-MOCK-02 - Criar competencia (sucesso 201)

```typescript
export const mockCriarCompetenciaSuccess = rest.post('/api/competencias', async (req, res, ctx) => {
  const body = await req.json();
  return res(
    ctx.status(201),
    ctx.json({
      id: 'novo-id',
      ...body,
      status: 'ATIVO',
      configurada: false,
      created_at: new Date().toISOString()
    })
  );
});
```

---

### MT-FE-MOCK-03 - Erro 409 Competencia duplicada

```typescript
export const mockCriarCompetenciaDuplicada = rest.post('/api/competencias', (req, res, ctx) => {
  return res(
    ctx.status(409),
    ctx.json({
      error: 'conflict',
      message: 'Esta competencia ja existe no cartorio'
    })
  );
});
```

---

### MT-FE-MOCK-04 - Erro 400 Validacao

```typescript
export const mockCriarCompetenciaValidacao = rest.post('/api/competencias', (req, res, ctx) => {
  return res(
    ctx.status(400),
    ctx.json({
      error: 'validation_error',
      message: 'Erros de validacao',
      details: [
        { field: 'tipo', message: 'Campo obrigatorio' }
      ]
    })
  );
});
```

---

### MT-FE-MOCK-05 - Editar competencia (sucesso 200)

```typescript
export const mockEditarCompetenciaSuccess = rest.put('/api/competencias/:id', async (req, res, ctx) => {
  const { id } = req.params;
  const body = await req.json();
  return res(
    ctx.status(200),
    ctx.json({
      id,
      ...body,
      updated_at: new Date().toISOString()
    })
  );
});
```

---

### MT-FE-MOCK-06 - Desativar competencia (sucesso 200)

```typescript
export const mockDesativarSuccess = rest.patch('/api/competencias/:id/desativar', (req, res, ctx) => {
  return res(
    ctx.status(200),
    ctx.json({
      id: req.params.id,
      status: 'INATIVO',
      usuarios_afetados: 3
    })
  );
});
```

---

### MT-FE-MOCK-07 - Erro 400 Ultima competencia

```typescript
export const mockDesativarUltima = rest.patch('/api/competencias/:id/desativar', (req, res, ctx) => {
  return res(
    ctx.status(400),
    ctx.json({
      error: 'validation_error',
      message: 'Cartorio deve ter ao menos uma competencia ativa'
    })
  );
});
```

---

### MT-FE-MOCK-08 - Loading lento (delay 2s)

```typescript
export const mockLoadingSlow = rest.get('/api/competencias', async (req, res, ctx) => {
  await new Promise(r => setTimeout(r, 2000));
  return res(ctx.json({ items: [] }));
});
```

---

### MT-FE-MOCK-09 - Erro 403 Sem permissao

```typescript
export const mockSemPermissao = rest.post('/api/competencias', (req, res, ctx) => {
  return res(
    ctx.status(403),
    ctx.json({
      error: 'forbidden',
      message: 'Sem permissao para gerenciar competencias'
    })
  );
});
```

---

### MT-FE-MOCK-10 - Erro 500 Servidor

```typescript
export const mockErroServidor = rest.post('/api/competencias', (req, res, ctx) => {
  return res(
    ctx.status(500),
    ctx.json({
      error: 'internal_error',
      message: 'Erro interno do servidor'
    })
  );
});
```

---

## Contextos

### MT-FE-CONTEXT-01 - Usuario Admin

```typescript
export const mockUserAdmin = {
  id: 'user-1',
  nome: 'Admin',
  email: 'admin@cartorio.com.br',
  roles: ['Admin'],
  permissoes: {
    gestao_competencias: true
  }
};
```

---

### MT-FE-CONTEXT-02 - Usuario Operador (Sem Permissao)

```typescript
export const mockUserOperador = {
  id: 'user-2',
  nome: 'Operador',
  email: 'operador@cartorio.com.br',
  roles: ['Operador'],
  permissoes: {
    gestao_competencias: false
  }
};
```

---

## Setup dos Mocks

```typescript
// test-utils.tsx
import { setupServer } from 'msw/node';
import { rest } from 'msw';

export const server = setupServer(
  mockCompetenciasListagem,
  mockCriarCompetenciaSuccess
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
