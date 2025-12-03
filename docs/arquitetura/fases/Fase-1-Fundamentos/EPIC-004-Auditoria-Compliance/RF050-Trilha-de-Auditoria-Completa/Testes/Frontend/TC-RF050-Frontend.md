# Test Cases - RF050 Frontend

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF050 - Trilha de Auditoria Completa
**Framework:** Jest + React Testing Library + MSW
**Status:** Em Desenvolvimento

---

## Configuração do Ambiente

### Setup de Testes

```typescript
// tests/setup.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

// Estabelecer interceptação de API antes de todos os testes
beforeAll(() => server.listen());

// Resetar handlers após cada teste
afterEach(() => server.resetHandlers());

// Limpar após todos os testes
afterAll(() => server.close());

// Mock de matchMedia (para testes responsivos)
Object.defineProperty(window, 'matchMedia', {
  writable: true,
  value: jest.fn().mockImplementation((query) => ({
    matches: false,
    media: query,
    onchange: null,
    addListener: jest.fn(),
    removeListener: jest.fn(),
    addEventListener: jest.fn(),
    removeEventListener: jest.fn(),
    dispatchEvent: jest.fn(),
  })),
});
```

### Mock Service Worker (MSW)

```typescript
// tests/mocks/handlers.ts
import { rest } from 'msw';

export const handlers = [
  // GET audit logs
  rest.get('/api/audit-logs', (req, res, ctx) => {
    const limit = Number(req.url.searchParams.get('limit')) || 20;
    const offset = Number(req.url.searchParams.get('offset')) || 0;

    return res(
      ctx.status(200),
      ctx.json({
        data: mockAuditLogs.slice(offset, offset + limit),
        pagination: {
          total: mockAuditLogs.length,
          limit,
          offset,
          pages: Math.ceil(mockAuditLogs.length / limit),
        },
      })
    );
  }),

  // GET single audit log
  rest.get('/api/audit-logs/:id', (req, res, ctx) => {
    const { id } = req.params;
    const log = mockAuditLogs.find((l) => l.id === id);

    if (!log) {
      return res(ctx.status(404), ctx.json({ error: 'Log not found' }));
    }

    return res(ctx.status(200), ctx.json(log));
  }),
];

// tests/mocks/server.ts
import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);
```

### Mock Data

```typescript
// tests/mocks/audit-logs.mock.ts
import { AuditLog } from '@/types/audit';

export const mockAuditLogs: AuditLog[] = [
  {
    id: '550e8400-e29b-41d4-a716-446655440001',
    timestamp: '2025-12-01T10:00:00.000Z',
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user: {
      id: '789e4567-e89b-12d3-a456-426614174111',
      name: 'João Silva',
      email: 'joao@example.com',
      avatar: 'https://i.pravatar.cc/150?u=joao',
    },
    action: 'CREATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    new_values: {
      nome: 'Livro de Notas 1',
      numero: 1,
      status: 'ABERTO',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent: 'Mozilla/5.0 (Windows NT 10.0)',
    hash: 'a3c5f7e9d1b2c4a6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4',
  },
  {
    id: '550e8400-e29b-41d4-a716-446655440002',
    timestamp: '2025-12-01T11:00:00.000Z',
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user: {
      id: '789e4567-e89b-12d3-a456-426614174111',
      name: 'João Silva',
      email: 'joao@example.com',
      avatar: 'https://i.pravatar.cc/150?u=joao',
    },
    action: 'UPDATE',
    resource_type: 'livro',
    resource_id: '550e8400-e29b-41d4-a716-446655440000',
    old_values: {
      status: 'ABERTO',
    },
    new_values: {
      status: 'ENCERRADO',
    },
    status: 'SUCCESS',
    ip_address: '192.168.1.100',
    user_agent: 'Mozilla/5.0 (Windows NT 10.0)',
    hash: 'b4d6f8e0d2b4c6a8f0e2d4b6c8a0f2e4d6b8c0a2f4e6d8b0c2a4f6e8d0b2c4a6',
  },
  {
    id: '550e8400-e29b-41d4-a716-446655440003',
    timestamp: '2025-12-01T12:00:00.000Z',
    tenant_id: '123e4567-e89b-12d3-a456-426614174000',
    user: {
      id: '789e4567-e89b-12d3-a456-426614174112',
      name: 'Maria Santos',
      email: 'maria@example.com',
      avatar: 'https://i.pravatar.cc/150?u=maria',
    },
    action: 'DELETE',
    resource_type: 'ato',
    resource_id: '550e8400-e29b-41d4-a716-446655440099',
    old_values: {
      numero: 123,
      tipo: 'PORTARIA',
    },
    status: 'DENIED',
    error_message: 'Permissão negada',
    ip_address: '192.168.1.101',
    user_agent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
    hash: 'c5e7f9e1d3b5c7a9f1e3d5b7c9a1f3e5d7b9c1a3f5e7d9b1c3a5f7e9d1b3c5a7',
  },
];
```

---

## TC-FE-001: Exibir Lista de Logs de Auditoria

```typescript
// tests/components/AuditLogList.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import { AuditLogList } from '@/components/audit/AuditLogList';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

const createWrapper = () => {
  const queryClient = new QueryClient({
    defaultOptions: {
      queries: { retry: false },
    },
  });

  return ({ children }: { children: React.ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
};

describe('AuditLogList', () => {
  it('deve renderizar lista de logs', async () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    // Verificar loading state inicial
    expect(screen.getByTestId('loading-skeleton')).toBeInTheDocument();

    // Aguardar dados carregarem
    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar que logs foram renderizados
    expect(screen.getByText('João Silva')).toBeInTheDocument();
    expect(screen.getByText('Maria Santos')).toBeInTheDocument();
  });

  it('deve exibir todas as colunas da tabela', async () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar headers
    expect(screen.getByText('Data/Hora')).toBeInTheDocument();
    expect(screen.getByText('Usuário')).toBeInTheDocument();
    expect(screen.getByText('Ação')).toBeInTheDocument();
    expect(screen.getByText('Recurso')).toBeInTheDocument();
    expect(screen.getByText('Status')).toBeInTheDocument();
  });

  it('deve formatar timestamps corretamente', async () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar formato de data brasileiro
    expect(screen.getByText(/01\/12\/2025/)).toBeInTheDocument();
  });

  it('deve exibir badges de status coloridos', async () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const successBadges = screen.getAllByText('SUCCESS');
    expect(successBadges[0]).toHaveClass('bg-green-100', 'text-green-800');

    const deniedBadge = screen.getByText('DENIED');
    expect(deniedBadge).toHaveClass('bg-yellow-100', 'text-yellow-800');
  });

  it('deve exibir informações de paginação', async () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    expect(screen.getByText(/Mostrando 1-3 de 3/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-002: Filtrar Logs por Período

```typescript
// tests/components/AuditLogFilters.test.tsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { AuditLogFilters } from '@/components/audit/AuditLogFilters';

describe('AuditLogFilters - Date Range', () => {
  it('deve aplicar filtro de período', async () => {
    const user = userEvent.setup();
    const onFilterChange = jest.fn();

    render(<AuditLogFilters onChange={onFilterChange} />);

    // Abrir date picker
    const startDateInput = screen.getByLabelText('Data Inicial');
    await user.click(startDateInput);

    // Selecionar data (simulação simplificada)
    fireEvent.change(startDateInput, {
      target: { value: '2025-11-01' },
    });

    const endDateInput = screen.getByLabelText('Data Final');
    fireEvent.change(endDateInput, {
      target: { value: '2025-11-30' },
    });

    // Clicar em aplicar
    const applyButton = screen.getByRole('button', { name: /aplicar/i });
    await user.click(applyButton);

    // Verificar que callback foi chamado com valores corretos
    expect(onFilterChange).toHaveBeenCalledWith({
      start_date: '2025-11-01',
      end_date: '2025-11-30',
    });
  });

  it('deve validar que data inicial não pode ser maior que final', async () => {
    const user = userEvent.setup();

    render(<AuditLogFilters onChange={jest.fn()} />);

    const startDateInput = screen.getByLabelText('Data Inicial');
    const endDateInput = screen.getByLabelText('Data Final');

    fireEvent.change(startDateInput, {
      target: { value: '2025-12-01' },
    });

    fireEvent.change(endDateInput, {
      target: { value: '2025-11-01' },
    });

    const applyButton = screen.getByRole('button', { name: /aplicar/i });
    await user.click(applyButton);

    // Verificar mensagem de erro
    expect(
      screen.getByText(/data inicial não pode ser maior que data final/i)
    ).toBeInTheDocument();
  });

  it('deve limitar período máximo a 90 dias', async () => {
    const user = userEvent.setup();

    render(<AuditLogFilters onChange={jest.fn()} />);

    const startDateInput = screen.getByLabelText('Data Inicial');
    const endDateInput = screen.getByLabelText('Data Final');

    fireEvent.change(startDateInput, {
      target: { value: '2025-01-01' },
    });

    fireEvent.change(endDateInput, {
      target: { value: '2025-06-01' }, // Mais de 90 dias
    });

    const applyButton = screen.getByRole('button', { name: /aplicar/i });
    await user.click(applyButton);

    expect(
      screen.getByText(/período máximo de 90 dias/i)
    ).toBeInTheDocument();
  });

  it('deve desabilitar datas futuras', () => {
    render(<AuditLogFilters onChange={jest.fn()} />);

    const startDateInput = screen.getByLabelText(
      'Data Inicial'
    ) as HTMLInputElement;

    // Data máxima deve ser hoje
    const today = new Date().toISOString().split('T')[0];
    expect(startDateInput.max).toBe(today);
  });
});
```

---

## TC-FE-003: Filtrar Logs por Usuário

```typescript
// tests/components/UserFilter.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { UserFilter } from '@/components/audit/UserFilter';

describe('UserFilter', () => {
  it('deve exibir lista de usuários', async () => {
    const user = userEvent.setup();

    render(<UserFilter value={null} onChange={jest.fn()} />);

    const select = screen.getByRole('combobox', { name: /usuário/i });
    await user.click(select);

    await waitFor(() => {
      expect(screen.getByText('João Silva')).toBeInTheDocument();
      expect(screen.getByText('Maria Santos')).toBeInTheDocument();
    });
  });

  it('deve filtrar usuários por nome', async () => {
    const user = userEvent.setup();

    render(<UserFilter value={null} onChange={jest.fn()} />);

    const input = screen.getByRole('combobox');
    await user.type(input, 'João');

    await waitFor(() => {
      expect(screen.getByText('João Silva')).toBeInTheDocument();
      expect(screen.queryByText('Maria Santos')).not.toBeInTheDocument();
    });
  });

  it('deve chamar onChange ao selecionar usuário', async () => {
    const user = userEvent.setup();
    const onChange = jest.fn();

    render(<UserFilter value={null} onChange={onChange} />);

    const select = screen.getByRole('combobox');
    await user.click(select);

    await waitFor(() => {
      expect(screen.getByText('João Silva')).toBeInTheDocument();
    });

    const option = screen.getByText('João Silva');
    await user.click(option);

    expect(onChange).toHaveBeenCalledWith('789e4567-e89b-12d3-a456-426614174111');
  });

  it('deve exibir avatar do usuário', async () => {
    const user = userEvent.setup();

    render(<UserFilter value={null} onChange={jest.fn()} />);

    const select = screen.getByRole('combobox');
    await user.click(select);

    await waitFor(() => {
      const avatar = screen.getByAltText('João Silva');
      expect(avatar).toBeInTheDocument();
      expect(avatar).toHaveAttribute('src', expect.stringContaining('pravatar'));
    });
  });
});
```

---

## TC-FE-009: Exibir Detalhes de um Log

```typescript
// tests/components/AuditLogDetails.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { AuditLogDetails } from '@/components/audit/AuditLogDetails';
import { mockAuditLogs } from '../mocks/audit-logs.mock';

describe('AuditLogDetails', () => {
  const log = mockAuditLogs[1]; // Log de UPDATE

  it('deve exibir todas as informações do log', () => {
    render(<AuditLogDetails log={log} onClose={jest.fn()} />);

    // Informações gerais
    expect(screen.getByText(log.id)).toBeInTheDocument();
    expect(screen.getByText('SUCCESS')).toBeInTheDocument();

    // Informações do usuário
    expect(screen.getByText('João Silva')).toBeInTheDocument();
    expect(screen.getByText('joao@example.com')).toBeInTheDocument();

    // Ação
    expect(screen.getByText('UPDATE')).toBeInTheDocument();
    expect(screen.getByText('livro')).toBeInTheDocument();

    // Contexto técnico
    expect(screen.getByText('192.168.1.100')).toBeInTheDocument();
  });

  it('deve exibir diff de alterações', () => {
    render(<AuditLogDetails log={log} onClose={jest.fn()} />);

    // Verificar seção de alterações
    expect(screen.getByText(/alterações/i)).toBeInTheDocument();

    // Verificar valores antigos e novos
    expect(screen.getByText('ABERTO')).toBeInTheDocument();
    expect(screen.getByText('ENCERRADO')).toBeInTheDocument();
  });

  it('deve fechar ao clicar no botão fechar', async () => {
    const user = userEvent.setup();
    const onClose = jest.fn();

    render(<AuditLogDetails log={log} onClose={onClose} />);

    const closeButton = screen.getByRole('button', { name: /fechar/i });
    await user.click(closeButton);

    expect(onClose).toHaveBeenCalled();
  });

  it('deve fechar ao pressionar ESC', async () => {
    const user = userEvent.setup();
    const onClose = jest.fn();

    render(<AuditLogDetails log={log} onClose={onClose} />);

    await user.keyboard('{Escape}');

    expect(onClose).toHaveBeenCalled();
  });

  it('deve parsear user agent corretamente', () => {
    render(<AuditLogDetails log={log} onClose={jest.fn()} />);

    // Verificar que user agent foi parseado
    expect(screen.getByText(/Windows/i)).toBeInTheDocument();
  });

  it('deve exibir status de integridade', () => {
    render(<AuditLogDetails log={log} onClose={jest.fn()} />);

    expect(screen.getByText(/integridade/i)).toBeInTheDocument();
    expect(screen.getByText(/íntegro/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-010: Exibir Diff de Alterações

```typescript
// tests/components/DiffViewer.test.tsx
import { render, screen } from '@testing-library/react';
import { DiffViewer } from '@/components/audit/DiffViewer';

describe('DiffViewer', () => {
  const oldValues = {
    nome: 'Livro de Notas 1',
    status: 'ABERTO',
    folhas_usadas: 50,
  };

  const newValues = {
    nome: 'Livro de Notas 001',
    status: 'ENCERRADO',
    folhas_usadas: 100,
  };

  it('deve exibir diff com três colunas', () => {
    render(<DiffViewer oldValues={oldValues} newValues={newValues} />);

    // Verificar headers
    expect(screen.getByText('Campo')).toBeInTheDocument();
    expect(screen.getByText('Valor Anterior')).toBeInTheDocument();
    expect(screen.getByText('Valor Novo')).toBeInTheDocument();
  });

  it('deve exibir todas as alterações', () => {
    render(<DiffViewer oldValues={oldValues} newValues={newValues} />);

    // Verificar campos alterados
    expect(screen.getByText('nome')).toBeInTheDocument();
    expect(screen.getByText('status')).toBeInTheDocument();
    expect(screen.getByText('folhas_usadas')).toBeInTheDocument();

    // Verificar valores
    expect(screen.getByText('Livro de Notas 1')).toBeInTheDocument();
    expect(screen.getByText('Livro de Notas 001')).toBeInTheDocument();
    expect(screen.getByText('ABERTO')).toBeInTheDocument();
    expect(screen.getByText('ENCERRADO')).toBeInTheDocument();
    expect(screen.getByText('50')).toBeInTheDocument();
    expect(screen.getByText('100')).toBeInTheDocument();
  });

  it('deve destacar campos alterados com cores', () => {
    render(<DiffViewer oldValues={oldValues} newValues={newValues} />);

    const oldNome = screen.getByText('Livro de Notas 1');
    expect(oldNome.closest('td')).toHaveClass('bg-red-50');

    const newNome = screen.getByText('Livro de Notas 001');
    expect(newNome.closest('td')).toHaveClass('bg-green-50');
  });

  it('deve preservar tipos de dados', () => {
    render(<DiffViewer oldValues={oldValues} newValues={newValues} />);

    // Número deve ser renderizado como número, não string "50"
    const oldFolhas = screen.getByText('50');
    expect(oldFolhas).toBeInTheDocument();
    // Verificar que não está entre aspas
    expect(oldFolhas.textContent).toBe('50');
    expect(oldFolhas.textContent).not.toBe('"50"');
  });

  it('deve formatar JSON se valor for objeto', () => {
    const complexOld = {
      config: { tema: 'claro', idioma: 'pt-BR' },
    };

    const complexNew = {
      config: { tema: 'escuro', idioma: 'pt-BR' },
    };

    render(<DiffViewer oldValues={complexOld} newValues={complexNew} />);

    // JSON deve estar formatado (identado)
    expect(screen.getByText(/tema/i)).toBeInTheDocument();
    expect(screen.getByText(/claro/i)).toBeInTheDocument();
    expect(screen.getByText(/escuro/i)).toBeInTheDocument();
  });

  it('deve ocultar campos não alterados quando splitView=false', () => {
    const noChanges = {
      nome: 'Mesmo Nome',
    };

    render(
      <DiffViewer
        oldValues={noChanges}
        newValues={noChanges}
        hideUnchanged={true}
      />
    );

    expect(screen.queryByText('nome')).not.toBeInTheDocument();
    expect(screen.getByText(/nenhuma alteração/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-011: Visualizar Timeline de Recurso

```typescript
// tests/components/ResourceTimeline.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import { ResourceTimeline } from '@/components/audit/ResourceTimeline';
import { QueryClientProvider, QueryClient } from '@tanstack/react-query';

const createWrapper = () => {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });

  return ({ children }: { children: React.ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
};

describe('ResourceTimeline', () => {
  it('deve exibir timeline de um recurso', async () => {
    render(
      <ResourceTimeline
        resourceType="livro"
        resourceId="550e8400-e29b-41d4-a716-446655440000"
      />,
      { wrapper: createWrapper() }
    );

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar título
    expect(screen.getByText(/timeline/i)).toBeInTheDocument();

    // Verificar eventos
    expect(screen.getByText('CRIADO')).toBeInTheDocument();
    expect(screen.getByText('ATUALIZADO')).toBeInTheDocument();
    expect(screen.getByText('ENCERRADO')).toBeInTheDocument();
  });

  it('deve exibir eventos em ordem cronológica', async () => {
    render(
      <ResourceTimeline
        resourceType="livro"
        resourceId="550e8400-e29b-41d4-a716-446655440000"
      />,
      { wrapper: createWrapper() }
    );

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const events = screen.getAllByTestId('timeline-event');

    // Eventos devem estar em ordem descendente (mais recente primeiro)
    expect(events[0]).toHaveTextContent('ENCERRADO');
    expect(events[events.length - 1]).toHaveTextContent('CRIADO');
  });

  it('deve exibir informações do usuário em cada evento', async () => {
    render(
      <ResourceTimeline
        resourceType="livro"
        resourceId="550e8400-e29b-41d4-a716-446655440000"
      />,
      { wrapper: createWrapper() }
    );

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    expect(screen.getByText('João Silva')).toBeInTheDocument();
    expect(screen.getByAltText('João Silva')).toBeInTheDocument(); // Avatar
  });

  it('deve exibir resumo das alterações em cada evento', async () => {
    render(
      <ResourceTimeline
        resourceType="livro"
        resourceId="550e8400-e29b-41d4-a716-446655440000"
      />,
      { wrapper: createWrapper() }
    );

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Verificar resumo de alteração
    expect(screen.getByText(/atualizou o status/i)).toBeInTheDocument();
    expect(screen.getByText(/ABERTO → ENCERRADO/i)).toBeInTheDocument();
  });

  it('deve permitir expandir evento para ver detalhes', async () => {
    const user = userEvent.setup();

    render(
      <ResourceTimeline
        resourceType="livro"
        resourceId="550e8400-e29b-41d4-a716-446655440000"
      />,
      { wrapper: createWrapper() }
    );

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const expandButton = screen.getAllByRole('button', {
      name: /ver detalhes/i,
    })[0];

    await user.click(expandButton);

    // Verificar que detalhes foram expandidos
    expect(screen.getByText(/hash/i)).toBeInTheDocument();
    expect(screen.getByText(/ip/i)).toBeInTheDocument();
  });
});
```

---

## TC-FE-020: Loading States Durante Fetch

```typescript
// tests/components/AuditLogList.loading.test.tsx
import { render, screen } from '@testing-library/react';
import { AuditLogList } from '@/components/audit/AuditLogList';
import { QueryClientProvider, QueryClient } from '@tanstack/react-query';
import { rest } from 'msw';
import { server } from '../mocks/server';

const createWrapper = () => {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });

  return ({ children }: { children: React.ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
};

describe('AuditLogList - Loading States', () => {
  it('deve exibir skeleton durante primeira carga', () => {
    // Delay na resposta
    server.use(
      rest.get('/api/audit-logs', async (req, res, ctx) => {
        await new Promise((resolve) => setTimeout(resolve, 100));
        return res(ctx.status(200), ctx.json({ data: [], pagination: {} }));
      })
    );

    render(<AuditLogList />, { wrapper: createWrapper() });

    // Verificar skeleton
    expect(screen.getByTestId('loading-skeleton')).toBeInTheDocument();

    // Múltiplas linhas de skeleton
    const skeletons = screen.getAllByTestId('skeleton-row');
    expect(skeletons).toHaveLength(5);
  });

  it('deve exibir spinner overlay durante refetch', async () => {
    const { rerender } = render(<AuditLogList />, { wrapper: createWrapper() });

    // Aguardar primeira carga
    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Forçar refetch
    server.use(
      rest.get('/api/audit-logs', async (req, res, ctx) => {
        await new Promise((resolve) => setTimeout(resolve, 100));
        return res(ctx.status(200), ctx.json({ data: [], pagination: {} }));
      })
    );

    // Trigger refetch (ex: mudança de filtro)
    rerender(<AuditLogList filters={{ action: 'CREATE' }} />);

    // Verificar spinner overlay (não skeleton)
    expect(screen.getByTestId('spinner-overlay')).toBeInTheDocument();
    expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
  });

  it('deve ter atributo aria-busy durante loading', () => {
    render(<AuditLogList />, { wrapper: createWrapper() });

    const container = screen.getByTestId('audit-log-list');
    expect(container).toHaveAttribute('aria-busy', 'true');
  });
});
```

---

## TC-FE-021: Tratamento de Erros de API

```typescript
// tests/components/AuditLogList.errors.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { AuditLogList } from '@/components/audit/AuditLogList';
import { QueryClientProvider, QueryClient } from '@tanstack/react-query';
import { rest } from 'msw';
import { server } from '../mocks/server';

const createWrapper = () => {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });

  return ({ children }: { children: React.ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
};

describe('AuditLogList - Error Handling', () => {
  it('deve exibir erro 401 e redirecionar para login', async () => {
    server.use(
      rest.get('/api/audit-logs', (req, res, ctx) => {
        return res(ctx.status(401), ctx.json({ error: 'Unauthorized' }));
      })
    );

    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.getByText(/sessão expirada/i)).toBeInTheDocument();
    });

    const loginButton = screen.getByRole('button', { name: /login/i });
    expect(loginButton).toBeInTheDocument();
  });

  it('deve exibir erro 403 sem permissão', async () => {
    server.use(
      rest.get('/api/audit-logs', (req, res, ctx) => {
        return res(ctx.status(403), ctx.json({ error: 'Forbidden' }));
      })
    );

    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.getByText(/acesso negado/i)).toBeInTheDocument();
      expect(
        screen.getByText(/não tem permissão/i)
      ).toBeInTheDocument();
    });
  });

  it('deve exibir erro 500 com botão de retry', async () => {
    const user = userEvent.setup();

    server.use(
      rest.get('/api/audit-logs', (req, res, ctx) => {
        return res(ctx.status(500), ctx.json({ error: 'Internal Server Error' }));
      })
    );

    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.getByText(/erro ao carregar logs/i)).toBeInTheDocument();
    });

    const retryButton = screen.getByRole('button', { name: /tentar novamente/i });
    expect(retryButton).toBeInTheDocument();

    // Simular retry bem-sucedido
    server.use(
      rest.get('/api/audit-logs', (req, res, ctx) => {
        return res(ctx.status(200), ctx.json({ data: [], pagination: {} }));
      })
    );

    await user.click(retryButton);

    await waitFor(() => {
      expect(screen.queryByText(/erro ao carregar logs/i)).not.toBeInTheDocument();
    });
  });

  it('deve exibir erro de rede', async () => {
    server.use(
      rest.get('/api/audit-logs', (req, res) => {
        return res.networkError('Failed to connect');
      })
    );

    render(<AuditLogList />, { wrapper: createWrapper() });

    await waitFor(() => {
      expect(screen.getByText(/sem conexão/i)).toBeInTheDocument();
    });
  });
});
```

---

## TC-FE-024: Acessibilidade (WCAG 2.1)

```typescript
// tests/accessibility/audit-log-list.a11y.test.tsx
import { render } from '@testing-library/react';
import { axe, toHaveNoViolations } from 'jest-axe';
import { AuditLogList } from '@/components/audit/AuditLogList';

expect.extend(toHaveNoViolations);

describe('AuditLogList - Accessibility', () => {
  it('não deve ter violações de acessibilidade', async () => {
    const { container } = render(<AuditLogList />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('deve ter tabela com caption', async () => {
    render(<AuditLogList />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const table = screen.getByRole('table');
    const caption = within(table).getByText(/logs de auditoria/i);
    expect(caption).toBeInTheDocument();
  });

  it('deve ter headers com scope correto', async () => {
    render(<AuditLogList />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const headers = screen.getAllByRole('columnheader');
    headers.forEach((header) => {
      expect(header).toHaveAttribute('scope', 'col');
    });
  });

  it('deve navegar por teclado', async () => {
    const user = userEvent.setup();

    render(<AuditLogList />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    // Tab para primeira linha
    await user.tab();

    const firstRow = screen.getAllByRole('row')[1]; // Pular header
    expect(firstRow).toHaveFocus();

    // Enter para abrir detalhes
    await user.keyboard('{Enter}');

    expect(screen.getByRole('dialog')).toBeInTheDocument();

    // Escape para fechar
    await user.keyboard('{Escape}');

    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  it('deve ter labels descritivos em botões', async () => {
    render(<AuditLogList />);

    await waitFor(() => {
      expect(screen.queryByTestId('loading-skeleton')).not.toBeInTheDocument();
    });

    const detailsButtons = screen.getAllByRole('button', {
      name: /ver detalhes do log/i,
    });

    expect(detailsButtons.length).toBeGreaterThan(0);
  });
});
```

---

## Scripts de Teste

```json
// package.json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:a11y": "jest --testPathPattern=a11y",
    "test:ui": "jest --testPathPattern=components"
  }
}
```

---

## Configuração do Jest

```typescript
// jest.config.js
export default {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  moduleNameMapper: {
    '^@/(.*)$': '<rootDir>/src/$1',
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
  },
  collectCoverageFrom: [
    'src/components/audit/**/*.{ts,tsx}',
    'src/hooks/useAudit*.{ts,tsx}',
    '!src/**/*.stories.tsx',
    '!src/**/*.test.tsx',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
};
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Sistema | Criação inicial dos test cases |
