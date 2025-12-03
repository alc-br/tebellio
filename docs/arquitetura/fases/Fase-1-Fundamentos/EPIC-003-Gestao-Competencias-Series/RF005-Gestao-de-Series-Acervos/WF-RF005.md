# Wireframes - RF005

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF005 - Gestao de Series (Acervos)]
**UC Relacionado:** [UC-RF005]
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
⭐ Padrão/Favorito
🔒 Bloqueado/Imutável
```

---

## Navegação entre Telas

### Fluxo Principal - Gestão de Séries

```
[Tela 01 - Listagem de Séries]
         │
         ├─→ [+ Nova Série] ──→ [Tela 02 - Criar Série]
         │                              │
         │                              └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Editar] ──→ [Tela 03 - Editar Série]
         │                        │
         │                        └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 04 - Detalhes da Série]
         │                              │
         │                              └─→ [Editar] ──→ [Tela 03]
         │
         ├─→ [Ativar/Desativar] ──→ [Modal Confirmação]
         │                                  │
         │                                  └─→ [Confirmar] ──→ [Tela 01]
         │
         └─→ [Transferir Livros] ──→ [Tela 05 - Transferência]
                                            │
                                            └─→ [Confirmar] ──→ [Tela 01]
```

### Fluxo Secundário - Seleção de Série de Trabalho

```
[Usuário inicia operação (criar livro, novo ato)]
         │
         ├─→ [Competência com série única] ──→ [Prossegue automaticamente]
         │
         └─→ [Competência com múltiplas séries] ──→ [Tela 06 - Seletor de Série]
                                                            │
                                                            └─→ [Prossegue com série selecionada]
```

---

## Tela 01 - Listagem de Séries

### UC Relacionado
- **UC01:** Listar Series
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências > NOTAS > Séries                  │
│                                                                         [+ Nova Série]│
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                                     │   │
│  │                                                                             │   │
│  │  [Tipo ▼]  [Status ▼]  [_______________ Buscar por código ou nome] [🔍]    │   │
│  │  [Limpar Filtros]                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  Competência Selecionada: NOTAS - Registro de Notas e Protesto                     │
│  Resultados: 4 séries encontradas                               [Exportar CSV ▼]   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Código │ Nome              │ Tipo        │ Livros │ Último Ato │ Status │ Ações│
│  ├────────┼───────────────────┼─────────────┼────────┼────────────┼────────┼──────┤
│  │ SEDE   │ Série Principal   │ SEDE        │   12   │ 29/11/2025 │ ● Ativo│ ⭐   │
│  │ ⭐     │                   │             │        │            │        │[✏️][👁]│
│  ├────────┼───────────────────┼─────────────┼────────┼────────────┼────────┼──────┤
│  │ DIST01 │ Distrito Vila Nova│ DISTRITO    │    5   │ 25/11/2025 │ ● Ativo│[✏️][👁]│
│  │        │                   │             │        │            │        │      │
│  ├────────┼───────────────────┼─────────────┼────────┼────────────┼────────┼──────┤
│  │ ARQ    │ Arquivo Histórico │ ARQUIVO     │   48   │ 15/10/2020 │○ Inativo│[✏️][👁]│
│  │        │                   │             │        │            │        │      │
│  ├────────┼───────────────────┼─────────────┼────────┼────────────┼────────┼──────┤
│  │ INC2OF │ Ex-2º Ofício      │ INCORPORADO │   18   │ 30/06/2023 │ ● Ativo│[✏️][👁]│
│  │        │                   │             │        │            │        │      │
│  └─────────────────────────────────────────────────────────────────────────────────┘
│                                                                                     │
│  ⭐ = Série Padrão                                                                  │
│  👁 = Ver Detalhes | ✏️ = Editar                                                     │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Ações Rápidas:                                                              │   │
│  │ [🔄 Transferir Livros entre Séries]  [📊 Relatório de Séries]              │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌─────────────────────────────┐
│ ÁREA DE CONTEÚDO            │
├─────────────────────────────┤
│                             │
│ Séries - NOTAS              │
│                             │
│ Filtros:                    │
│ [Tipo            ▼]         │
│ [Status          ▼]         │
│ [___________] [🔍]          │
│                             │
│ ┌─────────────────────────┐ │
│ │ ⭐ SEDE                  │ │
│ │ Série Principal         │ │
│ │ Tipo: SEDE              │ │
│ │ Livros: 12              │ │
│ │ Status: ● Ativo         │ │
│ │ [Ver Detalhes] [Editar] │ │
│ └─────────────────────────┘ │
│                             │
│ ┌─────────────────────────┐ │
│ │ DIST01                  │ │
│ │ Distrito Vila Nova      │ │
│ │ Tipo: DISTRITO          │ │
│ │ Livros: 5               │ │
│ │ Status: ● Ativo         │ │
│ │ [Ver Detalhes] [Editar] │ │
│ └─────────────────────────┘ │
│                             │
│ ┌─────────────────────────┐ │
│ │ ARQ                     │ │
│ │ Arquivo Histórico       │ │
│ │ Tipo: ARQUIVO           │ │
│ │ Livros: 48              │ │
│ │ Status: ○ Inativo       │ │
│ │ [Ver Detalhes] [Editar] │ │
│ └─────────────────────────┘ │
│                             │
│      [+ Nova Série]         │
│                             │
└─────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando séries... │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Séries)
```
┌─────────────────────────────────────────┐
│                                         │
│      📚                                 │
│   Nenhuma série cadastrada              │
│                                         │
│   Esta competência ainda não possui     │
│   séries para organizar seus livros.    │
│                                         │
│   [+ Criar Primeira Série]              │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────────┐
│                                     │
│   ✗ Erro ao carregar séries         │
│                                     │
│   Não foi possível carregar a lista │
│   de séries da competência.         │
│                                     │
│   Detalhes: Timeout ao consultar    │
│   banco de dados                    │
│                                     │
│   [Tentar Novamente]                │
│                                     │
└─────────────────────────────────────┘
```

---

## Tela 02 - Criar Nova Série

### UC Relacionado
- **UC02:** Criar Serie
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências > NOTAS > Séries > Nova           │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Nova Série                                                           [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Competência Selecionada: NOTAS - Registro de Notas e Protesto             │   │
│  │                                                                             │   │
│  │  ┌────── Informações Básicas ──────────────────────────────────────────┐   │   │
│  │  │                                                                      │   │   │
│  │  │  Código *                                                           │   │   │
│  │  │  [_____________________]                                            │   │   │
│  │  │  ℹ️ Máximo 20 caracteres. Não poderá ser alterado após criação.    │   │   │
│  │  │  ✓ Código disponível                                               │   │   │
│  │  │                                                                      │   │   │
│  │  │  Nome *                                                             │   │   │
│  │  │  [___________________________________________________________]       │   │   │
│  │  │  0 / 100 caracteres                                                 │   │   │
│  │  │                                                                      │   │   │
│  │  │  Descrição                                                          │   │   │
│  │  │  [___________________________________________________________]       │   │   │
│  │  │  [___________________________________________________________]       │   │   │
│  │  │  [___________________________________________________________]       │   │   │
│  │  │  0 / 500 caracteres                                                 │   │   │
│  │  │                                                                      │   │   │
│  │  │  Tipo de Série *                                                    │   │   │
│  │  │  ◉ SEDE - Acervo principal do cartório                             │   │   │
│  │  │  ○ DISTRITO - Acervo de distrito anexado                           │   │   │
│  │  │  ○ ARQUIVO - Livros arquivados/findos                              │   │   │
│  │  │  ○ INCORPORADO - Acervo de cartório extinto                        │   │   │
│  │  │  ○ ESPECIAL - Séries especiais                                     │   │   │
│  │  │                                                                      │   │   │
│  │  │  Configurações                                                      │   │   │
│  │  │  ☐ Definir como série padrão desta competência                     │   │   │
│  │  │  ℹ️ A série padrão será usada automaticamente em novas operações   │   │   │
│  │  │                                                                      │   │   │
│  │  │  Cor de Identificação                                               │   │   │
│  │  │  [#1976d2] [🎨]                                                     │   │   │
│  │  │  ℹ️ Cor para identificação visual nos relatórios e dashboard       │   │   │
│  │  │                                                                      │   │   │
│  │  └──────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌────── Campos Específicos (dinâmicos por tipo) ────────────────────┐     │   │
│  │  │                                                                    │     │   │
│  │  │  [Campos aparecem conforme tipo selecionado]                      │     │   │
│  │  │                                                                    │     │   │
│  │  └────────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                             │   │
│  │  ┌────── Gestão ──────────────────────────────────────────────────────┐     │   │
│  │  │                                                                    │     │   │
│  │  │  Responsável (opcional)                                           │     │   │
│  │  │  [Selecione um usuário                                      ▼]    │     │   │
│  │  │                                                                    │     │   │
│  │  │  Observações                                                      │     │   │
│  │  │  [_________________________________________________________]       │     │   │
│  │  │  [_________________________________________________________]       │     │   │
│  │  │  0 / 500 caracteres                                               │     │   │
│  │  │                                                                    │     │   │
│  │  └────────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │           [Cancelar]              [Salvar Série]                           │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Campos Específicos por Tipo

#### Tipo: DISTRITO
```
┌────── Informações do Distrito ──────────────────────────────┐
│                                                              │
│  Nome do Distrito *                                         │
│  [_____________________________________________________]     │
│                                                              │
│  Data de Anexação                                           │
│  [__/__/____]                                               │
│                                                              │
│  Portaria/Decreto de Anexação                               │
│  [_____________________________________________________]     │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

#### Tipo: INCORPORADO
```
┌────── Informações do Cartório Incorporado ──────────────────┐
│                                                              │
│  Nome do Cartório de Origem *                               │
│  [_____________________________________________________]     │
│                                                              │
│  CNS do Cartório de Origem                                  │
│  [_____________________________________________________]     │
│                                                              │
│  Data de Incorporação *                                     │
│  [__/__/____]                                               │
│                                                              │
│  Motivo da Incorporação                                     │
│  [_____________________________________________________]     │
│  [_____________________________________________________]     │
│  0 / 500 caracteres                                         │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Código *                               │
│  [SEDE2]                                │
│  ✓ Código disponível                    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Código *                               │
│  [SEDE]                                 │
│  ✗ Este código já existe nesta          │
│    competência                          │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Código *                               │
│  [SEDE@123]                             │
│  ✗ Código não pode conter caracteres    │
│    especiais                            │
└─────────────────────────────────────────┘
```

### Comportamento ao Marcar como Padrão

```
┌────────────────────────────────────────────────────────┐
│  ⚠️ Alterar Série Padrão                               │
│                                                        │
│  A série "SEDE" atualmente é a padrão desta           │
│  competência. Ao marcar esta nova série como          │
│  padrão, "SEDE" deixará de ser a padrão.              │
│                                                        │
│  Deseja continuar?                                     │
│                                                        │
│          [Cancelar]          [Sim, Continuar]         │
│                                                        │
└────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Editar Série

### UC Relacionado
- **UC03:** Editar Serie
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências > NOTAS > Séries > Editar: SEDE   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Editar Série: SEDE                                               [× ]       │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ⚠️ Campos bloqueados não podem ser alterados após a criação da série      │   │
│  │                                                                             │   │
│  │  Competência: NOTAS - Registro de Notas e Protesto                         │   │
│  │                                                                             │   │
│  │  ┌────── Informações Básicas ──────────────────────────────────────────┐   │   │
│  │  │                                                                      │   │   │
│  │  │  Código (🔒 Bloqueado)                                              │   │   │
│  │  │  [SEDE                 ] (campo desabilitado/cinza)                 │   │   │
│  │  │  ℹ️ O código não pode ser alterado após a criação                  │   │   │
│  │  │                                                                      │   │   │
│  │  │  Nome *                                                             │   │   │
│  │  │  [Série Principal__________________________________________]         │   │   │
│  │  │  16 / 100 caracteres                                                │   │   │
│  │  │                                                                      │   │   │
│  │  │  Descrição                                                          │   │   │
│  │  │  [Acervo principal do cartório com todos os livros_______]          │   │   │
│  │  │  [ativos da sede.__________________________________________]         │   │   │
│  │  │  [_________________________________________________________]         │   │   │
│  │  │  87 / 500 caracteres                                                │   │   │
│  │  │                                                                      │   │   │
│  │  │  Tipo de Série (🔒 Bloqueado)                                       │   │   │
│  │  │  ◉ SEDE - Acervo principal do cartório                             │   │   │
│  │  │  ℹ️ O tipo não pode ser alterado para manter integridade           │   │   │
│  │  │                                                                      │   │   │
│  │  │  Configurações                                                      │   │   │
│  │  │  ☑ Definir como série padrão desta competência                     │   │   │
│  │  │  ⭐ Esta é a série padrão atual                                     │   │   │
│  │  │                                                                      │   │   │
│  │  │  Cor de Identificação                                               │   │   │
│  │  │  [#2196f3] [🎨]                                                     │   │   │
│  │  │                                                                      │   │   │
│  │  │  Status                                                             │   │   │
│  │  │  ◉ Ativo    ○ Inativo                                              │   │   │
│  │  │                                                                      │   │   │
│  │  └──────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌────── Gestão ──────────────────────────────────────────────────────┐     │   │
│  │  │                                                                    │     │   │
│  │  │  Responsável                                                      │     │   │
│  │  │  [João Silva - Tabelião                                     ▼]    │     │   │
│  │  │                                                                    │     │   │
│  │  │  Observações                                                      │     │   │
│  │  │  [_________________________________________________________]       │     │   │
│  │  │  [_________________________________________________________]       │     │   │
│  │  │  0 / 500 caracteres                                               │     │   │
│  │  │                                                                    │     │   │
│  │  └────────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                             │   │
│  │  ┌────── Informações de Uso ─────────────────────────────────────────┐      │   │
│  │  │                                                                    │      │   │
│  │  │  ⚠️ Esta série possui 12 livros vinculados                        │      │   │
│  │  │  Campos críticos estão bloqueados para manter integridade.        │      │   │
│  │  │                                                                    │      │   │
│  │  └────────────────────────────────────────────────────────────────────┘      │   │
│  │                                                                             │   │
│  │  ┌────── 📊 Auditoria ─────────────────────────────────────────────────┐    │   │
│  │  │                                                                      │    │   │
│  │  │  Criado em:      15/10/2024 09:30:45                               │    │   │
│  │  │  Criado por:     João Silva (joao.silva@cartorio.com.br)           │    │   │
│  │  │  Última alteração: 28/11/2025 14:22:10                             │    │   │
│  │  │  Alterado por:   Maria Santos (maria.santos@cartorio.com.br)       │    │   │
│  │  │  Livros vinculados: 12                                             │    │   │
│  │  │  Último ato registrado: 29/11/2025 16:45                           │    │   │
│  │  │                                                                      │    │   │
│  │  └──────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │           [Cancelar]              [Salvar Alterações]                      │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Alerta ao Tentar Desativar Série Padrão

```
┌────────────────────────────────────────────────────────┐
│  ⚠️ Não é Possível Desativar Série Padrão             │
│                                                        │
│  Esta série está marcada como padrão da competência.  │
│                                                        │
│  Para desativá-la:                                     │
│  1. Defina outra série como padrão                    │
│  2. Volte aqui e desative esta série                  │
│                                                        │
│                    [Entendi]                           │
│                                                        │
└────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Visualização Detalhada da Série

### UC Relacionado
- **UC01:** Listar Series (visualização de detalhes)
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências > NOTAS > Séries > SEDE           │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                           [✏️ Editar] [⚙️ Ações ▼] [🗑️ Desativar] │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ┌─────────────┐  ┌──────────────────────────────────────────────────┐     │   │
│  │  │             │  │  Série Principal                        ⭐ Padrão │     │   │
│  │  │    [Logo    │  │                                                  │     │   │
│  │  │     ou      │  │  Código: SEDE                                    │     │   │
│  │  │   Ícone]    │  │  Competência: NOTAS - Registro de Notas          │     │   │
│  │  │             │  │  Status: ● Ativo                                 │     │   │
│  │  │             │  │  Tipo: SEDE - Acervo principal do cartório       │     │   │
│  │  │             │  │                                                  │     │   │
│  │  └─────────────┘  └──────────────────────────────────────────────────┘     │   │
│  │                                                                             │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Livros] [Estatísticas] [Histórico]                      │   │   │
│  │  ├──────────────────────────────────────────────────────────────────────┤   │   │
│  │  │                                                                      │   │   │
│  │  │  Informações Gerais                                                 │   │   │
│  │  │  ───────────────────                                                │   │   │
│  │  │                                                                      │   │   │
│  │  │  Nome:            Série Principal                                   │   │   │
│  │  │  Código:          SEDE                                              │   │   │
│  │  │  Competência:     NOTAS - Registro de Notas e Protesto             │   │   │
│  │  │  Tipo:            SEDE - Acervo principal do cartório              │   │   │
│  │  │  Descrição:       Acervo principal do cartório com todos os livros │   │   │
│  │  │                   ativos da sede.                                   │   │   │
│  │  │  Status:          ● Ativo                                           │   │   │
│  │  │  Cor:             🟦 #2196f3                                        │   │   │
│  │  │  Série Padrão:    ⭐ Sim                                            │   │   │
│  │  │  Responsável:     João Silva - Tabelião                            │   │   │
│  │  │                                                                      │   │   │
│  │  │  Estatísticas de Uso                                                │   │   │
│  │  │  ────────────────                                                   │   │   │
│  │  │                                                                      │   │   │
│  │  │  Total de Livros:        12                                        │   │   │
│  │  │  Livros Abertos:         4                                         │   │   │
│  │  │  Livros Fechados:        8                                         │   │   │
│  │  │  Total de Atos:          1.847                                     │   │   │
│  │  │  Último Ato:             29/11/2025 16:45                          │   │   │
│  │  │  Atos este mês:          156                                       │   │   │
│  │  │                                                                      │   │   │
│  │  │  Auditoria                                                          │   │   │
│  │  │  ─────────                                                          │   │   │
│  │  │                                                                      │   │   │
│  │  │  Criado em:        15/10/2024 09:30:45                             │   │   │
│  │  │  Criado por:       João Silva (joao.silva@cartorio.com.br)         │   │   │
│  │  │  Última alteração: 28/11/2025 14:22:10                             │   │   │
│  │  │  Alterado por:     Maria Santos (maria.santos@cartorio.com.br)     │   │   │
│  │  │                                                                      │   │   │
│  │  └──────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Livros

```
┌──────────────────────────────────────────────────────────────────────┐
│ [Geral] [● Livros] [Estatísticas] [Histórico]                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Livros desta Série (12)                       [+ Novo Livro]       │
│  ──────────────────                                                 │
│                                                                      │
│  Filtros: [Status ▼] [Tipo ▼] [_________] [🔍]                     │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ Tipo  │ Número │ Nome             │ Folhas │ Status    │ Ações │ │
│  ├───────┼────────┼──────────────────┼────────┼───────────┼───────┤ │
│  │ NOTAS │ 001    │ Livro de Notas 1 │ 45/200 │ ● Aberto  │ [👁][✏️]│ │
│  │ NOTAS │ 002    │ Livro de Notas 2 │ 23/200 │ ● Aberto  │ [👁][✏️]│ │
│  │ NOTAS │ 003    │ Livro de Notas 3 │ 12/200 │ ● Aberto  │ [👁][✏️]│ │
│  │ PROC  │ 001    │ Procurações 1    │ 89/200 │ ● Aberto  │ [👁][✏️]│ │
│  │ NOTAS │ 999    │ Livro Encerrado  │200/200 │ ○ Fechado │ [👁]   │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
│                              [1] [2] [3]                             │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Aba: Estatísticas

```
┌──────────────────────────────────────────────────────────────────────┐
│ [Geral] [Livros] [● Estatísticas] [Histórico]                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Estatísticas da Série                                              │
│  ──────────────────────                                             │
│                                                                      │
│  Período: [Último ano ▼]  [Exportar Relatório]                      │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ 📊 Resumo Geral                                                │ │
│  │                                                                │ │
│  │  Total de Livros:           12                                │ │
│  │  Livros Abertos:            4  (33%)                          │ │
│  │  Livros Fechados:           8  (67%)                          │ │
│  │  Total de Atos:             1.847                             │ │
│  │  Média de Atos/Livro:       153,9                             │ │
│  │  Atos este ano:             423                               │ │
│  │  Atos este mês:             156                               │ │
│  │  Atos hoje:                 8                                 │ │
│  │                                                                │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ 📈 Evolução Mensal (Atos registrados)                         │ │
│  │                                                                │ │
│  │  JAN  FEB  MAR  APR  MAY  JUN  JUL  AUG  SEP  OCT  NOV  DEC   │ │
│  │   █    █    █    █    █    █    █    █    █    █    █         │ │
│  │   █    █    █    █    █    █    █    █    █    █    █         │ │
│  │   █    █    █    █    █    █    █    █    █    █    █         │ │
│  │  ─────────────────────────────────────────────────────────    │ │
│  │   35   42   38   41   45   39   43   40   37   44   156      │ │
│  │                                                                │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ 📑 Distribuição por Tipo de Livro                             │ │
│  │                                                                │ │
│  │  NOTAS:         8 livros (67%)  ████████████████░░░░░          │ │
│  │  PROCURAÇÕES:   3 livros (25%)  ██████░░░░░░░░░░░░░░           │ │
│  │  PROTESTOS:     1 livro  (8%)   ██░░░░░░░░░░░░░░░░░░           │ │
│  │                                                                │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Aba: Histórico

```
┌──────────────────────────────────────────────────────────────────────┐
│ [Geral] [Livros] [Estatísticas] [● Histórico]                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Histórico de Alterações                                            │
│  ────────────────────────                                           │
│                                                                      │
│  Filtros: [Tipo ▼] [Período ▼]                                     │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ Timeline                                                       │ │
│  │                                                                │ │
│  │  ○───────────────────────────────────────────────────────────  │ │
│  │  │ 28/11/2025 14:22:10                                        │ │
│  │  │ Alteração de configuração                                  │ │
│  │  │ Por: Maria Santos                                          │ │
│  │  │ • Nome alterado: "Série da Sede" → "Série Principal"      │ │
│  │  │ • Responsável alterado: (vazio) → "João Silva"            │ │
│  │  │                                                            │ │
│  │  ●───────────────────────────────────────────────────────────  │ │
│  │  │ 15/11/2025 10:05:33                                        │ │
│  │  │ Livro adicionado                                           │ │
│  │  │ Por: João Silva                                            │ │
│  │  │ • Novo livro: Livro de Notas 003                          │ │
│  │  │                                                            │ │
│  │  ○───────────────────────────────────────────────────────────  │ │
│  │  │ 01/11/2025 09:15:00                                        │ │
│  │  │ Transferência de livro                                     │ │
│  │  │ Por: Maria Santos                                          │ │
│  │  │ • Livro "Notas Antigas 001" transferido para ARQ          │ │
│  │  │ • Motivo: Encerramento e arquivamento                     │ │
│  │  │                                                            │ │
│  │  ○───────────────────────────────────────────────────────────  │ │
│  │  │ 15/10/2024 09:30:45                                        │ │
│  │  │ Série criada                                               │ │
│  │  │ Por: João Silva                                            │ │
│  │  │ • Série "SEDE" criada como série principal                │ │
│  │  │ • Marcada como padrão da competência                      │ │
│  │  │                                                            │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
│                           [Carregar Mais]                            │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Transferência de Livros entre Séries

### UC Relacionado
- **UC05:** Transferir Livros entre Series
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências > NOTAS > Transferir Livros       │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Transferir Livros entre Séries                                      [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Competência: NOTAS - Registro de Notas e Protesto                         │   │
│  │                                                                             │   │
│  │  ┌────── Passo 1: Selecionar Origem ──────────────────────────────────┐    │   │
│  │  │                                                                     │    │   │
│  │  │  Série de Origem *                                                 │    │   │
│  │  │  [SEDE - Série Principal                                     ▼]    │    │   │
│  │  │                                                                     │    │   │
│  │  │  ℹ️ 12 livros disponíveis nesta série                             │    │   │
│  │  │                                                                     │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  │  ┌────── Passo 2: Selecionar Livros ──────────────────────────────────┐    │   │
│  │  │                                                                     │    │   │
│  │  │  Livros para Transferir *                                          │    │   │
│  │  │                                                                     │    │   │
│  │  │  [Selecionar Todos] [Limpar Seleção]                              │    │   │
│  │  │                                                                     │    │   │
│  │  │  ┌───────────────────────────────────────────────────────────────┐ │    │   │
│  │  │  │ ☐ │ Tipo  │ Número │ Nome             │ Status    │ Atos  │ │ │    │   │
│  │  │  ├───┼───────┼────────┼──────────────────┼───────────┼───────┤ │ │    │   │
│  │  │  │ ☐ │ NOTAS │ 001    │ Livro de Notas 1 │ ● Aberto  │  234  │ │ │    │   │
│  │  │  │ ☐ │ NOTAS │ 002    │ Livro de Notas 2 │ ● Aberto  │  187  │ │ │    │   │
│  │  │  │ ☑ │ NOTAS │ 995    │ Notas Antigas 1  │ ○ Fechado │  200  │ │ │    │   │
│  │  │  │ ☑ │ NOTAS │ 996    │ Notas Antigas 2  │ ○ Fechado │  200  │ │ │    │   │
│  │  │  │ ☑ │ NOTAS │ 997    │ Notas Antigas 3  │ ○ Fechado │  200  │ │ │    │   │
│  │  │  └───────────────────────────────────────────────────────────────┘ │    │   │
│  │  │                                                                     │    │   │
│  │  │  3 livros selecionados                                             │    │   │
│  │  │                                                                     │    │   │
│  │  │  ⚠️ Apenas livros FECHADOS podem ser transferidos                 │    │   │
│  │  │                                                                     │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  │  ┌────── Passo 3: Selecionar Destino ─────────────────────────────────┐    │   │
│  │  │                                                                     │    │   │
│  │  │  Série de Destino *                                                │    │   │
│  │  │  [ARQ - Arquivo Histórico                                    ▼]    │    │   │
│  │  │                                                                     │    │   │
│  │  │  ℹ️ 48 livros atualmente nesta série                              │    │   │
│  │  │                                                                     │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  │  ┌────── Configurações da Transferência ──────────────────────────────┐    │   │
│  │  │                                                                     │    │   │
│  │  │  Tratamento de Numeração                                           │    │   │
│  │  │  ◉ Manter numeração original dos livros                           │    │   │
│  │  │  ○ Renumerar livros na série destino                              │    │   │
│  │  │  ○ Adicionar prefixo de origem (ex: SEDE-995)                     │    │   │
│  │  │                                                                     │    │   │
│  │  │  Motivo da Transferência *                                         │    │   │
│  │  │  [___________________________________________________________]      │    │   │
│  │  │  [___________________________________________________________]      │    │   │
│  │  │  [___________________________________________________________]      │    │   │
│  │  │  0 / 500 caracteres                                                │    │   │
│  │  │                                                                     │    │   │
│  │  │  Observações                                                       │    │   │
│  │  │  [___________________________________________________________]      │    │   │
│  │  │  [___________________________________________________________]      │    │   │
│  │  │  0 / 500 caracteres                                                │    │   │
│  │  │                                                                     │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  │  ┌────── ℹ️ Resumo da Transferência ──────────────────────────────────┐    │   │
│  │  │                                                                     │    │   │
│  │  │  • Origem: SEDE - Série Principal                                 │    │   │
│  │  │  • Destino: ARQ - Arquivo Histórico                               │    │   │
│  │  │  • Livros: 3 livros (995, 996, 997)                               │    │   │
│  │  │  • Total de Atos: 600 atos                                        │    │   │
│  │  │  • Numeração: Será mantida                                        │    │   │
│  │  │                                                                     │    │   │
│  │  │  ⚠️ Esta operação pode ser revertida em até 24 horas              │    │   │
│  │  │                                                                     │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │           [Cancelar]              [Revisar e Confirmar]                    │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Modal de Confirmação Final

```
┌────────────────────────────────────────────────────────────────┐
│ Confirmar Transferência                                  [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ⚠️ Atenção: Confirme os Dados da Transferência               │
│                                                                │
│  Você está prestes a transferir:                              │
│                                                                │
│  • 3 livros da série "SEDE" para "ARQ"                        │
│  • Livros: 995, 996, 997                                      │
│  • Total de atos: 600                                         │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ℹ️ Importante                                            │ │
│  │                                                          │ │
│  │ • Os livros serão movidos para a série destino          │ │
│  │ • Todos os atos e documentos serão mantidos             │ │
│  │ • A operação pode ser revertida em até 24 horas         │ │
│  │ • Um registro será criado no histórico de ambas séries  │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
│  Para confirmar, digite o código da série DESTINO:            │
│  [_________]                                                   │
│  Digite: ARQ                                                   │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│         [Cancelar]              [Sim, Transferir Livros]      │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Mensagem de Sucesso com Opção de Desfazer

```
┌────────────────────────────────────────────────────────────────┐
│ ✓ Transferência Concluída com Sucesso!                  [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  3 livros foram transferidos de "SEDE" para "ARQ":            │
│                                                                │
│  • Livro de Notas 995                                         │
│  • Livro de Notas 996                                         │
│  • Livro de Notas 997                                         │
│                                                                │
│  Total de atos transferidos: 600                              │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ⏱️ Você pode desfazer esta transferência até:           │ │
│  │ 02/12/2025 às 10:30 (23h 59min restantes)              │ │
│  │                                                          │ │
│  │ [🔄 Desfazer Transferência]                             │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                          [Fechar]                              │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Alerta - Livro Aberto Selecionado

```
┌────────────────────────────────────────────────────────────────┐
│ ⚠️ Livros Abertos Não Podem Ser Transferidos           [×]    │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Você selecionou livros que estão com status ABERTO:          │
│                                                                │
│  • Livro de Notas 001 (ABERTO - 234 atos)                     │
│  • Livro de Notas 002 (ABERTO - 187 atos)                     │
│                                                                │
│  Apenas livros FECHADOS podem ser transferidos.               │
│                                                                │
│  Para transferir estes livros:                                │
│  1. Encerre os livros primeiro                                │
│  2. Volte aqui e faça a transferência                         │
│                                                                │
│  Ou remova-os da seleção para continuar.                      │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│         [Remover da Seleção]              [Entendi]           │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Tela 06 - Seletor de Série de Trabalho

### UC Relacionado
- **UC06:** Selecionar Serie de Trabalho
- **Ator:** Usuario Autenticado

### Contexto: Usuário Criando Novo Livro

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Livros > Novo Livro                                            │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Novo Livro                                                                  │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Competência Selecionada: NOTAS - Registro de Notas e Protesto             │   │
│  │                                                                             │   │
│  │  ┌────── Selecione a Série ──────────────────────────────────────────────┐ │   │
│  │  │                                                                        │ │   │
│  │  │  Esta competência possui múltiplas séries. Selecione onde deseja      │ │   │
│  │  │  criar o novo livro:                                                  │ │   │
│  │  │                                                                        │ │   │
│  │  │  ◉ SEDE - Série Principal                                    ⭐ Padrão│ │   │
│  │  │     12 livros | Último ato: 29/11/2025                               │ │   │
│  │  │                                                                        │ │   │
│  │  │  ○ DIST01 - Distrito Vila Nova                                       │ │   │
│  │  │     5 livros | Último ato: 25/11/2025                                │ │   │
│  │  │                                                                        │ │   │
│  │  │  ○ INC2OF - Ex-2º Ofício                                             │ │   │
│  │  │     18 livros | Último ato: 30/06/2023                               │ │   │
│  │  │                                                                        │ │   │
│  │  │  ℹ️ A série padrão (⭐) já está pré-selecionada                      │ │   │
│  │  │                                                                        │ │   │
│  │  │  ☐ Lembrar minha escolha para próximas operações                     │ │   │
│  │  │                                                                        │ │   │
│  │  └────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                             │   │
│  │  [... resto do formulário de criação de livro ...]                         │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │           [Cancelar]              [Continuar]                              │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Versão Compacta - Dropdown no Formulário

```
┌─────────────────────────────────────────────────────────────────┐
│  Novo Livro - NOTAS                                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Série *                                                        │
│  [SEDE - Série Principal ⭐                              ▼]     │
│                                                                 │
│  Tipo de Livro *                                                │
│  [Selecione o tipo                                       ▼]     │
│                                                                 │
│  Número do Livro *                                              │
│  [_____________________]                                        │
│                                                                 │
│  [...]                                                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Dropdown Expandido

```
┌─────────────────────────────────────────────────────────────────┐
│  Série *                                                        │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ 🔍 Buscar...                                             │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │ ✓ SEDE - Série Principal                        ⭐ Padrão│   │
│  │   12 livros | ● Ativo                                    │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │   DIST01 - Distrito Vila Nova                            │   │
│  │   5 livros | ● Ativo                                     │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │   INC2OF - Ex-2º Ofício                                  │   │
│  │   18 livros | ● Ativo                                    │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │   ARQ - Arquivo Histórico                                │   │
│  │   48 livros | ○ Inativo (não selecionável)               │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Comportamento - Série Única

```
┌─────────────────────────────────────────────────────────────────┐
│  Novo Livro - CIVIL                                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Série: SEDE - Série Principal                        ⭐ Padrão │
│  (seleção automática - série única desta competência)          │
│                                                                 │
│  Tipo de Livro *                                                │
│  [Selecione o tipo                                       ▼]     │
│                                                                 │
│  [... formulário continua normalmente ...]                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Desativação de Série

### UC Relacionado
- **UC04:** Ativar/Desativar Serie

### Modal: Desativar Série Sem Livros Abertos

```
┌────────────────────────────────────────────────────────────────┐
│ Confirmar Desativação de Série                           [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ⚠️ Atenção!                                                   │
│                                                                │
│  Tem certeza que deseja desativar a série:                    │
│                                                                │
│  • Código: DIST01                                             │
│  • Nome: Distrito Vila Nova                                   │
│  • Tipo: DISTRITO                                             │
│  • Livros: 5                                                  │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ℹ️ Impacto da Desativação                                │ │
│  │                                                          │ │
│  │ • Não será possível criar novos livros nesta série      │ │
│  │ • Não será possível lavrar atos em livros desta série   │ │
│  │ • Consultas e relatórios continuarão funcionando        │ │
│  │ • Você pode reativar a série a qualquer momento         │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
│  Motivo da desativação (opcional):                            │
│  [_________________________________________________________]   │
│  [_________________________________________________________]   │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│         [Cancelar]              [Sim, Desativar]              │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Modal: Erro - Série com Livros Abertos

```
┌────────────────────────────────────────────────────────────────┐
│ ✗ Não é Possível Desativar                              [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ⚠️ Esta série possui livros com status ABERTO                │
│                                                                │
│  Série: SEDE - Série Principal                                │
│                                                                │
│  Livros abertos encontrados:                                  │
│  • Livro de Notas 001 (45 folhas)                             │
│  • Livro de Notas 002 (23 folhas)                             │
│  • Livro de Notas 003 (12 folhas)                             │
│  • Livro de Procurações 001 (89 folhas)                       │
│                                                                │
│  Para desativar esta série, você deve:                        │
│                                                                │
│  1️⃣ Encerrar todos os livros abertos, OU                      │
│  2️⃣ Transferir os livros para outra série                     │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ Ações Rápidas:                                           │ │
│  │                                                          │ │
│  │ [📋 Ver Livros Abertos] [🔄 Transferir Livros]          │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                          [Entendi]                             │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Modal: Erro - Última Série Ativa

```
┌────────────────────────────────────────────────────────────────┐
│ ✗ Não é Possível Desativar                              [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ⚠️ Competência deve ter ao menos uma série ativa             │
│                                                                │
│  Série: SEDE - Série Principal                                │
│                                                                │
│  Esta é a única série ativa da competência "NOTAS".           │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ℹ️ Para desativar esta série:                            │ │
│  │                                                          │ │
│  │ 1. Crie uma nova série para esta competência, OU        │ │
│  │ 2. Ative uma série existente que esteja inativa         │ │
│  │                                                          │ │
│  │ Depois volte aqui e desative esta série.                │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
│  Séries inativas disponíveis:                                 │
│  • ARQ - Arquivo Histórico (48 livros)                        │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ Ações Rápidas:                                           │ │
│  │                                                          │ │
│  │ [+ Nova Série] [⚡ Ativar Série ARQ]                     │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                          [Entendi]                             │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Modal: Ativar Série

```
┌────────────────────────────────────────────────────────────────┐
│ Ativar Série                                             [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Deseja ativar a série:                                       │
│                                                                │
│  • Código: ARQ                                                │
│  • Nome: Arquivo Histórico                                    │
│  • Tipo: ARQUIVO                                              │
│  • Livros: 48                                                 │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ℹ️ Ao ativar esta série                                  │ │
│  │                                                          │ │
│  │ • Será possível criar novos livros                      │ │
│  │ • Será possível lavrar atos nos livros                  │ │
│  │ • A série aparecerá nos seletores do sistema            │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│         [Cancelar]              [Sim, Ativar]                 │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Modal - Mensagens de Sucesso

### Série Criada

```
┌────────────────────────────────────────────────────────────────┐
│ ✓ Série Criada com Sucesso!                             [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  A série foi criada e está ativa:                             │
│                                                                │
│  • Código: DIST02                                             │
│  • Nome: Distrito Campestre                                   │
│  • Tipo: DISTRITO                                             │
│  • Status: ● Ativo                                            │
│                                                                │
│  Próximos passos:                                             │
│  • Criar livros nesta série                                   │
│  • Configurar tipos de livro permitidos                       │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│     [Criar Livro Agora]              [Fechar]                 │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Série Atualizada

```
┌────────────────────────────────────────────────────────────────┐
│ ✓ Alterações Salvas com Sucesso!                        [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  A série foi atualizada:                                      │
│                                                                │
│  • Código: SEDE                                               │
│  • Nome: Série Principal (atualizado)                         │
│                                                                │
│  Alterações realizadas:                                       │
│  • Nome alterado                                              │
│  • Responsável atualizado                                     │
│  • Descrição modificada                                       │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                          [Fechar]                              │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Série Desativada

```
┌────────────────────────────────────────────────────────────────┐
│ ✓ Série Desativada com Sucesso!                         [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Série: DIST01 - Distrito Vila Nova                          │
│  Status: ○ Inativo                                            │
│                                                                │
│  A série foi desativada e não permitirá:                      │
│  • Criação de novos livros                                    │
│  • Lavramento de novos atos                                   │
│                                                                │
│  Consultas e relatórios continuam disponíveis.                │
│                                                                │
│  Você pode reativar a qualquer momento.                       │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                          [Fechar]                              │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Modal - Mensagens de Erro

### Erro ao Criar Série

```
┌────────────────────────────────────────────────────────────────┐
│ ✗ Erro ao Criar Série                                   [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Não foi possível criar a série.                             │
│                                                                │
│  Erro: Código "SEDE" já existe nesta competência              │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ Detalhes técnicos:                                       │ │
│  │ HTTP 409 Conflict                                        │ │
│  │ duplicate_key_error: serie.codigo                        │ │
│  │ Competência: NOTAS (ID: 123)                            │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                │
│  Solução:                                                     │
│  • Escolha um código diferente para a série                  │
│  • Códigos devem ser únicos por competência                  │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  [Ver Detalhes Completos]              [Tentar Novamente]     │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### Erro de Validação

```
┌────────────────────────────────────────────────────────────────┐
│ ✗ Erro de Validação                                     [×]   │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Corrija os erros abaixo antes de continuar:                  │
│                                                                │
│  ✗ Código:                                                    │
│    • Não pode conter caracteres especiais                     │
│    • Permitido: letras, números, hífen e underscore           │
│                                                                │
│  ✗ Nome:                                                      │
│    • Campo obrigatório não preenchido                         │
│                                                                │
│  ✗ Tipo de Série:                                             │
│    • Selecione um tipo válido                                 │
│                                                                │
│  ✗ Data de Incorporação (para tipo INCORPORADO):              │
│    • Campo obrigatório quando tipo é INCORPORADO              │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│                    [Voltar e Corrigir]                         │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Série salva! │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Série salva!   │ │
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
┌─────────────────────────────────┐
│ ✓ Série criada com sucesso      │
│ [×]                             │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ✓ Alterações salvas             │
│ [×]                             │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ✓ Série desativada              │
│ [×]                             │
└─────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ ✓ Transferência concluída (3 livros)       │
│ [×]                                         │
└─────────────────────────────────────────────┘

Erro:
┌─────────────────────────────────┐
│ ✗ Erro ao salvar série          │
│ [×]                             │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ✗ Código já existe              │
│ [×]                             │
└─────────────────────────────────┘

Aviso:
┌─────────────────────────────────────────┐
│ ⚠ Série possui livros abertos           │
│ [×]                                     │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ ⚠ Esta é a última série ativa           │
│ [×]                                     │
└─────────────────────────────────────────┘

Informação:
┌─────────────────────────────────────────┐
│ ℹ️ Série padrão alterada                 │
│ [×]                                     │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ ℹ️ Validando código...                   │
│ [×]                                     │
└─────────────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Competências > NOTAS > Séries
Home > Configurações > Competências > NOTAS > Séries > Nova
Home > Configurações > Competências > NOTAS > Séries > Editar: SEDE
Home > Configurações > Competências > NOTAS > Transferir Livros
```

### Badge de Status
```
● Ativo      (verde)
○ Inativo    (cinza)
⭐ Padrão    (amarelo/dourado)
```

### Card de Série
```
┌──────────────────────────────────────────┐
│  ⭐ SEDE                                  │
│  Série Principal                         │
│                                          │
│  Tipo: SEDE                              │
│  Livros: 12 (4 abertos)                  │
│  Status: ● Ativo                         │
│  Último ato: 29/11/2025                  │
│                                          │
│  [Ver Detalhes]  [Editar]  [Ações ▼]    │
└──────────────────────────────────────────┘
```

### Indicador de Série Padrão
```
⭐ Série Padrão
⭐ Padrão
[⭐ Esta é a série padrão]
```

### Filtros de Busca
```
┌─────────────────────────────────────────────────────────────┐
│ Filtros                                                     │
│                                                             │
│ [Tipo ▼]  [Status ▼]  [____________ Buscar] [🔍]  [Limpar]│
└─────────────────────────────────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Tabela - Listagem de Séries

#### Desktop (Tabela Completa)
```
┌─────────────────────────────────────────────────────────────────┐
│ Código│ Nome       │ Tipo   │ Livros│ Último Ato│ Status│ Ações│
├───────┼────────────┼────────┼───────┼───────────┼───────┼──────┤
│ SEDE  │ Principal  │ SEDE   │  12   │ 29/11/2025│ Ativo │[✏️][👁]│
└─────────────────────────────────────────────────────────────────┘
```

#### Mobile (Cards)
```
┌─────────────────────────┐
│ ⭐ SEDE                 │
│ Série Principal         │
│                         │
│ Tipo: SEDE              │
│ Livros: 12              │
│ Status: ● Ativo         │
│ Último: 29/11/2025      │
│                         │
│ [Ver] [Editar]          │
└─────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/selects/radio buttons
Space     : Marca checkbox/radio, abre dropdown
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda destacada)
Botão com foco:  [■ Salvar Série ■] (borda destacada)
```

### Labels e Hints

```
Código *  ← asterisco indica obrigatório
[_________]
ℹ️ Máximo 20 caracteres  ← hint explicativo
✓ Código disponível  ← feedback em tempo real
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular (conforme stack do projeto)
- **UI Framework:** Fuse React Admin Template (Material Design)
- **Ícones:** Material Icons
- **Validação:** Reactive Forms do Angular
- **State Management:** NgRx ou serviços Angular

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Verde (#4caf50) para ativo/sucesso
  - Cinza (#9e9e9e) para inativo
  - Amarelo/Dourado (#ffc107) para série padrão
  - Azul (#2196f3) para links e ações primárias
  - Vermelho (#f44336) para erro/desativar
- **Tipografia:** Roboto (padrão Material Design)
- **Animações:** Transições suaves (200-300ms)

### Validações em Tempo Real
- Código único por competência (debounce de 500ms)
- Campos obrigatórios ao perder foco
- Contadores de caracteres em tempo real
- Preview de cor selecionada

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas (desativar, transferir)
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos com call-to-action
- [x] Responsividade mobile-first
- [x] Indicadores visuais de série padrão (⭐)
- [x] Bloqueio de campos imutáveis (código, tipo)
- [x] Auditoria completa (quem, quando)
- [x] Opção de desfazer transferências (24h)
- [x] Prevenção de estados inválidos (última série ativa)

### Regras de Negócio Implementadas nos Wireframes
- **RN-005.1:** Código único por competência (validação em tempo real)
- **RN-005.2:** Apenas uma série padrão por competência (desmarca anterior)
- **RN-005.3:** Pelo menos uma série ativa (bloqueio de desativação)
- **RN-005.4:** Transferências rastreáveis (histórico detalhado)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente AI | Versão inicial com todos os wireframes do RF005 |
