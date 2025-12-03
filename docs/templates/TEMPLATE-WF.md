# Wireframes - RF###

**Versao:** 1.0
**Data:** YYYY-MM-DD
**RF Relacionado:** [RF### - Nome do Requisito]
**UC Relacionado:** [UC-RF###]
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
[Tela 01 - Listagem]
         │
         ├─→ [+ Novo] ──→ [Tela 02 - Criar]
         │                        │
         │                        └─→ [Salvar] ──→ [Tela 01]
         │
         └─→ [Editar] ──→ [Tela 03 - Editar]
                                  │
                                  └─→ [Salvar] ──→ [Tela 01]
```

---

## Tela 01 - [Nome da Tela Principal - Listagem]

### UC Relacionado
- **UC01:** [Nome do Caso de Uso]
- **Ator:** [Tipo de usuário]

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > [Módulo Atual]                     │
│                                                                 [+ Novo]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Competência ▼]  [Status ▼]  [_____________] [🔍 Buscar]      │   │
│  │  [Limpar Filtros]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 25 itens encontrados                      [Exportar ▼]    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ☑ │ Código │ Nome          │ Descrição    │ Status  │ Ações    │   │
│  ├───┼────────┼───────────────┼──────────────┼─────────┼──────────┤   │
│  │ ☐ │ A      │ Livro A       │ Nascimentos  │ ● Ativo │ [✏️] [🗑️] │   │
│  │ ☐ │ B      │ Livro B       │ Casamentos   │ ● Ativo │ [✏️] [🗑️] │   │
│  │ ☐ │ C      │ Livro C       │ Óbitos       │ ○ Inativo│ [✏️] [🗑️] │   │
│  │ ☐ │ NOTAS  │ Livro Notas   │ Escrituras   │ ● Ativo │ [✏️] [🗑️] │   │
│  │ ☐ │ 2      │ Livro 2       │ Reg. Geral   │ ● Ativo │ [✏️] [🗑️] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [Ações em lote ▼]                      « [1] [2] [3] ... [10] »       │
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
│ [Módulo Atual]            │
│                           │
│ Filtros:                  │
│ [Competência      ▼]      │
│ [Status           ▼]      │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro A              │ │
│ │ Código: A            │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Livro B              │ │
│ │ Código: B            │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│      [+ Novo Item]        │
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
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum item encontrado        │
│                                 │
│   [+ Cadastrar Primeiro Item]   │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar dados      │
│                                 │
│   Mensagem: [Detalhes do erro]  │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - [Criar Novo Item]

### UC Relacionado
- **UC02:** [Nome do Caso de Uso de Criação]
- **Ator:** [Tipo de usuário]

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > [Módulo] > Novo                    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo [Item]                                              [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  Código *                                                      │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Máximo 10 caracteres                                       │   │
│  │                                                                 │   │
│  │  Nome *                                                        │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 100 caracteres                                            │   │
│  │                                                                 │   │
│  │  Competência *                                                 │   │
│  │  [Selecione uma competência                           ▼]       │   │
│  │  ○ CIVIL    ○ NOTAS    ○ IMOVEIS                              │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações Avançadas                    [▼]  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Prefixo: [__________]  Sufixo: [__________]   │           │   │
│  │  │                                                 │           │   │
│  │  │  Paginação:                                     │           │   │
│  │  │  ◉ Simples    ○ Frente/Verso                   │           │   │
│  │  │                                                 │           │   │
│  │  │  Limite de Folhas: [________] (Opcional)       │           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Permitir Sublivros                          │           │   │
│  │  │                                                 │           │   │
│  │  │  Cor de Identificação: [#1976d2] [🎨]          │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Informações de Ajuda                         │           │   │
│  │  │                                                 │           │   │
│  │  │ • O código deve ser único por competência      │           │   │
│  │  │ • Após salvar, o código não poderá ser alterado│           │   │
│  │  │ • Paginação define como páginas são numeradas  │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar]                     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Código *                               │
│  [AB]                                   │
│  ✓ Disponível                           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Código *                               │
│  [A]                                    │
│  ✗ Código já existe nesta competência   │
└─────────────────────────────────────────┘
```

---

## Tela 03 - [Editar Item]

### UC Relacionado
- **UC03:** [Nome do Caso de Uso de Edição]
- **Ator:** [Tipo de usuário]

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > [Módulo] > Editar: A               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar [Item A]                                          [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Campos bloqueados não podem ser alterados                  │   │
│  │                                                                 │   │
│  │  Código (🔒 Bloqueado)                                         │   │
│  │  [A                    ] (campo desabilitado)                  │   │
│  │  ℹ️ Código não pode ser alterado após criação                  │   │
│  │                                                                 │   │
│  │  Nome *                                                        │   │
│  │  [Livro A - Nascimentos_____________________________]          │   │
│  │  25 / 100 caracteres                                           │   │
│  │                                                                 │   │
│  │  Competência (🔒 Bloqueado)                                    │   │
│  │  [CIVIL                ] (campo desabilitado)                  │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [Registro de nascimentos e documentos relacionados__]          │   │
│  │  [___________________________________________________]          │   │
│  │  52 / 500 caracteres                                           │   │
│  │                                                                 │   │
│  │  Status                                                        │   │
│  │  ◉ Ativo    ○ Inativo                                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Atenção: Alterações Restritas                │           │   │
│  │  │                                                 │           │   │
│  │  │ Este tipo possui 15 livros vinculados.         │           │   │
│  │  │ Campos críticos estão bloqueados.              │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📊 Estatísticas                                 │           │   │
│  │  │                                                 │           │   │
│  │  │ • Criado em: 15/01/2025 10:30                  │           │   │
│  │  │ • Criado por: João Silva                       │           │   │
│  │  │ • Última alteração: 20/01/2025 14:20           │           │   │
│  │  │ • Alterado por: Maria Santos                   │           │   │
│  │  │ • Livros vinculados: 15                        │           │   │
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

---

## Modal - [Confirmação de Ação]

### Deletar Item

```
                ┌─────────────────────────────────────┐
                │ Confirmar Exclusão            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja excluir:    │
                │                                     │
                │  • Código: A                        │
                │  • Nome: Livro A                    │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser   │    │
                │  │    desfeita!                │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motivo (opcional):                 │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

### Sucesso

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Item salvo com sucesso!            │
                │                                     │
                │  Código: A                          │
                │  Nome: Livro A - Nascimentos        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro

```
                ┌─────────────────────────────────────┐
                │ Erro ao Salvar                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível salvar o item.    │
                │                                     │
                │  Erro: Código já existe na          │
                │  competência selecionada.           │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes técnicos:          │    │
                │  │ HTTP 409 Conflict           │    │
                │  │ duplicate_key_error         │    │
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
│ │  ✓ Item salvo!    │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso:
┌─────────────────────────┐
│ ✓ Operação concluída    │
│ [×]                     │
└─────────────────────────┘

Erro:
┌─────────────────────────┐
│ ✗ Erro ao processar     │
│ [×]                     │
└─────────────────────────┘

Aviso:
┌─────────────────────────┐
│ ⚠ Atenção necessária    │
│ [×]                     │
└─────────────────────────┘

Informação:
┌─────────────────────────┐
│ ℹ️ Informação importante │
│ [×]                     │
└─────────────────────────┘
```

---

## Tela 04 - [Visualização Detalhada]

### UC Relacionado
- **UC04:** [Nome do Caso de Uso de Visualização]
- **Ator:** [Tipo de usuário]

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > [Módulo] > Detalhes: A             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [✏️ Editar] [🗑️ Excluir]        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Livro A - Nascimentos           │  │   │
│  │  │        [Ícone       │  │                                 │  │   │
│  │  │         ou          │  │ Código: A                       │  │   │
│  │  │        Logo]        │  │ Competência: CIVIL              │  │   │
│  │  │                     │  │ Status: ● Ativo                 │  │   │
│  │  │                     │  │                                 │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Configurações] [Histórico] [Estatísticas]    │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Nome:         Livro A - Nascimentos                    │   │   │
│  │  │  Código:       A                                        │   │   │
│  │  │  Competência:  CIVIL (Registro Civil)                   │   │   │
│  │  │  Descrição:    Registro de nascimentos e documentos... │   │   │
│  │  │  Status:       ● Ativo                                  │   │   │
│  │  │                                                          │   │   │
│  │  │  Configurações                                          │   │   │
│  │  │  ─────────────                                          │   │   │
│  │  │                                                          │   │   │
│  │  │  Prefixo:      NAC-                                     │   │   │
│  │  │  Sufixo:       /2025                                    │   │   │
│  │  │  Paginação:    Frente/Verso                             │   │   │
│  │  │  Limite:       200 folhas                               │   │   │
│  │  │  Sublivros:    Permitido                                │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria                                              │   │   │
│  │  │  ─────────                                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:    15/01/2025 10:30:45                      │   │   │
│  │  │  Criado por:   João Silva (admin@cartorio.com)          │   │   │
│  │  │  Atualizado:   20/01/2025 14:20:12                      │   │   │
│  │  │  Por:          Maria Santos (maria@cartorio.com)        │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - [Configurações Avançadas]

### Layout com Wizard/Steps

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Configurar [Recurso]                                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Progresso: [████████████░░░░░░] 60% (Passo 3 de 5)                    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  ● Passo 1: Informações Básicas (✓ Concluído)                  │   │
│  │  ● Passo 2: Configurações (✓ Concluído)                        │   │
│  │  ● Passo 3: Regras (Em Andamento)                              │   │
│  │  ○ Passo 4: Validação                                          │   │
│  │  ○ Passo 5: Confirmação                                        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Passo 3: Definir Regras                                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Selecione as regras que deseja aplicar:                       │   │
│  │                                                                 │   │
│  │  ☑ Validar sequência de numeração                              │   │
│  │  ☑ Exigir termo de abertura                                    │   │
│  │  ☐ Permitir fechamento automático                              │   │
│  │  ☑ Alertar quando atingir 90% da capacidade                    │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────┐             │   │
│  │  │ ℹ️ Dica: Regras podem ser alteradas depois    │             │   │
│  │  └───────────────────────────────────────────────┘             │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │        [← Voltar]          [Pular]          [Próximo →]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Módulo > Submódulo > Página Atual
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »

Ou com números de página:
« [1] [2] [3] [4] [5] »
```

### Tabs (Abas)
```
[● Aba Ativa] [Aba 2] [Aba 3] [Aba 4]
────────────────────────────────────
Conteúdo da aba ativa...
```

### Accordion
```
┌─────────────────────────────────┐
│ ► Seção Recolhida              │
├─────────────────────────────────┤
│ ▼ Seção Expandida              │
│                                 │
│   Conteúdo visível...           │
│   Mais conteúdo...              │
│                                 │
└─────────────────────────────────┘
```

### Cards
```
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  [Ícone]         │  │  [Ícone]         │  │  [Ícone]         │
│                  │  │                  │  │                  │
│  Título do Card  │  │  Título do Card  │  │  Título do Card  │
│  Descrição...    │  │  Descrição...    │  │  Descrição...    │
│                  │  │                  │  │                  │
│  [Ver Mais]      │  │  [Ver Mais]      │  │  [Ver Mais]      │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

### Timeline
```
  ○───────────────────────────────────────
  │ 15/01/2025 10:30 - Item criado
  │ Por: João Silva
  │
  ●───────────────────────────────────────
  │ 20/01/2025 14:20 - Item editado
  │ Por: Maria Santos
  │ Alterações: Nome, Descrição
  │
  ○───────────────────────────────────────
  │ 25/01/2025 09:15 - Status alterado
  │ Por: João Silva
  │ De: Ativo → Inativo
```

### Progress Bar
```
Carregando: [████████████████░░░░] 80%

Com etapas:
[✓ Etapa 1] [✓ Etapa 2] [⏳ Etapa 3] [○ Etapa 4]
```

### Tags/Badges
```
[● Ativo] [Pendente] [⚠️ Atenção] [✓ Concluído] [× Cancelado]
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

#### Desktop (3 colunas)
```
┌──────────┬──────────┬──────────┐
│  Card 1  │  Card 2  │  Card 3  │
└──────────┴──────────┴──────────┘
```

#### Tablet (2 colunas)
```
┌──────────┬──────────┐
│  Card 1  │  Card 2  │
├──────────┼──────────┤
│  Card 3  │          │
└──────────┴──────────┘
```

#### Mobile (1 coluna)
```
┌──────────┐
│  Card 1  │
├──────────┤
│  Card 2  │
├──────────┤
│  Card 3  │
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
Campo com foco:  [█████████████] (destaque visual)
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React, Vue.js ou Angular
- **UI Library:** Material-UI, Ant Design ou TailwindCSS
- **Ícones:** Material Icons, Font Awesome ou Heroicons
- **Gráficos:** Chart.js ou Recharts (se necessário)

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Definir paleta no design system
- **Tipografia:** Fonte principal + fonte de código
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Validação em tempo real quando possível
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para ações destrutivas
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | YYYY-MM-DD | [Nome] | Versão inicial |
