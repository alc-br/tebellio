# Cenarios de Teste E2E - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**Tipo de Teste:** End-to-End (E2E)
**Status:** Pronto para Execucao

---

## Indice de Cenarios E2E

| ID | Cenario | UC Relacionado | Prioridade |
|----|---------|----------------|------------|
| CN-E2E-001 | Upload completo de PDF via drag-and-drop | UC01, UC02, UC03 | CRITICA |
| CN-E2E-002 | Upload completo de TIFF via selecao de arquivo | UC01, UC02, UC03 | CRITICA |
| CN-E2E-003 | Upload completo de JPG via drag-and-drop | UC01, UC02, UC03 | ALTA |
| CN-E2E-004 | Upload completo de PNG via selecao de arquivo | UC01, UC02, UC03 | ALTA |
| CN-E2E-005 | Rejeicao de arquivo com formato invalido | UC01, UC02 | CRITICA |
| CN-E2E-006 | Rejeicao de arquivo acima de 50MB | UC01, UC02 | CRITICA |
| CN-E2E-007 | Upload com validacao de magic bytes PDF | UC01, UC02 | ALTA |
| CN-E2E-008 | Upload com validacao de magic bytes TIFF | UC01, UC02 | ALTA |
| CN-E2E-009 | Upload com validacao de magic bytes JPEG | UC01, UC02 | ALTA |
| CN-E2E-010 | Upload com validacao de magic bytes PNG | UC01, UC02 | ALTA |
| CN-E2E-011 | Processamento completo com armazenamento no S3/MinIO | UC03 | CRITICA |
| CN-E2E-012 | Geracao de thumbnail apos upload | UC03 | ALTA |
| CN-E2E-013 | Extracao de metadados EXIF | UC03 | MEDIA |
| CN-E2E-014 | Verificacao de integridade SHA-256 | UC02 | CRITICA |
| CN-E2E-015 | Indexacao no banco de dados apos processamento | UC03 | CRITICA |
| CN-E2E-016 | Substituicao de arquivo existente com versionamento | UC04 | ALTA |
| CN-E2E-017 | Cancelamento de upload em andamento | UC05 | MEDIA |
| CN-E2E-018 | Retomada de upload apos falha de conexao | UC01 | ALTA |
| CN-E2E-019 | Upload multiplo de arquivos sequencialmente | UC01, UC02, UC03 | MEDIA |
| CN-E2E-020 | Validacao de resolucao minima (150 DPI) | UC02 | ALTA |
| CN-E2E-021 | Upload com alerta de resolucao baixa | UC02 | MEDIA |
| CN-E2E-022 | Verificacao de estrutura de pastas no storage | UC03 | ALTA |
| CN-E2E-023 | Upload de PDF multipaginas | UC01, UC02, UC03 | ALTA |
| CN-E2E-024 | Bloqueio de substituicao de ato assinado | UC04 | CRITICA |
| CN-E2E-025 | Upload com verificacao de duplicacao (hash) | UC02 | MEDIA |

---

## CN-E2E-001: Upload completo de PDF via drag-and-drop

### Objetivo
Validar o fluxo completo de upload de arquivo PDF usando drag-and-drop, incluindo armazenamento no S3/MinIO e registro no banco.

### Casos de Uso
- UC01: Fazer Upload de Arquivo
- UC02: Validar Arquivo Enviado
- UC03: Processar Arquivo

### Pre-condicoes
- Usuario autenticado como Operador/Escrevente
- Navegador compativel com drag-and-drop
- S3/MinIO configurado e acessivel
- Banco de dados PostgreSQL acessivel
- Arquivo PDF valido disponivel (tamanho < 50MB)

### Dados de Teste
```json
{
  "arquivo": "documento-teste.pdf",
  "tamanho": 2548576,
  "formato": "application/pdf",
  "magic_bytes": "%PDF-1.4",
  "hash_esperado": "sha256:...",
  "tenant_id": "cartorio-001",
  "usuario_id": "operador-123"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Acessar pagina de upload | Zona de upload visivel |
| 2 | Arrastar arquivo PDF para zona de drop | Sistema aceita arquivo |
| 3 | Sistema valida formato | Validacao bem-sucedida |
| 4 | Sistema calcula hash SHA-256 | Hash calculado |
| 5 | Sistema inicia upload | Barra de progresso exibida |
| 6 | Sistema armazena no S3/MinIO | Arquivo salvo em /storage/{tenant}/{ano}/{mes}/{hash}/original.pdf |
| 7 | Sistema gera thumbnail | Thumbnail criado em /storage/{tenant}/{ano}/{mes}/{hash}/thumbnail.jpg |
| 8 | Sistema extrai metadados | Metadados salvos em metadata.json |
| 9 | Sistema registra no banco | Registro criado na tabela documents |
| 10 | Sistema exibe preview | Preview do arquivo exibido |

### Validacoes E2E

**Validacao 1: Arquivo no S3/MinIO**
```python
# Verificar existencia do arquivo
s3_client.head_object(
    Bucket="ged-storage",
    Key=f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}/original.pdf"
)
```

**Validacao 2: Registro no Banco**
```sql
SELECT
    id, document_id, filename, file_size, mime_type,
    storage_path, hash_sha256, status, created_at
FROM documents
WHERE document_id = '{document_id}'
AND hash_sha256 = '{hash_esperado}'
AND status = 'processed';
```

**Validacao 3: Integridade do Arquivo**
```python
# Baixar arquivo e calcular hash
downloaded_file = s3_client.get_object(...)
calculated_hash = hashlib.sha256(downloaded_file).hexdigest()
assert calculated_hash == hash_esperado
```

**Validacao 4: Thumbnail Gerado**
```python
# Verificar thumbnail
s3_client.head_object(
    Bucket="ged-storage",
    Key=f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}/thumbnail.jpg"
)
```

### Pos-condicoes
- Arquivo armazenado no S3/MinIO
- Registro criado no banco com status 'processed'
- Thumbnail gerado
- Hash SHA-256 validado
- Arquivo disponivel para consulta

### Prioridade
CRITICA

### Tipo
Funcional, Integracao

---

## CN-E2E-002: Upload completo de TIFF via selecao de arquivo

### Objetivo
Validar o fluxo completo de upload de arquivo TIFF usando selecao de arquivo, incluindo validacao de magic bytes e armazenamento.

### Casos de Uso
- UC01: Fazer Upload de Arquivo
- UC02: Validar Arquivo Enviado
- UC03: Processar Arquivo

### Pre-condicoes
- Usuario autenticado como Operador/Escrevente
- S3/MinIO configurado e acessivel
- Banco de dados PostgreSQL acessivel
- Arquivo TIFF valido disponivel (tamanho < 50MB)

### Dados de Teste
```json
{
  "arquivo": "digitalizacao-teste.tiff",
  "tamanho": 5242880,
  "formato": "image/tiff",
  "magic_bytes": "49 49 2A 00",
  "resolucao": 300,
  "tenant_id": "cartorio-001",
  "usuario_id": "operador-123"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Acessar pagina de upload | Zona de upload visivel |
| 2 | Clicar em "Selecionar Arquivo" | Dialog de selecao abre |
| 3 | Selecionar arquivo TIFF | Arquivo selecionado |
| 4 | Sistema valida magic bytes TIFF | Validacao bem-sucedida (49 49 ou 4D 4D) |
| 5 | Sistema calcula hash SHA-256 | Hash calculado |
| 6 | Sistema inicia upload | Barra de progresso exibida |
| 7 | Sistema armazena no S3/MinIO | Arquivo salvo |
| 8 | Sistema gera thumbnail | Thumbnail criado |
| 9 | Sistema extrai metadados EXIF | Metadados extraidos (resolucao, tamanho) |
| 10 | Sistema registra no banco | Registro criado com resolucao 300 DPI |

### Validacoes E2E

**Validacao 1: Magic Bytes TIFF**
```python
# Verificar magic bytes no arquivo armazenado
downloaded_file = s3_client.get_object(...)
magic_bytes = downloaded_file[:4]
assert magic_bytes in [b'\x49\x49\x2a\x00', b'\x4d\x4d\x00\x2a']
```

**Validacao 2: Metadados EXIF**
```sql
SELECT
    metadata->>'resolution' as resolucao,
    metadata->>'format' as formato
FROM documents
WHERE document_id = '{document_id}'
AND metadata->>'resolution' = '300';
```

**Validacao 3: Estrutura de Pastas**
```python
# Verificar estrutura completa
expected_paths = [
    f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}/original.tiff",
    f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}/thumbnail.jpg",
    f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}/metadata.json"
]
for path in expected_paths:
    s3_client.head_object(Bucket="ged-storage", Key=path)
```

### Pos-condicoes
- Arquivo TIFF armazenado no S3/MinIO
- Magic bytes validados
- Metadados EXIF extraidos
- Resolucao 300 DPI registrada
- Estrutura de pastas correta

### Prioridade
CRITICA

### Tipo
Funcional, Integracao

---

## CN-E2E-003: Upload completo de JPG via drag-and-drop

### Objetivo
Validar o fluxo completo de upload de arquivo JPG/JPEG, incluindo validacao de magic bytes e processamento.

### Casos de Uso
- UC01: Fazer Upload de Arquivo
- UC02: Validar Arquivo Enviado
- UC03: Processar Arquivo

### Pre-condicoes
- Usuario autenticado como Operador/Escrevente
- S3/MinIO configurado e acessivel
- Arquivo JPEG valido disponivel (tamanho < 50MB)

### Dados de Teste
```json
{
  "arquivo": "foto-documento.jpg",
  "tamanho": 1048576,
  "formato": "image/jpeg",
  "magic_bytes": "FF D8 FF E0",
  "resolucao": 200,
  "tenant_id": "cartorio-001"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Arrastar arquivo JPG para zona de drop | Sistema aceita arquivo |
| 2 | Sistema valida magic bytes JPEG | Validacao bem-sucedida (FF D8 FF) |
| 3 | Sistema calcula hash SHA-256 | Hash calculado |
| 4 | Sistema inicia upload | Barra de progresso exibida |
| 5 | Sistema armazena no S3/MinIO | Arquivo salvo |
| 6 | Sistema gera thumbnail | Thumbnail criado |
| 7 | Sistema extrai metadados EXIF | Metadados extraidos |
| 8 | Sistema registra no banco | Registro criado |

### Validacoes E2E

**Validacao 1: Magic Bytes JPEG**
```python
# Verificar magic bytes JPEG
downloaded_file = s3_client.get_object(...)
magic_bytes = downloaded_file[:3]
assert magic_bytes == b'\xff\xd8\xff'
```

**Validacao 2: Registro no Banco**
```sql
SELECT
    id, mime_type, file_size, hash_sha256
FROM documents
WHERE document_id = '{document_id}'
AND mime_type = 'image/jpeg'
AND file_size = 1048576;
```

### Pos-condicoes
- Arquivo JPEG armazenado
- Magic bytes validados
- Metadados EXIF extraidos
- Registro no banco criado

### Prioridade
ALTA

### Tipo
Funcional, Integracao

---

## CN-E2E-004: Upload completo de PNG via selecao de arquivo

### Objetivo
Validar o fluxo completo de upload de arquivo PNG, incluindo validacao e processamento.

### Casos de Uso
- UC01: Fazer Upload de Arquivo
- UC02: Validar Arquivo Enviado
- UC03: Processar Arquivo

### Pre-condicoes
- Usuario autenticado como Operador/Escrevente
- S3/MinIO configurado e acessivel
- Arquivo PNG valido disponivel (tamanho < 50MB)

### Dados de Teste
```json
{
  "arquivo": "imagem-documento.png",
  "tamanho": 2097152,
  "formato": "image/png",
  "magic_bytes": "89 50 4E 47",
  "tenant_id": "cartorio-001"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Clicar em "Selecionar Arquivo" | Dialog de selecao abre |
| 2 | Selecionar arquivo PNG | Arquivo selecionado |
| 3 | Sistema valida magic bytes PNG | Validacao bem-sucedida (89 50 4E 47) |
| 4 | Sistema calcula hash SHA-256 | Hash calculado |
| 5 | Sistema armazena no S3/MinIO | Arquivo salvo |
| 6 | Sistema registra no banco | Registro criado |

### Validacoes E2E

**Validacao 1: Magic Bytes PNG**
```python
# Verificar magic bytes PNG
downloaded_file = s3_client.get_object(...)
magic_bytes = downloaded_file[:8]
assert magic_bytes == b'\x89\x50\x4e\x47\x0d\x0a\x1a\x0a'
```

### Pos-condicoes
- Arquivo PNG armazenado
- Magic bytes validados
- Registro no banco criado

### Prioridade
ALTA

### Tipo
Funcional, Integracao

---

## CN-E2E-005: Rejeicao de arquivo com formato invalido

### Objetivo
Validar que o sistema rejeita arquivos com formatos nao suportados (ex: .docx, .txt, .exe).

### Casos de Uso
- UC01: Fazer Upload de Arquivo
- UC02: Validar Arquivo Enviado

### Pre-condicoes
- Usuario autenticado
- Arquivo com formato invalido disponivel

### Dados de Teste
```json
{
  "arquivo": "documento-invalido.docx",
  "tamanho": 524288,
  "formato": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Arrastar arquivo DOCX para zona de drop | Sistema detecta arquivo |
| 2 | Sistema valida extensao | Validacao falha |
| 3 | Sistema exibe mensagem de erro | "Formato nao suportado. Formatos aceitos: PDF, TIFF, JPG, PNG" |
| 4 | Verificar que arquivo NAO foi enviado | Nenhuma requisicao HTTP enviada |

### Validacoes E2E

**Validacao 1: Nenhum Arquivo no S3**
```python
# Verificar que nenhum arquivo foi criado
with pytest.raises(ClientError) as exc:
    s3_client.head_object(Bucket="ged-storage", Key=any_path)
assert exc.value.response['Error']['Code'] == '404'
```

**Validacao 2: Nenhum Registro no Banco**
```sql
SELECT COUNT(*)
FROM documents
WHERE filename = 'documento-invalido.docx';
-- Resultado esperado: 0
```

### Pos-condicoes
- Arquivo rejeitado
- Nenhum dado armazenado
- Mensagem de erro exibida

### Prioridade
CRITICA

### Tipo
Validacao Negativa

---

## CN-E2E-006: Rejeicao de arquivo acima de 50MB

### Objetivo
Validar que o sistema rejeita arquivos que excedem o limite de 50MB.

### Casos de Uso
- UC01: Fazer Upload de Arquivo

### Pre-condicoes
- Usuario autenticado
- Arquivo PDF com tamanho > 50MB disponivel

### Dados de Teste
```json
{
  "arquivo": "documento-grande.pdf",
  "tamanho": 52428800,
  "formato": "application/pdf"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Selecionar arquivo PDF de 52MB | Sistema detecta arquivo |
| 2 | Sistema verifica tamanho | Validacao falha |
| 3 | Sistema exibe mensagem de erro | "Tamanho excede limite de 50MB" |
| 4 | Verificar que arquivo NAO foi enviado | Nenhuma requisicao HTTP enviada |

### Validacoes E2E

**Validacao 1: Nenhum Arquivo no S3**
```python
# Verificar que nenhum arquivo foi criado
with pytest.raises(ClientError) as exc:
    s3_client.head_object(Bucket="ged-storage", Key=any_path)
assert exc.value.response['Error']['Code'] == '404'
```

**Validacao 2: Nenhum Registro no Banco**
```sql
SELECT COUNT(*)
FROM documents
WHERE filename = 'documento-grande.pdf';
-- Resultado esperado: 0
```

### Pos-condicoes
- Arquivo rejeitado
- Nenhum dado armazenado
- Mensagem de erro exibida

### Prioridade
CRITICA

### Tipo
Validacao Negativa

---

## CN-E2E-007: Upload com validacao de magic bytes PDF

### Objetivo
Validar que o sistema verifica os magic bytes do PDF e rejeita arquivos com extensao PDF mas conteudo diferente.

### Casos de Uso
- UC02: Validar Arquivo Enviado

### Pre-condicoes
- Usuario autenticado
- Arquivo com extensao .pdf mas magic bytes invalidos

### Dados de Teste
```json
{
  "arquivo": "fake-pdf.pdf",
  "tamanho": 1024,
  "extensao": ".pdf",
  "magic_bytes_real": "89 50 4E 47",
  "magic_bytes_esperado": "%PDF"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Selecionar arquivo fake-pdf.pdf | Sistema aceita inicialmente |
| 2 | Sistema envia arquivo para servidor | Upload completo |
| 3 | Sistema valida magic bytes | Validacao falha (nao e %PDF) |
| 4 | Sistema exibe mensagem de erro | "Arquivo corrompido ou formato invalido" |
| 5 | Sistema remove arquivo temporario | Arquivo nao persistido |

### Validacoes E2E

**Validacao 1: Magic Bytes Verificados**
```python
# Sistema deve verificar magic bytes no backend
response = upload_file(fake_pdf)
assert response.status_code == 400
assert "formato invalido" in response.json()["error"].lower()
```

**Validacao 2: Nenhum Registro Persistido**
```sql
SELECT COUNT(*)
FROM documents
WHERE filename = 'fake-pdf.pdf';
-- Resultado esperado: 0
```

### Pos-condicoes
- Arquivo rejeitado apos validacao de magic bytes
- Nenhum dado persistido
- Mensagem de erro exibida

### Prioridade
ALTA

### Tipo
Seguranca, Validacao

---

## CN-E2E-011: Processamento completo com armazenamento no S3/MinIO

### Objetivo
Validar que o arquivo e armazenado corretamente no S3/MinIO seguindo a estrutura de pastas definida.

### Casos de Uso
- UC03: Processar Arquivo

### Pre-condicoes
- Arquivo validado
- S3/MinIO acessivel

### Dados de Teste
```json
{
  "tenant_id": "cartorio-001",
  "document_id": "doc-12345",
  "hash": "a1b2c3d4e5f6...",
  "ano": "2025",
  "mes": "12",
  "arquivo": "documento.pdf"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Sistema recebe arquivo validado | Processamento iniciado |
| 2 | Sistema calcula hash SHA-256 | Hash: a1b2c3d4e5f6... |
| 3 | Sistema cria estrutura de pastas | /cartorio-001/2025/12/a1/b2/doc-12345/ |
| 4 | Sistema armazena arquivo original | /doc-12345/original.pdf criado |
| 5 | Sistema gera thumbnail | /doc-12345/thumbnail.jpg criado |
| 6 | Sistema salva metadados | /doc-12345/metadata.json criado |

### Validacoes E2E

**Validacao 1: Estrutura de Pastas Correta**
```python
# Verificar estrutura completa
base_path = f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}"
expected_files = [
    f"{base_path}/original.pdf",
    f"{base_path}/thumbnail.jpg",
    f"{base_path}/metadata.json"
]

for file_path in expected_files:
    response = s3_client.head_object(Bucket="ged-storage", Key=file_path)
    assert response['ResponseMetadata']['HTTPStatusCode'] == 200
```

**Validacao 2: Metadados JSON**
```python
# Verificar conteudo do metadata.json
metadata_obj = s3_client.get_object(
    Bucket="ged-storage",
    Key=f"{base_path}/metadata.json"
)
metadata = json.loads(metadata_obj['Body'].read())

assert metadata['document_id'] == document_id
assert metadata['hash'] == hash
assert metadata['filename'] == "documento.pdf"
assert 'upload_date' in metadata
```

**Validacao 3: Registro no Banco com Storage Path**
```sql
SELECT
    storage_path,
    storage_bucket,
    hash_sha256
FROM documents
WHERE document_id = 'doc-12345'
AND storage_path = 'cartorio-001/2025/12/a1/b2/doc-12345/original.pdf'
AND storage_bucket = 'ged-storage';
```

### Pos-condicoes
- Arquivo armazenado no S3/MinIO
- Estrutura de pastas correta
- Metadados salvos
- Thumbnail gerado
- Registro no banco atualizado

### Prioridade
CRITICA

### Tipo
Integracao, Armazenamento

---

## CN-E2E-014: Verificacao de integridade SHA-256

### Objetivo
Validar que o hash SHA-256 e calculado corretamente e o arquivo pode ser verificado posteriormente.

### Casos de Uso
- UC02: Validar Arquivo Enviado
- UC03: Processar Arquivo

### Pre-condicoes
- Arquivo enviado
- S3/MinIO acessivel

### Dados de Teste
```json
{
  "arquivo": "documento-teste.pdf",
  "tamanho": 2548576,
  "hash_esperado": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Sistema recebe arquivo | Upload concluido |
| 2 | Sistema calcula hash SHA-256 | Hash calculado |
| 3 | Sistema armazena hash no banco | Hash salvo |
| 4 | Sistema armazena arquivo no S3 | Arquivo salvo |
| 5 | Teste baixa arquivo do S3 | Arquivo baixado |
| 6 | Teste calcula hash do arquivo baixado | Hash recalculado |
| 7 | Teste compara hashes | Hashes identicos |

### Validacoes E2E

**Validacao 1: Hash no Upload**
```python
# Calcular hash durante upload
import hashlib

with open("documento-teste.pdf", "rb") as f:
    file_bytes = f.read()
    hash_original = hashlib.sha256(file_bytes).hexdigest()

# Fazer upload
response = upload_file(file_bytes)
assert response.json()['hash'] == hash_original
```

**Validacao 2: Hash no Banco**
```sql
SELECT hash_sha256
FROM documents
WHERE document_id = '{document_id}'
AND hash_sha256 = '{hash_esperado}';
```

**Validacao 3: Integridade no Storage**
```python
# Baixar arquivo e verificar integridade
s3_obj = s3_client.get_object(Bucket="ged-storage", Key=storage_path)
downloaded_bytes = s3_obj['Body'].read()
hash_downloaded = hashlib.sha256(downloaded_bytes).hexdigest()

assert hash_downloaded == hash_original
assert hash_downloaded == hash_esperado
```

### Pos-condicoes
- Hash SHA-256 calculado e armazenado
- Integridade do arquivo verificada
- Arquivo no S3 identico ao original

### Prioridade
CRITICA

### Tipo
Seguranca, Integracao

---

## CN-E2E-015: Indexacao no banco de dados apos processamento

### Objetivo
Validar que todas as informacoes do arquivo sao corretamente indexadas no banco de dados.

### Casos de Uso
- UC03: Processar Arquivo

### Pre-condicoes
- Arquivo processado
- Banco de dados acessivel

### Dados de Teste
```json
{
  "document_id": "doc-12345",
  "filename": "documento-teste.pdf",
  "file_size": 2548576,
  "mime_type": "application/pdf",
  "hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "tenant_id": "cartorio-001",
  "usuario_id": "operador-123",
  "storage_path": "cartorio-001/2025/12/e3/b0/doc-12345/original.pdf"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Sistema conclui processamento | Arquivo processado |
| 2 | Sistema insere registro no banco | INSERT bem-sucedido |
| 3 | Teste consulta registro | Registro encontrado |
| 4 | Teste valida todos os campos | Todos os campos corretos |

### Validacoes E2E

**Validacao 1: Registro Completo**
```sql
SELECT
    id,
    document_id,
    tenant_id,
    filename,
    file_size,
    mime_type,
    hash_sha256,
    storage_path,
    storage_bucket,
    status,
    uploaded_by,
    created_at,
    updated_at
FROM documents
WHERE document_id = 'doc-12345';
```

**Validacao 2: Campos Obrigatorios**
```python
# Verificar que campos obrigatorios existem
record = db.query(Document).filter_by(document_id='doc-12345').first()

assert record is not None
assert record.document_id == 'doc-12345'
assert record.tenant_id == 'cartorio-001'
assert record.filename == 'documento-teste.pdf'
assert record.file_size == 2548576
assert record.mime_type == 'application/pdf'
assert record.hash_sha256 == hash_esperado
assert record.storage_path is not None
assert record.status == 'processed'
assert record.uploaded_by == 'operador-123'
assert record.created_at is not None
```

**Validacao 3: Metadados JSON**
```sql
SELECT
    metadata->>'resolution' as resolucao,
    metadata->>'pages' as paginas,
    metadata->>'format' as formato
FROM documents
WHERE document_id = 'doc-12345';
```

### Pos-condicoes
- Registro completo no banco
- Todos os campos indexados
- Metadados JSON armazenados
- Status = 'processed'

### Prioridade
CRITICA

### Tipo
Integracao, Banco de Dados

---

## CN-E2E-016: Substituicao de arquivo existente com versionamento

### Objetivo
Validar o fluxo completo de substituicao de arquivo, incluindo versionamento no S3/MinIO e banco.

### Casos de Uso
- UC04: Substituir Arquivo

### Pre-condicoes
- Documento existente no sistema
- Usuario com permissao de edicao
- Documento permite substituicao (nao assinado)

### Dados de Teste
```json
{
  "document_id": "doc-12345",
  "arquivo_original": "documento-v1.pdf",
  "arquivo_novo": "documento-v2.pdf",
  "tenant_id": "cartorio-001"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Usuario acessa documento existente | Documento exibido |
| 2 | Usuario clica em "Substituir Arquivo" | Modal de confirmacao exibido |
| 3 | Usuario confirma substituicao | Modal fecha |
| 4 | Usuario seleciona novo arquivo | Arquivo selecionado |
| 5 | Sistema valida novo arquivo | Validacao bem-sucedida |
| 6 | Sistema cria versao do arquivo original | original_v1.pdf salvo |
| 7 | Sistema substitui arquivo principal | original.pdf atualizado |
| 8 | Sistema atualiza registro no banco | version = 2 |

### Validacoes E2E

**Validacao 1: Versionamento no S3**
```python
# Verificar que ambas as versoes existem
base_path = f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}"

# Versao original arquivada
v1_response = s3_client.head_object(
    Bucket="ged-storage",
    Key=f"{base_path}/original_v1.pdf"
)
assert v1_response['ResponseMetadata']['HTTPStatusCode'] == 200

# Nova versao como principal
v2_response = s3_client.head_object(
    Bucket="ged-storage",
    Key=f"{base_path}/original.pdf"
)
assert v2_response['ResponseMetadata']['HTTPStatusCode'] == 200
```

**Validacao 2: Historico de Versoes no Banco**
```sql
-- Verificar registro de versao
SELECT
    document_id,
    version,
    filename,
    hash_sha256,
    replaced_at,
    replaced_by
FROM document_versions
WHERE document_id = 'doc-12345'
ORDER BY version DESC;
```

**Validacao 3: Documento Atual Atualizado**
```sql
SELECT
    version,
    filename,
    hash_sha256,
    updated_at,
    updated_by
FROM documents
WHERE document_id = 'doc-12345'
AND version = 2
AND filename = 'documento-v2.pdf';
```

### Pos-condicoes
- Arquivo original versionado (v1)
- Novo arquivo como versao atual (v2)
- Ambos armazenados no S3/MinIO
- Historico de versoes no banco
- Log de alteracao registrado

### Prioridade
ALTA

### Tipo
Funcional, Versionamento

---

## CN-E2E-017: Cancelamento de upload em andamento

### Objetivo
Validar que o usuario pode cancelar um upload em andamento e os dados parciais sao removidos.

### Casos de Uso
- UC05: Cancelar Upload

### Pre-condicoes
- Upload em andamento
- Arquivo grande para permitir tempo de cancelamento

### Dados de Teste
```json
{
  "arquivo": "documento-grande.pdf",
  "tamanho": 45000000
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Usuario inicia upload de arquivo grande | Upload iniciado |
| 2 | Barra de progresso exibida (20%) | Progresso visivel |
| 3 | Usuario clica em "Cancelar" | Upload interrompido |
| 4 | Sistema para transferencia | Transferencia cancelada |
| 5 | Sistema remove dados parciais | Dados temporarios removidos |
| 6 | Sistema exibe confirmacao | "Upload cancelado" |

### Validacoes E2E

**Validacao 1: Nenhum Arquivo Persistido**
```python
# Verificar que nenhum arquivo foi salvo no S3
with pytest.raises(ClientError) as exc:
    s3_client.head_object(Bucket="ged-storage", Key=storage_path)
assert exc.value.response['Error']['Code'] == '404'
```

**Validacao 2: Nenhum Registro no Banco**
```sql
SELECT COUNT(*)
FROM documents
WHERE filename = 'documento-grande.pdf'
AND status IN ('uploading', 'processed');
-- Resultado esperado: 0
```

**Validacao 3: Dados Temporarios Removidos**
```python
# Verificar que pasta temporaria foi removida
temp_path = f"/tmp/uploads/{upload_id}"
assert not os.path.exists(temp_path)
```

### Pos-condicoes
- Upload cancelado
- Nenhum arquivo persistido
- Dados temporarios removidos
- Interface resetada

### Prioridade
MEDIA

### Tipo
Funcional, UX

---

## CN-E2E-018: Retomada de upload apos falha de conexao

### Objetivo
Validar que o sistema permite retomar upload apos falha de conexao.

### Casos de Uso
- UC01: Fazer Upload de Arquivo

### Pre-condicoes
- Upload iniciado
- Simulacao de falha de conexao

### Dados de Teste
```json
{
  "arquivo": "documento-teste.pdf",
  "tamanho": 10485760,
  "chunk_size": 1048576
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Usuario inicia upload | Upload iniciado |
| 2 | Sistema envia 50% do arquivo | Progresso 50% |
| 3 | Simular falha de conexao | Conexao perdida |
| 4 | Sistema detecta falha | Mensagem "Conexao perdida" |
| 5 | Conexao restaurada | Conexao reestabelecida |
| 6 | Sistema retoma upload | Upload retomado de 50% |
| 7 | Upload concluido | Arquivo completo |

### Validacoes E2E

**Validacao 1: Upload Resumivel**
```python
# Verificar que upload foi retomado, nao reiniciado
assert upload_progress_before_failure == 50
assert upload_progress_after_resume >= 50
assert upload_resumed_from_byte == file_size * 0.5
```

**Validacao 2: Integridade do Arquivo**
```python
# Verificar que arquivo final esta integro
downloaded_file = s3_client.get_object(Bucket="ged-storage", Key=storage_path)
hash_downloaded = hashlib.sha256(downloaded_file['Body'].read()).hexdigest()
assert hash_downloaded == hash_original
```

### Pos-condicoes
- Upload retomado com sucesso
- Arquivo integro no S3/MinIO
- Hash validado

### Prioridade
ALTA

### Tipo
Resiliencia, UX

---

## CN-E2E-022: Verificacao de estrutura de pastas no storage

### Objetivo
Validar que a estrutura de pastas segue exatamente o padrao definido no UC03.

### Casos de Uso
- UC03: Processar Arquivo

### Pre-condicoes
- Arquivo processado

### Dados de Teste
```json
{
  "tenant_id": "cartorio-001",
  "ano": "2025",
  "mes": "12",
  "hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "document_id": "doc-12345"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Sistema processa arquivo | Processamento concluido |
| 2 | Sistema cria estrutura de pastas | Pastas criadas |
| 3 | Teste verifica estrutura completa | Estrutura correta |

### Validacoes E2E

**Validacao 1: Estrutura de Pastas Completa**
```python
# Estrutura esperada:
# /storage/
#   /{tenant_id}/
#     /{ano}/
#       /{mes}/
#         /{hash[0:2]}/
#           /{hash[2:4]}/
#             /{document_id}/
#               original.pdf
#               thumbnail.jpg
#               metadata.json

expected_structure = {
    "base": f"{tenant_id}/{ano}/{mes}/{hash[:2]}/{hash[2:4]}/{document_id}",
    "files": [
        "original.pdf",
        "thumbnail.jpg",
        "metadata.json"
    ]
}

# Verificar cada arquivo
for filename in expected_structure["files"]:
    full_path = f"{expected_structure['base']}/{filename}"
    response = s3_client.head_object(Bucket="ged-storage", Key=full_path)
    assert response['ResponseMetadata']['HTTPStatusCode'] == 200
```

**Validacao 2: Nenhum Arquivo Fora da Estrutura**
```python
# Listar todos os arquivos no bucket para este documento
prefix = f"{tenant_id}/{ano}/{mes}/"
response = s3_client.list_objects_v2(Bucket="ged-storage", Prefix=prefix)

# Verificar que todos os arquivos seguem o padrao
for obj in response.get('Contents', []):
    key = obj['Key']
    # Verificar padrao: tenant/ano/mes/XX/YY/doc-id/arquivo
    assert re.match(
        r'^[^/]+/\d{4}/\d{2}/[a-f0-9]{2}/[a-f0-9]{2}/[^/]+/(original\.(pdf|tiff|jpg|png)|thumbnail\.jpg|metadata\.json|ocr\.txt)$',
        key
    )
```

### Pos-condicoes
- Estrutura de pastas correta
- Todos os arquivos no lugar certo
- Padrao de nomenclatura seguido

### Prioridade
ALTA

### Tipo
Armazenamento, Organizacao

---

## CN-E2E-024: Bloqueio de substituicao de ato assinado

### Objetivo
Validar que o sistema impede a substituicao de arquivos de atos ja assinados.

### Casos de Uso
- UC04: Substituir Arquivo

### Pre-condicoes
- Documento existente
- Documento assinado digitalmente
- Usuario com permissao de edicao

### Dados de Teste
```json
{
  "document_id": "doc-assinado-123",
  "tipo_documento": "ato_livro",
  "status": "assinado",
  "assinado_em": "2025-11-30T10:00:00Z"
}
```

### Passos de Execucao

| Passo | Acao | Resultado Esperado |
|-------|------|-------------------|
| 1 | Usuario acessa documento assinado | Documento exibido |
| 2 | Usuario tenta clicar em "Substituir Arquivo" | Botao desabilitado |
| 3 | Teste tenta API diretamente | API rejeita com 403 Forbidden |
| 4 | Sistema exibe mensagem | "Documento nao pode ser alterado (assinado)" |

### Validacoes E2E

**Validacao 1: Botao Desabilitado na UI**
```typescript
// Verificar que botao esta desabilitado
const substituirBtn = page.locator('button:has-text("Substituir Arquivo")');
await expect(substituirBtn).toBeDisabled();
```

**Validacao 2: API Bloqueia Substituicao**
```python
# Tentar substituir via API
response = requests.put(
    f"/api/v1/documents/{document_id}/replace",
    headers={"Authorization": f"Bearer {token}"},
    files={"file": open("novo-arquivo.pdf", "rb")}
)

assert response.status_code == 403
assert "nao pode ser alterado" in response.json()["error"].lower()
```

**Validacao 3: Arquivo Original Intacto**
```python
# Verificar que arquivo original nao foi modificado
response = s3_client.head_object(Bucket="ged-storage", Key=original_storage_path)
assert response['Metadata']['version'] == '1'
assert response['LastModified'] == original_upload_date
```

### Pos-condicoes
- Documento assinado protegido
- Arquivo original intacto
- Nenhuma versao nova criada
- Mensagem de bloqueio exibida

### Prioridade
CRITICA

### Tipo
Seguranca, Validacao Negativa

---

## Matriz de Rastreabilidade E2E

| Cenario E2E | UC Relacionado | Prioridade | Sistema Testado |
|-------------|----------------|------------|-----------------|
| CN-E2E-001 | UC01, UC02, UC03 | CRITICA | Frontend + Backend + S3 + DB |
| CN-E2E-002 | UC01, UC02, UC03 | CRITICA | Frontend + Backend + S3 + DB |
| CN-E2E-005 | UC01, UC02 | CRITICA | Frontend + Backend |
| CN-E2E-006 | UC01 | CRITICA | Frontend + Backend |
| CN-E2E-007 | UC02 | ALTA | Backend |
| CN-E2E-011 | UC03 | CRITICA | Backend + S3 |
| CN-E2E-014 | UC02, UC03 | CRITICA | Backend + S3 + DB |
| CN-E2E-015 | UC03 | CRITICA | Backend + DB |
| CN-E2E-016 | UC04 | ALTA | Frontend + Backend + S3 + DB |
| CN-E2E-024 | UC04 | CRITICA | Frontend + Backend |

---

## Configuracao do Ambiente E2E

### Requisitos de Infraestrutura

```yaml
services:
  - postgresql:
      version: 14
      database: ged_test_e2e

  - minio:
      version: latest
      bucket: ged-storage-test
      access_key: test_access_key
      secret_key: test_secret_key

  - backend:
      port: 8000
      env: testing

  - frontend:
      port: 4200
      env: testing
```

### Dados de Teste

```bash
# Setup de dados de teste
./scripts/setup-e2e-data.sh

# Arquivos de teste
/tests/fixtures/files/
  - documento-teste.pdf (2MB)
  - digitalizacao-teste.tiff (5MB)
  - foto-documento.jpg (1MB)
  - imagem-documento.png (2MB)
  - documento-grande.pdf (45MB)
  - fake-pdf.pdf (arquivo PNG renomeado)
```

---

**Historico de Alteracoes**

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Test | Versao inicial - Cenarios E2E RF011 |
