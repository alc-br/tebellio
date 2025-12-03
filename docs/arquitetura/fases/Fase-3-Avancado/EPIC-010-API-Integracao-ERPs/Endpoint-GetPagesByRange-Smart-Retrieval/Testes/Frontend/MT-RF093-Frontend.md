# Massa de Teste Frontend - RF093

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF093 - Endpoint GetPagesByRange (Smart Retrieval)
**TC Relacionado:** TC-RF093-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| MSW Handlers | 10+ | MT-MSW-01 a MT-MSW-10+ |
| Props de Componente | 5+ | MT-PROPS-01 a MT-PROPS-05+ |
| Estados Mockados | 8+ | MT-STATE-01 a MT-STATE-08+ |

---

## MSW Handlers

### MT-MSW-01 - Mock de resposta com sucesso

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/endpoint-getpagesbyrange-smart-retrieval', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'mock-id-001',
        campo1: 'valor1',
        campo2: 'valor2',
        created_at: '2025-12-01T10:00:00Z'
      })
    );
  })
];
```

---

### MT-MSW-02 - Mock de resposta com erro 400

```typescript
export const errorHandlers = [
  rest.post('/api/endpoint-getpagesbyrange-smart-retrieval', (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'validation_error',
        message: 'Dados invalidos',
        errors: [
          { field: 'campo1', message: 'Campo obrigatorio' }
        ]
      })
    );
  })
];
```

---

### MT-MSW-03 - Mock com delay (teste de loading)

```typescript
export const delayedHandlers = [
  rest.get('/api/endpoint-getpagesbyrange-smart-retrieval', (req, res, ctx) => {
    return res(
      ctx.delay(1000), // 1 segundo de delay
      ctx.status(200),
      ctx.json({ data: 'teste' })
    );
  })
];
```

---

## Props de Componente

### MT-PROPS-01 - Props padrao

```typescript
export const defaultProps = {
  onSuccess: jest.fn(),
  onError: jest.fn(),
  isLoading: false,
  data: null
};
```

---

### MT-PROPS-02 - Props com dados

```typescript
export const propsWithData = {
  ...defaultProps,
  data: {
    id: 'test-id',
    campo1: 'valor1'
  }
};
```

---

## Estados Mockados

### MT-STATE-01 - Estado inicial

```typescript
export const initialState = {
  loading: false,
  data: null,
  error: null
};
```

---

### MT-STATE-02 - Estado de loading

```typescript
export const loadingState = {
  loading: true,
  data: null,
  error: null
};
```

---

### MT-STATE-03 - Estado com dados

```typescript
export const dataState = {
  loading: false,
  data: { id: '1', campo: 'valor' },
  error: null
};
```

---

### MT-STATE-04 - Estado de erro

```typescript
export const errorState = {
  loading: false,
  data: null,
  error: { message: 'Erro ao carregar dados' }
};
```

---

## Fixtures de Teste

```typescript
// fixtures/RF093.fixtures.ts

export const RF093_FIXTURES = {
  valid: {
    // Dados validos
  },
  invalid: {
    // Dados invalidos
  },
  empty: null
};
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Script automatizado |
