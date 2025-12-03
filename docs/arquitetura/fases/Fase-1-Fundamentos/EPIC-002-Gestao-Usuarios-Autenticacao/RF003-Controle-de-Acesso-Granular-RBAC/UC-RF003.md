# Casos de Uso - RF003

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF003 - Controle de Acesso Granular (RBAC)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Perfis (Roles) | Admin visualiza perfis disponiveis no sistema |
| UC02 | Criar Perfil | Admin cria novo perfil de acesso |
| UC03 | Editar Perfil | Admin modifica permissoes de um perfil |
| UC04 | Excluir Perfil | Admin remove perfil nao utilizado |
| UC05 | Atribuir Perfil a Usuario | Admin associa perfil a usuario por competencia |
| UC06 | Verificar Permissao | Sistema valida acesso a recurso/acao |
| UC07 | Listar Permissoes do Usuario | Usuario visualiza suas permissoes por competencia |

---

## UC01 - Listar Perfis (Roles)

### Descricao
Administrador visualiza lista de perfis de acesso disponiveis no cartorio, com suas permissoes associadas.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de perfis
- Tenant ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa menu "Configuracoes > Perfis" | - |
| 2 | - | Carrega lista de perfis do tenant |
| 3 | - | Exibe lista com colunas: Nome, Descricao, Usuarios, Status |
| 4 | Pode buscar por nome | Sistema filtra resultados |

### Perfis Padrao do Sistema

| Perfil | Descricao | Editavel |
|--------|-----------|----------|
| Administrador | Acesso total ao sistema | Nao |
| Escrevente | Operacoes de lavratura | Sim |
| Atendente | Consultas e atendimento | Sim |
| Consulta | Somente leitura | Sim |
| Financeiro | Gestao financeira | Sim |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Nome | Nome do perfil |
| Descricao | Descricao breve |
| Usuarios | Quantidade de usuarios com este perfil |
| Sistema | Badge se e perfil padrao do sistema |
| Status | Ativo/Inativo |

### Fluxos Alternativos

**FA01 - Visualizar Detalhes**
- **Condicao:** Admin clica no perfil
- **Acao:** Sistema exibe modal com todas as permissoes do perfil

**FA02 - Filtrar por Status**
- **Condicao:** Admin filtra por Ativos/Inativos
- **Acao:** Sistema aplica filtro

### Excecoes

**EX01 - Sem Permissao**
- **Condicao:** Usuario sem permissao de gestao de perfis
- **Acao:** Sistema redireciona para dashboard com mensagem

### Pos-condicoes
- Lista exibida com dados atuais

### Regras de Negocio Aplicaveis
- Perfis sao isolados por tenant

---

## UC02 - Criar Perfil

### Descricao
Administrador cria novo perfil de acesso personalizado para o cartorio.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de perfis
- Tenant ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Novo Perfil" | - |
| 2 | - | Exibe formulario de criacao |
| 3 | Preenche nome do perfil | - |
| 4 | Preenche descricao | - |
| 5 | Seleciona permissoes por modulo | - |
| 6 | Clica em "Salvar" | - |
| 7 | - | Valida dados |
| 8 | - | Verifica unicidade do nome no tenant |
| 9 | - | Cria perfil |
| 10 | - | Exibe mensagem de sucesso |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Nome | Texto | Sim | Max 50 caracteres, unico por tenant |
| Descricao | Textarea | Nao | Max 200 caracteres |
| Permissoes | Checkboxes agrupados | Sim | Ao menos 1 permissao |

### Estrutura de Permissoes

| Modulo | Permissoes |
|--------|------------|
| Livros | Visualizar, Criar, Editar, Excluir |
| Atos | Visualizar, Lavrar, Editar, Cancelar |
| Documentos | Visualizar, Upload, Download, Excluir |
| Usuarios | Visualizar, Criar, Editar, Desativar |
| Configuracoes | Visualizar, Editar |
| Relatorios | Visualizar, Exportar |
| Financeiro | Visualizar, Criar, Editar, Faturar |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin clica em "Cancelar"
- **Acao:** Sistema descarta dados e retorna a lista

**FA02 - Copiar de Perfil Existente**
- **Condicao:** Admin seleciona "Copiar de..."
- **Acao:** Sistema preenche permissoes do perfil selecionado

### Excecoes

**EX01 - Nome Duplicado**
- **Condicao:** Ja existe perfil com mesmo nome no tenant
- **Acao:** Sistema exibe "Ja existe perfil com este nome"

**EX02 - Nenhuma Permissao**
- **Condicao:** Admin nao seleciona nenhuma permissao
- **Acao:** Sistema exibe "Selecione ao menos uma permissao"

### Pos-condicoes
- Perfil criado e disponivel para atribuicao
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-003.1: Perfis sao especificos por tenant
- RN-003.2: Nome do perfil unico por tenant

---

## UC03 - Editar Perfil

### Descricao
Administrador modifica permissoes de um perfil existente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de perfis
- Perfil existe e nao e perfil de sistema bloqueado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona perfil e clica em "Editar" | - |
| 2 | - | Carrega dados do perfil |
| 3 | - | Exibe formulario preenchido |
| 4 | Modifica permissoes | - |
| 5 | Clica em "Salvar" | - |
| 6 | - | Valida dados |
| 7 | - | Exibe alerta se usuarios serao afetados |
| 8 | Admin confirma alteracao | - |
| 9 | - | Atualiza perfil |
| 10 | - | Invalida cache de permissoes dos usuarios |
| 11 | - | Exibe mensagem de sucesso |

### Alerta de Impacto

```
Atencao: X usuarios utilizam este perfil.
As alteracoes serao aplicadas imediatamente.

Continuar?
```

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela no alerta
- **Acao:** Sistema retorna ao formulario

### Excecoes

**EX01 - Perfil de Sistema**
- **Condicao:** Tentativa de editar perfil "Administrador"
- **Acao:** Sistema exibe "Perfil de sistema nao pode ser alterado"

**EX02 - Perfil Nao Encontrado**
- **Condicao:** Perfil foi excluido por outro usuario
- **Acao:** Sistema exibe erro e redireciona para lista

### Pos-condicoes
- Perfil atualizado
- Permissoes de usuarios afetados atualizadas
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-003.3: Alteracoes de perfil tem efeito imediato

---

## UC04 - Excluir Perfil

### Descricao
Administrador remove perfil que nao esta em uso.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de perfis
- Perfil existe e nao e perfil de sistema
- Perfil nao possui usuarios vinculados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona perfil e clica em "Excluir" | - |
| 2 | - | Verifica se ha usuarios vinculados |
| 3 | - | Exibe confirmacao "Excluir perfil [Nome]?" |
| 4 | Confirma exclusao | - |
| 5 | - | Remove perfil |
| 6 | - | Exibe mensagem de sucesso |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela confirmacao
- **Acao:** Sistema fecha dialogo

### Excecoes

**EX01 - Perfil de Sistema**
- **Condicao:** Tentativa de excluir perfil padrao
- **Acao:** Sistema exibe "Perfil de sistema nao pode ser excluido"

**EX02 - Perfil em Uso**
- **Condicao:** Existem usuarios com este perfil
- **Acao:** Sistema exibe "Perfil possui X usuarios vinculados. Reatribua-os antes de excluir."

### Pos-condicoes
- Perfil removido do sistema
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC05 - Atribuir Perfil a Usuario

### Descricao
Administrador associa perfil de acesso a um usuario, podendo definir perfis diferentes por competencia.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de gestao de usuarios
- Usuario destino existe no tenant
- Perfil existe e esta ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa cadastro do usuario | - |
| 2 | - | Exibe formulario com secao "Perfis e Competencias" |
| 3 | - | Lista competencias do cartorio |
| 4 | Para cada competencia, seleciona perfil | - |
| 5 | Clica em "Salvar" | - |
| 6 | - | Valida atribuicoes |
| 7 | - | Salva perfis do usuario |
| 8 | - | Atualiza cache de permissoes |
| 9 | - | Exibe mensagem de sucesso |

### Estrutura de Atribuicao

| Competencia | Perfil | Observacao |
|-------------|--------|------------|
| Notas | Escrevente | Usuario lavra atos em Notas |
| Civil | Atendente | Usuario apenas consulta em Civil |
| RTD | - | Sem acesso a RTD |
| Protesto | Consulta | Somente leitura |
| Imoveis | - | Sem acesso |

### Regras de Atribuicao

- Usuario pode ter perfil diferente em cada competencia
- Usuario sem perfil em competencia = sem acesso aquela competencia
- Pelo menos uma competencia deve ter perfil atribuido
- Administrador tem acesso automatico a todas competencias

### Fluxos Alternativos

**FA01 - Mesmo Perfil em Todas**
- **Condicao:** Admin clica em "Aplicar em todas"
- **Acao:** Sistema replica perfil selecionado para todas competencias

**FA02 - Remover Acesso**
- **Condicao:** Admin remove perfil de competencia
- **Acao:** Usuario perde acesso aquela competencia

### Excecoes

**EX01 - Nenhum Perfil**
- **Condicao:** Usuario sem perfil em nenhuma competencia
- **Acao:** Sistema exibe "Usuario deve ter perfil em pelo menos uma competencia"

**EX02 - Auto-rebaixamento**
- **Condicao:** Admin tenta remover proprio perfil de Administrador
- **Acao:** Sistema exibe "Nao e possivel rebaixar seu proprio perfil"

### Pos-condicoes
- Perfis do usuario atualizados
- Permissoes efetivas recalculadas
- Usuario tera novos acessos no proximo login

### Regras de Negocio Aplicaveis
- RN-003.1: Perfis podem variar por competencia
- RN-003.2: Pelo menos uma competencia obrigatoria

---

## UC06 - Verificar Permissao

### Descricao
Sistema valida se usuario tem permissao para acessar recurso ou executar acao.

### Atores
- Sistema (Middleware de Autorizacao)
- Usuario Autenticado

### Pre-condicoes
- Usuario autenticado com token valido
- Requisicao para recurso protegido

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Envia requisicao para recurso | - |
| 2 | - | Middleware extrai user_id do token |
| 3 | - | Identifica competencia do recurso |
| 4 | - | Busca perfil do usuario naquela competencia |
| 5 | - | Verifica se perfil possui permissao necessaria |
| 6 | - | Permissao concedida: prossegue com requisicao |
| 7 | - | Retorna dados/executa acao |

### Estrutura de Verificacao

```
Requisicao: POST /api/v1/atos
Recurso: Atos
Acao: Criar (Lavrar)
Competencia: Notas (extraida do livro_id)

Verificacao:
1. Usuario tem perfil na competencia Notas? SIM
2. Perfil: Escrevente
3. Escrevente tem permissao "atos.lavrar"? SIM
4. Acesso PERMITIDO
```

### Cache de Permissoes

| Campo | TTL | Descricao |
|-------|-----|-----------|
| user_permissions | 5 min | Permissoes consolidadas do usuario |
| role_permissions | 1 hora | Permissoes de cada perfil |

### Fluxos Alternativos

**FA01 - Permissao Global**
- **Condicao:** Acao nao e especifica de competencia
- **Acao:** Sistema verifica se usuario tem permissao em qualquer competencia

**FA02 - Administrador**
- **Condicao:** Usuario e Administrador
- **Acao:** Sistema concede acesso (bypass de verificacao detalhada)

### Excecoes

**EX01 - Sem Perfil na Competencia**
- **Condicao:** Usuario nao tem perfil na competencia do recurso
- **Acao:** Sistema retorna 403 "Acesso negado a esta competencia"

**EX02 - Permissao Insuficiente**
- **Condicao:** Perfil nao tem permissao para acao
- **Acao:** Sistema retorna 403 "Voce nao tem permissao para esta acao"

**EX03 - Competencia Invalida**
- **Condicao:** Recurso com competencia desconhecida
- **Acao:** Sistema retorna 400 "Competencia invalida"

### Pos-condicoes
- Acesso concedido ou negado
- Log de acesso registrado (se negado)

### Regras de Negocio Aplicaveis
- RN-003.1: Verificacao por competencia
- RN-003.3: Cache de permissoes para performance

---

## UC07 - Listar Permissoes do Usuario

### Descricao
Usuario visualiza suas permissoes efetivas em cada competencia.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario logado no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Meu Perfil > Permissoes" | - |
| 2 | - | Carrega permissoes do usuario |
| 3 | - | Agrupa por competencia |
| 4 | - | Exibe visao consolidada |

### Estrutura de Exibicao

```
Minhas Permissoes

NOTAS (Perfil: Escrevente)
[x] Visualizar Livros
[x] Criar Atos
[x] Editar Atos (proprios)
[ ] Cancelar Atos
[x] Upload de Documentos

CIVIL (Perfil: Consulta)
[x] Visualizar Livros
[ ] Criar Atos
[ ] Editar Atos
[ ] Cancelar Atos
[x] Download de Documentos

RTD
(Sem acesso)
```

### Fluxos Alternativos

**FA01 - Exportar Permissoes**
- **Condicao:** Usuario clica em "Exportar"
- **Acao:** Sistema gera PDF com permissoes detalhadas

### Excecoes

Nenhuma

### Pos-condicoes
- Nenhuma alteracao no sistema

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## Matriz de Permissoes por Perfil Padrao

| Permissao | Admin | Escrevente | Atendente | Consulta | Financeiro |
|-----------|-------|------------|-----------|----------|------------|
| livros.visualizar | X | X | X | X | - |
| livros.criar | X | X | - | - | - |
| livros.editar | X | X | - | - | - |
| atos.visualizar | X | X | X | X | - |
| atos.lavrar | X | X | - | - | - |
| atos.editar | X | X | - | - | - |
| atos.cancelar | X | - | - | - | - |
| documentos.visualizar | X | X | X | X | - |
| documentos.upload | X | X | X | - | - |
| documentos.download | X | X | X | X | - |
| usuarios.visualizar | X | - | - | - | - |
| usuarios.criar | X | - | - | - | - |
| usuarios.editar | X | - | - | - | - |
| config.visualizar | X | - | - | - | - |
| config.editar | X | - | - | - | - |
| relatorios.visualizar | X | X | X | X | X |
| relatorios.exportar | X | X | - | - | X |
| financeiro.visualizar | X | - | - | - | X |
| financeiro.criar | X | - | - | - | X |
| financeiro.faturar | X | - | - | - | X |

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | - | - | CN01-CN05 |
| UC02 | RN-003.1, RN-003.2 | UC01 | CN06-CN15 |
| UC03 | RN-003.3 | UC02 | CN16-CN25 |
| UC04 | - | UC02 | CN26-CN30 |
| UC05 | RN-003.1, RN-003.2 | UC02 | CN31-CN45 |
| UC06 | RN-003.1, RN-003.3 | UC05 | CN46-CN60 |
| UC07 | - | UC05 | CN61-CN65 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
