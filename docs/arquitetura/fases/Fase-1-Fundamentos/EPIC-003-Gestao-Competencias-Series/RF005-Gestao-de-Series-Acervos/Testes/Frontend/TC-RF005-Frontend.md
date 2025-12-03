# Test Cases Frontend - RF005

**Versão:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF005 - Gestão de Séries (Acervos)
**Framework:** Jest + React Testing Library
**Status:** Planejamento

---

## Configuração do Ambiente

### Dependências

```json
{
  "devDependencies": {
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^6.1.3",
    "@testing-library/user-event": "^14.5.1",
    "@types/jest": "^29.5.0",
    "jest": "^29.5.0",
    "jest-environment-jsdom": "^29.5.0",
    "msw": "^1.3.0",
    "axe-core": "^4.7.2",
    "jest-axe": "^8.0.0"
  }
}
```

### Jest Config (`jest.config.js`)

```javascript
module.exports = {
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/src/tests/setup.ts'],
  moduleNameMapper: {
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
    '^@/(.*)$': '<rootDir>/src/$1'
  },
  collectCoverageFrom: [
    'src/components/**/*.{ts,tsx}',
    'src/features/series/**/*.{ts,tsx}',
    '!**/*.d.ts',
    '!**/*.stories.tsx'
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80
    }
  }
};
```

### Setup Global (`src/tests/setup.ts`)

```typescript
import '@testing-library/jest-dom';
import { server } from './mocks/server';
import 'jest-axe/extend-expect';

// Estabelecer API mocking antes de todos os testes
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));

// Reset handlers após cada teste
afterEach(() => server.resetHandlers());

// Cleanup após todos os testes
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

## Helpers e Utilities

### Test Utilities (`src/tests/utils.tsx`)

```typescript
import { render, RenderOptions } from '@testing-library/react';
import { ReactElement } from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { BrowserRouter } from 'react-router-dom';
import { AuthProvider } from '@/contexts/AuthContext';

const createTestQueryClient = () =>
  new QueryClient({
    defaultOptions: {
      queries: {
        retry: false,
        cacheTime: 0,
      },
    },
  });

interface AllTheProvidersProps {
  children: React.ReactNode;
}

const AllTheProviders = ({ children }: AllTheProvidersProps) => {
  const queryClient = createTestQueryClient();

  return (
    <QueryClientProvider client={queryClient}>
      <AuthProvider>
        <BrowserRouter>{children}</BrowserRouter>
      </AuthProvider>
    </QueryClientProvider>
  );
};

const customRender = (
  ui: ReactElement,
  options?: Omit<RenderOptions, 'wrapper'>
) => render(ui, { wrapper: AllTheProviders, ...options });

export * from '@testing-library/react';
export { customRender as render };
```

### Test Data Factory (`src/tests/factories/serieFactory.ts`)

```typescript
import { Serie } from '@/types/serie';

export const createMockSerie = (overrides?: Partial<Serie>): Serie => ({
  id: 'serie-001',
  competenciaId: 'comp-001',
  codigo: 'SEDE',
  nome: 'Série Principal',
  descricao: 'Acervo principal do cartório',
  tipo: 'SEDE',
  status: 'ATIVO',
  isPadrao: true,
  cor: '#4CAF50',
  responsavel: {
    id: 'user-001',
    nome: 'João Silva',
  },
  estatisticas: {
    totalLivros: 5,
    livrosAbertos: 2,
    ultimoAto: '2025-11-30T14:30:00Z',
  },
  criadoEm: '2024-01-15T10:00:00Z',
  atualizadoEm: '2025-11-30T14:30:00Z',
  ...overrides,
});

export const createMockSeriesList = (): Serie[] => [
  createMockSerie({
    id: 'serie-001',
    codigo: 'SEDE',
    nome: 'Série Principal',
    isPadrao: true,
  }),
  createMockSerie({
    id: 'serie-002',
    codigo: 'DISTRITO',
    nome: 'Distrito de Vila Nova',
    tipo: 'DISTRITO',
    isPadrao: false,
    estatisticas: {
      totalLivros: 2,
      livrosAbertos: 1,
      ultimoAto: '2025-11-25T09:15:00Z',
    },
    metadata: {
      nomeDistrito: 'Vila Nova',
      dataAnexacao: '2010-05-20',
      portaria: 'Portaria 123/2010',
    },
  }),
  createMockSerie({
    id: 'serie-003',
    codigo: 'ARQUIVO',
    nome: 'Arquivo Histórico',
    tipo: 'ARQUIVO',
    status: 'INATIVO',
    isPadrao: false,
    estatisticas: {
      totalLivros: 10,
      livrosAbertos: 0,
      ultimoAto: '2020-12-31T23:59:00Z',
    },
  }),
];
```

---

## TC-FE01: Listar Séries

### Arquivo: `SeriesListagem.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SeriesListagem } from '@/features/series/components/SeriesListagem';
import { createMockSeriesList } from '@/tests/factories/serieFactory';

describe('SeriesListagem', () => {
  const competenciaId = 'comp-001';

  it('deve exibir lista de séries corretamente', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText('SEDE')).toBeInTheDocument();
      expect(screen.getByText('DISTRITO')).toBeInTheDocument();
      expect(screen.getByText('ARQUIVO')).toBeInTheDocument();
    });
  });

  it('deve exibir título e botão de nova série', () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    expect(screen.getByText('Séries / Acervos')).toBeInTheDocument();
    expect(screen.getByText('Nova Série')).toBeInTheDocument();
  });

  it('deve exibir estatísticas das séries', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText('5 livros (2 abertos)')).toBeInTheDocument();
      expect(screen.getByText('2 livros (1 aberto)')).toBeInTheDocument();
      expect(screen.getByText('10 livros')).toBeInTheDocument();
    });
  });

  it('deve exibir loading state', () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    expect(screen.getByTestId('series-loading')).toBeInTheDocument();
  });

  it('deve exibir erro ao falhar carregamento', async () => {
    server.use(
      rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
        return res(ctx.status(500));
      })
    );

    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText(/erro ao carregar séries/i)).toBeInTheDocument();
    });
  });

  it('deve abrir modal ao clicar em Nova Série', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const novaSerieBtn = screen.getByText('Nova Série');
    await user.click(novaSerieBtn);

    expect(screen.getByText('Criar Nova Série')).toBeInTheDocument();
  });

  it('deve renderizar cards de série', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      const serieCards = screen.getAllByTestId('serie-card');
      expect(serieCards).toHaveLength(3);
    });
  });
});
```

---

## TC-FE02: Indicador Série Padrão

### Arquivo: `SerieCard.test.tsx`

```typescript
import { render, screen } from '@/tests/utils';
import { SerieCard } from '@/features/series/components/SerieCard';
import { createMockSerie } from '@/tests/factories/serieFactory';

describe('SerieCard', () => {
  it('deve exibir indicador de série padrão', () => {
    const seriePadrao = createMockSerie({ isPadrao: true });
    render(<SerieCard serie={seriePadrao} />);

    expect(screen.getByTestId('icon-padrao')).toBeInTheDocument();
    expect(screen.getByText('PADRÃO')).toBeInTheDocument();
  });

  it('não deve exibir indicador para série não padrão', () => {
    const serie = createMockSerie({ isPadrao: false });
    render(<SerieCard serie={serie} />);

    expect(screen.queryByTestId('icon-padrao')).not.toBeInTheDocument();
    expect(screen.queryByText('PADRÃO')).not.toBeInTheDocument();
  });

  it('deve exibir tooltip ao passar mouse no indicador', async () => {
    const user = userEvent.setup();
    const seriePadrao = createMockSerie({ isPadrao: true });
    render(<SerieCard serie={seriePadrao} />);

    const icon = screen.getByTestId('icon-padrao');
    await user.hover(icon);

    await waitFor(() => {
      expect(screen.getByText('Série Padrão')).toBeInTheDocument();
    });
  });

  it('deve aplicar estilo diferenciado para série padrão', () => {
    const seriePadrao = createMockSerie({ isPadrao: true });
    const { container } = render(<SerieCard serie={seriePadrao} />);

    const card = container.firstChild;
    expect(card).toHaveClass('border-yellow-400');
  });
});
```

---

## TC-FE03: Badges de Status

### Arquivo: `StatusBadge.test.tsx`

```typescript
import { render, screen } from '@/tests/utils';
import { StatusBadge } from '@/components/StatusBadge';

describe('StatusBadge', () => {
  it('deve renderizar badge ativo', () => {
    render(<StatusBadge status="ATIVO" />);

    const badge = screen.getByText('Ativo');
    expect(badge).toBeInTheDocument();
    expect(badge).toHaveClass('bg-green-100', 'text-green-800');
  });

  it('deve renderizar badge inativo', () => {
    render(<StatusBadge status="INATIVO" />);

    const badge = screen.getByText('Inativo');
    expect(badge).toBeInTheDocument();
    expect(badge).toHaveClass('bg-gray-100', 'text-gray-800');
  });

  it('deve exibir ícone correto para ativo', () => {
    render(<StatusBadge status="ATIVO" />);
    expect(screen.getByTestId('icon-check-circle')).toBeInTheDocument();
  });

  it('deve exibir ícone correto para inativo', () => {
    render(<StatusBadge status="INATIVO" />);
    expect(screen.getByTestId('icon-minus-circle')).toBeInTheDocument();
  });
});
```

---

## TC-FE04: Filtrar por Status

### Arquivo: `SeriesListagem.filtros.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SeriesListagem } from '@/features/series/components/SeriesListagem';

describe('SeriesListagem - Filtros', () => {
  const competenciaId = 'comp-001';

  it('deve exibir filtro de status', () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    expect(screen.getByLabelText('Filtrar por status')).toBeInTheDocument();
  });

  it('deve filtrar séries ativas', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(3);
    });

    const filtroSelect = screen.getByLabelText('Filtrar por status');
    await user.selectOptions(filtroSelect, 'ATIVO');

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(2);
      expect(screen.getByText('SEDE')).toBeInTheDocument();
      expect(screen.getByText('DISTRITO')).toBeInTheDocument();
      expect(screen.queryByText('ARQUIVO')).not.toBeInTheDocument();
    });
  });

  it('deve filtrar séries inativas', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const filtroSelect = screen.getByLabelText('Filtrar por status');
    await user.selectOptions(filtroSelect, 'INATIVO');

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(1);
      expect(screen.getByText('ARQUIVO')).toBeInTheDocument();
    });
  });

  it('deve atualizar URL com filtro', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const filtroSelect = screen.getByLabelText('Filtrar por status');
    await user.selectOptions(filtroSelect, 'ATIVO');

    await waitFor(() => {
      expect(window.location.search).toContain('status=ATIVO');
    });
  });
});
```

---

## TC-FE05: Buscar Série

### Arquivo: `SeriesListagem.busca.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SeriesListagem } from '@/features/series/components/SeriesListagem';

describe('SeriesListagem - Busca', () => {
  const competenciaId = 'comp-001';

  it('deve exibir campo de busca', () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    expect(screen.getByPlaceholderText('Buscar série...')).toBeInTheDocument();
  });

  it('deve buscar série por código', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const searchInput = screen.getByPlaceholderText('Buscar série...');
    await user.type(searchInput, 'distrito');

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(1);
      expect(screen.getByText('DISTRITO')).toBeInTheDocument();
    });
  });

  it('deve buscar série por nome', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const searchInput = screen.getByPlaceholderText('Buscar série...');
    await user.type(searchInput, 'vila nova');

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(1);
      expect(screen.getByText('Distrito de Vila Nova')).toBeInTheDocument();
    });
  });

  it('deve ser case-insensitive', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const searchInput = screen.getByPlaceholderText('Buscar série...');
    await user.type(searchInput, 'SEDE');

    await waitFor(() => {
      expect(screen.getByText('SEDE')).toBeInTheDocument();
    });
  });

  it('deve exibir mensagem quando não encontrar resultados', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    const searchInput = screen.getByPlaceholderText('Buscar série...');
    await user.type(searchInput, 'inexistente');

    await waitFor(() => {
      expect(screen.getByText(/nenhuma série encontrada/i)).toBeInTheDocument();
    });
  });

  it('deve fazer debounce da busca', async () => {
    jest.useFakeTimers();
    const user = userEvent.setup({ delay: null });

    render(<SeriesListagem competenciaId={competenciaId} />);

    const searchInput = screen.getByPlaceholderText('Buscar série...');
    await user.type(searchInput, 'dist');

    // Não deve buscar imediatamente
    expect(screen.getAllByTestId('serie-card')).toHaveLength(3);

    // Avançar timers
    jest.advanceTimersByTime(300);

    await waitFor(() => {
      expect(screen.getAllByTestId('serie-card')).toHaveLength(1);
    });

    jest.useRealTimers();
  });
});
```

---

## TC-FE06: Estado Vazio

### Arquivo: `SeriesListagem.empty.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SeriesListagem } from '@/features/series/components/SeriesListagem';
import { rest } from 'msw';
import { server } from '@/tests/mocks/server';

describe('SeriesListagem - Estado Vazio', () => {
  const competenciaId = 'comp-001';

  beforeEach(() => {
    server.use(
      rest.get('/api/v1/competencias/:id/series', (req, res, ctx) => {
        return res(
          ctx.json({
            success: true,
            data: [],
            metadata: { total: 0, ativas: 0, inativas: 0 },
          })
        );
      })
    );
  });

  it('deve exibir mensagem quando não há séries', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText('Nenhuma série cadastrada')).toBeInTheDocument();
    });
  });

  it('deve exibir ilustração de estado vazio', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByTestId('empty-illustration')).toBeInTheDocument();
    });
  });

  it('deve exibir mensagem orientativa', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(
        screen.getByText(/crie a primeira série para organizar os livros/i)
      ).toBeInTheDocument();
    });
  });

  it('deve exibir botão de criar primeira série', async () => {
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText('Criar Primeira Série')).toBeInTheDocument();
    });
  });

  it('deve abrir modal ao clicar em criar primeira série', async () => {
    const user = userEvent.setup();
    render(<SeriesListagem competenciaId={competenciaId} />);

    await waitFor(() => {
      expect(screen.getByText('Criar Primeira Série')).toBeInTheDocument();
    });

    const criarBtn = screen.getByText('Criar Primeira Série');
    await user.click(criarBtn);

    expect(screen.getByText('Criar Nova Série')).toBeInTheDocument();
  });
});
```

---

## TC-FE07: Formulário de Criação

### Arquivo: `SerieForm.create.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SerieForm } from '@/features/series/components/SerieForm';

describe('SerieForm - Criação', () => {
  const competenciaId = 'comp-001';
  const onSuccess = jest.fn();
  const onCancel = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('deve renderizar formulário vazio', () => {
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
        onCancel={onCancel}
      />
    );

    expect(screen.getByText('Nova Série')).toBeInTheDocument();
    expect(screen.getByLabelText('Código *')).toHaveValue('');
    expect(screen.getByLabelText('Nome *')).toHaveValue('');
    expect(screen.getByLabelText('Tipo *')).toHaveValue('');
  });

  it('deve renderizar todos os campos do formulário', () => {
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
        onCancel={onCancel}
      />
    );

    expect(screen.getByLabelText('Código *')).toBeInTheDocument();
    expect(screen.getByLabelText('Nome *')).toBeInTheDocument();
    expect(screen.getByLabelText('Tipo *')).toBeInTheDocument();
    expect(screen.getByLabelText('Descrição')).toBeInTheDocument();
    expect(screen.getByLabelText('Marcar como série padrão')).toBeInTheDocument();
    expect(screen.getByText('Salvar')).toBeInTheDocument();
    expect(screen.getByText('Cancelar')).toBeInTheDocument();
  });

  it('deve criar série com sucesso', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
        onCancel={onCancel}
      />
    );

    await user.type(screen.getByLabelText('Código *'), 'SEDE');
    await user.type(screen.getByLabelText('Nome *'), 'Série Principal');
    await user.selectOptions(screen.getByLabelText('Tipo *'), 'SEDE');
    await user.type(
      screen.getByLabelText('Descrição'),
      'Acervo principal do cartório'
    );

    await user.click(screen.getByText('Salvar'));

    await waitFor(() => {
      expect(onSuccess).toHaveBeenCalled();
    });
  });

  it('deve chamar onCancel ao cancelar', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
        onCancel={onCancel}
      />
    );

    await user.click(screen.getByText('Cancelar'));

    expect(onCancel).toHaveBeenCalled();
  });

  it('deve exibir loading ao submeter', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
        onCancel={onCancel}
      />
    );

    await user.type(screen.getByLabelText('Código *'), 'SEDE');
    await user.type(screen.getByLabelText('Nome *'), 'Série Principal');
    await user.selectOptions(screen.getByLabelText('Tipo *'), 'SEDE');

    await user.click(screen.getByText('Salvar'));

    expect(screen.getByText('Salvando...')).toBeInTheDocument();
  });
});
```

---

## TC-FE08: Validação de Campos

### Arquivo: `SerieForm.validation.test.tsx`

```typescript
import { render, screen, waitFor } from '@/tests/utils';
import userEvent from '@testing-library/user-event';
import { SerieForm } from '@/features/series/components/SerieForm';

describe('SerieForm - Validações', () => {
  const competenciaId = 'comp-001';
  const onSuccess = jest.fn();

  it('deve validar campos obrigatórios', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
      />
    );

    await user.click(screen.getByText('Salvar'));

    await waitFor(() => {
      expect(screen.getAllByText('Campo obrigatório')).toHaveLength(3);
    });
  });

  it('deve validar tamanho máximo do código', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
      />
    );

    const codigoInput = screen.getByLabelText('Código *');
    await user.type(codigoInput, 'A'.repeat(21));

    await waitFor(() => {
      expect(screen.getByText('Máximo 20 caracteres')).toBeInTheDocument();
    });
  });

  it('deve validar tamanho máximo do nome', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
      />
    );

    const nomeInput = screen.getByLabelText('Nome *');
    await user.type(nomeInput, 'A'.repeat(101));

    await waitFor(() => {
      expect(screen.getByText('Máximo 100 caracteres')).toBeInTheDocument();
    });
  });

  it('deve limpar erros ao corrigir campo', async () => {
    const user = userEvent.setup();
    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
      />
    );

    await user.click(screen.getByText('Salvar'));

    await waitFor(() => {
      expect(screen.getByText('Campo obrigatório')).toBeInTheDocument();
    });

    await user.type(screen.getByLabelText('Código *'), 'SEDE');

    await waitFor(() => {
      expect(screen.queryByText('Campo obrigatório')).not.toBeInTheDocument();
    });
  });

  it('deve exibir erro de código duplicado da API', async () => {
    const user = userEvent.setup();

    server.use(
      rest.post('/api/v1/competencias/:id/series', (req, res, ctx) => {
        return res(
          ctx.status(409),
          ctx.json({
            success: false,
            error: {
              code: 'DUPLICATE_CODE',
              message: 'Código já utilizado nesta competência',
              field: 'codigo',
            },
          })
        );
      })
    );

    render(
      <SerieForm
        mode="create"
        competenciaId={competenciaId}
        onSuccess={onSuccess}
      />
    );

    await user.type(screen.getByLabelText('Código *'), 'SEDE');
    await user.type(screen.getByLabelText('Nome *'), 'Teste');
    await user.selectOptions(screen.getByLabelText('Tipo *'), 'SEDE');
    await user.click(screen.getByText('Salvar'));

    await waitFor(() => {
      expect(
        screen.getByText('Código já utilizado nesta competência')
      ).toBeInTheDocument();
    });
  });
});
```

---

## Cobertura de Testes

### Executar Testes

```bash
# Todos os testes
npm test

# Watch mode
npm test -- --watch

# Com cobertura
npm test -- --coverage

# Específico
npm test -- SerieForm
```

### Relatório Esperado

```
--------------------|---------|----------|---------|---------|
File                | % Stmts | % Branch | % Funcs | % Lines |
--------------------|---------|----------|---------|---------|
SeriesListagem      | 95.5    | 92.8     | 100     | 95.2    |
SerieForm           | 96.2    | 94.5     | 100     | 96.0    |
SerieCard           | 98.0    | 96.3     | 100     | 97.8    |
StatusBadge         | 100     | 100      | 100     | 100     |
--------------------|---------|----------|---------|---------|
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Testing | Versão inicial com primeiros componentes |
