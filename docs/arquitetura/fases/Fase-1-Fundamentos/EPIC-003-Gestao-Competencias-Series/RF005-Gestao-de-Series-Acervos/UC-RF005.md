# Casos de Uso - RF005

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF005 - Gestao de Series (Acervos)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Series | Usuario visualiza series da competencia |
| UC02 | Criar Serie | Admin cria nova serie (acervo) |
| UC03 | Editar Serie | Admin modifica dados da serie |
| UC04 | Ativar/Desativar Serie | Admin altera status da serie |
| UC05 | Transferir Livros entre Series | Admin move livros de uma serie para outra |
| UC06 | Selecionar Serie de Trabalho | Usuario escolhe serie para operacoes |

---

## UC01 - Listar Series

### Descricao
Usuario visualiza lista de series (acervos) disponoveis na competencia selecionada.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario logado com acesso a competencia
- Competencia selecionada

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa menu "Series" ou seletor de series | - |
| 2 | - | Carrega series da competencia |
| 3 | - | Exibe lista com indicadores |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Codigo | Codigo unico da serie |
| Nome | Nome da serie |
| Descricao | Descricao do acervo |
| Tipo | Sede, Distrito, Arquivo, etc. |
| Livros | Quantidade de livros |
| Ultimo Ato | Data do ultimo ato |
| Status | Ativo/Inativo |

### Tipos de Series Comuns

| Tipo | Descricao | Exemplo |
|------|-----------|---------|
| SEDE | Acervo principal do cartorio | Serie Principal |
| DISTRITO | Acervo de distrito anexado | Distrito de Vila Nova |
| ARQUIVO | Livros arquivados/findos | Arquivo Morto |
| INCORPORADO | Acervo de cartorio extinto | Ex-2o Oficio |
| ESPECIAL | Series especiais | Livro Especial de Vistos |

### Indicadores Visuais

| Indicador | Condicao | Visual |
|-----------|----------|--------|
| Padrao | Serie marcada como default | Estrela dourada |
| Ativa | Status ativo | Badge verde |
| Inativa | Status inativo | Badge cinza |
| Alerta | Livro proximo de encerrar | Badge amarelo |

### Fluxos Alternativos

**FA01 - Sem Series**
- **Condicao:** Competencia sem series cadastradas
- **Acao:** Sistema exibe wizard para criar primeira serie

**FA02 - Buscar Serie**
- **Condicao:** Usuario digita no campo de busca
- **Acao:** Sistema filtra por codigo ou nome

### Excecoes

**EX01 - Sem Acesso a Competencia**
- **Condicao:** Usuario sem permissao na competencia
- **Acao:** Sistema redireciona com mensagem

### Pos-condicoes
- Lista exibida

### Regras de Negocio Aplicaveis
- RN-005.1: Series isoladas por competencia

---

## UC02 - Criar Serie

### Descricao
Administrador cria nova serie (acervo) para organizar livros da competencia.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de gestao de series
- Competencia existe e esta ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Nova Serie" | - |
| 2 | - | Exibe formulario de criacao |
| 3 | Preenche codigo unico | - |
| 4 | Preenche nome e descricao | - |
| 5 | Seleciona tipo de serie | - |
| 6 | Define se e serie padrao | - |
| 7 | Clica em "Salvar" | - |
| 8 | - | Valida unicidade do codigo |
| 9 | - | Cria serie |
| 10 | - | Exibe mensagem de sucesso |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Codigo | Texto | Sim | Max 20 caracteres, unico na competencia |
| Nome | Texto | Sim | Max 100 caracteres |
| Descricao | Textarea | Nao | Max 500 caracteres |
| Tipo | Select | Sim | SEDE, DISTRITO, ARQUIVO, INCORPORADO, ESPECIAL |
| Serie Padrao | Checkbox | Nao | Se marcado, desmarca anterior |
| Cor | Color Picker | Nao | Cor para identificacao visual |
| Responsavel | Select | Nao | Usuario responsavel |
| Observacoes | Textarea | Nao | Max 500 caracteres |

### Campos Especificos por Tipo

#### DISTRITO

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Nome do Distrito | Texto | Sim |
| Data Anexacao | Date | Nao |
| Portaria/Decreto | Texto | Nao |

#### INCORPORADO

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Cartorio Origem | Texto | Sim |
| CNS Origem | Texto | Nao |
| Data Incorporacao | Date | Sim |
| Motivo | Textarea | Nao |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin clica em "Cancelar"
- **Acao:** Sistema descarta dados

**FA02 - Marcar como Padrao**
- **Condicao:** Admin marca "Serie Padrao"
- **Acao:** Sistema desmarca serie padrao anterior

### Excecoes

**EX01 - Codigo Duplicado**
- **Condicao:** Ja existe serie com mesmo codigo
- **Acao:** Sistema exibe "Codigo ja utilizado nesta competencia"

**EX02 - Codigo Invalido**
- **Condicao:** Codigo contem caracteres especiais
- **Acao:** Sistema exibe erro de validacao

### Pos-condicoes
- Serie criada e ativa
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-005.1: Codigo unico por competencia
- RN-005.2: Apenas uma serie padrao por competencia

---

## UC03 - Editar Serie

### Descricao
Administrador modifica dados de uma serie existente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de gestao de series
- Serie existe na competencia

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona serie e clica em "Editar" | - |
| 2 | - | Carrega dados da serie |
| 3 | - | Exibe formulario preenchido |
| 4 | Modifica campos desejados | - |
| 5 | Clica em "Salvar" | - |
| 6 | - | Valida dados |
| 7 | - | Atualiza serie |
| 8 | - | Exibe mensagem de sucesso |

### Campos Editaveis

| Campo | Editavel | Observacao |
|-------|----------|------------|
| Codigo | Nao | Codigo e imutavel apos criacao |
| Nome | Sim | - |
| Descricao | Sim | - |
| Tipo | Limitado | Apenas entre tipos compativeis |
| Serie Padrao | Sim | - |
| Cor | Sim | - |
| Responsavel | Sim | - |
| Campos Especificos | Sim | - |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela edicao
- **Acao:** Sistema descarta alteracoes

### Excecoes

**EX01 - Serie Nao Encontrada**
- **Condicao:** Serie excluida por outro usuario
- **Acao:** Sistema exibe erro e atualiza lista

### Pos-condicoes
- Serie atualizada
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-005.1: Codigo imutavel

---

## UC04 - Ativar/Desativar Serie

### Descricao
Administrador altera status de uma serie, podendo desativa-la temporariamente.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de gestao de series
- Serie existe na competencia
- Se desativar: nao e a unica serie ativa

### Fluxo Principal - Desativar

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona serie ativa | - |
| 2 | Clica em "Desativar" | - |
| 3 | - | Verifica se ha livros abertos |
| 4 | - | Exibe confirmacao com impacto |
| 5 | Confirma desativacao | - |
| 6 | - | Altera status para INATIVO |
| 7 | - | Exibe mensagem de sucesso |

### Fluxo Principal - Ativar

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Seleciona serie inativa | - |
| 2 | Clica em "Ativar" | - |
| 3 | - | Altera status para ATIVO |
| 4 | - | Exibe mensagem de sucesso |

### Impacto da Desativacao

| Item | Comportamento |
|------|---------------|
| Novos livros | Bloqueados nesta serie |
| Novos atos | Bloqueados em livros desta serie |
| Consulta | Permitida |
| Relatorios | Serie aparece mas identificada como inativa |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela confirmacao
- **Acao:** Sistema mantem status atual

**FA02 - Serie Padrao**
- **Condicao:** Serie a desativar e a padrao
- **Acao:** Sistema solicita selecao de nova serie padrao

### Excecoes

**EX01 - Livros Abertos**
- **Condicao:** Serie possui livros com status ABERTO
- **Acao:** Sistema alerta e solicita encerramento ou transferencia

**EX02 - Unica Serie**
- **Condicao:** E a unica serie ativa da competencia
- **Acao:** Sistema bloqueia "Competencia deve ter ao menos uma serie ativa"

### Pos-condicoes
- Status alterado
- Log de auditoria registrado

### Regras de Negocio Aplicaveis
- RN-005.3: Pelo menos uma serie ativa por competencia

---

## UC05 - Transferir Livros entre Series

### Descricao
Administrador move livros de uma serie para outra (ex: incorporacao de acervo, reorganizacao).

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de gestao de series
- Serie origem e destino existem
- Serie destino esta ativa

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa "Series > Transferencia" | - |
| 2 | - | Exibe tela de transferencia |
| 3 | Seleciona serie de origem | - |
| 4 | - | Lista livros da serie origem |
| 5 | Seleciona livros para transferir | - |
| 6 | Seleciona serie de destino | - |
| 7 | Informa motivo da transferencia | - |
| 8 | Clica em "Transferir" | - |
| 9 | - | Exibe resumo e solicita confirmacao |
| 10 | Confirma transferencia | - |
| 11 | - | Move livros para nova serie |
| 12 | - | Registra historico de transferencia |
| 13 | - | Exibe mensagem de sucesso |

### Campos do Formulario

| Campo | Tipo | Obrigatorio |
|-------|------|-------------|
| Serie Origem | Select | Sim |
| Livros | Multi-select | Sim |
| Serie Destino | Select | Sim |
| Motivo | Textarea | Sim |
| Manter Numeracao | Checkbox | Nao |
| Observacoes | Textarea | Nao |

### Opcoes de Transferencia

| Opcao | Descricao |
|-------|-----------|
| Manter Numeracao | Livros mantem numero original |
| Renumerar | Sistema atribui novos numeros na serie destino |
| Prefixar | Adiciona prefixo indicando origem |

### Fluxos Alternativos

**FA01 - Transferir Todos**
- **Condicao:** Admin clica em "Selecionar Todos"
- **Acao:** Sistema seleciona todos os livros da origem

**FA02 - Desfazer Transferencia**
- **Condicao:** Erro identificado apos transferencia
- **Acao:** Admin pode reverter em ate 24 horas

### Excecoes

**EX01 - Livro Aberto com Atos Pendentes**
- **Condicao:** Livro possui atos em rascunho
- **Acao:** Sistema alerta que atos serao movidos junto

**EX02 - Serie Destino Inativa**
- **Condicao:** Serie destino esta inativa
- **Acao:** Sistema bloqueia transferencia

**EX03 - Conflito de Numeracao**
- **Condicao:** Numero do livro ja existe no destino
- **Acao:** Sistema exige renumeracao ou prefixo

### Pos-condicoes
- Livros movidos para nova serie
- Historico de transferencia registrado
- Log de auditoria detalhado

### Regras de Negocio Aplicaveis
- RN-005.4: Transferencias devem manter rastreabilidade

---

## UC06 - Selecionar Serie de Trabalho

### Descricao
Usuario seleciona serie para realizar operacoes (criar livros, lavrar atos).

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario com acesso a competencia
- Competencia possui series ativas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia operacao (criar livro, novo ato) | - |
| 2 | - | Verifica se competencia tem multiplas series |
| 3 | - | Exibe seletor de series |
| 4 | Seleciona serie desejada | - |
| 5 | - | Define contexto de trabalho |
| 6 | - | Prossegue com operacao |

### Comportamento do Seletor

| Situacao | Comportamento |
|----------|---------------|
| Serie unica | Seletor nao aparece, usa serie automaticamente |
| Multiplas series | Exibe seletor com serie padrao pre-selecionada |
| Serie recente | Lembra ultima serie usada pelo usuario |

### Exibicao do Seletor

```
Selecione a Serie:
( ) SEDE - Serie Principal [PADRAO]
( ) DIST-01 - Distrito de Vila Nova
( ) ARQ - Arquivo Historico

[ ] Lembrar minha escolha
```

### Fluxos Alternativos

**FA01 - Lembrar Escolha**
- **Condicao:** Usuario marca "Lembrar minha escolha"
- **Acao:** Sistema usa esta serie automaticamente

**FA02 - Serie Padrao**
- **Condicao:** Usuario nao faz selecao explicita
- **Acao:** Sistema usa serie padrao da competencia

### Excecoes

**EX01 - Sem Series Ativas**
- **Condicao:** Todas as series estao inativas
- **Acao:** Sistema bloqueia operacao e alerta admin

### Pos-condicoes
- Serie de trabalho definida
- Operacao prossegue no contexto da serie

### Regras de Negocio Aplicaveis
- RN-005.2: Serie padrao usada quando nao especificada

---

## Diagrama de Organizacao

```
Competencia: NOTAS
│
├── Serie: SEDE (Padrao)
│   ├── Livro de Notas 001
│   ├── Livro de Notas 002
│   └── Livro de Procuracoes 001
│
├── Serie: DIST-VILA-NOVA
│   ├── Livro de Notas 001 (Distrito)
│   └── Livro de Procuracoes 001 (Distrito)
│
└── Serie: ARQUIVO
    ├── Livro de Notas 1950-1960
    └── Livro de Notas 1961-1970

Competencia: CIVIL
│
├── Serie: SEDE
│   ├── Livro A (Nascimentos)
│   ├── Livro B (Casamentos)
│   └── Livro C (Obitos)
│
└── Serie: INCORPORADO-2OFICIO
    ├── Livro A (Ex-2o Oficio)
    └── Livro B (Ex-2o Oficio)
```

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-005.1 | - | CN01-CN08 |
| UC02 | RN-005.1, RN-005.2 | - | CN09-CN20 |
| UC03 | RN-005.1 | UC02 | CN21-CN28 |
| UC04 | RN-005.3 | UC02 | CN29-CN38 |
| UC05 | RN-005.4 | UC02 | CN39-CN50 |
| UC06 | RN-005.2 | UC02 | CN51-CN58 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
