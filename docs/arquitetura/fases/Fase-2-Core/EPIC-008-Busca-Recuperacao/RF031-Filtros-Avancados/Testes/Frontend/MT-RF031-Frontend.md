# Massa de Teste Frontend - RF031

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF031

---

## MSW Handlers

```typescript
import { rest } from 'msw';

export const handlers = [
  rest.get('/api/search', (req, res, ctx) => {
    const tipo = req.url.searchParams.get('tipo');
    const periodo = req.url.searchParams.get('periodo');

    let items = mockAllItems;

    // Aplicar filtros
    if (tipo) {
      const tipos = tipo.split(',');
      items = items.filter(i => tipos.includes(i.tipo));
    }

    if (periodo === 'ultimo_mes') {
      const hoje = new Date();
      const umMesAtras = new Date();
      umMesAtras.setMonth(hoje.getMonth() - 1);
      items = items.filter(i => new Date(i.data_registro) >= umMesAtras);
    }

    return res(ctx.json({
      total: items.length,
      items: items,
      filters_applied: {
        tipo: tipo ? tipo.split(',') : [],
        periodo: periodo || null
      }
    }));
  }),

  rest.get('/api/search/facets', (req, res, ctx) => {
    return res(ctx.json({
      facets: {
        tipo: {
          NASCIMENTO: 150,
          CASAMENTO: 100,
          OBITO: 50
        },
        ano: {
          2024: 200,
          2023: 75,
          2022: 50
        },
        livro: {
          'A-001': 100,
          'A-002': 80,
          'B-001': 70,
          'C-001': 50
        },
        competencia: {
          CIVIL: 280,
          JUDICIAL: 20
        }
      }
    }));
  })
];

const mockAllItems = [
  { id: '1', tipo: 'NASCIMENTO', nome: 'Joao Silva', data_registro: '2024-11-15', livro: 'A-001' },
  { id: '2', tipo: 'NASCIMENTO', nome: 'Maria Santos', data_registro: '2024-11-20', livro: 'A-001' },
  { id: '3', tipo: 'CASAMENTO', nome: 'Pedro e Ana', data_registro: '2024-10-10', livro: 'B-001' },
  { id: '4', tipo: 'OBITO', nome: 'Carlos Souza', data_registro: '2024-09-05', livro: 'C-001' },
  { id: '5', tipo: 'NASCIMENTO', nome: 'Julia Costa', data_registro: '2023-12-01', livro: 'A-002' }
];

function mockItemsFiltered(tipo: string | null) {
  if (!tipo) return mockAllItems;
  return mockAllItems.filter(i => i.tipo === tipo);
}
```

---

## Fixtures para Testes

```typescript
export const mockFilters = {
  empty: {},

  singleType: {
    tipo: ['NASCIMENTO']
  },

  multipleTypes: {
    tipo: ['NASCIMENTO', 'CASAMENTO']
  },

  withDate: {
    tipo: ['NASCIMENTO'],
    periodo: 'ultimo_mes'
  },

  allFilters: {
    tipo: ['NASCIMENTO'],
    periodo: 'ultimo_mes',
    livro: ['A-001'],
    competencia: ['CIVIL']
  }
};

export const mockFacets = {
  tipo: {
    NASCIMENTO: 150,
    CASAMENTO: 100,
    OBITO: 50
  },
  ano: {
    2024: 200,
    2023: 75,
    2022: 50
  }
};
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
