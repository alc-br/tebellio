# Cenarios de Teste Backend - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF021 - Indexacao com Metadados
**UC Relacionado:** UC-RF021
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 10 | CN-BE-01 a CN-BE-10 |
| Negativos (Validacoes) | 8 | CN-BE-11 a CN-BE-18 |
| Borda (Limites) | 4 | CN-BE-19 a CN-BE-22 |
| Seguranca | 5 | CN-BE-23 a CN-BE-27 |
| Performance | 3 | CN-BE-28 a CN-BE-30 |
| **TOTAL** | **30** | - |

---

## UC01 - Indexar Documento com Metadados

### Cenarios Positivos

#### CN-BE-01 - Indexar documento com metadados completos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado, documento digitalmente assinado uploadado
- **Dados de Entrada:** documento_id, metadados={tipo_ato, data_lavratura, partes, valor}
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Documento indexado com todos os metadados
  - Metadados armazenados em tabela separada
  - tenant_id automaticamente injetado
  - Log de auditoria registrado

---

#### CN-BE-02 - Indexar documento NOTAS com campos especificos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento do tipo NOTAS
- **Dados de Entrada:** tipo_ato="ESCRITURA", partes=[outorgante, outorgado], valor_transacao
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campos especificos de NOTAS armazenados
  - Validacao de campos obrigatorios conforme competencia

---

#### CN-BE-03 - Indexar documento PROTESTO com campos especificos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento do tipo PROTESTO
- **Dados de Entrada:** tipo_ato="PROTESTO_TITULOS", devedor, credor, valor_divida
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campos especificos de PROTESTO armazenados
  - Validacao de valor_divida (numerico positivo)

---

#### CN-BE-04 - Atualizar metadados de documento ja indexado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento ja indexado
- **Dados de Entrada:** metadados atualizados (campo observacoes)
- **Acao:** PATCH /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Metadados atualizados
  - Versao anterior mantida (historico)
  - Log de alteracao registrado

---

#### CN-BE-05 - Buscar documentos por metadados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documentos indexados no tenant
- **Dados de Entrada:** filtros={tipo_ato: "ESCRITURA", data_inicio, data_fim}
- **Acao:** GET /api/documentos/buscar?tipo_ato=ESCRITURA&data_inicio=2024-01-01
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista de documentos filtrados
  - Apenas documentos do tenant atual
  - Paginacao funcionando

---

#### CN-BE-06 - Buscar por nome de parte (outorgante/outorgado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documentos indexados
- **Dados de Entrada:** parte_nome="Jose Silva"
- **Acao:** GET /api/documentos/buscar?parte=Jose Silva
- **Resultado Esperado:**
  - HTTP 200 OK
  - Documentos onde "Jose Silva" aparece como parte
  - Busca case-insensitive
  - Busca por similaridade (like %jose silva%)

---

#### CN-BE-07 - Listar metadados de um documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento indexado
- **Dados de Entrada:** documento_id
- **Acao:** GET /api/documentos/{id}/metadados
- **Resultado Esperado:**
  - HTTP 200 OK
  - JSON com todos os metadados
  - Historico de versoes (se houver alteracoes)
  - Data de indexacao

---

#### CN-BE-08 - Validar campos obrigatorios por competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Schema de campos por competencia configurado
- **Dados de Entrada:** Documento NOTAS com todos os campos obrigatorios
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Validacao de schema passou
  - Campos obrigatorios preenchidos

---

#### CN-BE-09 - Indexar com dados estruturados (JSON)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** metadados_adicionais={chave: valor} (JSON)
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - JSON armazenado em campo JSONB
  - Query por campos JSON funciona

---

#### CN-BE-10 - Busca combinada (multiplos filtros)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documentos indexados
- **Dados de Entrada:** tipo_ato, data_inicio, data_fim, parte_nome
- **Acao:** GET /api/documentos/buscar?tipo_ato=ESCRITURA&parte=Silva&data_inicio=2024-01-01
- **Resultado Esperado:**
  - HTTP 200 OK
  - Documentos que atendem TODOS os filtros
  - Query otimizada com indices

---

### Cenarios Negativos

#### CN-BE-11 - Indexar sem metadados obrigatorios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Documento NOTAS sem campo tipo_ato
- **Dados de Entrada:** metadados incompletos
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo obrigatorio: tipo_ato"
  - Lista de campos faltantes

---

#### CN-BE-12 - Indexar documento inexistente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** documento_id nao existe
- **Dados de Entrada:** documento_id invalido
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Documento nao encontrado"

---

#### CN-BE-13 - Indexar documento de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, documento do Tenant B
- **Dados de Entrada:** documento_id do Tenant B
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Log de seguranca CRITICO registrado
  - Nenhum dado do Tenant B exposto

---

#### CN-BE-14 - Formato de data invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Campo data_lavratura com formato invalido
- **Dados de Entrada:** data_lavratura="31/02/2024" (data inexistente)
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Data invalida"

---

#### CN-BE-15 - Tipo de ato invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX05 |
| **Prioridade** | Media |

- **Pre-condicao:** tipo_ato nao existe no enum
- **Dados de Entrada:** tipo_ato="INVALIDO"
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tipo de ato invalido"
  - Lista de tipos validos

---

#### CN-BE-16 - Valor numerico negativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX06 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo valor_transacao com valor negativo
- **Dados de Entrada:** valor_transacao=-1000
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Valor deve ser positivo"

---

#### CN-BE-17 - Busca sem resultados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Filtros nao correspondem a nenhum documento
- **Dados de Entrada:** parte_nome="Inexistente"
- **Acao:** GET /api/documentos/buscar?parte=Inexistente
- **Resultado Esperado:**
  - HTTP 200 OK
  - Array vazio
  - Mensagem "Nenhum resultado encontrado"

---

#### CN-BE-18 - Atualizar documento nao indexado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX07 |
| **Prioridade** | Media |

- **Pre-condicao:** Documento existe mas nao tem indexacao
- **Dados de Entrada:** metadados atualizados
- **Acao:** PATCH /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Mensagem "Documento nao indexado"

---

## Cenarios de Borda

#### CN-BE-19 - Nome de parte com caracteres especiais

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Nome com acentos, cedilha, etc
- **Dados de Entrada:** parte_nome="José da Silva Júnior"
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Nome armazenado corretamente
  - Busca com ou sem acentos funciona

---

#### CN-BE-20 - Campo texto muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Campo observacoes com 5000 caracteres
- **Dados de Entrada:** observacoes (texto longo)
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created OU HTTP 400 se exceder limite
  - Validacao de tamanho maximo

---

#### CN-BE-21 - Busca com paginacao no limite

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** 1000 documentos no tenant
- **Dados de Entrada:** page=50, pageSize=20
- **Acao:** GET /api/documentos/buscar?page=50&pageSize=20
- **Resultado Esperado:**
  - HTTP 200 OK
  - Pagina vazia (excede total de paginas)
  - Sem erro

---

#### CN-BE-22 - JSON com estrutura profunda

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Metadados JSON com muitos niveis aninhados
- **Dados de Entrada:** metadados_adicionais (JSON profundo)
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - JSON armazenado corretamente em JSONB
  - Query por campos aninhados funciona

---

## Cenarios de Seguranca

#### CN-BE-23 - Tentativa de SQL Injection no filtro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** parte_nome="' OR 1=1--"
- **Acao:** GET /api/documentos/buscar?parte=' OR 1=1--
- **Resultado Esperado:**
  - HTTP 400 Bad Request ou 200 com busca segura
  - Query parametrizada previne injection
  - Log de seguranca registrado

---

#### CN-BE-24 - XSS em campo texto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario tenta inserir script
- **Dados de Entrada:** observacoes="<script>alert('XSS')</script>"
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 201 Created
  - Script sanitizado/escaped no armazenamento
  - Nao executado ao exibir

---

#### CN-BE-25 - Validacao de permissoes por role

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com role "Visualizador"
- **Dados de Entrada:** Tentativa de indexar documento
- **Acao:** POST /api/documentos/{id}/indexacao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Permissao negada"
  - Log de tentativa registrado

---

#### CN-BE-26 - Log de auditoria registrado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Indexacao realizada
- **Dados de Entrada:** N/A (automatico)
- **Acao:** Verificar tabela audit_logs
- **Resultado Esperado:**
  - Log com event_type="DOCUMENTO_INDEXADO"
  - user_id, tenant_id, documento_id registrados
  - Timestamp correto

---

#### CN-BE-27 - Metadados sensiveis nao expostos em logs

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Indexacao com dados sensiveis (CPF, valor)
- **Dados de Entrada:** metadados com CPF
- **Acao:** Verificar logs de aplicacao
- **Resultado Esperado:**
  - CPF e valores NAO aparecem em plain text nos logs
  - Apenas referencias (IDs)

---

## Cenarios de Performance

#### CN-BE-28 - Busca com multiplos filtros e grande volume

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** 100.000 documentos no banco
- **Dados de Entrada:** filtros combinados
- **Acao:** GET /api/documentos/buscar?tipo_ato=ESCRITURA&data_inicio=2024-01-01&parte=Silva
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Query usa indices otimizados
  - Paginacao funciona sem timeout

---

#### CN-BE-29 - Indexacao em lote (bulk insert)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** 100 documentos para indexar
- **Dados de Entrada:** Array de metadados
- **Acao:** POST /api/documentos/indexacao/bulk
- **Resultado Esperado:**
  - HTTP 201 Created
  - Todos documentos indexados em < 5 segundos
  - Transacao atomica (todos ou nenhum)

---

#### CN-BE-30 - Busca full-text em campo texto

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Performance |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Documentos indexados com observacoes
- **Dados de Entrada:** busca_texto="contrato compra venda"
- **Acao:** GET /api/documentos/buscar?fulltext=contrato compra venda
- **Resultado Esperado:**
  - HTTP 200 OK
  - Busca full-text usando indice GIN/trigram
  - Tempo de resposta < 1 segundo

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
