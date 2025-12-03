# Wireframes - RF003

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF003 - Controle de Acesso Granular (RBAC)]
**UC Relacionado:** [UC-RF003]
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

### Fluxo Principal

```
[Tela 01 - Listar Perfis]
         │
         ├─→ [+ Novo Perfil] ──→ [Tela 02 - Criar Perfil]
         │                               │
         │                               └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Editar] ──→ [Tela 03 - Editar Perfil]
         │                        │
         │                        └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Excluir] ──→ [Modal - Confirmar Exclusão]
         │                        │
         │                        └─→ [Confirmar] ──→ [Tela 01]
         │
         └─→ [Ver Detalhes] ──→ [Tela 04 - Detalhes do Perfil]

[Tela 05 - Atribuir Perfis ao Usuário]
         │
         └─→ [Salvar] ──→ [Cadastro de Usuário]

[Tela 06 - Minhas Permissões]
         │
         └─→ [Exportar PDF]
```

---

## Tela 01 - Listagem de Perfis (Roles)

### UC Relacionado
- **UC01:** Listar Perfis (Roles)
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Perfis de Acesso                   │
│                                                                         │
│  Gestão de Perfis de Acesso                            [+ Novo Perfil] │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [________________] 🔍    [Status ▼]    [Tipo ▼]               │   │
│  │   Buscar por nome                                              │   │
│  │  [Limpar Filtros]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 8 perfis encontrados                                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nome                 │ Descrição      │ Usuários │ Tipo    │ Ações│   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Administrador      │ Acesso total   │    3     │ Sistema │ [👁️] │   │
│  │                      │ ao sistema     │          │         │      │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Escrevente         │ Operações de   │   12     │ Sistema │ [✏️] │   │
│  │                      │ lavratura      │          │         │ [👁️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Atendente          │ Consultas e    │    8     │ Sistema │ [✏️] │   │
│  │                      │ atendimento    │          │         │ [👁️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Consulta           │ Somente leitura│    5     │ Sistema │ [✏️] │   │
│  │                      │                │          │         │ [👁️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Financeiro         │ Gestão         │    2     │ Sistema │ [✏️] │   │
│  │                      │ financeira     │          │         │ [👁️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Supervisor Notas   │ Supervisão     │    4     │ Custom  │ [✏️] │   │
│  │                      │ Competência    │          │         │ [👁️] │   │
│  │                      │ Notas          │          │         │ [🗑️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ● Auxiliar RTD       │ Auxiliar       │    6     │ Custom  │ [✏️] │   │
│  │                      │ Registro de    │          │         │ [👁️] │   │
│  │                      │ Títulos        │          │         │ [🗑️] │   │
│  ├──────────────────────┼────────────────┼──────────┼─────────┼──────┤   │
│  │ ○ Arquivista         │ Gestão de      │    0     │ Custom  │ [✏️] │   │
│  │   (Inativo)          │ arquivo morto  │          │         │ [👁️] │   │
│  │                      │                │          │         │ [🗑️] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ℹ️ Perfis do tipo "Sistema" não podem ser excluídos.                  │
│  ℹ️ Perfis "Sistema" podem ter permissões editadas mas não nome.       │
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
│ Perfis de Acesso          │
│                           │
│ Filtros:                  │
│ [___________] [🔍]        │
│ [Status     ▼]            │
│                           │
│ 8 perfis encontrados      │
│                           │
│ ┌───────────────────────┐ │
│ │ ● Administrador      │ │
│ │ Sistema | 3 usuários │ │
│ │ Acesso total ao      │ │
│ │ sistema              │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ● Escrevente         │ │
│ │ Sistema | 12 usuários│ │
│ │ Operações de         │ │
│ │ lavratura            │ │
│ │ [Editar] [Detalhes]  │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ● Atendente          │ │
│ │ Sistema | 8 usuários │ │
│ │ Consultas e          │ │
│ │ atendimento          │ │
│ │ [Editar] [Detalhes]  │ │
│ └───────────────────────┘ │
│                           │
│      [+ Novo Perfil]      │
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
│     Buscando perfis...          │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│      📋                         │
│   Nenhum perfil customizado     │
│                                 │
│   Os perfis padrão do sistema   │
│   já estão disponíveis.         │
│                                 │
│   [+ Criar Perfil Customizado]  │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar perfis     │
│                                 │
│   Mensagem: Falha na conexão    │
│   com servidor                  │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Criar Novo Perfil

### UC Relacionado
- **UC02:** Criar Perfil
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Perfis > Novo                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo Perfil de Acesso                                    [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Informações Básicas                                           │   │
│  │  ───────────────────                                           │   │
│  │                                                                 │   │
│  │  Nome do Perfil *                                              │   │
│  │  [_____________________________________________________]        │   │
│  │  0 / 50 caracteres                                             │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 200 caracteres                                            │   │
│  │                                                                 │   │
│  │  Copiar permissões de:                                         │   │
│  │  [Selecione um perfil existente (opcional)         ▼]          │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ ℹ️ Dica: Selecione um perfil similar para agilizar    │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  Permissões *                                                  │   │
│  │  ───────────                                                   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Livros                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar livros                                   │   │   │
│  │  │  ☑ Criar livros                                        │   │   │
│  │  │  ☐ Editar livros                                       │   │   │
│  │  │  ☐ Excluir livros                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Atos                                          │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar atos                                     │   │   │
│  │  │  ☑ Lavrar atos                                         │   │   │
│  │  │  ☑ Editar atos (próprios)                              │   │   │
│  │  │  ☐ Editar atos (todos)                                 │   │   │
│  │  │  ☐ Cancelar atos                                       │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Documentos                                    │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar documentos                               │   │   │
│  │  │  ☑ Upload de documentos                                │   │   │
│  │  │  ☑ Download de documentos                              │   │   │
│  │  │  ☐ Excluir documentos                                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Usuários (Clique para expandir)               │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Configurações (Clique para expandir)          │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Relatórios (Clique para expandir)             │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Financeiro (Clique para expandir)             │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ ⚠️ Pelo menos uma permissão deve ser selecionada      │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Criar Perfil]               │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Nome do Perfil *                       │
│  [Supervisor Geral]                     │
│  ✓ Nome disponível                      │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Nome do Perfil *                       │
│  [Administrador]                        │
│  ✗ Já existe perfil com este nome       │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Permissões selecionadas: 0             │
│  ✗ Selecione pelo menos uma permissão   │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Editar Perfil

### UC Relacionado
- **UC03:** Editar Perfil
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Perfis > Editar: Escrevente        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Perfil: Escrevente                                [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Este é um perfil do sistema                                │   │
│  │  O nome não pode ser alterado. Permissões podem ser editadas.  │   │
│  │                                                                 │   │
│  │  Informações Básicas                                           │   │
│  │  ───────────────────                                           │   │
│  │                                                                 │   │
│  │  Nome do Perfil (🔒 Bloqueado)                                 │   │
│  │  [Escrevente                        ] (campo desabilitado)     │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [Operações de lavratura de atos e registros________]          │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  42 / 200 caracteres                                           │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ 👥 12 usuários utilizam este perfil                   │     │   │
│  │  │                                                       │     │   │
│  │  │ Alterações terão efeito imediato para todos.         │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  Permissões                                                    │   │
│  │  ───────────                                                   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Livros                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar livros                                   │   │   │
│  │  │  ☑ Criar livros                                        │   │   │
│  │  │  ☑ Editar livros                                       │   │   │
│  │  │  ☐ Excluir livros                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Atos                                          │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar atos                                     │   │   │
│  │  │  ☑ Lavrar atos                                         │   │   │
│  │  │  ☑ Editar atos (próprios)                              │   │   │
│  │  │  ☐ Editar atos (todos)                                 │   │   │
│  │  │  ☐ Cancelar atos                                       │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ Módulo: Documentos                                    │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │  ☑ Visualizar documentos                               │   │   │
│  │  │  ☑ Upload de documentos                                │   │   │
│  │  │  ☑ Download de documentos                              │   │   │
│  │  │  ☐ Excluir documentos                                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Usuários                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► Módulo: Relatórios                                    │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  📊 Auditoria                                                  │   │
│  │  ─────────                                                     │   │
│  │                                                                 │   │
│  │  • Criado em: 15/10/2024 09:00                                 │   │
│  │  • Criado por: Sistema (instalação inicial)                    │   │
│  │  • Última alteração: 20/11/2025 14:30                          │   │
│  │  • Alterado por: Admin Master (admin@cartorio.com.br)          │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alterações]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal de Confirmação - Alteração com Impacto

```
                ┌─────────────────────────────────────┐
                │ Confirmar Alterações          [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  12 usuários utilizam este perfil.  │
                │                                     │
                │  As alterações de permissões serão  │
                │  aplicadas imediatamente para:      │
                │                                     │
                │  • João Silva (joao@cartorio.com)   │
                │  • Maria Santos (maria@cartorio.com)│
                │  • Pedro Costa (pedro@cartorio.com) │
                │  • E mais 9 usuários...             │
                │                                     │
                │  Usuários ativos precisarão fazer   │
                │  logout e login novamente.          │
                │                                     │
                │  Deseja continuar?                  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Confirmar]  │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 04 - Visualizar Detalhes do Perfil

### UC Relacionado
- **UC01:** Listar Perfis (Roles) - Fluxo Alternativo: Visualizar Detalhes
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Perfis > Detalhes: Escrevente      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [✏️ Editar]                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Escrevente                      │  │   │
│  │  │        [👤]         │  │                                 │  │   │
│  │  │                     │  │ Tipo: Perfil do Sistema         │  │   │
│  │  │     Ícone do        │  │ Status: ● Ativo                 │  │   │
│  │  │       Perfil        │  │ Usuários: 12                    │  │   │
│  │  │                     │  │                                 │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Permissões] [Usuários] [Histórico]                   │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Permissões Detalhadas                                  │   │   │
│  │  │  ────────────────────                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  ✓ MÓDULO: LIVROS                                       │   │   │
│  │  │    ✓ Visualizar livros                                  │   │   │
│  │  │    ✓ Criar livros                                       │   │   │
│  │  │    ✓ Editar livros                                      │   │   │
│  │  │    ✗ Excluir livros                                     │   │   │
│  │  │                                                          │   │   │
│  │  │  ✓ MÓDULO: ATOS                                         │   │   │
│  │  │    ✓ Visualizar atos                                    │   │   │
│  │  │    ✓ Lavrar atos                                        │   │   │
│  │  │    ✓ Editar atos (próprios)                             │   │   │
│  │  │    ✗ Editar atos (todos)                                │   │   │
│  │  │    ✗ Cancelar atos                                      │   │   │
│  │  │                                                          │   │   │
│  │  │  ✓ MÓDULO: DOCUMENTOS                                   │   │   │
│  │  │    ✓ Visualizar documentos                              │   │   │
│  │  │    ✓ Upload de documentos                               │   │   │
│  │  │    ✓ Download de documentos                             │   │   │
│  │  │    ✗ Excluir documentos                                 │   │   │
│  │  │                                                          │   │   │
│  │  │  ✗ MÓDULO: USUÁRIOS                                     │   │   │
│  │  │    (Sem permissões neste módulo)                        │   │   │
│  │  │                                                          │   │   │
│  │  │  ✗ MÓDULO: CONFIGURAÇÕES                                │   │   │
│  │  │    (Sem permissões neste módulo)                        │   │   │
│  │  │                                                          │   │   │
│  │  │  ✓ MÓDULO: RELATÓRIOS                                   │   │   │
│  │  │    ✓ Visualizar relatórios                              │   │   │
│  │  │    ✓ Exportar relatórios                                │   │   │
│  │  │                                                          │   │   │
│  │  │  ✗ MÓDULO: FINANCEIRO                                   │   │   │
│  │  │    (Sem permissões neste módulo)                        │   │   │
│  │  │                                                          │   │   │
│  │  │                                                          │   │   │
│  │  │  Resumo: 13 permissões ativas de 32 disponíveis         │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba: Usuários

```
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Permissões] [● Usuários] [Histórico]                   │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Usuários com este Perfil (12)                          │   │   │
│  │  │  ──────────────────────────                             │   │   │
│  │  │                                                          │   │   │
│  │  │  [___________________] 🔍    [Competência ▼]            │   │   │
│  │  │   Buscar usuário                                        │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ Nome          │ Email             │ Competências│     │   │   │
│  │  │  ├───────────────┼───────────────────┼─────────────┤     │   │   │
│  │  │  │ João Silva    │ joao@cartorio.com │ Notas, Civil│     │   │   │
│  │  │  │               │                   │             │     │   │   │
│  │  │  ├───────────────┼───────────────────┼─────────────┤     │   │   │
│  │  │  │ Maria Santos  │ maria@cartorio.com│ Notas       │     │   │   │
│  │  │  │               │                   │             │     │   │   │
│  │  │  ├───────────────┼───────────────────┼─────────────┤     │   │   │
│  │  │  │ Pedro Costa   │ pedro@cartorio.com│ RTD, Protesto│    │   │   │
│  │  │  │               │                   │             │     │   │   │
│  │  │  ├───────────────┼───────────────────┼─────────────┤     │   │   │
│  │  │  │ Ana Oliveira  │ ana@cartorio.com  │ Notas       │     │   │   │
│  │  │  │               │                   │             │     │   │   │
│  │  │  ├───────────────┼───────────────────┼─────────────┤     │   │   │
│  │  │  │ Carlos Souza  │ carlos@cartorio...│ Civil       │     │   │   │
│  │  │  │               │                   │             │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  [Exportar Lista de Usuários]                           │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
```

### Aba: Histórico

```
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Permissões] [Usuários] [● Histórico]                   │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Histórico de Alterações                                │   │   │
│  │  │  ──────────────────────                                 │   │   │
│  │  │                                                          │   │   │
│  │  │  ○───────────────────────────────────────               │   │   │
│  │  │  │ 15/10/2024 09:00 - Perfil criado                     │   │   │
│  │  │  │ Por: Sistema (instalação inicial)                    │   │   │
│  │  │  │ Tipo: Criação                                        │   │   │
│  │  │  │                                                       │   │   │
│  │  │  ●───────────────────────────────────────               │   │   │
│  │  │  │ 20/11/2025 14:30 - Permissões editadas               │   │   │
│  │  │  │ Por: Admin Master (admin@cartorio.com.br)            │   │   │
│  │  │  │ Tipo: Edição                                         │   │   │
│  │  │  │ Alterações:                                          │   │   │
│  │  │  │   + Adicionado: "Editar livros"                      │   │   │
│  │  │  │   - Removido: "Excluir documentos"                   │   │   │
│  │  │  │                                                       │   │   │
│  │  │  ○───────────────────────────────────────               │   │   │
│  │  │  │ 05/11/2025 10:15 - Descrição atualizada              │   │   │
│  │  │  │ Por: Admin Master (admin@cartorio.com.br)            │   │   │
│  │  │  │ Tipo: Edição                                         │   │   │
│  │  │  │ Alterações:                                          │   │   │
│  │  │  │   Descrição alterada                                 │   │   │
│  │  │  │                                                       │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
```

---

## Tela 05 - Atribuir Perfis ao Usuário (Por Competência)

### UC Relacionado
- **UC05:** Atribuir Perfil a Usuário
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Usuários > Editar: João Silva > Perfis             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Atribuir Perfis de Acesso - João Silva                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  👤 João Silva (joao@cartorio.com.br)                          │   │
│  │  Status: ● Ativo | Último acesso: 01/12/2025 08:30             │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ ℹ️ Defina o perfil de acesso para cada competência    │     │   │
│  │  │                                                       │     │   │
│  │  │ Usuários podem ter perfis diferentes em cada         │     │   │
│  │  │ competência. Deixe em branco para bloquear acesso.   │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  Perfis por Competência *                                      │   │
│  │  ───────────────────────                                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência: NOTAS                                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Perfil de Acesso:                                     │   │   │
│  │  │  [Escrevente                                    ▼]      │   │   │
│  │  │                                                         │   │   │
│  │  │  Permissões principais:                                │   │   │
│  │  │  • Visualizar e criar livros                           │   │   │
│  │  │  • Lavrar e editar atos próprios                       │   │   │
│  │  │  • Upload/download de documentos                       │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência: CIVIL (Registro Civil)                     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Perfil de Acesso:                                     │   │   │
│  │  │  [Atendente                                     ▼]      │   │   │
│  │  │                                                         │   │   │
│  │  │  Permissões principais:                                │   │   │
│  │  │  • Visualizar livros e atos                            │   │   │
│  │  │  • Upload de documentos                                │   │   │
│  │  │  • Consultas e atendimento                             │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência: RTD (Registro de Títulos e Documentos)     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Perfil de Acesso:                                     │   │   │
│  │  │  [-- Sem acesso --                              ▼]      │   │   │
│  │  │                                                         │   │   │
│  │  │  ⚠️ Usuário não terá acesso a esta competência         │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência: PROTESTO                                   │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Perfil de Acesso:                                     │   │   │
│  │  │  [Consulta                                      ▼]      │   │   │
│  │  │                                                         │   │   │
│  │  │  Permissões principais:                                │   │   │
│  │  │  • Somente leitura                                     │   │   │
│  │  │  • Visualizar livros e atos                            │   │   │
│  │  │  • Download de documentos                              │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência: IMÓVEIS (Registro de Imóveis)              │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Perfil de Acesso:                                     │   │   │
│  │  │  [-- Sem acesso --                              ▼]      │   │   │
│  │  │                                                         │   │   │
│  │  │  ⚠️ Usuário não terá acesso a esta competência         │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [Aplicar mesmo perfil em todas]                               │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ ⚠️ Pelo menos uma competência deve ter perfil         │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Perfis]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Aplicar em Todas as Competências

```
                ┌─────────────────────────────────────┐
                │ Aplicar Perfil em Todas       [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Selecione o perfil a ser aplicado  │
                │  em todas as competências:          │
                │                                     │
                │  [Selecione um perfil       ▼]      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Isso substituirá todos   │    │
                │  │    os perfis atuais         │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Aplicar]         │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 06 - Minhas Permissões (Visão do Usuário)

### UC Relacionado
- **UC07:** Listar Permissões do Usuário
- **Ator:** Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Meu Perfil > Minhas Permissões                     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Minhas Permissões                        [📄 Exportar PDF]      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  👤 João Silva (joao@cartorio.com.br)                          │   │
│  │  Último acesso: 01/12/2025 08:30                               │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ ℹ️ Visualize suas permissões em cada competência      │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ NOTAS                                                 │   │   │
│  │  │    Perfil: Escrevente                                   │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  LIVROS                                                │   │   │
│  │  │  ✓ Visualizar livros                                   │   │   │
│  │  │  ✓ Criar livros                                        │   │   │
│  │  │  ✓ Editar livros                                       │   │   │
│  │  │  ✗ Excluir livros                                      │   │   │
│  │  │                                                         │   │   │
│  │  │  ATOS                                                  │   │   │
│  │  │  ✓ Visualizar atos                                     │   │   │
│  │  │  ✓ Lavrar atos                                         │   │   │
│  │  │  ✓ Editar atos (próprios)                              │   │   │
│  │  │  ✗ Editar atos (todos)                                 │   │   │
│  │  │  ✗ Cancelar atos                                       │   │   │
│  │  │                                                         │   │   │
│  │  │  DOCUMENTOS                                            │   │   │
│  │  │  ✓ Visualizar documentos                               │   │   │
│  │  │  ✓ Upload de documentos                                │   │   │
│  │  │  ✓ Download de documentos                              │   │   │
│  │  │  ✗ Excluir documentos                                  │   │   │
│  │  │                                                         │   │   │
│  │  │  RELATÓRIOS                                            │   │   │
│  │  │  ✓ Visualizar relatórios                               │   │   │
│  │  │  ✓ Exportar relatórios                                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ CIVIL (Registro Civil)                                │   │   │
│  │  │    Perfil: Atendente                                    │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  LIVROS                                                │   │   │
│  │  │  ✓ Visualizar livros                                   │   │   │
│  │  │  ✗ Criar livros                                        │   │   │
│  │  │  ✗ Editar livros                                       │   │   │
│  │  │  ✗ Excluir livros                                      │   │   │
│  │  │                                                         │   │   │
│  │  │  ATOS                                                  │   │   │
│  │  │  ✓ Visualizar atos                                     │   │   │
│  │  │  ✗ Lavrar atos                                         │   │   │
│  │  │  ✗ Editar atos                                         │   │   │
│  │  │  ✗ Cancelar atos                                       │   │   │
│  │  │                                                         │   │   │
│  │  │  DOCUMENTOS                                            │   │   │
│  │  │  ✓ Visualizar documentos                               │   │   │
│  │  │  ✓ Upload de documentos                                │   │   │
│  │  │  ✓ Download de documentos                              │   │   │
│  │  │  ✗ Excluir documentos                                  │   │   │
│  │  │                                                         │   │   │
│  │  │  RELATÓRIOS                                            │   │   │
│  │  │  ✓ Visualizar relatórios                               │   │   │
│  │  │  ✗ Exportar relatórios                                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► RTD (Registro de Títulos e Documentos)                │   │   │
│  │  │    (Sem acesso - Clique para expandir)                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ▼ PROTESTO                                              │   │   │
│  │  │    Perfil: Consulta                                     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  LIVROS                                                │   │   │
│  │  │  ✓ Visualizar livros                                   │   │   │
│  │  │  ✗ Criar livros                                        │   │   │
│  │  │  ✗ Editar livros                                       │   │   │
│  │  │  ✗ Excluir livros                                      │   │   │
│  │  │                                                         │   │   │
│  │  │  ATOS                                                  │   │   │
│  │  │  ✓ Visualizar atos                                     │   │   │
│  │  │  ✗ Lavrar atos                                         │   │   │
│  │  │  ✗ Editar atos                                         │   │   │
│  │  │  ✗ Cancelar atos                                       │   │   │
│  │  │                                                         │   │   │
│  │  │  DOCUMENTOS                                            │   │   │
│  │  │  ✓ Visualizar documentos                               │   │   │
│  │  │  ✗ Upload de documentos                                │   │   │
│  │  │  ✓ Download de documentos                              │   │   │
│  │  │  ✗ Excluir documentos                                  │   │   │
│  │  │                                                         │   │   │
│  │  │  RELATÓRIOS                                            │   │   │
│  │  │  ✓ Visualizar relatórios                               │   │   │
│  │  │  ✗ Exportar relatórios                                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ► IMÓVEIS (Registro de Imóveis)                         │   │   │
│  │  │    (Sem acesso - Clique para expandir)                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Resumo: Acesso a 3 de 5 competências                          │   │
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
│ Minhas Permissões         │
│                           │
│ João Silva                │
│ joao@cartorio.com.br      │
│                           │
│ [📄 Exportar PDF]         │
│                           │
│ ┌───────────────────────┐ │
│ │ ▼ NOTAS               │ │
│ │ Perfil: Escrevente    │ │
│ ├───────────────────────┤ │
│ │                       │ │
│ │ LIVROS                │ │
│ │ ✓ Visualizar          │ │
│ │ ✓ Criar               │ │
│ │ ✓ Editar              │ │
│ │ ✗ Excluir             │ │
│ │                       │ │
│ │ ATOS                  │ │
│ │ ✓ Visualizar          │ │
│ │ ✓ Lavrar              │ │
│ │ ✓ Editar (próprios)   │ │
│ │ ✗ Cancelar            │ │
│ │                       │ │
│ │ [Ver todas...]        │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ▼ CIVIL               │ │
│ │ Perfil: Atendente     │ │
│ ├───────────────────────┤ │
│ │                       │ │
│ │ LIVROS                │ │
│ │ ✓ Visualizar          │ │
│ │ ✗ Criar               │ │
│ │                       │ │
│ │ [Ver todas...]        │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ► RTD                 │ │
│ │ (Sem acesso)          │ │
│ └───────────────────────┘ │
│                           │
│ Acesso a 3/5 competências │
│                           │
└───────────────────────────┘
```

---

## Modal - Confirmação de Exclusão de Perfil

### UC Relacionado
- **UC04:** Excluir Perfil

```
                ┌─────────────────────────────────────┐
                │ Confirmar Exclusão            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja excluir o   │
                │  perfil:                            │
                │                                     │
                │  • Nome: Supervisor Notas           │
                │  • Usuários: 0                      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser   │    │
                │  │    desfeita!                │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motivo da exclusão (opcional):     │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

### Exceção: Perfil do Sistema

```
                ┌─────────────────────────────────────┐
                │ Ação Não Permitida            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✗ Erro                             │
                │                                     │
                │  Perfis do sistema não podem ser    │
                │  excluídos.                         │
                │                                     │
                │  Perfil: Administrador              │
                │  Tipo: Sistema                      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Você pode editar as      │    │
                │  │    permissões, mas não      │    │
                │  │    excluir este perfil.     │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
                │                                     │
                └─────────────────────────────────────┘
```

### Exceção: Perfil em Uso

```
                ┌─────────────────────────────────────┐
                │ Exclusão Bloqueada            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Este perfil possui 4 usuários      │
                │  vinculados.                        │
                │                                     │
                │  Perfil: Supervisor Notas           │
                │  Usuários:                          │
                │  • João Silva (joao@cartorio.com)   │
                │  • Maria Santos (maria@cartorio.com)│
                │  • Pedro Costa (pedro@cartorio.com) │
                │  • Ana Oliveira (ana@cartorio.com)  │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Reatribua esses usuários │    │
                │  │    a outro perfil antes de  │    │
                │  │    excluir.                 │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Sucesso

### Perfil Criado

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Perfil criado com sucesso!         │
                │                                     │
                │  Nome: Supervisor Geral             │
                │                                     │
                │  O perfil já está disponível para   │
                │  ser atribuído aos usuários.        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Perfil Atualizado

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Perfil atualizado com sucesso!     │
                │                                     │
                │  Nome: Escrevente                   │
                │                                     │
                │  12 usuários afetados.              │
                │  Permissões atualizadas.            │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Perfil Excluído

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Perfil excluído com sucesso!       │
                │                                     │
                │  Nome: Supervisor Notas             │
                │                                     │
                │  O perfil foi removido do sistema.  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Perfis Atribuídos

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Perfis atualizados com sucesso!    │
                │                                     │
                │  Usuário: João Silva                │
                │                                     │
                │  Competências com acesso: 3         │
                │  • Notas (Escrevente)               │
                │  • Civil (Atendente)                │
                │  • Protesto (Consulta)              │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erro

### Nome Duplicado

```
                ┌─────────────────────────────────────┐
                │ Erro ao Criar Perfil          [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível criar o perfil.   │
                │                                     │
                │  Erro: Já existe perfil com o nome  │
                │  "Escrevente" neste cartório.       │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes técnicos:          │    │
                │  │ HTTP 409 Conflict           │    │
                │  │ duplicate_role_name         │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Detalhes]    [Voltar]         │
                │                                     │
                └─────────────────────────────────────┘
```

### Nenhuma Permissão Selecionada

```
                ┌─────────────────────────────────────┐
                │ Validação                     [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ⚠️                        │
                │                                     │
                │  Nenhuma permissão selecionada      │
                │                                     │
                │  Selecione pelo menos uma permissão │
                │  para o perfil.                     │
                │                                     │
                │  Um perfil sem permissões não       │
                │  permitirá acesso ao sistema.       │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
                │                                     │
                └─────────────────────────────────────┘
```

### Auto-rebaixamento Bloqueado

```
                ┌─────────────────────────────────────┐
                │ Ação Não Permitida            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ⚠️                        │
                │                                     │
                │  Não é possível rebaixar seu        │
                │  próprio perfil de Administrador.   │
                │                                     │
                │  Você está tentando remover ou      │
                │  alterar seu perfil de Admin.       │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Peça a outro             │    │
                │  │    administrador para       │    │
                │  │    realizar esta alteração. │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
                │                                     │
                └─────────────────────────────────────┘
```

### Nenhuma Competência Atribuída

```
                ┌─────────────────────────────────────┐
                │ Validação                     [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ⚠️                        │
                │                                     │
                │  Nenhuma competência com perfil     │
                │                                     │
                │  O usuário deve ter perfil em pelo  │
                │  menos uma competência.             │
                │                                     │
                │  Sem perfis atribuídos, o usuário   │
                │  não terá acesso ao sistema.        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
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
│ │  ✓ Perfil salvo!  │ │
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
│ ✓ Perfil criado!        │
│ [×]                     │
└─────────────────────────┘

┌─────────────────────────┐
│ ✓ Permissões atualizadas│
│ [×]                     │
└─────────────────────────┘

┌─────────────────────────┐
│ ✓ Perfil excluído!      │
│ [×]                     │
└─────────────────────────┘

Erro:
┌─────────────────────────┐
│ ✗ Erro ao salvar perfil │
│ [×]                     │
└─────────────────────────┘

┌─────────────────────────┐
│ ✗ Nome já existe        │
│ [×]                     │
└─────────────────────────┘

Aviso:
┌─────────────────────────┐
│ ⚠ Perfil em uso         │
│ [×]                     │
└─────────────────────────┘

┌─────────────────────────┐
│ ⚠ Selecione permissões  │
│ [×]                     │
└─────────────────────────┘

Informação:
┌─────────────────────────┐
│ ℹ️ Cache atualizado      │
│ [×]                     │
└─────────────────────────┘

┌─────────────────────────┐
│ ℹ️ 12 usuários afetados  │
│ [×]                     │
└─────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Perfis de Acesso
Home > Configurações > Perfis > Novo
Home > Configurações > Perfis > Editar: Escrevente
Home > Meu Perfil > Minhas Permissões
```

### Accordion de Permissões
```
┌─────────────────────────────────┐
│ ▼ Módulo: Livros                │
├─────────────────────────────────┤
│  ☑ Visualizar livros            │
│  ☑ Criar livros                 │
│  ☐ Editar livros                │
│  ☐ Excluir livros               │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ► Módulo: Usuários (Recolhido)  │
└─────────────────────────────────┘
```

### Badge de Tipo de Perfil
```
[Sistema]   [Custom]   [● Ativo]   [○ Inativo]
```

### Card de Competência
```
┌─────────────────────────────────┐
│ Competência: NOTAS              │
├─────────────────────────────────┤
│                                 │
│  Perfil: [Escrevente      ▼]    │
│                                 │
│  Permissões principais:         │
│  • Visualizar e criar livros    │
│  • Lavrar atos                  │
│                                 │
└─────────────────────────────────┘
```

### Resumo de Permissões
```
┌─────────────────────────────────┐
│ Resumo de Permissões            │
├─────────────────────────────────┤
│                                 │
│  13 de 32 permissões ativas     │
│                                 │
│  ✓ 4 módulos com acesso         │
│  ✗ 3 módulos sem acesso         │
│                                 │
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

### Adaptação de Tabela (Desktop → Mobile)

#### Desktop
```
┌─────────────────────────────────────────────────────┐
│ Nome          │ Descrição    │ Usuários │ Tipo    │ │
├───────────────┼──────────────┼──────────┼─────────┤ │
│ Administrador │ Acesso total │    3     │ Sistema │ │
│ Escrevente    │ Lavratura    │   12     │ Sistema │ │
└─────────────────────────────────────────────────────┘
```

#### Mobile (Cards)
```
┌───────────────────────┐
│ ● Administrador      │
│ Sistema | 3 usuários │
│ Acesso total ao      │
│ sistema              │
│ [Ver Detalhes]       │
└───────────────────────┘

┌───────────────────────┐
│ ● Escrevente         │
│ Sistema | 12 usuários│
│ Operações de         │
│ lavratura            │
│ [Editar] [Detalhes]  │
└───────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e checkboxes
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/selects
Space     : Marca/desmarca checkbox
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual)

Checkbox sem foco:  ☑ Visualizar livros
Checkbox com foco:  ☑ Visualizar livros (borda destacada)
```

### Leitores de Tela

- Todos os campos têm labels descritivos
- Checkboxes agrupados por módulo (fieldset/legend)
- Mensagens de erro anunciadas
- Estados de loading anunciados
- Breadcrumbs navegáveis

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React (com Fuse React Admin Template)
- **UI Library:** Material-UI (incluído no Fuse)
- **Ícones:** Material Icons
- **Formulários:** React Hook Form + Yup
- **Estado Global:** Redux ou Context API

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta do Fuse (primária, secundária, sucesso, erro, aviso)
- **Tipografia:** Roboto (padrão Material-UI)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Cache de permissões para performance
- [x] Invalidação de cache ao alterar perfis

### Segurança
- Verificação de permissões no backend (middleware)
- Tokens JWT com claims de permissões
- Cache de permissões com TTL de 5 minutos
- Logout forçado ao alterar perfil do próprio usuário
- Log de auditoria para todas as alterações

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
