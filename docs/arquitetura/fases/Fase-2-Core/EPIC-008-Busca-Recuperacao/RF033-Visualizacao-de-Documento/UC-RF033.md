# Casos de Uso - RF033

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF033 - Visualizacao de Documento
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Visualizar Documento | Usuario abre documento para leitura |
| UC02 | Zoom e Navegacao | Usuario controla visualizacao |
| UC03 | Visualizar Metadados | Usuario ve informacoes do documento |
| UC04 | Comparar Documentos | Usuario visualiza lado a lado |
| UC05 | Visualizacao em Tela Cheia | Usuario expande para tela inteira |

---

## UC01 - Visualizar Documento

### Descricao
Usuario abre documento para visualizacao no navegador.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento existe
- Usuario com permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica em documento | - |
| 2 | - | Verifica permissao |
| 3 | - | Carrega visualizador |
| 4 | - | Busca imagem do documento |
| 5 | - | Renderiza em alta qualidade |
| 6 | - | Exibe controles de navegacao |
| 7 | - | Registra visualizacao em log |

### Interface do Visualizador

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 📄 Certidao #12345                                      [_][□][X]       │
├───────────────────────────────────────────┬─────────────────────────────┤
│                                           │ METADADOS                   │
│                                           │                             │
│                                           │ Tipo: Nascimento            │
│    ┌─────────────────────────────────┐    │ Livro: A-001                │
│    │                                 │    │ Pagina: 125-126             │
│    │                                 │    │ Data: 15/01/2024            │
│    │      [DOCUMENTO EM ALTA         │    │                             │
│    │       RESOLUCAO]                │    │ Nome: Joao da Silva         │
│    │                                 │    │ Pai: Jose Santos            │
│    │                                 │    │ Mae: Maria Oliveira         │
│    │                                 │    │                             │
│    │                                 │    ├─────────────────────────────┤
│    └─────────────────────────────────┘    │ ACOES                       │
│                                           │ [📥 Download]               │
│    [🔍-] [100%] [🔍+]  [↻] [⤢]           │ [📋 Copiar Link]            │
│                                           │ [📤 Compartilhar]           │
│    Pagina [1] de 2   [◀] [▶]             │ [🖨 Imprimir]               │
└───────────────────────────────────────────┴─────────────────────────────┘
```

### Formatos de Renderizacao

| Formato Original | Renderizacao | Biblioteca |
|------------------|--------------|------------|
| PDF | PDF.js | Mozilla PDF.js |
| TIFF | Canvas/WebGL | Tiff.js |
| JPEG/PNG | IMG | Nativo |
| Multi-pagina | Viewer paginado | Custom |

### Carregamento Progressivo

```
Etapas de Carregamento:
1. Thumbnail (imediato, baixa res)
2. Preview (2s, media res)
3. Full (5s, alta res)
4. Original (sob demanda)

Indicador:
[████░░░░░░] Carregando alta resolucao...
```

### Fluxos Alternativos

**FA01 - Documento Multi-Pagina**
- **Condicao:** PDF ou TIFF com multiplas paginas
- **Acao:** Sistema exibe navegador de paginas

**FA02 - Documento Grande**
- **Condicao:** Arquivo > 10MB
- **Acao:** Sistema carrega progressivamente

### Excecoes

**EX01 - Documento Corrompido**
- **Condicao:** Nao consegue renderizar
- **Acao:** Sistema exibe mensagem e thumbnail

**EX02 - Sem Permissao**
- **Condicao:** Usuario sem acesso
- **Acao:** Sistema bloqueia e alerta

### Pos-condicoes
- Documento visualizado
- Log de acesso registrado

### Regras de Negocio Aplicaveis
- RN-033.1: Visualizacao no navegador

---

## UC02 - Zoom e Navegacao

### Descricao
Usuario controla nivel de zoom e navega pelo documento.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento aberto no visualizador

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario ajusta zoom | - |
| 2 | - | Recalcula renderizacao |
| 3 | - | Atualiza visualizacao |
| 4 | Usuario arrasta para mover | - |
| 5 | - | Pan na imagem |

### Controles de Zoom

| Controle | Acao | Atalho |
|----------|------|--------|
| Zoom In | Aumenta 25% | + ou Ctrl+= |
| Zoom Out | Diminui 25% | - ou Ctrl+- |
| Ajustar Largura | Fit width | W |
| Ajustar Pagina | Fit page | F |
| Zoom 100% | Tamanho real | 1 |
| Zoom 200% | Dobro do tamanho | 2 |
| Scroll Zoom | Mouse wheel | Ctrl+Scroll |

### Niveis de Zoom

```
Niveis Disponiveis:
25% | 50% | 75% | 100% | 125% | 150% | 200% | 300% | 400%

Barra de Zoom:
[🔍-] ◀─────●────────────────────────▶ [🔍+]
            100%

Modos de Ajuste:
[Largura] [Pagina] [100%] [Personalizado ▼]
```

### Navegacao Pan

| Acao | Metodo |
|------|--------|
| Arrastar | Mouse segurado |
| Scroll | Roda do mouse |
| Teclas | Setas direcionais |
| Touch | Gesto de arraste |

### Minimap

```
┌───────────────────────┐
│   DOCUMENTO           │
│   ┌─────┐             │
│   │ █▓▓ │ ← Area      │
│   │ ░░░ │   visivel   │
│   └─────┘             │
└───────────────────────┘
```

### Fluxos Alternativos

**FA01 - Zoom por Selecao**
- **Condicao:** Usuario seleciona area
- **Acao:** Sistema amplia area selecionada

**FA02 - Double-Click Zoom**
- **Condicao:** Usuario da duplo-clique
- **Acao:** Sistema alterna entre 100% e Fit

### Excecoes

**EX01 - Limite de Zoom**
- **Condicao:** Max ou min atingido
- **Acao:** Sistema desabilita controle

### Pos-condicoes
- Visualizacao ajustada
- Preferencia memorizada

### Regras de Negocio Aplicaveis
- RN-033.2: Controles de zoom

---

## UC03 - Visualizar Metadados

### Descricao
Usuario visualiza informacoes e metadados do documento.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento aberto

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario acessa aba de metadados | - |
| 2 | - | Carrega metadados |
| 3 | - | Exibe informacoes organizadas |
| 4 | Usuario visualiza detalhes | - |

### Painel de Metadados

```
┌─────────────────────────────────────────────────────────┐
│ INFORMACOES DO DOCUMENTO                                │
├─────────────────────────────────────────────────────────┤
│ 📋 DADOS DO ATO                                         │
│ Tipo: Certidao de Nascimento                           │
│ Numero: 12345                                          │
│ Data Registro: 15/01/2024                              │
│ Escrevente: Maria Santos                               │
│                                                         │
│ 👤 REGISTRADO                                           │
│ Nome: Joao da Silva Santos                             │
│ Data Nasc: 10/01/2024                                  │
│ Local: Sao Paulo - SP                                  │
│                                                         │
│ 👨‍👩‍👦 FILIACAO                                            │
│ Pai: Jose Santos                                       │
│ Mae: Maria Oliveira Santos                             │
│                                                         │
│ 📚 LOCALIZACAO                                          │
│ Livro: A-001                                           │
│ Folha: 63                                              │
│ Paginas: 125-126                                       │
│ Competencia: CIVIL                                     │
│ Serie: SEDE                                            │
│                                                         │
│ 📁 ARQUIVO                                              │
│ Formato: PDF                                           │
│ Tamanho: 2.3 MB                                        │
│ Hash: sha256:abc123...                                 │
│ Upload: 15/01/2024 14:30                               │
│                                                         │
│ 📝 HISTORICO                                            │
│ Criado por: Admin em 15/01/2024                        │
│ Ultima alteracao: Indexacao em 15/01/2024              │
└─────────────────────────────────────────────────────────┘
```

### Abas de Informacao

| Aba | Conteudo |
|-----|----------|
| Dados | Metadados do ato |
| Arquivo | Informacoes tecnicas |
| Historico | Timeline de alteracoes |
| Relacionados | Documentos vinculados |
| OCR | Texto extraido |

### Texto OCR

```
┌─────────────────────────────────────────────────────────┐
│ TEXTO EXTRAIDO (OCR)                       [📋 Copiar] │
├─────────────────────────────────────────────────────────┤
│ CERTIDAO DE NASCIMENTO                                  │
│                                                         │
│ Certifico que, aos dez dias do mes de janeiro do ano   │
│ de dois mil e vinte e quatro, nesta cidade de Sao      │
│ Paulo, Estado de Sao Paulo, nasceu JOAO DA SILVA       │
│ SANTOS, do sexo masculino, filho de JOSE SANTOS e      │
│ MARIA OLIVEIRA SANTOS...                               │
│                                                         │
│ Confianca OCR: 94%                                     │
└─────────────────────────────────────────────────────────┘
```

### Fluxos Alternativos

**FA01 - Editar Metadados**
- **Condicao:** Usuario com permissao de edicao
- **Acao:** Sistema habilita edicao inline

### Excecoes

**EX01 - Metadados Incompletos**
- **Condicao:** Dados faltando
- **Acao:** Sistema indica campos vazios

### Pos-condicoes
- Metadados exibidos
- Usuario informado

### Regras de Negocio Aplicaveis
- RN-033.3: Exibicao de metadados

---

## UC04 - Comparar Documentos

### Descricao
Usuario visualiza dois documentos lado a lado.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Dois documentos selecionados

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario seleciona primeiro documento | - |
| 2 | Usuario clica em "Comparar" | - |
| 3 | Usuario seleciona segundo documento | - |
| 4 | - | Abre visualizador split |
| 5 | - | Exibe documentos lado a lado |
| 6 | Usuario navega sincronizado | - |

### Interface de Comparacao

```
┌────────────────────────────────────────────────────────────────────────┐
│ Comparar Documentos                                          [X]       │
├──────────────────────────────┬─────────────────────────────────────────┤
│ DOCUMENTO A                  │ DOCUMENTO B                             │
│ Certidao #12345             │ Certidao #12346                         │
│ ┌──────────────────────────┐ │ ┌──────────────────────────┐           │
│ │                          │ │ │                          │           │
│ │                          │ │ │                          │           │
│ │      [DOCUMENTO 1]       │ │ │      [DOCUMENTO 2]       │           │
│ │                          │ │ │                          │           │
│ │                          │ │ │                          │           │
│ └──────────────────────────┘ │ └──────────────────────────┘           │
│                              │                                         │
│ Pag 1/2  [◀][▶]             │ Pag 1/2  [◀][▶]                         │
├──────────────────────────────┴─────────────────────────────────────────┤
│ [🔗 Sincronizar Navegacao]  [📐 Sincronizar Zoom]  [📄 Lado a Lado]  │
└────────────────────────────────────────────────────────────────────────┘
```

### Modos de Comparacao

| Modo | Descricao |
|------|-----------|
| Lado a Lado | Split vertical |
| Cima/Baixo | Split horizontal |
| Sobreposicao | Com transparencia |
| Diff Visual | Destaca diferencas |

### Sincronizacao

| Opcao | Comportamento |
|-------|---------------|
| Navegacao Sync | Paginas mudam juntas |
| Zoom Sync | Zoom muda junto |
| Pan Sync | Movimento sincronizado |
| Independente | Controle separado |

### Fluxos Alternativos

**FA01 - Comparar Versoes**
- **Condicao:** Mesmo documento, versoes diferentes
- **Acao:** Sistema destaca alteracoes

### Excecoes

**EX01 - Documentos Incompativeis**
- **Condicao:** Tipos muito diferentes
- **Acao:** Sistema alerta mas permite

### Pos-condicoes
- Documentos comparados
- Usuario analisa diferencas

### Regras de Negocio Aplicaveis
- RN-033.4: Comparacao de documentos

---

## UC05 - Visualizacao em Tela Cheia

### Descricao
Usuario expande documento para tela inteira.

### Atores
- Usuario Autenticado

### Pre-condicoes
- Documento aberto

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario clica em Tela Cheia | - |
| 2 | - | Entra em modo fullscreen |
| 3 | - | Oculta menus |
| 4 | - | Maximiza area do documento |
| 5 | Usuario pressiona ESC | - |
| 6 | - | Sai do modo fullscreen |

### Interface Fullscreen

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                       [DOCUMENTO EM TELA CHEIA]                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│         [🔍-] [100%] [🔍+]    Pag 1/2 [◀][▶]    [ESC: Sair]            │
└─────────────────────────────────────────────────────────────────────────┘
```

### Controles em Fullscreen

| Controle | Visibilidade |
|----------|--------------|
| Barra Superior | Oculta (aparece no hover) |
| Navegacao | Sempre visivel (transparente) |
| Zoom | Sempre visivel |
| ESC para Sair | Dica visivel |

### Atalhos Fullscreen

| Atalho | Acao |
|--------|------|
| F11 | Entrar/Sair fullscreen |
| ESC | Sair fullscreen |
| ← → | Navegar paginas |
| + - | Zoom |

### Fluxos Alternativos

**FA01 - Duplo-Clique**
- **Condicao:** Usuario da duplo-clique
- **Acao:** Sistema entra em fullscreen

### Excecoes

**EX01 - Navegador Nao Suporta**
- **Condicao:** Fullscreen API indisponivel
- **Acao:** Sistema maximiza janela

### Pos-condicoes
- Documento em tela cheia
- Usuario com foco total

### Regras de Negocio Aplicaveis
- RN-033.5: Modo tela cheia

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-033.1 | RF011 | CN01-CN15 |
| UC02 | RN-033.2 | UC01 | CN16-CN28 |
| UC03 | RN-033.3 | UC01 | CN29-CN40 |
| UC04 | RN-033.4 | UC01 | CN41-CN52 |
| UC05 | RN-033.5 | UC01 | CN53-CN60 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
