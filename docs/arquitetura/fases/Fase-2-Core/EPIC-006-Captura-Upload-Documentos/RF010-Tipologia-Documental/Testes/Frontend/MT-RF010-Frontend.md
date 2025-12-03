# Massa de Teste Frontend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**TC Relacionado:** TC-RF010-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 5 | MT-FE-MOCK-* |
| Contextos React | 1 | MT-FE-CONTEXT-UPLOAD |
| Dados de Formulario | 3 | MT-FE-FORM-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA com MSW.**
> Os dados de massa sao para configurar os mocks.

---

## Mocks de API

### MT-FE-MOCK-TIPOLOGIAS - Lista de tipologias

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIPOLOGIAS |
| **Endpoint** | GET /api/tipologias |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "650e8400-e29b-41d4-a716-446655440001",
      "codigo": "ATO_NASCIMENTO",
      "nome": "Ato de Nascimento",
      "categoria": "ATO_LIVRO",
      "ativo": true
    },
    {
      "id": "650e8400-e29b-41d4-a716-446655440002",
      "codigo": "ATO_CASAMENTO",
      "nome": "Ato de Casamento",
      "categoria": "ATO_LIVRO",
      "ativo": true
    },
    {
      "id": "650e8400-e29b-41d4-a716-446655440011",
      "codigo": "DOC_IDENTIDADE",
      "nome": "Documento de Identidade",
      "categoria": "DOCUMENTO_PASTA",
      "ativo": true
    }
  ]
}
```

#### Configuracao MSW

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/tipologias', (req, res, ctx) => {
    return res(ctx.json({
      items: [
        { id: '1', codigo: 'ATO_NASCIMENTO', nome: 'Ato de Nascimento', categoria: 'ATO_LIVRO', ativo: true },
        { id: '2', codigo: 'ATO_CASAMENTO', nome: 'Ato de Casamento', categoria: 'ATO_LIVRO', ativo: true },
        { id: '11', codigo: 'DOC_IDENTIDADE', nome: 'Documento de Identidade', categoria: 'DOCUMENTO_PASTA', ativo: true }
      ]
    }));
  })
];
```

---

### MT-FE-MOCK-TIPO-METADADOS - Tipologia com metadados

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIPO-METADADOS |
| **Endpoint** | GET /api/tipologias/:id |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "650e8400-e29b-41d4-a716-446655440001",
  "codigo": "ATO_NASCIMENTO",
  "nome": "Ato de Nascimento",
  "categoria": "ATO_LIVRO",
  "metadados": [
    {
      "campo": "nome_nascido",
      "tipo": "texto",
      "obrigatorio": true,
      "descricao": "Nome completo do nascido",
      "ordem": 1
    },
    {
      "campo": "data_nascimento",
      "tipo": "data",
      "obrigatorio": true,
      "descricao": "Data de nascimento",
      "ordem": 2
    },
    {
      "campo": "nome_mae",
      "tipo": "texto",
      "obrigatorio": true,
      "descricao": "Nome completo da mae",
      "ordem": 3
    }
  ]
}
```

#### Configuracao MSW

```typescript
rest.get('/api/tipologias/:id', (req, res, ctx) => {
  const { id } = req.params;

  if (id === '1') {
    return res(ctx.json({
      id: '1',
      codigo: 'ATO_NASCIMENTO',
      nome: 'Ato de Nascimento',
      categoria: 'ATO_LIVRO',
      metadados: [
        { campo: 'nome_nascido', tipo: 'texto', obrigatorio: true, descricao: 'Nome do Nascido' },
        { campo: 'data_nascimento', tipo: 'data', obrigatorio: true, descricao: 'Data de Nascimento' },
        { campo: 'nome_mae', tipo: 'texto', obrigatorio: true, descricao: 'Nome da Mae' }
      ]
    }));
  }

  return res(ctx.status(404));
})
```

---

### MT-FE-MOCK-SELECT - Metadado Select

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SELECT |
| **Tipo** | Metadado Select |

#### Response

```json
{
  "metadados": [
    {
      "campo": "estado_civil",
      "tipo": "select",
      "obrigatorio": true,
      "descricao": "Estado civil do declarante",
      "opcoes": ["Solteiro", "Casado", "Divorciado", "Viuvo"],
      "ordem": 1
    }
  ]
}
```

---

### MT-FE-MOCK-CREATE-SUCCESS - Criacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-SUCCESS |
| **Endpoint** | POST /api/tipologias |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "uuid-novo",
  "codigo": "ATO_TESTE",
  "nome": "Ato Teste",
  "categoria": "ATO_LIVRO",
  "ativo": true,
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/tipologias', async (req, res, ctx) => {
  const body = await req.json();

  return res(ctx.status(201), ctx.json({
    id: 'uuid-novo',
    ...body,
    created_at: new Date().toISOString()
  }));
})
```

---

### MT-FE-MOCK-CREATE-ERROR - Erro ao criar (codigo duplicado)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CREATE-ERROR |
| **Endpoint** | POST /api/tipologias |
| **Status** | 409 Conflict |

#### Response

```json
{
  "error": "conflict",
  "message": "Codigo de tipologia ja existe neste tenant",
  "code": "TIPOLOGIA_CODIGO_DUPLICADO"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/tipologias', async (req, res, ctx) => {
  const body = await req.json();

  if (body.codigo === 'ATO_NASCIMENTO') {
    return res(ctx.status(409), ctx.json({
      error: 'conflict',
      message: 'Codigo de tipologia ja existe neste tenant'
    }));
  }

  return res(ctx.status(201), ctx.json({ id: 'uuid-novo', ...body }));
})
```

---

## Contextos React

### MT-FE-CONTEXT-UPLOAD - Contexto de Upload

```typescript
interface UploadContextValue {
  tipologiaSelecionada: {
    id: string;
    codigo: string;
    nome: string;
    categoria: 'ATO_LIVRO' | 'DOCUMENTO_PASTA';
    metadados: Array<{
      campo: string;
      tipo: string;
      obrigatorio: boolean;
      descricao: string;
      opcoes?: string[];
    }>;
  } | null;
  selecionarTipologia: (id: string) => Promise<void>;
  metadadosValues: Record<string, any>;
  setMetadadoValue: (campo: string, valor: any) => void;
  validarMetadados: () => boolean;
}

export const mockUploadContext: UploadContextValue = {
  tipologiaSelecionada: {
    id: '1',
    codigo: 'ATO_NASCIMENTO',
    nome: 'Ato de Nascimento',
    categoria: 'ATO_LIVRO',
    metadados: [
      { campo: 'nome_nascido', tipo: 'texto', obrigatorio: true, descricao: 'Nome do Nascido' }
    ]
  },
  selecionarTipologia: jest.fn(),
  metadadosValues: {},
  setMetadadoValue: jest.fn(),
  validarMetadados: jest.fn(() => true)
};
```

---

## Dados de Formulario

### MT-FE-FORM-TIPO-VALIDO - Dados validos de tipologia

```typescript
export const formDataTipologiaValida = {
  codigo: 'ATO_TESTE',
  nome: 'Ato de Teste',
  categoria: 'ATO_LIVRO',
  descricao: 'Tipologia para testes',
  ativo: true,
  metadados: [
    {
      campo: 'campo_teste',
      tipo: 'texto',
      obrigatorio: true,
      descricao: 'Campo de teste'
    }
  ]
};
```

---

### MT-FE-FORM-TIPO-INVALIDO - Codigo vazio

```typescript
export const formDataTipologiaInvalida = {
  codigo: '',  // Invalido
  nome: 'Ato Teste',
  categoria: 'ATO_LIVRO',
  descricao: 'Teste',
  ativo: true
};
```

---

### MT-FE-FORM-METADADOS - Valores de metadados

```typescript
export const formDataMetadados = {
  nome_nascido: 'Joao da Silva',
  data_nascimento: '2025-01-15',
  nome_mae: 'Maria da Silva',
  estado_civil: 'Solteiro'
};
```

---

## Setup de Testes

### setupTests.ts

```typescript
import '@testing-library/jest-dom';
import { server } from './mocks/server';

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

### handlers.ts

```typescript
import { rest } from 'msw';

export const handlers = [
  // Lista de tipologias
  rest.get('/api/tipologias', (req, res, ctx) => {
    return res(ctx.json({
      items: [
        { id: '1', codigo: 'ATO_NASCIMENTO', nome: 'Ato de Nascimento', categoria: 'ATO_LIVRO' },
        { id: '11', codigo: 'DOC_IDENTIDADE', nome: 'Documento de Identidade', categoria: 'DOCUMENTO_PASTA' }
      ]
    }));
  }),

  // Detalhes de tipologia
  rest.get('/api/tipologias/:id', (req, res, ctx) => {
    return res(ctx.json({
      id: req.params.id,
      codigo: 'ATO_NASCIMENTO',
      nome: 'Ato de Nascimento',
      categoria: 'ATO_LIVRO',
      metadados: [
        { campo: 'nome_nascido', tipo: 'texto', obrigatorio: true }
      ]
    }));
  }),

  // Criar tipologia
  rest.post('/api/tipologias', async (req, res, ctx) => {
    const body = await req.json();
    return res(ctx.status(201), ctx.json({ id: 'uuid-novo', ...body }));
  }),

  // Livros (para atos de livro)
  rest.get('/api/livros', (req, res, ctx) => {
    return res(ctx.json({
      items: [
        { id: '1', numero: 1, status: 'ABERTO' }
      ]
    }));
  })
];
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-TIPOLOGIAS | TC-FE-01 | Listar tipologias |
| MT-FE-MOCK-TIPO-METADADOS | TC-FE-02, TC-FE-10 | Tipologia com metadados |
| MT-FE-MOCK-SELECT | TC-FE-09 | Campo select |
| MT-FE-MOCK-CREATE-SUCCESS | TC-FE-15 | Criacao bem-sucedida |
| MT-FE-MOCK-CREATE-ERROR | TC-FE-13 | Erro de codigo duplicado |
| MT-FE-CONTEXT-UPLOAD | TC-FE-01 a TC-FE-10 | Contexto de upload |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
