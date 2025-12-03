# Massa de Teste Frontend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**TC Relacionado:** TC-RF072-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 12 | MT-FE-MOCK-* |
| Dados de Formulario | 4 | MT-FE-FORM-* |
| Listas Mockadas | 3 | MT-FE-LIST-* |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.

---

## Mocks de API - Livros

### MT-FE-MOCK-LIVRO-SIMPLEX - Configuracao livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIVRO-SIMPLEX |
| **Endpoint** | GET /api/livros/:id |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440101",
  "numero": 2,
  "tipo": {
    "id": "550e8400-e29b-41d4-a716-446655440010",
    "nome": "Livro A - Nascimentos",
    "codigo": "A"
  },
  "serie": {
    "id": "550e8400-e29b-41d4-a716-446655440020",
    "nome": "SEDE"
  },
  "status": "ABERTO",
  "paginacao": "SIMPLEX",
  "proxima_pagina": 4,
  "folhas_utilizadas": 3,
  "limite_folhas": 500
}
```

#### Configuracao MSW

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/livros/:id', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: '550e8400-e29b-41d4-a716-446655440101',
        paginacao: 'SIMPLEX',
        proxima_pagina: 4
      })
    );
  })
];
```

---

### MT-FE-MOCK-LIVRO-DUPLEX - Configuracao livro duplex

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LIVRO-DUPLEX |
| **Endpoint** | GET /api/livros/:id |
| **Status** | 200 OK |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440103",
  "numero": 4,
  "tipo": {
    "nome": "Livro B - Casamentos",
    "codigo": "B"
  },
  "paginacao": "DUPLEX",
  "proxima_pagina": {
    "numero": 5,
    "lado": "FRENTE",
    "folha": 3
  },
  "folhas_utilizadas": 2
}
```

#### Configuracao MSW

```typescript
rest.get('/api/livros/:id', (req, res, ctx) => {
  return res(
    ctx.json({
      id: 'livro-duplex',
      paginacao: 'DUPLEX',
      proxima_pagina: { numero: 5, lado: 'FRENTE', folha: 3 }
    })
  );
})
```

---

## Mocks de API - Upload de Paginas

### MT-FE-MOCK-UPLOAD-SUCCESS - Upload com sucesso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-UPLOAD-SUCCESS |
| **Endpoint** | POST /api/paginas |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440200",
  "numero_pagina": 4,
  "numero_folha": 4,
  "lado": "FRENTE",
  "imagem_url": "/storage/page-4.jpg",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/paginas', async (req, res, ctx) => {
  // Simular delay de upload
  await ctx.delay(1000);

  return res(
    ctx.status(201),
    ctx.json({
      id: 'new-page-id',
      numero_pagina: 4,
      numero_folha: 4,
      lado: 'FRENTE'
    })
  );
})
```

---

### MT-FE-MOCK-UPLOAD-VERSO - Upload de verso

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-UPLOAD-VERSO |
| **Endpoint** | POST /api/paginas |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440211",
  "numero_pagina": 6,
  "numero_folha": 3,
  "lado": "VERSO",
  "estado_folha": "COMPLETA",
  "imagem_url": "/storage/page-6.jpg"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/paginas', async (req, res, ctx) => {
  const body = await req.json();

  if (body.lado === 'VERSO') {
    return res(
      ctx.status(201),
      ctx.json({
        numero_pagina: 6,
        numero_folha: 3,
        lado: 'VERSO',
        estado_folha: 'COMPLETA'
      })
    );
  }
})
```

---

### MT-FE-MOCK-VERSO-BRANCO - Marcar verso em branco

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-VERSO-BRANCO |
| **Endpoint** | POST /api/paginas |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440212",
  "numero_pagina": 8,
  "numero_folha": 4,
  "lado": "VERSO",
  "verso_em_branco": true,
  "estado_folha": "VERSO_EM_BRANCO"
}
```

---

## Mocks de API - Erros

### MT-FE-MOCK-ERRO-VERSO-SIMPLEX - Erro verso em simplex

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-ERRO-VERSO-SIMPLEX |
| **Endpoint** | POST /api/paginas |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "invalid_operation",
  "message": "Livro simplex nao aceita verso",
  "field": "lado"
}
```

#### Configuracao MSW

```typescript
rest.post('/api/paginas', (req, res, ctx) => {
  return res(
    ctx.status(400),
    ctx.json({
      message: 'Livro simplex nao aceita verso'
    })
  );
})
```

---

### MT-FE-MOCK-ERRO-DUPLICADO - Numero de pagina duplicado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-ERRO-DUPLICADO |
| **Endpoint** | POST /api/paginas |
| **Status** | 409 Conflict |

#### Response

```json
{
  "error": "duplicate_page",
  "message": "Numero de pagina ja existe",
  "existing_page_id": "550e8400-e29b-41d4-a716-446655440200",
  "numero_pagina": 5
}
```

#### Configuracao MSW

```typescript
rest.post('/api/paginas', (req, res, ctx) => {
  return res(
    ctx.status(409),
    ctx.json({
      message: 'Numero de pagina ja existe',
      numero_pagina: 5
    })
  );
})
```

---

### MT-FE-MOCK-ERRO-VERSO-SEM-FRENTE - Verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-ERRO-VERSO-SEM-FRENTE |
| **Endpoint** | POST /api/paginas |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "missing_frente",
  "message": "Insira a frente primeiro",
  "numero_folha": 5
}
```

---

### MT-FE-MOCK-ERRO-LACUNA - Alerta de lacuna

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-ERRO-LACUNA |
| **Endpoint** | POST /api/paginas |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "gap_detected",
  "message": "Lacuna detectada: folha 4 faltante",
  "warning": true,
  "missing_folha": 4
}
```

---

## Mocks de API - Relatorio de Integridade

### MT-FE-MOCK-RELATORIO-LACUNAS - Relatorio com lacunas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-RELATORIO-LACUNAS |
| **Endpoint** | GET /api/livros/:id/verificar-integridade |
| **Status** | 200 OK |

#### Response

```json
{
  "status": "INCONSISTENCIAS",
  "total_paginas": 20,
  "paginas_validas": 18,
  "lacunas": [
    {
      "tipo": "PAGINA_FALTANTE",
      "numero_pagina": 4,
      "severidade": "ALTA",
      "descricao": "Pagina 4 faltante na sequencia"
    },
    {
      "tipo": "VERSO_FALTANTE",
      "numero_pagina": 10,
      "numero_folha": 5,
      "severidade": "MEDIA",
      "descricao": "Verso da folha 5 faltante"
    }
  ],
  "recomendacoes": [
    "Digitalizar pagina 4",
    "Inserir verso da folha 5 ou marcar como em branco"
  ]
}
```

#### Configuracao MSW

```typescript
rest.get('/api/livros/:id/verificar-integridade', (req, res, ctx) => {
  return res(
    ctx.json({
      status: 'INCONSISTENCIAS',
      lacunas: [
        { tipo: 'PAGINA_FALTANTE', numero: 4, severidade: 'ALTA' },
        { tipo: 'VERSO_FALTANTE', numero: 10, folha: 5, severidade: 'MEDIA' }
      ]
    })
  );
})
```

---

### MT-FE-MOCK-RELATORIO-SEM-LACUNAS - Relatorio sem lacunas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-RELATORIO-SEM-LACUNAS |
| **Endpoint** | GET /api/livros/:id/verificar-integridade |
| **Status** | 200 OK |

#### Response

```json
{
  "status": "INTEGRO",
  "total_paginas": 20,
  "paginas_validas": 20,
  "lacunas": [],
  "message": "Livro sem inconsistencias"
}
```

---

## Mocks de API - Listagens

### MT-FE-MOCK-TIMELINE-LACUNA - Timeline com lacuna

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-TIMELINE-LACUNA |
| **Endpoint** | GET /api/paginas?livro_id=:id |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "1",
      "numero_pagina": 1,
      "numero_folha": 1,
      "lado": "FRENTE",
      "imagem_url": "/storage/page-1.jpg"
    },
    {
      "id": "2",
      "numero_pagina": 2,
      "numero_folha": 1,
      "lado": "VERSO",
      "imagem_url": "/storage/page-2.jpg"
    },
    {
      "id": "3",
      "numero_pagina": 4,
      "numero_folha": 2,
      "lado": "VERSO",
      "imagem_url": "/storage/page-4.jpg"
    }
  ],
  "lacunas": [
    {
      "numero_pagina": 3,
      "tipo": "PAGINA_FALTANTE"
    }
  ],
  "totalCount": 3
}
```

#### Configuracao MSW

```typescript
rest.get('/api/paginas', (req, res, ctx) => {
  return res(
    ctx.json({
      items: [
        { numero_pagina: 1, imagem_url: '/page-1.jpg' },
        { numero_pagina: 2, imagem_url: '/page-2.jpg' },
        { numero_pagina: 4, imagem_url: '/page-4.jpg' }
      ],
      lacunas: [{ numero_pagina: 3 }]
    })
  );
})
```

---

### MT-FE-MOCK-FOLHA-PARCIAL - Folha com apenas frente

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-FOLHA-PARCIAL |
| **Endpoint** | GET /api/paginas?livro_id=:id |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "numero_folha": 5,
      "frente": {
        "numero_pagina": 9,
        "imagem_url": "/storage/page-9.jpg"
      },
      "verso": null,
      "estado": "PARCIAL"
    }
  ]
}
```

---

### MT-FE-MOCK-LISTA-INCONSISTENCIAS - Livros com inconsistencias

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-LISTA-INCONSISTENCIAS |
| **Endpoint** | GET /api/livros?tem_lacunas=true |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "1",
      "numero": 5,
      "tipo": { "nome": "Livro A" },
      "status": "ABERTO",
      "inconsistencias_count": 3,
      "ultima_lacuna": {
        "tipo": "PAGINA_FALTANTE",
        "numero": 15
      }
    }
  ],
  "totalCount": 1
}
```

---

## Mocks de API - Correcao

### MT-FE-MOCK-CORRECAO - Inserir pagina faltante

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-CORRECAO |
| **Endpoint** | POST /api/paginas |
| **Status** | 201 Created |

#### Response

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440999",
  "numero_pagina": 15,
  "numero_folha": 15,
  "lado": "FRENTE",
  "imagem_url": "/storage/page-15.jpg",
  "auditoria": {
    "acao": "CORRECAO_LACUNA",
    "usuario": "admin@cartorio.com",
    "justificativa": "Pagina encontrada no arquivo fisico",
    "timestamp": "2025-12-01T11:00:00Z"
  }
}
```

#### Configuracao MSW

```typescript
rest.post('/api/paginas', async (req, res, ctx) => {
  const body = await req.json();

  if (body.numero_pagina === 15) {
    return res(
      ctx.status(201),
      ctx.json({
        id: 'new-page',
        numero_pagina: 15,
        auditoria: {
          acao: 'CORRECAO_LACUNA',
          justificativa: body.justificativa
        }
      })
    );
  }
})
```

---

## Dados de Formulario

### MT-FE-FORM-UPLOAD-SIMPLEX - Dados de upload simplex

```typescript
export const formDataUploadSimplex = {
  livro_id: '550e8400-e29b-41d4-a716-446655440101',
  imagem: File, // Mock File object
  lado: 'FRENTE',
  numero_pagina: 4, // Calculado automaticamente
  numero_folha: 4
};
```

---

### MT-FE-FORM-UPLOAD-DUPLEX-FRENTE - Upload frente duplex

```typescript
export const formDataUploadDuplexFrente = {
  livro_id: '550e8400-e29b-41d4-a716-446655440103',
  imagem: File,
  lado: 'FRENTE',
  numero_pagina: 5,
  numero_folha: 3
};
```

---

### MT-FE-FORM-UPLOAD-DUPLEX-VERSO - Upload verso duplex

```typescript
export const formDataUploadDuplexVerso = {
  livro_id: '550e8400-e29b-41d4-a716-446655440103',
  imagem: File,
  lado: 'VERSO',
  numero_pagina: 6,
  numero_folha: 3
};
```

---

### MT-FE-FORM-CORRECAO - Dados de correcao

```typescript
export const formDataCorrecao = {
  numero_pagina: 15,
  imagem: File,
  justificativa: 'Pagina encontrada no arquivo fisico apos digitalizacao complementar',
  tipo_correcao: 'INSERIR_PAGINA'
};
```

---

## Setup MSW Completo

### handlers.ts

```typescript
import { rest } from 'msw';

export const handlers = [
  // Livros
  rest.get('/api/livros/:id', (req, res, ctx) => {
    const { id } = req.params;

    if (id === 'livro-simplex') {
      return res(
        ctx.json({
          id: 'livro-simplex',
          paginacao: 'SIMPLEX',
          proxima_pagina: 4
        })
      );
    }

    if (id === 'livro-duplex') {
      return res(
        ctx.json({
          id: 'livro-duplex',
          paginacao: 'DUPLEX',
          proxima_pagina: { numero: 5, lado: 'FRENTE', folha: 3 }
        })
      );
    }
  }),

  // Upload
  rest.post('/api/paginas', async (req, res, ctx) => {
    const body = await req.json();

    // Simular delay
    await ctx.delay(500);

    return res(
      ctx.status(201),
      ctx.json({
        id: 'new-page-id',
        numero_pagina: body.numero_pagina || 4,
        lado: body.lado || 'FRENTE'
      })
    );
  }),

  // Relatorio
  rest.get('/api/livros/:id/verificar-integridade', (req, res, ctx) => {
    return res(
      ctx.json({
        status: 'INCONSISTENCIAS',
        lacunas: [
          { tipo: 'PAGINA_FALTANTE', numero: 4, severidade: 'ALTA' }
        ]
      })
    );
  })
];
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-LIVRO-SIMPLEX | TC-FE-01 | Renderizar formulario simplex |
| MT-FE-MOCK-LIVRO-DUPLEX | TC-FE-04 | Renderizar formulario duplex |
| MT-FE-MOCK-UPLOAD-SUCCESS | TC-FE-02 | Upload com sucesso |
| MT-FE-MOCK-UPLOAD-VERSO | TC-FE-05 | Upload de verso |
| MT-FE-MOCK-VERSO-BRANCO | TC-FE-06 | Marcar verso em branco |
| MT-FE-MOCK-ERRO-VERSO-SIMPLEX | TC-FE-13 | Erro verso em simplex |
| MT-FE-MOCK-ERRO-DUPLICADO | TC-FE-14 | Erro pagina duplicada |
| MT-FE-MOCK-ERRO-VERSO-SEM-FRENTE | TC-FE-15 | Erro verso sem frente |
| MT-FE-MOCK-RELATORIO-LACUNAS | TC-FE-08, TC-FE-17 | Relatorio com lacunas |
| MT-FE-MOCK-TIMELINE-LACUNA | TC-FE-09 | Timeline com lacuna |
| MT-FE-MOCK-FOLHA-PARCIAL | TC-FE-07 | Folha parcial |
| MT-FE-MOCK-LISTA-INCONSISTENCIAS | TC-FE-10 | Filtro de inconsistencias |
| MT-FE-MOCK-CORRECAO | TC-FE-11 | Corrigir lacuna |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
