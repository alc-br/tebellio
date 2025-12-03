# Wireframes - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF061 - Abertura de Livro]
**UC Relacionado:** [UC-RF061]
**Plataforma:** Web (Desktop + Mobile Responsivo)
**Framework UI:** Fuse React Admin Template

---

## ⚠️ Nota Importante sobre o Fuse

Este projeto utiliza o **Fuse React Admin Template**, que já possui:
- ✅ **Header fixo** (toolbar superior com logo, busca, notificações, perfil)
- ✅ **Sidebar/Menu fixo** (navegação lateral com menu expansível)
- ✅ **Footer** (rodapé com copyright e versão)

**Os wireframes neste documento mostram APENAS a área de conteúdo central (content area).**

### Estrutura Geral do Fuse:
```
┌─────────────────────────────────────────────────────┐
│  [Header - Fixo do Fuse]                            │
├─────────────┬───────────────────────────────────────┤
│             │                                       │
│  [Sidebar   │  ┌─────────────────────────────────┐ │
│   Menu      │  │                                 │ │
│   Fixo      │  │  ÁREA DE CONTEÚDO              │ │
│   do Fuse]  │  │  (Wireframes deste documento)   │ │
│             │  │                                 │ │
│             │  └─────────────────────────────────┘ │
│             │                                       │
├─────────────┴───────────────────────────────────────┤
│  [Footer - Fixo do Fuse]                            │
└─────────────────────────────────────────────────────┘
```

---

## Legenda de Símbolos

### Bordas e Estrutura
```
┌─┬─┐  Cantos e divisórias
├─┼─┤  Linhas horizontais/verticais
└─┴─┘  Estrutura de tabela
```

### Componentes de UI
```
[Botão]           Botão clicável
[_________]       Campo de texto
[Dropdown ▼]      Select/Dropdown
☑ Checkbox        Checkbox marcado
☐ Checkbox        Checkbox desmarcado
◉ Radio           Radio button selecionado
○ Radio           Radio button não selecionado
[🔍 Buscar]       Botão com ícone
```

### Ícones Comuns
```
☰  Menu hamburguer
►  Expandir/Próximo
▼  Dropdown aberto
▲  Dropdown fechado
🔍 Buscar
+  Adicionar
×  Fechar/Deletar
✓  Sucesso
✗  Erro
●  Ativo
○  Inativo
⚠  Alerta
ℹ  Informação
← → ↑ ↓  Navegação
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Listar Livros]
         │
         ├─→ [+ Abrir Novo Livro] ──→ [Tela 02 - Abrir Livro]
         │                                     │
         │                                     └─→ [Abrir Livro] ──→ [Tela 01]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 03 - Visualizar Livro]
         │                               │
         │                               └─→ [Editar] ──→ [Tela 04 - Editar Livro]
         │                                                        │
         │                                                        └─→ [Salvar] ──→ [Tela 03]
         │
         └─→ [Filtros/Busca] ──→ [Tela 01 - Filtrada]
```

---

## Tela 01 - Listar Livros

### UC Relacionado
- **UC01:** Listar Livros
- **Ator:** Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros                          │
│                                                          [+ Abrir Novo] │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Competência ▼]  [Série ▼]  [Status ▼]  [Tipo ▼]             │   │
│  │  Buscar: [_____________] [🔍]            [Limpar Filtros]      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 18 livros encontrados                     [Exportar ▼]    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nº  │ Tipo   │ Série │ Status    │ Folhas  │ Pág  │ Atos │ Ações│   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 026 │ A      │ SEDE  │ ● ABERTO  │ 85/200  │ 170  │ 142  │[👁️][✏️]│   │
│  │     │ Nasc   │       │ Corrente  │ (90%)⚠  │      │      │      │   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 025 │ A      │ SEDE  │ ● FECHADO │ 200/200 │ 400  │ 315  │[👁️]  │   │
│  │     │ Nasc   │       │ 15/11/25  │ (100%)  │      │      │      │   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 018 │ B      │ SEDE  │ ● ABERTO  │ 42/150  │ 84   │ 78   │[👁️][✏️]│   │
│  │     │ Casam  │       │ Corrente  │ (28%)   │      │      │      │   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 009 │ C      │ SEDE  │ ● FECHADO │ 180/200 │ 360  │ 289  │[👁️]  │   │
│  │     │ Óbitos │       │ 08/09/25  │ (90%)   │      │      │      │   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 103 │ NOTAS  │ SEDE  │ ● ABERTO  │ 124/300 │ 248  │ 186  │[👁️][✏️]│   │
│  │     │ Escrit │       │ Corrente  │ (41%)   │      │      │      │   │
│  ├─────┼────────┼───────┼───────────┼─────────┼──────┼──────┼──────┤   │
│  │ 015 │ A      │ DIST1 │ ● ABERTO  │ 62/200  │ 124  │ 98   │[👁️][✏️]│   │
│  │     │ Nasc   │       │           │ (31%)   │      │      │      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│                                         « [1] [2] [3] ... [6] »         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Legenda                                                       │   │
│  │                                                                 │   │
│  │ ● ABERTO - Aceita novos atos                                   │   │
│  │ ● FECHADO - Encerrado (somente consulta)                       │   │
│  │ ⚠ - Livro próximo do limite (>90% folhas)                      │   │
│  │ Corrente - Último livro aberto do tipo/série                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Livros                    │
│                           │
│ Filtros:                  │
│ [Competência      ▼]      │
│ [Série            ▼]      │
│ [Status           ▼]      │
│ [_________] [🔍]          │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro A-026 SEDE     │ │
│ │ Nascimentos          │ │
│ │                      │ │
│ │ ● ABERTO (Corrente)  │ │
│ │ Folhas: 85/200 (90%)⚠│ │
│ │ Páginas: 170         │ │
│ │ Atos: 142            │ │
│ │                      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro A-025 SEDE     │ │
│ │ Nascimentos          │ │
│ │                      │ │
│ │ ● FECHADO            │ │
│ │ Folhas: 200/200      │ │
│ │ Páginas: 400         │ │
│ │ Atos: 315            │ │
│ │                      │ │
│ │ [Ver]                │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro B-018 SEDE     │ │
│ │ Casamentos           │ │
│ │                      │ │
│ │ ● ABERTO (Corrente)  │ │
│ │ Folhas: 42/150 (28%) │ │
│ │ Páginas: 84          │ │
│ │ Atos: 78             │ │
│ │                      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│    [+ Abrir Novo Livro]   │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│      ⏳ Carregando livros...    │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Livros)
```
┌─────────────────────────────────┐
│                                 │
│      📖                         │
│   Nenhum livro encontrado       │
│                                 │
│   A série selecionada ainda não │
│   possui livros cadastrados.    │
│                                 │
│   [+ Abrir Primeiro Livro]      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar livros     │
│                                 │
│   Mensagem: Falha na conexão    │
│   com o servidor.               │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Abrir Novo Livro

### UC Relacionado
- **UC02:** Abrir Novo Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Abrir Novo             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Abrir Novo Livro                                         [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  ┌─ Passo 1: Informações Básicas ──────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Competência *                                          │   │   │
│  │  │  [CIVIL - Registro Civil                         ▼]    │   │   │
│  │  │                                                          │   │   │
│  │  │  Série *                                                │   │   │
│  │  │  [SEDE - Cartório Sede                           ▼]    │   │   │
│  │  │                                                          │   │   │
│  │  │  Tipo de Livro *                                        │   │   │
│  │  │  [Livro A - Nascimentos                          ▼]    │   │   │
│  │  │  ℹ️ Livros do tipo A registram nascimentos              │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Passo 2: Numeração ─────────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Número do Livro *                                      │   │   │
│  │  │  [A-027___]                                             │   │   │
│  │  │  ✓ Número disponível e sequencial                       │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │   │   │
│  │  │  │ ℹ️ Sugestão Automática                          │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │ Último livro: A-026                            │    │   │   │
│  │  │  │ Sugestão: A-027                                │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │ Você pode aceitar ou informar outro número.    │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Passo 3: Configuração de Paginação ────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Modo de Paginação *                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  ◉ Simples (1 folha = 1 página)                        │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────┐            │   │   │
│  │  │  │ [Folha 1: Pag 1]                      │            │   │   │
│  │  │  │ [Folha 2: Pag 2]                      │            │   │   │
│  │  │  │ [Folha 3: Pag 3]                      │            │   │   │
│  │  │  └────────────────────────────────────────┘            │   │   │
│  │  │                                                          │   │   │
│  │  │  ○ Frente e Verso (1 folha = 2 páginas)                │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────┐            │   │   │
│  │  │  │ [Folha 1: Pag 1 (F) | Pag 2 (V)]     │            │   │   │
│  │  │  │ [Folha 2: Pag 3 (F) | Pag 4 (V)]     │            │   │   │
│  │  │  └────────────────────────────────────────┘            │   │   │
│  │  │                                                          │   │   │
│  │  │  ℹ️ Esta configuração não poderá ser alterada após     │   │   │
│  │  │     o registro do primeiro ato no livro.               │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Passo 4: Configurações Opcionais ──────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Limite de Folhas                                       │   │   │
│  │  │  [200_____]                                             │   │   │
│  │  │  ℹ️ Deixe em branco para sem limite                     │   │   │
│  │  │                                                          │   │   │
│  │  │  Observações                                            │   │   │
│  │  │  [_____________________________________________]         │   │   │
│  │  │  [_____________________________________________]         │   │   │
│  │  │  [_____________________________________________]         │   │   │
│  │  │  0 / 500 caracteres                                     │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Atenção                                       │           │   │
│  │  │                                                 │           │   │
│  │  │ • O número do livro não poderá ser alterado    │           │   │
│  │  │   após a criação.                              │           │   │
│  │  │                                                 │           │   │
│  │  │ • A paginação não poderá ser alterada após     │           │   │
│  │  │   o primeiro ato ser registrado.               │           │   │
│  │  │                                                 │           │   │
│  │  │ • Um Termo de Abertura será gerado            │           │   │
│  │  │   automaticamente.                             │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Abrir Livro]                │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Abrir Novo Livro          │
│                           │
│ ─ Informações Básicas ─   │
│                           │
│ Competência *             │
│ [CIVIL            ▼]      │
│                           │
│ Série *                   │
│ [SEDE             ▼]      │
│                           │
│ Tipo de Livro *           │
│ [Livro A - Nasc.  ▼]      │
│ ℹ️ Registra nascimentos    │
│                           │
│ ─ Numeração ─             │
│                           │
│ Número do Livro *         │
│ [A-027_______]            │
│ ✓ Disponível              │
│                           │
│ ℹ️ Último: A-026          │
│    Sugestão: A-027        │
│                           │
│ ─ Paginação ─             │
│                           │
│ ◉ Simples                 │
│   1 folha = 1 página      │
│                           │
│ ○ Frente e Verso          │
│   1 folha = 2 páginas     │
│                           │
│ ─ Opcionais ─             │
│                           │
│ Limite de Folhas          │
│ [200_______]              │
│                           │
│ Observações               │
│ [_______________]         │
│ [_______________]         │
│                           │
│ ⚠️ Número e paginação     │
│    não podem ser          │
│    alterados depois       │
│                           │
│ [Cancelar] [Abrir Livro]  │
│                           │
└───────────────────────────┘
```

### Validação em Tempo Real

#### Número Disponível
```
┌─────────────────────────────────────────┐
│  Número do Livro *                      │
│  [A-027]                                │
│  ✓ Número disponível e sequencial       │
└─────────────────────────────────────────┘
```

#### Número Duplicado
```
┌─────────────────────────────────────────┐
│  Número do Livro *                      │
│  [A-026]                                │
│  ✗ Este número já existe nesta série    │
└─────────────────────────────────────────┘
```

#### Número Fora de Sequência
```
┌─────────────────────────────────────────┐
│  Número do Livro *                      │
│  [A-025]                                │
│  ⚠ Número menor que o último (A-026)    │
│  ℹ️ Confirme se deseja prosseguir       │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Visualizar Livro

### UC Relacionado
- **UC03:** Visualizar Livro
- **Ator:** Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > A-026                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [✏️ Editar] [📄 Termo] [📊]      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌──────────────┐  ┌───────────────────────────────────────┐   │   │
│  │  │              │  │ Livro A-026                           │   │   │
│  │  │     📖       │  │ Nascimentos                           │   │   │
│  │  │              │  │                                       │   │   │
│  │  │   LIVRO A    │  │ Status: ● ABERTO (Corrente)           │   │   │
│  │  │              │  │ Competência: CIVIL - Registro Civil   │   │   │
│  │  │     026      │  │ Série: SEDE - Cartório Sede           │   │   │
│  │  │              │  │                                       │   │   │
│  │  └──────────────┘  └───────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Estatísticas] [Atos] [Termos] [Histórico]    │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Número:           A-026                                │   │   │
│  │  │  Tipo:             Livro A - Nascimentos                │   │   │
│  │  │  Competência:      CIVIL - Registro Civil               │   │   │
│  │  │  Série:            SEDE - Cartório Sede                 │   │   │
│  │  │  Status:           ● ABERTO                             │   │   │
│  │  │  Paginação:        Frente e Verso                       │   │   │
│  │  │  Limite Folhas:    200 folhas                           │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │   │   │
│  │  │  │ 📊 Utilização                                   │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │ Folhas: [████████████████░░░░] 85/200 (42%)    │    │   │   │
│  │  │  │ Páginas: 170 utilizadas                        │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │ ⚠️ Livro próximo do limite (90%)                │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  │  Datas                                                  │   │   │
│  │  │  ─────                                                  │   │   │
│  │  │                                                          │   │   │
│  │  │  Data Abertura:    01/10/2025 09:15:30                 │   │   │
│  │  │  Primeiro Ato:     01/10/2025 14:20:00                 │   │   │
│  │  │  Último Ato:       28/11/2025 16:45:12                 │   │   │
│  │  │  Data Fechamento:  -                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  Observações                                            │   │   │
│  │  │  ────────────                                           │   │   │
│  │  │                                                          │   │   │
│  │  │  Livro de nascimentos da sede. Continuação do A-025.   │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria                                              │   │   │
│  │  │  ─────────                                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:        01/10/2025 09:15:30                 │   │   │
│  │  │  Criado por:       João Silva (joao@cartorio.com)      │   │   │
│  │  │  Última alteração: 15/11/2025 10:30:45                 │   │   │
│  │  │  Alterado por:     Maria Santos (maria@cartorio.com)   │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba: Estatísticas

```
┌─────────────────────────────────────────────────────────────────────┐
│  [Geral] [● Estatísticas] [Atos] [Termos] [Histórico]              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Estatísticas do Livro A-026                                       │
│  ───────────────────────────────────────                           │
│                                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │   📄 Folhas  │  │   📃 Páginas │  │   📝 Atos    │             │
│  │              │  │              │  │              │             │
│  │   85 / 200   │  │      170     │  │     142      │             │
│  │     (42%)    │  │   utilizadas │  │  registrados │             │
│  └──────────────┘  └──────────────┘  └──────────────┘             │
│                                                                     │
│  Utilização de Folhas                                              │
│  ────────────────────                                              │
│                                                                     │
│  [████████████████░░░░] 85/200 (42%)                               │
│                                                                     │
│  ⚠️ Alerta: Livro atingiu 90% da capacidade                        │
│                                                                     │
│  Atos por Período                                                  │
│  ────────────────                                                  │
│                                                                     │
│  Primeiro Ato:  Nº 2025/A-026/0001 em 01/10/2025                  │
│  Último Ato:    Nº 2025/A-026/0142 em 28/11/2025                  │
│                                                                     │
│  Média de Atos                                                     │
│  ──────────────                                                    │
│                                                                     │
│  Por dia:   2,4 atos                                               │
│  Por semana: 16,8 atos                                             │
│  Por mês:   71,0 atos                                              │
│                                                                     │
│  Projeção                                                          │
│  ────────                                                          │
│                                                                     │
│  Estimativa de conclusão: Março/2026                               │
│  (baseado na média atual de registros)                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Aba: Atos

```
┌─────────────────────────────────────────────────────────────────────┐
│  [Geral] [Estatísticas] [● Atos] [Termos] [Histórico]              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Atos do Livro A-026                                               │
│  ───────────────────────────────────────                           │
│                                                                     │
│  Filtros: [Período ▼] [Tipo ▼] [Status ▼] [_______] [🔍]          │
│                                                                     │
│  142 atos encontrados                              [Exportar ▼]    │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Nº Ato      │ Data       │ Tipo        │ Folha  │ Pág │ Ações│   │
│  ├─────────────┼────────────┼─────────────┼────────┼─────┼──────┤   │
│  │ 2025/A-026/ │ 28/11/2025 │ Nascimento  │ 85     │ 170 │ [👁️] │   │
│  │ 0142        │ 16:45      │             │        │     │      │   │
│  ├─────────────┼────────────┼─────────────┼────────┼─────┼──────┤   │
│  │ 2025/A-026/ │ 28/11/2025 │ Nascimento  │ 85     │ 169 │ [👁️] │   │
│  │ 0141        │ 15:20      │             │        │     │      │   │
│  ├─────────────┼────────────┼─────────────┼────────┼─────┼──────┤   │
│  │ 2025/A-026/ │ 27/11/2025 │ Nascimento  │ 84     │ 168 │ [👁️] │   │
│  │ 0140        │ 11:30      │             │        │     │      │   │
│  ├─────────────┼────────────┼─────────────┼────────┼─────┼──────┤   │
│  │ 2025/A-026/ │ 27/11/2025 │ Averbação   │ 84     │ 167 │ [👁️] │   │
│  │ 0139        │ 10:15      │             │        │     │      │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│                               « [1] [2] [3] ... [15] »             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Aba: Termos

```
┌─────────────────────────────────────────────────────────────────────┐
│  [Geral] [Estatísticas] [Atos] [● Termos] [Histórico]              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Termos do Livro A-026                                             │
│  ─────────────────────────────────────                             │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 📄 Termo de Abertura                                        │   │
│  │                                                             │   │
│  │ Status: ✓ Assinado                                         │   │
│  │ Data: 01/10/2025 09:15:30                                  │   │
│  │ Responsável: João Silva                                    │   │
│  │                                                             │   │
│  │ [Visualizar Termo] [Download PDF]                          │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ 📄 Termo de Encerramento                                    │   │
│  │                                                             │   │
│  │ Status: ⚠ Pendente                                          │   │
│  │                                                             │   │
│  │ O livro ainda está ABERTO.                                 │   │
│  │ O termo de encerramento será gerado                        │   │
│  │ automaticamente quando o livro for fechado.                │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Aba: Histórico

```
┌─────────────────────────────────────────────────────────────────────┐
│  [Geral] [Estatísticas] [Atos] [Termos] [● Histórico]              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Histórico do Livro A-026                                          │
│  ────────────────────────────────────                              │
│                                                                     │
│  Timeline de Eventos                                               │
│                                                                     │
│  ○───────────────────────────────────────                          │
│  │ 28/11/2025 16:45:12                                             │
│  │ ✏️ Ato Registrado                                               │
│  │ Ato Nº 2025/A-026/0142 (Nascimento)                            │
│  │ Por: Maria Santos                                               │
│                                                                     │
│  ○───────────────────────────────────────                          │
│  │ 15/11/2025 10:30:45                                             │
│  │ ✏️ Livro Editado                                                │
│  │ Observações atualizadas                                         │
│  │ Por: Maria Santos                                               │
│                                                                     │
│  ○───────────────────────────────────────                          │
│  │ 01/10/2025 14:20:00                                             │
│  │ ✏️ Primeiro Ato Registrado                                      │
│  │ Ato Nº 2025/A-026/0001 (Nascimento)                            │
│  │ Por: João Silva                                                 │
│                                                                     │
│  ●───────────────────────────────────────                          │
│  │ 01/10/2025 09:15:30                                             │
│  │ 📖 Livro Aberto                                                 │
│  │ Livro A-026 criado e aberto                                    │
│  │ Termo de Abertura gerado                                        │
│  │ Por: João Silva                                                 │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Editar Livro

### UC Relacionado
- **UC04:** Editar Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > A-026 > Editar         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Livro A-026                                       [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Campos bloqueados não podem ser alterados                  │   │
│  │                                                                 │   │
│  │  Número (🔒 Bloqueado)                                         │   │
│  │  [A-026                ] (campo desabilitado)                  │   │
│  │  ℹ️ O número do livro não pode ser alterado                    │   │
│  │                                                                 │   │
│  │  Tipo de Livro (🔒 Bloqueado)                                  │   │
│  │  [Livro A - Nascimentos] (campo desabilitado)                  │   │
│  │  ℹ️ O tipo não pode ser alterado após criação                  │   │
│  │                                                                 │   │
│  │  Competência (🔒 Bloqueado)                                    │   │
│  │  [CIVIL - Registro Civil] (campo desabilitado)                 │   │
│  │                                                                 │   │
│  │  Série (🔒 Bloqueado)                                          │   │
│  │  [SEDE - Cartório Sede  ] (campo desabilitado)                 │   │
│  │                                                                 │   │
│  │  Paginação (🔒 Bloqueado)                                      │   │
│  │  [Frente e Verso        ] (campo desabilitado)                 │   │
│  │  ℹ️ Paginação não pode ser alterada (livro possui atos)        │   │
│  │                                                                 │   │
│  │  ─────────────────────────────────────────                     │   │
│  │                                                                 │   │
│  │  Limite de Folhas                                              │   │
│  │  [200_____]                                                    │   │
│  │  ℹ️ Atual: 85 folhas utilizadas. Novo limite deve ser >= 85   │   │
│  │                                                                 │   │
│  │  Observações                                                   │   │
│  │  [Livro de nascimentos da sede. Continuação do A-025.___]      │   │
│  │  [_____________________________________________]                │   │
│  │  [_____________________________________________]                │   │
│  │  62 / 500 caracteres                                           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Informações do Livro                         │           │   │
│  │  │                                                 │           │   │
│  │  │ • Status: ABERTO                               │           │   │
│  │  │ • Atos registrados: 142                        │           │   │
│  │  │ • Folhas utilizadas: 85 de 200                 │           │   │
│  │  │ • Criado em: 01/10/2025 09:15:30               │           │   │
│  │  │ • Criado por: João Silva                       │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alterações]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação: Limite de Folhas

#### Válido (maior que utilizado)
```
┌─────────────────────────────────────────┐
│  Limite de Folhas                       │
│  [250]                                  │
│  ✓ Válido (atual: 85 folhas utilizadas) │
└─────────────────────────────────────────┘
```

#### Inválido (menor que utilizado)
```
┌─────────────────────────────────────────┐
│  Limite de Folhas                       │
│  [50]                                   │
│  ✗ Inválido: livro já possui 85 folhas  │
│     Limite mínimo: 85                   │
└─────────────────────────────────────────┘
```

---

## Modal - Confirmação de Abertura

### Antes de Abrir Livro

```
                ┌─────────────────────────────────────┐
                │ Confirmar Abertura          [×]     │
                ├─────────────────────────────────────┤
                │                                     │
                │  📖 Abrir Novo Livro                │
                │                                     │
                │  Confirme os dados do livro:        │
                │                                     │
                │  • Número: A-027                    │
                │  • Tipo: Livro A - Nascimentos      │
                │  • Competência: CIVIL               │
                │  • Série: SEDE                      │
                │  • Paginação: Frente e Verso        │
                │  • Limite: 200 folhas               │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Ações que serão realizadas│    │
                │  │                             │    │
                │  │ • Livro será criado com     │    │
                │  │   status ABERTO             │    │
                │  │                             │    │
                │  │ • Termo de Abertura será    │    │
                │  │   gerado automaticamente    │    │
                │  │                             │    │
                │  │ • Número não poderá ser     │    │
                │  │   alterado                  │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Abrir]      │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Alerta de Livro Anterior Aberto

```
                ┌─────────────────────────────────────┐
                │ ⚠️ Atenção                    [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Livro Anterior Ainda Aberto        │
                │                                     │
                │  O livro A-026 do tipo              │
                │  "Livro A - Nascimentos" na         │
                │  série SEDE ainda está ABERTO.      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Recomendação:               │    │
                │  │                             │    │
                │  │ Feche o livro A-026 antes   │    │
                │  │ de abrir um novo livro do   │    │
                │  │ mesmo tipo na mesma série.  │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Deseja prosseguir mesmo assim?     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Voltar]  [Fechar A-026]  [Continuar]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Alerta de Número Fora de Sequência

```
                ┌─────────────────────────────────────┐
                │ ⚠️ Número Fora de Sequência   [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  O número informado (A-025) é       │
                │  menor que o último livro           │
                │  cadastrado (A-026).                │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Informação                │    │
                │  │                             │    │
                │  │ Último livro: A-026         │    │
                │  │ Número informado: A-025     │    │
                │  │                             │    │
                │  │ Quebras de sequência podem  │    │
                │  │ causar problemas de         │    │
                │  │ organização.                │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Tem certeza que deseja usar        │
                │  este número?                       │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Usar A-025] │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Sucesso ao Abrir Livro

```
                ┌─────────────────────────────────────┐
                │ ✓ Livro Aberto com Sucesso!   [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Livro criado com sucesso!          │
                │                                     │
                │  • Número: A-027                    │
                │  • Tipo: Livro A - Nascimentos      │
                │  • Status: ABERTO                   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ✓ Termo de Abertura gerado  │    │
                │  │                             │    │
                │  │ O termo está disponível na  │    │
                │  │ aba "Termos" do livro.      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  O livro já está pronto para        │
                │  receber novos atos.                │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Livro]  [Registrar Ato]  [OK] │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erro ao Abrir Livro

```
                ┌─────────────────────────────────────┐
                │ ✗ Erro ao Abrir Livro         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível abrir o livro.    │
                │                                     │
                │  Erro: Número A-027 já existe na    │
                │  série SEDE.                        │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes técnicos:          │    │
                │  │ HTTP 409 Conflict           │    │
                │  │ duplicate_book_number       │    │
                │  │                             │    │
                │  │ Sugestão: Use o número      │    │
                │  │ A-028                       │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Detalhes]    [Tentar Novamente]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Salvo!       │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Livro aberto!  │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Livro Aberto:
┌─────────────────────────────┐
│ ✓ Livro A-027 aberto!       │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Alterações Salvas:
┌─────────────────────────────┐
│ ✓ Alterações salvas         │
│ [×]                         │
└─────────────────────────────┘

Erro - Número Duplicado:
┌─────────────────────────────┐
│ ✗ Número já existe          │
│ [×]                         │
└─────────────────────────────┘

Aviso - Livro Anterior Aberto:
┌─────────────────────────────┐
│ ⚠ Livro anterior aberto     │
│ [×]                         │
└─────────────────────────────┘

Informação - Validando:
┌─────────────────────────────┐
│ ℹ️ Validando número...       │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Gestão de Livros > Livros > A-026
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »
```

### Tabs (Abas)
```
[● Geral] [Estatísticas] [Atos] [Termos] [Histórico]
───────────────────────────────────────────────────
Conteúdo da aba Geral...
```

### Badge de Status
```
● ABERTO      Status verde
● FECHADO     Status amarelo
● ARQUIVADO   Status cinza
```

### Progress Bar (Utilização)
```
Folhas: [████████████████░░░░] 85/200 (42%)
```

### Cards de Estatísticas
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   📄 Folhas  │  │   📃 Páginas │  │   📝 Atos    │
│              │  │              │  │              │
│   85 / 200   │  │      170     │  │     142      │
│     (42%)    │  │   utilizadas │  │  registrados │
└──────────────┘  └──────────────┘  └──────────────┘
```

### Timeline de Histórico
```
○───────────────────────────────────────
│ 28/11/2025 16:45:12
│ ✏️ Ato Registrado
│ Ato Nº 2025/A-026/0142
│ Por: Maria Santos
│
●───────────────────────────────────────
│ 01/10/2025 09:15:30
│ 📖 Livro Aberto
│ Por: João Silva
```

### Info Box
```
┌─────────────────────────────────────────┐
│ ℹ️ Informação                            │
│                                         │
│ • O número do livro não pode ser        │
│   alterado após a criação.              │
│                                         │
│ • A paginação não pode ser alterada     │
│   após o primeiro ato.                  │
└─────────────────────────────────────────┘
```

### Alert Box
```
┌─────────────────────────────────────────┐
│ ⚠️ Atenção                               │
│                                         │
│ Livro próximo do limite (90%)           │
│                                         │
│ Considere fechar este livro e abrir     │
│ um novo.                                │
└─────────────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Layout

#### Desktop (Cards 3 colunas)
```
┌──────────┬──────────┬──────────┐
│  Folhas  │ Páginas  │   Atos   │
└──────────┴──────────┴──────────┘
```

#### Tablet (Cards 2 colunas)
```
┌──────────┬──────────┐
│  Folhas  │ Páginas  │
├──────────┴──────────┤
│       Atos          │
└─────────────────────┘
```

#### Mobile (Cards 1 coluna)
```
┌──────────┐
│  Folhas  │
├──────────┤
│ Páginas  │
├──────────┤
│   Atos   │
└──────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/selects
Space     : Marca checkbox/radio
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual azul)
```

### Labels e ARIA

- Todos os campos devem ter labels associados
- Campos obrigatórios indicados com asterisco (*)
- Mensagens de erro associadas aos campos (aria-describedby)
- Modais com aria-modal="true"
- Botões com aria-label descritivo

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **UI Library:** Material-UI ou Fuse Theme Components
- **Ícones:** Material Icons
- **Validação:** React Hook Form + Zod
- **Estado:** React Query para dados do servidor

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Status ABERTO: Verde (#4caf50)
  - Status FECHADO: Amarelo/Âmbar (#ffc107)
  - Status ARQUIVADO: Cinza (#9e9e9e)
  - Alerta: Vermelho (#f44336)
  - Warning: Laranja (#ff9800)
- **Tipografia:** Roboto (padrão Fuse)
- **Animações:** Transições suaves (200-300ms)

### Validações Frontend

**Número do Livro:**
- Obrigatório
- Validação em tempo real (debounce 500ms)
- Verificar duplicidade via API
- Alertar se fora de sequência

**Limite de Folhas:**
- Opcional
- Se preenchido, deve ser >= folhas utilizadas (em edição)
- Número inteiro positivo

**Observações:**
- Opcional
- Máximo 500 caracteres
- Contador de caracteres em tempo real

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Validação em tempo real quando possível
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para ações críticas (abrir livro)
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Acessibilidade WCAG 2.1 AA
- [ ] Toast notifications com auto-dismiss (4s)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
