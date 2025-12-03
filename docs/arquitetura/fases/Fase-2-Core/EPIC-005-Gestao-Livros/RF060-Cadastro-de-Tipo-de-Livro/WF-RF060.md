# Wireframes - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF060 - Cadastro de Tipo de Livro]
**UC Relacionado:** [UC-RF060]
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
✏️  Editar
🗑️  Excluir
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Listagem de Tipos de Livro]
         │
         ├─→ [+ Novo Tipo] ──→ [Tela 02 - Criar Tipo de Livro]
         │                              │
         │                              └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Editar] ──→ [Tela 03 - Editar Tipo de Livro]
         │                        │
         │                        └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 04 - Visualização Detalhada]
         │
         └─→ [Configurar Regras] ──→ [Tela 05 - Configurar Regras]
```

---

## Tela 01 - Listagem de Tipos de Livro

### UC Relacionado
- **UC01:** Listar Tipos de Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > Tipos de Livro                             │
│                                                                      [+ Novo Tipo]│
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Filtros                                                                   │ │
│  │                                                                           │ │
│  │  Competência: [Todas ▼]    Status: [Todos ▼]    [_______________] [🔍]   │ │
│  │  [Limpar Filtros]                                                        │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ ● CIVIL (Registro Civil)                                      7 tipos     │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  Resultados: 7 itens encontrados                              [Exportar ▼]     │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Código │ Nome               │ Descrição       │ Prefixo │ Livros │ Status │ Ações  │ │
│  ├────────┼────────────────────┼─────────────────┼─────────┼────────┼────────┼────────┤ │
│  │ A      │ Livro A            │ Nascimentos     │ NAC-    │ 5      │ ● Ativo│ [✏️][🗑️]│ │
│  │ B      │ Livro B            │ Casamentos      │ CAS-    │ 3      │ ● Ativo│ [✏️][🗑️]│ │
│  │ B-AUX  │ Livro B Auxiliar   │ Proclamas       │ PRO-    │ 1      │ ● Ativo│ [✏️][🗑️]│ │
│  │ C      │ Livro C            │ Óbitos          │ OBT-    │ 4      │ ● Ativo│ [✏️][🗑️]│ │
│  │ C-AUX  │ Livro C Auxiliar   │ Natimortos      │ NAT-    │ 0      │ ○ Inativo│[✏️][🗑️]│ │
│  │ D      │ Livro D            │ Reg. Civil Div. │ RCD-    │ 2      │ ● Ativo│ [✏️][🗑️]│ │
│  │ E      │ Livro E            │ Emancip./Interd.│ EMI-    │ 1      │ ● Ativo│ [✏️][🗑️]│ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ ● NOTAS (Tabelionato de Notas)                                4 tipos     │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  Resultados: 4 itens encontrados                                               │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Código │ Nome               │ Descrição       │ Prefixo │ Livros │ Status │ Ações  │ │
│  ├────────┼────────────────────┼─────────────────┼─────────┼────────┼────────┼────────┤ │
│  │ NOTAS  │ Livro de Notas     │ Escrituras      │ ESC-    │ 8      │ ● Ativo│ [✏️][🗑️]│ │
│  │ PROC   │ Procurações        │ Procurações     │ PRO-    │ 4      │ ● Ativo│ [✏️][🗑️]│ │
│  │ TEST   │ Testamentos        │ Testamentos     │ TES-    │ 1      │ ● Ativo│ [✏️][🗑️]│ │
│  │ ATA    │ Atas Notariais     │ Atas/Constataç. │ ATA-    │ 2      │ ● Ativo│ [✏️][🗑️]│ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ ● IMOVEIS (Registro de Imóveis)                               4 tipos     │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  Resultados: 4 itens encontrados                                               │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Código │ Nome               │ Descrição       │ Prefixo │ Livros │ Status │ Ações  │ │
│  ├────────┼────────────────────┼─────────────────┼─────────┼────────┼────────┼────────┤ │
│  │ 2      │ Livro 2            │ Registro Geral  │ RG-     │ 12     │ ● Ativo│ [✏️][🗑️]│ │
│  │ 3      │ Livro 3            │ Reg. Auxiliar   │ RA-     │ 3      │ ● Ativo│ [✏️][🗑️]│ │
│  │ 4      │ Livro 4            │ Indicador Real  │ IR-     │ 1      │ ● Ativo│ [✏️][🗑️]│ │
│  │ 5      │ Livro 5            │ Indicador Pess. │ IP-     │ 1      │ ● Ativo│ [✏️][🗑️]│ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Tipos de Livro            │
│                           │
│ Filtros:                  │
│ [Todas Competências ▼]    │
│ [Todos os Status    ▼]    │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ ● CIVIL              │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro A              │ │
│ │ Código: A            │ │
│ │ Nascimentos          │ │
│ │ Status: ● Ativo      │ │
│ │ Livros: 5            │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro B              │ │
│ │ Código: B            │ │
│ │ Casamentos           │ │
│ │ Status: ● Ativo      │ │
│ │ Livros: 3            │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ● NOTAS              │ │
│ └───────────────────────┘ │
│                           │
│      [+ Novo Tipo]        │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando...        │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────────┐
│                                     │
│      📭                             │
│   Nenhum tipo de livro cadastrado   │
│                                     │
│   Tipos de livro definem as regras  │
│   e características dos livros do   │
│   cartório.                         │
│                                     │
│   [+ Cadastrar Primeiro Tipo]       │
│   [Importar Tipos Padrão]           │
│                                     │
└─────────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar dados      │
│                                 │
│   Mensagem: Não foi possível    │
│   conectar ao servidor          │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Criar Tipo de Livro

### UC Relacionado
- **UC02:** Criar Tipo de Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > Tipos de Livro > Novo                      │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Novo Tipo de Livro                                                 [× ]   │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │  Campos Obrigatórios (*)                                                 │ │
│  │                                                                           │ │
│  │  Competência *                                                           │ │
│  │  ◉ CIVIL (Registro Civil)                                               │ │
│  │  ○ NOTAS (Tabelionato de Notas)                                         │ │
│  │  ○ IMOVEIS (Registro de Imóveis)                                        │ │
│  │                                                                           │ │
│  │  Código do Tipo *                                                        │ │
│  │  [_____________________]                                                 │ │
│  │  ℹ️ Máximo 10 caracteres, deve ser único por competência                │ │
│  │  ✓ Disponível                                                            │ │
│  │                                                                           │ │
│  │  Nome do Tipo *                                                          │ │
│  │  [___________________________________________________________]            │ │
│  │  0 / 100 caracteres                                                      │ │
│  │                                                                           │ │
│  │  Descrição                                                               │ │
│  │  [___________________________________________________________]            │ │
│  │  [___________________________________________________________]            │ │
│  │  [___________________________________________________________]            │ │
│  │  0 / 500 caracteres                                                      │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Configurações de Numeração                                 [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Prefixo para Numeração                                        │     │ │
│  │  │  [__________________]  (Exemplo: NAC-, RG-, etc)              │     │ │
│  │  │  ℹ️ Opcional, máximo 20 caracteres                             │     │ │
│  │  │                                                                 │     │ │
│  │  │  Sufixo para Numeração                                         │     │ │
│  │  │  [__________________]  (Exemplo: /2025, -SP, etc)             │     │ │
│  │  │  ℹ️ Opcional, máximo 20 caracteres                             │     │ │
│  │  │                                                                 │     │ │
│  │  │  Exemplo de numeração: NAC-0001/2025                           │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Configurações de Paginação                                 [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Modo de Paginação *                                           │     │ │
│  │  │  ◉ Simples (1 página por folha)                               │     │ │
│  │  │  ○ Frente/Verso (2 páginas por folha)                         │     │ │
│  │  │                                                                 │     │ │
│  │  │  Limite de Folhas por Livro                                    │     │ │
│  │  │  [________]  (Deixe vazio para sem limite)                     │     │ │
│  │  │  ℹ️ Após atingir o limite, novo livro deve ser aberto          │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☐ Permitir Sublivros                                          │     │ │
│  │  │  ℹ️ Permite criação de sublivros (Ex: A1, A2, etc)            │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Identificação Visual                                       [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Cor de Identificação                                          │     │ │
│  │  │  [#1976d2] [🎨] ■                                              │     │ │
│  │  │  ℹ️ Cor usada na interface para identificar este tipo          │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ ℹ️ Informações de Ajuda                                         │     │ │
│  │  │                                                                 │     │ │
│  │  │ • O código deve ser único dentro da competência selecionada    │     │ │
│  │  │ • Após salvar, o código não poderá ser alterado                │     │ │
│  │  │ • Prefixo e sufixo só podem ser alterados se nenhum livro      │     │ │
│  │  │   deste tipo tiver sido criado                                 │     │ │
│  │  │ • Paginação define como as páginas são numeradas nos livros    │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │     [Importar Padrão]         [Cancelar]              [Salvar Tipo]      │ │
│  │                                                                           │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Código do Tipo *                       │
│  [AB]                                   │
│  ✓ Código disponível                    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Código do Tipo *                       │
│  [A]                                    │
│  ✗ Código já existe na competência CIVIL│
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Prefixo: [NAC-]  Sufixo: [/2025]      │
│                                         │
│  Exemplo de numeração: NAC-0001/2025    │
└─────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│ Novo Tipo de Livro   [×]  │
├───────────────────────────┤
│                           │
│ Competência *             │
│ ◉ CIVIL                   │
│ ○ NOTAS                   │
│ ○ IMOVEIS                 │
│                           │
│ Código *                  │
│ [_______________]         │
│ ✓ Disponível              │
│                           │
│ Nome *                    │
│ [_______________]         │
│ [_______________]         │
│                           │
│ Descrição                 │
│ [_______________]         │
│ [_______________]         │
│ [_______________]         │
│                           │
│ ▼ Numeração               │
│ ▼ Paginação               │
│ ▼ Visual                  │
│                           │
│ [Cancelar] [Salvar]       │
│                           │
└───────────────────────────┘
```

---

## Tela 03 - Editar Tipo de Livro

### UC Relacionado
- **UC03:** Editar Tipo de Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > Tipos de Livro > Editar: Livro A           │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Editar Tipo de Livro: Livro A                                      [× ]   │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │  ⚠️ Atenção: Alguns campos estão bloqueados pois este tipo possui 5      │ │
│  │  livros vinculados. Alterações em campos críticos podem afetar livros    │ │
│  │  existentes.                                                              │ │
│  │                                                                           │ │
│  │  Competência (🔒 Bloqueado)                                              │ │
│  │  [CIVIL (Registro Civil)           ] (campo desabilitado)                │ │
│  │  ℹ️ Competência não pode ser alterada após criação                       │ │
│  │                                                                           │ │
│  │  Código do Tipo (🔒 Bloqueado)                                           │ │
│  │  [A                                ] (campo desabilitado)                │ │
│  │  ℹ️ Código não pode ser alterado após criação                            │ │
│  │                                                                           │ │
│  │  Nome do Tipo *                                                          │ │
│  │  [Livro A - Nascimentos______________________________________]            │ │
│  │  23 / 100 caracteres                                                     │ │
│  │                                                                           │ │
│  │  Descrição                                                               │ │
│  │  [Registro de nascimentos e documentos relacionados_______]              │ │
│  │  [___________________________________________________________]            │ │
│  │  [___________________________________________________________]            │ │
│  │  54 / 500 caracteres                                                     │ │
│  │                                                                           │ │
│  │  Status                                                                  │ │
│  │  ◉ Ativo    ○ Inativo                                                   │ │
│  │  ℹ️ Ao desativar, não será possível criar novos livros deste tipo       │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Configurações de Numeração (🔒 Bloqueado)              [▼]      │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Prefixo (🔒 Bloqueado)                                        │     │ │
│  │  │  [NAC-              ] (campo desabilitado)                     │     │ │
│  │  │  ⚠️ Campo bloqueado pois existem livros criados                │     │ │
│  │  │                                                                 │     │ │
│  │  │  Sufixo (🔒 Bloqueado)                                         │     │ │
│  │  │  [/2025             ] (campo desabilitado)                     │     │ │
│  │  │  ⚠️ Campo bloqueado pois existem livros criados                │     │ │
│  │  │                                                                 │     │ │
│  │  │  Exemplo de numeração: NAC-0001/2025                           │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Configurações de Paginação (🔒 Bloqueado)              [▼]      │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Modo de Paginação (🔒 Bloqueado)                              │     │ │
│  │  │  ◉ Simples (1 página por folha)   (campo desabilitado)        │     │ │
│  │  │  ○ Frente/Verso (2 páginas por folha)                         │     │ │
│  │  │  ⚠️ Campo bloqueado pois existem livros criados                │     │ │
│  │  │                                                                 │     │ │
│  │  │  Limite de Folhas por Livro                                    │     │ │
│  │  │  [200     ]                                                     │     │ │
│  │  │  ℹ️ Altera apenas novos livros, não afeta livros existentes   │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☐ Permitir Sublivros (🔒 Bloqueado)                          │     │ │
│  │  │  ⚠️ Campo bloqueado pois existem livros criados                │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Identificação Visual                                       [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Cor de Identificação                                          │     │ │
│  │  │  [#2196f3] [🎨] ■                                              │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ 📊 Estatísticas de Uso                                          │     │ │
│  │  │                                                                 │     │ │
│  │  │ • Livros vinculados: 5                                         │     │ │
│  │  │ • Livros abertos: 2                                            │     │ │
│  │  │ • Livros fechados: 3                                           │     │ │
│  │  │ • Total de registros: 1.247                                    │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ 📝 Auditoria                                                    │     │ │
│  │  │                                                                 │     │ │
│  │  │ • Criado em: 15/01/2025 10:30:45                               │     │ │
│  │  │ • Criado por: João Silva (admin@cartorio.com)                  │     │ │
│  │  │ • Última alteração: 20/11/2025 14:20:12                        │     │ │
│  │  │ • Alterado por: Maria Santos (maria@cartorio.com)              │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │           [Cancelar]              [Salvar Alterações]                    │ │
│  │                                                                           │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Visualização Detalhada

### UC Relacionado
- **UC01:** Listar Tipos de Livro (Visualização)
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > Tipos de Livro > Detalhes: Livro A         │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ [← Voltar]                      [✏️ Editar] [⚙️ Regras] [🗑️ Excluir]     │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │  ┌──────────────┐  ┌────────────────────────────────────────────────┐    │ │
│  │  │              │  │ Livro A - Nascimentos                          │    │ │
│  │  │      ■       │  │                                                │    │ │
│  │  │              │  │ Código: A                                      │    │ │
│  │  │  (Cor de     │  │ Competência: CIVIL (Registro Civil)            │    │ │
│  │  │  Identif.)   │  │ Status: ● Ativo                                │    │ │
│  │  │              │  │                                                │    │ │
│  │  └──────────────┘  └────────────────────────────────────────────────┘    │ │
│  │                                                                           │ │
│  │  ┌─ Abas ──────────────────────────────────────────────────────────┐     │ │
│  │  │ [● Geral] [Configurações] [Estatísticas] [Histórico]            │     │ │
│  │  ├──────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                  │     │ │
│  │  │  Informações Gerais                                             │     │ │
│  │  │  ───────────────────                                            │     │ │
│  │  │                                                                  │     │ │
│  │  │  Nome:         Livro A - Nascimentos                            │     │ │
│  │  │  Código:       A                                                │     │ │
│  │  │  Competência:  CIVIL (Registro Civil)                           │     │ │
│  │  │  Descrição:    Registro de nascimentos e documentos             │     │ │
│  │  │                relacionados ao estado civil de pessoas          │     │ │
│  │  │                nascidas na área de abrangência                  │     │ │
│  │  │  Status:       ● Ativo                                          │     │ │
│  │  │  Cor:          ■ #2196f3                                        │     │ │
│  │  │                                                                  │     │ │
│  │  │  Configurações de Numeração                                     │     │ │
│  │  │  ──────────────────────────                                     │     │ │
│  │  │                                                                  │     │ │
│  │  │  Prefixo:      NAC-                                             │     │ │
│  │  │  Sufixo:       /2025                                            │     │ │
│  │  │  Exemplo:      NAC-0001/2025                                    │     │ │
│  │  │                                                                  │     │ │
│  │  │  Configurações de Paginação                                     │     │ │
│  │  │  ──────────────────────────                                     │     │ │
│  │  │                                                                  │     │ │
│  │  │  Paginação:    Simples (1 página por folha)                     │     │ │
│  │  │  Limite:       200 folhas por livro                             │     │ │
│  │  │  Sublivros:    Não permitido                                    │     │ │
│  │  │                                                                  │     │ │
│  │  │  Auditoria                                                      │     │ │
│  │  │  ─────────                                                      │     │ │
│  │  │                                                                  │     │ │
│  │  │  Criado em:    15/01/2025 10:30:45                              │     │ │
│  │  │  Criado por:   João Silva (admin@cartorio.com)                  │     │ │
│  │  │  Atualizado:   20/11/2025 14:20:12                              │     │ │
│  │  │  Por:          Maria Santos (maria@cartorio.com)                │     │ │
│  │  │                                                                  │     │ │
│  │  └──────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Configurações

```
┌───────────────────────────────────────────────────────────────────┐
│ [Geral] [● Configurações] [Estatísticas] [Histórico]             │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Configurações Detalhadas                                        │
│  ────────────────────────                                        │
│                                                                   │
│  ┌─ Numeração ──────────────────────────────────────┐            │
│  │                                                   │            │
│  │  Formato: [Prefixo][Número][Sufixo]              │            │
│  │                                                   │            │
│  │  Prefixo:  NAC-                                   │            │
│  │  Número:   0001 (sequencial, 4 dígitos)           │            │
│  │  Sufixo:   /2025                                  │            │
│  │                                                   │            │
│  │  Exemplo Final: NAC-0001/2025                     │            │
│  │                                                   │            │
│  └───────────────────────────────────────────────────┘            │
│                                                                   │
│  ┌─ Paginação ──────────────────────────────────────┐            │
│  │                                                   │            │
│  │  Modo:           Simples                          │            │
│  │  Páginas/Folha:  1                                │            │
│  │  Limite:         200 folhas                       │            │
│  │  Sublivros:      Não permitido                    │            │
│  │                                                   │            │
│  └───────────────────────────────────────────────────┘            │
│                                                                   │
│  ┌─ Visual ─────────────────────────────────────────┐            │
│  │                                                   │            │
│  │  Cor Principal:  ■ #2196f3                        │            │
│  │  Ícone:          📘                                │            │
│  │                                                   │            │
│  └───────────────────────────────────────────────────┘            │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

### Aba: Estatísticas

```
┌───────────────────────────────────────────────────────────────────┐
│ [Geral] [Configurações] [● Estatísticas] [Histórico]             │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Estatísticas de Uso - Livro A                                   │
│  ──────────────────────────                                      │
│                                                                   │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │   Livros    │  │   Abertos   │  │  Fechados   │              │
│  │             │  │             │  │             │              │
│  │      5      │  │      2      │  │      3      │              │
│  │             │  │             │  │             │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
│                                                                   │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │  Registros  │  │   Páginas   │  │   Folhas    │              │
│  │             │  │             │  │             │              │
│  │    1.247    │  │    4.321    │  │    4.321    │              │
│  │             │  │             │  │             │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
│                                                                   │
│  Livros Criados por Ano                                          │
│  ──────────────────────                                          │
│                                                                   │
│  2023:  ████████░░  1 livro                                      │
│  2024:  ████████████████░░  2 livros                             │
│  2025:  ████████████████████░░  2 livros                         │
│                                                                   │
│  Capacidade Atual                                                │
│  ─────────────────                                               │
│                                                                   │
│  Livro A-2025-001:  [████████████░░░░] 60% (120/200 folhas)      │
│  Livro A-2025-002:  [███░░░░░░░░░░░░] 15% (30/200 folhas)        │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

### Aba: Histórico

```
┌───────────────────────────────────────────────────────────────────┐
│ [Geral] [Configurações] [Estatísticas] [● Histórico]             │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Histórico de Alterações                                         │
│  ────────────────────────                                        │
│                                                                   │
│  ○───────────────────────────────────────────────                │
│  │ 15/01/2025 10:30:45                                           │
│  │ Tipo de livro criado                                          │
│  │ Por: João Silva (admin@cartorio.com)                          │
│  │                                                               │
│  │ Dados iniciais:                                               │
│  │ • Código: A                                                   │
│  │ • Nome: Livro A                                               │
│  │ • Competência: CIVIL                                          │
│  │                                                               │
│  ●───────────────────────────────────────────────                │
│  │ 20/01/2025 14:20:12                                           │
│  │ Nome alterado                                                 │
│  │ Por: Maria Santos (maria@cartorio.com)                        │
│  │                                                               │
│  │ Alterações:                                                   │
│  │ • Nome: "Livro A" → "Livro A - Nascimentos"                  │
│  │ • Descrição adicionada                                        │
│  │                                                               │
│  ○───────────────────────────────────────────────                │
│  │ 05/02/2025 09:15:33                                           │
│  │ Limite de folhas alterado                                     │
│  │ Por: João Silva (admin@cartorio.com)                          │
│  │                                                               │
│  │ Alterações:                                                   │
│  │ • Limite de folhas: "150" → "200"                             │
│  │                                                               │
│  ○───────────────────────────────────────────────                │
│  │ 20/11/2025 14:20:12                                           │
│  │ Cor de identificação alterada                                 │
│  │ Por: Maria Santos (maria@cartorio.com)                        │
│  │                                                               │
│  │ Alterações:                                                   │
│  │ • Cor: "#1976d2" → "#2196f3"                                  │
│  │                                                               │
└───────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Configurar Regras do Tipo

### UC Relacionado
- **UC05:** Configurar Regras do Tipo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > Tipos de Livro > Regras: Livro A           │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │ Configurar Regras - Livro A (Nascimentos)                          [× ]   │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │  ℹ️ Regras específicas para livros do tipo "Livro A - Nascimentos"       │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Regras de Numeração e Sequência                            [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Limite de Folhas por Livro *                                  │     │ │
│  │  │  [200     ]                                                     │     │ │
│  │  │  ℹ️ Ao atingir este limite, novo livro deve ser aberto         │     │ │
│  │  │                                                                 │     │ │
│  │  │  Limite de Páginas por Livro                                   │     │ │
│  │  │  [400     ]  (Calculado automaticamente: 200 × 2)              │     │ │
│  │  │  ℹ️ Considera modo de paginação configurado                    │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Exigir Sequência sem Lacunas                                │     │ │
│  │  │  ℹ️ Impede pular números na sequência de folhas/páginas        │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Validar Numeração Única                                     │     │ │
│  │  │  ℹ️ Garante que não haja números duplicados                    │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Regras de Abertura e Fechamento                            [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Exigir Termo de Abertura                                    │     │ │
│  │  │  ℹ️ Livro só pode ser usado após termo de abertura             │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Gerar Termo de Abertura Automaticamente                     │     │ │
│  │  │                                                                 │     │ │
│  │  │  Modelo de Termo de Abertura                                   │     │ │
│  │  │  [PADRAO_CNJ                                              ▼]   │     │ │
│  │  │  • PADRAO_CNJ - Modelo conforme normas do CNJ                  │     │ │
│  │  │  • PERSONALIZADO - Modelo customizado pelo cartório            │     │ │
│  │  │  • SIMPLES - Modelo mínimo                                     │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☐ Permitir Fechamento Automático                              │     │ │
│  │  │  ℹ️ Fecha livro ao atingir limite de folhas                    │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Alertar ao Atingir 90% da Capacidade                        │     │ │
│  │  │  ℹ️ Notifica admin quando livro estiver quase cheio            │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Regras de Digitalização                                    [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Exigir Digitalização de Todas as Folhas                     │     │ │
│  │  │  ℹ️ Livro só pode ser fechado se todas folhas estiverem        │     │ │
│  │  │     digitalizadas                                               │     │ │
│  │  │                                                                 │     │ │
│  │  │  Resolução Mínima Obrigatória                                  │     │ │
│  │  │  [300         ] DPI                                             │     │ │
│  │  │  ℹ️ Imagens abaixo desta resolução serão rejeitadas            │     │ │
│  │  │                                                                 │     │ │
│  │  │  Formato de Arquivo Aceito                                     │     │ │
│  │  │  ☑ PDF    ☑ JPEG    ☑ PNG    ☐ TIFF                           │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Campos Obrigatórios de Metadados                           [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  Selecione os metadados obrigatórios para registros:           │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Data do Registro                                            │     │ │
│  │  │  ☑ Nome Completo                                               │     │ │
│  │  │  ☑ Número da Certidão                                          │     │ │
│  │  │  ☑ Filiação (Pai/Mãe)                                          │     │ │
│  │  │  ☐ Testemunhas                                                 │     │ │
│  │  │  ☐ Observações                                                 │     │ │
│  │  │                                                                 │     │ │
│  │  │  ℹ️ Campos marcados serão obrigatórios ao criar registros      │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ Configurações Avançadas                                    [▼]  │     │ │
│  │  ├─────────────────────────────────────────────────────────────────┤     │ │
│  │  │                                                                 │     │ │
│  │  │  ☐ Herdar Configurações da Competência                         │     │ │
│  │  │  ℹ️ Usa configurações padrão definidas para CIVIL              │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☐ Permitir Sobrescrever Regras por Livro                      │     │ │
│  │  │  ℹ️ Livros individuais podem ter regras diferentes             │     │ │
│  │  │                                                                 │     │ │
│  │  │  ☑ Notificar Admin sobre Violações de Regras                   │     │ │
│  │  │  ℹ️ Envia email quando regras são violadas                     │     │ │
│  │  │                                                                 │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────────┐     │ │
│  │  │ ℹ️ Informações Importantes                                      │     │ │
│  │  │                                                                 │     │ │
│  │  │ • Regras aplicam-se apenas a livros criados após salvar        │     │ │
│  │  │ • Livros existentes mantêm regras da época de criação          │     │ │
│  │  │ • Alterar regras críticas pode exigir aprovação especial       │     │ │
│  │  │ • Todas alterações são registradas no histórico de auditoria   │     │ │
│  │  └─────────────────────────────────────────────────────────────────┘     │ │
│  │                                                                           │ │
│  ├───────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                           │ │
│  │           [Cancelar]              [Salvar Regras]                        │ │
│  │                                                                           │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Ação

### Deletar Tipo de Livro

```
                ┌──────────────────────────────────────────┐
                │ Confirmar Exclusão                 [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Atenção!                             │
                │                                          │
                │  Tem certeza que deseja excluir este     │
                │  tipo de livro?                          │
                │                                          │
                │  • Código: A                             │
                │  • Nome: Livro A - Nascimentos           │
                │  • Competência: CIVIL                    │
                │                                          │
                │  ┌────────────────────────────────┐      │
                │  │ ⚠️ ATENÇÃO CRÍTICA!            │      │
                │  │                                │      │
                │  │ Este tipo possui 5 livros      │      │
                │  │ vinculados!                    │      │
                │  │                                │      │
                │  │ A exclusão NÃO é permitida.    │      │
                │  │                                │      │
                │  │ Desative o tipo ao invés de    │      │
                │  │ excluir.                       │      │
                │  └────────────────────────────────┘      │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │          [Entendi]  [Desativar]          │
                │                                          │
                └──────────────────────────────────────────┘
```

### Deletar Tipo sem Livros

```
                ┌──────────────────────────────────────────┐
                │ Confirmar Exclusão                 [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Atenção!                             │
                │                                          │
                │  Tem certeza que deseja excluir este     │
                │  tipo de livro?                          │
                │                                          │
                │  • Código: C-AUX                         │
                │  • Nome: Livro C Auxiliar                │
                │  • Competência: CIVIL                    │
                │  • Livros vinculados: 0                  │
                │                                          │
                │  ┌────────────────────────────────┐      │
                │  │ ⚠️ Esta ação não pode ser      │      │
                │  │    desfeita!                   │      │
                │  └────────────────────────────────┘      │
                │                                          │
                │  Motivo da exclusão (opcional):          │
                │  [_________________________________]      │
                │  [_________________________________]      │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │       [Cancelar]    [Sim, Excluir]       │
                │                                          │
                └──────────────────────────────────────────┘
```

### Desativar Tipo de Livro

```
                ┌──────────────────────────────────────────┐
                │ Confirmar Desativação              [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Desativar Tipo de Livro              │
                │                                          │
                │  Tem certeza que deseja desativar?       │
                │                                          │
                │  • Código: A                             │
                │  • Nome: Livro A - Nascimentos           │
                │  • Livros vinculados: 5                  │
                │  • Livros abertos: 2                     │
                │                                          │
                │  ┌────────────────────────────────┐      │
                │  │ ℹ️ Efeitos da desativação:     │      │
                │  │                                │      │
                │  │ • Não será possível criar      │      │
                │  │   novos livros deste tipo      │      │
                │  │                                │      │
                │  │ • Livros existentes continuam  │      │
                │  │   funcionando normalmente      │      │
                │  │                                │      │
                │  │ • Pode ser reativado depois    │      │
                │  └────────────────────────────────┘      │
                │                                          │
                │  Motivo (opcional):                      │
                │  [_________________________________]      │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │      [Cancelar]    [Sim, Desativar]      │
                │                                          │
                └──────────────────────────────────────────┘
```

### Importar Tipos Padrão

```
                ┌──────────────────────────────────────────┐
                │ Importar Tipos Padrão              [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  Selecione a competência:                │
                │                                          │
                │  ◉ CIVIL (Registro Civil)                │
                │  ○ NOTAS (Tabelionato de Notas)          │
                │  ○ IMOVEIS (Registro de Imóveis)         │
                │                                          │
                │  Tipos disponíveis para CIVIL:           │
                │                                          │
                │  ☑ Livro A - Nascimentos                 │
                │  ☑ Livro B - Casamentos                  │
                │  ☑ Livro B-AUX - Proclamas               │
                │  ☑ Livro C - Óbitos                      │
                │  ☐ Livro C-AUX - Natimortos              │
                │  ☑ Livro D - Registro Civil Diverso      │
                │  ☑ Livro E - Emancipações/Interdições    │
                │                                          │
                │  [Marcar Todos] [Desmarcar Todos]        │
                │                                          │
                │  ℹ️ Tipos já existentes serão ignorados  │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │       [Cancelar]    [Importar (6)]       │
                │                                          │
                └──────────────────────────────────────────┘
```

### Sucesso - Tipo Criado

```
                ┌──────────────────────────────────────────┐
                │ Sucesso!                           [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │           ✓                              │
                │                                          │
                │  Tipo de livro criado com sucesso!       │
                │                                          │
                │  Código: A                               │
                │  Nome: Livro A - Nascimentos             │
                │  Competência: CIVIL                      │
                │                                          │
                │  ℹ️ O tipo já está disponível para       │
                │  criação de livros.                      │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │  [Criar Novo Tipo]         [OK]          │
                │                                          │
                └──────────────────────────────────────────┘
```

### Erro - Código Duplicado

```
                ┌──────────────────────────────────────────┐
                │ Erro ao Salvar                     [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │           ✗                              │
                │                                          │
                │  Não foi possível criar o tipo de livro. │
                │                                          │
                │  Erro: Código "A" já existe na           │
                │  competência CIVIL.                      │
                │                                          │
                │  ┌────────────────────────────────┐      │
                │  │ Sugestões:                     │      │
                │  │                                │      │
                │  │ • Use código diferente         │      │
                │  │ • Códigos disponíveis: A1,     │      │
                │  │   A2, AA, etc.                 │      │
                │  │ • Verifique tipos existentes   │      │
                │  └────────────────────────────────┘      │
                │                                          │
                │  ┌────────────────────────────────┐      │
                │  │ Detalhes técnicos:             │      │
                │  │ HTTP 409 Conflict              │      │
                │  │ duplicate_key_error            │      │
                │  └────────────────────────────────┘      │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │    [Ver Tipos]    [Tentar Novamente]     │
                │                                          │
                └──────────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Tipo salvo!  │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Tipo salvo!    │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Tipo Criado:
┌─────────────────────────────┐
│ ✓ Tipo de livro criado!     │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Tipo Atualizado:
┌─────────────────────────────┐
│ ✓ Tipo atualizado!          │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Tipo Desativado:
┌─────────────────────────────┐
│ ✓ Tipo desativado!          │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Regras Salvas:
┌─────────────────────────────┐
│ ✓ Regras configuradas!      │
│ [×]                         │
└─────────────────────────────┘

Erro - Código Duplicado:
┌─────────────────────────────┐
│ ✗ Código já existe          │
│ [×]                         │
└─────────────────────────────┘

Aviso - Tipo com Livros:
┌─────────────────────────────┐
│ ⚠ Tipo possui livros!       │
│   Alguns campos bloqueados  │
│ [×]                         │
└─────────────────────────────┘

Info - Validando:
┌─────────────────────────────┐
│ ℹ️ Validando código...       │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Tipos de Livro
Home > Configurações > Tipos de Livro > Novo
Home > Configurações > Tipos de Livro > Editar: Livro A
```

### Indicador de Competência
```
┌───────────────────────────────┐
│ ● CIVIL (Registro Civil)      │
└───────────────────────────────┘

┌───────────────────────────────┐
│ ● NOTAS (Tabelionato de Notas)│
└───────────────────────────────┘

┌───────────────────────────────┐
│ ● IMOVEIS (Registro de Imóveis)│
└───────────────────────────────┘
```

### Card de Estatística
```
┌──────────────────┐
│   Livros Ativos  │
│                  │
│       15         │
│                  │
│   ↑ +2 este mês  │
└──────────────────┘
```

### Tags de Status
```
[● Ativo]  [○ Inativo]  [⚠️ Alerta]  [🔒 Bloqueado]
```

### Timeline de Auditoria
```
  ○───────────────────────────────────────
  │ 15/01/2025 10:30 - Tipo criado
  │ Por: João Silva
  │
  ●───────────────────────────────────────
  │ 20/01/2025 14:20 - Nome editado
  │ Por: Maria Santos
  │ Alterações: Nome
  │
  ○───────────────────────────────────────
  │ 20/11/2025 14:20 - Cor alterada
  │ Por: Maria Santos
  │ Alterações: Cor de identificação
```

### Progress Bar
```
Capacidade: [████████████░░░░] 60% (120/200 folhas)
```

### Accordion
```
┌─────────────────────────────────┐
│ ▼ Configurações de Numeração   │
│                                 │
│   Conteúdo visível...           │
│                                 │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ► Configurações Avançadas       │
└─────────────────────────────────┘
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

#### Desktop - Tabela Completa
```
┌────────┬───────────┬────────────┬────────┬────────┬────────┐
│ Código │ Nome      │ Descrição  │ Prefixo│ Livros │ Ações  │
├────────┼───────────┼────────────┼────────┼────────┼────────┤
│ A      │ Livro A   │ Nascimen...│ NAC-   │ 5      │ [✏️][🗑️]│
└────────┴───────────┴────────────┴────────┴────────┴────────┘
```

#### Tablet - Tabela Reduzida
```
┌────────┬──────────────────┬────────┬────────┐
│ Código │ Nome             │ Livros │ Ações  │
├────────┼──────────────────┼────────┼────────┤
│ A      │ Livro A          │ 5      │ [✏️][🗑️]│
│        │ Nascimentos      │        │        │
└────────┴──────────────────┴────────┴────────┘
```

#### Mobile - Cards
```
┌───────────────────────┐
│ Livro A              │
│ Código: A            │
│ Nascimentos          │
│ Status: ● Ativo      │
│ Livros: 5            │
│ [Ver] [Editar]       │
└───────────────────────┘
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
Campo com foco:  [█████████████] (destaque visual com borda azul)
```

### Labels e ARIA

```
- Todos os campos têm labels descritivos
- Campos obrigatórios marcados com * e aria-required="true"
- Mensagens de erro associadas com aria-describedby
- Botões com aria-label quando apenas ícone
- Estados de loading com aria-busy="true"
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular (conforme especificado no RF)
- **UI Library:** Fuse React Admin Template + Angular Material
- **Ícones:** Material Icons
- **Validação:** Angular Reactive Forms
- **Estado:** NgRx ou Akita

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta Material Design + cores do Fuse
- **Tipografia:** Roboto (padrão Material)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real (código único)
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Campos bloqueados quando há livros vinculados
- [x] Auditoria completa de alterações
- [x] Agrupamento por competência na listagem

### Validações Específicas

#### Código do Tipo
- Máximo 10 caracteres
- Apenas letras, números e hífen
- Único por competência (validação assíncrona)
- Imutável após criação

#### Prefixo/Sufixo
- Máximo 20 caracteres cada
- Opcional
- Bloqueado se existem livros do tipo

#### Paginação
- Modo bloqueado se existem livros
- Limite de folhas sempre editável (aplica-se a novos livros)

#### Regras
- Validações de número (limites > 0)
- Checkboxes com valores padrão
- Dependências entre campos (ex: termo automático depende de exigir termo)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial com todos os UCs e wireframes completos |
