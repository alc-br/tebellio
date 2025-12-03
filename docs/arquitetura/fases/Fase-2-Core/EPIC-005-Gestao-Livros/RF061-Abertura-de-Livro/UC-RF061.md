# Casos de Uso - RF061

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF061 - Abertura de Livro
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Listar Livros | Usuario visualiza livros da competencia/serie |
| UC02 | Abrir Novo Livro | Admin cria novo livro com configuracoes |
| UC03 | Visualizar Livro | Usuario visualiza detalhes do livro |
| UC04 | Editar Livro | Admin modifica dados do livro |
| UC05 | Definir Paginacao | Admin configura modo de paginacao |

---

## UC01 - Listar Livros

### Descricao
Usuario visualiza lista de livros da competencia e serie selecionadas.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario com acesso a competencia
- Competencia e serie selecionadas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Acessa menu "Livros" | - |
| 2 | - | Carrega livros da competencia/serie |
| 3 | - | Exibe lista com status e indicadores |
| 4 | Pode filtrar por tipo/status | Sistema aplica filtros |

### Campos da Listagem

| Campo | Descricao |
|-------|-----------|
| Numero | Numero do livro |
| Tipo | Tipo de livro (Livro A, B, etc) |
| Serie | Serie a que pertence |
| Status | ABERTO, FECHADO, ARQUIVADO |
| Folhas | Total de folhas / Limite |
| Paginas | Total de paginas utilizadas |
| Primeiro Ato | Data do primeiro ato |
| Ultimo Ato | Data do ultimo ato |
| Data Abertura | Data de abertura do livro |

### Status do Livro

| Status | Descricao | Icone |
|--------|-----------|-------|
| ABERTO | Aceita novos atos | Verde |
| FECHADO | Encerrado, sem novos atos | Amarelo |
| ARQUIVADO | Arquivo historico | Cinza |

### Indicadores Visuais

| Indicador | Condicao | Visual |
|-----------|----------|--------|
| Proximo do Limite | > 90% folhas | Badge amarelo |
| Livro Corrente | Ultimo aberto | Destaque |
| Pendencias | Atos sem digitalizacao | Alerta |

### Fluxos Alternativos

**FA01 - Buscar Livro**
- **Condicao:** Usuario digita numero
- **Acao:** Sistema localiza livro especifico

**FA02 - Ordenar**
- **Condicao:** Usuario clica em coluna
- **Acao:** Sistema ordena por coluna

### Excecoes

**EX01 - Sem Livros**
- **Condicao:** Serie sem livros cadastrados
- **Acao:** Sistema exibe mensagem e botao "Abrir Primeiro Livro"

### Pos-condicoes
- Lista exibida

### Regras de Negocio Aplicaveis
- RN-061.1: Livros vinculados a serie

---

## UC02 - Abrir Novo Livro

### Descricao
Administrador abre novo livro com vinculacao a serie, numeracao e configuracao de paginacao.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de abertura de livros
- Competencia e serie selecionadas
- Tipo de livro cadastrado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica em "Abrir Novo Livro" | - |
| 2 | - | Exibe formulario de abertura |
| 3 | Seleciona tipo de livro | - |
| 4 | - | Sugere proximo numero |
| 5 | Confirma ou altera numero | - |
| 6 | Seleciona serie (se multiplas) | - |
| 7 | Define modo de paginacao | - |
| 8 | Define limite de folhas (opcional) | - |
| 9 | Clica em "Abrir Livro" | - |
| 10 | - | Valida numeracao sequencial |
| 11 | - | Cria livro com status ABERTO |
| 12 | - | Inicia geracao de Termo de Abertura |
| 13 | - | Exibe mensagem de sucesso |

### Campos do Formulario

| Campo | Tipo | Obrigatorio | Validacao |
|-------|------|-------------|-----------|
| Tipo de Livro | Select | Sim | Tipos ativos da competencia |
| Numero | Numero | Sim | Sequencial, maior que ultimo |
| Serie | Select | Sim | Series ativas |
| Paginacao | Select | Sim | SIMPLES, FRENTE_VERSO |
| Limite Folhas | Numero | Nao | Min 1, Max conforme tipo |
| Observacoes | Textarea | Nao | Max 500 caracteres |

### Numeracao Automatica

```
Tipo: Livro A (Nascimentos)
Serie: SEDE
Ultimo Livro: A-025

Sugestao: A-026
```

### Fluxos Alternativos

**FA01 - Numeracao Manual**
- **Condicao:** Admin altera numero sugerido
- **Acao:** Sistema valida se maior que ultimo

**FA02 - Primeiro Livro**
- **Condicao:** Nao existe livro anterior do tipo/serie
- **Acao:** Sistema sugere numero 001

**FA03 - Abrir sem Termo**
- **Condicao:** Configuracao permite abertura sem termo
- **Acao:** Sistema cria livro, termo fica pendente

### Excecoes

**EX01 - Numero Duplicado**
- **Condicao:** Numero ja existe na serie
- **Acao:** Sistema exibe erro "Numero ja utilizado"

**EX02 - Numero Fora de Sequencia**
- **Condicao:** Numero menor que ultimo
- **Acao:** Sistema exibe alerta, solicita confirmacao

**EX03 - Livro Anterior Aberto**
- **Condicao:** Ultimo livro do tipo ainda aberto
- **Acao:** Sistema alerta "Feche o livro anterior antes de abrir novo"

### Pos-condicoes
- Livro criado com status ABERTO
- Termo de Abertura gerado (ou pendente)
- Pronto para receber atos

### Regras de Negocio Aplicaveis
- RN-061.1: Vinculacao obrigatoria a serie
- RN-061.2: Numeracao sequencial
- RN-061.3: Paginacao definida na abertura

---

## UC03 - Visualizar Livro

### Descricao
Usuario visualiza detalhes completos de um livro.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Usuario com acesso a competencia
- Livro existe

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Clica no livro na listagem | - |
| 2 | - | Carrega dados do livro |
| 3 | - | Exibe painel de detalhes |
| 4 | - | Exibe abas com informacoes |

### Informacoes Exibidas

#### Aba: Geral

| Campo | Descricao |
|-------|-----------|
| Numero | Numero do livro |
| Tipo | Tipo de livro |
| Serie | Serie vinculada |
| Status | Status atual |
| Paginacao | Modo de paginacao |
| Data Abertura | Quando foi aberto |
| Data Fechamento | Quando foi fechado (se fechado) |

#### Aba: Estatisticas

| Metrica | Valor |
|---------|-------|
| Folhas Utilizadas | X de Y |
| Paginas Preenchidas | Z |
| Atos Registrados | N |
| Primeiro Ato | Data e numero |
| Ultimo Ato | Data e numero |
| Media Atos/Dia | Calculo |

#### Aba: Atos

- Lista de atos do livro
- Link para cada ato
- Filtros por periodo, tipo

#### Aba: Termos

- Termo de Abertura (link para visualizar/assinar)
- Termo de Encerramento (se fechado)

#### Aba: Historico

- Timeline de eventos do livro
- Abertura, fechamento, retificacoes

### Fluxos Alternativos

**FA01 - Navegar para Ato**
- **Condicao:** Usuario clica em ato
- **Acao:** Sistema abre visualizacao do ato

**FA02 - Ver Termo**
- **Condicao:** Usuario clica em termo
- **Acao:** Sistema abre documento do termo

### Excecoes

**EX01 - Livro Nao Encontrado**
- **Condicao:** Livro foi excluido
- **Acao:** Sistema exibe erro e retorna a lista

### Pos-condicoes
- Nenhuma alteracao

### Regras de Negocio Aplicaveis
- Nenhuma especifica

---

## UC04 - Editar Livro

### Descricao
Administrador modifica dados de um livro aberto.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario com permissao de edicao
- Livro com status ABERTO

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na visualizacao, clica em "Editar" | - |
| 2 | - | Exibe formulario de edicao |
| 3 | Modifica campos permitidos | - |
| 4 | Clica em "Salvar" | - |
| 5 | - | Valida alteracoes |
| 6 | - | Atualiza livro |
| 7 | - | Exibe mensagem de sucesso |

### Campos Editaveis

| Campo | Editavel | Condicao |
|-------|----------|----------|
| Numero | Nao | Imutavel |
| Tipo | Nao | Imutavel |
| Serie | Nao | Imutavel |
| Paginacao | Nao | Imutavel apos primeiro ato |
| Limite Folhas | Sim | Maior que atual |
| Observacoes | Sim | - |

### Fluxos Alternativos

**FA01 - Cancelar**
- **Condicao:** Admin cancela
- **Acao:** Sistema descarta alteracoes

### Excecoes

**EX01 - Livro Fechado**
- **Condicao:** Livro nao esta ABERTO
- **Acao:** Sistema bloqueia edicao

### Pos-condicoes
- Livro atualizado
- Log registrado

### Regras de Negocio Aplicaveis
- RN-061.4: Restricoes de edicao

---

## UC05 - Definir Paginacao

### Descricao
Administrador define como as paginas serao organizadas no livro.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Livro sendo criado ou livro aberto sem atos

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Na abertura ou edicao do livro | - |
| 2 | Seleciona modo de paginacao | - |
| 3 | - | Exibe preview do modo |
| 4 | Confirma selecao | - |

### Modos de Paginacao

| Modo | Descricao | Exemplo |
|------|-----------|---------|
| SIMPLES | Cada folha = 1 pagina | Folha 1 = Pag 1 |
| FRENTE_VERSO | Cada folha = 2 paginas | Folha 1 = Pag 1 (frente) + Pag 2 (verso) |

### Preview Visual

```
SIMPLES:
[Folha 1: Pag 1] [Folha 2: Pag 2] [Folha 3: Pag 3]

FRENTE_VERSO:
[Folha 1: Pag 1 (F) | Pag 2 (V)] [Folha 2: Pag 3 (F) | Pag 4 (V)]
```

### Impacto da Escolha

| Aspecto | SIMPLES | FRENTE_VERSO |
|---------|---------|--------------|
| Calculo Folhas | paginas = folhas | paginas = folhas * 2 |
| Digitalizacao | 1 imagem/folha | 2 imagens/folha |
| Navegacao | Sequencial | Par/Impar |

### Fluxos Alternativos

**FA01 - Herdar do Tipo**
- **Condicao:** Tipo de livro tem paginacao padrao
- **Acao:** Sistema pre-seleciona modo do tipo

### Excecoes

**EX01 - Ja Possui Atos**
- **Condicao:** Livro ja tem atos registrados
- **Acao:** Sistema bloqueia alteracao de paginacao

### Pos-condicoes
- Modo de paginacao definido
- Calculo de folhas/paginas ajustado

### Regras de Negocio Aplicaveis
- RN-061.3: Paginacao imutavel apos primeiro ato
- RN-061.5: Modos de paginacao suportados

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-061.1 | - | CN01-CN08 |
| UC02 | RN-061.1, RN-061.2, RN-061.3 | RF060 | CN09-CN25 |
| UC03 | - | UC02 | CN26-CN32 |
| UC04 | RN-061.4 | UC02 | CN33-CN40 |
| UC05 | RN-061.3, RN-061.5 | UC02 | CN41-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
