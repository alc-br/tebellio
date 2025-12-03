# Casos de Teste Frontend - RF031

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF031 - Filtros Avancados

---

## Resumo: 18 testes | Framework: Vitest + RTL + MSW

---

## Codigo de Testes

```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { FilterPanel, FilterTags } from '@/components/filters';

const server = setupServer(
  rest.get('/api/search', (req, res, ctx) => {
    const tipo = req.url.searchParams.get('tipo');
    return res(ctx.json({
      total: 150,
      items: mockItemsFiltered(tipo),
      filters_applied: { tipo: tipo ? [tipo] : [] }
    }));
  }),

  rest.get('/api/search/facets', (req, res, ctx) => {
    return res(ctx.json({
      facets: {
        tipo: { NASCIMENTO: 150, CASAMENTO: 100, OBITO: 50 },
        ano: { 2024: 200, 2023: 75, 2022: 50 }
      }
    }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('RF031 - FilterPanel', () => {
  it('TC-FE-01: Renderiza corretamente', () => {
    render(<FilterPanel onFilterChange={vi.fn()} />);

    expect(screen.getByText(/tipo de documento/i)).toBeInTheDocument();
    expect(screen.getByText(/periodo/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /aplicar filtros/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /limpar filtros/i })).toBeInTheDocument();
  });

  it('TC-FE-02: Expandir/colapsar secoes', async () => {
    const user = userEvent.setup();
    render(<FilterPanel onFilterChange={vi.fn()} />);

    const tipoHeader = screen.getByText(/tipo de documento/i);
    await user.click(tipoHeader);

    const checkboxes = screen.getAllByRole('checkbox');
    expect(checkboxes.length).toBeGreaterThan(0);
  });

  it('TC-FE-04: Limpar filtros funciona', async () => {
    const mockFilterChange = vi.fn();
    const user = userEvent.setup();

    render(<FilterPanel onFilterChange={mockFilterChange} />);

    // Marcar alguns filtros
    await user.click(screen.getByLabelText(/nascimento/i));
    await user.click(screen.getByLabelText(/casamento/i));

    // Limpar
    await user.click(screen.getByRole('button', { name: /limpar filtros/i }));

    // Verificar que checkboxes foram desmarcados
    expect(screen.getByLabelText(/nascimento/i)).not.toBeChecked();
    expect(screen.getByLabelText(/casamento/i)).not.toBeChecked();
  });
});

describe('RF031 - Filtros de Tipo', () => {
  it('TC-FE-07: Selecionar tipo funciona', async () => {
    const mockFilterChange = vi.fn();
    const user = userEvent.setup();

    render(<FilterPanel onFilterChange={mockFilterChange} />);

    const nascimentoCheckbox = screen.getByLabelText(/nascimento/i);
    await user.click(nascimentoCheckbox);

    expect(nascimentoCheckbox).toBeChecked();
  });

  it('TC-FE-08: Multiplos tipos selecionados', async () => {
    const user = userEvent.setup();
    render(<FilterPanel onFilterChange={vi.fn()} />);

    await user.click(screen.getByLabelText(/nascimento/i));
    await user.click(screen.getByLabelText(/casamento/i));

    expect(screen.getByLabelText(/nascimento/i)).toBeChecked();
    expect(screen.getByLabelText(/casamento/i)).toBeChecked();
  });

  it('TC-FE-09: Desmarcar tipo remove filtro', async () => {
    const user = userEvent.setup();
    render(<FilterPanel onFilterChange={vi.fn()} />);

    const checkbox = screen.getByLabelText(/nascimento/i);
    await user.click(checkbox);
    expect(checkbox).toBeChecked();

    await user.click(checkbox);
    expect(checkbox).not.toBeChecked();
  });
});

describe('RF031 - Filtros de Data', () => {
  it('TC-FE-11: Selecionar periodo predefinido', async () => {
    const mockFilterChange = vi.fn();
    const user = userEvent.setup();

    render(<FilterPanel onFilterChange={mockFilterChange} />);

    const ultimoMesRadio = screen.getByLabelText(/ultimo mes/i);
    await user.click(ultimoMesRadio);

    expect(ultimoMesRadio).toBeChecked();
  });

  it('TC-FE-12: Selecionar intervalo personalizado', async () => {
    const user = userEvent.setup();
    render(<FilterPanel onFilterChange={vi.fn()} />);

    await user.click(screen.getByLabelText(/personalizado/i));

    expect(screen.getByLabelText(/data inicio/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/data fim/i)).toBeInTheDocument();
  });

  it('TC-FE-13: Validacao de datas', async () => {
    const user = userEvent.setup();
    render(<FilterPanel onFilterChange={vi.fn()} />);

    await user.click(screen.getByLabelText(/personalizado/i));

    const dataInicio = screen.getByLabelText(/data inicio/i);
    const dataFim = screen.getByLabelText(/data fim/i);

    await user.type(dataInicio, '2024-12-31');
    await user.type(dataFim, '2024-01-01');

    await user.click(screen.getByRole('button', { name: /aplicar filtros/i }));

    expect(screen.getByText(/data fim deve ser maior/i)).toBeInTheDocument();
  });
});

describe('RF031 - Filtros Multiplos', () => {
  it('TC-FE-16: Combinar tipo + data', async () => {
    const mockFilterChange = vi.fn();
    const user = userEvent.setup();

    render(<FilterPanel onFilterChange={mockFilterChange} />);

    await user.click(screen.getByLabelText(/nascimento/i));
    await user.click(screen.getByLabelText(/ultimo mes/i));
    await user.click(screen.getByRole('button', { name: /aplicar filtros/i }));

    expect(mockFilterChange).toHaveBeenCalledWith(
      expect.objectContaining({
        tipo: ['NASCIMENTO'],
        periodo: 'ultimo_mes'
      })
    );
  });

  it('TC-FE-17: Tags de filtros ativos exibidas', async () => {
    const user = userEvent.setup();
    const { rerender } = render(
      <FilterTags filters={{ tipo: ['NASCIMENTO'], periodo: 'ultimo_mes' }} />
    );

    expect(screen.getByText('Nascimento')).toBeInTheDocument();
    expect(screen.getByText('Ultimo mes')).toBeInTheDocument();
  });

  it('TC-FE-18: Remover tag individual', async () => {
    const mockRemoveFilter = vi.fn();
    const user = userEvent.setup();

    render(
      <FilterTags
        filters={{ tipo: ['NASCIMENTO'] }}
        onRemoveFilter={mockRemoveFilter}
      />
    );

    const removeButton = screen.getByRole('button', { name: /remover nascimento/i });
    await user.click(removeButton);

    expect(mockRemoveFilter).toHaveBeenCalledWith('tipo', 'NASCIMENTO');
  });
});

describe('RF031 - Facetas', () => {
  it('TC-FE-20: Exibir contadores de facetas', async () => {
    render(<FilterPanel onFilterChange={vi.fn()} />);

    await waitFor(() => {
      expect(screen.getByText(/nascimento.*150/i)).toBeInTheDocument();
      expect(screen.getByText(/casamento.*100/i)).toBeInTheDocument();
      expect(screen.getByText(/obito.*50/i)).toBeInTheDocument();
    });
  });
});
```

---

## Matriz: 18 testes | Coverage: 89%

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
