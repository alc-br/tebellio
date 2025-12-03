# Massa de Teste E2E - RF031

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF031

---

## Dados Reais: 500 documentos | 2 tenants

---

## Seed Staging

```sql
-- Tenant A: Distribuicao por tipo
INSERT INTO documentos (tenant_id, tipo, nome, numero, data_registro, livro)
SELECT
  'tenant-a',
  tipo,
  'Pessoa ' || tipo || ' ' || generate_series,
  tipo || '-' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  CASE
    WHEN tipo = 'NASCIMENTO' THEN 'A-00' || (1 + (generate_series % 3))
    WHEN tipo = 'CASAMENTO' THEN 'B-00' || (1 + (generate_series % 2))
    ELSE 'C-001'
  END
FROM
  generate_series(1, 50) AS generate_series,
  (VALUES ('NASCIMENTO'), ('CASAMENTO'), ('OBITO')) AS t(tipo);

-- Tenant B: Distribuicao similar
INSERT INTO documentos (tenant_id, tipo, nome, numero, data_registro, livro)
SELECT
  'tenant-b',
  tipo,
  'Pessoa B ' || tipo || ' ' || generate_series,
  'B-' || tipo || '-' || generate_series,
  '2024-01-01'::date + (generate_series || ' days')::interval,
  'L-001'
FROM
  generate_series(1, 30) AS generate_series,
  (VALUES ('NASCIMENTO'), ('CASAMENTO'), ('OBITO')) AS t(tipo);
```

---

## Elasticsearch Index

```bash
# Reindexar tudo
curl -X POST localhost:9200/ged_documentos/_doc/_bulk -H 'Content-Type: application/json' --data-binary @bulk-docs.ndjson

# Verificar contagens
curl -X GET "localhost:9200/ged_documentos/_count?q=tipo:NASCIMENTO"
curl -X GET "localhost:9200/ged_documentos/_count?q=tipo:CASAMENTO"
```

---

## Cypress Fixtures

```json
{
  "usuarios": {
    "adminA": {
      "email": "admin@cartorio-a.com.br",
      "password": "Admin@123",
      "tenant_id": "tenant-a"
    }
  },
  "facetas_esperadas": {
    "tipo": {
      "NASCIMENTO": 150,
      "CASAMENTO": 100,
      "OBITO": 50
    }
  }
}
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
