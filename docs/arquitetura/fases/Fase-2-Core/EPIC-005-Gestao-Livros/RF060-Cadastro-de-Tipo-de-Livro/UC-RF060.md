# Casos de Uso - RF060

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Tipos de Livro | Admin visualiza tipos cadastrados por competencia |
| UC02 | Criar Tipo de Livro | Admin cadastra novo tipo de livro |
| UC03 | Editar Tipo de Livro | Admin modifica configuracoes do tipo |
| UC04 | Ativar/Desativar Tipo | Admin altera status do tipo de livro |
| UC05 | Configurar Regras do Tipo | Admin define regras especificas |

---

## UC01 - Listar Tipos de Livro

### Descricao
Administrador visualiza lista de tipos de livro cadastrados para uma competencia especifica.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario logado com permissao de configuracao
- Competencia selecionada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Configuracoes > Tipos de Livro" | - |
| 2 | Seleciona competencia | - |
| 3 | - | Carrega tipos da competencia |
| 4 | - | Exibe lista com indicadores |

### Tipos de Livro por Competencia

#### Registro Civil (CIVIL)

| Codigo | Nome | Descricao |
|--------|------|-----------|
| A | Livro A | Nascimentos |
| B | Livro B | Casamentos |
| B-AUX | Livro B Auxiliar | Proclamas |
| C | Livro C | Obitos |
| C-AUX | Livro C Auxiliar | Natimortos |
| D | Livro D | Registro Civil Diverso |
| E | Livro E | Emancipacoes, Interdicoes |

#### Tabelionato de Notas (NOTAS)

| Codigo | Nome | Descricao |
|--------|------|-----------|
| NOTAS | Livro de Notas | Escrituras publicas |
| PROC | Procuracoes | Procuracoes publicas |
| TEST | Testamentos | Testamentos publicos |
| ATA | Atas Notariais | Atas e constatacoes |

#### Registro de Imoveis (IMOVEIS)

| Codigo | Nome | Descricao |
|--------|------|-----------|
| 2 | Livro 2 | Registro Geral |
| 3 | Livro 3 | Registro Auxiliar |
| 4 | Livro 4 | Indicador Real |
| 5 | Livro 5 | Indicador Pessoal |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Codigo | Codigo identificador |
| Nome | Nome do tipo de livro |
| Descricao | Descricao do tipo |
| Prefixo | Prefixo para numeracao |
| Livros | Quantidade de livros deste tipo |
| Status | Ativo/Inativo |

### Fluxos Alternativos

**FA01 - Filtrar por Status**
- **Condicao:** Admin filtra por ativos/inativos
- **Acao:** Sistema aplica filtro

### Excecoes

**EX01 - Sem Tipos Cadastrados**
- **Condicao:** Competencia sem tipos
- **Acao:** Sistema sugere importar tipos padrao

### Pos-condicoes
- Lista exibida

### Regras de Negocio Aplicaveis
- RN-060.1: Tipos de livro por competencia

---

## UC02 - Criar Tipo de Livro

### Descricao
Administrador cadastra novo tipo de livro para uma competencia.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de configuracao
- Competencia selecionada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Novo Tipo de Livro" | - |
| 2 | - | Exibe formulario de criacao |
| 3 | Preenche codigo do tipo | - |
| 4 | Preenche nome e descricao | - |
| 5 | Define prefixo para numeracao | - |
| 6 | Configura regras de paginacao | - |
| 7 | Clica em "Salvar" | - |
| 8 | - | Valida unicidade do codigo |
| 9 | - | Cria tipo de livro |
| 10 | - | Exibe mensagem de sucesso |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Codigo | Texto | Sim | Max 10 caracteres, unico por competencia |
| Nome | Texto | Sim | Max 100 caracteres |
| Descricao | Textarea | Nao | Max 500 caracteres |
| Prefixo | Texto | Nao | Max 20 caracteres |
| Sufixo | Texto | Nao | Max 20 caracteres |
| Paginacao | Select | Sim | SIMPLES, FRENTE_VERSO |
| Folhas por Livro | Numero | Nao | Default: sem limite |
| Permite Sublivros | Checkbox | Nao | Default: Nao |
| Cor Identificacao | Color | Nao | Para visual na interface |

### Modos de Paginacao

| Modo | Descricao |
|------|-----------|
| SIMPLES | Uma pagina por folha |
| FRENTE_VERSO | Duas paginas por folha (frente e verso) |

### Fluxos Alternativos

**FA01 - Importar Tipo Padrao**
- **Condicao:** Admin clica em "Importar Padrao"
- **Acao:** Sistema lista tipos padrao do CNJ para a competencia

**FA02 - Cancelar**
- **Condicao:** Admin cancela
- **Acao:** Sistema descarta dados

### Excecoes

**EX01 - Codigo Duplicado**
- **Condicao:** Codigo ja existe na competencia
- **Acao:** Sistema exibe erro "Codigo ja utilizado"

### Pos-condicoes
- Tipo de livro criado
- Disponivel para abertura de livros

### Regras de Negocio Aplicaveis
- RN-060.2: Codigo unico por competencia
- RN-060.3: Prefixo opcional

---

## UC03 - Editar Tipo de Livro

### Descricao
Administrador modifica configuracoes de um tipo de livro existente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Tipo de livro existe
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona tipo e clica em "Editar" | - |
| 2 | - | Carrega dados do tipo |
| 3 | - | Exibe formulario preenchido |
| 4 | Modifica campos desejados | - |
| 5 | Clica em "Salvar" | - |
| 6 | - | Valida alteracoes |
| 7 | - | Atualiza tipo de livro |
| 8 | - | Exibe mensagem de sucesso |

### Campos Editaveis

| Campo | Editavel | Observacao |
|-------|----------|------------|
| Codigo | Nao | Imutavel apos criacao |
| Nome | Sim | - |
| Descricao | Sim | - |
| Prefixo/Sufixo | Limitado | Apenas se nao ha livros |
| Paginacao | Nao | Imutavel se ha livros |
| Folhas por Livro | Sim | Aplica-se a novos livros |
| Cor | Sim | - |

### Fluxos Alternativos

**FA01 - Alteracao Restrita**
- **Condicao:** Tipo possui livros criados
- **Acao:** Sistema bloqueia campos criticos

### Excecoes

**EX01 - Tipo em Uso**
- **Condicao:** Alteracao afetaria livros existentes
- **Acao:** Sistema alerta e bloqueia campos

### Pos-condicoes
- Tipo atualizado
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-060.4: Restricoes de edicao

---

## UC04 - Ativar/Desativar Tipo

### Descricao
Administrador altera status de um tipo de livro.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Tipo de livro existe
- Usuario com permissao de configuracao

### Fluxo Principal - Desativar

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona tipo ativo | - |
| 2 | Clica em "Desativar" | - |
| 3 | - | Verifica livros abertos deste tipo |
| 4 | - | Exibe confirmacao |
| 5 | Confirma desativacao | - |
| 6 | - | Altera status para INATIVO |
| 7 | - | Exibe mensagem de sucesso |

### Impacto da Desativacao

| Item | Comportamento |
|------|---------------|
| Novos livros | Bloqueados para este tipo |
| Livros existentes | Funcionam normalmente |
| Selecao em formularios | Tipo nao aparece |

### Fluxos Alternativos

**FA01 - Ativar**
- **Condicao:** Tipo esta inativo
- **Acao:** Sistema reativa tipo

### Excecoes

**EX01 - Livros Abertos**
- **Condicao:** Tipo possui livros com status ABERTO
- **Acao:** Sistema alerta mas permite desativar

### Pos-condicoes
- Status alterado
- Log registrado

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC05 - Configurar Regras do Tipo

### Descricao
Administrador define regras especificas para um tipo de livro.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Tipo de livro existe
- Usuario com permissao de configuracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona tipo e clica em "Regras" | - |
| 2 | - | Exibe configuracao de regras |
| 3 | Configura regras desejadas | - |
| 4 | Clica em "Salvar" | - |
| 5 | - | Valida e salva regras |

### Regras Configuraveis

| Regra | Tipo | Descricao |
|-------|------|-----------|
| Limite de Folhas | Numero | Maximo de folhas por livro |
| Limite de Paginas | Numero | Maximo de paginas por livro |
| Ordem Obrigatoria | Checkbox | Exige sequencia sem lacunas |
| Validar Digitalizacao | Checkbox | Exige imagem antes de fechar |
| Termo Automatico | Checkbox | Gera termo de abertura automatico |
| Modelo de Termo | Select | Template do termo de abertura |
| Campos Obrigatorios | Multi-select | Metadados obrigatorios |

### Templates de Termo

| Template | Descricao |
|----------|-----------|
| PADRAO_CNJ | Modelo conforme normas do CNJ |
| PERSONALIZADO | Modelo customizado pelo cartorio |
| SIMPLES | Modelo minimo |

### Fluxos Alternativos

**FA01 - Herdar da Competencia**
- **Condicao:** Admin marca "Herdar configuracoes"
- **Acao:** Tipo usa configuracoes da competencia

### Excecoes

Nenhuma

### Pos-condicoes
- Regras salvas
- Aplicam-se a novos livros

### Regras de Negocio Aplicaveis
- RN-060.4: Regras especificas por tipo

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-060.1 | - | CN01-CN05 |
| UC02 | RN-060.2, RN-060.3 | - | CN06-CN15 |
| UC03 | RN-060.4 | UC02 | CN16-CN22 |
| UC04 | - | UC02 | CN23-CN28 |
| UC05 | RN-060.4 | UC02 | CN29-CN35 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
