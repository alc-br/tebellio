# Casos de Teste Backend - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**CN Relacionado:** CN-RF011-Backend
**MT Relacionado:** MT-RF011-Backend
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Tipo de Teste | Quantidade | IDs |
|---------------|------------|-----|
| Upload Basico | 8 | TC-BE-01 a TC-BE-08 |
| Validacoes | 10 | TC-BE-09 a TC-BE-18 |
| Seguranca | 6 | TC-BE-19 a TC-BE-24 |
| Storage | 5 | TC-BE-25 a TC-BE-29 |
| **TOTAL** | **29** | - |

### Status de Execucao

| Status | Quantidade |
|--------|------------|
| Pendente | 29 |
| Passou | 0 |
| Falhou | 0 |
| Bloqueado | 0 |

---

## Testes de Upload Basico

### TC-BE-01 - Upload de PDF valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-01 |
| **Cenario** | CN-BE-01 |
| **Massa** | MT-FILE-PDF-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- API rodando
- Usuario autenticado (token valido)
- Storage (S3/MinIO) disponivel
- Arquivo PDF valido preparado

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Criar form-data | MT-FILE-PDF-01 | Form-data montado |
| 2 | POST /api/upload | Authorization: Bearer {token} | HTTP 201 |
| 3 | Verificar response | - | document_id retornado |
| 4 | Verificar hash | - | SHA-256 calculado |
| 5 | Verificar storage | - | Arquivo em /{tenant_id}/... |

#### Request

```http
POST /api/upload
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary
Content-Disposition: form-data; name="file"; filename="documento.pdf"
Content-Type: application/pdf

%PDF-1.4
...
------WebKitFormBoundary--
```

#### Response Esperado

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "document_id": "550e8400-e29b-41d4-a716-446655440200",
  "filename": "documento.pdf",
  "size": 2548576,
  "mime_type": "application/pdf",
  "hash": "sha256:a3d5b8c9e1f2...",
  "pages": 5,
  "tenant_id": "550e8400-e29b-41d4-a716-446655440000",
  "storage_path": "/tenant-a/2025/12/a3/d5/550e8400.../original.pdf",
  "uploaded_at": "2025-12-01T10:00:00Z",
  "uploaded_by": "550e8400-e29b-41d4-a716-446655440010"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 201 Created retornado
- [ ] document_id UUID valido gerado
- [ ] Hash SHA-256 calculado
- [ ] Arquivo armazenado em storage
- [ ] tenant_id do token aplicado
- [ ] Metadados corretos extraidos
- [ ] Tempo de resposta < 5s

---

### TC-BE-02 - Upload de TIFF valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-02 |
| **Cenario** | CN-BE-02 |
| **Massa** | MT-FILE-TIFF-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

file=@digitalizacao.tiff
```

#### Response Esperado

```json
{
  "document_id": "uuid...",
  "filename": "digitalizacao.tiff",
  "mime_type": "image/tiff",
  "size": 5242880,
  "resolution": 300,
  "hash": "sha256:..."
}
```

#### Criterios de Aprovacao
- [ ] TIFF aceito
- [ ] Magic bytes validados (49 49 ou 4D 4D)
- [ ] Resolucao (DPI) extraida
- [ ] Arquivo armazenado

---

### TC-BE-03 - Upload de JPEG valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-03 |
| **Cenario** | CN-BE-03 |
| **Massa** | MT-FILE-JPEG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] JPEG aceito
- [ ] Magic bytes validados (FF D8 FF)
- [ ] Thumbnail gerado

---

### TC-BE-04 - Upload de PNG valido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-04 |
| **Cenario** | CN-BE-04 |
| **Massa** | MT-FILE-PNG-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] PNG aceito
- [ ] Magic bytes validados (89 50 4E 47)

---

### TC-BE-05 - Verificar hash SHA-256 consistente

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-05 |
| **Cenario** | CN-BE-06 |
| **Massa** | MT-FILE-PDF-KNOWN-HASH |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Arquivo com hash conhecido: sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Upload arquivo | MT-FILE-PDF-KNOWN-HASH | HTTP 201 |
| 2 | Comparar hash retornado | - | Hash coincide |
| 3 | Calcular hash localmente | - | Mesmo hash |

#### Criterios de Aprovacao
- [ ] Hash retornado = hash esperado
- [ ] Calculo de hash deterministico
- [ ] Hash armazenado no banco

---

### TC-BE-06 - Verificar isolamento multi-tenant no storage

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-06 |
| **Cenario** | CN-BE-08 |
| **Massa** | MT-USER-TENANT-A, MT-FILE-PDF-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Login Tenant A | MT-USER-TENANT-A | Token com tenant_id A |
| 2 | Upload arquivo | MT-FILE-PDF-01 | HTTP 201 |
| 3 | Verificar storage_path | Response | Path = /{tenant_id_a}/... |
| 4 | Verificar banco | document_id | tenant_id = A |
| 5 | Verificar arquivo fisico | Storage | Arquivo em /{tenant_id_a} |

#### Criterios de Aprovacao
- [ ] tenant_id do token usado
- [ ] Arquivo em pasta do tenant correto
- [ ] Nenhum acesso cross-tenant possivel

---

### TC-BE-07 - Geracao de thumbnail para imagem

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-07 |
| **Cenario** | CN-BE-09 |
| **Massa** | MT-FILE-JPEG-01 |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Thumbnail gerado: 200x200px
- [ ] Formato JPEG
- [ ] Armazenado em .../thumbnail.jpg

---

### TC-BE-08 - Extracao de metadados EXIF

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-08 |
| **Cenario** | CN-BE-10 |
| **Massa** | MT-FILE-JPEG-EXIF |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```json
{
  "document_id": "uuid...",
  "metadata": {
    "created_at": "2025-01-15T10:30:00Z",
    "camera": "Canon EOS 5D",
    "width": 4000,
    "height": 3000,
    "dpi": 300
  }
}
```

#### Criterios de Aprovacao
- [ ] Metadados EXIF extraidos
- [ ] Data de criacao capturada
- [ ] Resolucao extraida

---

## Testes de Validacoes

### TC-BE-09 - Rejeitar upload sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-09 |
| **Cenario** | CN-BE-11 |
| **Massa** | MT-FILE-PDF-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/upload
Content-Type: multipart/form-data

file=@documento.pdf
```

#### Response Esperado

```http
HTTP/1.1 401 Unauthorized

{
  "error": "unauthorized",
  "message": "Autenticacao necessaria"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 401 retornado
- [ ] Arquivo NAO armazenado
- [ ] Mensagem de erro clara

---

### TC-BE-10 - Rejeitar formato nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-10 |
| **Cenario** | CN-BE-12 |
| **Massa** | MT-FILE-DOCX |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

file=@documento.docx
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_format",
  "message": "Formato nao suportado. Aceitos: PDF, TIFF, JPEG, PNG"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Formato rejeitado
- [ ] Lista de formatos aceitos informada

---

### TC-BE-11 - Rejeitar arquivo muito grande (>50MB)

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-11 |
| **Cenario** | CN-BE-13 |
| **Massa** | MT-FILE-PDF-60MB |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 413 Payload Too Large

{
  "error": "file_too_large",
  "message": "Tamanho excede limite de 50MB",
  "max_size": 52428800
}
```

#### Criterios de Aprovacao
- [ ] HTTP 413 retornado
- [ ] Upload interrompido
- [ ] Limite informado

---

### TC-BE-12 - Rejeitar arquivo com magic bytes invalidos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-12 |
| **Cenario** | CN-BE-14 |
| **Massa** | MT-FILE-FAKE-PDF |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Arquivo .txt renomeado para .pdf

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_file",
  "message": "Arquivo corrompido ou tipo invalido"
}
```

#### Criterios de Aprovacao
- [ ] Magic bytes validados
- [ ] Arquivo falso rejeitado

---

### TC-BE-13 - Rejeitar arquivo corrompido

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-13 |
| **Cenario** | CN-BE-15 |
| **Massa** | MT-FILE-PDF-CORRUPT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] HTTP 400 retornado
- [ ] Validacao de integridade falha

---

### TC-BE-14 - Detectar virus no arquivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-14 |
| **Cenario** | CN-BE-16 |
| **Massa** | MT-FILE-EICAR |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- ClamAV ou antivirus configurado
- Arquivo EICAR de teste

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "virus_detected",
  "message": "Virus detectado no arquivo"
}
```

#### Criterios de Aprovacao
- [ ] Virus detectado
- [ ] Arquivo rejeitado
- [ ] Incidente registrado

---

### TC-BE-15 - Alertar sobre DPI abaixo do minimo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-15 |
| **Cenario** | CN-BE-17 |
| **Massa** | MT-FILE-IMAGE-72DPI |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```json
{
  "document_id": "uuid...",
  "warnings": [
    {
      "code": "LOW_RESOLUTION",
      "message": "Resolucao abaixo do minimo (150 DPI). Encontrado: 72 DPI"
    }
  ]
}
```

#### Criterios de Aprovacao
- [ ] Arquivo aceito com warning
- [ ] Alerta de DPI registrado

---

### TC-BE-16 - Bloquear upload sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-16 |
| **Cenario** | CN-BE-18 |
| **Massa** | MT-USER-NO-UPLOAD |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 403 Forbidden

{
  "error": "forbidden",
  "message": "Sem permissao para upload"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 403 retornado
- [ ] Permissao verificada

---

### TC-BE-17 - Rejeitar arquivo vazio

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-17 |
| **Cenario** | CN-BE-21 |
| **Massa** | MT-FILE-EMPTY |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "empty_file",
  "message": "Arquivo vazio"
}
```

#### Criterios de Aprovacao
- [ ] Arquivo vazio rejeitado

---

### TC-BE-18 - Rejeitar form-data sem campo file

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-18 |
| **Cenario** | CN-BE-22 |
| **Massa** | N/A |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

other_field=value
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "missing_file",
  "message": "Campo 'file' ausente"
}
```

#### Criterios de Aprovacao
- [ ] Campo file obrigatorio
- [ ] Mensagem de erro clara

---

## Testes de Seguranca

### TC-BE-19 - Bloquear path traversal

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-19 |
| **Cenario** | CN-BE-29 |
| **Massa** | MT-FILE-PATH-TRAVERSAL |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
POST /api/upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

file=@../../etc/passwd (como filename)
```

#### Response Esperado

```http
HTTP/1.1 400 Bad Request

{
  "error": "invalid_filename",
  "message": "Nome de arquivo invalido"
}
```

#### Criterios de Aprovacao
- [ ] Path traversal bloqueado
- [ ] Nome sanitizado
- [ ] Log de seguranca registrado

---

### TC-BE-20 - Bloquear injecao de comando

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-20 |
| **Cenario** | CN-BE-30 |
| **Massa** | MT-FILE-COMMAND-INJECTION |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
file=@"file.pdf; rm -rf /"
```

#### Criterios de Aprovacao
- [ ] Comando nao executado
- [ ] Nome sanitizado
- [ ] Log de seguranca registrado

---

### TC-BE-21 - Bloquear forcagem de tenant_id

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-21 |
| **Cenario** | CN-BE-31 |
| **Massa** | MT-USER-TENANT-A |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```json
{
  "file": "...",
  "tenant_id": "tenant-b-uuid"
}
```

#### Criterios de Aprovacao
- [ ] tenant_id do TOKEN usado
- [ ] tenant_id do body ignorado
- [ ] Arquivo armazenado no Tenant A

---

### TC-BE-22 - Bloquear acesso cross-tenant a arquivo

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-22 |
| **Cenario** | CN-BE-32 |
| **Massa** | MT-USER-TENANT-A, MT-DOC-TENANT-B |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Request

```http
GET /api/documents/{id-tenant-b}/download
Authorization: Bearer {token-tenant-a}
```

#### Response Esperado

```http
HTTP/1.1 404 Not Found

{
  "error": "not_found",
  "message": "Recurso nao encontrado"
}
```

#### Log Esperado

```json
{
  "event_type": "CROSS_TENANT_ACCESS",
  "severity": "CRITICO",
  "user_id": "uuid-tenant-a",
  "document_id": "uuid-tenant-b"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 404 retornado (NAO 403)
- [ ] Nenhum dado exposto
- [ ] Log CRITICO registrado

---

### TC-BE-23 - Sanitizar metadados EXIF maliciosos

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-23 |
| **Cenario** | CN-BE-35 |
| **Massa** | MT-FILE-EXIF-MALICIOUS |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Imagem com EXIF contendo: `'; DROP TABLE documents;--`

#### Criterios de Aprovacao
- [ ] Metadados sanitizados
- [ ] SQL injection NAO executado
- [ ] Dados seguros no banco

---

### TC-BE-24 - Rejeitar executavel renomeado

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-24 |
| **Cenario** | CN-BE-36 |
| **Massa** | MT-FILE-EXE-RENAMED |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- virus.exe renomeado para documento.pdf

#### Criterios de Aprovacao
- [ ] Magic bytes detectam executavel (4D 5A)
- [ ] Arquivo rejeitado
- [ ] Incidente registrado

---

## Testes de Storage

### TC-BE-25 - Verificar estrutura de armazenamento

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-25 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-FILE-PDF-01 |
| **Prioridade** | Critica |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Estrutura Esperada

```
/storage/
  /{tenant_id}/
    /2025/
      /12/
        /a3/
          /d5/
            /{document_id}/
              original.pdf
              thumbnail.jpg
              metadata.json
```

#### Criterios de Aprovacao
- [ ] Estrutura de pastas correta
- [ ] Ano/mes do upload usados
- [ ] Hash usado para sharding (primeiros 4 chars)

---

### TC-BE-26 - Verificar permissoes de acesso

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-26 |
| **Cenario** | CN-BE-07 |
| **Massa** | MT-FILE-PDF-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Criterios de Aprovacao
- [ ] Arquivo privado (nao acessivel via URL direta)
- [ ] Acesso via presigned URL apenas
- [ ] TTL de presigned URL configurado

---

### TC-BE-27 - Tratamento de falha no storage

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-27 |
| **Cenario** | CN-BE-19 |
| **Massa** | MT-FILE-PDF-01 |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- Storage (S3/MinIO) offline ou inacessivel

#### Response Esperado

```http
HTTP/1.1 503 Service Unavailable

{
  "error": "storage_unavailable",
  "message": "Storage temporariamente indisponivel"
}
```

#### Criterios de Aprovacao
- [ ] HTTP 503 retornado
- [ ] Mensagem clara
- [ ] Retry possivel (opcional)

---

### TC-BE-28 - Deduplicacao por hash

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-28 |
| **Cenario** | CN-BE-20 |
| **Massa** | MT-FILE-PDF-DUP |
| **Prioridade** | Media |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Upload arquivo 1 | MT-FILE-PDF-DUP | HTTP 201, document_id_1 |
| 2 | Upload arquivo 2 (identico) | MT-FILE-PDF-DUP | HTTP 200, document_id_1 |
| 3 | Verificar storage | - | Apenas 1 copia fisica |

#### Criterios de Aprovacao
- [ ] Duplicata detectada via hash
- [ ] Mesmo document_id retornado
- [ ] Storage economizado (deduplicacao)

---

### TC-BE-29 - Concorrencia em uploads

| Campo | Valor |
|-------|-------|
| **ID** | TC-BE-29 |
| **Cenario** | CN-BE-37 |
| **Massa** | MT-FILES-CONCURRENT |
| **Prioridade** | Alta |
| **Automatizavel** | Sim |
| **Status** | Pendente |

#### Pre-condicoes
- 10 arquivos de 5MB cada

#### Passos de Execucao

| Passo | Acao | Dados | Resultado Esperado |
|-------|------|-------|-------------------|
| 1 | Iniciar 10 uploads simultaneos | MT-FILES-CONCURRENT | Todos aceitos |
| 2 | Aguardar conclusao | - | Todos completam |
| 3 | Verificar storage | - | 10 arquivos armazenados |

#### Criterios de Aprovacao
- [ ] Todos os uploads completam
- [ ] Nenhum conflito de escrita
- [ ] Tempo total < 20s

---

## Matriz de Rastreabilidade

| Caso de Teste | Cenario | Massa | Regra de Negocio | UC |
|---------------|---------|-------|------------------|-----|
| TC-BE-01 | CN-BE-01 | MT-FILE-PDF-01 | RN-011.1 | UC01 |
| TC-BE-02 | CN-BE-02 | MT-FILE-TIFF-01 | RN-011.1 | UC01 |
| TC-BE-05 | CN-BE-06 | MT-FILE-PDF-KNOWN-HASH | RN-011.3 | UC02 |
| TC-BE-06 | CN-BE-08 | MT-USER-TENANT-A | RN-011.4 | UC03 |
| TC-BE-10 | CN-BE-12 | MT-FILE-DOCX | RN-011.1 | UC01 |
| TC-BE-11 | CN-BE-13 | MT-FILE-PDF-60MB | RN-011.2 | UC01 |
| TC-BE-14 | CN-BE-16 | MT-FILE-EICAR | RN-011.3 | UC02 |
| TC-BE-19 | CN-BE-29 | MT-FILE-PATH-TRAVERSAL | RN-011.4 | UC01 |
| TC-BE-21 | CN-BE-31 | MT-USER-TENANT-A | RN-011.4 | UC01 |
| TC-BE-22 | CN-BE-32 | MT-USER-TENANT-A | RN-011.4 | UC03 |

---

## Resultados de Execucao

### Execucao: [DATA]

| Caso de Teste | Status | Tempo | Observacao |
|---------------|--------|-------|------------|
| TC-BE-01 | - | - | - |
| TC-BE-02 | - | - | - |
| TC-BE-05 | - | - | - |
| TC-BE-06 | - | - | - |
| TC-BE-10 | - | - | - |
| TC-BE-11 | - | - | - |
| TC-BE-14 | - | - | - |
| TC-BE-19 | - | - | - |
| TC-BE-21 | - | - | - |
| TC-BE-22 | - | - | - |

**Resumo:**
- Total: 29
- Passou: 0
- Falhou: 0
- Bloqueado: 0

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
