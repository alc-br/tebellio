# Massa de Teste E2E - RF030

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF030

---

## Dados Reais: 500 documentos | 2 tenants

---

## Seed Staging

```sql
-- Tenant A: 300 docs
INSERT INTO documentos (tenant_id, nome, tipo, numero, data_registro)
SELECT
  'tenant-a',
  'Pessoa ' || generate_series,
  (ARRAY['NASCIMENTO', 'CASAMENTO', 'OBITO'])[floor(random() * 3 + 1)],
  'DOC-' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval
FROM generate_series(1, 300);

-- Tenant B: 200 docs
INSERT INTO documentos (tenant_id, nome, tipo, numero, data_registro)
SELECT
  'tenant-b',
  'Pessoa B' || generate_series,
  (ARRAY['NASCIMENTO', 'CASAMENTO'])[floor(random() * 2 + 1)],
  'DOC-B-' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval
FROM generate_series(1, 200);
```

---

## Elasticsearch Index

```bash
curl -X POST localhost:9200/_bulk -H 'Content-Type: application/json' --data-binary @bulk-docs.ndjson
```

---

## Cypress Fixtures

```json
{
  "usuarios": {
    "adminA": {
      "email": "admin@cartorio-a.com.br",
      "password": "Admin@123"
    }
  }
}
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
