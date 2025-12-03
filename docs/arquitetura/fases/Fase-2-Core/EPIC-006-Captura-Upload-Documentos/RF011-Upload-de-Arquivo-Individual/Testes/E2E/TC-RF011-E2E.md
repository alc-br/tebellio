# Casos de Teste E2E - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**Tipo de Teste:** End-to-End (E2E)
**Status:** Pronto para Execucao

---

## Indice de Casos de Teste E2E

| ID | Titulo | Cenario | Prioridade |
|----|--------|---------|------------|
| TC-E2E-001 | Upload PDF drag-and-drop com armazenamento S3 | CN-E2E-001 | CRITICA |
| TC-E2E-002 | Upload TIFF com validacao de magic bytes | CN-E2E-002 | CRITICA |
| TC-E2E-003 | Upload JPG com extracao de metadados EXIF | CN-E2E-003 | ALTA |
| TC-E2E-004 | Upload PNG com geracao de thumbnail | CN-E2E-004 | ALTA |
| TC-E2E-005 | Rejeicao de formato DOCX | CN-E2E-005 | CRITICA |
| TC-E2E-006 | Rejeicao de arquivo 52MB | CN-E2E-006 | CRITICA |
| TC-E2E-007 | Deteccao de fake PDF (PNG renomeado) | CN-E2E-007 | ALTA |
| TC-E2E-008 | Validacao de magic bytes TIFF little-endian | CN-E2E-008 | ALTA |
| TC-E2E-009 | Validacao de magic bytes JPEG | CN-E2E-009 | ALTA |
| TC-E2E-010 | Validacao de magic bytes PNG completo | CN-E2E-010 | ALTA |
| TC-E2E-011 | Verificacao de estrutura de pastas S3 | CN-E2E-011 | CRITICA |
| TC-E2E-012 | Geracao de thumbnail 200x200 | CN-E2E-012 | ALTA |
| TC-E2E-013 | Extracao de metadados EXIF completos | CN-E2E-013 | MEDIA |
| TC-E2E-014 | Calculo e verificacao de hash SHA-256 | CN-E2E-014 | CRITICA |
| TC-E2E-015 | Indexacao completa no PostgreSQL | CN-E2E-015 | CRITICA |
| TC-E2E-016 | Substituicao com versionamento v1 para v2 | CN-E2E-016 | ALTA |
| TC-E2E-017 | Cancelamento de upload em 50% | CN-E2E-017 | MEDIA |
| TC-E2E-018 | Retomada de upload apos falha | CN-E2E-018 | ALTA |
| TC-E2E-019 | Upload sequencial de 5 arquivos | CN-E2E-019 | MEDIA |
| TC-E2E-020 | Validacao de resolucao 150 DPI | CN-E2E-020 | ALTA |
| TC-E2E-021 | Alerta de resolucao 72 DPI | CN-E2E-021 | MEDIA |
| TC-E2E-022 | Validacao de estrutura tenant/ano/mes/hash | CN-E2E-022 | ALTA |
| TC-E2E-023 | Upload PDF 50 paginas | CN-E2E-023 | ALTA |
| TC-E2E-024 | Bloqueio de substituicao de ato assinado | CN-E2E-024 | CRITICA |
| TC-E2E-025 | Deteccao de duplicacao via hash | CN-E2E-025 | MEDIA |

---

## TC-E2E-001: Upload PDF drag-and-drop com armazenamento S3

### Informacoes Gerais
- **ID:** TC-E2E-001
- **Cenario:** CN-E2E-001
- **Prioridade:** CRITICA
- **Tipo:** Funcional, Integracao
- **Automacao:** Playwright + Pytest

### Objetivo
Validar o fluxo completo de upload de arquivo PDF via drag-and-drop, desde a interface ate o armazenamento no S3/MinIO e registro no banco de dados PostgreSQL.

### Pre-condicoes
```python
# Setup
- Usuario autenticado como "operador-123"
- Tenant configurado como "cartorio-001"
- S3/MinIO bucket "ged-storage" criado
- Banco de dados PostgreSQL "ged_test_e2e" disponivel
- Arquivo de teste: "documento-teste.pdf" (2MB, valido)
```

### Dados de Entrada
```json
{
  "arquivo": {
    "nome": "documento-teste.pdf",
    "tamanho": 2097152,
    "mime_type": "application/pdf",
    "magic_bytes": "%PDF-1.4",
    "paginas": 3,
    "hash_sha256": "a7f8d3e9c1b4f6e2d8a5c3b9f1e7d4a6c2b8f5e3d9c1a7f4e2b6d8c5a3f1e9d7"
  },
  "usuario": {
    "id": "operador-123",
    "nome": "Joao Silva",
    "tenant_id": "cartorio-001"
  },
  "timestamp": "2025-12-01T14:30:00Z"
}
```

### Passos de Execucao

#### Passo 1: Acessar pagina de upload
```typescript
// Playwright
await page.goto('http://localhost:4200/documentos/upload');
await expect(page.locator('.upload-zone')).toBeVisible();
```

**Resultado Esperado:**
- Pagina de upload carregada
- Zona de drag-and-drop visivel
- Mensagem "Arraste arquivos aqui ou Selecionar Arquivo"

#### Passo 2: Arrastar arquivo PDF para zona de drop
```typescript
// Playwright
const fileInput = page.locator('input[type="file"]');
await fileInput.setInputFiles('./fixtures/documento-teste.pdf');

// Simular drag-and-drop
const dataTransfer = await page.evaluateHandle(() => new DataTransfer());
await page.dispatchEvent('.upload-zone', 'drop', { dataTransfer });
```

**Resultado Esperado:**
- Arquivo aceito
- Preview do arquivo exibido
- Nome do arquivo: "documento-teste.pdf"
- Tamanho: "2.0 MB"

#### Passo 3: Validar arquivo no frontend
```typescript
// Playwright
await expect(page.locator('.file-preview')).toContainText('documento-teste.pdf');
await expect(page.locator('.file-size')).toContainText('2.0 MB');
await expect(page.locator('.file-type')).toContainText('PDF');
```

**Resultado Esperado:**
- Informacoes do arquivo exibidas corretamente
- Icone de PDF visivel
- Botao "Confirmar Upload" habilitado

#### Passo 4: Confirmar upload
```typescript
// Playwright
await page.click('button:has-text("Confirmar Upload")');
await expect(page.locator('.upload-progress')).toBeVisible();
```

**Resultado Esperado:**
- Barra de progresso iniciada
- Progresso de 0% a 100%
- Upload concluido em < 5 segundos

#### Passo 5: Validar requisicao HTTP
```python
# Pytest - Interceptar requisicao
def test_upload_request(httpx_mock):
    httpx_mock.add_response(
        method='POST',
        url='http://localhost:8000/api/v1/documents/upload',
        json={
            "document_id": "doc-12345",
            "status": "processing",
            "hash": "a7f8d3e9c1b4f6e2d8a5c3b9f1e7d4a6c2b8f5e3d9c1a7f4e2b6d8c5a3f1e9d7"
        },
        status_code=202
    )
```

**Resultado Esperado:**
- POST /api/v1/documents/upload
- Content-Type: multipart/form-data
- Status: 202 Accepted
- Response com document_id

#### Passo 6: Verificar processamento no backend
```python
# Pytest
import boto3
import psycopg2

def test_file_storage(s3_client, db_connection):
    # Aguardar processamento assincrono
    time.sleep(2)

    # Verificar arquivo no S3
    document_id = "doc-12345"
    tenant_id = "cartorio-001"
    ano = "2025"
    mes = "12"
    hash_prefix = "a7"
    hash_mid = "f8"

    storage_path = f"{tenant_id}/{ano}/{mes}/{hash_prefix}/{hash_mid}/{document_id}/original.pdf"

    response = s3_client.head_object(
        Bucket='ged-storage',
        Key=storage_path
    )

    assert response['ResponseMetadata']['HTTPStatusCode'] == 200
    assert response['ContentLength'] == 2097152
```

**Resultado Esperado:**
- Arquivo armazenado em S3/MinIO
- Path: cartorio-001/2025/12/a7/f8/doc-12345/original.pdf
- Tamanho: 2097152 bytes

#### Passo 7: Verificar thumbnail gerado
```python
# Pytest
def test_thumbnail_generated(s3_client):
    thumbnail_path = f"{tenant_id}/{ano}/{mes}/{hash_prefix}/{hash_mid}/{document_id}/thumbnail.jpg"

    response = s3_client.head_object(
        Bucket='ged-storage',
        Key=thumbnail_path
    )

    assert response['ResponseMetadata']['HTTPStatusCode'] == 200
    assert response['ContentType'] == 'image/jpeg'
```

**Resultado Esperado:**
- Thumbnail criado
- Path: .../thumbnail.jpg
- Formato: JPEG

#### Passo 8: Verificar registro no banco de dados
```python
# Pytest
def test_database_record(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("""
        SELECT
            document_id,
            tenant_id,
            filename,
            file_size,
            mime_type,
            hash_sha256,
            storage_path,
            status,
            uploaded_by,
            created_at
        FROM documents
        WHERE document_id = %s
    """, ('doc-12345',))

    record = cursor.fetchone()

    assert record is not None
    assert record[0] == 'doc-12345'
    assert record[1] == 'cartorio-001'
    assert record[2] == 'documento-teste.pdf'
    assert record[3] == 2097152
    assert record[4] == 'application/pdf'
    assert record[5] == 'a7f8d3e9c1b4f6e2d8a5c3b9f1e7d4a6c2b8f5e3d9c1a7f4e2b6d8c5a3f1e9d7'
    assert record[6] == 'cartorio-001/2025/12/a7/f8/doc-12345/original.pdf'
    assert record[7] == 'processed'
    assert record[8] == 'operador-123'
    assert record[9] is not None
```

**Resultado Esperado:**
- Registro criado na tabela documents
- Todos os campos preenchidos corretamente
- Status: 'processed'

#### Passo 9: Validar integridade do arquivo
```python
# Pytest
def test_file_integrity(s3_client):
    import hashlib

    # Baixar arquivo do S3
    s3_object = s3_client.get_object(
        Bucket='ged-storage',
        Key=storage_path
    )

    file_content = s3_object['Body'].read()

    # Calcular hash
    calculated_hash = hashlib.sha256(file_content).hexdigest()

    # Comparar com hash original
    assert calculated_hash == 'a7f8d3e9c1b4f6e2d8a5c3b9f1e7d4a6c2b8f5e3d9c1a7f4e2b6d8c5a3f1e9d7'
```

**Resultado Esperado:**
- Hash SHA-256 validado
- Arquivo integro no storage

#### Passo 10: Verificar exibicao de sucesso
```typescript
// Playwright
await expect(page.locator('.upload-success')).toBeVisible();
await expect(page.locator('.success-message')).toContainText('Upload concluido com sucesso');
await expect(page.locator('.document-preview')).toBeVisible();
```

**Resultado Esperado:**
- Mensagem de sucesso exibida
- Preview do documento disponivel
- Botao "Visualizar Documento" habilitado

### Resultados Esperados Consolidados

**Frontend:**
- [x] Arquivo aceito via drag-and-drop
- [x] Preview exibido
- [x] Barra de progresso funcionando
- [x] Mensagem de sucesso

**Backend:**
- [x] Arquivo recebido
- [x] Hash SHA-256 calculado
- [x] Validacao bem-sucedida
- [x] Processamento concluido

**Storage (S3/MinIO):**
- [x] Arquivo original armazenado
- [x] Thumbnail gerado
- [x] Metadados salvos
- [x] Estrutura de pastas correta

**Banco de Dados:**
- [x] Registro criado
- [x] Todos os campos preenchidos
- [x] Status = 'processed'
- [x] Timestamps corretos

### Validacoes de Integracao

```python
# Suite de validacao completa E2E
def test_e2e_upload_pdf_complete():
    # 1. Frontend
    assert frontend_upload_success == True

    # 2. Backend
    assert backend_processing_status == 'completed'

    # 3. S3/MinIO
    assert s3_file_exists(storage_path) == True
    assert s3_file_size(storage_path) == 2097152

    # 4. PostgreSQL
    assert db_record_exists('doc-12345') == True
    assert db_record_status('doc-12345') == 'processed'

    # 5. Integridade
    assert file_hash_matches(original_hash, stored_hash) == True
```

### Pos-condicoes
- Arquivo armazenado: ✓
- Registro no banco: ✓
- Thumbnail gerado: ✓
- Usuario notificado: ✓

### Criterios de Aceitacao
- [ ] Upload concluido em < 5 segundos
- [ ] Arquivo armazenado corretamente no S3/MinIO
- [ ] Registro criado no banco com todos os campos
- [ ] Hash SHA-256 validado
- [ ] Thumbnail gerado
- [ ] Interface exibe sucesso

### Automacao

**Framework:** Playwright + Pytest

```python
# tests/e2e/test_upload_pdf.py

import pytest
from playwright.sync_api import Page, expect
import boto3
import psycopg2
import hashlib
import time

class TestUploadPdfE2E:

    @pytest.fixture
    def setup_environment(self):
        # Setup S3
        s3_client = boto3.client(
            's3',
            endpoint_url='http://localhost:9000',
            aws_access_key_id='test_access',
            aws_secret_access_key='test_secret'
        )

        # Setup DB
        db_conn = psycopg2.connect(
            host='localhost',
            database='ged_test_e2e',
            user='test_user',
            password='test_password'
        )

        yield {
            's3': s3_client,
            'db': db_conn
        }

        # Cleanup
        db_conn.close()

    def test_upload_pdf_drag_drop_complete(self, page: Page, setup_environment):
        # Passo 1: Acessar pagina
        page.goto('http://localhost:4200/documentos/upload')
        expect(page.locator('.upload-zone')).to_be_visible()

        # Passo 2: Upload arquivo
        page.set_input_files('input[type="file"]', './fixtures/documento-teste.pdf')

        # Passo 3: Validar preview
        expect(page.locator('.file-preview')).to_contain_text('documento-teste.pdf')

        # Passo 4: Confirmar
        page.click('button:has-text("Confirmar Upload")')

        # Passo 5: Aguardar conclusao
        expect(page.locator('.upload-success')).to_be_visible(timeout=10000)

        # Passo 6: Aguardar processamento backend
        time.sleep(2)

        # Passo 7: Validar S3
        s3_client = setup_environment['s3']
        response = s3_client.head_object(
            Bucket='ged-storage',
            Key='cartorio-001/2025/12/a7/f8/doc-12345/original.pdf'
        )
        assert response['ResponseMetadata']['HTTPStatusCode'] == 200

        # Passo 8: Validar Banco
        db_conn = setup_environment['db']
        cursor = db_conn.cursor()
        cursor.execute("SELECT status FROM documents WHERE document_id = 'doc-12345'")
        status = cursor.fetchone()[0]
        assert status == 'processed'
```

### Metricas de Performance
- Tempo total de upload: < 5s
- Tempo de validacao: < 1s
- Tempo de armazenamento S3: < 2s
- Tempo de indexacao DB: < 500ms

---

## TC-E2E-006: Rejeicao de arquivo 52MB

### Informacoes Gerais
- **ID:** TC-E2E-006
- **Cenario:** CN-E2E-006
- **Prioridade:** CRITICA
- **Tipo:** Validacao Negativa
- **Automacao:** Playwright + Pytest

### Objetivo
Validar que o sistema rejeita arquivos que excedem o limite de 50MB e nao persiste nenhum dado.

### Pre-condicoes
```python
# Setup
- Usuario autenticado
- Arquivo de teste: "documento-grande.pdf" (52MB)
```

### Dados de Entrada
```json
{
  "arquivo": {
    "nome": "documento-grande.pdf",
    "tamanho": 54525952,
    "mime_type": "application/pdf"
  }
}
```

### Passos de Execucao

#### Passo 1: Selecionar arquivo grande
```typescript
// Playwright
await page.goto('http://localhost:4200/documentos/upload');
await page.setInputFiles('input[type="file"]', './fixtures/documento-grande.pdf');
```

**Resultado Esperado:**
- Arquivo detectado
- Sistema verifica tamanho

#### Passo 2: Validar mensagem de erro
```typescript
// Playwright
await expect(page.locator('.error-message')).toBeVisible();
await expect(page.locator('.error-message')).toContainText('Tamanho excede limite de 50MB');
```

**Resultado Esperado:**
- Mensagem de erro exibida
- Upload NAO iniciado

#### Passo 3: Verificar que nenhuma requisicao foi enviada
```python
# Pytest
def test_no_request_sent(httpx_mock):
    # Nenhuma requisicao deve ter sido feita
    assert len(httpx_mock.get_requests()) == 0
```

**Resultado Esperado:**
- Nenhuma requisicao HTTP
- Validacao feita no frontend

#### Passo 4: Verificar S3/MinIO vazio
```python
# Pytest
def test_s3_empty(s3_client):
    response = s3_client.list_objects_v2(
        Bucket='ged-storage',
        Prefix='cartorio-001/2025/12/'
    )

    assert 'Contents' not in response or len(response['Contents']) == 0
```

**Resultado Esperado:**
- Nenhum arquivo no S3

#### Passo 5: Verificar banco de dados vazio
```python
# Pytest
def test_database_empty(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("""
        SELECT COUNT(*)
        FROM documents
        WHERE filename = 'documento-grande.pdf'
    """)

    count = cursor.fetchone()[0]
    assert count == 0
```

**Resultado Esperado:**
- Nenhum registro no banco

### Resultados Esperados
- [x] Arquivo rejeitado
- [x] Mensagem de erro exibida
- [x] Nenhuma requisicao HTTP
- [x] Nenhum arquivo no S3
- [x] Nenhum registro no banco

### Automacao
```python
def test_reject_file_over_50mb(page: Page, setup_environment):
    page.goto('http://localhost:4200/documentos/upload')
    page.set_input_files('input[type="file"]', './fixtures/documento-grande.pdf')

    # Validar erro
    expect(page.locator('.error-message')).to_be_visible()
    expect(page.locator('.error-message')).to_contain_text('excede limite de 50MB')

    # Validar S3 vazio
    s3_client = setup_environment['s3']
    response = s3_client.list_objects_v2(Bucket='ged-storage')
    assert 'Contents' not in response

    # Validar DB vazio
    db_conn = setup_environment['db']
    cursor = db_conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM documents WHERE filename = 'documento-grande.pdf'")
    assert cursor.fetchone()[0] == 0
```

---

## TC-E2E-014: Calculo e verificacao de hash SHA-256

### Informacoes Gerais
- **ID:** TC-E2E-014
- **Cenario:** CN-E2E-014
- **Prioridade:** CRITICA
- **Tipo:** Seguranca, Integridade
- **Automacao:** Pytest

### Objetivo
Validar que o hash SHA-256 e calculado corretamente no upload e pode ser verificado posteriormente.

### Pre-condicoes
```python
# Setup
- Arquivo de teste com hash conhecido
- S3/MinIO configurado
- Banco de dados acessivel
```

### Dados de Entrada
```json
{
  "arquivo": "documento-teste.pdf",
  "tamanho": 2097152,
  "hash_esperado": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

### Passos de Execucao

#### Passo 1: Calcular hash antes do upload
```python
# Pytest
import hashlib

def test_calculate_original_hash():
    with open('./fixtures/documento-teste.pdf', 'rb') as f:
        file_bytes = f.read()
        original_hash = hashlib.sha256(file_bytes).hexdigest()

    return original_hash
```

**Resultado Esperado:**
- Hash calculado: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

#### Passo 2: Fazer upload do arquivo
```python
# Pytest
def test_upload_file(api_client, original_hash):
    with open('./fixtures/documento-teste.pdf', 'rb') as f:
        response = api_client.post(
            '/api/v1/documents/upload',
            files={'file': f}
        )

    assert response.status_code == 202
    document_id = response.json()['document_id']
    return document_id
```

**Resultado Esperado:**
- Upload bem-sucedido
- document_id retornado

#### Passo 3: Verificar hash no banco de dados
```python
# Pytest
def test_verify_hash_in_database(db_connection, document_id, original_hash):
    cursor = db_connection.cursor()
    cursor.execute("""
        SELECT hash_sha256
        FROM documents
        WHERE document_id = %s
    """, (document_id,))

    stored_hash = cursor.fetchone()[0]

    assert stored_hash == original_hash
```

**Resultado Esperado:**
- Hash no banco identico ao hash original

#### Passo 4: Baixar arquivo do S3 e verificar hash
```python
# Pytest
def test_verify_hash_from_s3(s3_client, storage_path, original_hash):
    # Baixar arquivo
    s3_object = s3_client.get_object(
        Bucket='ged-storage',
        Key=storage_path
    )

    file_content = s3_object['Body'].read()

    # Calcular hash
    downloaded_hash = hashlib.sha256(file_content).hexdigest()

    # Comparar
    assert downloaded_hash == original_hash
```

**Resultado Esperado:**
- Hash do arquivo baixado identico ao hash original

#### Passo 5: Verificar integridade completa
```python
# Pytest
def test_complete_integrity_check(original_hash, db_hash, s3_hash):
    assert original_hash == db_hash == s3_hash
```

**Resultado Esperado:**
- Todos os hashes identicos

### Resultados Esperados
- [x] Hash calculado corretamente
- [x] Hash armazenado no banco
- [x] Arquivo no S3 integro
- [x] Todos os hashes identicos

### Automacao
```python
def test_e2e_hash_integrity_complete():
    # 1. Hash original
    with open('./fixtures/documento-teste.pdf', 'rb') as f:
        original_hash = hashlib.sha256(f.read()).hexdigest()

    # 2. Upload
    with open('./fixtures/documento-teste.pdf', 'rb') as f:
        response = requests.post(
            'http://localhost:8000/api/v1/documents/upload',
            files={'file': f}
        )
    document_id = response.json()['document_id']

    # 3. Verificar DB
    cursor.execute("SELECT hash_sha256 FROM documents WHERE document_id = %s", (document_id,))
    db_hash = cursor.fetchone()[0]

    # 4. Verificar S3
    s3_obj = s3_client.get_object(Bucket='ged-storage', Key=storage_path)
    s3_hash = hashlib.sha256(s3_obj['Body'].read()).hexdigest()

    # 5. Comparar
    assert original_hash == db_hash == s3_hash
```

---

## TC-E2E-024: Bloqueio de substituicao de ato assinado

### Informacoes Gerais
- **ID:** TC-E2E-024
- **Cenario:** CN-E2E-024
- **Prioridade:** CRITICA
- **Tipo:** Seguranca, Validacao Negativa
- **Automacao:** Playwright + Pytest

### Objetivo
Validar que o sistema impede a substituicao de arquivos de documentos assinados digitalmente.

### Pre-condicoes
```python
# Setup
- Documento existente e assinado
- Usuario com permissao de edicao
```

### Dados de Entrada
```json
{
  "document_id": "doc-assinado-123",
  "tipo_documento": "ato_livro",
  "status": "assinado",
  "assinado_em": "2025-11-30T10:00:00Z",
  "assinado_por": "notario-001"
}
```

### Passos de Execucao

#### Passo 1: Acessar documento assinado
```typescript
// Playwright
await page.goto('http://localhost:4200/documentos/doc-assinado-123');
await expect(page.locator('.document-status')).toContainText('Assinado');
```

**Resultado Esperado:**
- Documento exibido
- Status "Assinado" visivel

#### Passo 2: Verificar botao "Substituir Arquivo" desabilitado
```typescript
// Playwright
const substituirBtn = page.locator('button:has-text("Substituir Arquivo")');
await expect(substituirBtn).toBeDisabled();
```

**Resultado Esperado:**
- Botao desabilitado
- Tooltip: "Documento nao pode ser alterado (assinado)"

#### Passo 3: Tentar substituir via API diretamente
```python
# Pytest
def test_api_blocks_replacement(api_client):
    with open('./fixtures/novo-arquivo.pdf', 'rb') as f:
        response = api_client.put(
            '/api/v1/documents/doc-assinado-123/replace',
            files={'file': f}
        )

    assert response.status_code == 403
    assert 'nao pode ser alterado' in response.json()['error'].lower()
```

**Resultado Esperado:**
- Status 403 Forbidden
- Mensagem de erro

#### Passo 4: Verificar arquivo original intacto
```python
# Pytest
def test_original_file_intact(s3_client, db_connection):
    # Verificar S3
    response = s3_client.head_object(
        Bucket='ged-storage',
        Key='cartorio-001/2025/11/ab/cd/doc-assinado-123/original.pdf'
    )

    # Verificar que nao foi modificado
    assert response['Metadata'].get('version') == '1'

    # Verificar DB
    cursor = db_connection.cursor()
    cursor.execute("SELECT version, updated_at FROM documents WHERE document_id = 'doc-assinado-123'")
    record = cursor.fetchone()

    assert record[0] == 1  # Versao ainda e 1
```

**Resultado Esperado:**
- Arquivo original intacto
- Versao nao incrementada

### Resultados Esperados
- [x] Botao desabilitado na UI
- [x] API bloqueia substituicao
- [x] Arquivo original intacto
- [x] Mensagem de erro adequada

### Automacao
```python
def test_e2e_block_signed_document_replacement(page: Page, api_client, setup_environment):
    # Frontend
    page.goto('http://localhost:4200/documentos/doc-assinado-123')
    expect(page.locator('button:has-text("Substituir Arquivo")')).to_be_disabled()

    # API
    with open('./fixtures/novo-arquivo.pdf', 'rb') as f:
        response = api_client.put(
            '/api/v1/documents/doc-assinado-123/replace',
            files={'file': f}
        )
    assert response.status_code == 403

    # Verificar integridade
    s3_client = setup_environment['s3']
    response = s3_client.head_object(
        Bucket='ged-storage',
        Key='cartorio-001/2025/11/ab/cd/doc-assinado-123/original.pdf'
    )
    assert response['Metadata'].get('version') == '1'
```

---

## Configuracao de Ambiente E2E

### Docker Compose para Testes E2E

```yaml
# docker-compose.e2e.yml

version: '3.8'

services:
  postgres:
    image: postgres:14
    environment:
      POSTGRES_DB: ged_test_e2e
      POSTGRES_USER: test_user
      POSTGRES_PASSWORD: test_password
    ports:
      - "5432:5432"
    volumes:
      - ./scripts/init-db.sql:/docker-entrypoint-initdb.d/init.sql

  minio:
    image: minio/minio:latest
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: test_access
      MINIO_ROOT_PASSWORD: test_secret
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile.test
    environment:
      DATABASE_URL: postgresql://test_user:test_password@postgres:5432/ged_test_e2e
      S3_ENDPOINT: http://minio:9000
      S3_ACCESS_KEY: test_access
      S3_SECRET_KEY: test_secret
      S3_BUCKET: ged-storage
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - minio

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.test
    environment:
      API_URL: http://backend:8000
    ports:
      - "4200:4200"
    depends_on:
      - backend

volumes:
  minio_data:
```

### Script de Setup

```bash
#!/bin/bash
# scripts/setup-e2e.sh

echo "Iniciando ambiente E2E..."

# Subir containers
docker-compose -f docker-compose.e2e.yml up -d

# Aguardar servicos
sleep 10

# Criar bucket S3
docker-compose -f docker-compose.e2e.yml exec -T minio \
  mc alias set local http://localhost:9000 test_access test_secret

docker-compose -f docker-compose.e2e.yml exec -T minio \
  mc mb local/ged-storage

# Rodar migracoes
docker-compose -f docker-compose.e2e.yml exec -T backend \
  python manage.py migrate

# Criar usuario de teste
docker-compose -f docker-compose.e2e.yml exec -T backend \
  python manage.py create_test_user

echo "Ambiente E2E pronto!"
```

### Fixtures de Arquivos

```python
# tests/fixtures/conftest.py

import pytest
import os

@pytest.fixture
def test_files():
    return {
        'pdf_valid': './fixtures/documento-teste.pdf',
        'tiff_valid': './fixtures/digitalizacao-teste.tiff',
        'jpg_valid': './fixtures/foto-documento.jpg',
        'png_valid': './fixtures/imagem-documento.png',
        'pdf_large': './fixtures/documento-grande.pdf',
        'pdf_fake': './fixtures/fake-pdf.pdf'
    }
```

---

## Execucao dos Testes E2E

### Comando de Execucao

```bash
# Executar todos os testes E2E
pytest tests/e2e/ -v --headed

# Executar teste especifico
pytest tests/e2e/test_upload_pdf.py::TestUploadPdfE2E::test_upload_pdf_drag_drop_complete -v

# Executar com relatorio HTML
pytest tests/e2e/ --html=reports/e2e-report.html --self-contained-html

# Executar com video e screenshots
pytest tests/e2e/ --video on --screenshot on
```

### Metricas de Performance

| Teste | Tempo Maximo | Tempo Medio |
|-------|--------------|-------------|
| TC-E2E-001 | 10s | 5s |
| TC-E2E-006 | 2s | 1s |
| TC-E2E-014 | 8s | 4s |
| TC-E2E-024 | 3s | 2s |

---

**Historico de Alteracoes**

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Test | Versao inicial - Casos de Teste E2E RF011 |
