# Casos de Uso - RF082

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF082 - Visualizador Flipbook
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Visualizar Livro em Flipbook | Corregedor navega como livro fisico |
| UC02 | Navegar por Paginas | Corregedor passa paginas e busca |
| UC03 | Aplicar Zoom e Rotacao | Corregedor ajusta visualizacao |
| UC04 | Modo Tela Cheia | Corregedor maximiza visualizacao |

---

## UC01 - Visualizar Livro em Flipbook

### Descricao
Corregedor visualiza livro digital em formato flipbook, simulando livro fisico.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Livro selecionado
- Paginas do livro carregadas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor seleciona livro | - |
| 2 | - | Carrega metadados do livro |
| 3 | - | Pre-carrega primeiras paginas |
| 4 | - | Renderiza visualizacao flipbook |
| 5 | Corregedor visualiza capa/abertura | - |
| 6 | - | Exibe animacao de abertura |

### Interface Flipbook

```
┌─────────────────────────────────────────────────────────────────────────┐
│ NOTAS-45 - Livro de Escrituras                    [Tela Cheia] [Sair]  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [<< Inicio]  [< Anterior]    Folha 123 de 300    [Proxima >]  [Fim >>]│
│                                                                         │
│  ┌─────────────────────────────────┬─────────────────────────────────┐ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │        FOLHA 123 - VERSO        │       FOLHA 124 - FRENTE        │ │
│  │                                 │                                 │ │
│  │     [Imagem da pagina           │     [Imagem da pagina           │ │
│  │      do livro com               │      do livro com               │ │
│  │      conteudo do ato]           │      conteudo do ato]           │ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │                                 │                                 │ │
│  │         [+ Anotacao]            │         [+ Anotacao]            │ │
│  │                                 │                                 │ │
│  └─────────────────────────────────┴─────────────────────────────────┘ │
│                                                                         │
│  [Zoom -]  [100%]  [Zoom +]  [Rotacionar]   Ir para: [___] [Ir]        │
│                                                                         │
│  Miniaturas:                                                            │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐        │
│  │121│ │122│ │123│ │124│ │125│ │126│ │127│ │128│ │129│ │130│        │
│  └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘        │
│              ▲▲▲▲▲                                                      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Renderizacao do Flipbook

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Tecnologia do Flipbook                                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Biblioteca: Turn.js ou StPageFlip                                     │
│                                                                         │
│  Recursos:                                                              │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ • Animacao de virar pagina 3D                                   │   │
│  │ • Sombras realistas                                             │   │
│  │ • Suporte a touch/swipe (tablet)                                │   │
│  │ • Zoom semantico (aumenta resolucao)                            │   │
│  │ • Lazy loading de paginas                                       │   │
│  │ • Pre-fetch de paginas adjacentes                               │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Performance:                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ • Paginas carregadas: atual, anterior, proxima                  │   │
│  │ • Thumbnails: todas em baixa resolucao                          │   │
│  │ • Alta resolucao: sob demanda                                   │   │
│  │ • Cache: 10 paginas em memoria                                  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Livro Grande (>500 folhas)**
- **Condicao:** Muitas paginas
- **Acao:** Sistema oferece navegacao por indice

### Excecoes

**EX01 - Imagem Nao Carregada**
- **Condicao:** Erro ao carregar pagina
- **Acao:** Exibe placeholder com retry

### Pos-condicoes
- Livro visualizado em flipbook

### Regras de Negocio Aplicaveis
- RN-082.1: Visualizacao tipo livro fisico

---

## UC02 - Navegar por Paginas

### Descricao
Corregedor navega pelas paginas do livro usando diversos controles.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Flipbook carregado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica na pagina | - |
| 2 | - | Vira para proxima/anterior |
| 3 | Corregedor usa thumbnails | - |
| 4 | - | Pula para pagina selecionada |
| 5 | Corregedor digita numero | - |
| 6 | - | Navega para folha especifica |

### Controles de Navegacao

| Controle | Acao | Atalho |
|----------|------|--------|
| Clique na borda direita | Proxima | → |
| Clique na borda esquerda | Anterior | ← |
| Swipe direita | Proxima | - |
| Swipe esquerda | Anterior | - |
| Home | Primeira pagina | Home |
| End | Ultima pagina | End |
| Page Up | -10 paginas | PgUp |
| Page Down | +10 paginas | PgDn |
| Campo numerico | Ir para folha | Enter |

### Busca de Folha/Ato

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Buscar no Livro                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Buscar por:                                                             │
│ [*] Numero da Folha  [ ] Numero do Ato  [ ] Texto (OCR)                │
│                                                                         │
│ Valor: [125_______] [Buscar]                                           │
│                                                                         │
│ Resultados:                                                             │
│ ┌─────────────────────────────────────────────────────────────────────┐│
│ │ Folha 125 - Escritura 12.567                                        ││
│ │ Data: 15/06/2025 | Partes: Silva, Santos                            ││
│ │ [Ir para esta pagina]                                               ││
│ └─────────────────────────────────────────────────────────────────────┘│
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Busca por OCR**
- **Condicao:** Corregedor busca texto
- **Acao:** Sistema localiza e destaca termo

### Pos-condicoes
- Pagina exibida

### Regras de Negocio Aplicaveis
- RN-082.2: Navegacao intuitiva

---

## UC03 - Aplicar Zoom e Rotacao

### Descricao
Corregedor ajusta visualizacao da pagina para leitura detalhada.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Pagina exibida

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica em Zoom+ | - |
| 2 | - | Aumenta zoom mantendo centro |
| 3 | Corregedor arrasta para pan | - |
| 4 | - | Move area visivel |
| 5 | Corregedor rotaciona | - |
| 6 | - | Gira pagina 90 graus |

### Niveis de Zoom

| Nivel | Uso |
|-------|-----|
| 25% | Visao geral de duas paginas |
| 50% | Leitura rapida |
| 100% | Tamanho real |
| 150% | Leitura detalhada |
| 200% | Verificacao de detalhes |
| 300% | Inspecao de assinaturas |
| Ajustar | Fit to width/height |

### Interface de Controles

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Controles de Visualizacao                                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Zoom:                                                                  │
│  [-] ════════════●════════════ [+]   150%                              │
│                                                                         │
│  Presets: [25%] [50%] [100%] [150%] [200%] [Ajustar]                   │
│                                                                         │
│  Rotacao:                                                               │
│  [↺ -90°]  [Normal]  [↻ +90°]  [180°]                                  │
│                                                                         │
│  Pan: Clique e arraste na imagem                                       │
│  Scroll: Ctrl + Scroll para zoom                                       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Pinch to Zoom**
- **Condicao:** Dispositivo touch
- **Acao:** Sistema responde a gestos

### Pos-condicoes
- Visualizacao ajustada

### Regras de Negocio Aplicaveis
- RN-082.3: Zoom ate 300%

---

## UC04 - Modo Tela Cheia

### Descricao
Corregedor maximiza visualizacao do flipbook para tela inteira.

### Atores
- Juiz Corregedor

### Pre-condicoes
- Flipbook carregado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Corregedor clica em Tela Cheia | - |
| 2 | - | Entra em modo fullscreen |
| 3 | - | Ajusta layout para tela |
| 4 | Corregedor pressiona ESC | - |
| 5 | - | Sai do modo fullscreen |

### Modo Tela Cheia

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                        [ESC para sair] │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                     VISUALIZACAO MAXIMIZADA                       │ │
│  │                                                                   │ │
│  │              [Pagina do livro em alta resolucao]                  │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  │                                                                   │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  [< Anterior]                 Folha 123                   [Proxima >]  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Pos-condicoes
- Visualizacao maximizada

### Regras de Negocio Aplicaveis
- RN-082.4: Suporte a modo fullscreen

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-082.1 | RF080 | CN01-CN12 |
| UC02 | RN-082.2 | UC01 | CN13-CN22 |
| UC03 | RN-082.3 | UC01 | CN23-CN30 |
| UC04 | RN-082.4 | UC01 | CN31-CN38 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
