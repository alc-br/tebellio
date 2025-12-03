# Cenarios de Teste Backend - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**UC Relacionado:** UC-RF010
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 6 | CN-BE-28 a CN-BE-33 |
| Seguranca | 8 | CN-BE-34 a CN-BE-41 |
| Performance | 4 | CN-BE-42 a CN-BE-45 |
| **TOTAL** | **45** | - |

---

## UC01 - Classificar Documento como Ato de Livro

### Cenarios Positivos

#### CN-BE-01 - Criar tipologia para ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com permissao de admin, tenant ativo
- **Dados de Entrada:** codigo="ATO_NASCIMENTO", nome="Ato de Nascimento", categoria="ATO_LIVRO"
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tipologia criada com tenant_id do usuario
  - Campos obrigatorios preenchidos
  - Categoria = "ATO_LIVRO"
  - Metadados padrao associados
  - created_at e updated_at registrados

---

#### CN-BE-02 - Listar tipologias de ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologias cadastradas no tenant
- **Dados de Entrada:** GET /api/tipologias?categoria=ATO_LIVRO
- **Acao:** Listar tipologias filtradas por categoria
- **Resultado Esperado:**
  - HTTP 200 OK
  - Retorna apenas tipologias do tipo ATO_LIVRO
  - Todas pertencem ao tenant do usuario
  - Nenhuma tipologia de outro tenant na resposta
  - Paginacao funcionando

---

#### CN-BE-03 - Obter detalhes de tipologia com metadados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia existe no tenant
- **Dados de Entrada:** GET /api/tipologias/{id}
- **Acao:** Buscar detalhes completos
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados completos da tipologia
  - Lista de metadados dinamicos incluida
  - Competencias associadas incluidas
  - tenant_id do recurso = tenant_id do token

---

#### CN-BE-04 - Associar competencia a tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia e competencia existem
- **Dados de Entrada:** POST /api/tipologias/{id}/competencias
- **Acao:** Associar competencia
- **Resultado Esperado:**
  - HTTP 200 OK
  - Relacao criada na tabela pivot
  - Tipologia pode ser usada na competencia associada
  - Validacao impede associacao duplicada

---

#### CN-BE-05 - Configurar metadados dinamicos para tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologia criada
- **Dados de Entrada:** Array de metadados: {campo, tipo, obrigatorio, opcoes}
- **Acao:** POST /api/tipologias/{id}/metadados
- **Resultado Esperado:**
  - HTTP 200 OK
  - Metadados salvos em estrutura JSON
  - Validacao de tipos suportados (texto, numero, data, select, multi-select)
  - Schema de validacao criado automaticamente

---

### Cenarios Negativos

#### CN-BE-16 - Criar tipologia com codigo duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologia com codigo "ATO_NASCIMENTO" ja existe
- **Dados de Entrada:** codigo="ATO_NASCIMENTO" (duplicado)
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Codigo de tipologia ja existe neste tenant"
  - Constraint unique violada
  - Recurso NAO criado

---

#### CN-BE-17 - Criar tipologia sem categoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Body sem campo "categoria"
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'categoria' e obrigatorio"
  - Validacao de schema DTO

---

#### CN-BE-18 - Criar tipologia com categoria invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** categoria="INVALIDA"
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Categoria deve ser ATO_LIVRO ou DOCUMENTO_PASTA"
  - Enum validation

---

## UC02 - Classificar Documento de Pasta

### Cenarios Positivos

#### CN-BE-06 - Criar tipologia para documento de pasta

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario com permissao de admin
- **Dados de Entrada:** codigo="DOC_IDENTIDADE", categoria="DOCUMENTO_PASTA"
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tipologia criada com categoria DOCUMENTO_PASTA
  - Metadados configurados para documentos auxiliares
  - Sem vinculacao obrigatoria a livro

---

#### CN-BE-07 - Listar tipologias de documentos de pasta

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologias de pasta cadastradas
- **Dados de Entrada:** GET /api/tipologias?categoria=DOCUMENTO_PASTA
- **Acao:** Listar apenas documentos de pasta
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas tipologias DOCUMENTO_PASTA retornadas
  - Nenhuma tipologia ATO_LIVRO na resposta
  - Filtro aplicado corretamente

---

#### CN-BE-08 - Configurar tempo de retencao para tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipologia DOCUMENTO_PASTA existe
- **Dados de Entrada:** tempo_retencao=5 (anos)
- **Acao:** PATCH /api/tipologias/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo tempo_retencao atualizado
  - Politica de retencao aplicavel aos documentos
  - Auditoria registrada

---

## UC03 - Configurar Tipos Documentais

### Cenarios Positivos

#### CN-BE-09 - Atualizar nome de tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia existe no tenant
- **Dados de Entrada:** nome="Novo Nome da Tipologia"
- **Acao:** PUT /api/tipologias/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Nome atualizado
  - tenant_id permanece inalterado
  - updated_at atualizado

---

#### CN-BE-10 - Desativar tipologia sem documentos vinculados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia sem documentos vinculados
- **Dados de Entrada:** ativo=false
- **Acao:** PATCH /api/tipologias/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo ativo=false
  - Tipologia nao aparece mais em listagens ativas
  - Recurso NAO e excluido (soft delete)

---

#### CN-BE-11 - Reativar tipologia desativada

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipologia com ativo=false
- **Dados de Entrada:** ativo=true
- **Acao:** PATCH /api/tipologias/{id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Campo ativo=true
  - Tipologia volta a aparecer nas listagens

---

### Cenarios Negativos

#### CN-BE-19 - Tentar excluir tipologia em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologia possui documentos vinculados
- **Dados de Entrada:** N/A
- **Acao:** DELETE /api/tipologias/{id}
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Nao e possivel excluir tipologia em uso"
  - Contagem de documentos vinculados retornada
  - Recurso NAO excluido

---

#### CN-BE-20 - Atualizar tipologia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, tipologia do Tenant B
- **Dados de Entrada:** PUT /api/tipologias/{id-tenant-b}
- **Acao:** Tentar atualizar tipologia de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Recurso NAO atualizado
  - Log de seguranca registrado

---

## UC04 - Converter Tipo Documental

### Cenarios Positivos

#### CN-BE-12 - Converter documento de pasta para ato de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento classificado como DOCUMENTO_PASTA
- **Dados de Entrada:** nova_tipologia_id, livro_id, pagina, justificativa
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - HTTP 200 OK
  - Tipologia do documento alterada
  - Vinculacao a livro/pagina criada
  - Metadados ajustados
  - Log de auditoria com justificativa

---

#### CN-BE-13 - Validar compatibilidade de conversao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Regras de conversao definidas
- **Dados de Entrada:** tipo_origem, tipo_destino
- **Acao:** GET /api/tipologias/validar-conversao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Retorna {permitido: true/false, requisitos: [...]}
  - Lista restricoes ou requisitos para conversao
  - Nenhuma conversao executada (apenas validacao)

---

### Cenarios Negativos

#### CN-BE-21 - Converter ato assinado para documento de pasta

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Ato de livro ja assinado digitalmente
- **Dados de Entrada:** nova_tipologia="DOC_COMPROVANTE"
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Nao e possivel converter ato assinado"
  - Documento permanece inalterado
  - Validacao de integridade preservada

---

#### CN-BE-22 - Converter sem justificativa

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento valido
- **Dados de Entrada:** Body sem campo "justificativa"
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Justificativa e obrigatoria para conversao"
  - Validacao de DTO

---

## Metadados Dinamicos

### Cenarios Positivos

#### CN-BE-14 - Adicionar metadado customizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia criada
- **Dados de Entrada:** {campo: "numero_protocolo", tipo: "texto", obrigatorio: true}
- **Acao:** POST /api/tipologias/{id}/metadados
- **Resultado Esperado:**
  - HTTP 201 Created
  - Metadado adicionado a lista
  - Schema de validacao atualizado
  - Futuros documentos exigirao esse campo

---

#### CN-BE-15 - Configurar opcoes para campo select

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipologia criada
- **Dados de Entrada:** {campo: "estado_civil", tipo: "select", opcoes: ["Solteiro", "Casado", "Divorciado", "Viuvo"]}
- **Acao:** POST /api/tipologias/{id}/metadados
- **Resultado Esperado:**
  - HTTP 201 Created
  - Campo select criado com opcoes
  - Validacao impede valores fora das opcoes
  - Frontend pode renderizar dropdown

---

### Cenarios Negativos

#### CN-BE-23 - Adicionar metadado com tipo invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia criada
- **Dados de Entrada:** {campo: "campo_teste", tipo: "tipo_invalido"}
- **Acao:** POST /api/tipologias/{id}/metadados
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Tipo deve ser: texto, numero, data, select, multi-select, boolean"
  - Enum validation

---

#### CN-BE-24 - Remover metadado em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Metadado usado em documentos existentes
- **Dados de Entrada:** metadado_id
- **Acao:** DELETE /api/tipologias/{id}/metadados/{metadado_id}
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Metadado em uso nao pode ser removido"
  - Sugestao de desativar ao inves de excluir

---

## Isolamento Multi-Tenant

### Cenarios de Seguranca

#### CN-BE-34 - Tentar acessar tipologia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A, tipologia do Tenant B
- **Dados de Entrada:** GET /api/tipologias/{id-tenant-b}
- **Acao:** Tentar acessar recurso de outro tenant
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B retornado
  - Log de seguranca CRITICO registrado

---

#### CN-BE-35 - Forcar tenant_id no body ao criar tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** Body com tenant_id do Tenant B
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tipologia criada com tenant_id do TOKEN (ignorando body)
  - OU HTTP 400 rejeitando o campo tenant_id

---

#### CN-BE-36 - Listagem retorna apenas tipologias do tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant A tem 5 tipologias, Tenant B tem 3
- **Dados de Entrada:** GET /api/tipologias (usuario do Tenant A)
- **Acao:** Listar todas as tipologias
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas 5 tipologias retornadas
  - Todas com tenant_id do Tenant A
  - Nenhuma tipologia do Tenant B na resposta

---

## Cenarios de Borda

#### CN-BE-28 - Criar tipologia com nome muito longo

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** nome com 300 caracteres
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Nome deve ter no maximo 255 caracteres"
  - Validacao de tamanho

---

#### CN-BE-29 - Criar tipologia com codigo vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** codigo=""
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'codigo' nao pode ser vazio"

---

#### CN-BE-30 - Associar mesma competencia duas vezes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Competencia ja associada
- **Dados de Entrada:** competencia_id ja vinculada
- **Acao:** POST /api/tipologias/{id}/competencias
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Competencia ja associada a esta tipologia"
  - Constraint unique violada

---

#### CN-BE-31 - Adicionar 100 metadados a uma tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tipologia criada
- **Dados de Entrada:** Array com 100 metadados
- **Acao:** POST /api/tipologias/{id}/metadados (multiplos)
- **Resultado Esperado:**
  - HTTP 200 OK OU HTTP 400 se exceder limite
  - Limite maximo de metadados validado
  - Performance aceitavel

---

#### CN-BE-32 - Buscar tipologia com UUID invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** GET /api/tipologias/nao-e-uuid
- **Acao:** Buscar com ID malformado
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "ID invalido"

---

#### CN-BE-33 - Converter tipo sem especificar destino

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Borda |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Documento existe
- **Dados de Entrada:** Body sem nova_tipologia_id
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo 'nova_tipologia_id' e obrigatorio"

---

## Cenarios de Performance

#### CN-BE-42 - Listar 10.000 tipologias com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** 10.000 tipologias no banco
- **Dados de Entrada:** GET /api/tipologias?page=1&pageSize=50
- **Acao:** Listar com paginacao
- **Resultado Esperado:**
  - Tempo de resposta < 500ms
  - Query usa indice de tenant_id
  - Paginacao eficiente

---

#### CN-BE-43 - Buscar tipologia por codigo (indexed)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Indice em (tenant_id, codigo)
- **Dados de Entrada:** GET /api/tipologias?codigo=ATO_NASCIMENTO
- **Acao:** Buscar por codigo
- **Resultado Esperado:**
  - Tempo de resposta < 100ms
  - Query usa indice composto
  - Explain plan otimizado

---

#### CN-BE-44 - Criar tipologia com muitos metadados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Usuario autenticado
- **Dados de Entrada:** Tipologia com 50 metadados
- **Acao:** POST /api/tipologias
- **Resultado Esperado:**
  - HTTP 201 Created
  - Tempo de resposta < 1s
  - JSON de metadados armazenado eficientemente

---

#### CN-BE-45 - Converter tipo com validacao de metadados

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Performance |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |

- **Pre-condicao:** Tipologias com metadados diferentes
- **Dados de Entrada:** Conversao com ajuste de metadados
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - Tempo de resposta < 2s
  - Validacao de metadados performatica
  - Transacao atomica

---

## Validacoes Adicionais

#### CN-BE-37 - Validar unicidade de codigo por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant A e Tenant B
- **Dados de Entrada:** Ambos tentam criar codigo "ATO_NASCIMENTO"
- **Acao:** Criar tipologias em paralelo
- **Resultado Esperado:**
  - Ambos conseguem criar (unique por tenant)
  - Nenhum conflito entre tenants
  - Constraint (tenant_id, codigo) UNIQUE funciona

---

#### CN-BE-38 - Validar integridade referencial com competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tipologia associada a competencia
- **Dados de Entrada:** Tentar excluir competencia
- **Acao:** DELETE /api/competencias/{id}
- **Resultado Esperado:**
  - HTTP 409 Conflict OU cascade desassocia tipologias
  - Integridade referencial mantida
  - Foreign key constraint funciona

---

#### CN-BE-39 - Log de auditoria em conversoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Conversao realizada
- **Dados de Entrada:** N/A
- **Acao:** Verificar tabela de auditoria
- **Resultado Esperado:**
  - Log criado com event_type="TIPO_CONVERTIDO"
  - Campos: tipo_anterior, tipo_novo, justificativa, user_id
  - Timestamp correto
  - Auditoria completa

---

#### CN-BE-40 - Validar permissoes para conversao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC04 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem role "Admin"
- **Dados de Entrada:** Usuario operador tenta converter
- **Acao:** POST /api/documentos/{id}/converter-tipo
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Apenas administradores podem converter tipos"
  - RBAC validado

---

#### CN-BE-41 - Validar metadados obrigatorios antes de salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tipologia com metadado obrigatorio "numero_protocolo"
- **Dados de Entrada:** Upload de documento sem "numero_protocolo"
- **Acao:** POST /api/documentos
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Campo obrigatorio 'numero_protocolo' ausente"
  - Schema validation funciona
  - Documento NAO salvo

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade |
|---------|-----|-----------|------------|
| CN-BE-01 | UC03 | Positivo | Critica |
| CN-BE-02 | UC01 | Positivo | Critica |
| CN-BE-03 | UC03 | Positivo | Alta |
| CN-BE-04 | UC03 | Positivo | Alta |
| CN-BE-05 | UC03 | Positivo | Critica |
| CN-BE-06 | UC02 | Positivo | Critica |
| CN-BE-07 | UC02 | Positivo | Alta |
| CN-BE-08 | UC02 | Positivo | Media |
| CN-BE-09 | UC03 | Positivo | Alta |
| CN-BE-10 | UC03 | Positivo | Alta |
| CN-BE-11 | UC03 | Positivo | Media |
| CN-BE-12 | UC04 | Positivo | Alta |
| CN-BE-13 | UC04 | Positivo | Alta |
| CN-BE-14 | UC03 | Positivo | Alta |
| CN-BE-15 | UC03 | Positivo | Media |
| CN-BE-16 a CN-BE-41 | Varios | Negativos/Seguranca/Borda/Perf | Varia |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
