# Cenarios de Teste Backend - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**UC Relacionado:** UC-RF060
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 12 | CN-BE-11 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Seguranca | 8 | CN-BE-28 a CN-BE-35 |
| Performance | 3 | CN-BE-36 a CN-BE-38 |
| **TOTAL** | **38** | - |

---

## UC01 - Listar Tipos de Livro

### Cenarios Positivos

#### CN-BE-01 - Listar tipos de livro de uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado com permissao de configuracao
- **Dados de Entrada:** competencia="NOTAS", tenant_id do token
- **Acao:** GET /api/tipos-livro?competencia=NOTAS
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contendo apenas tipos da competencia NOTAS do tenant
  - Cada tipo contem: codigo, nome, descricao, prefixo, status
  - Tipos ordenados por codigo

---

#### CN-BE-02 - Listar tipos com filtro por status ativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado, tipos ativos e inativos cadastrados
- **Dados de Entrada:** competencia="NOTAS", status="ATIVO"
- **Acao:** GET /api/tipos-livro?competencia=NOTAS&status=ATIVO
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contendo apenas tipos ativos
  - Tipos inativos nao aparecem

---

#### CN-BE-03 - Listar todos os tipos (sem filtro de competencia)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Sem parametros de filtro
- **Acao:** GET /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contendo todos os tipos do tenant
  - Agrupados por competencia (opcional)
  - Paginacao funcionando

---

## UC02 - Criar Tipo de Livro

### Cenarios Positivos

#### CN-BE-04 - Criar tipo de livro com dados validos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com permissao de configuracao
- **Dados de Entrada:**
  ```json
  {
    "codigo": "NOTAS",
    "nome": "Livro de Notas",
    "descricao": "Escrituras publicas",
    "competencia": "NOTAS",
    "prefixo": "NOT-",
    "sufixo": "-2025",
    "paginacao": "FRENTE_VERSO",
    "folhas_por_livro": 200,
    "permite_sublivros": false,
    "cor_identificacao": "#1976d2"
  }
  ```
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tipo criado com tenant_id do token
  - Codigo unico verificado
  - Status padrao = ATIVO
  - Campos obrigatorios preenchidos

---

#### CN-BE-05 - Criar tipo com dados minimos (campos opcionais vazios)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario com permissao
- **Dados de Entrada:**
  ```json
  {
    "codigo": "A",
    "nome": "Livro A",
    "competencia": "CIVIL",
    "paginacao": "SIMPLES"
  }
  ```
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campos opcionais com valores padrao (null)
  - permite_sublivros = false (padrao)
  - Status = ATIVO

---

#### CN-BE-06 - Criar tipo com todos os campos preenchidos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario com permissao
- **Dados de Entrada:** Todos os campos (obrigatorios + opcionais)
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Todos os campos salvos corretamente
  - Validacoes aplicadas

---

## UC03 - Editar Tipo de Livro

### Cenarios Positivos

#### CN-BE-07 - Editar campos editaveis de tipo sem livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipo existe, sem livros criados
- **Dados de Entrada:**
  ```json
  {
    "nome": "Livro de Notas Atualizado",
    "descricao": "Nova descricao",
    "cor_identificacao": "#dc004e"
  }
  ```
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campos atualizados
  - codigo permanece inalterado (imutavel)
  - tenant_id permanece inalterado

---

#### CN-BE-08 - Editar tipo com livros (campos restritos)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo possui livros criados
- **Dados de Entrada:**
  ```json
  {
    "nome": "Nome Atualizado",
    "descricao": "Nova descricao"
  }
  ```
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas campos nao-criticos atualizados
  - Campos criticos (paginacao, prefixo) bloqueados

---

## UC04 - Ativar/Desativar Tipo

### Cenarios Positivos

#### CN-BE-09 - Desativar tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo ativo existe
- **Dados de Entrada:** id do tipo
- **Acao:** PATCH /api/tipos-livro/{id}/desativar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para INATIVO
  - Tipo nao aparece em listagens de tipos para novos livros
  - Livros existentes continuam funcionando

---

#### CN-BE-10 - Ativar tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipo inativo existe
- **Dados de Entrada:** id do tipo
- **Acao:** PATCH /api/tipos-livro/{id}/ativar
- **Resultado Esperado:**
  - HTTP 200 OK
  - Status alterado para ATIVO
  - Tipo volta a aparecer em listagens

---

### Cenarios Negativos

#### CN-BE-11 - Criar tipo com codigo duplicado na mesma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipo com codigo "NOTAS" ja existe na competencia "NOTAS"
- **Dados de Entrada:** codigo="NOTAS", competencia="NOTAS"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Codigo ja utilizado nesta competencia"
  - Tipo nao criado

---

#### CN-BE-12 - Criar tipo sem campos obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Body sem campo "codigo"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo obrigatorio: codigo"
  - Lista de campos obrigatorios faltantes

---

#### CN-BE-13 - Criar tipo com codigo muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** codigo com 11 caracteres (limite=10)
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Codigo deve ter no maximo 10 caracteres"

---

#### CN-BE-14 - Criar tipo com nome muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** nome com 101 caracteres (limite=100)
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Nome deve ter no maximo 100 caracteres"

---

#### CN-BE-15 - Editar campo codigo (imutavel)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipo existe
- **Dados de Entrada:** codigo="NOVO_CODIGO"
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou codigo ignorado
  - Mensagem "Campo codigo e imutavel"
  - codigo permanece inalterado

---

#### CN-BE-16 - Editar campo paginacao com livros existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipo possui livros criados
- **Dados de Entrada:** paginacao="SIMPLES" (era FRENTE_VERSO)
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Nao e possivel alterar paginacao com livros existentes"
  - Campo nao atualizado

---

#### CN-BE-17 - Editar prefixo com livros existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo possui livros criados
- **Dados de Entrada:** prefixo="NOVO-"
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Nao e possivel alterar prefixo com livros existentes"

---

#### CN-BE-18 - Editar tipo de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, tipo pertence ao Tenant B
- **Dados de Entrada:** ID do tipo do Tenant B
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Tipo nao atualizado
  - Log de seguranca registrado

---

#### CN-BE-19 - Acessar tipo sem autenticacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Dados de Entrada:** Sem header Authorization
- **Acao:** GET /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 401 Unauthorized
  - Mensagem "Token ausente"

---

#### CN-BE-20 - Criar tipo sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado sem role "Admin" ou "Configurador"
- **Dados de Entrada:** Dados validos de tipo
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Permissao negada"

---

#### CN-BE-21 - Criar tipo com competencia invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** competencia="INVALIDA"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Competencia invalida. Valores aceitos: CIVIL, NOTAS, IMOVEIS, ..."

---

#### CN-BE-22 - Criar tipo com paginacao invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** paginacao="INVALIDA"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Paginacao invalida. Valores aceitos: SIMPLES, FRENTE_VERSO"

---

## Cenarios de Borda

#### CN-BE-23 - Codigo com caracteres especiais

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** codigo="A-1_B"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created (se aceita hifens e underscores)
  - OU HTTP 400 se apenas alfanumericos aceitos

---

#### CN-BE-24 - Nome com tamanho maximo (100 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** nome com exatamente 100 caracteres
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Nome salvo corretamente

---

#### CN-BE-25 - Descricao com tamanho maximo (500 caracteres)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** descricao com 500 caracteres
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Descricao salva corretamente

---

#### CN-BE-26 - Listagem com paginacao no limite (100 registros)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 100+ tipos cadastrados
- **Dados de Entrada:** page=1, pageSize=100
- **Acao:** GET /api/tipos-livro?page=1&pageSize=100
- **Resultado Esperado:**
  - HTTP 200 OK
  - Exatamente 100 tipos retornados
  - totalCount correto
  - Links de paginacao corretos

---

#### CN-BE-27 - Cor identificacao com formato invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** cor_identificacao="vermelho" (nao e hex)
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Cor deve estar no formato hexadecimal (#RRGGBB)"

---

## Cenarios de Seguranca

#### CN-BE-28 - Isolamento multi-tenant na listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, tipos existem no Tenant A e B
- **Dados de Entrada:** Token do Tenant A
- **Acao:** GET /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas tipos do Tenant A retornados
  - Nenhum tipo do Tenant B na resposta

---

#### CN-BE-29 - Tentar acessar tipo de outro tenant por ID

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, tipo pertence ao Tenant B
- **Dados de Entrada:** ID do tipo do Tenant B
- **Acao:** GET /api/tipos-livro/{id-tenant-b}
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO registrado

---

#### CN-BE-30 - Tentar forcar tenant_id no body

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Body com tenant_id do Tenant B
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tipo criado com tenant_id do TOKEN (ignorando body)
  - OU HTTP 400 rejeitando campo tenant_id

---

#### CN-BE-31 - SQL Injection no parametro codigo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** GET /api/tipos-livro?codigo=A' OR '1'='1
- **Acao:** Tentar SQL injection
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou 200 com resultado vazio
  - Query parametrizada previne injection
  - Nenhum dado de outro tenant exposto

---

#### CN-BE-32 - XSS no campo nome

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** nome="<script>alert('XSS')</script>"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created ou 400
  - Script sanitizado/escapado antes de salvar
  - Ao recuperar, nao executa script

---

#### CN-BE-33 - XSS no campo descricao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** descricao="<img src=x onerror=alert(1)>"
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTML sanitizado antes de salvar
  - Nenhum script executado

---

#### CN-BE-34 - Validar auditoria de criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario logado
- **Dados de Entrada:** Dados validos de tipo
- **Acao:** POST /api/tipos-livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campos de auditoria preenchidos:
    - created_by = user_id do token
    - created_at = timestamp
    - tenant_id = tenant do token

---

#### CN-BE-35 - Validar auditoria de edicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipo existe
- **Dados de Entrada:** Dados de atualizacao
- **Acao:** PUT /api/tipos-livro/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campos de auditoria atualizados:
    - updated_by = user_id do token
    - updated_at = novo timestamp
    - created_by e created_at inalterados

---

## Cenarios de Performance

#### CN-BE-36 - Tempo de resposta da listagem

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 1000+ tipos cadastrados no sistema
- **Dados de Entrada:** Listagem com paginacao
- **Acao:** GET /api/tipos-livro?page=1&pageSize=20
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tempo de resposta < 300ms
  - Query usa indices de tenant_id e competencia

---

#### CN-BE-37 - Throughput de criacao em lote

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Endpoint de criacao em lote disponivel
- **Dados de Entrada:** 50 tipos validos
- **Acao:** POST /api/tipos-livro/batch
- **Resultado Esperado:**
  - HTTP 201 Created
  - Todos os tipos criados
  - Tempo total < 2s
  - Transacao atomica (tudo ou nada)

---

#### CN-BE-38 - Concorrencia de edicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipo existe
- **Dados de Entrada:** 2 requisicoes simultaneas editando mesmo tipo
- **Acao:** PUT /api/tipos-livro/{id} (x2)
- **Resultado Esperado:**
  - Uma requisicao sucede (200)
  - Outra falha com 409 Conflict (versioning)
  - OU ultima escrita vence (dependendo da estrategia)

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
