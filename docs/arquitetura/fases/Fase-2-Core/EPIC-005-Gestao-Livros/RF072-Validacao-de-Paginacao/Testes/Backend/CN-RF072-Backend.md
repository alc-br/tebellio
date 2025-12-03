# Cenarios de Teste Backend - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**UC Relacionado:** UC-RF072
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 12 | CN-BE-01 a CN-BE-12 |
| Negativos (Validacoes) | 10 | CN-BE-13 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 5 | CN-BE-28 a CN-BE-32 |
| Performance | 3 | CN-BE-33 a CN-BE-35 |
| **TOTAL** | **35** | - |

---

## UC01 - Validar Insercao Simplex

### Cenarios Positivos

#### CN-BE-01 - Inserir primeira pagina em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro configurado como SIMPLEX sem paginas
- **Dados de Entrada:** POST /api/paginas - imagem de pagina, livro_id
- **Acao:** Inserir primeira pagina
- **Resultado Esperado:**
  - HTTP 201 Created
  - Pagina criada com numero_pagina = 1
  - Lado = FRENTE
  - Numero_folha = 1
  - tenant_id injetado automaticamente
  - sequencia_valida = true

---

#### CN-BE-02 - Inserir paginas sequenciais em simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro simplex com 3 paginas
- **Dados de Entrada:** POST /api/paginas - nova imagem
- **Acao:** Inserir 4a pagina
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 4
  - numero_folha = 4
  - Lado = FRENTE
  - Calculo automatico correto

---

#### CN-BE-03 - Calcular proxima pagina disponivel em simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro simplex com paginas 1, 2, 3
- **Dados de Entrada:** GET /api/livros/{id}/proxima-pagina
- **Acao:** Consultar proxima pagina disponivel
- **Resultado Esperado:**
  - HTTP 200 OK
  - Response: { numero_pagina: 4, numero_folha: 4, lado: "FRENTE" }

---

### Cenarios Negativos

#### CN-BE-13 - Rejeitar marcacao de verso em livro simplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro configurado como SIMPLEX
- **Dados de Entrada:** POST /api/paginas com lado="VERSO"
- **Acao:** Tentar inserir verso
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Livro simplex nao aceita verso"
  - Pagina NAO criada

---

#### CN-BE-14 - Rejeitar numero de pagina duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com pagina 5 ja existente
- **Dados de Entrada:** POST /api/paginas - numero_pagina=5
- **Acao:** Tentar criar pagina duplicada
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Numero de pagina ja existe"
  - Sugestao de numero disponivel

---

## UC02 - Validar Insercao Duplex

### Cenarios Positivos

#### CN-BE-04 - Inserir primeira frente em livro duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro configurado como DUPLEX sem paginas
- **Dados de Entrada:** POST /api/paginas - lado="FRENTE"
- **Acao:** Inserir primeira frente
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 1 (impar)
  - numero_folha = 1
  - lado = FRENTE
  - estado_folha = PARCIAL

---

#### CN-BE-05 - Inserir verso completando folha duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Folha 1 com frente (pagina 1), sem verso
- **Dados de Entrada:** POST /api/paginas - lado="VERSO"
- **Acao:** Inserir verso da folha 1
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 2 (par)
  - numero_folha = 1
  - lado = VERSO
  - estado_folha = COMPLETA

---

#### CN-BE-06 - Marcar verso como em branco

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Folha com frente, verso ausente
- **Dados de Entrada:** POST /api/paginas - lado="VERSO", verso_em_branco=true
- **Acao:** Marcar verso como em branco
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 2
  - verso_em_branco = true
  - estado_folha = VERSO_EM_BRANCO
  - Permite avancar para proxima folha

---

#### CN-BE-07 - Calcular numero de pagina em duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro duplex com folhas 1 e 2 completas
- **Dados de Entrada:** GET /api/livros/{id}/proxima-pagina
- **Acao:** Consultar proxima pagina
- **Resultado Esperado:**
  - HTTP 200 OK
  - Response: { numero_pagina: 5, numero_folha: 3, lado: "FRENTE" }
  - Calculo: folha 3, frente = (3-1)*2+1 = 5

---

### Cenarios Negativos

#### CN-BE-15 - Rejeitar verso sem frente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Folha sem frente
- **Dados de Entrada:** POST /api/paginas - lado="VERSO", numero_folha=5
- **Acao:** Tentar inserir verso sem frente
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Insira a frente primeiro"

---

#### CN-BE-16 - Alertar sobre lacuna ao pular folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Ultima folha completa = 3
- **Dados de Entrada:** POST /api/paginas - numero_folha=5 (pulando folha 4)
- **Acao:** Tentar pular folha
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Lacuna detectada: folha 4 faltante"
  - warning: true

---

#### CN-BE-17 - Rejeitar frente duplicada na mesma folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Folha 2 ja tem frente (pagina 3)
- **Dados de Entrada:** POST /api/paginas - numero_folha=2, lado="FRENTE"
- **Acao:** Tentar inserir segunda frente
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Folha ja possui frente"

---

## UC03 - Detectar Lacunas de Paginacao

### Cenarios Positivos

#### CN-BE-08 - Detectar pagina faltante na sequencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Livro com paginas 1, 2, 3, 5 (falta pagina 4)
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Executar verificacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - status: "INCONSISTENCIAS"
  - lacunas: [{ tipo: "PAGINA_FALTANTE", numero: 4, severidade: "ALTA" }]

---

#### CN-BE-09 - Detectar verso faltante em duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro duplex, folha 5 com frente (pag 9), sem verso (pag 10)
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Executar verificacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - lacunas: [{ tipo: "VERSO_FALTANTE", numero_pagina: 10, numero_folha: 5, severidade: "MEDIA" }]

---

#### CN-BE-10 - Detectar duplicidade de numero de pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Banco corrompido com duas paginas numero 7
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Executar verificacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - lacunas: [{ tipo: "DUPLICIDADE", numero_pagina: 7, severidade: "CRITICA" }]

---

#### CN-BE-11 - Gerar relatorio de integridade completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com multiplas inconsistencias
- **Dados de Entrada:** GET /api/livros/{id}/relatorio-integridade
- **Acao:** Gerar relatorio detalhado
- **Resultado Esperado:**
  - HTTP 200 OK
  - PDF/JSON com relatorio estruturado
  - Secoes: Lacunas, Recomendacoes, Acoes
  - totalPaginas, paginasValidas, inconsistencias

---

### Cenarios Negativos

#### CN-BE-18 - Livro sem paginas retorna relatorio vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro sem paginas cadastradas
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Verificar livro vazio
- **Resultado Esperado:**
  - HTTP 200 OK
  - status: "SEM_PAGINAS"
  - lacunas: []

---

## UC04 - Corrigir Sequencia de Paginas

### Cenarios Positivos

#### CN-BE-12 - Inserir pagina faltante

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Lacuna na pagina 15 detectada
- **Dados de Entrada:** POST /api/paginas - numero_pagina=15, imagem
- **Acao:** Inserir pagina faltante
- **Resultado Esperado:**
  - HTTP 201 Created
  - Pagina 15 criada
  - Lacuna resolvida
  - Auditoria registrada

---

### Cenarios Negativos

#### CN-BE-19 - Rejeitar correcao sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Correcao de paginacao requer justificativa
- **Dados de Entrada:** PATCH /api/paginas/{id}/renumerar sem campo justificativa
- **Acao:** Tentar renumerar sem justificativa
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Justificativa obrigatoria para correcao"

---

## Cenarios de Borda

#### CN-BE-23 - Livro com 1000+ paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 999 paginas
- **Dados de Entrada:** POST /api/paginas - inserir pagina 1000
- **Acao:** Inserir pagina em livro grande
- **Resultado Esperado:**
  - HTTP 201 Created
  - Calculo correto mesmo em volumes grandes
  - Performance < 500ms

---

#### CN-BE-24 - Numero de pagina no limite (9999)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro com pagina 9998
- **Dados de Entrada:** POST /api/paginas - proxima pagina
- **Acao:** Inserir pagina 9999
- **Resultado Esperado:**
  - HTTP 201 Created
  - numero_pagina = 9999
  - Sistema aceita valor no limite

---

#### CN-BE-25 - Folha com frente mas verso em branco

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Folha duplex com frente, verso marcado EM_BRANCO
- **Dados de Entrada:** GET /api/paginas?livro_id={id}&numero_folha=5
- **Acao:** Consultar folha com verso em branco
- **Resultado Esperado:**
  - HTTP 200 OK
  - Response inclui verso com verso_em_branco=true
  - Estado da folha = VERSO_EM_BRANCO

---

#### CN-BE-26 - Primeira pagina com numero diferente de 1

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01, UC04 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Livro sem paginas
- **Dados de Entrada:** POST /api/paginas - numero_pagina=10 (explicitamente)
- **Acao:** Iniciar numeracao em 10
- **Resultado Esperado:**
  - HTTP 201 Created (se permitido)
  - OU HTTP 400 "Primeira pagina deve ser 1"

---

#### CN-BE-27 - Verificacao em livro com 500+ folhas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro duplex com 500 folhas (1000 paginas)
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Verificar integridade em livro grande
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tempo de resposta < 5s
  - Relatorio completo gerado

---

## Cenarios de Seguranca

#### CN-BE-28 - Isolamento multi-tenant em paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | Todos |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, pagina do Tenant B
- **Dados de Entrada:** GET /api/paginas/{id-pagina-tenant-b}
- **Acao:** Tentar acessar pagina de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado exposto
  - Log de seguranca registrado

---

#### CN-BE-29 - Validacao de tenant_id em livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** POST /api/paginas - livro_id do Tenant A
- **Acao:** Inserir pagina
- **Resultado Esperado:**
  - Pagina criada com tenant_id do Tenant A
  - Validacao automatica de tenant antes de insert

---

#### CN-BE-30 - SQL Injection em numero de pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/paginas?numero_pagina=1' OR '1'='1
- **Acao:** Tentar injection
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou retorno vazio
  - Query parametrizada protege
  - Nenhum dado vazado

---

#### CN-BE-31 - Manipulacao de numero_folha para acessar outros tenants

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** POST /api/paginas - livro_id=livro-tenant-b (tentando forcar)
- **Acao:** Tentar criar pagina em livro de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found (livro nao encontrado para esse tenant)
  - Pagina NAO criada
  - Log de seguranca

---

#### CN-BE-32 - Validacao de propriedade antes de correcao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** PATCH /api/paginas/{id-tenant-b}/renumerar
- **Acao:** Tentar corrigir pagina de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Pagina NAO modificada
  - Log de seguranca

---

## Cenarios de Performance

#### CN-BE-33 - Calculo de proxima pagina em livro grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 5000 paginas
- **Dados de Entrada:** GET /api/livros/{id}/proxima-pagina
- **Acao:** Calcular proxima pagina
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tempo de resposta < 200ms
  - Query otimizada (MAX ou LIMIT)

---

#### CN-BE-34 - Verificacao de integridade com indice

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro com 2000 paginas
- **Dados de Entrada:** GET /api/livros/{id}/verificar-integridade
- **Acao:** Verificar integridade
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tempo < 3s
  - Query usa indice em (livro_id, numero_pagina)

---

#### CN-BE-35 - Insercao concorrente de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Multiplos usuarios inserindo paginas simultaneamente
- **Dados de Entrada:** 10 POST /api/paginas simultaneos
- **Acao:** Insercoes concorrentes
- **Resultado Esperado:**
  - Transacoes isoladas corretamente
  - Nenhuma duplicidade criada
  - Lock otimista ou pessimista funciona

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade |
|---------|-----|-----------|------------|
| CN-BE-01 | UC01 | Positivo | Critica |
| CN-BE-02 | UC01 | Positivo | Critica |
| CN-BE-03 | UC01 | Positivo | Alta |
| CN-BE-04 | UC02 | Positivo | Critica |
| CN-BE-05 | UC02 | Positivo | Critica |
| CN-BE-06 | UC02 | Positivo | Alta |
| CN-BE-07 | UC02 | Positivo | Critica |
| CN-BE-08 | UC03 | Positivo | Critica |
| CN-BE-09 | UC03 | Positivo | Alta |
| CN-BE-10 | UC03 | Positivo | Critica |
| CN-BE-11 | UC03 | Positivo | Alta |
| CN-BE-12 | UC04 | Positivo | Critica |
| CN-BE-13 | UC01 | Negativo | Critica |
| CN-BE-14 | UC01 | Negativo | Critica |
| CN-BE-15 | UC02 | Negativo | Critica |
| CN-BE-16 | UC02 | Negativo | Alta |
| CN-BE-17 | UC02 | Negativo | Alta |
| CN-BE-18 | UC03 | Negativo | Baixa |
| CN-BE-19 | UC04 | Negativo | Alta |
| CN-BE-23 | UC01, UC02 | Borda | Media |
| CN-BE-24 | UC01 | Borda | Baixa |
| CN-BE-25 | UC02 | Borda | Media |
| CN-BE-26 | UC01, UC04 | Borda | Baixa |
| CN-BE-27 | UC03 | Borda | Media |
| CN-BE-28 | Todos | Seguranca | Critica |
| CN-BE-29 | UC01, UC02 | Seguranca | Critica |
| CN-BE-30 | UC01 | Seguranca | Critica |
| CN-BE-31 | UC02 | Seguranca | Critica |
| CN-BE-32 | UC04 | Seguranca | Critica |
| CN-BE-33 | UC01, UC02 | Performance | Media |
| CN-BE-34 | UC03 | Performance | Alta |
| CN-BE-35 | UC01, UC02 | Performance | Alta |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
