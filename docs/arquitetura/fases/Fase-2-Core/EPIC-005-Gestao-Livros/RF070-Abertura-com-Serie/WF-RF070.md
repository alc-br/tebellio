# Wireframes - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF070 - Abertura com Serie]
**UC Relacionado:** [UC-RF070]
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
🔒 Bloqueado
```

---

## Navegação entre Telas

### Fluxo Principal - UC01

```
[Tela 01 - Abertura de Livro: Selecionar Série]
         │
         ├─→ [Criar Nova Série] ──→ [RF005 - Gestão de Séries]
         │
         └─→ [Série Selecionada] ──→ [Tela 02 - Formulário de Abertura]
                                              │
                                              └─→ [Salvar] ──→ [Tela 03 - Listagem de Livros]
```

### Fluxo UC03 - Visualização

```
[Tela 03 - Listagem de Livros]
         │
         ├─→ [Filtrar por Série] ──→ [Tela 03 - Lista Filtrada]
         │
         └─→ [Visualização em Árvore] ──→ [Tela 04 - Visualização Agrupada]
```

### Fluxo UC04 - Transferência

```
[Tela 03 - Listagem de Livros]
         │
         └─→ [Transferir] ──→ [Tela 05 - Formulário de Transferência]
                                      │
                                      └─→ [Confirmar] ──→ [Modal Confirmação]
                                                                │
                                                                └─→ [Tela 03]
```

---

## Tela 01 - Abertura de Livro: Selecionar Série

### UC Relacionado
- **UC01:** Vincular Livro a Serie
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Abertura de Livro                         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Abertura de Livro - Passo 1 de 3                        [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso: [████░░░░░░░░░░░░] 33% (Passo 1 de 3)             │   │
│  │                                                                 │   │
│  │  ● Passo 1: Selecionar Série (Em Andamento)                   │   │
│  │  ○ Passo 2: Informações do Livro                              │   │
│  │  ○ Passo 3: Confirmação                                       │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Selecione a Série para o Livro                               │   │
│  │                                                                 │   │
│  │  Competência *                                                 │   │
│  │  [CIVIL - Registro Civil                             ▼]       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Séries Disponíveis para CIVIL                │           │   │
│  │  │                                                 │           │   │
│  │  │ A série define o namespace de armazenamento.   │           │   │
│  │  │ Livros em séries diferentes podem ter o mesmo  │           │   │
│  │  │ número.                                         │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Série *                                                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ◉ SEDE                                    (Padrão)      │   │   │
│  │  │   Código: SEDE                                          │   │   │
│  │  │   Descrição: Série principal da Sede                    │   │   │
│  │  │   Livros ativos: 12                                     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │ ○ DISTRITO-01                                           │   │   │
│  │  │   Código: DISTRITO-01                                   │   │   │
│  │  │   Descrição: Distrito de Santo Antônio                  │   │   │
│  │  │   Livros ativos: 5                                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │ ○ DISTRITO-02                                           │   │   │
│  │  │   Código: DISTRITO-02                                   │   │   │
│  │  │   Descrição: Distrito de São José                       │   │   │
│  │  │   Livros ativos: 3                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [+ Criar Nova Série]                                          │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📊 Próximo número disponível na SEDE:           │           │   │
│  │  │                                                 │           │   │
│  │  │ • Livro A: 003                                 │           │   │
│  │  │ • Livro B: 002                                 │           │   │
│  │  │ • Livro C: 001                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Próximo: Dados do Livro →]  │   │
│  │                                                                 │   │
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
│ Abertura de Livro         │
│ Passo 1 de 3              │
│                           │
│ [████░░░░░░] 33%          │
│                           │
│ Competência *             │
│ [CIVIL            ▼]      │
│                           │
│ Série *                   │
│                           │
│ ┌───────────────────────┐ │
│ │ ◉ SEDE (Padrão)      │ │
│ │   12 livros ativos   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ DISTRITO-01        │ │
│ │   5 livros ativos    │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ DISTRITO-02        │ │
│ │   3 livros ativos    │ │
│ └───────────────────────┘ │
│                           │
│ [+ Criar Nova Série]      │
│                           │
│ ℹ️ Próximo disponível:    │
│ Livro A: 003              │
│                           │
│ [Cancelar] [Próximo →]    │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│     ⏳ Carregando séries...     │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Séries)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhuma série encontrada      │
│   para esta competência         │
│                                 │
│   É necessário criar uma série  │
│   antes de abrir livros.        │
│                                 │
│   [+ Criar Primeira Série]      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar séries     │
│                                 │
│   Mensagem: Falha na conexão    │
│   com o servidor.               │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Série Única (Auto-seleção)
```
┌─────────────────────────────────────────────────────────────┐
│  Selecione a Série para o Livro                            │
│                                                             │
│  Competência *                                              │
│  [CIVIL - Registro Civil                             ▼]    │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ ✓ Série selecionada automaticamente                │    │
│  │                                                     │    │
│  │ Esta competência possui apenas uma série ativa.    │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                             │
│  Série * (Selecionada Automaticamente)                      │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ ◉ SEDE                                    (Única)  │    │
│  │   Código: SEDE                                      │    │
│  │   Descrição: Série principal da Sede                │    │
│  │   Livros ativos: 12                                 │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                             │
│  [Cancelar]              [Próximo: Dados do Livro →]       │
└─────────────────────────────────────────────────────────────┘
```

---

## Tela 02 - Formulário de Abertura de Livro (com Série)

### UC Relacionado
- **UC01:** Vincular Livro a Serie
- **UC02:** Validar Unicidade na Serie
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Abertura de Livro                         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Abertura de Livro - Passo 2 de 3                        [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso: [████████░░░░░░] 66% (Passo 2 de 3)               │   │
│  │                                                                 │   │
│  │  ✓ Passo 1: Selecionar Série (Concluído)                      │   │
│  │  ● Passo 2: Informações do Livro (Em Andamento)               │   │
│  │  ○ Passo 3: Confirmação                                       │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📋 Série Selecionada                            │           │   │
│  │  │                                                 │           │   │
│  │  │ Competência: CIVIL - Registro Civil            │           │   │
│  │  │ Série: SEDE (Série principal da Sede)          │           │   │
│  │  │ Namespace: /tenant/CIVIL/SEDE/                 │           │   │
│  │  │                                     [← Alterar] │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Tipo de Livro *                                               │   │
│  │  [Livro A - Nascimentos                           ▼]           │   │
│  │                                                                 │   │
│  │  Número do Livro *                                             │   │
│  │  [003___]  ← Sistema sugeriu automaticamente                  │   │
│  │  ✓ Número disponível na série SEDE                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Validação de Unicidade                       │           │   │
│  │  │                                                 │           │   │
│  │  │ Regra: UNIQUE(tenant, competencia, serie,      │           │   │
│  │  │              tipo_livro, numero)               │           │   │
│  │  │                                                 │           │   │
│  │  │ Livros existentes na SEDE/Livro A:             │           │   │
│  │  │ • 001 (Fechado)                                │           │   │
│  │  │ • 002 (Aberto)                                 │           │   │
│  │  │ • 003 (Disponível) ✓                           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Data de Abertura *                                            │   │
│  │  [01/12/2025____]                                              │   │
│  │                                                                 │   │
│  │  Observações                                                   │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações Avançadas                    [▼]  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Paginação:                                     │           │   │
│  │  │  ◉ Simples    ○ Frente/Verso                   │           │   │
│  │  │                                                 │           │   │
│  │  │  Limite de Folhas: [200_____] (Opcional)       │           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Gerar Termo de Abertura Automaticamente     │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📂 Estrutura de Armazenamento                   │           │   │
│  │  │                                                 │           │   │
│  │  │ /tenant-uuid-123/                              │           │   │
│  │  │   /CIVIL/                                      │           │   │
│  │  │     /SEDE/                                     │           │   │
│  │  │       /LIVRO_A/                                │           │   │
│  │  │         /003/                                  │           │   │
│  │  │           /paginas/                            │           │   │
│  │  │           /termos/                             │           │   │
│  │  │           /metadata.json                       │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [← Voltar]              [Próximo: Confirmação →]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real - Número Disponível

```
┌─────────────────────────────────────────┐
│  Número do Livro *                      │
│  [003]                                  │
│  ✓ Número disponível na série SEDE      │
└─────────────────────────────────────────┘
```

### Validação em Tempo Real - Número Duplicado

```
┌─────────────────────────────────────────┐
│  Número do Livro *                      │
│  [001]                                  │
│  ✗ Número já existe na série SEDE       │
│  (Livro A 001 - Fechado em 15/01/2025) │
│                                         │
│  Sugestão: 003                          │
└─────────────────────────────────────────┘
```

### Validação em Tempo Real - Número em Outra Série (Permitido)

```
┌─────────────────────────────────────────────────────┐
│  Número do Livro *                                  │
│  [001]                                              │
│  ✓ Número disponível na série SEDE                  │
│                                                     │
│  ℹ️ Livro A 001 existe em DISTRITO-01, mas está     │
│     permitido pois são séries diferentes.           │
└─────────────────────────────────────────────────────┘
```

---

## Tela 03 - Listagem de Livros (com Filtro por Série)

### UC Relacionado
- **UC03:** Listar Livros por Serie
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Gestão de Livros                          │
│                                                                 [+ Novo]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Competência ▼]  [Série ▼]  [Tipo de Livro ▼]  [Status ▼]    │   │
│  │                                                                 │   │
│  │  [_______________] [🔍 Buscar]  [Limpar Filtros]               │   │
│  │                                                                 │   │
│  │  ☐ Visualizar em Árvore (agrupar por série)                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 18 livros encontrados                    [Exportar ▼]     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ☑ │ Série │ Tipo │ Número │ Status │ Abertura │ Ações          │   │
│  ├───┼───────┼──────┼────────┼────────┼──────────┼────────────────┤   │
│  │ ☐ │ SEDE  │ A    │ 001    │ Fechado│ 15/01/25 │ [👁️] [📋]      │   │
│  │ ☐ │ SEDE  │ A    │ 002    │ ● Aberto│ 20/03/25 │ [✏️] [🗑️] [↔️]  │   │
│  │ ☐ │ SEDE  │ A    │ 003    │ ● Aberto│ 01/12/25 │ [✏️] [🗑️] [↔️]  │   │
│  │ ☐ │ SEDE  │ B    │ 001    │ ● Aberto│ 10/02/25 │ [✏️] [🗑️] [↔️]  │   │
│  │ ☐ │ DIST-01│ A   │ 001    │ ● Aberto│ 15/04/25 │ [✏️] [🗑️] [↔️]  │   │
│  │ ☐ │ DIST-01│ A   │ 002    │ ● Aberto│ 20/06/25 │ [✏️] [🗑️] [↔️]  │   │
│  │ ☐ │ DIST-02│ A   │ 001    │ ● Aberto│ 01/08/25 │ [✏️] [🗑️] [↔️]  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Legenda Ações:                                                        │
│  👁️ Visualizar | ✏️ Editar | 🗑️ Excluir | ↔️ Transferir Série | 📋 Termo│
│                                                                         │
│  [Ações em lote ▼]                      « [1] [2] [3] ... [5] »        │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Gestão de Livros          │
│                           │
│ Filtros:                  │
│ [Competência      ▼]      │
│ [Série            ▼]      │
│ [Tipo             ▼]      │
│ [Status           ▼]      │
│ [___________] [🔍]        │
│                           │
│ 18 resultados             │
│                           │
│ ┌───────────────────────┐ │
│ │ Série: SEDE          │ │
│ │ Livro A - 001        │ │
│ │ Status: Fechado      │ │
│ │ Abertura: 15/01/25   │ │
│ │ [Ver] [Termo]        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Série: SEDE          │ │
│ │ Livro A - 002        │ │
│ │ Status: ● Aberto     │ │
│ │ Abertura: 20/03/25   │ │
│ │ [Editar] [Transfer.] │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│      [+ Novo Livro]       │
│                           │
└───────────────────────────┘
```

### Filtro por Série - Dropdown Expandido

```
┌─────────────────────────────────────────┐
│  [Série                           ▼]    │
│  ┌───────────────────────────────────┐  │
│  │ ◉ Todas as Séries                │  │
│  ├───────────────────────────────────┤  │
│  │ ○ SEDE (12 livros)               │  │
│  │ ○ DISTRITO-01 (5 livros)         │  │
│  │ ○ DISTRITO-02 (3 livros)         │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│     ⏳ Carregando livros...     │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Livros)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum livro encontrado       │
│   para os filtros selecionados  │
│                                 │
│   [Limpar Filtros]              │
│   [+ Abrir Novo Livro]          │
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

## Tela 04 - Visualização Agrupada por Série (Árvore)

### UC Relacionado
- **UC03:** Listar Livros por Serie (Visualização em Árvore)
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Gestão de Livros > Visualização em Árvore │
│                                                                 [+ Novo]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Competência ▼]  [Tipo de Livro ▼]  [Status ▼]               │   │
│  │                                                                 │   │
│  │  [_______________] [🔍 Buscar]  [Limpar Filtros]               │   │
│  │                                                                 │   │
│  │  ☑ Visualizar em Árvore (agrupar por série)                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Competência: CIVIL - Registro Civil                                   │
│  18 livros em 3 séries                               [Exportar ▼]      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │  ▼ 📁 Série: SEDE (12 livros)                                  │   │
│  │     Código: SEDE | Descrição: Série principal da Sede          │   │
│  │     ────────────────────────────────────────────────────        │   │
│  │     ├─► ▼ Livro A - Nascimentos (3 livros)                     │   │
│  │     │      │                                                    │   │
│  │     │      ├─► 001 | Fechado | 15/01/25 | [👁️] [📋]           │   │
│  │     │      ├─► 002 | ● Aberto | 20/03/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │      └─► 003 | ● Aberto | 01/12/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │                                                            │   │
│  │     ├─► ▼ Livro B - Casamentos (2 livros)                      │   │
│  │     │      │                                                    │   │
│  │     │      ├─► 001 | ● Aberto | 10/02/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │      └─► 002 | ● Aberto | 15/05/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │                                                            │   │
│  │     └─► ▼ Livro C - Óbitos (7 livros)                          │   │
│  │            ├─► 001 | ● Aberto | 05/01/25 | [✏️] [🗑️] [↔️]      │   │
│  │            ├─► 002 | ● Aberto | 10/03/25 | [✏️] [🗑️] [↔️]      │   │
│  │            └─► ... (mais 5 livros)                              │   │
│  │                                                                 │   │
│  │  ▼ 📁 Série: DISTRITO-01 (5 livros)                            │   │
│  │     Código: DISTRITO-01 | Distrito de Santo Antônio            │   │
│  │     ────────────────────────────────────────────────────        │   │
│  │     ├─► ▼ Livro A - Nascimentos (2 livros)                     │   │
│  │     │      │                                                    │   │
│  │     │      ├─► 001 | ● Aberto | 15/04/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │      └─► 002 | ● Aberto | 20/06/25 | [✏️] [🗑️] [↔️]      │   │
│  │     │                                                            │   │
│  │     └─► ▼ Livro B - Casamentos (3 livros)                      │   │
│  │            ├─► 001 | ● Aberto | 05/05/25 | [✏️] [🗑️] [↔️]      │   │
│  │            ├─► 002 | ● Aberto | 10/07/25 | [✏️] [🗑️] [↔️]      │   │
│  │            └─► 003 | ● Aberto | 15/09/25 | [✏️] [🗑️] [↔️]      │   │
│  │                                                                 │   │
│  │  ▼ 📁 Série: DISTRITO-02 (3 livros)                            │   │
│  │     Código: DISTRITO-02 | Distrito de São José                 │   │
│  │     ────────────────────────────────────────────────────        │   │
│  │     └─► ▼ Livro A - Nascimentos (3 livros)                     │   │
│  │            │                                                    │   │
│  │            ├─► 001 | ● Aberto | 01/08/25 | [✏️] [🗑️] [↔️]      │   │
│  │            ├─► 002 | ● Aberto | 15/09/25 | [✏️] [🗑️] [↔️]      │   │
│  │            └─► 003 | ● Aberto | 20/10/25 | [✏️] [🗑️] [↔️]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ℹ️ Clique em ▼ para expandir/colapsar grupos                          │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Livros por Série          │
│                           │
│ CIVIL - 18 livros         │
│                           │
│ ▼ 📁 SEDE (12)            │
│   ▼ Livro A (3)          │
│     001 - Fechado        │
│     [Ver] [Termo]        │
│                           │
│     002 - ● Aberto       │
│     [Editar] [Trans.]    │
│                           │
│     003 - ● Aberto       │
│     [Editar] [Trans.]    │
│                           │
│   ▼ Livro B (2)          │
│     001 - ● Aberto       │
│     002 - ● Aberto       │
│                           │
│ ▼ 📁 DISTRITO-01 (5)      │
│   ▼ Livro A (2)          │
│     001 - ● Aberto       │
│     002 - ● Aberto       │
│                           │
│      [+ Novo Livro]       │
│                           │
└───────────────────────────┘
```

---

## Tela 05 - Formulário de Transferência entre Séries

### UC Relacionado
- **UC04:** Transferir Livro entre Series
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Gestão > Transferir Livro                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Transferir Livro entre Séries                            [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📋 Livro Atual                                  │           │   │
│  │  │                                                 │           │   │
│  │  │ Competência: CIVIL - Registro Civil            │           │   │
│  │  │ Série Origem: SEDE                             │           │   │
│  │  │ Tipo: Livro A - Nascimentos                    │           │   │
│  │  │ Número: 002                                    │           │   │
│  │  │ Status: ● Aberto (15 atos registrados)         │           │   │
│  │  │ Abertura: 20/03/2025                           │           │   │
│  │  │                                                 │           │   │
│  │  │ Namespace Atual:                               │           │   │
│  │  │ /tenant/CIVIL/SEDE/LIVRO_A/002/                │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ⚠️ Atenção: Esta operação moverá todos os arquivos e          │   │
│  │     atualizará as referências do livro.                        │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Configurações de Transferência                          │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Série Origem (Bloqueado)                              │   │   │
│  │  │  [SEDE                           ] 🔒                  │   │   │
│  │  │                                                         │   │   │
│  │  │  Série Destino *                                       │   │   │
│  │  │  [Selecione a série destino                     ▼]     │   │   │
│  │  │                                                         │   │   │
│  │  │  ☑ Manter o número 002 (se disponível na série destino)│   │   │
│  │  │                                                         │   │   │
│  │  │  Novo Número (se não manter ou se houver conflito)     │   │   │
│  │  │  [___]  (Sugestão automática após selecionar série)    │   │   │
│  │  │                                                         │   │   │
│  │  │  Justificativa *                                       │   │   │
│  │  │  [___________________________________________________]  │   │   │
│  │  │  [___________________________________________________]  │   │   │
│  │  │  [___________________________________________________]  │   │   │
│  │  │  0 / 500 caracteres                                    │   │   │
│  │  │  ℹ️ Explique o motivo da transferência (obrigatório)   │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Validar Transferência]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Série Destino Selecionada - Preview

```
┌─────────────────────────────────────────────────────────────────────┐
│  Série Destino *                                                    │
│  [DISTRITO-01 - Distrito de Santo Antônio            ▼]             │
│                                                                     │
│  ┌─────────────────────────────────────────────────┐               │
│  │ 📊 Validação de Transferência                   │               │
│  │                                                 │               │
│  │ ✓ Série destino ativa                          │               │
│  │ ✓ Tipo de Livro permitido na série             │               │
│  │ ✗ Número 002 já existe em DISTRITO-01          │               │
│  │   (Livro A 002 - Aberto em 20/06/25)           │               │
│  │                                                 │               │
│  │ Próximo número disponível: 003                 │               │
│  └─────────────────────────────────────────────────┘               │
│                                                                     │
│  ☐ Manter o número 002 (BLOQUEADO - já existe)                     │
│                                                                     │
│  Novo Número *                                                      │
│  [003___]  ✓ Número disponível em DISTRITO-01                      │
│                                                                     │
│  Novo Namespace:                                                    │
│  /tenant/CIVIL/DISTRITO-01/LIVRO_A/003/                             │
└─────────────────────────────────────────────────────────────────────┘
```

### Série Destino com Número Disponível

```
┌─────────────────────────────────────────────────────────────────────┐
│  Série Destino *                                                    │
│  [DISTRITO-02 - Distrito de São José                 ▼]             │
│                                                                     │
│  ┌─────────────────────────────────────────────────┐               │
│  │ 📊 Validação de Transferência                   │               │
│  │                                                 │               │
│  │ ✓ Série destino ativa                          │               │
│  │ ✓ Tipo de Livro permitido na série             │               │
│  │ ✓ Número 002 disponível em DISTRITO-02         │               │
│  │                                                 │               │
│  │ Você pode manter o número 002                  │               │
│  └─────────────────────────────────────────────────┘               │
│                                                                     │
│  ☑ Manter o número 002                                             │
│                                                                     │
│  Novo Namespace:                                                    │
│  /tenant/CIVIL/DISTRITO-02/LIVRO_A/002/                             │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Transferência

### Modal de Confirmação

```
                ┌─────────────────────────────────────────────────┐
                │ Confirmar Transferência de Livro          [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ⚠️ Atenção: Operação Crítica                   │
                │                                                 │
                │  Você está prestes a transferir:                │
                │                                                 │
                │  ┌─────────────────────────────────────────┐    │
                │  │ DE:                                     │    │
                │  │ Série: SEDE                             │    │
                │  │ Livro: A - 002 (Nascimentos)            │    │
                │  │ Namespace: /tenant/CIVIL/SEDE/LIVRO_A/002│   │
                │  │                                         │    │
                │  │ PARA:                                   │    │
                │  │ Série: DISTRITO-01                      │    │
                │  │ Livro: A - 003 (Nascimentos)            │    │
                │  │ Namespace: /tenant/CIVIL/DISTRITO-01/   │    │
                │  │            LIVRO_A/003                  │    │
                │  └─────────────────────────────────────────┘    │
                │                                                 │
                │  Ações que serão executadas:                    │
                │  • Mover 15 atos registrados                    │
                │  • Mover arquivos de termos e páginas           │
                │  • Atualizar todas as referências               │
                │  • Registrar histórico de transferência         │
                │                                                 │
                │  ┌─────────────────────────────────────────┐    │
                │  │ ⚠️ Esta ação é irreversível!            │    │
                │  │                                         │    │
                │  │ Confirme digitando: TRANSFERIR          │    │
                │  │ [_____________________________]         │    │
                │  └─────────────────────────────────────────┘    │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │     [Cancelar]    [Confirmar Transferência]     │
                │                        (Desabilitado até        │
                │                         digitação correta)      │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal de Progresso da Transferência

```
                ┌─────────────────────────────────────────────────┐
                │ Transferindo Livro...                           │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ⏳ Transferência em andamento                  │
                │                                                 │
                │  [████████████████░░░░] 80%                     │
                │                                                 │
                │  Etapas:                                        │
                │  ✓ Validação concluída                          │
                │  ✓ Backup criado                                │
                │  ✓ Arquivos movidos (120 de 150)                │
                │  ⏳ Atualizando referências...                   │
                │  ○ Registrando histórico                        │
                │                                                 │
                │  Não feche esta janela.                         │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal de Sucesso

```
                ┌─────────────────────────────────────────────────┐
                │ Transferência Concluída!                  [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │           ✓                                     │
                │                                                 │
                │  Livro transferido com sucesso!                 │
                │                                                 │
                │  Livro A 003 agora está na série DISTRITO-01    │
                │                                                 │
                │  Resumo da operação:                            │
                │  • 15 atos transferidos                         │
                │  • 150 arquivos movidos                         │
                │  • Namespace atualizado                         │
                │  • Histórico registrado                         │
                │                                                 │
                │  Novo caminho:                                  │
                │  /tenant/CIVIL/DISTRITO-01/LIVRO_A/003/         │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  [Ver Histórico]            [OK]                │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal de Erro

```
                ┌─────────────────────────────────────────────────┐
                │ Erro na Transferência                     [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │           ✗                                     │
                │                                                 │
                │  Não foi possível transferir o livro.           │
                │                                                 │
                │  Erro: Conflito detectado durante a movimentação│
                │  de arquivos.                                   │
                │                                                 │
                │  ┌─────────────────────────────────────────┐    │
                │  │ Detalhes técnicos:                      │    │
                │  │                                         │    │
                │  │ • Etapa: Movendo arquivos               │    │
                │  │ • Código: ERR_FILE_CONFLICT             │    │
                │  │ • Arquivo: termo_abertura.pdf           │    │
                │  │ • Motivo: Arquivo já existe no destino  │    │
                │  │                                         │    │
                │  │ Nenhuma alteração foi realizada.        │    │
                │  │ O livro permanece na série original.    │    │
                │  └─────────────────────────────────────────┘    │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  [Ver Logs]    [Tentar Novamente]    [Fechar]   │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal de Alerta - Livro com Atos Registrados

```
                ┌─────────────────────────────────────────────────┐
                │ Alerta: Livro com Atos                    [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ⚠️ Atenção                                      │
                │                                                 │
                │  Este livro possui 15 atos registrados.         │
                │                                                 │
                │  Impactos da transferência:                     │
                │                                                 │
                │  • Todos os atos serão movidos                  │
                │  • Referências de protocolo serão atualizadas   │
                │  • Certidões emitidas manterão validade         │
                │  • Histórico de auditoria será preservado       │
                │                                                 │
                │  ┌─────────────────────────────────────────┐    │
                │  │ ℹ️ Recomendação                         │    │
                │  │                                         │    │
                │  │ Certifique-se de que não há atos em     │    │
                │  │ processamento antes de continuar.       │    │
                │  └─────────────────────────────────────────┘    │
                │                                                 │
                │  Deseja continuar mesmo assim?                  │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │     [Cancelar]    [Sim, Continuar]              │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Transferido! │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Transferido!   │ │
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
┌─────────────────────────────────┐
│ ✓ Livro A 003 aberto com sucesso│
│ Série: SEDE                     │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Livro Transferido:
┌─────────────────────────────────┐
│ ✓ Livro transferido para        │
│ DISTRITO-01 como número 003     │
│ [×]                             │
└─────────────────────────────────┘

Erro - Número Duplicado:
┌─────────────────────────────────┐
│ ✗ Número já existe na série     │
│ Tente: 003                      │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Validação:
┌─────────────────────────────────┐
│ ⚠ Preencha a série antes de     │
│ continuar                       │
│ [×]                             │
└─────────────────────────────────┘

Informação:
┌─────────────────────────────────┐
│ ℹ️ Série auto-selecionada        │
│ (única disponível)              │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Livros > Gestão de Livros > Abertura
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »

Ou com números de página:
« [1] [2] [3] [4] [5] »
```

### Seletor de Série (Card Style)

```
┌─────────────────────────────────────────────────────────┐
│ ◉ SEDE                                    (Padrão)      │
│   Código: SEDE                                          │
│   Descrição: Série principal da Sede                    │
│   Livros ativos: 12                                     │
│   Próximo número disponível: Livro A - 003              │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ ○ DISTRITO-01                                           │
│   Código: DISTRITO-01                                   │
│   Descrição: Distrito de Santo Antônio                  │
│   Livros ativos: 5                                      │
│   Próximo número disponível: Livro A - 003              │
└─────────────────────────────────────────────────────────┘
```

### Indicador de Namespace

```
┌─────────────────────────────────────────────────┐
│ 📂 Estrutura de Armazenamento                   │
│                                                 │
│ /tenant-uuid-123/                              │
│   /CIVIL/                                      │
│     /SEDE/                                     │
│       /LIVRO_A/                                │
│         /003/                                  │
│           /paginas/                            │
│           /termos/                             │
│           /metadata.json                       │
└─────────────────────────────────────────────────┘
```

### Progress Bar - Wizard

```
Passo 1:
[████░░░░░░░░░░░░] 33% (Passo 1 de 3)

Passo 2:
[████████░░░░░░] 66% (Passo 2 de 3)

Passo 3:
[████████████████] 100% (Passo 3 de 3)

Com etapas:
[✓ Série] [✓ Dados] [⏳ Confirmação]
```

### Tags/Badges

```
Séries:
[● SEDE] [DISTRITO-01] [DISTRITO-02]

Status:
[● Aberto] [Fechado] [⚠️ Pendente] [✓ Concluído]

Tipos:
[Livro A] [Livro B] [Livro C]
```

### Árvore de Séries (Tree View)

```
▼ 📁 Série: SEDE (12 livros)
  ├─► ▼ Livro A (3)
  │     ├─► 001 - Fechado
  │     ├─► 002 - ● Aberto
  │     └─► 003 - ● Aberto
  ├─► ▼ Livro B (2)
  │     ├─► 001 - ● Aberto
  │     └─► 002 - ● Aberto
  └─► ▼ Livro C (7)
        └─► ...

▼ 📁 Série: DISTRITO-01 (5 livros)
  ├─► ▼ Livro A (2)
  └─► ▼ Livro B (3)
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Layout - Seletor de Série

#### Desktop (Cards em Grid)
```
┌──────────────┬──────────────┬──────────────┐
│  ◉ SEDE      │  ○ DISTRITO-01│  ○ DISTRITO-02│
│  12 livros   │  5 livros    │  3 livros    │
└──────────────┴──────────────┴──────────────┘
```

#### Tablet (2 colunas)
```
┌──────────────┬──────────────┐
│  ◉ SEDE      │  ○ DISTRITO-01│
│  12 livros   │  5 livros    │
├──────────────┼──────────────┤
│  ○ DISTRITO-02│              │
│  3 livros    │              │
└──────────────┴──────────────┘
```

#### Mobile (1 coluna - Stack)
```
┌──────────────┐
│  ◉ SEDE      │
│  12 livros   │
├──────────────┤
│  ○ DISTRITO-01│
│  5 livros    │
├──────────────┤
│  ○ DISTRITO-02│
│  3 livros    │
└──────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e séries
Shift+Tab : Volta campo anterior
Enter     : Confirma seleção de série/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas de séries
Space     : Marca radio button de série
```

### Indicadores de Foco

```
Série sem foco:
┌─────────────────────────────────────┐
│ ○ DISTRITO-01                       │
│   Distrito de Santo Antônio         │
└─────────────────────────────────────┘

Série com foco:
┌═════════════════════════════════════┐
║ ◉ SEDE (FOCO ATIVO)                 ║
║   Série principal da Sede           ║
└═════════════════════════════════════┘
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular (já definido no projeto)
- **Backend:** Python (FastAPI ou Django)
- **Banco:** PostgreSQL
- **UI Library:** Angular Material ou PrimeNG (compatível com Fuse)
- **Ícones:** Material Icons ou Font Awesome

### Validações em Tempo Real

#### Unicidade de Número
```javascript
// Debounce de 500ms após digitação
onNumeroChange(numero: string, serieId: string, tipoLivroId: string) {
  // Valida: UNIQUE(tenant, competencia, serie, tipo_livro, numero)
  validarUnicidade(numero, serieId, tipoLivroId)
    .then(disponivel => {
      if (disponivel) {
        exibirMensagem('✓ Número disponível')
      } else {
        exibirErro('✗ Número já existe nesta série')
        sugerirProximoNumero()
      }
    })
}
```

#### Sugestão de Número
```javascript
// Ao selecionar série e tipo de livro
onSerieChange(serieId: string, tipoLivroId: string) {
  buscarProximoNumero(serieId, tipoLivroId)
    .then(proximo => {
      preencherCampoNumero(proximo)
      exibirMensagem(`Próximo disponível: ${proximo}`)
    })
}
```

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Seguir paleta do Fuse Admin Template
- **Tipografia:** Fonte Roboto (padrão Material Design)
- **Animações:** Transições suaves (200-300ms)

### Estrutura de Namespace

```
Padrão:
/[tenant_id]/[competencia]/[serie]/[tipo_livro]/[numero]/

Exemplo Real:
/uuid-tenant-123/CIVIL/SEDE/LIVRO_A/003/
  /paginas/
    /001.pdf
    /002.pdf
  /termos/
    /termo_abertura.pdf
    /termo_fechamento.pdf
  /metadata.json
```

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Validação em tempo real de unicidade
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para ações críticas (transferência)
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Auto-seleção quando série única
- [ ] Sugestão automática de próximo número
- [ ] Validação de namespace antes de salvar
- [ ] Backup automático antes de transferências
- [ ] Histórico completo de transferências
- [ ] Rollback em caso de erro na transferência

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
