# Massa de Teste E2E - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Documentos de Teste

```sql
-- Documento simples
INSERT INTO documentos VALUES ('doc-001', 'tenant-a', '12345', 'NASCIMENTO', 'Joao Silva', 'A-001', 125, 'pdfs/doc-001.pdf', 1);

-- Documento multipaginas
INSERT INTO documentos VALUES ('doc-multipaginas', 'tenant-a', '99999', 'NASCIMENTO', 'Maria Santos', 'A-002', 200, 'pdfs/doc-multi.pdf', 5);
```

---

## Arquivos PDF

```bash
# Colocar PDFs de teste em:
cypress/fixtures/pdfs/doc-001.pdf
cypress/fixtures/pdfs/doc-multi.pdf
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
