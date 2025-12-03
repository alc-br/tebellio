# Cenarios de Teste Backend - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**UC Relacionado:** UC-RF016
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 8 | CN-BE-28 a CN-BE-35 |
| Seguranca (Multi-tenant) | 6 | CN-BE-36 a CN-BE-41 |
| Performance | 4 | CN-BE-42 a CN-BE-45 |
| **TOTAL** | **45** | - |

---

## UC01 - Definir Modo de Paginacao

### Cenarios Positivos

#### CN-BE-01 - Criar livro com modo SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado com permissao de criar livros
- **Dados de Entrada:** numero=1, tipo="NOTAS", modo_paginacao="SIMPLEX"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com modo_paginacao = "SIMPLEX"
  - Campo modo_paginacao armazenado no banco
  - Resposta inclui modo_paginacao no JSON

---

#### CN-BE-02 - Criar livro com modo DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** numero=2, tipo="NOTAS", modo_paginacao="DUPLEX"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com modo_paginacao = "DUPLEX"
  - Validacao de modo valido aplicada
  - tenant_id injetado automaticamente

---

#### CN-BE-03 - Herdar modo padrao do tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipo de livro com modo_paginacao_padrao = "DUPLEX"
- **Dados de Entrada:** numero=3, tipo="ESCRITURAS", modo_paginacao=null
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - modo_paginacao herdado do tipo (DUPLEX)
  - Campo preenchido automaticamente

---

## UC02 - Inserir Pagina com Face

### Cenarios Positivos

#### CN-BE-04 - Inserir pagina como FRENTE em livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX criado, folha vazia
- **Dados de Entrada:** livro_id, folha=1, face="FRENTE", arquivo_upload
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created
  - Pagina criada com numero = 1 (calculado: (1-1)*2+1)
  - face = "FRENTE"
  - folha = 1
  - arquivo processado e armazenado

---

#### CN-BE-05 - Inserir pagina como VERSO em livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX, folha 1 ja tem FRENTE
- **Dados de Entrada:** livro_id, folha=1, face="VERSO", arquivo_upload
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created
  - Pagina criada com numero = 2 (calculado: 1*2)
  - face = "VERSO"
  - folha = 1
  - Folha agora completa (FRENTE + VERSO)

---

#### CN-BE-06 - Calcular numero da pagina automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX
- **Dados de Entrada:** folha=15, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - numero_pagina = 29 (calculado: (15-1)*2+1)
  - Calculo aplicado corretamente
  - face="FRENTE" armazenado

---

#### CN-BE-07 - Inserir pagina em livro SIMPLEX (sem face)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro SIMPLEX criado
- **Dados de Entrada:** livro_id, folha=1, face=null, arquivo_upload
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created
  - Pagina criada com numero = 1 (sequencial)
  - face = null (nao aplicavel em SIMPLEX)
  - 1 folha = 1 pagina

---

## UC03 - Validar Sequencia Frente-Verso

### Cenarios Positivos

#### CN-BE-08 - Validar sequencia correta FRENTE -> VERSO

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX, folha 1 tem FRENTE
- **Dados de Entrada:** folha=1, face="VERSO"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created
  - Validacao aprova sequencia correta
  - Pagina inserida com sucesso

---

### Cenarios Negativos

#### CN-BE-16 - Rejeitar VERSO sem FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro DUPLEX, folha vazia
- **Dados de Entrada:** folha=1, face="VERSO", arquivo
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Insira a frente primeiro"
  - Pagina NAO criada
  - Validacao bloqueia operacao

---

#### CN-BE-17 - Rejeitar FRENTE duplicada na mesma folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Folha ja tem FRENTE
- **Dados de Entrada:** folha=1, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Frente ja cadastrada para esta folha"
  - Pagina NAO criada

---

#### CN-BE-18 - Rejeitar insercao em folha completa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Folha tem FRENTE e VERSO
- **Dados de Entrada:** folha=1, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Folha completa (frente e verso ja cadastrados)"

---

## UC04 - Marcar Verso em Branco

### Cenarios Positivos

#### CN-BE-09 - Marcar verso como EM_BRANCO

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro DUPLEX, folha com FRENTE, verso vazio
- **Dados de Entrada:** livro_id, folha=1, marcar_verso_branco=true
- **Acao:** PATCH /api/livros/{id}/paginas/folha/{folha}/verso-branco
- **Resultado Esperado:**
  - HTTP 200 OK
  - Registro criado com estado = "EM_BRANCO"
  - Folha considerada completa
  - numero_pagina do verso calculado

---

#### CN-BE-10 - Reverter verso em branco para permitir upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Verso marcado como EM_BRANCO
- **Dados de Entrada:** folha=1, face="VERSO", arquivo
- **Acao:** POST /api/livros/{id}/paginas (sobrescreve)
- **Resultado Esperado:**
  - HTTP 201 Created
  - Estado atualizado de EM_BRANCO para PREENCHIDO
  - Arquivo inserido no verso

---

### Cenarios Negativos

#### CN-BE-19 - Rejeitar marcar verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Folha vazia (sem frente)
- **Dados de Entrada:** folha=1, marcar_verso_branco=true
- **Acao:** PATCH /api/livros/{id}/paginas/folha/{folha}/verso-branco
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Insira a frente primeiro"

---

## UC05 - Visualizar Livro com Paginacao

### Cenarios Positivos

#### CN-BE-11 - Listar paginas de livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro SIMPLEX com 10 paginas
- **Dados de Entrada:** livro_id
- **Acao:** GET /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 200 OK
  - 10 paginas retornadas
  - face = null em todas
  - Ordenacao por numero_pagina ASC

---

#### CN-BE-12 - Listar paginas de livro DUPLEX agrupadas por folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro DUPLEX com 5 folhas completas
- **Dados de Entrada:** livro_id, agrupar_por_folha=true
- **Acao:** GET /api/livros/{id}/paginas?agrupar_por_folha=true
- **Resultado Esperado:**
  - HTTP 200 OK
  - 5 grupos (folhas) retornados
  - Cada grupo tem "frente" e "verso"
  - folhas ordenadas por numero

---

#### CN-BE-13 - Buscar pagina especifica por numero

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com paginas cadastradas
- **Dados de Entrada:** livro_id, numero_pagina=29
- **Acao:** GET /api/livros/{id}/paginas/29
- **Resultado Esperado:**
  - HTTP 200 OK
  - Pagina 29 retornada
  - Inclui metadados (folha, face, arquivo_url)

---

#### CN-BE-14 - Detectar paginas em branco automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Upload de imagem com > 95% pixels brancos
- **Dados de Entrada:** arquivo de imagem em branco
- **Acao:** POST /api/livros/{id}/paginas com deteccao_auto=true
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo pagina_em_branco = true
  - Flag de deteccao automatica registrada
  - Alerta/aviso no response

---

#### CN-BE-15 - Reordenar paginas (drag and drop)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 5 paginas
- **Dados de Entrada:** nova_ordem=[3,1,2,5,4]
- **Acao:** PATCH /api/livros/{id}/paginas/reordenar
- **Resultado Esperado:**
  - HTTP 200 OK
  - numero_pagina atualizado para todas
  - Sequencia validada antes de aplicar
  - Validacao de frente/verso mantida

---

## Cenarios de Borda

#### CN-BE-28 - Livro com 1000+ folhas DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro DUPLEX
- **Dados de Entrada:** folha=1000, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 1999 calculado corretamente
  - Calculo suporta grandes numeros

---

#### CN-BE-29 - Modo de paginacao imutavel apos primeira pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com 1 pagina cadastrada
- **Dados de Entrada:** modo_paginacao="DUPLEX" (alteracao)
- **Acao:** PATCH /api/livros/{id}
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Modo de paginacao nao pode ser alterado apos primeira pagina"

---

#### CN-BE-30 - Folha com numero 0 ou negativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro DUPLEX
- **Dados de Entrada:** folha=0, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Numero da folha deve ser >= 1"

---

#### CN-BE-31 - Face invalida em livro DUPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro DUPLEX
- **Dados de Entrada:** folha=1, face="INVALIDA"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Face deve ser FRENTE ou VERSO"

---

#### CN-BE-32 - Face fornecida em livro SIMPLEX

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro SIMPLEX
- **Dados de Entrada:** folha=1, face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 201 Created (ignora face)
  - OU HTTP 400 com mensagem "Face nao aplicavel em modo SIMPLEX"

---

#### CN-BE-33 - Lacuna de folhas (folha 1, depois folha 5)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com folha 1 completa
- **Dados de Entrada:** folha=5, face="FRENTE" (pula 2,3,4)
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - OU HTTP 201 com aviso "Lacuna detectada: folhas 2-4 ausentes"
  - Depende da regra de negocio: permitir ou bloquear

---

#### CN-BE-34 - Upload de arquivo muito grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Limite de upload = 10MB
- **Dados de Entrada:** arquivo de 15MB
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 413 Payload Too Large
  - Mensagem: "Arquivo excede limite de 10MB"

---

#### CN-BE-35 - Paginacao de listagem com muitas paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 500 paginas
- **Dados de Entrada:** page=10, pageSize=20
- **Acao:** GET /api/livros/{id}/paginas?page=10&pageSize=20
- **Resultado Esperado:**
  - HTTP 200 OK
  - 20 paginas retornadas (pag 181-200)
  - totalCount = 500
  - hasNextPage = true

---

## Cenarios de Seguranca (Multi-tenant)

#### CN-BE-36 - Isolamento: usuario do Tenant A nao acessa paginas do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** livro_id do Tenant B
- **Acao:** GET /api/livros/{id-tenant-b}/paginas
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado retornado
  - Log de seguranca registrado

---

#### CN-BE-37 - Isolamento: criar pagina em livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** livro_id do Tenant B, arquivo
- **Acao:** POST /api/livros/{id-tenant-b}/paginas
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Pagina NAO criada
  - Log de tentativa cross-tenant

---

#### CN-BE-38 - Validacao de tenant_id em todas as queries

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Token com tenant_id do Tenant A
- **Dados de Entrada:** N/A
- **Acao:** Inspecionar SQL gerado nas queries
- **Resultado Esperado:**
  - Todas as queries incluem WHERE tenant_id = {tenant-a}
  - JOIN tables tambem filtradas por tenant_id
  - Nenhuma query sem filtro de tenant

---

#### CN-BE-39 - SQL Injection em parametro folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** folha="1' OR '1'='1", face="FRENTE"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Validacao rejeita input malicioso
  - Query parametrizada previne injection

---

#### CN-BE-40 - Validacao de tipo de arquivo (apenas imagens)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario tentando upload
- **Dados de Entrada:** arquivo .exe ou .sh
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Apenas imagens sao permitidas (PNG, JPG, PDF)"
  - Upload bloqueado

---

#### CN-BE-41 - Prevencao de Path Traversal no nome do arquivo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario fazendo upload
- **Dados de Entrada:** filename="../../etc/passwd.jpg"
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - Nome do arquivo sanitizado
  - Arquivo salvo com nome seguro (UUID.jpg)
  - Path traversal bloqueado

---

## Cenarios de Performance

#### CN-BE-42 - Tempo de processamento de upload de imagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Imagem de 5MB
- **Dados de Entrada:** Arquivo de imagem valido
- **Acao:** POST /api/livros/{id}/paginas
- **Resultado Esperado:**
  - Tempo de resposta < 3s
  - Upload + processamento + salvamento
  - Thumbnail gerado (se aplicavel)

---

#### CN-BE-43 - Deteccao de pagina em branco (analise de imagem)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Deteccao automatica habilitada
- **Dados de Entrada:** Imagem de 3MB
- **Acao:** POST /api/livros/{id}/paginas?detectar_branco=true
- **Resultado Esperado:**
  - Analise de imagem completa em < 2s
  - Deteccao retorna true/false
  - Performance nao degrada upload

---

#### CN-BE-44 - Listagem de 100 paginas com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 100 paginas
- **Dados de Entrada:** page=1, pageSize=50
- **Acao:** GET /api/livros/{id}/paginas?page=1&pageSize=50
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Query otimizada com LIMIT/OFFSET
  - Indice usado

---

#### CN-BE-45 - Reordenacao de 50 paginas simultaneas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Performance |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com 50 paginas
- **Dados de Entrada:** Array com nova ordem de 50 IDs
- **Acao:** PATCH /api/livros/{id}/paginas/reordenar
- **Resultado Esperado:**
  - Tempo de resposta < 2s
  - Update em batch (transacao)
  - Rollback em caso de erro

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios | Regras de Negocio | Pre-requisitos |
|-------------|----------|-------------------|----------------|
| UC01 | CN-BE-01 a CN-BE-03 | RN-016.1 | RF061 |
| UC02 | CN-BE-04 a CN-BE-07, CN-BE-14 a CN-BE-15 | RN-016.2, RN-016.3 | UC01 |
| UC03 | CN-BE-08, CN-BE-16 a CN-BE-18 | RN-016.4 | UC02 |
| UC04 | CN-BE-09 a CN-BE-10, CN-BE-19 | RN-016.5 | UC02 |
| UC05 | CN-BE-11 a CN-BE-13 | RN-016.6 | UC01 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
