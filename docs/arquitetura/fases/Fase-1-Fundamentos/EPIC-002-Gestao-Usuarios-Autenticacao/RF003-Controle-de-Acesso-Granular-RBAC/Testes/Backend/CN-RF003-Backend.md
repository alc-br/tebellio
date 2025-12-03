# Cenarios de Teste Backend - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**UC Relacionado:** UC-RF003
**Tipo:** Backend (API)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Caminho Feliz) | 15 | CN-BE-01 a CN-BE-15 |
| Negativos (Validacoes) | 12 | CN-BE-16 a CN-BE-27 |
| Borda (Limites) | 5 | CN-BE-28 a CN-BE-32 |
| Seguranca | 15 | CN-BE-33 a CN-BE-47 |
| Performance | 3 | CN-BE-48 a CN-BE-50 |
| **TOTAL** | **50** | - |

---

## UC01 - Listar Perfis (Roles)

### Cenarios Positivos

#### CN-BE-01 - Listar perfis do tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario admin autenticado
- **Dados de Entrada:** Authorization: Bearer {token-admin}
- **Acao:** GET /api/roles
- **Resultado Esperado:**
  - HTTP 200 OK
  - Lista contendo perfis do tenant
  - Perfis padrao do sistema visiveis
  - Perfis customizados do tenant visiveis
  - Nenhum perfil de outro tenant
  - Campos: id, nome, descricao, usuarios_count, is_system, status

---

#### CN-BE-02 - Listar perfis com paginacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Tenant possui mais de 20 perfis
- **Dados de Entrada:** GET /api/roles?page=2&pageSize=10
- **Acao:** Listar com paginacao
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas 10 perfis retornados
  - totalCount correto
  - Paginacao funcionando

---

#### CN-BE-03 - Filtrar perfis por nome

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |

- **Pre-condicao:** Perfis cadastrados
- **Dados de Entrada:** GET /api/roles?search=Escrevente
- **Acao:** Buscar por nome
- **Resultado Esperado:**
  - HTTP 200 OK
  - Apenas perfis com "Escrevente" no nome
  - Busca case-insensitive

---

#### CN-BE-04 - Visualizar detalhes do perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil existe
- **Dados de Entrada:** GET /api/roles/{role-id}
- **Acao:** Obter detalhes completos
- **Resultado Esperado:**
  - HTTP 200 OK
  - Dados completos do perfil
  - Lista de todas as permissoes agrupadas por modulo
  - Lista de usuarios com este perfil

---

### Cenarios Negativos

#### CN-BE-16 - Listar perfis sem permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-16 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem permissao de gestao de perfis
- **Dados de Entrada:** Token de usuario comum
- **Acao:** GET /api/roles
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Voce nao tem permissao para gerenciar perfis"

---

## UC02 - Criar Perfil

### Cenarios Positivos

#### CN-BE-05 - Criar perfil customizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario admin autenticado
- **Dados de Entrada:**
  - nome="Auxiliar Administrativo"
  - descricao="Suporte administrativo"
  - permissions=["livros.visualizar", "atos.visualizar"]
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 Created
  - Perfil criado com tenant_id do token
  - Permissoes associadas corretamente
  - is_system=false
  - status=ATIVO

---

#### CN-BE-06 - Criar perfil copiando de existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 - FA02 |
| **Prioridade** | Media |

- **Pre-condicao:** Perfil "Escrevente" existe
- **Dados de Entrada:**
  - copyFromRoleId={role-escrevente-id}
  - nome="Escrevente Junior"
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 Created
  - Novo perfil criado
  - Permissoes copiadas do perfil origem

---

#### CN-BE-07 - Criar perfil com todas as permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** Todas as permissoes disponiveis
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 Created
  - Todas as permissoes associadas
  - Perfil funcional

---

### Cenarios Negativos

#### CN-BE-17 - Criar perfil com nome duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-17 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil "Escrevente" ja existe no tenant
- **Dados de Entrada:** nome="Escrevente"
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Ja existe perfil com este nome"
  - Nenhum perfil criado

---

#### CN-BE-18 - Criar perfil sem permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-18 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** permissions=[]
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Selecione ao menos uma permissao"

---

#### CN-BE-19 - Criar perfil com nome vazio

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-19 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** nome=""
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem de validacao

---

#### CN-BE-20 - Criar perfil com permissao invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-20 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** permissions=["permissao.inexistente"]
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Permissao invalida: permissao.inexistente"

---

## UC03 - Editar Perfil

### Cenarios Positivos

#### CN-BE-08 - Editar permissoes do perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil customizado existe
- **Dados de Entrada:**
  - Adicionar "atos.editar"
  - Remover "atos.cancelar"
- **Acao:** PUT /api/roles/{role-id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Permissoes atualizadas
  - Cache de permissoes invalidado
  - Log de auditoria registrado

---

#### CN-BE-09 - Editar nome e descricao do perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-09 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil customizado existe
- **Dados de Entrada:** nome="Novo Nome", descricao="Nova descricao"
- **Acao:** PUT /api/roles/{role-id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Nome e descricao atualizados
  - Permissoes mantidas

---

#### CN-BE-10 - Editar perfil com usuarios ativos

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-10 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil possui 5 usuarios vinculados
- **Dados de Entrada:** Remover permissao "atos.lavrar"
- **Acao:** PUT /api/roles/{role-id}
- **Resultado Esperado:**
  - HTTP 200 OK
  - Alteracao aplicada imediatamente
  - Usuarios afetados perdem a permissao
  - Cache invalidado para todos os usuarios

---

### Cenarios Negativos

#### CN-BE-21 - Editar perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-21 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil "Administrador" e de sistema
- **Dados de Entrada:** Remover permissoes
- **Acao:** PUT /api/roles/{admin-role-id}
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Perfil de sistema nao pode ser alterado"
  - Perfil permanece inalterado

---

#### CN-BE-22 - Editar perfil de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-22 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil pertence ao Tenant B
- **Dados de Entrada:** Token do Tenant A
- **Acao:** PUT /api/roles/{role-tenant-b}
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Perfil do outro tenant nao modificado
  - Log de seguranca registrado

---

## UC04 - Excluir Perfil

### Cenarios Positivos

#### CN-BE-11 - Excluir perfil sem usuarios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-11 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil customizado sem usuarios vinculados
- **Dados de Entrada:** role_id
- **Acao:** DELETE /api/roles/{role-id}
- **Resultado Esperado:**
  - HTTP 204 No Content
  - Perfil removido do banco
  - Log de auditoria registrado

---

### Cenarios Negativos

#### CN-BE-23 - Excluir perfil de sistema

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-23 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil "Administrador"
- **Dados de Entrada:** role_id do Administrador
- **Acao:** DELETE /api/roles/{admin-role-id}
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Perfil de sistema nao pode ser excluido"

---

#### CN-BE-24 - Excluir perfil em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-24 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil possui 3 usuarios
- **Dados de Entrada:** role_id
- **Acao:** DELETE /api/roles/{role-id}
- **Resultado Esperado:**
  - HTTP 409 Conflict
  - Mensagem "Perfil possui 3 usuarios vinculados"
  - Perfil nao removido

---

## UC05 - Atribuir Perfil a Usuario

### Cenarios Positivos

#### CN-BE-12 - Atribuir perfil em uma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-12 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario e perfil existem
- **Dados de Entrada:**
  - user_id
  - competencia="NOTAS"
  - role_id="Escrevente"
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 200 OK
  - Perfil atribuido na competencia
  - Permissoes efetivas recalculadas
  - Cache invalidado

---

#### CN-BE-13 - Atribuir perfis diferentes em multiplas competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-13 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario existe
- **Dados de Entrada:**
  - NOTAS: Escrevente
  - CIVIL: Atendente
  - RTD: Consulta
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 200 OK
  - Perfis diferentes em cada competencia
  - Usuario tem permissoes especificas por competencia

---

#### CN-BE-14 - Remover perfil de competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario tem perfil em NOTAS
- **Dados de Entrada:** Remover perfil da competencia NOTAS
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 200 OK
  - Perfil removido da competencia
  - Usuario perde acesso a competencia NOTAS

---

### Cenarios Negativos

#### CN-BE-25 - Atribuir sem nenhuma competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-25 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem perfis
- **Dados de Entrada:** roles={}
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Usuario deve ter perfil em pelo menos uma competencia"

---

#### CN-BE-26 - Auto-rebaixamento de admin

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-26 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC05 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Admin tenta remover proprio perfil
- **Dados de Entrada:** Remover perfil Administrador do proprio usuario
- **Acao:** PUT /api/users/{proprio-user-id}/roles
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Nao e possivel rebaixar seu proprio perfil"

---

## UC06 - Verificar Permissao

### Cenarios Positivos

#### CN-BE-15 - Verificar permissao concedida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-15 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Escrevente em NOTAS
- **Dados de Entrada:** POST /api/atos (competencia NOTAS)
- **Acao:** Middleware verifica permissao "atos.lavrar"
- **Resultado Esperado:**
  - Permissao concedida
  - Requisicao prossegue
  - Ato criado com sucesso

---

#### CN-BE-33 - Verificar permissao com cache

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-33 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario fez requisicao recente
- **Dados de Entrada:** Segunda requisicao em < 5min
- **Acao:** Verificar uso de cache
- **Resultado Esperado:**
  - Permissoes lidas do cache
  - Nenhuma query ao banco
  - Tempo de resposta < 5ms

---

#### CN-BE-34 - Administrador bypass de verificacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-34 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario e Administrador
- **Dados de Entrada:** Qualquer requisicao protegida
- **Acao:** Middleware verifica role Admin
- **Resultado Esperado:**
  - Acesso concedido automaticamente
  - Bypass de verificacao detalhada
  - Todas as permissoes implicitamente concedidas

---

### Cenarios Negativos

#### CN-BE-27 - Sem perfil na competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-27 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC06 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario sem perfil em RTD
- **Dados de Entrada:** POST /api/atos (competencia RTD)
- **Acao:** Middleware verifica permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Acesso negado a esta competencia"
  - Log de acesso negado registrado

---

#### CN-BE-35 - Permissao insuficiente

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-35 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 - EX02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario Atendente (sem atos.lavrar)
- **Dados de Entrada:** POST /api/atos
- **Acao:** Middleware verifica permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Voce nao tem permissao para esta acao"
  - Log de acesso negado

---

#### CN-BE-36 - Permissao revogada durante sessao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-36 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario logado com permissao "atos.editar"
- **Dados de Entrada:** Admin revoga permissao, usuario tenta usar
- **Acao:** Verificar permissao apos cache expirar
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Cache invalidado detecta revogacao
  - Acesso negado

---

## Cenarios de Seguranca Cross-Tenant

#### CN-BE-37 - Tentar acessar perfil de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-37 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Perfil pertence ao Tenant B
- **Dados de Entrada:** GET /api/roles/{role-tenant-b}
- **Acao:** Usuario do Tenant A tenta acessar
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Nenhum dado do Tenant B retornado
  - Log de seguranca registrado

---

#### CN-BE-38 - Tentar atribuir perfil de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-38 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario no Tenant A, Perfil no Tenant B
- **Dados de Entrada:** role_id do Tenant B
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 404 Not Found
  - Perfil nao atribuido
  - Log de seguranca CRITICO

---

#### CN-BE-39 - Tentar forcar tenant_id no perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-39 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario do Tenant A
- **Dados de Entrada:** POST /api/roles com tenant_id do Tenant B
- **Acao:** Criar perfil forcando outro tenant
- **Resultado Esperado:**
  - HTTP 201 Created
  - Perfil criado com tenant_id do TOKEN
  - OU HTTP 400 rejeitando campo tenant_id

---

#### CN-BE-40 - Multiplas falhas de permissao (rate limit)

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-40 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem permissao
- **Dados de Entrada:** 10 tentativas em 1 minuto
- **Acao:** Tentativas repetidas de acesso negado
- **Resultado Esperado:**
  - Primeiras 5: HTTP 403
  - Apos limite: HTTP 429 Too Many Requests
  - Alerta enviado ao admin

---

#### CN-BE-41 - Escalar privilegios via manipulacao de payload

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-41 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario comum tenta atribuir perfil Admin
- **Dados de Entrada:** role_id do perfil Administrador
- **Acao:** PUT /api/users/{proprio-id}/roles
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem "Voce nao tem permissao para atribuir este perfil"
  - Log de tentativa de escalacao registrado

---

#### CN-BE-42 - SQL Injection no nome do perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-42 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** nome="'; DROP TABLE roles;--"
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 ou HTTP 400
  - Query parametrizada previne injection
  - Tabela roles intacta

---

#### CN-BE-43 - Permissao negada sem revelar estrutura

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-43 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario sem permissao
- **Dados de Entrada:** POST /api/usuarios
- **Acao:** Tentar criar usuario sem permissao
- **Resultado Esperado:**
  - HTTP 403 Forbidden
  - Mensagem generica (nao revela detalhes de permissoes)
  - Nenhuma informacao sobre estrutura de roles

---

## Cenarios de Borda

#### CN-BE-28 - Perfil com permissoes duplicadas

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-28 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** permissions=["livros.visualizar", "livros.visualizar"]
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 Created
  - Permissoes deduplicadas automaticamente
  - OU HTTP 400 com validacao

---

#### CN-BE-29 - Nome de perfil com 50 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-29 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** nome com exatamente 50 caracteres
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 201 Created
  - Nome aceito no limite

---

#### CN-BE-30 - Nome de perfil com 51 caracteres

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-30 |
| **Categoria** | Borda |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** nome com 51 caracteres
- **Acao:** POST /api/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem de validacao de tamanho

---

#### CN-BE-31 - Usuario com perfil em todas as competencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-31 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant possui 5 competencias
- **Dados de Entrada:** Atribuir perfil em todas
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 200 OK
  - Usuario com acesso a todas
  - Performance adequada

---

#### CN-BE-32 - Competencia invalida

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-32 |
| **Categoria** | Borda |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |

- **Pre-condicao:** Admin autenticado
- **Dados de Entrada:** competencia="INEXISTENTE"
- **Acao:** PUT /api/users/{user-id}/roles
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Competencia invalida"

---

## Cenarios de Performance

#### CN-BE-48 - Latencia de verificacao de permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-48 |
| **Categoria** | Performance |
| **UC Relacionado** | UC06 |
| **Prioridade** | Media |

- **Pre-condicao:** Sistema sob carga normal
- **Dados de Entrada:** 100 requisicoes simultaneas
- **Acao:** Medir tempo de verificacao
- **Resultado Esperado:**
  - Tempo medio < 10ms
  - P95 < 20ms
  - Cache efetivo

---

#### CN-BE-49 - Listagem de perfis com 1000 registros

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-49 |
| **Categoria** | Performance |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tenant com 1000 perfis customizados
- **Dados de Entrada:** GET /api/roles?pageSize=50
- **Acao:** Listar com paginacao
- **Resultado Esperado:**
  - Tempo de resposta < 300ms
  - Paginacao eficiente
  - Indice em tenant_id usado

---

#### CN-BE-50 - Recalculo de permissoes de 100 usuarios

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-50 |
| **Categoria** | Performance |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil possui 100 usuarios
- **Dados de Entrada:** Alterar permissoes do perfil
- **Acao:** PUT /api/roles/{role-id}
- **Resultado Esperado:**
  - Alteracao em < 2 segundos
  - Cache invalidado para todos
  - Operacao assincrona se > 50 usuarios

---

## Cenarios Adicionais de Seguranca

#### CN-BE-44 - Log de criacao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-44 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil criado com sucesso
- **Dados de Entrada:** N/A
- **Acao:** Verificar log de auditoria
- **Resultado Esperado:**
  - Log com event_type="ROLE_CREATED"
  - Campos: user_id, role_id, permissions
  - Timestamp correto

---

#### CN-BE-45 - Log de alteracao de permissoes

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-45 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil editado
- **Dados de Entrada:** N/A
- **Acao:** Verificar log de auditoria
- **Resultado Esperado:**
  - Log com event_type="ROLE_UPDATED"
  - Campos: old_permissions, new_permissions
  - usuarios_afetados listados

---

#### CN-BE-46 - Log de atribuicao de perfil

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-46 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |

- **Pre-condicao:** Perfil atribuido a usuario
- **Dados de Entrada:** N/A
- **Acao:** Verificar log de auditoria
- **Resultado Esperado:**
  - Log com event_type="ROLE_ASSIGNED"
  - Campos: user_id, role_id, competencia
  - Admin que fez a atribuicao

---

#### CN-BE-47 - Log de acesso negado por permissao

| Campo | Valor |
|-------|-------|
| **ID** | CN-BE-47 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC06 |
| **Prioridade** | Media |

- **Pre-condicao:** Acesso negado por permissao
- **Dados de Entrada:** N/A
- **Acao:** Verificar log de seguranca
- **Resultado Esperado:**
  - Log com event_type="ACCESS_DENIED"
  - Campos: user_id, permissao_necessaria, endpoint
  - Severity="WARNING"

---

## Matriz de Rastreabilidade

| Caso de Uso | Cenarios | Regras de Negocio | Prioridade |
|-------------|----------|-------------------|------------|
| UC01 | CN-BE-01 a CN-BE-04, CN-BE-16 | - | Critica |
| UC02 | CN-BE-05 a CN-BE-07, CN-BE-17 a CN-BE-20 | RN-003.1, RN-003.2 | Critica |
| UC03 | CN-BE-08 a CN-BE-10, CN-BE-21, CN-BE-22 | RN-003.3 | Critica |
| UC04 | CN-BE-11, CN-BE-23, CN-BE-24 | - | Alta |
| UC05 | CN-BE-12 a CN-BE-14, CN-BE-25, CN-BE-26 | RN-003.1, RN-003.2 | Critica |
| UC06 | CN-BE-15, CN-BE-27, CN-BE-33 a CN-BE-36 | RN-003.1, RN-003.3 | Critica |
| UC07 | - | - | Media |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
