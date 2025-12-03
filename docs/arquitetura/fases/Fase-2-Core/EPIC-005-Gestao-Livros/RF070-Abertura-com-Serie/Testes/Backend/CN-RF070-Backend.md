# Cenarios de Teste Backend - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**UC Relacionado:** UC-RF070
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 12 | CN-BE-11 a CN-BE-22 |
| Borda (Limites) | 5 | CN-BE-23 a CN-BE-27 |
| Integracao RF005 | 8 | CN-BE-28 a CN-BE-35 |
| Performance | 3 | CN-BE-36 a CN-BE-38 |
| **TOTAL** | **38** | - |

---

## UC01 - Vincular Livro a Serie

### Cenarios Positivos

#### CN-BE-01 - Criar livro vinculado a serie padrao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie padrao ativa na competencia NOTAS
- **Dados de Entrada:** numero=1, tipo="LIVRO_A", competencia="CIVIL", serie_id do RF005
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com serie_id preenchido
  - Campo serie_id = UUID da serie
  - tenant_id automaticamente injetado
  - Namespace: /tenant/competencia/serie/tipo/numero/

---

#### CN-BE-02 - Listar series disponiveis para competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** 3 series ativas na competencia CIVIL
- **Dados de Entrada:** GET /api/series?competencia=CIVIL
- **Acao:** Buscar series da competencia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array com 3 series
  - Cada serie com: id, codigo, nome, is_padrao
  - Apenas series ativas retornadas
  - Serie padrao marcada com is_padrao=true

---

#### CN-BE-03 - Sugerir proximo numero na serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie SEDE ja possui livros 1, 2, 3
- **Dados de Entrada:** GET /api/series/{serie_id}/proximo-numero?tipo=LIVRO_A
- **Acao:** Buscar proximo numero disponivel
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: { proximo_numero: 4 }
  - Considera apenas livros do mesmo tipo
  - Respeita isolamento de tenant

---

#### CN-BE-04 - Criar livro com serie especifica (nao padrao)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie DISTRITO-01 ativa
- **Dados de Entrada:** numero=1, tipo="LIVRO_A", serie_id="uuid-distrito-01"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com serie_id = uuid-distrito-01
  - Namespace: /tenant/CIVIL/DISTRITO-01/LIVRO_A/001/

---

#### CN-BE-05 - Validar unicidade de numero dentro da serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie SEDE sem livro numero 5
- **Dados de Entrada:** numero=5, tipo="LIVRO_A", serie_id="uuid-sede"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Validacao de unicidade passa
  - Constraint DB: UNIQUE(tenant_id, competencia_id, serie_id, tipo_livro_id, numero)

---

#### CN-BE-06 - Permitir mesmo numero em series diferentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie SEDE ja possui Livro A numero 1
- **Dados de Entrada:** numero=1, tipo="LIVRO_A", serie_id="uuid-distrito-01"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Livro criado com sucesso (serie diferente)
  - Namespace distinto: /tenant/CIVIL/DISTRITO-01/LIVRO_A/001/

---

#### CN-BE-07 - Buscar livro por ID retorna serie vinculada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro vinculado a serie SEDE
- **Dados de Entrada:** GET /api/livros/{id}
- **Acao:** Buscar detalhe do livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body inclui:
    - serie_id (UUID)
    - serie { id, codigo, nome }
  - Relacao com RF005 populada

---

#### CN-BE-08 - Pre-selecionar serie padrao na criacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie SEDE marcada como padrao
- **Dados de Entrada:** GET /api/series?competencia=CIVIL&default=true
- **Acao:** Buscar serie padrao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: { id, codigo, nome, is_padrao: true }
  - Apenas 1 serie com is_padrao=true

---

#### CN-BE-09 - Listar livros filtrando por serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** 5 livros na serie SEDE, 3 na DISTRITO-01
- **Dados de Entrada:** GET /api/livros?serie_id={uuid-sede}
- **Acao:** Listar livros de uma serie
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array com 5 livros
  - Todos pertencem a serie SEDE
  - Nenhum livro de outra serie

---

#### CN-BE-10 - Namespace de armazenamento com serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro criado na serie DISTRITO-01
- **Dados de Entrada:** Livro com serie_id
- **Acao:** Verificar metadata/configuracao
- **Resultado Esperado:**
  - Campo storage_path = "/uuid-tenant/CIVIL/DISTRITO-01/LIVRO_A/001/"
  - Estrutura de pastas respeita hierarquia:
    - /tenant_id/competencia/serie_codigo/tipo_livro/numero/

---

### Cenarios Negativos

#### CN-BE-11 - Criar livro sem serie_id (obrigatorio)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie existe mas nao foi informada
- **Dados de Entrada:** numero=1, tipo="LIVRO_A", serie_id=NULL
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo serie_id obrigatorio"
  - RN-070.1: Vinculacao obrigatoria

---

#### CN-BE-12 - Criar livro com serie inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** UUID de serie nao existe
- **Dados de Entrada:** serie_id="uuid-fake-123"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Serie nao encontrada"
  - Constraint FK violada

---

#### CN-BE-13 - Criar livro com serie inativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie com status=INATIVA
- **Dados de Entrada:** serie_id de serie inativa
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Serie inativa"
  - Validacao de business rule

---

#### CN-BE-14 - Criar livro com numero duplicado na mesma serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie SEDE ja possui Livro A numero 1
- **Dados de Entrada:** numero=1, tipo="LIVRO_A", serie_id="uuid-sede"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Numero ja utilizado nesta serie"
  - RN-070.2: Numero unico por serie

---

#### CN-BE-15 - Buscar series de competencia sem series ativas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Competencia NOTAS sem series ativas
- **Dados de Entrada:** GET /api/series?competencia=NOTAS
- **Acao:** Listar series
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: { items: [], totalCount: 0 }
  - Mensagem indicativa: "Crie uma serie antes de abrir livros"

---

#### CN-BE-16 - Criar livro com serie de outra competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie SEDE pertence a competencia CIVIL
- **Dados de Entrada:** competencia="NOTAS", serie_id="uuid-sede-civil"
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Serie nao pertence a competencia selecionada"
  - Validacao de consistencia

---

#### CN-BE-17 - Criar livro com serie de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, serie do Tenant B
- **Dados de Entrada:** serie_id de serie do Tenant B
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 404 Not Found (nao revelar existencia)
  - Nenhum dado do Tenant B retornado
  - Log de seguranca CRITICO registrado

---

#### CN-BE-18 - Sugerir proximo numero com tipo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie ativa
- **Dados de Entrada:** GET /api/series/{id}/proximo-numero?tipo=TIPO_INVALIDO
- **Acao:** Buscar proximo numero
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tipo de livro invalido"

---

#### CN-BE-19 - Listar livros com serie_id inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** UUID de serie nao existe
- **Dados de Entrada:** GET /api/livros?serie_id=uuid-fake
- **Acao:** Filtrar por serie inexistente
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: { items: [], totalCount: 0 }
  - Nenhum livro retornado

---

#### CN-BE-20 - Atualizar livro alterando serie (bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro vinculado a serie SEDE
- **Dados de Entrada:** PUT /api/livros/{id} com serie_id diferente
- **Acao:** Tentar alterar serie
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Serie nao pode ser alterada apos criacao"
  - Campo serie_id imutavel (usar UC04 para transferencia)

---

#### CN-BE-21 - Criar serie sem codigo unico

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | RF005 (integrado) |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie SEDE ja existe na competencia CIVIL
- **Dados de Entrada:** POST /api/series com codigo="SEDE"
- **Acao:** Criar serie duplicada
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Codigo de serie ja existe nesta competencia"
  - Constraint UNIQUE(tenant_id, competencia_id, codigo)

---

#### CN-BE-22 - Tentar definir multiplas series como padrao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | RF005 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie SEDE ja e padrao
- **Dados de Entrada:** PUT /api/series/{id} com is_padrao=true
- **Acao:** Marcar segunda serie como padrao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Serie anterior desmarcada como padrao
  - Apenas 1 serie padrao por competencia

---

## Cenarios de Borda

#### CN-BE-23 - Criar livro com numero maximo suportado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Serie ativa
- **Dados de Entrada:** numero=9999
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 201 Created
  - Numero aceito dentro do limite

---

#### CN-BE-24 - Criar livro com numero zero ou negativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie ativa
- **Dados de Entrada:** numero=0 ou numero=-1
- **Acao:** POST /api/livros
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Numero deve ser maior que zero"

---

#### CN-BE-25 - Listar livros com paginacao e filtro de serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 50 livros na serie SEDE
- **Dados de Entrada:** GET /api/livros?serie_id={id}&page=2&pageSize=20
- **Acao:** Paginar resultados
- **Resultado Esperado:**
  - HTTP 200 OK
  - items: 20 livros (21-40)
  - totalCount: 50
  - page: 2

---

#### CN-BE-26 - Serie com nome muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Borda |
| **UC Relacionado** | RF005 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Criacao de serie
- **Dados de Entrada:** nome com 255 caracteres
- **Acao:** POST /api/series
- **Resultado Esperado:**
  - HTTP 201 Created ou 400 se exceder limite
  - Campo nome limitado a 255 chars

---

#### CN-BE-27 - Competencia sem serie padrao definida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia com 3 series, nenhuma padrao
- **Dados de Entrada:** GET /api/series?competencia=CIVIL&default=true
- **Acao:** Buscar serie padrao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: null ou { }
  - Frontend deve exigir selecao manual

---

## Integracao com RF005 (Series)

#### CN-BE-28 - Criar serie via RF005 e usar em RF070

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Nenhuma
- **Fluxo:**
  1. POST /api/series (RF005) - criar serie DISTRITO-02
  2. POST /api/livros (RF070) - criar livro na serie
- **Resultado Esperado:**
  - Serie criada com sucesso
  - Livro vinculado a serie
  - Relacionamento FK funcional

---

#### CN-BE-29 - Desativar serie bloqueia criacao de novos livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Integracao |
| **UC Relacionado** | RF005 |
| **Prioridade** | Alta |

- **Pre-condicao:** Serie SEDE ativa
- **Fluxo:**
  1. PUT /api/series/{id} - marcar como INATIVA
  2. POST /api/livros com serie_id da serie inativa
- **Resultado Esperado:**
  - Serie desativada
  - Criacao de livro bloqueada (CN-BE-13)

---

#### CN-BE-30 - Excluir serie com livros vinculados (bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Integracao |
| **UC Relacionado** | RF005 |
| **Prioridade** | Critica |

- **Pre-condicao:** Serie SEDE com 5 livros vinculados
- **Dados de Entrada:** DELETE /api/series/{id}
- **Acao:** Tentar excluir serie
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Serie possui livros vinculados"
  - Constraint FK protege integridade

---

#### CN-BE-31 - Alterar codigo de serie nao afeta livros existentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Integracao |
| **UC Relacionado** | RF005 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie SEDE com livros vinculados
- **Dados de Entrada:** PUT /api/series/{id} - alterar codigo para "SEDE-NOVA"
- **Acao:** Atualizar codigo da serie
- **Resultado Esperado:**
  - HTTP 200 OK ou 400 se bloqueado
  - Se permitido: livros mantém vinculo via serie_id (UUID)
  - Storage_path pode precisar ser atualizado

---

#### CN-BE-32 - Transferir livro entre series (UC04)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Livro na serie SEDE, serie DISTRITO-01 disponivel
- **Dados de Entrada:** POST /api/livros/{id}/transferir com { nova_serie_id, justificativa }
- **Acao:** Transferir livro
- **Resultado Esperado:**
  - HTTP 200 OK
  - Livro com serie_id atualizado
  - Historico de transferencia registrado
  - Storage_path recalculado

---

#### CN-BE-33 - Listar historico de transferencias de serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro transferido 2 vezes
- **Dados de Entrada:** GET /api/livros/{id}/historico-series
- **Acao:** Buscar historico
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array com 2 registros de transferencia
  - Campos: serie_anterior, serie_nova, data, usuario, justificativa

---

#### CN-BE-34 - Criar livro quando competencia so tem 1 serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia NOTAS com apenas 1 serie ativa
- **Dados de Entrada:** POST /api/livros sem serie_id explicitamente
- **Acao:** Criar livro
- **Resultado Esperado:**
  - HTTP 201 Created
  - Serie unica automaticamente vinculada
  - OU HTTP 400 exigindo serie_id explicitamente

---

#### CN-BE-35 - Validar namespace com serie especial (caracteres especiais)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Serie com codigo "DISTRITO-01" (hifen)
- **Dados de Entrada:** Criar livro na serie
- **Acao:** Verificar namespace
- **Resultado Esperado:**
  - storage_path = "/tenant/CIVIL/DISTRITO-01/LIVRO_A/001/"
  - Caracteres especiais preservados ou sanitizados

---

## Cenarios de Performance

#### CN-BE-36 - Listar series com muitas opcoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia com 50 series ativas
- **Dados de Entrada:** GET /api/series?competencia=CIVIL
- **Acao:** Listar todas as series
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tempo de resposta < 500ms
  - Query otimizada com indice

---

#### CN-BE-37 - Validar unicidade com milhares de livros na serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie SEDE com 5000 livros
- **Dados de Entrada:** POST /api/livros com numero=5001
- **Acao:** Validar unicidade
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tempo de validacao < 200ms
  - Constraint DB verificada eficientemente

---

#### CN-BE-38 - Sugerir proximo numero com serie grande

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Serie SEDE com 1000 livros
- **Dados de Entrada:** GET /api/series/{id}/proximo-numero
- **Acao:** Calcular proximo numero
- **Resultado Esperado:**
  - HTTP 200 OK
  - Body: { proximo_numero: 1001 }
  - Tempo de resposta < 300ms
  - Query: SELECT MAX(numero) + 1 FROM livros WHERE serie_id = X

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | RN |
|---------|-----|-----------|------------|----|
| CN-BE-01 | UC01 | Positivo | Critica | RN-070.1 |
| CN-BE-02 | UC01 | Positivo | Critica | RN-070.1 |
| CN-BE-03 | UC01 | Positivo | Alta | - |
| CN-BE-04 | UC01 | Positivo | Alta | RN-070.1 |
| CN-BE-05 | UC02 | Positivo | Critica | RN-070.2 |
| CN-BE-06 | UC02 | Positivo | Critica | RN-070.2 |
| CN-BE-07 | UC01 | Positivo | Media | - |
| CN-BE-08 | UC01 | Positivo | Media | - |
| CN-BE-09 | UC03 | Positivo | Alta | RN-070.3 |
| CN-BE-10 | UC01 | Positivo | Alta | - |
| CN-BE-11 | UC01 | Negativo | Critica | RN-070.1 |
| CN-BE-14 | UC02 | Negativo | Critica | RN-070.2 |
| CN-BE-17 | UC01 | Negativo | Critica | RN-001.2 |
| CN-BE-28 a CN-BE-35 | UC01-UC04 | Integracao | Variada | RF005 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
