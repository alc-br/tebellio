# Massa de Teste Frontend - RF030

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF030

---

## MSW Handlers

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/search', (req, res, ctx) => {
    const q = req.url.searchParams.get('q');
    return res(ctx.json({
      query: q,
      total: mockItems.length,
      items: mockItems
    }));
  }),

  rest.get('/api/search/suggest', (req, res, ctx) => {
    return res(ctx.json({
      suggestions: mockSuggestions
    }));
  })
];

const mockItems = [
  { id: '1', nome: 'Joao Silva', tipo: 'NASCIMENTO', numero: '12345' },
  { id: '2', nome: 'Maria Santos', tipo: 'CASAMENTO', numero: '12346' }
];

const mockSuggestions = [
  { text: 'joao silva', score: 5 },
  { text: 'joana santos', score: 3 }
];
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
