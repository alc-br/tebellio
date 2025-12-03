# Massa de Teste Frontend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**TC Relacionado:** TC-RF016-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de Livros | 4 | MT-FE-LIVRO-01 a MT-FE-LIVRO-04 |
| Mocks de Paginas | 6 | MT-FE-PAGINAS-01 a MT-FE-PAGINAS-06 |
| Mocks de API (MSW) | 10 | MT-FE-MOCK-01 a MT-FE-MOCK-10 |
| Arquivos de Teste | 5 | MT-FE-FILE-01 a MT-FE-FILE-05 |

---

## Principio

> **Todos os dados sao MOCKADOS.** Frontend nao acessa API real.
> Usamos MSW (Mock Service Worker) para simular respostas de API.

---

## Mocks de Livros

### MT-FE-LIVRO-01 - Livro SIMPLEX

```typescript
export const mockLivroSimplex = {
  id: 'livro-simplex-1',
  tenant_id: 'tenant-a',
  numero: 1,
  tipo: 'NOTAS',
  competencia: 'ESCRITURAS',
  modo_paginacao: 'SIMPLEX',
  status: 'ABERTO',
  created_at: '2024-01-01T00:00:00Z'
};
```

**Uso:** Testes de upload sem campo "face"

---

### MT-FE-LIVRO-02 - Livro DUPLEX

```typescript
export const mockLivroDuplex = {
  id: 'livro-duplex-1',
  tenant_id: 'tenant-a',
  numero: 2,
  tipo: 'NOTAS',
  competencia: 'PROCURACOES',
  modo_paginacao: 'DUPLEX',
  status: 'ABERTO',
  created_at: '2024-02-01T00:00:00Z'
};
```

**Uso:** Testes de upload com campo "face" obrigatorio

---

### MT-FE-LIVRO-03 - Livro DUPLEX com 5 folhas completas

```typescript
export const mockLivroDuplexCompleto = {
  id: 'livro-duplex-completo',
  tenant_id: 'tenant-a',
  numero: 3,
  tipo: 'NOTAS',
  modo_paginacao: 'DUPLEX',
  status: 'ABERTO',
  total_folhas: 5,
  total_paginas: 10,
  created_at: '2024-03-01T00:00:00Z'
};
```

**Uso:** Testes de visualizacao de grid agrupado

---

### MT-FE-LIVRO-04 - Livro DUPLEX com folha parcial

```typescript
export const mockLivroDuplexParcial = {
  id: 'livro-duplex-parcial',
  tenant_id: 'tenant-a',
  numero: 4,
  modo_paginacao: 'DUPLEX',
  status: 'ABERTO',
  total_folhas: 1,
  total_paginas: 1, // Apenas frente
  created_at: '2024-04-01T00:00:00Z'
};
```

**Uso:** Testes de "Marcar verso em branco"

---

## Mocks de Paginas

### MT-FE-PAGINAS-01 - Paginas SIMPLEX (3 paginas)

```typescript
export const mockPaginasSimplex = [
  {
    id: 'pag-1',
    livro_id: 'livro-simplex-1',
    numero_pagina: 1,
    folha: 1,
    face: null,
    arquivo_url: '/uploads/p1.jpg',
    thumbnail_url: '/uploads/thumbs/p1.jpg'
  },
  {
    id: 'pag-2',
    livro_id: 'livro-simplex-1',
    numero_pagina: 2,
    folha: 2,
    face: null,
    arquivo_url: '/uploads/p2.jpg',
    thumbnail_url: '/uploads/thumbs/p2.jpg'
  },
  {
    id: 'pag-3',
    livro_id: 'livro-simplex-1',
    numero_pagina: 3,
    folha: 3,
    face: null,
    arquivo_url: '/uploads/p3.jpg',
    thumbnail_url: '/uploads/thumbs/p3.jpg'
  }
];
```

---

### MT-FE-PAGINAS-02 - Folhas DUPLEX agrupadas (2 folhas)

```typescript
export const mockFolhasDuplex = [
  {
    folha: 1,
    frente: {
      id: 'pag-1',
      numero_pagina: 1,
      face: 'FRENTE',
      arquivo_url: '/uploads/l2/p1.jpg',
      thumbnail_url: '/uploads/l2/thumbs/p1.jpg'
    },
    verso: {
      id: 'pag-2',
      numero_pagina: 2,
      face: 'VERSO',
      arquivo_url: '/uploads/l2/p2.jpg',
      thumbnail_url: '/uploads/l2/thumbs/p2.jpg'
    }
  },
  {
    folha: 2,
    frente: {
      id: 'pag-3',
      numero_pagina: 3,
      face: 'FRENTE',
      arquivo_url: '/uploads/l2/p3.jpg',
      thumbnail_url: '/uploads/l2/thumbs/p3.jpg'
    },
    verso: {
      id: 'pag-4',
      numero_pagina: 4,
      face: 'VERSO',
      arquivo_url: '/uploads/l2/p4.jpg',
      thumbnail_url: '/uploads/l2/thumbs/p4.jpg'
    }
  }
];
```

---

### MT-FE-PAGINAS-03 - Folha parcial (so frente)

```typescript
export const mockFolhaParcial = {
  folha: 1,
  frente: {
    id: 'pag-1',
    numero_pagina: 1,
    face: 'FRENTE',
    arquivo_url: '/uploads/l4/p1.jpg',
    thumbnail_url: '/uploads/l4/thumbs/p1.jpg'
  },
  verso: null // Verso ausente
};
```

**Uso:** Testar botao "Marcar verso em branco"

---

### MT-FE-PAGINAS-04 - Folha com verso em branco

```typescript
export const mockFolhaVersoEmBranco = {
  folha: 1,
  frente: {
    id: 'pag-1',
    numero_pagina: 1,
    face: 'FRENTE',
    arquivo_url: '/uploads/p1.jpg'
  },
  verso: {
    id: 'pag-2',
    numero_pagina: 2,
    face: 'VERSO',
    estado: 'EM_BRANCO',
    arquivo_url: null
  }
};
```

**Uso:** Exibir indicador visual "EM_BRANCO"

---

## Mocks de API (MSW)

### MT-FE-MOCK-01 - Upload bem-sucedido

```typescript
import { rest } from 'msw';

export const uploadSuccessHandler = rest.post(
  '/api/livros/:livroId/paginas',
  async (req, res, ctx) => {
    return res(
      ctx.status(201),
      ctx.json({
        id: 'nova-pagina',
        livro_id: req.params.livroId,
        numero_pagina: 1,
        folha: 1,
        face: 'FRENTE',
        arquivo_url: '/uploads/nova.jpg'
      })
    );
  }
);
```

---

### MT-FE-MOCK-02 - Erro 400: VERSO sem FRENTE

```typescript
export const uploadErroVersoHandler = rest.post(
  '/api/livros/:livroId/paginas',
  (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'bad_request',
        message: 'Insira a frente primeiro'
      })
    );
  }
);
```

---

### MT-FE-MOCK-03 - Erro 400: FRENTE duplicada

```typescript
export const uploadErroFrenteDuplicadaHandler = rest.post(
  '/api/livros/:livroId/paginas',
  (req, res, ctx) => {
    return res(
      ctx.status(400),
      ctx.json({
        error: 'bad_request',
        message: 'Frente ja cadastrada para esta folha'
      })
    );
  }
);
```

---

### MT-FE-MOCK-04 - Upload com progresso (simulado)

```typescript
export const uploadComProgressoHandler = rest.post(
  '/api/livros/:livroId/paginas',
  async (req, res, ctx) => {
    // Simula delay de 2 segundos
    await new Promise(resolve => setTimeout(resolve, 2000));

    return res(
      ctx.status(201),
      ctx.json({
        id: 'nova-pagina',
        numero_pagina: 1
      })
    );
  }
);
```

**Uso:** Testar barra de progresso

---

### MT-FE-MOCK-05 - Listar paginas SIMPLEX

```typescript
export const listarPaginasSimplexHandler = rest.get(
  '/api/livros/:livroId/paginas',
  (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        items: mockPaginasSimplex,
        totalCount: 3,
        page: 1,
        pageSize: 20
      })
    );
  }
);
```

---

### MT-FE-MOCK-06 - Listar paginas DUPLEX (agrupadas)

```typescript
export const listarPaginasDuplexHandler = rest.get(
  '/api/livros/:livroId/paginas',
  (req, res, ctx) => {
    const agruparPorFolha = req.url.searchParams.get('agrupar_por_folha');

    if (agruparPorFolha === 'true') {
      return res(
        ctx.status(200),
        ctx.json({
          folhas: mockFolhasDuplex,
          totalCount: 2
        })
      );
    }

    return res(ctx.status(200), ctx.json({ items: [] }));
  }
);
```

---

### MT-FE-MOCK-07 - Marcar verso em branco (sucesso)

```typescript
export const marcarVersoEmBrancoHandler = rest.patch(
  '/api/livros/:livroId/paginas/folha/:folha/verso-branco',
  (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        id: 'verso-branco',
        numero_pagina: 2,
        folha: 1,
        face: 'VERSO',
        estado: 'EM_BRANCO'
      })
    );
  }
);
```

---

### MT-FE-MOCK-08 - Reordenar paginas (sucesso)

```typescript
export const reordenarPaginasHandler = rest.patch(
  '/api/livros/:livroId/paginas/reordenar',
  async (req, res, ctx) => {
    const { nova_ordem } = await req.json();

    return res(
      ctx.status(200),
      ctx.json({
        message: 'Ordem atualizada',
        nova_ordem
      })
    );
  }
);
```

---

### MT-FE-MOCK-09 - Timeout simulado

```typescript
export const uploadTimeoutHandler = rest.post(
  '/api/livros/:livroId/paginas',
  async (req, res, ctx) => {
    // Simula timeout de 30 segundos
    await new Promise(resolve => setTimeout(resolve, 30000));

    return res(ctx.status(408));
  }
);
```

---

### MT-FE-MOCK-10 - Loading state (delay 2s)

```typescript
export const listarPaginasLoadingHandler = rest.get(
  '/api/livros/:livroId/paginas',
  async (req, res, ctx) => {
    await new Promise(resolve => setTimeout(resolve, 2000));

    return res(
      ctx.status(200),
      ctx.json({ items: mockPaginasSimplex })
    );
  }
);
```

---

## Arquivos de Teste

### MT-FE-FILE-01 - Imagem JPG valida

```typescript
export const mockImagemJPG = new File(
  ['fake-image-content'],
  'pagina.jpg',
  { type: 'image/jpeg' }
);
```

---

### MT-FE-FILE-02 - Imagem PNG valida

```typescript
export const mockImagemPNG = new File(
  ['fake-image-content'],
  'pagina.png',
  { type: 'image/png' }
);
```

---

### MT-FE-FILE-03 - PDF valido

```typescript
export const mockPDF = new File(
  ['fake-pdf-content'],
  'documento.pdf',
  { type: 'application/pdf' }
);
```

---

### MT-FE-FILE-04 - Arquivo tipo invalido (.exe)

```typescript
export const mockArquivoInvalido = new File(
  ['fake-exe'],
  'malware.exe',
  { type: 'application/x-msdownload' }
);
```

**Uso:** Testar validacao de tipo

---

### MT-FE-FILE-05 - Arquivo muito grande (15MB simulado)

```typescript
// Simula arquivo de 15MB
const largeContent = new Array(15 * 1024 * 1024).fill('a').join('');

export const mockArquivoGrande = new File(
  [largeContent],
  'imagem-grande.jpg',
  { type: 'image/jpeg' }
);
```

**Uso:** Testar limite de tamanho

---

## Setup de MSW para Testes

### Configuracao Global

```typescript
// tests/mocks/server.ts
import { setupServer } from 'msw/node';
import {
  uploadSuccessHandler,
  listarPaginasSimplexHandler,
  listarPaginasDuplexHandler
} from './handlers';

export const server = setupServer(
  uploadSuccessHandler,
  listarPaginasSimplexHandler,
  listarPaginasDuplexHandler
);
```

### Setup em Jest

```typescript
// tests/setup.ts
import { server } from './mocks/server';

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-LIVRO-01 | TC-FE-05 | Livro SIMPLEX |
| MT-FE-LIVRO-02 | TC-FE-04, TC-FE-06 | Livro DUPLEX |
| MT-FE-PAGINAS-01 | TC-FE-12 | Grid SIMPLEX |
| MT-FE-PAGINAS-02 | TC-FE-13 | Grid DUPLEX agrupado |
| MT-FE-PAGINAS-03 | TC-FE-20 | Folha parcial |
| MT-FE-MOCK-02 | TC-FE-09 | Erro VERSO sem FRENTE |
| MT-FE-MOCK-03 | TC-FE-10 | Erro FRENTE duplicada |
| MT-FE-FILE-04 | TC-FE-11 | Tipo de arquivo invalido |
| MT-FE-FILE-05 | TC-FE-15 | Arquivo muito grande |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
