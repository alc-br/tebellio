# Wireframes - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF072 - Validacao de Paginacao]
**UC Relacionado:** [UC-RF072]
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
[Tela 01 - Visualizar Livro]
         │
         ├─→ [+ Adicionar Página] ──→ [Tela 02 - Upload Página Simplex]
         │                                      │
         │                                      └─→ [Enviar] ──→ [Tela 01]
         │
         ├─→ [+ Adicionar Página] ──→ [Tela 03 - Upload Página Duplex]
         │                                      │
         │                                      └─→ [Enviar] ──→ [Tela 01]
         │
         ├─→ [Verificar Integridade] ──→ [Tela 04 - Relatório de Lacunas]
         │                                      │
         │                                      └─→ [Corrigir] ──→ [Tela 05]
         │
         └─→ [Corrigir Página] ──→ [Tela 05 - Wizard de Correção]
                                          │
                                          └─→ [Concluir] ──→ [Tela 01]
```

---

## Tela 01 - Visualizar Livro e Páginas

### UC Relacionado
- **UC01:** Validar Insercao Simplex
- **UC02:** Validar Insercao Duplex
- **UC03:** Detectar Lacunas de Paginacao
- **Ator:** Usuario do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > A-001 - Nascimentos                       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro A-001 - Nascimentos                            [⚙ Config] │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Informações do Livro:                                         │   │
│  │  • Código: A-001                                               │   │
│  │  • Competência: CIVIL - Registro de Nascimentos                │   │
│  │  • Modo Paginação: ◉ DUPLEX (Frente e Verso)                  │   │
│  │  • Total de Folhas: 45                                         │   │
│  │  • Total de Páginas: 87 (3 versos em branco)                  │   │
│  │  • Status: ● Ativo                                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠ Alerta de Integridade                                │   │   │
│  │  │                                                         │   │   │
│  │  │ 2 inconsistências detectadas:                          │   │   │
│  │  │ • Página 15: FALTANTE                                  │   │   │
│  │  │ • Página 22: VERSO FALTANTE (Folha 11)                 │   │   │
│  │  │                                                         │   │   │
│  │  │          [Visualizar Relatório]  [Corrigir Agora]      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Páginas do Livro                               [+ Adicionar Página]│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Visualização: [◉ Grade] [○ Lista] [○ Miniatura]              │   │
│  │                                                                 │   │
│  │  Filtros: [Todas ▼] [Folha: ______] [Página: ______] [🔍]     │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Grade de Páginas                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────┐  ┌───────────┐  ┌───────────┐           │   │   │
│  │  │  │  Folha 1  │  │  Folha 1  │  │  Folha 2  │           │   │   │
│  │  │  │  Pág. 1   │  │  Pág. 2   │  │  Pág. 3   │           │   │   │
│  │  │  │  [FRENTE] │  │  [VERSO]  │  │  [FRENTE] │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  [IMG]    │  │  [IMG]    │  │  [IMG]    │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  ✓ OK     │  │  ✓ OK     │  │  ✓ OK     │           │   │   │
│  │  │  │  [Ver]    │  │  [Ver]    │  │  [Ver]    │           │   │   │
│  │  │  └───────────┘  └───────────┘  └───────────┘           │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────┐  ┌───────────┐  ┌───────────┐           │   │   │
│  │  │  │  Folha 2  │  │  Folha 3  │  │  Folha 3  │           │   │   │
│  │  │  │  Pág. 4   │  │  Pág. 5   │  │  Pág. 6   │           │   │   │
│  │  │  │  [VERSO]  │  │  [FRENTE] │  │  [VERSO]  │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  [Branco] │  │  [IMG]    │  │  [IMG]    │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  ℹ Branco │  │  ✓ OK     │  │  ✓ OK     │           │   │   │
│  │  │  │  [Editar] │  │  [Ver]    │  │  [Ver]    │           │   │   │
│  │  │  └───────────┘  └───────────┘  └───────────┘           │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────┐  ┌───────────┐  ┌───────────┐           │   │   │
│  │  │  │  Folha 4  │  │  Folha 4  │  │  Folha 5  │           │   │   │
│  │  │  │  Pág. 7   │  │  Pág. 8   │  │  Pág. 9   │           │   │   │
│  │  │  │  [FRENTE] │  │  [VERSO]  │  │  [FRENTE] │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  ⚠ Falta │  │  [IMG]    │  │  [IMG]    │           │   │   │
│  │  │  │           │  │           │  │           │           │   │   │
│  │  │  │  ⚠ Lacuna │  │  ⚠ Órfã   │  │  ✓ OK     │           │   │   │
│  │  │  │ [Inserir] │  │ [Corrigir]│  │  [Ver]    │           │   │   │
│  │  │  └───────────┘  └───────────┘  └───────────┘           │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  « [1] [2] [3] ... [15] »                                      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [← Voltar para Livros]                   [Verificar Integridade]      │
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
│ Livro A-001               │
│ Nascimentos               │
│ [⚙]                       │
│                           │
│ Modo: DUPLEX              │
│ Folhas: 45 | Págs: 87     │
│                           │
│ ⚠ 2 inconsistências       │
│ [Ver Relatório]           │
│                           │
│ ──────────────────────    │
│                           │
│ Páginas:                  │
│ [Todas ▼] [🔍]            │
│                           │
│ ┌───────────────────────┐ │
│ │ Folha 1 - Pág. 1     │ │
│ │ [FRENTE]             │ │
│ │                      │ │
│ │ [Miniatura IMG]      │ │
│ │                      │ │
│ │ Status: ✓ OK         │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Folha 1 - Pág. 2     │ │
│ │ [VERSO]              │ │
│ │                      │ │
│ │ [Miniatura IMG]      │ │
│ │                      │ │
│ │ Status: ✓ OK         │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Folha 2 - Pág. 3     │ │
│ │ [FRENTE]             │ │
│ │                      │ │
│ │ [Miniatura IMG]      │ │
│ │                      │ │
│ │ Status: ✓ OK         │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│   [+ Adicionar Página]    │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│    ⏳ Carregando páginas...     │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
│  Processando validações...      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Páginas)
```
┌─────────────────────────────────┐
│                                 │
│      📖                         │
│   Nenhuma página cadastrada     │
│                                 │
│   Este livro está vazio.        │
│   Adicione a primeira página.   │
│                                 │
│   [+ Adicionar Primeira Página] │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar páginas    │
│                                 │
│   Mensagem: Falha na conexão    │
│   com banco de dados            │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Upload Página Simplex

### UC Relacionado
- **UC01:** Validar Insercao Simplex
- **Ator:** Usuario do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > A-001 > Adicionar Página                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Adicionar Página - Livro A-001 (SIMPLEX)              [× ]     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ℹ️ Informação do Modo                                     │ │   │
│  │  │                                                           │ │   │
│  │  │ Este livro está configurado como SIMPLEX:                │ │   │
│  │  │ • Cada folha = 1 página (apenas frente)                  │ │   │
│  │  │ • Não aceita verso                                       │ │   │
│  │  │ • Numeração sequencial simples                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  Próxima Página Disponível: 46                                 │   │
│  │  (Última página registrada: 45)                                │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Tipo de Inserção                                        │   │   │
│  │  │                                                         │   │   │
│  │  │ ◉ Inserir na próxima posição disponível (Pág. 46)      │   │   │
│  │  │ ○ Inserir em posição específica: [____]                │   │   │
│  │  │   ℹ️ Disponível apenas se houver lacunas               │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Número da Página: 46 (Folha 46)                              │   │
│  │  [46_____________________] (somente leitura)                   │   │
│  │                                                                 │   │
│  │  Upload da Imagem *                                            │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │             📁                                          │   │   │
│  │  │                                                         │   │   │
│  │  │     Arraste a imagem aqui                               │   │   │
│  │  │     ou clique para selecionar                           │   │   │
│  │  │                                                         │   │   │
│  │  │     Formatos aceitos: JPG, PNG, TIFF, PDF               │   │   │
│  │  │     Tamanho máximo: 10MB                                │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Preview da Imagem                                       │   │   │
│  │  │                                                         │   │   │
│  │  │  [Nenhuma imagem selecionada]                           │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Observações (opcional)                                        │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Validações Automáticas                                │   │   │
│  │  │                                                         │   │   │
│  │  │ ✓ Numeração sequencial correta                         │   │   │
│  │  │ ✓ Tipo SIMPLEX validado                                │   │   │
│  │  │ ⏳ Verificando qualidade da imagem...                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Enviar Página]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Imagem Carregada

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Upload da Imagem *                                                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ✓ pagina_46.jpg (2.3 MB)                                [× Remover]│
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Preview da Imagem                                       [🔍 Zoom]│   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────┐          │   │
│  │  │                                                   │          │   │
│  │  │                                                   │          │   │
│  │  │          [Visualização da Imagem]                 │          │   │
│  │  │                                                   │          │   │
│  │  │                                                   │          │   │
│  │  └───────────────────────────────────────────────────┘          │   │
│  │                                                                 │   │
│  │  Resolução: 2400 x 3200 px                                     │   │
│  │  Qualidade: ✓ Boa                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Número da Página: 15                   │
│  [15]                                   │
│  ⚠ Esta posição já está ocupada         │
│  Deseja substituir? [Sim] [Não]         │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Número da Página: 47                   │
│  [47]                                   │
│  ⚠ Lacuna detectada                     │
│  Página 46 não existe. Deseja:          │
│  ( ) Inserir na página 46 primeiro      │
│  ( ) Registrar lacuna intencional       │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Upload Página Duplex

### UC Relacionado
- **UC02:** Validar Insercao Duplex
- **Ator:** Usuario do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > B-002 > Adicionar Página                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Adicionar Página - Livro B-002 (DUPLEX)               [× ]     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ℹ️ Informação do Modo                                     │ │   │
│  │  │                                                           │ │   │
│  │  │ Este livro está configurado como DUPLEX:                 │ │   │
│  │  │ • Cada folha = 2 páginas (frente + verso)                │ │   │
│  │  │ • Frente = página ímpar, Verso = página par              │ │   │
│  │  │ • Sequência obrigatória: frente antes do verso           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  Próxima Página Disponível: 89 (Folha 45 - FRENTE)            │   │
│  │  (Última página registrada: 88 - Folha 44 - VERSO)             │   │
│  │                                                                 │   │
│  │  Tipo de Página *                                              │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ◉ Frente (Página Ímpar)      ○ Verso (Página Par)      │   │   │
│  │  │                                                         │   │   │
│  │  │   ℹ️ Próxima frente: Pág. 89 (Folha 45)               │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Tipo de Inserção                                        │   │   │
│  │  │                                                         │   │   │
│  │  │ ◉ Inserir na próxima posição (Pág. 89)                 │   │   │
│  │  │ ○ Inserir em posição específica                        │   │   │
│  │  │   Folha: [____]  Tipo: [Frente ▼]                      │   │   │
│  │  │   ℹ️ Disponível se houver lacunas ou verso pendente    │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Número da Página: 89                                          │   │
│  │  Folha: 45 | Tipo: FRENTE                                     │   │
│  │  [89_____________________] (somente leitura)                   │   │
│  │                                                                 │   │
│  │  Upload da Imagem *                                            │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │             📁                                          │   │   │
│  │  │                                                         │   │   │
│  │  │     Arraste a imagem aqui                               │   │   │
│  │  │     ou clique para selecionar                           │   │   │
│  │  │                                                         │   │   │
│  │  │     Formatos aceitos: JPG, PNG, TIFF, PDF               │   │   │
│  │  │     Tamanho máximo: 10MB                                │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ☐ Marcar verso como página em branco                          │   │
│  │     ℹ️ Use esta opção se o verso da folha não tem conteúdo     │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Preview da Imagem                                       │   │   │
│  │  │                                                         │   │   │
│  │  │  [Nenhuma imagem selecionada]                           │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Observações (opcional)                                        │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Validações Automáticas                                │   │   │
│  │  │                                                         │   │   │
│  │  │ ✓ Sequência frente-verso validada                      │   │   │
│  │  │ ✓ Tipo DUPLEX validado                                 │   │   │
│  │  │ ✓ Numeração par/ímpar correta                          │   │   │
│  │  │ ⏳ Verificando qualidade da imagem...                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Enviar Página]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Inserir Verso Pendente

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ ⚠ Alerta: Verso Pendente                                          │ │
│  │                                                                   │ │
│  │ A Folha 44 possui apenas a FRENTE (Pág. 87).                     │ │
│  │ O VERSO (Pág. 88) está pendente.                                 │ │
│  │                                                                   │ │
│  │ Deseja:                                                           │ │
│  │ ( ) Inserir o verso da Folha 44 agora (Recomendado)              │ │
│  │ ( ) Marcar verso da Folha 44 como página em branco               │ │
│  │ ( ) Continuar e adicionar nova frente (cria lacuna)              │ │
│  │                                                                   │ │
│  │                      [Cancelar]  [Continuar]                     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Verso em Branco Selecionado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ☑ Marcar verso como página em branco                                  │
│     ℹ️ O verso da folha será registrado sem imagem                     │
│                                                                         │
│  Upload da Imagem *                                                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │             🚫                                                  │   │
│  │                                                                 │   │
│  │     Upload desabilitado                                         │   │
│  │     (verso marcado como em branco)                              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Motivo do verso em branco (opcional)                                  │
│  [___________________________________________________]                  │
│  Ex: "Verso em branco conforme original"                               │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação: Erro de Sequência

```
                ┌─────────────────────────────────────┐
                │ Erro de Validação            [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✗ Sequência Inválida               │
                │                                     │
                │  Não é possível inserir VERSO       │
                │  sem a FRENTE correspondente.       │
                │                                     │
                │  Folha: 45                          │
                │  Tentativa: Inserir Pág. 90 (VERSO) │
                │  Problema: Pág. 89 (FRENTE) falta   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Regra DUPLEX:            │    │
                │  │ A frente deve ser inserida  │    │
                │  │ antes do verso da mesma     │    │
                │  │ folha.                      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │   [Inserir Frente]    [Cancelar]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 04 - Relatório de Lacunas e Inconsistências

### UC Relacionado
- **UC03:** Detectar Lacunas de Paginacao
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > A-001 > Verificação de Integridade        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Relatório de Integridade - Livro A-001                [⬇ Exportar]│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ⚠ Status: INCONSISTÊNCIAS DETECTADAS                     │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  Informações do Livro:                                         │   │
│  │  • Código: A-001 - Nascimentos                                 │   │
│  │  • Modo: DUPLEX (Frente e Verso)                               │   │
│  │  • Última Verificação: 01/12/2025 10:30                        │   │
│  │  • Verificado por: Sistema Automático                          │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Resumo Executivo                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Total de Folhas Esperadas:    50                      │   │   │
│  │  │  Total de Páginas Esperadas:   100 (Duplex)            │   │   │
│  │  │                                                         │   │   │
│  │  │  Folhas Registradas:           47                      │   │   │
│  │  │  Páginas Registradas:          91                      │   │   │
│  │  │  Páginas em Branco:            3                       │   │   │
│  │  │                                                         │   │   │
│  │  │  ⚠ Lacunas Encontradas:        6                       │   │   │
│  │  │  ⚠ Inconsistências:            4                       │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Estatísticas por Severidade                             │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  🔴 Crítica:  1  │  🟠 Alta:  3  │  🟡 Média:  2       │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Detalhes das Inconsistências                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros: [Todas ▼] [Crítica ▼] [Não Resolvidas ▼] [🔍]       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🔴 CRÍTICA - Duplicidade Detectada                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: DUPLICIDADE                                       │   │   │
│  │  │ Página: 22                                              │   │   │
│  │  │ Folha: 11                                               │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ A página 22 está registrada duas vezes no sistema.      │   │   │
│  │  │ • Registro 1: ID 1248, criado em 15/11/2025            │   │   │
│  │  │ • Registro 2: ID 1312, criado em 20/11/2025            │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ Revisar ambos os registros e manter apenas o correto.   │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ⚠ NÃO RESOLVIDO                                │   │   │
│  │  │                                                         │   │   │
│  │  │              [Ver Páginas]  [Corrigir Agora]            │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟠 ALTA - Página Faltante                               │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: PAGINA_FALTANTE                                   │   │   │
│  │  │ Página: 15                                              │   │   │
│  │  │ Folha: 8 (FRENTE esperada)                              │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ A página 15 (frente da folha 8) não foi encontrada.     │   │   │
│  │  │ Sequência: Pág. 14 ✓ → Pág. 15 ✗ → Pág. 16 ✓          │   │   │
│  │  │                                                         │   │   │
│  │  │ Impacto:                                                │   │   │
│  │  │ • Quebra de sequência obrigatória                       │   │   │
│  │  │ • Folha 8 incompleta                                    │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ 1. Digitalizar a página 15 se disponível                │   │   │
│  │  │ 2. Ou registrar lacuna intencional com justificativa    │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ⚠ NÃO RESOLVIDO                                │   │   │
│  │  │                                                         │   │   │
│  │  │   [Inserir Página]  [Marcar Lacuna]  [Ignorar]         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟠 ALTA - Verso Faltante                                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: VERSO_FALTANTE                                    │   │   │
│  │  │ Página: 22 (Verso)                                      │   │   │
│  │  │ Folha: 11                                               │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ A folha 11 possui frente (pág. 21) mas falta o verso.   │   │   │
│  │  │ Sequência: Pág. 21 (Frente) ✓ → Pág. 22 (Verso) ✗     │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ 1. Inserir imagem do verso da folha 11                  │   │   │
│  │  │ 2. Ou marcar verso como página em branco                │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ⚠ NÃO RESOLVIDO                                │   │   │
│  │  │                                                         │   │   │
│  │  │   [Inserir Verso]  [Marcar Branco]  [Ignorar]          │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟠 ALTA - Sequência Fora de Ordem                       │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: ORDEM_INCORRETA                                   │   │   │
│  │  │ Páginas: 45, 46, 47                                     │   │   │
│  │  │ Folhas: 23, 24                                          │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ As páginas 45-47 estão fora da ordem cronológica.       │   │   │
│  │  │ Ordem registrada: 45, 47, 46 (deveria ser 45, 46, 47)   │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ Reordenar as páginas na sequência correta.              │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ⚠ NÃO RESOLVIDO                                │   │   │
│  │  │                                                         │   │   │
│  │  │              [Visualizar]  [Reordenar]                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟡 MÉDIA - Lacuna Intencional Sem Justificativa         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: LACUNA_SEM_JUSTIFICATIVA                          │   │   │
│  │  │ Páginas: 58-59                                          │   │   │
│  │  │ Folha: 30                                               │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ Lacuna marcada como intencional, mas sem justificativa. │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ Adicionar justificativa para conformidade.              │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ⚠ NÃO RESOLVIDO                                │   │   │
│  │  │                                                         │   │   │
│  │  │                    [Adicionar Justificativa]            │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟡 MÉDIA - Verso em Branco Sem Marcação                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Tipo: VERSO_SEM_MARCACAO                                │   │   │
│  │  │ Página: 74 (Verso)                                      │   │   │
│  │  │ Folha: 37                                               │   │   │
│  │  │                                                         │   │   │
│  │  │ Descrição:                                              │   │   │
│  │  │ Verso da folha 37 está vazio mas não marcado como       │   │   │
│  │  │ "página em branco" no sistema.                          │   │   │
│  │  │                                                         │   │   │
│  │  │ Recomendação:                                           │   │   │
│  │  │ Marcar formalmente como verso em branco.                │   │   │
│  │  │                                                         │   │   │
│  │  │ Status: ✓ RESOLVIDO AUTOMATICAMENTE                     │   │   │
│  │  │ Resolvido em: 01/12/2025 10:30                          │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  « [1] [2] [3] »                                               │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Ações em Lote                                                  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Exportar Relatório Completo]  [Gerar PDF]  [Enviar Email]    │   │
│  │                                                                 │   │
│  │  [Resolver Todas Automaticamente]  [Agendar Nova Verificação]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [← Voltar para Livro]                                                 │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Integridade - A-001       │
│ [⬇]                       │
│                           │
│ ⚠ INCONSISTÊNCIAS         │
│                           │
│ Resumo:                   │
│ Páginas: 91/100           │
│ Lacunas: 6                │
│ Problemas: 4              │
│                           │
│ 🔴 1  🟠 3  🟡 2          │
│                           │
│ ──────────────────────    │
│                           │
│ Inconsistências:          │
│ [Todas ▼]                 │
│                           │
│ ┌───────────────────────┐ │
│ │ 🔴 DUPLICIDADE        │ │
│ │                      │ │
│ │ Página: 22           │ │
│ │ Folha: 11            │ │
│ │                      │ │
│ │ Mesma página         │ │
│ │ registrada 2x        │ │
│ │                      │ │
│ │ [Ver] [Corrigir]     │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 🟠 FALTANTE           │ │
│ │                      │ │
│ │ Página: 15           │ │
│ │ Folha: 8 (Frente)    │ │
│ │                      │ │
│ │ Página não existe    │ │
│ │                      │ │
│ │ [Inserir] [Marcar]   │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│  [Exportar Relatório]     │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│  ⏳ Verificando integridade...  │
│                                 │
│  Analisando 100 páginas...      │
│  [████████████░░] 75%           │
│                                 │
│  Detectando lacunas...          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sem Problemas
```
┌─────────────────────────────────┐
│                                 │
│      ✓                          │
│   Livro Íntegro                 │
│                                 │
│   Nenhuma inconsistência        │
│   detectada.                    │
│                                 │
│   Total de Páginas: 100         │
│   Todas validadas com sucesso   │
│                                 │
│   [← Voltar]                    │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro na Verificação         │
│                                 │
│   Não foi possível completar    │
│   a verificação de integridade. │
│                                 │
│   Erro: Timeout de conexão      │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 05 - Wizard de Correção de Paginação

### UC Relacionado
- **UC04:** Corrigir Sequencia de Paginas
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > A-001 > Integridade > Corrigir           │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Correção de Paginação - Livro A-001                     [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso: [████████░░░░░░░░] 40% (Passo 2 de 5)              │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │  ✓ Passo 1: Identificar Problema (Concluído)           │   │   │
│  │  │  ● Passo 2: Selecionar Tipo de Correção (Em Andamento)│   │   │
│  │  │  ○ Passo 3: Configurar Correção                        │   │   │
│  │  │  ○ Passo 4: Revisar Impacto                            │   │   │
│  │  │  ○ Passo 5: Confirmar e Aplicar                        │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Passo 2: Selecionar Tipo de Correção                   │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────────────────────────────────────────────┐ │   │   │
│  │  │  │ ⚠ Problema Identificado                           │ │   │   │
│  │  │  │                                                   │ │   │   │
│  │  │  │ Tipo: PAGINA_FALTANTE                             │ │   │   │
│  │  │  │ Página: 15                                        │ │   │   │
│  │  │  │ Folha: 8 (FRENTE)                                 │ │   │   │
│  │  │  │ Severidade: 🟠 ALTA                               │ │   │   │
│  │  │  │                                                   │ │   │   │
│  │  │  │ Descrição:                                        │ │   │   │
│  │  │  │ A página 15 não foi encontrada no sistema.        │ │   │   │
│  │  │  │ Sequência atual: ... 14 → [15 FALTA] → 16 ...    │ │   │   │
│  │  │  └───────────────────────────────────────────────────┘ │   │   │
│  │  │                                                         │   │   │
│  │  │  Escolha o tipo de correção:                            │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │ ◉ INSERIR_PAGINA                                │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   Adicionar a imagem da página 15 faltante      │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   ✓ Recomendado para páginas digitalizáveis     │   │   │
│  │  │  │   ✓ Mantém integridade da sequência             │   │   │
│  │  │  │   ✓ Não afeta páginas subsequentes              │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │ ○ MARCAR_BRANCO                                 │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   Marcar página 15 como em branco               │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   ✓ Para páginas vazias no original             │   │   │
│  │  │  │   ⚠ Requer justificativa                        │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │ ○ RENUMERAR                                     │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   Renumerar páginas a partir da 15              │   │   │
│  │  │  │   (15 → 14, 16 → 15, etc)                       │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   ⚠ Afeta TODAS as páginas subsequentes         │   │   │
│  │  │  │   ⚠ Requer aprovação de supervisor              │   │   │
│  │  │  │   ⚠ Ação não recomendada                        │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │ ○ REGISTRAR_LACUNA                              │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   Registrar lacuna como intencional/histórica   │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │   ✓ Para lacunas do livro físico original       │   │   │
│  │  │  │   ✓ Mantém fidelidade ao original               │   │   │
│  │  │  │   ⚠ Requer justificativa obrigatória            │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │ ℹ️ Dica: Para lacunas do original               │   │   │
│  │  │  │                                                 │   │   │
│  │  │  │ Se a página 15 também falta no livro físico     │   │   │
│  │  │  │ original, use "Registrar Lacuna" para manter    │   │   │
│  │  │  │ a fidelidade histórica do documento.            │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │        [← Voltar]          [Cancelar]          [Próximo →]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Passo 3: Configurar Correção (INSERIR_PAGINA)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Progresso: [████████████░░░░] 60% (Passo 3 de 5)                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Passo 3: Configurar Correção - INSERIR_PAGINA              │   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Página a Inserir: 15                                          │   │
│  │  Folha: 8                                                      │   │
│  │  Tipo: FRENTE                                                  │   │
│  │                                                                 │   │
│  │  Upload da Imagem *                                            │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │             📁                                          │   │   │
│  │  │                                                         │   │   │
│  │  │     Arraste a imagem da página 15 aqui                  │   │   │
│  │  │     ou clique para selecionar                           │   │   │
│  │  │                                                         │   │   │
│  │  │     Formatos aceitos: JPG, PNG, TIFF, PDF               │   │   │
│  │  │     Tamanho máximo: 10MB                                │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Justificativa da Correção *                                   │   │
│  │  [Página 15 foi digitalizada posteriormente após detecção de ]  │   │
│  │  [lacuna no processo de verificação de integridade.        ]  │   │
│  │  [___________________________________________________]          │   │
│  │  85 / 500 caracteres                                           │   │
│  │                                                                 │   │
│  │  Data de Referência (opcional)                                 │   │
│  │  [01/12/2025____]  ℹ️ Data em que a correção foi identificada │   │
│  │                                                                 │   │
│  │  ☑ Notificar supervisor sobre esta correção                    │   │
│  │  ☑ Registrar em log de auditoria                               │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│        [← Voltar]          [Cancelar]          [Próximo →]             │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Passo 4: Revisar Impacto

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Progresso: [████████████████░░] 80% (Passo 4 de 5)                    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Passo 4: Revisar Impacto da Correção                       │   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ Resumo da Correção                                        │ │   │
│  │  ├───────────────────────────────────────────────────────────┤ │   │
│  │  │                                                           │ │   │
│  │  │ Tipo de Correção:    INSERIR_PAGINA                      │ │   │
│  │  │ Página:              15 (Folha 8 - FRENTE)               │ │   │
│  │  │ Arquivo:             pagina_15_recuperada.jpg (2.1 MB)   │ │   │
│  │  │ Justificativa:       Página digitalizada posteriormente  │ │   │
│  │  │ Responsável:         João Silva (admin@cartorio.com)     │ │   │
│  │  │ Data/Hora:           01/12/2025 14:35                    │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ Análise de Impacto                                        │ │   │
│  │  ├───────────────────────────────────────────────────────────┤ │   │
│  │  │                                                           │ │   │
│  │  │ ✓ Páginas Afetadas:         1 (apenas pág. 15)           │ │   │
│  │  │ ✓ Renumeração Necessária:   NÃO                          │ │   │
│  │  │ ✓ Folhas Afetadas:          1 (Folha 8)                  │ │   │
│  │  │ ✓ Quebra de Sequência:      Será CORRIGIDA               │ │   │
│  │  │                                                           │ │   │
│  │  │ Status Antes:                                             │ │   │
│  │  │   ... → Pág. 14 ✓ → [Pág. 15 ✗] → Pág. 16 ✓ → ...      │ │   │
│  │  │                                                           │ │   │
│  │  │ Status Depois:                                            │ │   │
│  │  │   ... → Pág. 14 ✓ → Pág. 15 ✓ → Pág. 16 ✓ → ...        │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ✓ Validações Aprovadas                                    │ │   │
│  │  ├───────────────────────────────────────────────────────────┤ │   │
│  │  │                                                           │ │   │
│  │  │ ✓ Número de página disponível                            │ │   │
│  │  │ ✓ Tipo de página compatível (FRENTE)                     │ │   │
│  │  │ ✓ Sequência será restaurada                              │ │   │
│  │  │ ✓ Formato de imagem válido                               │ │   │
│  │  │ ✓ Qualidade de imagem adequada                           │ │   │
│  │  │ ✓ Justificativa fornecida                                │ │   │
│  │  │ ✓ Permissões do usuário validadas                        │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ℹ️ Registro de Auditoria                                  │ │   │
│  │  ├───────────────────────────────────────────────────────────┤ │   │
│  │  │                                                           │ │   │
│  │  │ Esta correção será registrada em:                         │ │   │
│  │  │ • Log de auditoria do sistema                            │ │   │
│  │  │ • Histórico do livro A-001                               │ │   │
│  │  │ • Notificação para supervisor                            │ │   │
│  │  │                                                           │ │   │
│  │  │ Rastreabilidade:                                          │ │   │
│  │  │ • Usuário: João Silva                                    │ │   │
│  │  │ • IP: 192.168.1.45                                       │ │   │
│  │  │ • Data: 01/12/2025 14:35:22                              │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│        [← Voltar]          [Cancelar]          [Próximo →]             │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Passo 5: Confirmar e Aplicar

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Progresso: [██████████████████] 100% (Passo 5 de 5)                   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Passo 5: Confirmar e Aplicar Correção                      │   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ⚠ Confirmação Final                                       │ │   │
│  │  │                                                           │ │   │
│  │  │ Você está prestes a aplicar a seguinte correção:          │ │   │
│  │  │                                                           │ │   │
│  │  │ Livro:           A-001 - Nascimentos                      │ │   │
│  │  │ Ação:            Inserir Página 15                        │ │   │
│  │  │ Impacto:         1 página afetada                         │ │   │
│  │  │ Reversível:      Sim (dentro de 24h)                      │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  Confirmação de Segurança *                                    │   │
│  │                                                                 │   │
│  │  ☑ Li e compreendi o impacto desta correção                    │   │
│  │  ☑ Verifiquei que a imagem corresponde à página 15             │   │
│  │  ☑ Confirmo que a justificativa está correta                   │   │
│  │  ☐ Autorizo a aplicação imediata desta correção                │   │
│  │     (Obrigatório para prosseguir)                              │   │
│  │                                                                 │   │
│  │  Senha de Confirmação *                                        │   │
│  │  [**********]  ℹ️ Digite sua senha para autorizar              │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ ℹ️ O que acontecerá ao aplicar:                            │ │   │
│  │  │                                                           │ │   │
│  │  │ 1. Imagem será processada e otimizada                     │ │   │
│  │  │ 2. Página 15 será inserida no sistema                     │ │   │
│  │  │ 3. Sequência será automaticamente corrigida               │ │   │
│  │  │ 4. Log de auditoria será atualizado                       │ │   │
│  │  │ 5. Supervisor será notificado                             │ │   │
│  │  │ 6. Relatório de integridade será atualizado               │ │   │
│  │  │                                                           │ │   │
│  │  │ Tempo estimado: 5-10 segundos                             │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  Opções Pós-Correção:                                          │   │
│  │                                                                 │   │
│  │  Após aplicar, deseja:                                         │   │
│  │  ◉ Retornar ao relatório de integridade                        │   │
│  │  ○ Visualizar a página corrigida                               │   │
│  │  ○ Verificar integridade novamente                             │   │
│  │  ○ Retornar à visualização do livro                            │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│        [← Voltar]          [Cancelar]    [✓ Aplicar Correção]         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Aplicando Correção

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                   ⏳ Aplicando Correção...                              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │  ✓ Validando dados de entrada                                  │   │
│  │  ✓ Processando imagem                                          │   │
│  │  ⏳ Inserindo página no banco de dados...                      │   │
│  │  ○ Atualizando sequência                                       │   │
│  │  ○ Registrando auditoria                                       │   │
│  │  ○ Notificando supervisor                                      │   │
│  │                                                                 │   │
│  │  Progresso: [████████████░░░░] 60%                             │   │
│  │                                                                 │   │
│  │  Por favor, aguarde. Não feche esta janela.                    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Inserção com Lacuna

### Detectar Lacuna ao Inserir

```
                ┌─────────────────────────────────────┐
                │ ⚠ Lacuna Detectada           [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │  Lacuna na Sequência                │
                │                                     │
                │  Você está tentando inserir:        │
                │  • Página: 47                       │
                │                                     │
                │  Mas a sequência possui lacuna:     │
                │  • Página 45: ✓ Existe              │
                │  • Página 46: ✗ Falta               │
                │  • Página 47: Tentando inserir      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ O que deseja fazer?         │    │
                │  │                             │    │
                │  │ ( ) Inserir pág. 46 antes   │    │
                │  │ ( ) Registrar lacuna e      │    │
                │  │     continuar com pág. 47   │    │
                │  │ ( ) Cancelar inserção       │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Continuar]       │
                │                                     │
                └─────────────────────────────────────┘
```

### Confirmação de Verso em Branco

```
                ┌─────────────────────────────────────┐
                │ Confirmar Verso em Branco    [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │  ℹ️ Marcar como Verso em Branco     │
                │                                     │
                │  Folha: 23                          │
                │  Página: 46 (Verso)                 │
                │                                     │
                │  Ao marcar como verso em branco:    │
                │  • Não será necessário upload       │
                │  • Sequência será mantida           │
                │  • Registro será auditado           │
                │                                     │
                │  Motivo (opcional):                 │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                │  Ex: "Verso em branco conforme      │
                │       livro físico original"        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Confirmar]       │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Sucesso e Erro

### Sucesso: Página Inserida

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                     [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Página inserida com sucesso!       │
                │                                     │
                │  Detalhes:                          │
                │  • Página: 46                       │
                │  • Folha: 23 (FRENTE)               │
                │  • Livro: A-001                     │
                │  • Arquivo: pagina_46.jpg           │
                │                                     │
                │  Sequência validada: ✓              │
                │  Integridade: ✓                     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Página]        [OK]           │
                │                                     │
                └─────────────────────────────────────┘
```

### Sucesso: Correção Aplicada

```
                ┌─────────────────────────────────────┐
                │ Correção Aplicada!           [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Correção aplicada com sucesso!     │
                │                                     │
                │  Tipo: INSERIR_PAGINA               │
                │  Página: 15 (Folha 8)               │
                │  Livro: A-001                       │
                │                                     │
                │  Ações realizadas:                  │
                │  ✓ Página inserida                  │
                │  ✓ Sequência corrigida              │
                │  ✓ Auditoria registrada             │
                │  ✓ Supervisor notificado            │
                │                                     │
                │  Inconsistências restantes: 5       │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Relatório]        [OK]        │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro: Validação Falhou

```
                ┌─────────────────────────────────────┐
                │ Erro de Validação            [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível inserir a página. │
                │                                     │
                │  Erro: Sequência inválida           │
                │                                     │
                │  Você tentou inserir um VERSO       │
                │  (pág. 46) sem a FRENTE (pág. 45).  │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Regra DUPLEX:               │    │
                │  │ A frente deve ser inserida  │    │
                │  │ antes do verso da mesma     │    │
                │  │ folha.                      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Inserir Frente]    [Cancelar]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro: Arquivo Inválido

```
                ┌─────────────────────────────────────┐
                │ Erro no Upload               [×]    │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Arquivo inválido                   │
                │                                     │
                │  Problemas detectados:              │
                │  • Formato não suportado (.bmp)     │
                │  • Tamanho muito grande (15 MB)     │
                │  • Resolução muito baixa (72 dpi)   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Requisitos:                 │    │
                │  │ • Formato: JPG, PNG, TIFF   │    │
                │  │ • Tamanho máx: 10 MB        │    │
                │  │ • Resolução mín: 300 dpi    │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Ajuda]    [Tentar Novamente]  │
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
│                                  │ ✓ Página       │ │
│                                  │   inserida!    │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Pág. inserida  │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Página Inserida:
┌─────────────────────────┐
│ ✓ Página 46 inserida    │
│   com sucesso           │
│ [×]                     │
└─────────────────────────┘

Sucesso - Correção Aplicada:
┌─────────────────────────┐
│ ✓ Correção aplicada     │
│   Pág. 15 inserida      │
│ [×]                     │
└─────────────────────────┘

Erro - Validação:
┌─────────────────────────┐
│ ✗ Sequência inválida    │
│   Insira frente antes   │
│ [×]                     │
└─────────────────────────┘

Aviso - Lacuna Detectada:
┌─────────────────────────┐
│ ⚠ Lacuna detectada      │
│   Pág. 45 faltante      │
│ [×]                     │
└─────────────────────────┘

Informação - Verificação:
┌─────────────────────────┐
│ ℹ️ Verificando...       │
│   6 inconsistências     │
│ [×]                     │
└─────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Livros > A-001 > Adicionar Página
```

### Paginação
```
« Anterior  [1] [2] [3] ... [15]  Próximo »
```

### Status Badge
```
[✓ OK]  [⚠ Lacuna]  [✗ Erro]  [ℹ Branco]  [⏳ Órfã]
```

### Card de Página
```
┌───────────┐
│  Folha 8  │
│  Pág. 15  │
│  [FRENTE] │
│           │
│  [IMG]    │
│           │
│  ✓ OK     │
│  [Ver]    │
└───────────┘

┌───────────┐
│  Folha 8  │
│  Pág. 16  │
│  [VERSO]  │
│           │
│  [Branco] │
│           │
│  ℹ Branco │
│  [Editar] │
└───────────┘

┌───────────┐
│  Folha 9  │
│  Pág. 17  │
│  [FRENTE] │
│           │
│  ⚠ Falta │
│           │
│  ⚠ Lacuna │
│ [Inserir] │
└───────────┘
```

### Progress Bar com Etapas
```
[✓ Etapa 1] [✓ Etapa 2] [⏳ Etapa 3] [○ Etapa 4] [○ Etapa 5]

Progresso: [████████████░░░░] 60% (Passo 3 de 5)
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Cards de Página

#### Desktop (6 cards por linha)
```
┌─────┬─────┬─────┬─────┬─────┬─────┐
│ P1  │ P2  │ P3  │ P4  │ P5  │ P6  │
└─────┴─────┴─────┴─────┴─────┴─────┘
```

#### Tablet (3 cards por linha)
```
┌─────┬─────┬─────┐
│ P1  │ P2  │ P3  │
├─────┼─────┼─────┤
│ P4  │ P5  │ P6  │
└─────┴─────┴─────┘
```

#### Mobile (1 card por linha)
```
┌─────┐
│ P1  │
├─────┤
│ P2  │
├─────┤
│ P3  │
└─────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/cards de páginas
Space     : Marca checkbox/seleciona opção
```

### Indicadores de Foco

```
Botão sem foco:   [Enviar Página]
Botão com foco:   [█ Enviar Página █] (borda destacada)

Card sem foco:    ┌───────────┐
                  │  Pág. 1   │
                  └───────────┘

Card com foco:    ┏━━━━━━━━━━━┓
                  ┃  Pág. 1   ┃
                  ┗━━━━━━━━━━━┛ (borda grossa)
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular (conforme especificação)
- **UI Library:** Angular Material
- **Upload:** ng2-file-upload ou ngx-dropzone
- **Visualização de Imagens:** ngx-gallery ou photoswipe
- **PDF Viewer:** ng2-pdf-viewer

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Aviso: Laranja (#ff9800)
  - Info: Azul (#2196f3)
  - Crítico: Vermelho escuro (#c62828)
- **Tipografia:** Roboto (padrão Material)
- **Animações:** Transições suaves (200-300ms)

### Validações Importantes
- [ ] Validar modo do livro (SIMPLEX/DUPLEX)
- [ ] Validar sequência frente-verso (DUPLEX)
- [ ] Detectar lacunas automaticamente
- [ ] Verificar duplicidade de páginas
- [ ] Validar formato e tamanho de imagem
- [ ] Registrar todas as ações em log de auditoria
- [ ] Notificar supervisor em correções críticas
- [ ] Permitir reversão de correções (24h)

### Boas Práticas
- [ ] Feedback visual imediato em uploads
- [ ] Preview de imagem antes de enviar
- [ ] Validação em tempo real de sequência
- [ ] Mensagens de erro específicas e acionáveis
- [ ] Confirmação para ações irreversíveis
- [ ] Estados de loading durante processamento
- [ ] Relatórios exportáveis (PDF, Excel)
- [ ] Notificações push para inconsistências

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
