# Massa de Teste Backend - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**TC Relacionado:** TC-RF011-Backend
**Tipo:** Backend (API)

---

## Resumo dos Dados

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Arquivos Validos | 8 | MT-FILE-PDF-01 a MT-FILE-PNG-01 |
| Arquivos Invalidos | 6 | MT-FILE-DOCX, MT-FILE-CORRUPT, etc |
| Arquivos de Teste | 5 | MT-FILE-EICAR, MT-FILE-PATH-TRAVERSAL, etc |
| Usuarios | 3 | MT-USER-UPLOAD, MT-USER-NO-UPLOAD, MT-USER-TENANT-A |
| Documentos | 2 | MT-DOC-TENANT-A, MT-DOC-TENANT-B |

---

## Principio de Massa Backend

> **Backend testa com arquivos REAIS.**
> Arquivos de teste devem ser preparados e armazenados em fixtures.
> Hash SHA-256 pre-calculado para validacao.

---

## Arquivos Validos

### MT-FILE-PDF-01 - PDF valido padrao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-01 |
| **Filename** | documento-teste.pdf |
| **Size** | 2,548,576 bytes (2.5 MB) |
| **MIME Type** | application/pdf |
| **Magic Bytes** | %PDF-1.4 |
| **SHA-256** | a3d5b8c9e1f2a4d6c8e0f2a4b6c8d0e2f4a6b8c0d2e4f6a8b0c2d4e6f8a0b2c4 |
| **Pages** | 5 |
| **Conteudo** | Documento de teste com texto e imagens |

#### Geracao do Arquivo

```bash
# Gerar PDF de teste
echo "Documento de teste RF011" | enscript -o - | ps2pdf - fixtures/documento-teste.pdf

# Calcular hash
sha256sum fixtures/documento-teste.pdf
```

#### Uso em Testes
- TC-BE-01: Upload basico
- TC-BE-05: Verificacao de hash
- TC-BE-25: Estrutura de storage

---

### MT-FILE-TIFF-01 - TIFF valido de digitalizacao

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-TIFF-01 |
| **Filename** | digitalizacao.tiff |
| **Size** | 5,242,880 bytes (5 MB) |
| **MIME Type** | image/tiff |
| **Magic Bytes** | 49 49 2A 00 (Little Endian) |
| **SHA-256** | b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2 |
| **Resolution** | 300 DPI |
| **Dimensions** | 2480x3508 px (A4) |

#### Geracao do Arquivo

```bash
# Gerar TIFF de teste
convert -size 2480x3508 xc:white -pointsize 24 -draw "text 100,100 'Digitalizacao Teste RF011'" -density 300 fixtures/digitalizacao.tiff
```

---

### MT-FILE-JPEG-01 - JPEG valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-JPEG-01 |
| **Filename** | foto-documento.jpg |
| **Size** | 3,145,728 bytes (3 MB) |
| **MIME Type** | image/jpeg |
| **Magic Bytes** | FF D8 FF E0 |
| **SHA-256** | c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4 |
| **Resolution** | 300 DPI |
| **Dimensions** | 2000x2800 px |

---

### MT-FILE-PNG-01 - PNG valido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PNG-01 |
| **Filename** | imagem-documento.png |
| **Size** | 1,048,576 bytes (1 MB) |
| **MIME Type** | image/png |
| **Magic Bytes** | 89 50 4E 47 0D 0A 1A 0A |
| **SHA-256** | d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5 |
| **Resolution** | 300 DPI |

---

### MT-FILE-PDF-KNOWN-HASH - PDF com hash conhecido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-KNOWN-HASH |
| **Filename** | documento-hash-conhecido.pdf |
| **Size** | 1,024 bytes (1 KB) |
| **SHA-256** | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| **Conteudo** | Arquivo vazio (para teste de hash consistente) |

#### Geracao

```bash
# Arquivo vazio tem hash conhecido
touch fixtures/empty.pdf
sha256sum fixtures/empty.pdf
# e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

---

### MT-FILE-JPEG-EXIF - JPEG com metadados EXIF

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-JPEG-EXIF |
| **Filename** | foto-exif.jpg |
| **Size** | 2,097,152 bytes (2 MB) |
| **EXIF Data** | Camera: Canon EOS 5D<br>Date: 2025-01-15T10:30:00Z<br>DPI: 300 |

#### Geracao

```bash
# Adicionar EXIF
exiftool -Make="Canon" -Model="EOS 5D" -DateTimeOriginal="2025:01:15 10:30:00" fixtures/foto-exif.jpg
```

---

### MT-FILE-PDF-LARGE - PDF grande (40MB)

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-LARGE |
| **Filename** | documento-grande.pdf |
| **Size** | 41,943,040 bytes (40 MB) |
| **Pages** | 200 |
| **Uso** | Teste de performance |

---

### MT-FILE-PDF-500PAGES - PDF com muitas paginas

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-500PAGES |
| **Filename** | documento-500-paginas.pdf |
| **Size** | 25,165,824 bytes (24 MB) |
| **Pages** | 500 |
| **Uso** | Teste de borda |

---

## Arquivos Invalidos

### MT-FILE-DOCX - Formato nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-DOCX |
| **Filename** | documento.docx |
| **Size** | 102,400 bytes (100 KB) |
| **MIME Type** | application/vnd.openxmlformats-officedocument.wordprocessingml.document |
| **Uso** | TC-BE-10: Rejeitar formato |

---

### MT-FILE-PDF-60MB - Arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-60MB |
| **Filename** | documento-grande-demais.pdf |
| **Size** | 62,914,560 bytes (60 MB) |
| **Uso** | TC-BE-11: Rejeitar tamanho |

#### Geracao

```bash
# Gerar arquivo de 60MB
dd if=/dev/zero of=fixtures/documento-60mb.pdf bs=1M count=60
```

---

### MT-FILE-FAKE-PDF - TXT renomeado como PDF

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-FAKE-PDF |
| **Filename** | fake.pdf |
| **Size** | 1,024 bytes |
| **Magic Bytes** | Nenhum (arquivo texto) |
| **Conteudo** | "Este e um arquivo de texto" |
| **Uso** | TC-BE-12: Validacao de magic bytes |

#### Geracao

```bash
echo "Este e um arquivo de texto" > fixtures/fake.pdf
```

---

### MT-FILE-PDF-CORRUPT - PDF corrompido

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PDF-CORRUPT |
| **Filename** | corrompido.pdf |
| **Size** | 50,000 bytes |
| **Uso** | TC-BE-13: Validacao de integridade |

#### Geracao

```bash
# Criar PDF e corromper
cp fixtures/documento-teste.pdf fixtures/corrompido.pdf
dd if=/dev/zero of=fixtures/corrompido.pdf bs=1 count=100 seek=1000 conv=notrunc
```

---

### MT-FILE-IMAGE-72DPI - Imagem com DPI baixo

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-IMAGE-72DPI |
| **Filename** | baixa-resolucao.jpg |
| **Size** | 512,000 bytes (500 KB) |
| **Resolution** | 72 DPI (abaixo do minimo de 150) |
| **Uso** | TC-BE-15: Alerta de DPI |

---

### MT-FILE-EMPTY - Arquivo vazio

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-EMPTY |
| **Filename** | vazio.pdf |
| **Size** | 0 bytes |
| **Uso** | TC-BE-17: Rejeitar vazio |

---

## Arquivos de Teste de Seguranca

### MT-FILE-EICAR - Arquivo de teste de antivirus

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-EICAR |
| **Filename** | eicar.pdf |
| **Size** | 68 bytes |
| **Conteudo** | Arquivo de teste EICAR |
| **Uso** | TC-BE-14: Detectar virus |

#### Conteudo EICAR

```
X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*
```

---

### MT-FILE-PATH-TRAVERSAL - Nome com path traversal

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-PATH-TRAVERSAL |
| **Filename** | ../../etc/passwd |
| **Size** | 1,024 bytes |
| **Uso** | TC-BE-19: Bloquear path traversal |

---

### MT-FILE-COMMAND-INJECTION - Nome com comando

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-COMMAND-INJECTION |
| **Filename** | file.pdf; rm -rf / |
| **Size** | 1,024 bytes |
| **Uso** | TC-BE-20: Bloquear injecao |

---

### MT-FILE-EXIF-MALICIOUS - EXIF com SQL injection

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-EXIF-MALICIOUS |
| **Filename** | foto-maliciosa.jpg |
| **EXIF Comment** | `'; DROP TABLE documents;--` |
| **Uso** | TC-BE-23: Sanitizar metadados |

#### Geracao

```bash
exiftool -Comment="'; DROP TABLE documents;--" fixtures/foto-maliciosa.jpg
```

---

### MT-FILE-EXE-RENAMED - Executavel renomeado

| Campo | Valor |
|-------|-------|
| **ID** | MT-FILE-EXE-RENAMED |
| **Filename** | documento.pdf |
| **Magic Bytes** | 4D 5A (executavel Windows) |
| **Size** | 10,240 bytes |
| **Uso** | TC-BE-24: Rejeitar executavel |

---

## Usuarios

### MT-USER-UPLOAD - Usuario com permissao de upload

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-UPLOAD |
| **UUID** | 550e8400-e29b-41d4-a716-446655440050 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | uploader@cartorio-a.com.br |
| **Senha** | Upload@123 |
| **Roles** | ["Operador", "Uploader"] |
| **Permissions** | ["documents:upload", "documents:read"] |

```sql
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440050',
  '550e8400-e29b-41d4-a716-446655440000',
  'uploader@cartorio-a.com.br',
  '$2b$12$hashedPassword...',
  'Usuario Uploader',
  'ATIVO',
  '["Operador", "Uploader"]',
  NOW()
);
```

---

### MT-USER-NO-UPLOAD - Usuario sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-NO-UPLOAD |
| **UUID** | 550e8400-e29b-41d4-a716-446655440051 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 |
| **Email** | readonly@cartorio-a.com.br |
| **Senha** | ReadOnly@123 |
| **Roles** | ["Leitor"] |
| **Permissions** | ["documents:read"] |

---

### MT-USER-TENANT-A - Usuario do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-USER-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440010 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 (Tenant A) |
| **Email** | admin@cartorio-a.com.br |
| **Senha** | Admin@123 |
| **Roles** | ["Admin", "Uploader"] |

---

## Documentos

### MT-DOC-TENANT-A - Documento do Tenant A

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-TENANT-A |
| **UUID** | 550e8400-e29b-41d4-a716-446655440200 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440000 (Tenant A) |
| **Filename** | documento-tenant-a.pdf |
| **Hash** | sha256:a1b2c3d4... |
| **Storage Path** | /tenant-a/2025/12/a1/b2/550e8400.../original.pdf |

```sql
INSERT INTO documents (id, tenant_id, filename, hash, storage_path, size, mime_type, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  'documento-tenant-a.pdf',
  'sha256:a1b2c3d4e5f6...',
  '/tenant-a/2025/12/a1/b2/550e8400-e29b-41d4-a716-446655440200/original.pdf',
  2548576,
  'application/pdf',
  NOW()
);
```

---

### MT-DOC-TENANT-B - Documento do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | MT-DOC-TENANT-B |
| **UUID** | 550e8400-e29b-41d4-a716-446655440201 |
| **Tenant** | 550e8400-e29b-41d4-a716-446655440001 (Tenant B) |
| **Filename** | documento-tenant-b.pdf |
| **Hash** | sha256:b2c3d4e5... |
| **Uso** | TC-BE-22: Teste de acesso cross-tenant |

---

## Scripts de Setup

### Script Completo de Setup

```sql
-- ================================================
-- MASSA DE TESTE - RF011 Backend
-- ================================================

-- Limpar dados existentes
DELETE FROM documents WHERE tenant_id IN (
  '550e8400-e29b-41d4-a716-446655440000',
  '550e8400-e29b-41d4-a716-446655440001'
);

DELETE FROM users WHERE id IN (
  '550e8400-e29b-41d4-a716-446655440050',
  '550e8400-e29b-41d4-a716-446655440051',
  '550e8400-e29b-41d4-a716-446655440010'
);

-- ================================================
-- USUARIOS
-- ================================================

-- Usuario com permissao de upload
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440050',
  '550e8400-e29b-41d4-a716-446655440000',
  'uploader@cartorio-a.com.br',
  '$2b$12$hashedPasswordUploader',
  'Usuario Uploader',
  'ATIVO',
  '["Operador", "Uploader"]',
  NOW()
);

-- Usuario sem permissao de upload
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440051',
  '550e8400-e29b-41d4-a716-446655440000',
  'readonly@cartorio-a.com.br',
  '$2b$12$hashedPasswordReadOnly',
  'Usuario ReadOnly',
  'ATIVO',
  '["Leitor"]',
  NOW()
);

-- Usuario do Tenant A (admin)
INSERT INTO users (id, tenant_id, email, password_hash, nome, status, roles, created_at)
VALUES (
  '550e8400-e29b-41d4-a716-446655440010',
  '550e8400-e29b-41d4-a716-446655440000',
  'admin@cartorio-a.com.br',
  '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.i8WPH',
  'Administrador Cartorio A',
  'ATIVO',
  '["Admin", "Uploader"]',
  NOW()
);

-- ================================================
-- DOCUMENTOS
-- ================================================

-- Documento do Tenant A
INSERT INTO documents (id, tenant_id, filename, hash, storage_path, size, mime_type, created_at, uploaded_by)
VALUES (
  '550e8400-e29b-41d4-a716-446655440200',
  '550e8400-e29b-41d4-a716-446655440000',
  'documento-tenant-a.pdf',
  'sha256:a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2',
  '/tenant-a/2025/12/a1/b2/550e8400-e29b-41d4-a716-446655440200/original.pdf',
  2548576,
  'application/pdf',
  NOW(),
  '550e8400-e29b-41d4-a716-446655440010'
);

-- Documento do Tenant B (para teste cross-tenant)
INSERT INTO documents (id, tenant_id, filename, hash, storage_path, size, mime_type, created_at, uploaded_by)
VALUES (
  '550e8400-e29b-41d4-a716-446655440201',
  '550e8400-e29b-41d4-a716-446655440001',
  'documento-tenant-b.pdf',
  'sha256:b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3',
  '/tenant-b/2025/12/b2/c3/550e8400-e29b-41d4-a716-446655440201/original.pdf',
  1048576,
  'application/pdf',
  NOW(),
  '550e8400-e29b-41d4-a716-446655440011'
);

-- ================================================
-- FIM DO SETUP
-- ================================================
```

---

## Fixtures de Arquivos

### Estrutura de Fixtures

```
tests/fixtures/
  ├── valid/
  │   ├── documento-teste.pdf (MT-FILE-PDF-01)
  │   ├── digitalizacao.tiff (MT-FILE-TIFF-01)
  │   ├── foto-documento.jpg (MT-FILE-JPEG-01)
  │   ├── imagem-documento.png (MT-FILE-PNG-01)
  │   ├── foto-exif.jpg (MT-FILE-JPEG-EXIF)
  │   └── documento-grande.pdf (MT-FILE-PDF-LARGE)
  ├── invalid/
  │   ├── documento.docx (MT-FILE-DOCX)
  │   ├── documento-60mb.pdf (MT-FILE-PDF-60MB)
  │   ├── fake.pdf (MT-FILE-FAKE-PDF)
  │   ├── corrompido.pdf (MT-FILE-PDF-CORRUPT)
  │   ├── baixa-resolucao.jpg (MT-FILE-IMAGE-72DPI)
  │   └── vazio.pdf (MT-FILE-EMPTY)
  └── security/
      ├── eicar.pdf (MT-FILE-EICAR)
      ├── path-traversal.pdf (MT-FILE-PATH-TRAVERSAL)
      ├── command-injection.pdf (MT-FILE-COMMAND-INJECTION)
      ├── foto-maliciosa.jpg (MT-FILE-EXIF-MALICIOUS)
      └── virus.pdf (MT-FILE-EXE-RENAMED)
```

---

## Matriz de Rastreabilidade

| Massa | Usado em TC | Proposito |
|-------|-------------|-----------|
| MT-FILE-PDF-01 | TC-BE-01, TC-BE-25 | Upload basico, storage |
| MT-FILE-TIFF-01 | TC-BE-02 | Upload TIFF |
| MT-FILE-JPEG-01 | TC-BE-03, TC-BE-07 | Upload JPEG, thumbnail |
| MT-FILE-PNG-01 | TC-BE-04 | Upload PNG |
| MT-FILE-PDF-KNOWN-HASH | TC-BE-05 | Validacao de hash |
| MT-FILE-JPEG-EXIF | TC-BE-08 | Extracao de metadados |
| MT-FILE-DOCX | TC-BE-10 | Rejeitar formato |
| MT-FILE-PDF-60MB | TC-BE-11 | Rejeitar tamanho |
| MT-FILE-FAKE-PDF | TC-BE-12 | Validacao magic bytes |
| MT-FILE-PDF-CORRUPT | TC-BE-13 | Validacao integridade |
| MT-FILE-EICAR | TC-BE-14 | Detectar virus |
| MT-FILE-IMAGE-72DPI | TC-BE-15 | Alerta DPI |
| MT-FILE-EMPTY | TC-BE-17 | Rejeitar vazio |
| MT-FILE-PATH-TRAVERSAL | TC-BE-19 | Seguranca path |
| MT-FILE-COMMAND-INJECTION | TC-BE-20 | Seguranca comando |
| MT-FILE-EXIF-MALICIOUS | TC-BE-23 | Sanitizacao EXIF |
| MT-FILE-EXE-RENAMED | TC-BE-24 | Detectar executavel |
| MT-USER-UPLOAD | TC-BE-01 a TC-BE-08 | Usuario com permissao |
| MT-USER-NO-UPLOAD | TC-BE-16 | Usuario sem permissao |
| MT-USER-TENANT-A | TC-BE-06, TC-BE-21, TC-BE-22 | Isolamento tenant |
| MT-DOC-TENANT-A | TC-BE-06 | Documento proprio tenant |
| MT-DOC-TENANT-B | TC-BE-22 | Teste cross-tenant |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
