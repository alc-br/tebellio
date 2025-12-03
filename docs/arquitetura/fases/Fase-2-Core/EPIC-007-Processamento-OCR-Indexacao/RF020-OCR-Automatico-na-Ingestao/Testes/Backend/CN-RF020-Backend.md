# Cenarios de Teste Backend - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF020 - OCR Automatico na Ingestao
**UC Relacionado:** UC-RF020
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

## UC01 - Executar OCR na Ingestao

### Cenarios Positivos

#### CN-BE-01 - Processar imagem PNG com Tesseract

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento PNG enviado ao sistema
- **Dados de Entrada:** arquivo_id, tipo_arquivo="PNG", motor="tesseract"
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Job de OCR enfileirado
  - Job_id retornado
  - Status inicial: QUEUED
  - Motor selecionado: Tesseract
  - tenant_id do usuario aplicado ao job

---

#### CN-BE-02 - Processar PDF scaneado com AWS Textract

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** PDF scaneado enviado
- **Dados de Entrada:** arquivo_id, tipo_arquivo="PDF", motor="aws_textract"
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Job enfileirado com prioridade configurada
  - Motor: AWS Textract
  - Credenciais AWS validadas
  - Regiao AWS configurada

---

#### CN-BE-03 - Pre-processamento: deskew e binarizacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Imagem inclinada enviada
- **Dados de Entrada:** imagem com inclinacao de 5 graus
- **Acao:** Executar pipeline de pre-processamento
- **Resultado Esperado:**
  - Imagem corrigida (deskew aplicado)
  - Binarizacao aplicada (P&B)
  - Ruido removido
  - DPI normalizado para 300
  - Imagem processada armazenada temporariamente

---

#### CN-BE-04 - OCR multi-pagina em paralelo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** PDF com 10 paginas
- **Dados de Entrada:** pdf_multipaginas.pdf
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Paginas processadas em paralelo (workers)
  - Texto extraido de todas as 10 paginas
  - Resultados agregados por pagina
  - Ordem das paginas preservada
  - Tempo total < soma do tempo individual

---

#### CN-BE-05 - Armazenar resultado com confianca acima de 80%

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** OCR executado com sucesso
- **Dados de Entrada:** Texto extraido com confianca 85%
- **Acao:** Armazenar resultado
- **Resultado Esperado:**
  - Texto salvo na tabela ocr_results
  - Campo confidence = 85.0
  - Campo status = "COMPLETED"
  - tenant_id aplicado
  - created_at preenchido
  - Indice de busca atualizado

---

#### CN-BE-06 - Atualizar indice de busca apos OCR

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Texto extraido via OCR
- **Dados de Entrada:** Texto: "Certidao de Nascimento Joao Silva"
- **Acao:** Indexar texto
- **Resultado Esperado:**
  - Indice fulltext atualizado
  - Documento pesquisavel por "Joao Silva"
  - Documento pesquisavel por "Certidao"
  - Busca retorna documento corretamente
  - tenant_id aplicado no indice

---

#### CN-BE-07 - Extrair texto de PDF ja pesquisavel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** PDF com camada de texto
- **Dados de Entrada:** pdf_pesquisavel.pdf
- **Acao:** Detectar texto existente
- **Resultado Esperado:**
  - Sistema detecta texto existente
  - OCR pulado (nao necessario)
  - Texto extraido diretamente do PDF
  - confidence = 100.0
  - Tempo de processamento < 1s

---

#### CN-BE-08 - Consultar status de job via polling

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Job de OCR enfileirado
- **Dados de Entrada:** job_id valido
- **Acao:** GET /api/ocr/jobs/{job_id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status atual do job retornado
  - Progresso em % (se multipaginas)
  - ETA estimado (se disponivel)
  - tenant_id validado

---

#### CN-BE-09 - Fila prioriza documentos urgentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Fila com 10 jobs normais
- **Dados de Entrada:** Job com prioridade=ALTA
- **Acao:** Enfileirar job urgente
- **Resultado Esperado:**
  - Job urgente processado primeiro
  - Jobs normais aguardam
  - Ordem respeitada dentro da mesma prioridade
  - Metricas de fila atualizadas

---

#### CN-BE-10 - Metricas de OCR coletadas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Jobs de OCR processados
- **Dados de Entrada:** N/A
- **Acao:** GET /api/ocr/metrics
- **Resultado Esperado:**
  - queue_size retornado
  - processing_time medio calculado
  - success_rate calculado
  - pages_per_hour calculado
  - error_rate calculado
  - Metricas filtradas por tenant_id

---

#### CN-BE-11 - Configurar motor OCR padr ao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario admin
- **Dados de Entrada:** { motor: "aws_textract", idiomas: ["pt-BR"], timeout: 30 }
- **Acao:** PUT /api/ocr/config
- **Resultado Esperado:**
  - HTTP 200 OK
  - Configuracao salva
  - tenant_id aplicado na config
  - Proximos jobs usam nova config
  - Validacao de credenciais AWS executada

---

#### CN-BE-12 - Reprocessar OCR com motor diferente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento ja processado com Tesseract
- **Dados de Entrada:** documento_id, novo_motor="aws_textract"
- **Acao:** POST /api/ocr/reprocess
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Novo job criado
  - Motor: AWS Textract
  - Resultado anterior preservado
  - Comparacao antes/depois disponivel

---

#### CN-BE-13 - Isolamento multi-tenant em jobs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Token com tenant_id A
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - Job criado com tenant_id A
  - Job NAO visivel para Tenant B
  - Listagem de jobs filtra por tenant_id
  - Recursos isolados por tenant

---

#### CN-BE-14 - Webhook de notificacao apos conclusao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Webhook configurado
- **Dados de Entrada:** webhook_url configurado
- **Acao:** Processar OCR ate conclusao
- **Resultado Esperado:**
  - POST enviado para webhook_url
  - Payload contem job_id, status, resultado
  - Retry em caso de falha (3 tentativas)
  - Timeout de 5s por tentativa

---

#### CN-BE-15 - Log detalhado de processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** OCR em execucao
- **Dados de Entrada:** Job em processamento
- **Acao:** Verificar logs
- **Resultado Esperado:**
  - Log de inicio do job
  - Log de cada etapa (pre-proc, OCR, pos-proc)
  - Log de tempo de cada etapa
  - Log de conclusao
  - tenant_id em todos os logs

---

### Cenarios Negativos

#### CN-BE-16 - Imagem corrompida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Arquivo corrompido
- **Dados de Entrada:** imagem_corrompida.png
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Arquivo corrompido ou ilegivel"
  - Job NAO enfileirado
  - Log de erro registrado

---

#### CN-BE-17 - Motor OCR indisponivel

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** AWS Textract offline
- **Dados de Entrada:** motor="aws_textract"
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Job enfileirado
  - Tentativa de processamento falha
  - Fallback para motor local (Tesseract)
  - OU retry com backoff
  - Status: RETRY

---

#### CN-BE-18 - Timeout de processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Pagina muito complexa
- **Dados de Entrada:** Timeout configurado: 30s
- **Acao:** Processar pagina que demora 60s
- **Resultado Esperado:**
  - Processamento interrompido apos 30s
  - Status: FAILED
  - error_type: TIMEOUT
  - Retry agendado com timeout maior
  - Log de erro detalhado

---

#### CN-BE-19 - Limite de API excedido (AWS Textract)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Limite de API AWS atingido
- **Dados de Entrada:** Multiplos jobs simultaneos
- **Acao:** Processar job adicional
- **Resultado Esperado:**
  - HTTP 429 ou erro de API
  - Job reenfileirado com delay
  - Status: RETRY
  - delay = 60s
  - Alerta enviado ao admin

---

#### CN-BE-20 - Imagem com qualidade muito baixa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem com DPI < 150
- **Dados de Entrada:** imagem_baixa_qualidade.jpg
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Processamento completa
  - confidence < 50%
  - Status: LOW_CONFIDENCE
  - Flag de revisao manual ativada
  - Alerta ao usuario

---

#### CN-BE-21 - Arquivo sem tenant_id

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Token sem tenant_id
- **Dados de Entrada:** Token invalido
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "TenantID ausente"
  - Job NAO criado
  - Log de seguranca registrado

---

#### CN-BE-22 - Formato de arquivo nao suportado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Arquivo .docx enviado
- **Dados de Entrada:** documento.docx
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Formato nao suportado. Use: PNG, JPG, PDF"
  - Lista de formatos aceitos no erro

---

#### CN-BE-23 - Credenciais AWS invalidas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin configura motor AWS
- **Dados de Entrada:** aws_access_key_id="INVALIDO"
- **Acao:** PUT /api/ocr/config
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Credenciais AWS invalidas"
  - Configuracao NAO salva
  - Teste de conexao falha

---

#### CN-BE-24 - Idioma nao suportado pelo motor

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Motor Tesseract
- **Dados de Entrada:** idioma="ja" (japones nao instalado)
- **Acao:** PUT /api/ocr/config
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Idioma nao suportado"
  - Lista de idiomas disponiveis

---

#### CN-BE-25 - Fila bloqueada (todos workers travados)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Todos os workers travados
- **Dados de Entrada:** Fila com 50 jobs
- **Acao:** Monitorar fila
- **Resultado Esperado:**
  - Alerta de fila bloqueada
  - Email enviado ao admin
  - Dashboard mostra status WARNING
  - Sugestao de restart dos workers

---

#### CN-BE-26 - Tentativa de reprocessar job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Tenant A, Job do Tenant B
- **Dados de Entrada:** job_id do Tenant B
- **Acao:** POST /api/ocr/reprocess
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log CRITICO de tentativa cross-tenant
  - Job NAO reprocessado

---

#### CN-BE-27 - Out of memory no processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Imagem muito grande (50MB)
- **Dados de Entrada:** imagem_gigante.tif
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Erro OUT_OF_MEMORY detectado
  - Job falha graciosamente
  - Sugestao de dividir imagem
  - OU processamento em chunks
  - Status: FAILED com detalhes

---

### Cenarios de Borda

#### CN-BE-28 - PDF com 100 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Limite configurado: 50 paginas
- **Dados de Entrada:** pdf_100_paginas.pdf
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Limite de 50 paginas excedido"
  - OU processamento em lote (dividido)

---

#### CN-BE-29 - Imagem com caracteres especiais

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem com acentos, cedilha, simbolos
- **Dados de Entrada:** Texto: "Sao Paulo - Certidao R$ 150,00"
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Caracteres especiais reconhecidos
  - UTF-8 preservado
  - "Sao" reconhecido como "Sao"
  - Simbolo R$ reconhecido

---

#### CN-BE-30 - Texto manuscrito

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem com texto manuscrito
- **Dados de Entrada:** certidao_manuscrita.jpg
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - OCR tenta processar
  - confidence muito baixa (< 30%)
  - Flag de revisao manual ativada
  - Recomendacao de uso de motor especifico (Azure)

---

#### CN-BE-31 - Processamento simultaneo de 10 jobs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** 8 workers disponiveis
- **Dados de Entrada:** 10 jobs simultaneos
- **Acao:** Enfileirar todos
- **Resultado Esperado:**
  - 8 jobs processados imediatamente
  - 2 jobs aguardam na fila
  - Nenhum deadlock
  - Todos jobs completam

---

#### CN-BE-32 - Job expirado (muito tempo na fila)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Job enfileirado ha 24h
- **Dados de Entrada:** TTL configurado: 24h
- **Acao:** Worker pega job expirado
- **Resultado Esperado:**
  - Job marcado como EXPIRED
  - NAO processado
  - Usuario notificado (se webhook)
  - Job removido da fila

---

#### CN-BE-33 - Cancelamento de job em processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Job em status PROCESSING
- **Dados de Entrada:** job_id
- **Acao:** DELETE /api/ocr/jobs/{job_id}
- **Resultado Esperado:**
  - HTTP 200 OK (se ainda cancelavel)
  - OU HTTP 409 Conflict (se ja muito avancado)
  - Worker interrompe processamento
  - Status: CANCELLED
  - Recursos liberados

---

#### CN-BE-34 - Imagem rotacionada 180 graus

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem de cabeca para baixo
- **Dados de Entrada:** imagem_180.jpg
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Pre-processamento detecta rotacao
  - Imagem corrigida automaticamente
  - OCR executado na imagem corrigida
  - Texto extraido corretamente

---

#### CN-BE-35 - PDF protegido por senha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** PDF com senha
- **Dados de Entrada:** pdf_protegido.pdf
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "PDF protegido por senha"
  - Orientacao para remover protecao

---

### Cenarios de Seguranca

#### CN-BE-36 - Validar isolamento de tenant em jobs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Tenant A, Job do Tenant B
- **Dados de Entrada:** job_id do Tenant B
- **Acao:** GET /api/ocr/jobs/{job_id}
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log CRITICO registrado
  - tenant_id validado

---

#### CN-BE-37 - Tentar forcar tenant_id no payload

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Tenant A
- **Dados de Entrada:** { documento_id: "...", tenant_id: "tenant-b-uuid" }
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - tenant_id do TOKEN usado (nao do body)
  - OU HTTP 400 rejeitando campo tenant_id
  - Job criado com tenant_id correto

---

#### CN-BE-38 - SQL Injection no job_id

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario malicioso
- **Dados de Entrada:** job_id="1' OR tenant_id='outro-tenant'--"
- **Acao:** GET /api/ocr/jobs/{job_id}
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Query parametrizada protege
  - Nenhum dado vazado
  - Log de seguranca registrado

---

#### CN-BE-39 - Path traversal em nome de arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Upload de arquivo
- **Dados de Entrada:** filename="../../etc/passwd"
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - Filename sanitizado
  - Path traversal bloqueado
  - Arquivo salvo em diretorio seguro
  - UUID usado como nome real

---

#### CN-BE-40 - Executar script malicioso via OCR

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Imagem com texto "<script>alert('xss')</script>"
- **Dados de Entrada:** imagem_xss.png
- **Acao:** Processar OCR
- **Resultado Esperado:**
  - Texto extraido e sanitizado
  - HTML/scripts escapados
  - Armazenado como texto plano
  - Nenhum codigo executado

---

#### CN-BE-41 - Log de tentativa cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tentativa de acesso cross-tenant
- **Dados de Entrada:** N/A
- **Acao:** Consultar security_logs
- **Resultado Esperado:**
  - Log com event_type="CROSS_TENANT_OCR"
  - severity="CRITICO"
  - Campos: user_id, tenant_id, job_id, timestamp

---

#### CN-BE-42 - Rate limiting em processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario tenta processar 100 jobs em 1 minuto
- **Dados de Entrada:** 100 requisicoes rapidas
- **Acao:** POST /api/ocr/process (multiplas vezes)
- **Resultado Esperado:**
  - Primeiras 10-20 aceitas
  - Demais: HTTP 429 Too Many Requests
  - Mensagem "Limite de processamento excedido"

---

#### CN-BE-43 - Validar assinatura de webhook

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Webhook configurado
- **Dados de Entrada:** Payload de webhook
- **Acao:** Enviar webhook
- **Resultado Esperado:**
  - Header X-Signature presente
  - HMAC SHA256 da payload
  - Receptor pode validar assinatura

---

#### CN-BE-44 - Protecao contra SSRF via URL

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** OCR aceita URL de imagem
- **Dados de Entrada:** url="http://localhost:9000/admin"
- **Acao:** POST /api/ocr/process
- **Resultado Esperado:**
  - URL validada
  - IPs privados bloqueados
  - localhost bloqueado
  - Apenas URLs publicas aceitas

---

#### CN-BE-45 - Criptografia de resultados sensiveis

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Documento com dados sensiveis
- **Dados de Entrada:** Certidao com CPF
- **Acao:** Armazenar resultado OCR
- **Resultado Esperado:**
  - Texto armazenado criptografado (se configurado)
  - Decriptacao sob demanda
  - Chaves gerenciadas por KMS

---

### Cenarios de Performance

#### CN-BE-46 - Tempo de processamento por pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-46 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Imagem padrao (A4, 300 DPI)
- **Dados de Entrada:** imagem_padrao.png
- **Acao:** Processar OCR com Tesseract
- **Resultado Esperado:**
  - Tempo < 3s por pagina
  - CPU < 80% durante processamento
  - Memoria < 500MB por worker

---

#### CN-BE-47 - Throughput de fila

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-47 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** 8 workers ativos
- **Dados de Entrada:** 100 jobs enfileirados
- **Acao:** Processar todos
- **Resultado Esperado:**
  - Throughput > 50 paginas/hora
  - Todos os jobs completam em < 30min
  - Nenhum worker ocioso

---

#### CN-BE-48 - Escalabilidade de workers

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-48 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Fila com 500 jobs
- **Dados de Entrada:** Auto-scaling configurado
- **Acao:** Monitorar escalabilidade
- **Resultado Esperado:**
  - Workers aumentam automaticamente
  - De 4 para 16 workers
  - Tempo total reduzido em 4x

---

#### CN-BE-49 - Cache de resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-49 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Mesmo documento processado 2x
- **Dados de Entrada:** documento_id duplicado
- **Acao:** Reprocessar
- **Resultado Esperado:**
  - Cache detectado (se hash identico)
  - Resultado retornado imediatamente
  - Nao executa OCR novamente
  - Tempo < 100ms

---

#### CN-BE-50 - Otimizacao de imagem grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-50 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem 10MB (4000x6000 px)
- **Dados de Entrada:** imagem_grande.tif
- **Acao:** Pre-processar
- **Resultado Esperado:**
  - Imagem redimensionada para DPI ideal
  - Tamanho reduzido para ~2MB
  - Qualidade preservada
  - Tempo de pre-proc < 2s

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Cenarios de Teste |
|-------------|-------------------|-------------------|
| UC01 | RN-020.1 | CN-BE-01 a CN-BE-07, CN-BE-13 a CN-BE-15 |
| UC02 | RN-020.2 | CN-BE-11, CN-BE-23, CN-BE-24 |
| UC03 | RN-020.3 | CN-BE-08 a CN-BE-10, CN-BE-25, CN-BE-31 a CN-BE-33 |
| UC04 | RN-020.4 | CN-BE-16 a CN-BE-20, CN-BE-27 |
| UC05 | RN-020.5 | CN-BE-12, CN-BE-26 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
