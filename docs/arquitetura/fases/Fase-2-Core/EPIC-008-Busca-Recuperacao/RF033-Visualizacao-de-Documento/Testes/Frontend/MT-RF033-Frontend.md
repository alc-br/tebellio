# Massa de Teste Frontend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## MSW Handlers

```typescript
export const handlers = [
  rest.get('/api/documentos/:id', (req, res, ctx) => {
    const { id } = req.params;
    const doc = mockDocuments[id];

    if (!doc) {
      return res(ctx.status(404), ctx.json({ error: 'Not found' }));
    }

    return res(ctx.json(doc));
  }),

  rest.get('/api/documentos/:id/download', (req, res, ctx) => {
    return res(
      ctx.set('Content-Type', 'application/pdf'),
      ctx.set('Content-Disposition', 'attachment; filename=doc.pdf'),
      ctx.body(mockPdfBuffer)
    );
  }),

  rest.get('/api/documentos/:id/thumbnail', (req, res, ctx) => {
    return res(
      ctx.set('Content-Type', 'image/jpeg'),
      ctx.body(mockJpegBuffer)
    );
  })
];

const mockDocuments = {
  'doc-001': {
    id: 'doc-001',
    numero: '12345',
    tipo: 'NASCIMENTO',
    nome: 'Joao Silva',
    data_registro: '2024-01-15',
    livro: 'A-001',
    pagina: 125
  }
};
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
