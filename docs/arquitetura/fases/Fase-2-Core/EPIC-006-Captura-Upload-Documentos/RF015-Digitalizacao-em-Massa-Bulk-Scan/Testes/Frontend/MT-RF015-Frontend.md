# Massa de Teste Frontend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**TC Relacionado:** TC-RF015-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Mocks de API | 8 | MT-FE-MOCK-* |
| Arquivos de Teste | 4 | MT-FE-FILE-* |
| Contextos React | 1 | MT-FE-CONTEXT |

---

## Principio de Massa Frontend

> **API sempre MOCKADA.** Usamos MSW (Mock Service Worker) para simular respostas da API.
> Os dados de massa sao para configurar os mocks, nao para inserir no banco.

---

## Mocks de API

### MT-FE-MOCK-SUCCESS - Upload bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-SUCCESS |
| **Endpoint** | POST /api/bulk-upload |
| **Status** | 202 Accepted |
| **Delay** | 500ms |

#### Response

```json
{
  "job_id": "bulk-job-12345",
  "status": "QUEUED",
  "total_pages": 150,
  "livro_id": "550e8400-e29b-41d4-a716-446655440100",
  "created_at": "2025-12-01T10:00:00Z"
}
```

#### Configuracao MSW

```typescript
// mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  rest.post('/api/bulk-upload', async (req, res, ctx) => {
    await new Promise(r => setTimeout(r, 500));
    return res(ctx.status(202), ctx.json({
      job_id: 'bulk-job-12345',
      status: 'QUEUED',
      total_pages: 150,
      livro_id: '550e8400-e29b-41d4-a716-446655440100',
      created_at: new Date().toISOString()
    }));
  })
];
```

---

### MT-FE-MOCK-413 - Arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-413 |
| **Endpoint** | POST /api/bulk-upload |
| **Status** | 413 Payload Too Large |

#### Response

```json
{
  "error": "payload_too_large",
  "message": "Arquivo excede tamanho maximo de 500 MB",
  "max_size": 524288000,
  "file_size": 629145600,
  "suggestion": "Divida o arquivo em partes menores"
}
```

---

### MT-FE-MOCK-400 - PDF invalido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-400 |
| **Endpoint** | POST /api/bulk-upload |
| **Status** | 400 Bad Request |

#### Response

```json
{
  "error": "invalid_pdf",
  "message": "PDF corrompido ou invalido",
  "details": "Unable to read PDF structure"
}
```

---

### MT-FE-MOCK-PAGES - Listagem de paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-PAGES |
| **Endpoint** | GET /api/bulk-upload/{jobId}/pages |
| **Status** | 200 OK |

#### Response

```json
{
  "items": [
    {
      "id": "page-001",
      "ordem": 1,
      "thumbnail_url": "/storage/thumbnails/page-001.jpg",
      "status": "PENDING",
      "width": 2480,
      "height": 3508
    },
    // ... 19 more pages
  ],
  "totalCount": 100,
  "page": 1,
  "pageSize": 20,
  "totalPages": 5
}
```

#### Configuracao MSW

```typescript
rest.get('/api/bulk-upload/:jobId/pages', (req, res, ctx) => {
  const { page = 1, pageSize = 20 } = req.url.searchParams;

  const items = Array.from({ length: parseInt(pageSize) }, (_, i) => {
    const ordem = (parseInt(page) - 1) * parseInt(pageSize) + i + 1;
    return {
      id: `page-${String(ordem).padStart(3, '0')}`,
      ordem,
      thumbnail_url: `/storage/thumbnails/page-${String(ordem).padStart(3, '0')}.jpg`,
      status: 'PENDING',
      width: 2480,
      height: 3508
    };
  });

  return res(ctx.json({
    items,
    totalCount: 100,
    page: parseInt(page),
    pageSize: parseInt(pageSize),
    totalPages: 5
  }));
})
```

---

### MT-FE-MOCK-PROGRESS - Progresso do job

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-PROGRESS |
| **Endpoint** | GET /api/bulk-upload/{jobId}/status |
| **Status** | 200 OK |

#### Response (65% processado)

```json
{
  "job_id": "bulk-job-12345",
  "status": "PROCESSING",
  "progress": 65,
  "pages_processed": 65,
  "total_pages": 100,
  "estimated_time_remaining": 120,
  "created_at": "2025-12-01T10:00:00Z",
  "updated_at": "2025-12-01T10:02:30Z"
}
```

#### Configuracao MSW (Polling simulado)

```typescript
let progress = 0;

rest.get('/api/bulk-upload/:jobId/status', (req, res, ctx) => {
  progress += 10;
  if (progress > 100) progress = 100;

  const status = progress < 100 ? 'PROCESSING' : 'REVIEWING';

  return res(ctx.json({
    job_id: req.params.jobId,
    status,
    progress,
    pages_processed: progress,
    total_pages: 100,
    estimated_time_remaining: Math.max(0, (100 - progress) * 2)
  }));
})
```

---

### MT-FE-MOCK-POLLING - Progresso incremental

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-POLLING |
| **Endpoint** | GET /api/bulk-upload/{jobId}/status |
| **Status** | 200 OK |
| **Comportamento** | Progresso incrementa a cada requisicao |

**Uso:** TC-FE-15 (testar polling automatico)

---

### MT-FE-MOCK-REORDER - Reordenar paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-REORDER |
| **Endpoint** | PUT /api/bulk-upload/{jobId}/reorder |
| **Status** | 200 OK |

#### Request

```json
{
  "page_ids": ["page-003", "page-001", "page-002", "page-004"]
}
```

#### Response

```json
{
  "success": true,
  "message": "Ordem atualizada com sucesso",
  "pages_reordered": 4
}
```

---

### MT-FE-MOCK-DELETE - Excluir paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-DELETE |
| **Endpoint** | DELETE /api/bulk-upload/{jobId}/pages |
| **Status** | 200 OK |

#### Request

```json
{
  "page_ids": ["page-005", "page-010", "page-015"]
}
```

#### Response

```json
{
  "deleted": 3,
  "remaining": 97,
  "message": "3 paginas excluidas com sucesso"
}
```

---

### MT-FE-MOCK-FAILED - Job falhado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-MOCK-FAILED |
| **Endpoint** | GET /api/bulk-upload/{jobId}/status |
| **Status** | 200 OK |

#### Response

```json
{
  "job_id": "bulk-job-12345",
  "status": "FAILED",
  "progress": 42,
  "error": {
    "message": "Erro ao processar pagina 42",
    "details": "PDF page corrupted"
  },
  "created_at": "2025-12-01T10:00:00Z",
  "failed_at": "2025-12-01T10:02:30Z"
}
```

---

## Arquivos de Teste

### MT-FE-FILE-PDF - Arquivo PDF valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FILE-PDF |
| **Nome** | livro-teste.pdf |
| **Tamanho** | 2 MB |
| **Tipo** | application/pdf |

```javascript
// Criar arquivo mockado para testes
const file = new File(['PDF content'], 'livro-teste.pdf', {
  type: 'application/pdf'
});
```

---

### MT-FE-FILE-LARGE - Arquivo PDF grande

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FILE-LARGE |
| **Nome** | livro-grande.pdf |
| **Tamanho** | 600 MB (simulated) |

```javascript
const largeFile = new File(
  ['x'.repeat(600000000)],
  'livro-grande.pdf',
  { type: 'application/pdf' }
);
```

---

### MT-FE-FILE-INVALID - Arquivo invalido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FILE-INVALID |
| **Nome** | arquivo.txt |
| **Tipo** | text/plain |

```javascript
const invalidFile = new File(['texto'], 'arquivo.txt', {
  type: 'text/plain'
});
```

---

### MT-FE-FILE-LIMIT - Arquivo no limite

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-FILE-LIMIT |
| **Nome** | livro-limite.pdf |
| **Tamanho** | 500 MB (exato) |

---

## Contextos React

### MT-FE-CONTEXT - Contexto de upload

| Campo | Valor |
|-------|-------|
| **ID** | MT-FE-CONTEXT |
| **Tipo** | React Context |

```typescript
interface BulkUploadContextValue {
  currentJob: {
    id: string;
    status: string;
    progress: number;
  } | null;
  startUpload: (file: File, config: UploadConfig) => Promise<void>;
  cancelJob: (jobId: string) => Promise<void>;
  isUploading: boolean;
}

export const mockBulkUploadContext: BulkUploadContextValue = {
  currentJob: {
    id: 'bulk-job-12345',
    status: 'PROCESSING',
    progress: 65
  },
  startUpload: jest.fn(),
  cancelJob: jest.fn(),
  isUploading: false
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

// Mock File API
global.File = class MockFile {
  constructor(parts: BlobPart[], name: string, options?: FilePropertyBag) {
    return { name, size: parts.reduce((acc, p) => acc + p.toString().length, 0), type: options?.type } as any;
  }
};
```

---

### handlers.ts (Completo)

```typescript
import { rest } from 'msw';

export const handlers = [
  // Upload
  rest.post('/api/bulk-upload', async (req, res, ctx) => {
    const formData = await req.formData();
    const file = formData.get('file');

    // Simular validacao de tamanho
    if (file && file.size > 524288000) {
      return res(ctx.status(413), ctx.json({
        error: 'payload_too_large',
        message: 'Arquivo excede tamanho maximo de 500 MB'
      }));
    }

    await new Promise(r => setTimeout(r, 500));
    return res(ctx.status(202), ctx.json({
      job_id: 'bulk-job-12345',
      status: 'QUEUED',
      total_pages: 150
    }));
  }),

  // Listar paginas
  rest.get('/api/bulk-upload/:jobId/pages', (req, res, ctx) => {
    // ... (codigo acima)
  }),

  // Status do job
  rest.get('/api/bulk-upload/:jobId/status', (req, res, ctx) => {
    // ... (codigo acima)
  }),

  // Reordenar
  rest.put('/api/bulk-upload/:jobId/reorder', (req, res, ctx) => {
    return res(ctx.json({ success: true, message: 'Ordem atualizada' }));
  }),

  // Excluir
  rest.delete('/api/bulk-upload/:jobId/pages', (req, res, ctx) => {
    return res(ctx.json({ deleted: 3, remaining: 97 }));
  })
];
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FE-MOCK-SUCCESS | TC-FE-03 | Upload bem-sucedido |
| MT-FE-MOCK-413 | TC-FE-04 | Arquivo muito grande |
| MT-FE-MOCK-PAGES | TC-FE-07 | Listagem de paginas |
| MT-FE-MOCK-PROGRESS | TC-FE-14 | Barra de progresso |
| MT-FE-MOCK-POLLING | TC-FE-15 | Polling automatico |
| MT-FE-FILE-PDF | TC-FE-02, TC-FE-03 | Arquivo valido |
| MT-FE-FILE-LARGE | TC-FE-04 | Arquivo grande |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
