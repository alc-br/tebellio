# Massa de Teste Backend - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Documentos para Exportacao

```sql
INSERT INTO documentos (tenant_id, numero, tipo, nome, data_registro, livro, pagina)
SELECT
  'tenant-a',
  'DOC-' || generate_series,
  (ARRAY['NASCIMENTO', 'CASAMENTO', 'OBITO'])[1 + (generate_series % 3)],
  'Pessoa ' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'A-001',
  generate_series
FROM generate_series(1, 1000);
```

---

## Templates de Exportacao

```typescript
const exportTemplates = {
  excel: {
    default_columns: ['numero', 'tipo', 'nome', 'data_registro', 'livro', 'pagina'],
    max_rows: 10000
  },
  csv: {
    delimiter: ',',
    encoding: 'utf-8-bom'
  },
  pdf: {
    templates: ['lista-simples', 'detalhado', 'com-thumbnails']
  }
};
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
