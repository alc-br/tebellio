# Massa de Teste E2E - RF032

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF032

---

## Dados Reais: 2500 documentos | 5 livros

---

## Seed Staging

```sql
-- Livros A-001 a A-005, 500 paginas cada
INSERT INTO documentos (tenant_id, livro, pagina, numero, tipo, nome, data_registro)
SELECT
  'tenant-a',
  'A-00' || livro_num,
  pagina_num,
  'DOC-' || livro_num || '-' || pagina_num,
  'NASCIMENTO',
  'Pessoa Livro ' || livro_num || ' Pag ' || pagina_num,
  '2024-01-01'::date
FROM
  generate_series(1, 5) AS livro_num,
  generate_series(1, 500) AS pagina_num;
```

---

## Cypress Fixtures

```json
{
  "livros_esperados": ["A-001", "A-002", "A-003", "A-004", "A-005"],
  "paginas_por_livro": 500,
  "intervalo_teste": {
    "livro": "A-001",
    "inicio": 100,
    "fim": 150,
    "documentos_esperados": 51
  }
}
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
