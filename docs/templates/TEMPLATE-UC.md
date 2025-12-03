# Casos de Uso - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar [Entidade] | [Descricao breve] |
| UC02 | Criar [Entidade] | [Descricao breve] |
| UC03 | Editar [Entidade] | [Descricao breve] |
| UC04 | Visualizar [Entidade] | [Descricao breve] |
| UC05 | Inativar/Excluir [Entidade] | [Descricao breve] |

---

## UC01 - Listar [Entidade]

### Descricao
[Descricao do caso de uso]

### Atores
- Usuario autenticado
- [Outros atores]

### Pre-condicoes
- Usuario logado no sistema
- Usuario com permissao de visualizacao
- [Outras pre-condicoes]

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa a tela de listagem | - |
| 2 | - | Carrega lista paginada |
| 3 | - | Exibe lista com colunas: [col1], [col2], [col3] |
| 4 | Pode filtrar/buscar | Aplica filtros e atualiza lista |

### Fluxos Alternativos

**FA01 - Lista Vazia**
- **Condicao:** Nao existem registros
- **Acao:** Sistema exibe mensagem "Nenhum registro encontrado"

**FA02 - Filtro Aplicado**
- **Condicao:** Usuario aplica filtro
- **Acao:** Sistema filtra lista e exibe resultados

### Excecoes

**EX01 - Erro de Conexao**
- **Condicao:** Falha na comunicacao com servidor
- **Acao:** Sistema exibe mensagem de erro e botao "Tentar novamente"

### Pos-condicoes
- Lista exibida com dados atualizados

### Regras de Negocio Aplicaveis
- RN01, RN02

---

## UC02 - Criar [Entidade]

### Descricao
[Descricao do caso de uso]

### Atores
- Usuario autenticado com permissao de criacao

### Pre-condicoes
- Usuario logado no sistema
- Usuario com permissao de criacao
- [Outras pre-condicoes]

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Novo" | - |
| 2 | - | Exibe formulario de criacao |
| 3 | Preenche campos obrigatorios | - |
| 4 | Clica em "Salvar" | - |
| 5 | - | Valida dados |
| 6 | - | Salva registro |
| 7 | - | Exibe mensagem de sucesso |
| 8 | - | Redireciona para listagem |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| [Campo 1] | Texto | Sim | Max 200 caracteres |
| [Campo 2] | Email | Sim | Formato email valido |
| [Campo 3] | Select | Nao | - |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Usuario clica em "Cancelar"
- **Acao:** Sistema descarta alteracoes e retorna a listagem

**FA02 - Salvar e Criar Outro**
- **Condicao:** Usuario clica em "Salvar e Criar Outro"
- **Acao:** Sistema salva e limpa formulario para nova criacao

### Excecoes

**EX01 - Validacao Falhou**
- **Condicao:** Campos invalidos
- **Acao:** Sistema destaca campos com erro e exibe mensagens

**EX02 - Registro Duplicado**
- **Condicao:** Ja existe registro com mesmos dados unicos
- **Acao:** Sistema exibe mensagem "Ja existe [entidade] com este [campo]"

### Pos-condicoes
- Novo registro criado no banco de dados
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN01, RN03, RN04

---

## UC03 - Editar [Entidade]

### Descricao
[Descricao do caso de uso]

### Atores
- Usuario autenticado com permissao de edicao

### Pre-condicoes
- Usuario logado no sistema
- Usuario com permissao de edicao
- Registro existe no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona registro para editar | - |
| 2 | - | Carrega dados do registro |
| 3 | - | Exibe formulario preenchido |
| 4 | Altera campos desejados | - |
| 5 | Clica em "Salvar" | - |
| 6 | - | Valida dados |
| 7 | - | Atualiza registro |
| 8 | - | Exibe mensagem de sucesso |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Usuario clica em "Cancelar"
- **Acao:** Sistema descarta alteracoes e retorna a listagem

### Excecoes

**EX01 - Registro Nao Encontrado**
- **Condicao:** Registro foi excluido por outro usuario
- **Acao:** Sistema exibe mensagem e redireciona para listagem

**EX02 - Conflito de Edicao**
- **Condicao:** Registro foi alterado por outro usuario
- **Acao:** Sistema exibe mensagem de conflito

### Pos-condicoes
- Registro atualizado no banco de dados
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN01, RN03, RN05

---

## UC04 - Visualizar [Entidade]

### Descricao
[Descricao do caso de uso]

### Atores
- Usuario autenticado

### Pre-condicoes
- Usuario logado no sistema
- Usuario com permissao de visualizacao
- Registro existe no sistema

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona registro para visualizar | - |
| 2 | - | Carrega dados do registro |
| 3 | - | Exibe tela de detalhes (somente leitura) |

### Informacoes Exibidas

| Campo | Descricao |
|-------|-----------|
| [Campo 1] | [Descricao] |
| [Campo 2] | [Descricao] |
| Data Criacao | Data e hora de criacao |
| Criado Por | Usuario que criou |
| Data Alteracao | Ultima alteracao |
| Alterado Por | Usuario que alterou |

### Fluxos Alternativos

**FA01 - Editar a Partir da Visualizacao**
- **Condicao:** Usuario clica em "Editar"
- **Acao:** Sistema redireciona para UC03

### Excecoes

**EX01 - Registro Nao Encontrado**
- **Condicao:** Registro foi excluido
- **Acao:** Sistema exibe mensagem e redireciona para listagem

### Pos-condicoes
- Nenhuma alteracao no sistema

### Regras de Negocio Aplicaveis
- RN01

---

## UC05 - Inativar/Excluir [Entidade]

### Descricao
[Descricao do caso de uso - definir se e inativacao logica ou exclusao fisica]

### Atores
- Usuario autenticado com permissao de exclusao

### Pre-condicoes
- Usuario logado no sistema
- Usuario com permissao de exclusao
- Registro existe no sistema
- Registro nao possui dependencias ativas (se aplicavel)

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona registro para excluir | - |
| 2 | - | Exibe dialogo de confirmacao |
| 3 | Confirma exclusao | - |
| 4 | - | [Inativa/Exclui] registro |
| 5 | - | Exibe mensagem de sucesso |
| 6 | - | Atualiza listagem |

### Fluxos Alternativos

**FA01 - Cancelar Exclusao**
- **Condicao:** Usuario cancela no dialogo
- **Acao:** Sistema fecha dialogo e mantem registro

### Excecoes

**EX01 - Registro com Dependencias**
- **Condicao:** Registro possui dados dependentes
- **Acao:** Sistema exibe mensagem "[Entidade] possui [dependencias] vinculadas"

**EX02 - Registro Ja Inativo**
- **Condicao:** Registro ja foi inativado
- **Acao:** Sistema exibe mensagem informativa

### Pos-condicoes
- Registro [inativado/excluido] no banco de dados
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN01, RN06

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versao inicial |
