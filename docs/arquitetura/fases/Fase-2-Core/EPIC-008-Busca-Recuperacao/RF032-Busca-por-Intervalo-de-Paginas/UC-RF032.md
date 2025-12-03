# Casos de Uso - RF032

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF032 - Busca por Intervalo de Paginas
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Buscar por Pagina Especifica | Usuario localiza pagina exata |
| UC02 | Buscar por Intervalo | Usuario define range de paginas |
| UC03 | Navegar entre Paginas | Usuario navega sequencialmente |
| UC04 | Ir para Pagina | Usuario pula diretamente |

---

## UC01 - Buscar por Pagina Especifica

### Descricao
Usuario localiza documento em pagina exata de um livro.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Livro selecionado
- Pagina existe no livro

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa busca por pagina | - |
| 2 | - | Exibe seletor de livro |
| 3 | Usuario seleciona livro | - |
| 4 | - | Carrega info do livro |
| 5 | Usuario digita numero da pagina | - |
| 6 | Usuario confirma | - |
| 7 | - | Localiza pagina |
| 8 | - | Exibe documento |

### Interface de Busca por Pagina

```
┌─────────────────────────────────────────────────────────┐
│ Localizar Pagina                                        │
├─────────────────────────────────────────────────────────┤
│ Livro: [A-001 (Nascimentos SEDE)   v]                  │
│                                                         │
│ Info do Livro:                                          │
│ • Status: Aberto                                       │
│ • Paginas: 1 a 350                                     │
│ • Modo: Duplex (frente/verso)                          │
│                                                         │
│ Pagina: [___ 125 ___]                                  │
│                                                         │
│ Resultado:                                              │
│ Folha 63 - Pagina 125 (Frente)                         │
│ Ato: Certidao Nascimento #12345                        │
│                                                         │
│ [Ver Documento]                                        │
└─────────────────────────────────────────────────────────┘
```

### Validacao de Pagina

| Validacao | Mensagem |
|-----------|----------|
| Vazia | "Informe o numero da pagina" |
| < 1 | "Pagina deve ser maior que zero" |
| > max | "Pagina nao existe neste livro" |
| Em branco | "Pagina marcada como em branco" |
| Nao preenchida | "Pagina ainda nao foi digitalizada" |

### Fluxos Alternativos

**FA01 - Pagina em Branco**
- **Condicao:** Pagina marcada como em branco
- **Acao:** Sistema exibe indicador visual

**FA02 - Pagina Nao Digitalizada**
- **Condicao:** Pagina ainda nao tem imagem
- **Acao:** Sistema exibe placeholder

### Excecoes

**EX01 - Pagina Inexistente**
- **Condicao:** Numero fora do range
- **Acao:** Sistema sugere intervalo valido

### Pos-condicoes
- Pagina localizada
- Documento exibido

### Regras de Negocio Aplicaveis
- RN-032.1: Busca por pagina exata

---

## UC02 - Buscar por Intervalo

### Descricao
Usuario define range de paginas para listar documentos.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Livro selecionado

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona livro | - |
| 2 | Usuario define pagina inicial | - |
| 3 | Usuario define pagina final | - |
| 4 | - | Valida intervalo |
| 5 | - | Busca documentos no intervalo |
| 6 | - | Lista resultados |

### Interface de Intervalo

```
┌─────────────────────────────────────────────────────────┐
│ Buscar por Intervalo de Paginas                         │
├─────────────────────────────────────────────────────────┤
│ Livro: [A-001 (Nascimentos SEDE)   v]                  │
│                                                         │
│ Intervalo:                                              │
│ Da pagina: [100    ] ate pagina: [150    ]             │
│                                                         │
│ [Buscar]                                               │
├─────────────────────────────────────────────────────────┤
│ Resultados: 25 documentos em 51 paginas                │
│                                                         │
│ ┌─────────────────────────────────────────────────────┐│
│ │ Pag 100-101 | Certidao #12300 | Joao Silva         ││
│ │ Pag 102-103 | Certidao #12301 | Maria Santos       ││
│ │ Pag 104-105 | Certidao #12302 | Pedro Oliveira     ││
│ │ ...                                                 ││
│ └─────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────┘
```

### Mapeamento de Paginas

```
Livro Duplex - Intervalo 100-150:

Folha 50: Pag 100 (V)
Folha 51: Pag 101 (F), Pag 102 (V)
Folha 52: Pag 103 (F), Pag 104 (V)
...
Folha 75: Pag 149 (F), Pag 150 (V)

Documentos encontrados: 25
Folhas abrangidas: 26
```

### Resultado da Busca

| Campo | Descricao |
|-------|-----------|
| Intervalo Paginas | Range do documento |
| Tipo | Tipo do ato |
| Numero | Numero do registro |
| Nome Principal | Pessoa principal |
| Data | Data do ato |
| Status | Completo, Parcial, Em Branco |

### Fluxos Alternativos

**FA01 - Intervalo Parcial**
- **Condicao:** Algumas paginas em branco
- **Acao:** Sistema indica quais estao em branco

**FA02 - Atos Multipaginas**
- **Condicao:** Ato ocupa varias paginas
- **Acao:** Sistema agrupa como unico resultado

### Excecoes

**EX01 - Intervalo Invertido**
- **Condicao:** Inicio > fim
- **Acao:** Sistema corrige automaticamente

**EX02 - Intervalo Muito Grande**
- **Condicao:** > 500 paginas
- **Acao:** Sistema alerta sobre performance

### Pos-condicoes
- Documentos no intervalo listados
- Usuario pode navegar

### Regras de Negocio Aplicaveis
- RN-032.2: Busca por intervalo

---

## UC03 - Navegar entre Paginas

### Descricao
Usuario navega sequencialmente entre paginas do livro.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento aberto
- Livro com multiplas paginas

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario visualiza pagina | - |
| 2 | Usuario clica em "Proxima" | - |
| 3 | - | Carrega proxima pagina |
| 4 | - | Atualiza visualizador |
| 5 | Usuario continua navegando | - |

### Interface de Navegacao

```
┌─────────────────────────────────────────────────────────────────────┐
│ Livro A-001 | Pagina 125 de 350                                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│                    ┌──────────────────────┐                         │
│                    │                      │                         │
│    [◀ Anterior]    │    [DOCUMENTO]       │    [Proxima ▶]         │
│                    │                      │                         │
│                    │                      │                         │
│                    └──────────────────────┘                         │
│                                                                     │
│  [|◀ Primeira]  [◀◀ -10]  Pagina [125] de 350  [▶▶ +10]  [Ultima ▶|]│
│                                                                     │
│  Atalhos: ← Anterior | → Proxima | Home: Primeira | End: Ultima    │
└─────────────────────────────────────────────────────────────────────┘
```

### Modos de Navegacao

| Modo | Acao | Atalho |
|------|------|--------|
| Por Pagina | Uma pagina por vez | ← → |
| Por Folha | Frente e verso juntos | Ctrl+← Ctrl+→ |
| Por Documento | Proximo ato | Alt+← Alt+→ |
| Pulo | +10/-10 paginas | PgUp PgDn |
| Extremos | Primeira/Ultima | Home End |

### Navegacao Duplex

```
Modo Pagina:         Modo Folha:
Pag 125 (F)         Folha 63
   ↓                 [Pag 125 | Pag 126]
Pag 126 (V)             ↓
   ↓                Folha 64
Pag 127 (F)         [Pag 127 | Pag 128]
```

### Fluxos Alternativos

**FA01 - Navegacao por Teclado**
- **Condicao:** Usuario usa atalhos
- **Acao:** Sistema responde as teclas

**FA02 - Navegacao por Miniatura**
- **Condicao:** Usuario clica em thumbnail
- **Acao:** Sistema pula para pagina

### Excecoes

**EX01 - Fim do Livro**
- **Condicao:** Usuario em ultima pagina
- **Acao:** Sistema desabilita "Proxima"

### Pos-condicoes
- Pagina navegada
- Historico de visualizacao atualizado

### Regras de Negocio Aplicaveis
- RN-032.3: Navegacao sequencial

---

## UC04 - Ir para Pagina

### Descricao
Usuario pula diretamente para pagina especifica.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Livro aberto
- Visualizador ativo

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica no campo de pagina | - |
| 2 | Usuario digita numero | - |
| 3 | Usuario pressiona Enter | - |
| 4 | - | Valida numero |
| 5 | - | Carrega pagina |
| 6 | - | Atualiza visualizador |

### Componente "Ir Para"

```
┌─────────────────────────────────────────┐
│ Ir para pagina:                         │
│                                         │
│ Pagina: [___] de 350   [Ir]            │
│                                         │
│ Atalho: Ctrl+G                         │
└─────────────────────────────────────────┘
```

### Modal de Navegacao Avancada

```
┌─────────────────────────────────────────────────────────┐
│ Navegacao Avancada                           [X]        │
├─────────────────────────────────────────────────────────┤
│ Ir para:                                                │
│                                                         │
│ (●) Pagina: [125    ]                                  │
│ ( ) Folha:  [63     ]                                  │
│ ( ) Ato:    [12345  ]                                  │
│                                                         │
│ Marcadores:                                             │
│ ┌─────────────────────────────────────────────────────┐│
│ │ ★ Inicio dos casamentos 2024 (pag 200)             ││
│ │ ★ Ultimo ato revisado (pag 315)                    ││
│ └─────────────────────────────────────────────────────┘│
│                                                         │
│ [Adicionar Marcador]                [Ir]  [Cancelar]  │
└─────────────────────────────────────────────────────────┘
```

### Marcadores

| Acao | Descricao |
|------|-----------|
| Adicionar | Usuario marca pagina atual |
| Ir para | Usuario clica no marcador |
| Remover | Usuario exclui marcador |
| Renomear | Usuario edita descricao |

### Fluxos Alternativos

**FA01 - Ir por Folha**
- **Condicao:** Usuario informa folha
- **Acao:** Sistema calcula pagina equivalente

**FA02 - Ir por Numero de Ato**
- **Condicao:** Usuario informa numero do ato
- **Acao:** Sistema localiza pagina do ato

### Excecoes

**EX01 - Pagina Invalida**
- **Condicao:** Numero fora do range
- **Acao:** Sistema mantém pagina atual

### Pos-condicoes
- Pagina carregada
- Visualizador atualizado

### Regras de Negocio Aplicaveis
- RN-032.4: Navegacao direta

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-032.1 | RF061 | CN01-CN12 |
| UC02 | RN-032.2 | UC01 | CN13-CN25 |
| UC03 | RN-032.3 | RF033 | CN26-CN38 |
| UC04 | RN-032.4 | UC03 | CN39-CN48 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
