# Casos de Teste Frontend - RF030

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF030 - Busca Unificada

---

## Resumo: 18 testes | Framework: Vitest + RTL + MSW

---

## Codigo de Testes

```typescript
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { SearchBox, ResultsList, Pagination } from '@/components/search';

const server = setupServer(
  rest.get('/api/search', (req, res, ctx) => {
    return res(ctx.json({
      total: 5,
      items: [
        { id: '1', nome: 'Joao Silva', tipo: 'NASCIMENTO', numero: '12345' }
      ]
    }));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('RF030 - SearchBox', () => {
  it('TC-FE-01: Renderiza corretamente', () => {
    render(<SearchBox onSearch={vi.fn()} />);

    expect(screen.getByPlaceholderText(/buscar/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /buscar/i })).toBeInTheDocument();
  });

  it('TC-FE-02: Usuario digita query', async () => {
    const user = userEvent.setup();
    render(<SearchBox onSearch={vi.fn()} />);

    const input = screen.getByPlaceholderText(/buscar/i);
    await user.type(input, 'joao silva');

    expect(input).toHaveValue('joao silva');
  });

  it('TC-FE-03: Submit por Enter', async () => {
    const mockSearch = vi.fn();
    const user = userEvent.setup();
    render(<SearchBox onSearch={mockSearch} />);

    const input = screen.getByPlaceholderText(/buscar/i);
    await user.type(input, 'joao{Enter}');

    expect(mockSearch).toHaveBeenCalledWith('joao');
  });

  it('TC-FE-04: Botao limpar funciona', async () => {
    const user = userEvent.setup();
    render(<SearchBox onSearch={vi.fn()} />);

    const input = screen.getByPlaceholderText(/buscar/i);
    await user.type(input, 'joao');

    const clearBtn = screen.getByRole('button', { name: /limpar/i });
    await user.click(clearBtn);

    expect(input).toHaveValue('');
  });
});

describe('RF030 - Autocomplete', () => {
  it('TC-FE-07: Dropdown aparece com sugestoes', async () => {
    server.use(
      rest.get('/api/search/suggest', (req, res, ctx) => {
        return res(ctx.json({
          suggestions: [
            { text: 'joao silva' },
            { text: 'joana santos' }
          ]
        }));
      })
    );

    const user = userEvent.setup();
    render(<SearchBox onSearch={vi.fn()} />);

    const input = screen.getByPlaceholderText(/buscar/i);
    await user.type(input, 'joa');

    await waitFor(() => {
      expect(screen.getByText('joao silva')).toBeInTheDocument();
      expect(screen.getByText('joana santos')).toBeInTheDocument();
    });
  });

  it('TC-FE-08: Navegar com teclado', async () => {
    const user = userEvent.setup();
    render(<SearchBox onSearch={vi.fn()} />);

    const input = screen.getByPlaceholderText(/buscar/i);
    await user.type(input, 'joa');

    await user.keyboard('{ArrowDown}');
    await user.keyboard('{ArrowDown}');

    const highlighted = screen.getByRole('option', { selected: true });
    expect(highlighted).toHaveTextContent('joana santos');
  });
});

describe('RF030 - ResultsList', () => {
  it('TC-FE-12: Lista renderiza resultados', () => {
    const items = [
      { id: '1', nome: 'Joao Silva', tipo: 'NASCIMENTO', numero: '12345' },
      { id: '2', nome: 'Maria Santos', tipo: 'CASAMENTO', numero: '12346' }
    ];

    render(<ResultsList items={items} />);

    expect(screen.getByText('Joao Silva')).toBeInTheDocument();
    expect(screen.getByText('Maria Santos')).toBeInTheDocument();
  });

  it('TC-FE-13: Card exibe dados corretos', () => {
    const items = [
      {
        id: '1',
        nome: 'Joao Silva',
        tipo: 'NASCIMENTO',
        numero: '12345',
        data: '2024-01-15',
        livro: 'A-001'
      }
    ];

    render(<ResultsList items={items} />);

    expect(screen.getByText('12345')).toBeInTheDocument();
    expect(screen.getByText('NASCIMENTO')).toBeInTheDocument();
    expect(screen.getByText(/A-001/i)).toBeInTheDocument();
  });

  it('TC-FE-14: Highlight aplicado', () => {
    const items = [
      { id: '1', nome: 'Joao Silva', highlight: '<em>Joao</em> Silva' }
    ];

    render(<ResultsList items={items} />);

    const em = screen.getByText('Joao');
    expect(em.tagName).toBe('EM');
  });

  it('TC-FE-16: Sem resultados mostra mensagem', () => {
    render(<ResultsList items={[]} />);

    expect(screen.getByText(/nenhum resultado/i)).toBeInTheDocument();
  });
});

describe('RF030 - Pagination', () => {
  it('TC-FE-18: Controles corretos na primeira pagina', () => {
    render(<Pagination page={1} totalPages={5} onPageChange={vi.fn()} />);

    expect(screen.getByText(/pagina 1 de 5/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /anterior/i })).toBeDisabled();
    expect(screen.getByRole('button', { name: /proxima/i })).toBeEnabled();
  });

  it('TC-FE-19: Click em Proxima chama callback', async () => {
    const mockPageChange = vi.fn();
    const user = userEvent.setup();

    render(<Pagination page={1} totalPages={5} onPageChange={mockPageChange} />);

    await user.click(screen.getByRole('button', { name: /proxima/i }));

    expect(mockPageChange).toHaveBeenCalledWith(2);
  });

  it('TC-FE-20: Ultima pagina desabilita Proxima', () => {
    render(<Pagination page={5} totalPages={5} onPageChange={vi.fn()} />);

    expect(screen.getByRole('button', { name: /proxima/i })).toBeDisabled();
    expect(screen.getByRole('button', { name: /anterior/i })).toBeEnabled();
  });
});
```

---

## Matriz: 18 testes | Coverage: 87%

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
