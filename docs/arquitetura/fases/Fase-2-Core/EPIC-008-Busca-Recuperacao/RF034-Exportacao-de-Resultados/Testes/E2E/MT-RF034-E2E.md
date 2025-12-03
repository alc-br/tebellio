# Massa de Teste E2E - RF034

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF034

---

## Dados para Exportacao

```sql
-- 1000 documentos para testes de exportacao
INSERT INTO documentos (tenant_id, numero, tipo, nome, data_registro, livro, pagina, arquivo_pdf)
SELECT
  'tenant-a',
  'EXP-' || generate_series,
  (ARRAY['NASCIMENTO', 'CASAMENTO', 'OBITO'])[1 + (generate_series % 3)],
  'Pessoa Export ' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'A-00' || (1 + (generate_series % 3)),
  generate_series,
  'pdfs/exp-' || generate_series || '.pdf'
FROM generate_series(1, 1000);
```

---

## Arquivos PDF para Download em Lote

```bash
# Criar PDFs de teste
mkdir -p cypress/fixtures/pdfs
for i in {1..100}; do
  echo "%PDF-1.4 Mock PDF $i" > cypress/fixtures/pdfs/exp-$i.pdf
done
```

---

## Cypress Fixtures

```json
{
  "export_config": {
    "formats": ["excel", "csv", "pdf"],
    "max_records": 10000,
    "max_zip_size_mb": 50
  },
  "schedule_config": {
    "frequencies": ["daily", "weekly", "monthly"],
    "destinations": ["email", "folder", "webhook"]
  }
}
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
