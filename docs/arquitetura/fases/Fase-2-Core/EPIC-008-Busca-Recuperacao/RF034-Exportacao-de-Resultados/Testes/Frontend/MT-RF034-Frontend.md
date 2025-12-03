# Massa de Teste Frontend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## MSW Handlers

```typescript
export const handlers = [
  rest.post('/api/export/excel', (req, res, ctx) => {
    return res(
      ctx.set('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
      ctx.set('Content-Disposition', 'attachment; filename=export.xlsx'),
      ctx.body(mockExcelBuffer)
    );
  }),

  rest.post('/api/export/csv', (req, res, ctx) => {
    return res(
      ctx.set('Content-Type', 'text/csv'),
      ctx.body('numero,tipo,nome\n12345,NASCIMENTO,Joao Silva')
    );
  }),

  rest.post('/api/export/pdf', (req, res, ctx) => {
    return res(
      ctx.set('Content-Type', 'application/pdf'),
      ctx.body(mockPdfBuffer)
    );
  }),

  rest.post('/api/export/batch-download', (req, res, ctx) => {
    return res(
      ctx.status(202),
      ctx.json({
        job_id: 'job-123',
        status: 'processing'
      })
    );
  })
];
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
