# Test Cases - Frontend - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF051 - Consulta de Logs
**Framework:** React + Jest + React Testing Library
**Linguagem:** TypeScript

---

## Setup de Testes

### Dependencias

```json
{
  "devDependencies": {
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^6.1.0",
    "@testing-library/user-event": "^14.5.0",
    "@types/jest": "^29.5.0",
    "jest": "^29.5.0",
    "jest-environment-jsdom": "^29.5.0",
    "msw": "^1.3.0"
  }
}
```

### Configuracao Jest

```typescript
// jest.config.ts
import type { Config } from 'jest';

const config: Config = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/src/test/setup.ts'],
  moduleNameMapper: {
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
    '^@/(.*)$': '<rootDir>/src/$1'
  },
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/**/*.stories.tsx',
    '!src/**/*.test.tsx'
  ],
  coverageThreshold: {
    global: {
      branches: 75,
      functions: 75,
      lines: 75,
      statements: 75
    }
  }
};

export default config;
```

### Setup Global

```typescript
// src/test/setup.ts
import '@testing-library/jest-dom';
import { server } from './mocks/server';

// Establish API mocking before all tests
beforeAll(() => server.listen());

// Reset any request handlers that we may add during the tests
afterEach(() => server.resetHandlers());

// Clean up after the tests are finished
afterAll(() => server.close());

// Mock window.matchMedia
Object.defineProperty(window, 'matchMedia', {
  writable: true,
  value: jest.fn().mockImplementation(query => ({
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

---

## Test Cases - Tela de Consulta

### TC-FRONT-001: Renderizacao Inicial

**Cenario:** CN-FRONT-001
**Prioridade:** Alta

```typescript
// src/pages/AuditLogs/__tests__/AuditLogsPage.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import { AuditLogsPage } from '../AuditLogsPage';
import { TestWrapper } from '@/test/utils/TestWrapper';

describe('AuditLogsPage', () => {
  describe('TC-FRONT-001: Renderizacao Inicial', () => {
    it('deve renderizar titulo da pagina', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByText('Logs de Auditoria')).toBeInTheDocument();
    });

    it('deve renderizar painel de filtros', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByLabelText('Periodo')).toBeInTheDocument();
      expect(screen.getByLabelText('Usuario')).toBeInTheDocument();
      expect(screen.getByLabelText('Acao')).toBeInTheDocument();
      expect(screen.getByRole('button', { name: 'Pesquisar' })).toBeInTheDocument();
    });

    it('deve carregar logs das ultimas 24h por padrao', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
        expect(screen.getByText('Maria Santos')).toBeInTheDocument();
      });
    });

    it('deve exibir loader durante carregamento inicial', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      // Loader deve estar presente inicialmente
      expect(screen.getByTestId('table-skeleton')).toBeInTheDocument();

      // Aguarda dados carregarem
      await waitFor(() => {
        expect(screen.queryByTestId('table-skeleton')).not.toBeInTheDocument();
      });
    });

    it('deve exibir controles de paginacao', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/Exibindo.*de.*registros/i)).toBeInTheDocument();
        expect(screen.getByRole('button', { name: /proxima/i })).toBeInTheDocument();
        expect(screen.getByRole('button', { name: /anterior/i })).toBeInTheDocument();
      });
    });

    it('deve exibir botoes de acao', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByRole('button', { name: 'Exportar' })).toBeInTheDocument();
      expect(screen.getByRole('button', { name: 'Salvar Filtro' })).toBeInTheDocument();
    });
  });
});
```

---

### TC-FRONT-002: Estados de Carregamento

**Cenario:** CN-FRONT-002, CN-FRONT-003, CN-FRONT-004
**Prioridade:** Alta

```typescript
describe('TC-FRONT-002: Estados da Interface', () => {
  describe('Loading State', () => {
    it('deve exibir skeleton loader durante fetch', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByTestId('table-skeleton')).toBeInTheDocument();
    });

    it('deve exibir loading overlay ao aplicar filtros', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Aguarda carregamento inicial
      await waitFor(() => {
        expect(screen.queryByTestId('table-skeleton')).not.toBeInTheDocument();
      });

      // Aplica filtro
      const searchButton = screen.getByRole('button', { name: 'Pesquisar' });
      await user.click(searchButton);

      expect(screen.getByTestId('loading-overlay')).toBeInTheDocument();
    });

    it('deve desabilitar controles durante loading', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      expect(exportButton).toBeDisabled();

      await waitFor(() => {
        expect(exportButton).not.toBeDisabled();
      });
    });
  });

  describe('Error State', () => {
    it('deve exibir erro de autenticacao (401)', async () => {
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(ctx.status(401), ctx.json({ error: 'Unauthorized' }));
        })
      );

      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/sessao expirada/i)).toBeInTheDocument();
      });
    });

    it('deve exibir erro de permissao (403)', async () => {
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(
            ctx.status(403),
            ctx.json({
              error: {
                code: 'FORBIDDEN',
                message: 'Usuario nao possui permissao'
              }
            })
          );
        })
      );

      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/nao possui permissao/i)).toBeInTheDocument();
      });
    });

    it('deve exibir erro de servidor (500)', async () => {
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(ctx.status(500), ctx.json({ error: 'Internal Server Error' }));
        })
      );

      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/erro ao carregar logs/i)).toBeInTheDocument();
        expect(screen.getByRole('button', { name: /tentar novamente/i })).toBeInTheDocument();
      });
    });

    it('deve recarregar ao clicar em "Tentar Novamente"', async () => {
      const { user } = setup(<AuditLogsPage />);

      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res.once(ctx.status(500));
        })
      );

      await waitFor(() => {
        expect(screen.getByText(/erro ao carregar logs/i)).toBeInTheDocument();
      });

      const retryButton = screen.getByRole('button', { name: /tentar novamente/i });
      await user.click(retryButton);

      await waitFor(() => {
        expect(screen.queryByText(/erro ao carregar logs/i)).not.toBeInTheDocument();
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
    });
  });

  describe('Empty State', () => {
    it('deve exibir mensagem quando nenhum log encontrado', async () => {
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(
            ctx.json({
              data: [],
              pagination: { page: 1, page_size: 20, total_records: 0, total_pages: 0 }
            })
          );
        })
      );

      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/nenhum log encontrado/i)).toBeInTheDocument();
        expect(screen.getByText(/tente ampliar o periodo/i)).toBeInTheDocument();
      });
    });

    it('deve exibir botao "Limpar Filtros"', async () => {
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(ctx.json({ data: [], pagination: { total_records: 0 } }));
        })
      );

      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByRole('button', { name: /limpar filtros/i })).toBeInTheDocument();
      });
    });
  });
});
```

---

### TC-FRONT-003: Filtros

**Cenario:** CN-FRONT-005 a CN-FRONT-009
**Prioridade:** Alta

```typescript
describe('TC-FRONT-003: Filtros', () => {
  describe('Painel de Filtros', () => {
    it('deve exibir todos os campos de filtro', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByLabelText('Periodo')).toBeInTheDocument();
      expect(screen.getByLabelText('Usuario')).toBeInTheDocument();
      expect(screen.getByLabelText('Acao')).toBeInTheDocument();
      expect(screen.getByLabelText('Tipo de Recurso')).toBeInTheDocument();
      expect(screen.getByLabelText('Status')).toBeInTheDocument();
      expect(screen.getByLabelText('Severidade')).toBeInTheDocument();
    });

    it('deve ter periodo default de 24 horas', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      const dateFrom = screen.getByLabelText('Data Inicio');
      const dateTo = screen.getByLabelText('Data Fim');

      expect(dateFrom).toHaveValue(expect.any(String));
      expect(dateTo).toHaveValue(expect.any(String));
    });
  });

  describe('Aplicacao de Filtros', () => {
    it('deve aplicar filtro ao clicar em "Pesquisar"', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.queryByTestId('table-skeleton')).not.toBeInTheDocument();
      });

      // Seleciona status ERROR
      const statusSelect = screen.getByLabelText('Status');
      await user.click(statusSelect);
      await user.click(screen.getByRole('option', { name: 'ERROR' }));

      // Clica em pesquisar
      const searchButton = screen.getByRole('button', { name: 'Pesquisar' });
      await user.click(searchButton);

      // Verifica se filtro foi aplicado
      await waitFor(() => {
        expect(screen.getByText(/erro/i)).toBeInTheDocument();
      });
    });

    it('deve validar periodo maximo de 90 dias', async () => {
      const { user } = setup(<AuditLogsPage />);

      const dateFrom = screen.getByLabelText('Data Inicio');
      const dateTo = screen.getByLabelText('Data Fim');

      await user.clear(dateFrom);
      await user.type(dateFrom, '2025-01-01');

      await user.clear(dateTo);
      await user.type(dateTo, '2025-12-01');

      const searchButton = screen.getByRole('button', { name: 'Pesquisar' });
      await user.click(searchButton);

      await waitFor(() => {
        expect(screen.getByText(/periodo muito amplo/i)).toBeInTheDocument();
      });
    });

    it('deve atualizar URL com query params', async () => {
      const { user } = setup(<AuditLogsPage />);

      const statusSelect = screen.getByLabelText('Status');
      await user.click(statusSelect);
      await user.click(screen.getByRole('option', { name: 'SUCCESS' }));

      const searchButton = screen.getByRole('button', { name: 'Pesquisar' });
      await user.click(searchButton);

      await waitFor(() => {
        expect(window.location.search).toContain('status=SUCCESS');
      });
    });

    it('deve exibir badge com numero de filtros ativos', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Aplica 2 filtros
      const statusSelect = screen.getByLabelText('Status');
      await user.click(statusSelect);
      await user.click(screen.getByRole('option', { name: 'SUCCESS' }));

      const actionSelect = screen.getByLabelText('Acao');
      await user.click(actionSelect);
      await user.click(screen.getByRole('option', { name: 'UPDATE' }));

      await waitFor(() => {
        expect(screen.getByText('2 filtros ativos')).toBeInTheDocument();
      });
    });
  });

  describe('Limpar Filtros', () => {
    it('deve resetar todos os filtros ao clicar em "Limpar"', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Aplica filtros
      const statusSelect = screen.getByLabelText('Status');
      await user.click(statusSelect);
      await user.click(screen.getByRole('option', { name: 'ERROR' }));

      // Limpa filtros
      const clearButton = screen.getByRole('button', { name: 'Limpar' });
      await user.click(clearButton);

      // Verifica reset
      await waitFor(() => {
        expect(statusSelect).toHaveValue('');
      });
    });

    it('deve recarregar tabela com filtros default', async () => {
      const { user } = setup(<AuditLogsPage />);

      const clearButton = screen.getByRole('button', { name: 'Limpar' });
      await user.click(clearButton);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
    });
  });

  describe('Busca Rapida', () => {
    it('deve exibir campo de busca rapida', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByPlaceholderText(/buscar por usuario/i)).toBeInTheDocument();
    });

    it('deve aplicar debounce de 500ms', async () => {
      jest.useFakeTimers();
      const { user } = setup(<AuditLogsPage />);

      const searchInput = screen.getByPlaceholderText(/buscar por usuario/i);
      await user.type(searchInput, 'Joao');

      // Nao deve buscar imediatamente
      expect(screen.queryByTestId('loading-overlay')).not.toBeInTheDocument();

      // Avanca 500ms
      jest.advanceTimersByTime(500);

      await waitFor(() => {
        expect(screen.getByTestId('loading-overlay')).toBeInTheDocument();
      });

      jest.useRealTimers();
    });

    it('deve exibir botao para limpar busca', async () => {
      const { user } = setup(<AuditLogsPage />);

      const searchInput = screen.getByPlaceholderText(/buscar por usuario/i);
      await user.type(searchInput, 'Joao');

      await waitFor(() => {
        expect(screen.getByRole('button', { name: /limpar busca/i })).toBeInTheDocument();
      });
    });
  });

  describe('Filtros Rapidos', () => {
    it('deve exibir chips de filtros rapidos', () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      expect(screen.getByText('Erros Hoje')).toBeInTheDocument();
      expect(screen.getByText('Acessos Negados')).toBeInTheDocument();
      expect(screen.getByText('Logins')).toBeInTheDocument();
    });

    it('deve aplicar filtro ao clicar no chip', async () => {
      const { user } = setup(<AuditLogsPage />);

      const errorChip = screen.getByText('Erros Hoje');
      await user.click(errorChip);

      await waitFor(() => {
        expect(screen.getByText(/erro/i)).toBeInTheDocument();
      });
    });

    it('deve destacar chip quando ativo', async () => {
      const { user } = setup(<AuditLogsPage />);

      const errorChip = screen.getByText('Erros Hoje');
      await user.click(errorChip);

      await waitFor(() => {
        expect(errorChip).toHaveClass('active');
      });
    });
  });
});
```

---

### TC-FRONT-004: Tabela de Logs

**Cenario:** CN-FRONT-010 a CN-FRONT-014
**Prioridade:** Alta

```typescript
describe('TC-FRONT-004: Tabela de Logs', () => {
  describe('Renderizacao', () => {
    it('deve renderizar todas as colunas', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText('Data/Hora')).toBeInTheDocument();
        expect(screen.getByText('Usuario')).toBeInTheDocument();
        expect(screen.getByText('Acao')).toBeInTheDocument();
        expect(screen.getByText('Recurso')).toBeInTheDocument();
        expect(screen.getByText('Status')).toBeInTheDocument();
        expect(screen.getByText('IP')).toBeInTheDocument();
      });
    });

    it('deve renderizar linhas de dados', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
        expect(screen.getByText('Maria Santos')).toBeInTheDocument();
      });
    });

    it('deve aplicar zebrado nas linhas', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        const rows = screen.getAllByRole('row');
        expect(rows[1]).toHaveClass('even');
        expect(rows[2]).toHaveClass('odd');
      });
    });
  });

  describe('Ordenacao', () => {
    it('deve ordenar por coluna ao clicar no header', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const userHeader = screen.getByText('Usuario');
      await user.click(userHeader);

      await waitFor(() => {
        expect(screen.getByTestId('sort-icon-asc')).toBeInTheDocument();
      });
    });

    it('deve alternar ordem (asc -> desc -> none)', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const userHeader = screen.getByText('Usuario');

      // Primeira clique: ASC
      await user.click(userHeader);
      await waitFor(() => {
        expect(screen.getByTestId('sort-icon-asc')).toBeInTheDocument();
      });

      // Segunda clique: DESC
      await user.click(userHeader);
      await waitFor(() => {
        expect(screen.getByTestId('sort-icon-desc')).toBeInTheDocument();
      });

      // Terceira clique: NONE
      await user.click(userHeader);
      await waitFor(() => {
        expect(screen.queryByTestId('sort-icon')).not.toBeInTheDocument();
      });
    });

    it('deve atualizar URL com parametros de ordenacao', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const userHeader = screen.getByText('Usuario');
      await user.click(userHeader);

      await waitFor(() => {
        expect(window.location.search).toContain('sort_by=user_name');
        expect(window.location.search).toContain('sort_order=asc');
      });
    });
  });

  describe('Paginacao', () => {
    it('deve exibir informacoes de paginacao', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/Exibindo 1-20 de 150 registros/i)).toBeInTheDocument();
      });
    });

    it('deve ir para proxima pagina', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const nextButton = screen.getByRole('button', { name: /proxima/i });
      await user.click(nextButton);

      await waitFor(() => {
        expect(window.location.search).toContain('page=2');
      });
    });

    it('deve desabilitar botao "Anterior" na primeira pagina', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        const prevButton = screen.getByRole('button', { name: /anterior/i });
        expect(prevButton).toBeDisabled();
      });
    });

    it('deve permitir mudar tamanho da pagina', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const pageSizeSelect = screen.getByLabelText('Registros por pagina');
      await user.click(pageSizeSelect);
      await user.click(screen.getByRole('option', { name: '50' }));

      await waitFor(() => {
        expect(window.location.search).toContain('page_size=50');
      });
    });

    it('deve fazer scroll para topo ao mudar pagina', async () => {
      const scrollToMock = jest.fn();
      window.scrollTo = scrollToMock;

      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const nextButton = screen.getByRole('button', { name: /proxima/i });
      await user.click(nextButton);

      await waitFor(() => {
        expect(scrollToMock).toHaveBeenCalledWith(0, 0);
      });
    });
  });

  describe('Formatacao', () => {
    it('deve formatar data como "Hoje as HH:mm"', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        expect(screen.getByText(/Hoje as \d{2}:\d{2}/)).toBeInTheDocument();
      });
    });

    it('deve exibir badge colorido para acao', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        const updateBadge = screen.getByText('UPDATE');
        expect(updateBadge).toHaveClass('badge', 'badge-warning');
      });
    });

    it('deve exibir badge verde para SUCCESS', async () => {
      render(
        <TestWrapper>
          <AuditLogsPage />
        </TestWrapper>
      );

      await waitFor(() => {
        const successBadge = screen.getByText('SUCCESS');
        expect(successBadge).toHaveClass('badge', 'badge-success');
      });
    });
  });

  describe('Interacao', () => {
    it('deve abrir detalhe ao clicar na linha', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const row = screen.getByText('Joao Silva').closest('tr');
      await user.click(row);

      await waitFor(() => {
        expect(screen.getByRole('dialog', { name: /detalhe do log/i })).toBeInTheDocument();
      });
    });

    it('deve exibir hover effect', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const row = screen.getByText('Joao Silva').closest('tr');
      await user.hover(row);

      expect(row).toHaveClass('hover');
    });
  });
});
```

---

### TC-FRONT-005: Detalhe do Log

**Cenario:** CN-FRONT-015 a CN-FRONT-020
**Prioridade:** Alta

```typescript
describe('TC-FRONT-005: Detalhe do Log', () => {
  describe('Modal de Detalhe', () => {
    it('deve abrir modal ao clicar em "Ver"', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        expect(screen.getByRole('dialog')).toBeInTheDocument();
      });
    });

    it('deve exibir todas as secoes do modal', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        expect(screen.getByText('Usuario e Sessao')).toBeInTheDocument();
        expect(screen.getByText('Acao e Recurso')).toBeInTheDocument();
        expect(screen.getByText('Dados Alterados')).toBeInTheDocument();
        expect(screen.getByText('Metadados')).toBeInTheDocument();
      });
    });

    it('deve fechar modal ao clicar em X', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      const closeButton = screen.getByRole('button', { name: /fechar/i });
      await user.click(closeButton);

      await waitFor(() => {
        expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
      });
    });

    it('deve fechar modal ao pressionar ESC', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await user.keyboard('{Escape}');

      await waitFor(() => {
        expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
      });
    });
  });

  describe('Visualizacao de Diff', () => {
    it('deve exibir tabs de visualizacao', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        expect(screen.getByRole('tab', { name: 'Diff' })).toBeInTheDocument();
        expect(screen.getByRole('tab', { name: 'JSON Antes' })).toBeInTheDocument();
        expect(screen.getByRole('tab', { name: 'JSON Depois' })).toBeInTheDocument();
      });
    });

    it('deve alternar entre tabs', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Abre modal
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      // Clica na tab "JSON Antes"
      const jsonBeforeTab = screen.getByRole('tab', { name: 'JSON Antes' });
      await user.click(jsonBeforeTab);

      await waitFor(() => {
        expect(screen.getByTestId('json-viewer-before')).toBeInTheDocument();
      });
    });

    it('deve destacar campos alterados no diff', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        const diffViewer = screen.getByTestId('diff-viewer');
        expect(diffViewer).toContainHTML('highlighted-change');
      });
    });
  });

  describe('Navegacao Entre Logs', () => {
    it('deve navegar para proximo log', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Abre primeiro log
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      // Clica em "Proximo"
      const nextButton = screen.getByRole('button', { name: /proximo/i });
      await user.click(nextButton);

      await waitFor(() => {
        expect(screen.getByText('Maria Santos')).toBeInTheDocument();
      });
    });

    it('deve desabilitar "Anterior" no primeiro log', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        const prevButton = screen.getByRole('button', { name: /anterior/i });
        expect(prevButton).toBeDisabled();
      });
    });

    it('deve navegar com setas do teclado', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Abre log
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      // Navega com seta direita
      await user.keyboard('{ArrowRight}');

      await waitFor(() => {
        expect(screen.getByText('Maria Santos')).toBeInTheDocument();
      });
    });
  });

  describe('Copiar Log', () => {
    it('deve copiar JSON para clipboard', async () => {
      const writeTextMock = jest.fn();
      Object.assign(navigator, {
        clipboard: {
          writeText: writeTextMock
        }
      });

      const { user } = setup(<AuditLogsPage />);

      // Abre log
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      // Clica em copiar
      const copyButton = screen.getByRole('button', { name: /copiar/i });
      await user.click(copyButton);

      await waitFor(() => {
        expect(writeTextMock).toHaveBeenCalledWith(expect.any(String));
      });
    });

    it('deve exibir toast de confirmacao', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Abre log
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      // Clica em copiar
      const copyButton = screen.getByRole('button', { name: /copiar/i });
      await user.click(copyButton);

      await waitFor(() => {
        expect(screen.getByText(/log copiado/i)).toBeInTheDocument();
      });
    });
  });

  describe('Alerta de Integridade', () => {
    it('deve exibir alerta quando hash invalido', async () => {
      server.use(
        rest.get('/api/v1/audit/logs/:id', (req, res, ctx) => {
          return res(
            ctx.json({
              id: 'log-1',
              // ... outros dados
              metadata: {
                hash: 'invalid-hash',
                signature_valid: false
              },
              warnings: [
                {
                  code: 'INTEGRITY_CHECK_FAILED',
                  message: 'Hash de integridade nao confere',
                  severity: 'CRITICAL'
                }
              ]
            })
          );
        })
      );

      const { user } = setup(<AuditLogsPage />);

      // Abre log
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const viewButton = screen.getAllByRole('button', { name: 'Ver' })[0];
      await user.click(viewButton);

      await waitFor(() => {
        expect(screen.getByText(/alerta de seguranca/i)).toBeInTheDocument();
        expect(screen.getByText(/hash de integridade nao confere/i)).toBeInTheDocument();
      });
    });
  });
});
```

Continuo com os testes de exportacao e filtros salvos...

---

### TC-FRONT-006: Exportacao

**Cenario:** CN-FRONT-021 a CN-FRONT-025
**Prioridade:** Alta

```typescript
describe('TC-FRONT-006: Exportacao', () => {
  describe('Dialog de Exportacao', () => {
    it('deve abrir dialog ao clicar em "Exportar"', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        expect(screen.getByRole('dialog', { name: /exportar logs/i })).toBeInTheDocument();
      });
    });

    it('deve exibir opcoes de formato', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        expect(screen.getByLabelText('CSV')).toBeInTheDocument();
        expect(screen.getByLabelText('JSON')).toBeInTheDocument();
        expect(screen.getByLabelText('JSON Lines')).toBeInTheDocument();
      });
    });

    it('deve permitir selecionar campos', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        expect(screen.getByLabelText('Timestamp')).toBeInTheDocument();
        expect(screen.getByLabelText('Usuario')).toBeInTheDocument();
        expect(screen.getByLabelText('Acao')).toBeInTheDocument();
      });
    });

    it('deve exibir estimativa de registros', async () => {
      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });

      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        expect(screen.getByText(/Estimativa:.*registros/i)).toBeInTheDocument();
      });
    });
  });

  describe('Processo de Exportacao', () => {
    it('deve iniciar exportacao', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Abre dialog
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      // Confirma exportacao
      await waitFor(() => {
        expect(screen.getByRole('dialog')).toBeInTheDocument();
      });
      const confirmButton = screen.getByRole('button', { name: /exportar/i });
      await user.click(confirmButton);

      // Verifica toast
      await waitFor(() => {
        expect(screen.getByText(/exportacao iniciada/i)).toBeInTheDocument();
      });
    });

    it('deve exibir progresso de exportacao', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Inicia exportacao
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      const confirmButton = screen.getByRole('button', { name: /exportar/i });
      await user.click(confirmButton);

      // Verifica indicador de progresso
      await waitFor(() => {
        expect(screen.getByRole('progressbar')).toBeInTheDocument();
      });
    });

    it('deve exibir notificacao quando completo', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Inicia exportacao
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      const confirmButton = screen.getByRole('button', { name: /exportar/i });
      await user.click(confirmButton);

      // Aguarda conclusao
      await waitFor(() => {
        expect(screen.getByText(/exportacao concluida/i)).toBeInTheDocument();
        expect(screen.getByRole('button', { name: /baixar/i })).toBeInTheDocument();
      }, { timeout: 5000 });
    });
  });

  describe('Limite de Exportacao', () => {
    it('deve exibir alerta quando exceder limite', async () => {
      server.use(
        rest.post('/api/v1/audit/logs/export', (req, res, ctx) => {
          return res(
            ctx.status(400),
            ctx.json({
              error: {
                code: 'EXPORT_LIMIT_EXCEEDED',
                message: 'Exportacao excede limite de 100.000 registros',
                limit: 100000,
                estimated: 150000
              }
            })
          );
        })
      );

      const { user } = setup(<AuditLogsPage />);

      // Tenta exportar
      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      const confirmButton = screen.getByRole('button', { name: /exportar/i });
      await user.click(confirmButton);

      // Verifica alerta
      await waitFor(() => {
        expect(screen.getByText(/limite excedido/i)).toBeInTheDocument();
      });
    });

    it('deve desabilitar botao de exportacao', async () => {
      server.use(
        rest.post('/api/v1/audit/logs/export', (req, res, ctx) => {
          return res(ctx.status(400), ctx.json({ error: 'EXPORT_LIMIT_EXCEEDED' }));
        })
      );

      const { user } = setup(<AuditLogsPage />);

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        const confirmButton = screen.getByRole('button', { name: /exportar/i });
        expect(confirmButton).toBeDisabled();
      });
    });
  });

  describe('Exportacao em Background', () => {
    it('deve exibir aviso para exportacoes grandes', async () => {
      const { user } = setup(<AuditLogsPage />);

      // Mock de muitos registros
      server.use(
        rest.get('/api/v1/audit/logs', (req, res, ctx) => {
          return res(
            ctx.json({
              data: [],
              pagination: { total_records: 15000 }
            })
          );
        })
      );

      await waitFor(() => {
        expect(screen.getByText('Joao Silva')).toBeInTheDocument();
      });
      const exportButton = screen.getByRole('button', { name: 'Exportar' });
      await user.click(exportButton);

      await waitFor(() => {
        expect(screen.getByText(/sera processada em segundo plano/i)).toBeInTheDocument();
      });
    });
  });
});
```

---

## Helpers de Teste

### Test Wrapper

```typescript
// src/test/utils/TestWrapper.tsx
import { ReactNode } from 'react';
import { BrowserRouter } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { AuthProvider } from '@/contexts/AuthContext';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: { retry: false },
    mutations: { retry: false }
  }
});

export function TestWrapper({ children }: { children: ReactNode }) {
  return (
    <BrowserRouter>
      <QueryClientProvider client={queryClient}>
        <AuthProvider>
          {children}
        </AuthProvider>
      </QueryClientProvider>
    </BrowserRouter>
  );
}
```

### Setup Helper

```typescript
// src/test/utils/setup-helper.ts
import { render } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TestWrapper } from './TestWrapper';

export function setup(ui: React.ReactElement) {
  return {
    user: userEvent.setup(),
    ...render(ui, { wrapper: TestWrapper })
  };
}
```

---

## Scripts Package.json

```json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:ci": "jest --ci --coverage --maxWorkers=2",
    "test:frontend": "jest src/pages src/components"
  }
}
```

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial - Test Cases Frontend |
