# Casos de Teste Frontend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**CN Relacionado:** CN-RF015-Frontend
**MT Relacionado:** MT-RF015-Frontend
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Interface de Upload | 6 | TC-FE-01 a TC-FE-06 |
| Revisao de Paginas | 7 | TC-FE-07 a TC-FE-13 |
| Acompanhamento | 4 | TC-FE-14 a TC-FE-17 |
| Tratamento de Erros | 3 | TC-FE-18 a TC-FE-20 |
| **TOTAL** | **20** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 20 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Principio de Teste Frontend

> **API sempre MOCKADA.** O frontend nao testa regras de negocio do backend.
> Testamos COMO a interface REAGE a diferentes respostas.

---

## Testes de Interface de Upload (UC01)

### TC-FE-01 - Renderizacao do formulario de upload

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-01 |
| **Cenario** | CN-FE-01 |
| **Massa** | N/A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Framework** | Jest + React Testing Library |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { render, screen } from '@testing-library/react';
import { BulkUploadForm } from './BulkUploadForm';

describe('BulkUploadForm', () => {
  it('TC-FE-01: deve renderizar formulario completo', () => {
    render(<BulkUploadForm />);

    expect(screen.getByText(/upload em massa/i)).toBeInTheDocument();
    expect(screen.getByText(/arraste o pdf ou clique/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/livro destino/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/pagina inicial/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /iniciar processamento/i })).toBeDisabled();
  });
});
```

#### Criterios de Aprovacao
- [ ] Dropzone visivel
- [ ] Select de livro visivel
- [ ] Configuracoes visiveis
- [ ] Botao desabilitado ate upload

---

### TC-FE-02 - Upload de PDF via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-02 |
| **Cenario** | CN-FE-02 |
| **Massa** | MT-FE-FILE-PDF |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import userEvent from '@testing-library/user-event';

describe('BulkUploadForm - File Upload', () => {
  it('TC-FE-02: deve aceitar PDF via drag and drop', async () => {
    const user = userEvent.setup();
    render(<BulkUploadForm />);

    const file = new File(['dummy'], 'livro.pdf', { type: 'application/pdf' });
    const dropzone = screen.getByText(/arraste o pdf/i);

    // Simular drop
    await user.upload(screen.getByLabelText(/upload/i), file);

    // Verificar arquivo aceito
    expect(screen.getByText('livro.pdf')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /remover/i })).toBeInTheDocument();
  });
});
```

---

### TC-FE-03 - Submissao com sucesso e loading

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-03 |
| **Cenario** | CN-FE-05 |
| **Massa** | MT-FE-MOCK-SUCCESS |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Framework** | Jest + MSW |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
import { rest } from 'msw';
import { setupServer } from 'msw/node';

const server = setupServer(
  rest.post('/api/bulk-upload', async (req, res, ctx) => {
    await new Promise(r => setTimeout(r, 1000));
    return res(ctx.json({ job_id: 'bulk-job-123', status: 'QUEUED' }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('BulkUploadForm - Submit', () => {
  it('TC-FE-03: deve mostrar loading e redirecionar', async () => {
    const user = userEvent.setup();
    render(<BulkUploadForm />);

    // Upload file
    const file = new File(['dummy'], 'livro.pdf', { type: 'application/pdf' });
    await user.upload(screen.getByLabelText(/upload/i), file);

    // Selecionar livro
    await user.selectOptions(screen.getByLabelText(/livro destino/i), 'livro-1');

    // Submeter
    await user.click(screen.getByRole('button', { name: /iniciar/i }));

    // Verificar loading
    expect(screen.getByRole('progressbar')).toBeInTheDocument();
    expect(screen.getByText(/enviando/i)).toBeInTheDocument();

    // Aguardar conclusao
    await waitFor(() => {
      expect(window.location.pathname).toContain('/bulk-upload/bulk-job-123');
    }, { timeout: 2000 });
  });
});
```

---

### TC-FE-04 - Erro de arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-04 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-413 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.post('/api/bulk-upload', (req, res, ctx) => {
    return res(
      ctx.status(413),
      ctx.json({
        error: 'payload_too_large',
        message: 'Arquivo excede tamanho maximo de 500 MB'
      })
    );
  })
);

describe('BulkUploadForm - Error Handling', () => {
  it('TC-FE-04: deve exibir erro para arquivo muito grande', async () => {
    const user = userEvent.setup();
    render(<BulkUploadForm />);

    // Upload e submit
    const file = new File(['x'.repeat(600000000)], 'grande.pdf', {
      type: 'application/pdf'
    });
    await user.upload(screen.getByLabelText(/upload/i), file);
    await user.selectOptions(screen.getByLabelText(/livro/i), 'livro-1');
    await user.click(screen.getByRole('button', { name: /iniciar/i }));

    // Verificar erro
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent(/excede tamanho maximo/i);
    });

    // Arquivo removido
    expect(screen.queryByText('grande.pdf')).not.toBeInTheDocument();
  });
});
```

---

## Testes de Revisao de Paginas (UC03)

### TC-FE-07 - Renderizar grid de thumbnails

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-07 |
| **Cenario** | CN-FE-06 |
| **Massa** | MT-FE-MOCK-PAGES |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.get('/api/bulk-upload/:jobId/pages', (req, res, ctx) => {
    return res(ctx.json({
      items: Array.from({ length: 20 }, (_, i) => ({
        id: `page-${i + 1}`,
        ordem: i + 1,
        thumbnail_url: `/thumbnails/page-${i + 1}.jpg`,
        status: 'PENDING'
      })),
      totalCount: 100,
      page: 1,
      pageSize: 20
    }));
  })
);

describe('PageReviewGrid', () => {
  it('TC-FE-07: deve renderizar grid com 20 thumbnails', async () => {
    render(<PageReviewGrid jobId="bulk-job-123" />);

    // Aguardar carregamento
    await waitFor(() => {
      expect(screen.getAllByRole('img')).toHaveLength(20);
    });

    // Verificar paginacao
    expect(screen.getByText(/1-20 de 100/i)).toBeInTheDocument();
  });
});
```

---

### TC-FE-08 - Reordenar paginas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-08 |
| **Cenario** | CN-FE-08 |
| **Massa** | MT-FE-MOCK-REORDER |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

### TC-FE-09 - Excluir paginas selecionadas

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-09 |
| **Cenario** | CN-FE-10 |
| **Massa** | MT-FE-MOCK-DELETE |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Testes de Acompanhamento (UC05)

### TC-FE-14 - Exibir barra de progresso

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-14 |
| **Cenario** | CN-FE-11 |
| **Massa** | MT-FE-MOCK-PROGRESS |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Codigo de Teste

```typescript
const server = setupServer(
  rest.get('/api/bulk-upload/:jobId/status', (req, res, ctx) => {
    return res(ctx.json({
      job_id: 'bulk-job-123',
      status: 'PROCESSING',
      progress: 65,
      pages_processed: 65,
      total_pages: 100,
      estimated_time_remaining: 120
    }));
  })
);

describe('ProgressMonitor', () => {
  it('TC-FE-14: deve exibir progresso corretamente', async () => {
    render(<ProgressMonitor jobId="bulk-job-123" />);

    await waitFor(() => {
      expect(screen.getByRole('progressbar')).toHaveAttribute('aria-valuenow', '65');
      expect(screen.getByText('65%')).toBeInTheDocument();
      expect(screen.getByText(/65 de 100/i)).toBeInTheDocument();
      expect(screen.getByText(/2 minutos/i)).toBeInTheDocument();
    });
  });
});
```

---

### TC-FE-15 - Polling automatico

| Campo | Valor |
|-------|-------|
| **ID** | TC-FE-15 |
| **Cenario** | CN-FE-12 |
| **Massa** | MT-FE-MOCK-POLLING |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | UC |
|---------------|---------|-------|-----|
| TC-FE-01 | CN-FE-01 | N/A | UC01 |
| TC-FE-02 | CN-FE-02 | MT-FE-FILE-PDF | UC01 |
| TC-FE-03 | CN-FE-05 | MT-FE-MOCK-SUCCESS | UC01 |
| TC-FE-04 | CN-FE-11 | MT-FE-MOCK-413 | UC01 |
| TC-FE-07 | CN-FE-06 | MT-FE-MOCK-PAGES | UC03 |
| TC-FE-14 | CN-FE-11 | MT-FE-MOCK-PROGRESS | UC05 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
