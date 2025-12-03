# Cenarios de Teste Backend - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**UC Relacionado:** UC-RF061
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 12 | CN-BE-11 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 8 | CN-BE-28 a CN-BE-35 |
| Integracao | 5 | CN-BE-36 a CN-BE-40 |
| **TOTAL** | **40** | - |

---

## UC02 - Abrir Novo Livro

### Cenarios Positivos

#### CN-BE-01 - Criar livro com dados validos e numeracao automatica

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado com permissao de abertura, tipo de livro cadastrado
- **Dados de Entrada:** tipo_id, serie_id, paginacao=SIMPLES
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com status=ABERTO
  - Numero sequencial gerado automaticamente (ultimo + 1)
  - tenant_id injetado do token
  - data_abertura = data atual
  - Termo de Abertura gerado (job iniciado)

---

#### CN-BE-02 - Criar primeiro livro de uma serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie sem livros cadastrados
- **Dados de Entrada:** tipo_id, serie_id nova
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Numero gerado = 001 (primeiro)
  - Campo `primeiro_livro` = true (metadata)

---

#### CN-BE-03 - Criar livro com numeracao manual (valida)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Ultimo livro = 025
- **Dados de Entrada:** numero=030 (maior que ultimo)
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Numero = 030 (respeitado)
  - Warning retornado: "Numeracao manual fora de sequencia"

---

#### CN-BE-04 - Criar livro com paginacao FRENTE_VERSO

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02, UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo de livro suporta FRENTE_VERSO
- **Dados de Entrada:** paginacao=FRENTE_VERSO
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo `paginacao` = FRENTE_VERSO
  - Calculo de folhas: 1 folha = 2 paginas

---

#### CN-BE-05 - Criar livro com limite de folhas configurado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario define limite
- **Dados de Entrada:** limite_folhas=500
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo `limite_folhas` = 500
  - Campo `folhas_utilizadas` = 0
  - Validacao ativa para quando atingir limite

---

#### CN-BE-06 - Listar livros da serie com filtros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livros existentes em multiplas series
- **Dados de Entrada:** GET /api/livros?serie_id={id}
- **Acao:** Listar livros
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas livros da serie especificada
  - Ordenados por numero (ASC)
  - tenant_id aplicado automaticamente

---

#### CN-BE-07 - Visualizar detalhes de livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro existe e esta ABERTO
- **Dados de Entrada:** GET /api/livros/{id}
- **Acao:** Obter detalhes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Todos os campos do livro retornados
  - Estatisticas: folhas_utilizadas, total_atos
  - Links para termo de abertura

---

#### CN-BE-08 - Editar observacoes de livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com status=ABERTO
- **Dados de Entrada:** PUT /api/livros/{id} { observacoes: "..." }
- **Acao:** Atualizar observacoes
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo `observacoes` atualizado
  - Campo `updated_at` atualizado
  - Log de auditoria registrado

---

#### CN-BE-09 - Atualizar limite de folhas (aumentar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com limite_folhas=300, folhas_utilizadas=250
- **Dados de Entrada:** PUT /api/livros/{id} { limite_folhas: 500 }
- **Acao:** Aumentar limite
- **Resultado Esperado:**
  - HTTP 200 OK
  - limite_folhas = 500
  - Validacao: novo limite > folhas_utilizadas

---

#### CN-BE-10 - Gerar termo de abertura via endpoint

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro criado, termo pendente
- **Dados de Entrada:** POST /api/livros/{id}/termo-abertura
- **Acao:** Solicitar geracao de termo
- **Resultado Esperado:**
  - HTTP 202 Accepted
  - Job de geracao de PDF iniciado
  - Status do termo = GERANDO
  - Retorna job_id para polling

---

### Cenarios Negativos

#### CN-BE-11 - Criar livro sem tipo_id

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** Body sem tipo_id
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "tipo_id obrigatorio"

---

#### CN-BE-12 - Criar livro sem serie_id

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** Body sem serie_id
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "serie_id obrigatorio"

---

#### CN-BE-13 - Criar livro com numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro 025 ja existe na serie
- **Dados de Entrada:** numero=025
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem: "Numero ja utilizado nesta serie"

---

#### CN-BE-14 - Criar livro com numero menor que ultimo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Ultimo livro = 025
- **Dados de Entrada:** numero=020
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Numero deve ser maior que o ultimo (025)"

---

#### CN-BE-15 - Abrir novo livro com anterior ainda aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro 025 da mesma serie com status=ABERTO
- **Dados de Entrada:** numero=026
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem: "Feche o livro anterior (025) antes de abrir novo"

---

#### CN-BE-16 - Criar livro com tipo_id inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** tipo_id nao existe
- **Dados de Entrada:** tipo_id=uuid-inexistente
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem: "Tipo de livro nao encontrado"

---

#### CN-BE-17 - Criar livro com serie_id inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** serie_id nao existe
- **Dados de Entrada:** serie_id=uuid-inexistente
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem: "Serie nao encontrada"

---

#### CN-BE-18 - Criar livro sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem role "Admin"
- **Dados de Entrada:** Dados validos
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem: "Sem permissao para abrir livros"

---

#### CN-BE-19 - Editar livro com status=ENCERRADO

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com status=ENCERRADO
- **Dados de Entrada:** PUT /api/livros/{id} { observacoes: "..." }
- **Acao:** Tentar editar
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Livro encerrado nao pode ser editado"

---

#### CN-BE-20 - Alterar numero de livro existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com numero=025
- **Dados de Entrada:** PUT /api/livros/{id} { numero: 030 }
- **Acao:** Tentar alterar numero
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Numero do livro e imutavel"

---

#### CN-BE-21 - Alterar tipo de livro existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro criado
- **Dados de Entrada:** PUT /api/livros/{id} { tipo_id: outro-tipo }
- **Acao:** Tentar alterar tipo
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Tipo do livro e imutavel"

---

#### CN-BE-22 - Alterar paginacao com atos ja registrados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com atos registrados
- **Dados de Entrada:** PUT /api/livros/{id} { paginacao: FRENTE_VERSO }
- **Acao:** Tentar alterar paginacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Paginacao nao pode ser alterada apos primeiro ato"

---

## Cenarios de Borda

#### CN-BE-23 - Criar livro com numero maximo permitido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** numero=9999 (limite)
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Warning: "Proximo do limite de numeracao"

---

#### CN-BE-24 - Criar livro com limite de folhas = 1

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** limite_folhas=1
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - limite_folhas = 1 (aceito)

---

#### CN-BE-25 - Criar livro com observacoes muito longas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** observacoes com 500 caracteres
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created se <= limite
  - HTTP 400 se > 500 caracteres

---

#### CN-BE-26 - Tentar diminuir limite de folhas abaixo do utilizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** limite_folhas=500, folhas_utilizadas=400
- **Dados de Entrada:** PUT /api/livros/{id} { limite_folhas: 300 }
- **Acao:** Tentar diminuir limite
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem: "Limite nao pode ser menor que folhas utilizadas (400)"

---

#### CN-BE-27 - Serie com 999 livros (proximo do limite)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Serie com 999 livros
- **Dados de Entrada:** Criar livro 1000
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Warning: "Serie proxima do limite de livros"

---

## Cenarios de Seguranca

#### CN-BE-28 - Tentar criar livro em serie de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, serie do Tenant B
- **Dados de Entrada:** serie_id do Tenant B
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO

---

#### CN-BE-29 - Tentar visualizar livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** GET /api/livros/{id-tenant-b}
- **Acao:** Tentar visualizar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Log de seguranca registrado

---

#### CN-BE-30 - Tentar editar livro de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, livro do Tenant B
- **Dados de Entrada:** PUT /api/livros/{id-tenant-b}
- **Acao:** Tentar editar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Livro NAO atualizado

---

#### CN-BE-31 - Injecao de tenant_id no body ignorada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Body com tenant_id do Tenant B
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - tenant_id = Tenant A (do token)
  - tenant_id do body IGNORADO

---

#### CN-BE-32 - SQL Injection em parametro numero

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** numero="1' OR '1'='1"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Query parametrizada protege
  - Nenhum dado exposto

---

#### CN-BE-33 - Rate limiting em criacao de livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** 10 requisicoes em 1 minuto
- **Acao:** POST rapido multiplo
- **Resultado Esperado:**
  - Primeiras 5: HTTP 201
  - Apos limite: HTTP 429 Too Many Requests

---

#### CN-BE-34 - Validar logs de auditoria em criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro criado com sucesso
- **Dados de Entrada:** N/A
- **Acao:** Consultar audit_logs
- **Resultado Esperado:**
  - Log com event_type="LIVRO_CRIADO"
  - Campos: user_id, tenant_id, livro_id
  - Timestamp correto

---

#### CN-BE-35 - Validar logs em tentativa cross-tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tentativa de criar livro em serie de outro tenant
- **Dados de Entrada:** N/A
- **Acao:** Consultar security_logs
- **Resultado Esperado:**
  - Log com event_type="CROSS_TENANT_LIVRO"
  - severity="CRITICO"
  - Todos os campos de auditoria preenchidos

---

## Cenarios de Integracao

#### CN-BE-36 - Integracao com RF060 (Tipo de Livro)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipo de livro cadastrado no RF060
- **Dados de Entrada:** tipo_id valido
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - Livro criado com tipo vinculado
  - Configuracoes do tipo aplicadas (ex: limite_folhas padrao)

---

#### CN-BE-37 - Integracao com RF004 (Series)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie cadastrada no RF004
- **Dados de Entrada:** serie_id valida
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - Livro vinculado a serie
  - Numeracao respeitando sequencia da serie

---

#### CN-BE-38 - Geracao de termo de abertura (RF062)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro criado
- **Dados de Entrada:** POST /api/livros/{id}/termo-abertura
- **Acao:** Solicitar geracao
- **Resultado Esperado:**
  - Job de geracao iniciado
  - Documento PDF gerado com dados do livro
  - Webhook de conclusao disparado

---

#### CN-BE-39 - Calculo de estatisticas apos criar ato

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro aberto, ato registrado
- **Dados de Entrada:** N/A (trigger apos criar ato)
- **Acao:** GET /api/livros/{id}
- **Resultado Esperado:**
  - folhas_utilizadas atualizado
  - total_atos incrementado
  - primeiro_ato_data preenchido (se primeiro)

---

#### CN-BE-40 - Validacao de numeracao com concorrencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Duas requisicoes simultaneas
- **Dados de Entrada:** Ambas solicitam proximo numero
- **Acao:** POST /api/livros (2x simultaneo)
- **Resultado Esperado:**
  - Lock pessimista na serie
  - Uma cria livro 026, outra cria 027
  - Nenhuma duplicacao de numero

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-061.1 | RF060, RF004 | CN-BE-06 |
| UC02 | RN-061.1, RN-061.2, RN-061.3 | RF060, RF004 | CN-BE-01 a CN-BE-05, CN-BE-11 a CN-BE-22 |
| UC03 | - | UC02 | CN-BE-07 |
| UC04 | RN-061.4 | UC02 | CN-BE-08, CN-BE-09 |
| UC05 | RN-061.3, RN-061.5 | UC02 | CN-BE-04, CN-BE-22 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
