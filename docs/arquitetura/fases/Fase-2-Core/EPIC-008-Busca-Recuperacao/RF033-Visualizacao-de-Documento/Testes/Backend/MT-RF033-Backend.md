# Massa de Teste Backend - RF033

**Versao:** 1.0 | **Data:** 2025-12-01 | **RF:** RF033

---

## Documentos de Teste

```sql
INSERT INTO documentos (id, tenant_id, numero, tipo, nome, livro, pagina, arquivo_pdf, arquivo_thumbnail)
VALUES
('doc-001', 'tenant-a', '12345', 'NASCIMENTO', 'Joao Silva', 'A-001', 125, 'pdfs/doc-001.pdf', 'thumbs/doc-001.jpg'),
('doc-002', 'tenant-a', '12346', 'CASAMENTO', 'Maria Santos', 'B-001', 50, 'pdfs/doc-002.pdf', 'thumbs/doc-002.jpg'),
('doc-003', 'tenant-b', '20001', 'NASCIMENTO', 'Pedro Costa', 'A-001', 30, 'pdfs/doc-003.pdf', 'thumbs/doc-003.jpg');
```

---

## Arquivos Mockados

```typescript
// Mock storage service
class MockStorageService {
  async getFile(path: string): Promise<Buffer> {
    if (path.endsWith('.pdf')) {
      return Buffer.from('%PDF-1.4...'); // Mock PDF
    }
    if (path.endsWith('.jpg')) {
      return Buffer.from('FFD8FFE0...', 'hex'); // Mock JPEG
    }
    throw new Error('File not found');
  }
}
```

---

## Historico

| Versao | Data | Autor |
|--------|------|-------|
| 1.0 | 2025-12-01 | Agente Architect |
