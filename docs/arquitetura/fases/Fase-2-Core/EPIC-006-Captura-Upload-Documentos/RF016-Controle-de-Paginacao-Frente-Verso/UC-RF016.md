# Casos de Uso - RF016

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Definir Modo de Paginacao | Admin define simplex ou duplex na criacao |
| UC02 | Inserir Pagina com Face | Usuario indica frente ou verso |
| UC03 | Validar Sequencia Frente-Verso | Sistema valida ordem correta |
| UC04 | Marcar Verso em Branco | Usuario indica verso sem conteudo |
| UC05 | Visualizar Livro com Paginacao | Usuario navega por folhas/paginas |

---

## UC01 - Definir Modo de Paginacao

### Descricao
Administrador define o modo de paginacao do livro durante a criacao.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Usuario criando novo livro
- Tipo de livro permite escolha

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin cria novo livro | - |
| 2 | - | Exibe opcoes de paginacao |
| 3 | Admin seleciona modo | - |
| 4 | - | Exibe explicacao do modo |
| 5 | Admin confirma | - |
| 6 | - | Configura livro com modo |

### Modos de Paginacao

| Modo | Nome | Descricao |
|------|------|-----------|
| SIMPLEX | Simples | Cada folha = 1 pagina (apenas frente) |
| DUPLEX | Frente/Verso | Cada folha = 2 paginas (frente e verso) |

### Explicacao Visual

```
SIMPLEX:
┌─────┐ ┌─────┐ ┌─────┐
│  1  │ │  2  │ │  3  │
│     │ │     │ │     │
└─────┘ └─────┘ └─────┘
Folha1  Folha2  Folha3

DUPLEX:
┌─────────────┐ ┌─────────────┐
│  1  │   2   │ │  3  │   4   │
│ (F) │  (V)  │ │ (F) │  (V)  │
└─────────────┘ └─────────────┘
    Folha 1         Folha 2
```

### Impacto da Escolha

| Aspecto | Simplex | Duplex |
|---------|---------|--------|
| Paginas/Folha | 1 | 2 |
| Numeracao | Sequencial | Par/Impar |
| Upload | Simples | Exige face |
| Navegacao | Linear | Por folha |

### Fluxos Alternativos

**FA01 - Herdar do Tipo**
- **Condicao:** Tipo de livro tem modo padrao
- **Acao:** Sistema pre-seleciona

### Excecoes

**EX01 - Modo Bloqueado**
- **Condicao:** Tipo de livro exige modo especifico
- **Acao:** Sistema nao permite alteracao

### Pos-condicoes
- Modo definido
- Imutavel apos primeira pagina

### Regras de Negocio Aplicaveis
- RN-016.1: Modo definido na criacao

---

## UC02 - Inserir Pagina com Face

### Descricao
Usuario indica se a pagina sendo inserida e frente ou verso.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Livro configurado como DUPLEX
- Usuario inserindo pagina

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario inicia upload | - |
| 2 | - | Detecta livro duplex |
| 3 | - | Solicita indicacao de face |
| 4 | Usuario seleciona Frente ou Verso | - |
| 5 | - | Valida posicao |
| 6 | - | Calcula numero da pagina |
| 7 | - | Processa upload |

### Indicacao de Face

```
┌─────────────────────────────────┐
│ Inserir Pagina                  │
│                                 │
│ Folha: 15                       │
│                                 │
│ Esta imagem e:                  │
│ ( ) Frente (Pagina 29)          │
│ ( ) Verso (Pagina 30)           │
│                                 │
│ [Cancelar]         [Continuar]  │
└─────────────────────────────────┘
```

### Calculo Automatico

| Entrada | Calculo |
|---------|---------|
| Folha N, Frente | Pagina = (N - 1) * 2 + 1 |
| Folha N, Verso | Pagina = N * 2 |

### Fluxos Alternativos

**FA01 - Deteccao Automatica**
- **Condicao:** Sistema detecta face pela ordem
- **Acao:** Pre-seleciona face esperada

**FA02 - Upload Duplo**
- **Condicao:** Usuario envia frente e verso juntos
- **Acao:** Sistema separa e associa

### Excecoes

**EX01 - Face Ja Ocupada**
- **Condicao:** Frente/verso ja tem imagem
- **Acao:** Sistema solicita confirmacao de substituicao

### Pos-condicoes
- Pagina inserida com face correta
- Numero calculado

### Regras de Negocio Aplicaveis
- RN-016.2: Indicacao obrigatoria de face
- RN-016.3: Calculo de numero por face

---

## UC03 - Validar Sequencia Frente-Verso

### Descricao
Sistema valida que a sequencia frente-verso esta correta.

### Atores
- Sistema (automatico)

### Pre-condicoes
- Livro duplex
- Pagina sendo inserida

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | - | Recebe insercao de pagina |
| 2 | - | Verifica modo do livro |
| 3 | - | Verifica estado da folha |
| 4 | - | Valida face informada |
| 5 | - | Permite ou bloqueia |

### Regras de Validacao

| Cenario | Face | Estado Folha | Resultado |
|---------|------|--------------|-----------|
| Nova folha | Frente | Vazia | OK |
| Nova folha | Verso | Vazia | ERRO: Insira frente primeiro |
| Folha parcial | Verso | So frente | OK |
| Folha parcial | Frente | So frente | ERRO: Ja tem frente |
| Folha completa | Qualquer | Frente+Verso | ERRO: Folha completa |

### Validacao de Sequencia Global

```
Sequencia Correta:
Pag 1 (F) -> Pag 2 (V) -> Pag 3 (F) -> Pag 4 (V) -> ...

Sequencia com Lacuna (Permitido com aviso):
Pag 1 (F) -> Pag 2 (V) -> Pag 3 (F) -> [Pag 4 em branco] -> Pag 5 (F)

Sequencia Invalida:
Pag 1 (F) -> Pag 3 (F) -> ERRO: Verso da folha 1 faltando
```

### Fluxos Alternativos

**FA01 - Permitir Lacuna**
- **Condicao:** Usuario justifica lacuna
- **Acao:** Sistema permite com registro

### Excecoes

**EX01 - Sequencia Quebrada**
- **Condicao:** Tentativa de pular pagina
- **Acao:** Sistema bloqueia ou solicita justificativa

### Pos-condicoes
- Sequencia validada
- Insercao permitida ou bloqueada

### Regras de Negocio Aplicaveis
- RN-016.4: Sequencia frente-verso obrigatoria

---

## UC04 - Marcar Verso em Branco

### Descricao
Usuario marca verso como em branco quando nao ha conteudo.

### Atores
- Operador/Escrevente

### Pre-condicoes
- Livro duplex
- Frente da folha ja inserida
- Verso sem conteudo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa folha parcial | - |
| 2 | - | Exibe opcao "Marcar Verso em Branco" |
| 3 | Usuario clica na opcao | - |
| 4 | - | Solicita confirmacao |
| 5 | Usuario confirma | - |
| 6 | - | Marca verso como EM_BRANCO |
| 7 | - | Permite avancar para proxima folha |

### Estados de Verso

| Estado | Descricao | Visual |
|--------|-----------|--------|
| PENDENTE | Aguardando upload | Cinza |
| PREENCHIDO | Imagem inserida | Normal |
| EM_BRANCO | Marcado como vazio | Tracejado |
| INUTILIZADO | Cancelado/anulado | X vermelho |

### Interface

```
Folha 15
┌─────────────┬─────────────┐
│   Pagina    │   Pagina    │
│     29      │     30      │
│   [imagem]  │  [vazio]    │
│             │             │
│             │ [Marcar em  │
│             │   Branco]   │
└─────────────┴─────────────┘
```

### Fluxos Alternativos

**FA01 - Reverter Marcacao**
- **Condicao:** Usuario quer inserir imagem no verso marcado
- **Acao:** Sistema permite reverter e inserir

### Excecoes

**EX01 - Frente Ausente**
- **Condicao:** Frente ainda nao inserida
- **Acao:** Sistema bloqueia "Insira a frente primeiro"

### Pos-condicoes
- Verso marcado como em branco
- Folha considerada completa

### Regras de Negocio Aplicaveis
- RN-016.5: Verso em branco permitido

---

## UC05 - Visualizar Livro com Paginacao

### Descricao
Usuario navega pelo livro visualizando paginas conforme modo de paginacao.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Livro existe com paginas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa livro | - |
| 2 | - | Detecta modo de paginacao |
| 3 | - | Exibe visualizador apropriado |
| 4 | Usuario navega | Sistema atualiza |

### Visualizador Simplex

```
┌─────────────────────────────────────┐
│         Pagina 15 de 200            │
│                                     │
│     ┌───────────────────────┐       │
│     │                       │       │
│     │       [IMAGEM]        │       │
│     │                       │       │
│     └───────────────────────┘       │
│                                     │
│     [<< Anterior]   [Proxima >>]    │
└─────────────────────────────────────┘
```

### Visualizador Duplex

```
┌─────────────────────────────────────────────────────┐
│              Folha 15 (Paginas 29-30)               │
│                                                     │
│     ┌───────────────┬───────────────┐               │
│     │    FRENTE     │    VERSO      │               │
│     │   Pagina 29   │   Pagina 30   │               │
│     │   [IMAGEM]    │   [IMAGEM]    │               │
│     └───────────────┴───────────────┘               │
│                                                     │
│     [<< Folha Ant]              [Proxima Folha >>]  │
│     [Ver Pagina Unica]                              │
└─────────────────────────────────────────────────────┘
```

### Modos de Navegacao

| Modo | Simplex | Duplex |
|------|---------|--------|
| Por Pagina | Sim | Sim |
| Por Folha | N/A | Sim |
| Miniatura | Sim | Sim |
| Busca | Sim | Sim |

### Fluxos Alternativos

**FA01 - Ir para Pagina**
- **Condicao:** Usuario digita numero
- **Acao:** Sistema navega diretamente

**FA02 - Visualizacao em Grid**
- **Condicao:** Usuario seleciona grid
- **Acao:** Sistema exibe thumbnails

### Excecoes

Nenhuma

### Pos-condicoes
- Visualizacao exibida

### Regras de Negocio Aplicaveis
- RN-016.6: Navegacao conforme modo

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-016.1 | RF061 | CN01-CN10 |
| UC02 | RN-016.2, RN-016.3 | UC01 | CN11-CN22 |
| UC03 | RN-016.4 | UC02 | CN23-CN35 |
| UC04 | RN-016.5 | UC02 | CN36-CN42 |
| UC05 | RN-016.6 | UC01 | CN43-CN52 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
