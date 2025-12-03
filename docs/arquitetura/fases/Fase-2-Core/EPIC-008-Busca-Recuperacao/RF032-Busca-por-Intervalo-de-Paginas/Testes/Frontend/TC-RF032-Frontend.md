# Casos de Teste Frontend - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032

---

## Resumo: 12 testes | Framework: Vitest + RTL + MSW

---

## Codigo de Testes

```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { PageRangeFilter } from '@/components/filters';

const server = setupServer(
  rest.get('/api/search', (req, res, ctx) => {
    const livro = req.url.searchParams.get('livro');
    const pagina = req.url.searchParams.get('pagina');
    const pagina_inicio = req.url.searchParams.get('pagina_inicio');
    const pagina_fim = req.url.searchParams.get('pagina_fim');

    let items = mockAllItems.filter(i => i.livro === livro);

    if (pagina) {
      items = items.filter(i => i.pagina === parseInt(pagina));
    } else if (pagina_inicio && pagina_fim) {
      items = items.filter(i =>
        i.pagina >= parseInt(pagina_inicio) &&
        i.pagina <= parseInt(pagina_fim)
      );
    }

    return res(ctx.json({ total: items.length, items }));
  })
);

describe('RF032 - PageRangeFilter', () => {
  it('TC-FE-01: Renderiza corretamente', () => {
    render(<PageRangeFilter onSearch={vi.fn()} />);

    expect(screen.getByLabelText(/livro/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/pagina inicial/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/pagina final/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /buscar/i })).toBeInTheDocument();
  });

  it('TC-FE-02: Busca por pagina exata funciona', async () => {
    const mockSearch = vi.fn();
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={mockSearch} />);

    await user.type(screen.getByLabelText(/livro/i), 'A-001');
    await user.type(screen.getByLabelText(/pagina/i), '125');
    await user.click(screen.getByRole('button', { name: /buscar/i }));

    expect(mockSearch).toHaveBeenCalledWith({
      livro: 'A-001',
      pagina: 125
    });
  });

  it('TC-FE-03: Busca por intervalo funciona', async () => {
    const mockSearch = vi.fn();
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={mockSearch} />);

    await user.type(screen.getByLabelText(/livro/i), 'A-001');
    await user.type(screen.getByLabelText(/pagina inicial/i), '100');
    await user.type(screen.getByLabelText(/pagina final/i), '150');
    await user.click(screen.getByRole('button', { name: /buscar/i }));

    expect(mockSearch).toHaveBeenCalledWith({
      livro: 'A-001',
      pagina_inicio: 100,
      pagina_fim: 150
    });
  });

  it('TC-FE-04: Validacao inicio > fim', async () => {
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={vi.fn()} />);

    await user.type(screen.getByLabelText(/livro/i), 'A-001');
    await user.type(screen.getByLabelText(/pagina inicial/i), '150');
    await user.type(screen.getByLabelText(/pagina final/i), '100');
    await user.click(screen.getByRole('button', { name: /buscar/i }));

    expect(screen.getByText(/pagina inicial deve ser menor/i)).toBeInTheDocument();
  });

  it('TC-FE-05: Validacao livro obrigatorio', async () => {
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={vi.fn()} />);

    await user.type(screen.getByLabelText(/pagina/i), '125');
    await user.click(screen.getByRole('button', { name: /buscar/i }));

    expect(screen.getByText(/livro e obrigatorio/i)).toBeInTheDocument();
  });

  it('TC-FE-06: Autocomplete de livros funciona', async () => {
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={vi.fn()} />);

    const input = screen.getByLabelText(/livro/i);
    await user.type(input, 'A');

    await waitFor(() => {
      expect(screen.getByText('A-001')).toBeInTheDocument();
      expect(screen.getByText('A-002')).toBeInTheDocument();
    });
  });

  it('TC-FE-07: Limpar filtro funciona', async () => {
    const user = userEvent.setup();

    render(<PageRangeFilter onSearch={vi.fn()} />);

    await user.type(screen.getByLabelText(/livro/i), 'A-001');
    await user.type(screen.getByLabelText(/pagina/i), '125');

    await user.click(screen.getByRole('button', { name: /limpar/i }));

    expect(screen.getByLabelText(/livro/i)).toHaveValue('');
    expect(screen.getByLabelText(/pagina/i)).toHaveValue('');
  });
});
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
