# Cenarios de Teste Backend - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF011 - Upload de Arquivo Individual
**UC Relacionado:** UC-RF011
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 12 | CN-BE-11 a CN-BE-22 |
| Borda (Limites) | 6 | CN-BE-23 a CN-BE-28 |
| Seguranca | 8 | CN-BE-29 a CN-BE-36 |
| Performance | 4 | CN-BE-37 a CN-BE-40 |
| **TOTAL** | **40** | - |

---

## UC01 - Fazer Upload de Arquivo

### Cenarios Positivos

#### CN-BE-01 - Upload de PDF valido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado com permissao de upload
- **Dados de Entrada:** arquivo PDF valido (2MB, application/pdf)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Arquivo armazenado em storage
  - Hash SHA-256 calculado e retornado
  - tenant_id associado ao arquivo
  - Metadados extraidos (tamanho, tipo, paginas)
  - ID do documento retornado

---

#### CN-BE-02 - Upload de TIFF valido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo TIFF valido (5MB, image/tiff)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Arquivo processado com sucesso
  - Magic bytes validados (49 49 ou 4D 4D)
  - DPI verificado (minimo 150)

---

#### CN-BE-03 - Upload de JPEG valido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo JPEG valido (3MB, image/jpeg)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Magic bytes validados (FF D8 FF)
  - Resolucao verificada

---

#### CN-BE-04 - Upload de PNG valido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo PNG valido (1MB, image/png)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Magic bytes validados (89 50 4E 47)

---

#### CN-BE-05 - Upload com multipart/form-data

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** multipart/form-data com arquivo PDF
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Content-Type multipart/form-data aceito
  - Arquivo extraido do form-data
  - Boundary processado corretamente

---

#### CN-BE-06 - Calculo de hash SHA-256

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Upload concluido
- **Dados de Entrada:** Arquivo PDF conhecido
- **Acao:** Verificar hash retornado
- **Resultado Esperado:**
  - Hash SHA-256 calculado corretamente
  - Hash retornado no formato sha256:abc123...
  - Hash armazenado no banco de dados
  - Hash pode ser usado para verificar integridade

---

#### CN-BE-07 - Armazenamento em storage (S3/MinIO)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Upload validado
- **Dados de Entrada:** Arquivo valido
- **Acao:** Verificar armazenamento
- **Resultado Esperado:**
  - Arquivo armazenado em /{tenant_id}/{ano}/{mes}/{hash[0:2]}/{hash[2:4]}/{document_id}/original.{ext}
  - Bucket correto utilizado
  - Permissoes de acesso configuradas
  - URL presigned gerada (se necessario)

---

#### CN-BE-08 - Isolamento multi-tenant no storage

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Upload por usuario do Tenant A
- **Dados de Entrada:** Arquivo PDF
- **Acao:** Verificar caminho de storage
- **Resultado Esperado:**
  - Arquivo armazenado em /{tenant_id}/...
  - tenant_id do usuario aplicado
  - Caminho isolado por tenant
  - Nenhum acesso cross-tenant possivel

---

#### CN-BE-09 - Geracao de thumbnail (para imagens)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Upload de JPEG/PNG
- **Dados de Entrada:** Imagem valida
- **Acao:** Verificar thumbnail gerado
- **Resultado Esperado:**
  - Thumbnail criado com dimensoes 200x200px
  - Thumbnail armazenado em .../thumbnail.jpg
  - Formato JPEG para thumbnail
  - Qualidade 80%

---

#### CN-BE-10 - Extracao de metadados EXIF

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Upload de imagem com metadados
- **Dados de Entrada:** JPEG com EXIF
- **Acao:** Verificar metadados extraidos
- **Resultado Esperado:**
  - Data de criacao extraida
  - Dimensoes extraidas
  - DPI extraido
  - Metadados armazenados em metadata.json

---

### Cenarios Negativos

#### CN-BE-11 - Upload sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** Arquivo valido, sem token
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem "Autenticacao necessaria"
  - Arquivo NAO armazenado

---

#### CN-BE-12 - Upload de formato nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo .docx (nao suportado)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Formato nao suportado. Aceitos: PDF, TIFF, JPEG, PNG"
  - Arquivo rejeitado

---

#### CN-BE-13 - Upload de arquivo muito grande (>50MB)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo PDF de 60MB
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 413 Payload Too Large
  - Mensagem "Tamanho excede limite de 50MB"
  - Upload interrompido

---

#### CN-BE-14 - Upload com magic bytes invalidos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo .txt renomeado para .pdf
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Arquivo corrompido ou tipo invalido"
  - Validacao de magic bytes falha

---

#### CN-BE-15 - Upload de arquivo corrompido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF corrompido (header incompleto)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Arquivo corrompido"
  - Validacao de integridade falha

---

#### CN-BE-16 - Virus detectado no arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado, antivirus configurado
- **Dados de Entrada:** Arquivo com virus EICAR (teste)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Virus detectado no arquivo"
  - Arquivo rejeitado
  - Incidente de seguranca registrado

---

#### CN-BE-17 - Upload com DPI abaixo do minimo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Imagem com 72 DPI (abaixo de 150)
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou HTTP 200 com warning
  - Mensagem "Resolucao abaixo do minimo (150 DPI)"
  - Se aceito, alerta registrado

---

#### CN-BE-18 - Upload sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado sem role de upload
- **Dados de Entrada:** Arquivo valido
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Sem permissao para upload"

---

#### CN-BE-19 - Falha no storage (S3/MinIO indisponivel)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado, storage offline
- **Dados de Entrada:** Arquivo valido
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 503 Service Unavailable
  - Mensagem "Storage temporariamente indisponivel"
  - Arquivo enfileirado para retry (opcional)

---

#### CN-BE-20 - Duplicacao de hash (arquivo ja existe)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Arquivo com mesmo hash ja existe
- **Dados de Entrada:** Arquivo identico a um ja uploadado
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 200 OK ou HTTP 409 Conflict
  - Mensagem "Arquivo ja existe"
  - Retornar ID do arquivo existente (deduplicacao)
  - OU bloquear duplicacao

---

#### CN-BE-21 - Upload de arquivo vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo com 0 bytes
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Arquivo vazio"

---

#### CN-BE-22 - Upload sem campo file no form-data

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** multipart/form-data sem campo file
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'file' ausente"

---

## Cenarios de Borda

#### CN-BE-23 - Upload de arquivo com exatamente 50MB

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo de exatamente 50MB
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Upload aceito (no limite)

---

#### CN-BE-24 - Upload de PDF com muitas paginas (500+)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com 500 paginas
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Numero de paginas extraido corretamente
  - Processamento pode ser assincrono

---

#### CN-BE-25 - Nome de arquivo com caracteres especiais

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo "documento-çã#@!.pdf"
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Nome sanitizado: "documento-ca.pdf"
  - Caracteres especiais removidos/normalizados

---

#### CN-BE-26 - Upload durante manutencao do storage

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Storage em modo read-only
- **Dados de Entrada:** Arquivo valido
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 503 Service Unavailable
  - Mensagem "Sistema em manutencao"

---

#### CN-BE-27 - Extensao em maiuscula (.PDF)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** arquivo "documento.PDF"
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Extensao normalizada para minuscula
  - Arquivo aceito

---

#### CN-BE-28 - UUID de documento duplicado (extremamente raro)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** UUID gerado ja existe (mock)
- **Dados de Entrada:** Arquivo valido
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - Sistema detecta colisao
  - Novo UUID gerado automaticamente
  - Upload concluido com sucesso

---

## Cenarios de Seguranca

#### CN-BE-29 - Path traversal no nome do arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** filename="../../etc/passwd"
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Nome sanitizado
  - Path traversal bloqueado
  - Log de seguranca registrado

---

#### CN-BE-30 - Injecao de comando no nome do arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** filename="file.pdf; rm -rf /"
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou nome sanitizado
  - Comando nao executado
  - Log de seguranca registrado

---

#### CN-BE-31 - Upload cross-tenant (tentar forcar tenant_id)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Arquivo + tenant_id do Tenant B no body
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - tenant_id do TOKEN usado (ignorando body)
  - Arquivo armazenado no Tenant A
  - Log de tentativa registrado

---

#### CN-BE-32 - Acesso a arquivo de outro tenant via URL

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, arquivo do Tenant B
- **Dados de Entrada:** GET /api/documents/{id-tenant-b}/download
- **Acao:** Tentar baixar arquivo de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado exposto
  - Log de seguranca CRITICO registrado

---

#### CN-BE-33 - Upload de arquivo com script embutido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com JavaScript embutido
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created (arquivo aceito)
  - Alerta de seguranca registrado
  - Script NAO executado no servidor
  - Preview sanitizado (se exibido)

---

#### CN-BE-34 - Zip bomb (arquivo comprimido malicioso)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo comprimido que expande para 1GB+
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request (se detectado)
  - Expansao limitada
  - Processamento abortado
  - OU arquivo rejeitado se formato ZIP nao suportado

---

#### CN-BE-35 - Metadados maliciosos em EXIF

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Imagem com EXIF contendo SQL injection
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 201 Created
  - Metadados sanitizados antes de armazenar
  - SQL injection NAO executado
  - Dados seguros no banco

---

#### CN-BE-36 - Tentativa de upload de .exe renomeado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** virus.exe renomeado para documento.pdf
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Magic bytes detectam executavel (4D 5A)
  - Arquivo rejeitado
  - Incidente registrado

---

## Cenarios de Performance

#### CN-BE-37 - Upload concorrente de multiplos arquivos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** 10 usuarios autenticados
- **Dados de Entrada:** 10 uploads simultaneos de 5MB cada
- **Acao:** POST /api/upload (10x concorrente)
- **Resultado Esperado:**
  - Todos os uploads completam
  - Tempo de resposta < 10s para cada
  - Nenhum conflito de escrita
  - Storage lida com concorrencia

---

#### CN-BE-38 - Tempo de processamento de arquivo grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF de 40MB
- **Acao:** POST /api/upload
- **Resultado Esperado:**
  - Upload aceito assincronamente
  - HTTP 202 Accepted
  - Job ID retornado para acompanhamento
  - Processamento em background < 60s

---

#### CN-BE-39 - Throughput de uploads

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Ambiente de teste
- **Dados de Entrada:** 100 uploads de 1MB cada
- **Acao:** Teste de carga
- **Resultado Esperado:**
  - Sistema processa >= 10 uploads/segundo
  - Latencia P95 < 3s
  - Nenhum erro de timeout

---

#### CN-BE-40 - Uso de memoria durante upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Monitoramento ativo
- **Dados de Entrada:** Upload de 50MB
- **Acao:** Monitorar uso de memoria
- **Resultado Esperado:**
  - Streaming upload (nao carrega tudo em RAM)
  - Uso de memoria < 100MB por upload
  - Sem memory leaks

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Regra de Negocio |
|---------|-----|-----------|------------|------------------|
| CN-BE-01 | UC01 | Positivo | Critica | RN-011.1 |
| CN-BE-02 | UC01 | Positivo | Critica | RN-011.1 |
| CN-BE-06 | UC02 | Positivo | Critica | RN-011.3 |
| CN-BE-07 | UC03 | Positivo | Critica | RN-011.4 |
| CN-BE-08 | UC03 | Positivo | Critica | RN-011.4 |
| CN-BE-12 | UC01 | Negativo | Critica | RN-011.1 |
| CN-BE-13 | UC01 | Negativo | Critica | RN-011.2 |
| CN-BE-16 | UC02 | Negativo | Critica | RN-011.3 |
| CN-BE-29 | UC01 | Seguranca | Critica | RN-011.4 |
| CN-BE-31 | UC01 | Seguranca | Critica | RN-011.4 |
| CN-BE-32 | UC03 | Seguranca | Critica | RN-011.4 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
