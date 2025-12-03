# Cenarios de Teste Backend - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**UC Relacionado:** UC-RF015
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 8 | CN-BE-28 a CN-BE-35 |
| Seguranca | 10 | CN-BE-36 a CN-BE-45 |
| Performance | 5 | CN-BE-46 a CN-BE-50 |
| **TOTAL** | **50** | - |

---

## UC01 - Enviar PDF de Livro Completo

### Cenarios Positivos

#### CN-BE-01 - Upload de PDF unico com livro completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado, livro destino existe e esta aberto
- **Dados de Entrada:** PDF com 150 paginas (25 MB)
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Job ID retornado
  - Arquivo aceito para processamento
  - Job criado com status QUEUED
  - tenant_id injetado automaticamente

---

#### CN-BE-02 - Upload com configuracoes customizadas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:**
  - PDF (50 MB)
  - Configuracoes: pagina_inicial=51, modo=DUPLEX, auto_rotate=true
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Configuracoes salvas no job
  - Processamento iniciado com parametros corretos

---

#### CN-BE-03 - Upload de multiplos PDFs em sequencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** 3 PDFs (10 MB cada)
- **Acao:** POST /api/bulk-upload (multipart com multiplos arquivos)
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - PDFs concatenados em ordem
  - Job criado com total de paginas correto

---

### Cenarios Negativos

#### CN-BE-16 - Upload sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhum token enviado
- **Dados de Entrada:** PDF valido
- **Acao:** POST /api/bulk-upload sem Authorization header
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem "Token ausente"

---

#### CN-BE-17 - Upload de PDF muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado:** UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com 600 MB (excede limite de 500 MB)
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 413 Payload Too Large
  - Mensagem "Arquivo excede tamanho maximo de 500 MB"
  - Sugestao para dividir arquivo

---

#### CN-BE-18 - Upload de PDF corrompido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo PDF corrompido
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "PDF corrompido ou invalido"
  - Detalhes do erro

---

#### CN-BE-19 - Upload sem livro destino

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF sem campo livro_id
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'livro_id' obrigatorio"

---

#### CN-BE-20 - Upload com livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** PDF + livro_id do Tenant B
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Livro nao encontrado"
  - Log de seguranca CRITICO registrado

---

## UC02 - Dividir PDF em Paginas

### Cenarios Positivos

#### CN-BE-04 - Split automatico de PDF

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Job criado, PDF de 100 paginas na fila
- **Dados de Entrada:** Job ID
- **Acao:** Worker processa job de split
- **Resultado Esperado:**
  - 100 paginas extraidas individualmente
  - Cada pagina com thumbnail gerado
  - Hash SHA-256 calculado para cada pagina
  - Status do job atualizado para SPLITTING
  - Progresso atualizado (0% → 100%)

---

#### CN-BE-05 - Split com auto-rotacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job com auto_rotate=true
- **Dados de Entrada:** PDF com paginas em orientacoes diferentes
- **Acao:** Worker processa split
- **Resultado Esperado:**
  - Paginas corrigidas automaticamente
  - Metadados de rotacao salvos
  - Qualidade de imagem preservada

---

#### CN-BE-06 - Split com remocao de paginas brancas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Job com remover_paginas_brancas=true
- **Dados de Entrada:** PDF com 10 paginas (2 brancas)
- **Acao:** Worker processa split
- **Resultado Esperado:**
  - Apenas 8 paginas extraidas
  - Paginas brancas detectadas e ignoradas
  - Log de paginas removidas

---

### Cenarios Negativos

#### CN-BE-21 - PDF protegido com senha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** PDF protegido por senha
- **Dados de Entrada:** PDF criptografado
- **Acao:** Worker tenta processar split
- **Resultado Esperado:**
  - Job falha com status FAILED
  - Mensagem "PDF protegido por senha"
  - Solicitacao de senha ao usuario (via callback)

---

#### CN-BE-22 - Falha em paginas especificas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** PDF com paginas problematicas
- **Dados de Entrada:** PDF onde paginas 50-52 estao corrompidas
- **Acao:** Worker processa split
- **Resultado Esperado:**
  - Processamento continua
  - Paginas 50-52 marcadas como FAILED
  - 97 paginas extraidas com sucesso
  - Status do job = PARTIAL_SUCCESS

---

## UC03 - Revisar Divisao de Paginas

### Cenarios Positivos

#### CN-BE-07 - Listar paginas para revisao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Split concluido, 100 paginas extraidas
- **Dados de Entrada:** Job ID
- **Acao:** GET /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de 100 paginas
  - Cada pagina com: id, ordem, thumbnail_url, status
  - Paginacao (20 por pagina)

---

#### CN-BE-08 - Reordenar paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Paginas em revisao
- **Dados de Entrada:**
  - Job ID
  - Array de IDs em nova ordem: [3, 1, 2, 4, 5...]
- **Acao:** PUT /api/bulk-upload/{job_id}/reorder
- **Resultado Esperado:**
  - HTTP 200 OK
  - Ordem atualizada no banco
  - Campo 'ordem' recalculado para todas as paginas

---

#### CN-BE-09 - Excluir paginas indesejaveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** 100 paginas em revisao
- **Dados de Entrada:** IDs de paginas a excluir: [5, 10, 15]
- **Acao:** DELETE /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - HTTP 200 OK
  - 3 paginas marcadas como DELETED
  - Total de paginas atualizado para 97
  - Ordem recalculada

---

#### CN-BE-10 - Rotacionar pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Pagina em revisao
- **Dados de Entrada:**
  - Pagina ID
  - Rotacao: 90 graus
- **Acao:** PATCH /api/bulk-upload/pages/{page_id}/rotate
- **Resultado Esperado:**
  - HTTP 200 OK
  - Metadados de rotacao atualizados
  - Thumbnail regenerado

---

### Cenarios Negativos

#### CN-BE-23 - Acessar revisao de job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, Job do Tenant B
- **Dados de Entrada:** Job ID do Tenant B
- **Acao:** GET /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Log de seguranca CRITICO
  - Nenhum dado exposto

---

## UC04 - Numerar Paginas Sequencialmente

### Cenarios Positivos

#### CN-BE-11 - Numeracao sequencial simples (Simplex)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** 100 paginas revisadas e confirmadas
- **Dados de Entrada:**
  - Job ID
  - Pagina inicial: 51
  - Modo: SIMPLEX
- **Acao:** POST /api/bulk-upload/{job_id}/confirm
- **Resultado Esperado:**
  - HTTP 200 OK
  - Paginas numeradas: 51, 52, 53... 150
  - Cada pagina vinculada ao livro
  - tenant_id aplicado a todas as paginas

---

#### CN-BE-12 - Numeracao duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** 100 paginas revisadas
- **Dados de Entrada:**
  - Pagina inicial: 51 (impar = frente)
  - Modo: DUPLEX
- **Acao:** POST /api/bulk-upload/{job_id}/confirm
- **Resultado Esperado:**
  - Pagina 1 → 51 (Folha 26 Frente)
  - Pagina 2 → 52 (Folha 26 Verso)
  - Pagina 3 → 53 (Folha 27 Frente)
  - Metadados de folha/lado salvos

---

### Cenarios Negativos

#### CN-BE-24 - Conflito de numeracao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro ja possui paginas 51-100
- **Dados de Entrada:** Confirmar com pagina_inicial=51
- **Acao:** POST /api/bulk-upload/{job_id}/confirm
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Paginas 51-100 ja existem"
  - Opcoes: sobrescrever ou renumerar

---

## UC05 - Processar Lote em Background

### Cenarios Positivos

#### CN-BE-13 - Criar job de background

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Upload de PDF grande (200 MB)
- **Dados de Entrada:** PDF de 500 paginas
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Job ID retornado
  - Job criado na tabela bulk_jobs
  - Status inicial: QUEUED
  - tenant_id do usuario no job

---

#### CN-BE-14 - Consultar progresso do job

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job em processamento
- **Dados de Entrada:** Job ID
- **Acao:** GET /api/bulk-upload/{job_id}/status
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status atual: PROCESSING
  - Progresso: 65%
  - Paginas processadas: 325 de 500
  - Tempo estimado: 180 segundos

---

#### CN-BE-15 - Cancelar job em processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Job com status PROCESSING
- **Dados de Entrada:** Job ID
- **Acao:** POST /api/bulk-upload/{job_id}/cancel
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status atualizado para CANCELLED
  - Worker interrompe processamento
  - Recursos temporarios limpos

---

### Cenarios Negativos

#### CN-BE-25 - Consultar job inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Job ID nao existe
- **Dados de Entrada:** UUID invalido
- **Acao:** GET /api/bulk-upload/{job_id}/status
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Job nao encontrado"

---

#### CN-BE-26 - Job timeout

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job com timeout de 30 minutos
- **Dados de Entrada:** PDF muito complexo
- **Acao:** Worker processa job
- **Resultado Esperado:**
  - Apos 30 minutos, job marcado como TIMEOUT
  - Progresso salvo
  - Notificacao enviada ao usuario
  - Opcao para retomar

---

#### CN-BE-27 - Falha de memoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** PDF de 500 MB
- **Dados de Entrada:** Sistema com memoria limitada
- **Acao:** Worker processa split
- **Resultado Esperado:**
  - Worker processa em lotes menores
  - OU job falha com status FAILED e mensagem "Memoria insuficiente"
  - Retry automatico com configuracoes ajustadas

---

## Cenarios de Borda

#### CN-BE-28 - Upload de PDF com 1 unica pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com 1 pagina
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Processamento funciona normalmente
  - 1 pagina extraida

---

#### CN-BE-29 - Upload exatamente no limite (500 MB)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com exatamente 500 MB
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Upload aceito (no limite)

---

#### CN-BE-30 - Upload de PDF com 2000 paginas (limite)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com 2000 paginas
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Processamento bem-sucedido
  - 2000 paginas extraidas

---

#### CN-BE-31 - Upload de PDF com 2001 paginas (acima do limite)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com 2001 paginas
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "PDF excede limite de 2000 paginas"

---

#### CN-BE-32 - Reordenar todas as 2000 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 2000 paginas em revisao
- **Dados de Entrada:** Array com nova ordem de 2000 IDs
- **Acao:** PUT /api/bulk-upload/{job_id}/reorder
- **Resultado Esperado:**
  - HTTP 200 OK
  - Operacao completa em < 5 segundos
  - Todas as ordens atualizadas

---

#### CN-BE-33 - Excluir todas as paginas exceto 1

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** 100 paginas em revisao
- **Dados de Entrada:** Excluir 99 paginas
- **Acao:** DELETE /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas 1 pagina restante
  - Job continua valido

---

#### CN-BE-34 - Job com 0 paginas apos exclusao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 100 paginas em revisao
- **Dados de Entrada:** Excluir todas as 100 paginas
- **Acao:** DELETE /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Pelo menos 1 pagina necessaria"

---

#### CN-BE-35 - Processar PDF vazio (0 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** PDF sem conteudo
- **Dados de Entrada:** PDF de 0 bytes
- **Acao:** Worker processa split
- **Resultado Esperado:**
  - Job falha com status FAILED
  - Mensagem "PDF vazio ou sem paginas"

---

## Cenarios de Seguranca

#### CN-BE-36 - Isolamento de jobs por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Job criado pelo Tenant A
- **Acao:** Verificar tenant_id no job
- **Resultado Esperado:**
  - Job possui tenant_id do usuario
  - Queries filtram por tenant_id
  - Usuario do Tenant B NAO consegue acessar job do Tenant A

---

#### CN-BE-37 - Tentativa de acesso cross-tenant via job ID

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, Job do Tenant B
- **Dados de Entrada:** Job ID do Tenant B
- **Acao:** GET /api/bulk-upload/{job_id}/status
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Log de seguranca CRITICO registrado
  - Nenhum dado do Tenant B exposto

---

#### CN-BE-38 - Upload com path traversal no filename

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Filename: "../../etc/passwd.pdf"
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - Filename sanitizado
  - Arquivo salvo com nome seguro
  - Path traversal bloqueado

---

#### CN-BE-39 - Upload com script malicioso em metadados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** PDF com metadados maliciosos
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - Metadados sanitizados
  - Scripts removidos
  - Upload continua normalmente

---

#### CN-BE-40 - SQL Injection em filtro de jobs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/bulk-upload?status=COMPLETED' OR '1'='1
- **Acao:** Listar jobs com payload malicioso
- **Resultado Esperado:**
  - Query parametrizada protege contra injection
  - Apenas jobs do tenant retornados
  - Nenhum dado de outro tenant exposto

---

#### CN-BE-41 - Validar permissoes de usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario com role "Leitor" (sem permissao de upload)
- **Dados de Entrada:** PDF valido
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Usuario sem permissao de upload em massa"

---

#### CN-BE-42 - Tentativa de manipular tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** POST com tenant_id do Tenant B no body
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - Campo tenant_id ignorado
  - Job criado com tenant_id do token
  - OU HTTP 400 rejeitando campo tenant_id

---

#### CN-BE-43 - Limitar rate de uploads por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** 10 uploads em 1 minuto
- **Acao:** POST /api/bulk-upload repetidamente
- **Resultado Esperado:**
  - Primeiros 5 uploads: HTTP 202
  - Apos limite: HTTP 429 Too Many Requests
  - Mensagem "Limite de uploads excedido"

---

#### CN-BE-44 - Validar tipo MIME do arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Arquivo .exe renomeado para .pdf
- **Acao:** POST /api/bulk-upload
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tipo de arquivo invalido"
  - Magic bytes validados (nao apenas extensao)

---

#### CN-BE-45 - Log de todas operacoes de bulk upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Upload realizado
- **Dados de Entrada:** N/A
- **Acao:** Consultar audit_logs
- **Resultado Esperado:**
  - Log com event_type="BULK_UPLOAD"
  - Log contem: user_id, tenant_id, job_id, arquivo_nome, tamanho
  - Timestamp registrado

---

## Cenarios de Performance

#### CN-BE-46 - Throughput de split de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-46 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Worker configurado
- **Dados de Entrada:** PDF com 1000 paginas
- **Acao:** Medir tempo de split
- **Resultado Esperado:**
  - Split completo em < 5 minutos
  - Throughput: > 3 paginas/segundo
  - Uso de memoria < 2 GB

---

#### CN-BE-47 - Concorrencia de multiplos jobs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-47 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** 10 jobs enfileirados
- **Dados de Entrada:** 10 PDFs de 100 paginas cada
- **Acao:** Workers processam em paralelo
- **Resultado Esperado:**
  - Todos os jobs completam
  - Nenhum deadlock
  - Workers processam 3-5 jobs simultaneamente
  - Nenhum impacto em outros tenants

---

#### CN-BE-48 - Tempo de resposta do endpoint de status

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-48 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job em processamento
- **Dados de Entrada:** Job ID
- **Acao:** GET /api/bulk-upload/{job_id}/status
- **Resultado Esperado:**
  - Tempo de resposta < 200ms
  - Query otimizada (usa indices)

---

#### CN-BE-49 - Tamanho do payload de listagem de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-49 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 2000 paginas no job
- **Dados de Entrada:** Job ID, page=1, pageSize=20
- **Acao:** GET /api/bulk-upload/{job_id}/pages
- **Resultado Esperado:**
  - Apenas 20 paginas retornadas
  - Thumbnails como URLs (nao base64)
  - Payload < 100 KB

---

#### CN-BE-50 - Cleanup de jobs antigos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-50 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Jobs com > 30 dias
- **Dados de Entrada:** Cron job de cleanup
- **Acao:** Executar limpeza automatica
- **Resultado Esperado:**
  - Jobs antigos marcados como ARCHIVED
  - Arquivos temporarios deletados
  - Metadata preservada para auditoria

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-015.1 | RF061 | CN-BE-01 a CN-BE-03, CN-BE-16 a CN-BE-20 |
| UC02 | RN-015.2 | UC01 | CN-BE-04 a CN-BE-06, CN-BE-21 a CN-BE-22 |
| UC03 | RN-015.3 | UC02 | CN-BE-07 a CN-BE-10, CN-BE-23 |
| UC04 | RN-015.4 | UC03 | CN-BE-11 a CN-BE-12, CN-BE-24 |
| UC05 | RN-015.5 | UC01 | CN-BE-13 a CN-BE-15, CN-BE-25 a CN-BE-27 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
