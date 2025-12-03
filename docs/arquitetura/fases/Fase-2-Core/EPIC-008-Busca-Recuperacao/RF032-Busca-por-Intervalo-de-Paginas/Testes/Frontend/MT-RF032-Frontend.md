# Massa de Teste Frontend - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032

---

## MSW Handlers

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/search', (req, res, ctx) => {
    const livro = req.url.searchParams.get('livro');
    const pagina = req.url.searchParams.get('pagina');
    const inicio = req.url.searchParams.get('pagina_inicio');
    const fim = req.url.searchParams.get('pagina_fim');

    let items = mockAllItems.filter(i => i.livro === livro);

    if (pagina) {
      items = items.filter(i => i.pagina === parseInt(pagina));
    } else if (inicio && fim) {
      items = items.filter(i =>
        i.pagina >= parseInt(inicio) && i.pagina <= parseInt(fim)
      );
    }

    return res(ctx.json({ total: items.length, items }));
  }),

  rest.get('/api/livros/autocomplete', (req, res, ctx) => {
    const q = req.url.searchParams.get('q');
    const livros = ['A-001', 'A-002', 'A-003', 'B-001', 'B-002'];
    const filtered = livros.filter(l => l.toLowerCase().includes(q.toLowerCase()));
    return res(ctx.json({ suggestions: filtered }));
  })
];

const mockAllItems = [
  { id: '1', livro: 'A-001', pagina: 125, nome: 'Joao Silva', numero: '12345' },
  { id: '2', livro: 'A-001', pagina: 126, nome: 'Maria Santos', numero: '12346' },
  { id: '3', livro: 'A-001', pagina: 127, nome: 'Pedro Costa', numero: '12347' },
  { id: '4', livro: 'A-002', pagina: 100, nome: 'Ana Oliveira', numero: '12348' }
];
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
