# Wireframes - RF024

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF024 - Mesa de Indexacao Inteligente]
**UC Relacionado:** [UC-RF024]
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
🤖 IA/Sugestão
🔴 Prioridade Urgente
🟡 Prioridade Alta
🟢 Prioridade Normal
🔵 Prioridade Baixa
🔒 Bloqueado/Travado
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Minha Fila de Indexação]
         │
         ├─→ [Seleciona Documento] ──→ [Tela 02 - Indexar Documento]
         │                                        │
         │                                        ├─→ [Salvar] ──→ [Tela 01]
         │                                        │
         │                                        └─→ [Pular] ──→ [Tela 01]
         │
         ├─→ [Configurações] ──→ [Tela 03 - Distribuição (Admin)]
         │
         ├─→ [Revisão] ──→ [Tela 04 - Revisar Indexação (Supervisor)]
         │
         └─→ [Relatórios] ──→ [Tela 05 - Dashboard Produtividade]
```

---

## Tela 01 - Minha Fila de Indexação

### UC Relacionado
- **UC01:** Acessar Mesa de Indexacao
- **Ator:** Indexador, Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                    │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Indexação > Minha Fila                                         │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Mesa de Indexação                             Usuário: Maria Santos         │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Minha Fila: 23 docs  │  Concluídos Hoje: 45  │  Meta: 50/dia  │  [⚙️]     │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                                     │   │
│  │                                                                             │   │
│  │  [Status         ▼]  [Prioridade     ▼]  [Tipo Doc      ▼]  [________🔍]  │   │
│  │  [Limpar Filtros]                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌──────────────────────────────┬──────────────────────────────────────────────┐   │
│  │ FILA (23 documentos)         │  PREVIEW + DADOS DO DOCUMENTO               │   │
│  ├──────────────────────────────┼──────────────────────────────────────────────┤   │
│  │                              │                                              │   │
│  │ ┌──────────────────────────┐ │  ┌────────────────────────────────────────┐ │   │
│  │ │ ● 🔴 #001 URGENTE        │ │  │                                        │ │   │
│  │ │   Certidão Nascimento    │ │  │                                        │ │   │
│  │ │   15min atrás            │ │  │       [PREVIEW DO DOCUMENTO]           │ │   │
│  │ │   SLA: 30min restantes   │ │  │                                        │ │   │
│  │ └──────────────────────────┘ │  │                                        │ │   │
│  │                              │  └────────────────────────────────────────┘ │   │
│  │ ┌──────────────────────────┐ │                                              │   │
│  │ │   🟡 #002 ALTA           │ │  Doc #001 - Certidão de Nascimento          │   │
│  │ │   Escritura Pública      │ │  Tipo: CIVIL - Nascimento                   │   │
│  │ │   30min atrás            │ │  Upload: 01/12/2025 09:15                   │   │
│  │ │   Páginas: 3             │ │  Prioridade: 🔴 URGENTE                     │   │
│  │ └──────────────────────────┘ │  SLA: 30 minutos restantes                  │   │
│  │                              │  Status: Aguardando Indexação               │   │
│  │ ┌──────────────────────────┐ │                                              │   │
│  │ │   🟢 #003 NORMAL         │ │  Sugestões IA (Confiança):                  │   │
│  │ │   Certidão Óbito         │ │  • Nome: João da Silva Santos 🤖 92%        │   │
│  │ │   1h atrás               │ │  • Data: 15/01/2025           🤖 95%        │   │
│  │ │   Páginas: 2             │ │  • Mãe: Maria Santos Oliveira 🤖 88%        │   │
│  │ └──────────────────────────┘ │                                              │   │
│  │                              │  ┌────────────────────────────────────────┐ │   │
│  │ ┌──────────────────────────┐ │  │ [Pular Documento]                      │ │   │
│  │ │   🟢 #004 NORMAL         │ │  │                                        │ │   │
│  │ │   Certidão Casamento     │ │  │ [Reportar Problema]                    │ │   │
│  │ │   2h atrás               │ │  │                                        │ │   │
│  │ │   Páginas: 4             │ │  │        [INICIAR INDEXAÇÃO]             │ │   │
│  │ └──────────────────────────┘ │  └────────────────────────────────────────┘ │   │
│  │                              │                                              │   │
│  │ ┌──────────────────────────┐ │                                              │   │
│  │ │   🟢 #005 NORMAL         │ │                                              │   │
│  │ │   Procuração             │ │                                              │   │
│  │ │   3h atrás               │ │                                              │   │
│  │ │   Páginas: 1             │ │                                              │   │
│  │ └──────────────────────────┘ │                                              │   │
│  │                              │                                              │   │
│  │      [↓ Carregar Mais]       │                                              │   │
│  │                              │                                              │   │
│  └──────────────────────────────┴──────────────────────────────────────────────┘   │
│                                                                                     │
│  Ordenação: [Prioridade ▼]                           « [1] [2] [3] »              │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────────┐
│ ÁREA DE CONTEÚDO              │
├───────────────────────────────┤
│                               │
│ Mesa de Indexação             │
│                               │
│ Minha Fila: 23 docs           │
│ Concluídos Hoje: 45/50        │
│                               │
│ Filtros:                      │
│ [Status         ▼]            │
│ [Prioridade     ▼]            │
│ [Tipo           ▼]            │
│                               │
│ ┌───────────────────────────┐ │
│ │ 🔴 #001 URGENTE           │ │
│ │ Certidão Nascimento       │ │
│ │ 15min atrás               │ │
│ │ SLA: 30min restantes      │ │
│ │                           │ │
│ │ [Ver e Indexar]           │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 🟡 #002 ALTA              │ │
│ │ Escritura Pública         │ │
│ │ 30min atrás               │ │
│ │ Páginas: 3                │ │
│ │                           │ │
│ │ [Ver e Indexar]           │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 🟢 #003 NORMAL            │ │
│ │ Certidão Óbito            │ │
│ │ 1h atrás                  │ │
│ │ Páginas: 2                │ │
│ │                           │ │
│ │ [Ver e Indexar]           │ │
│ └───────────────────────────┘ │
│                               │
│      [↓ Carregar Mais]        │
│                               │
│      « [1] [2] [3] »          │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│    ⏳ Carregando sua fila...    │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
│   Preparando documentos...      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Fila Zerada)
```
┌─────────────────────────────────┐
│                                 │
│          ✓                      │
│                                 │
│   Parabéns! Fila zerada!        │
│                                 │
│   Você completou todos os       │
│   documentos da sua fila.       │
│                                 │
│   [Ver Estatísticas do Dia]     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar fila       │
│                                 │
│   Não foi possível conectar     │
│   ao servidor de indexação.     │
│                                 │
│   Código: ERR_INDEX_001         │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Documento Travado
```
┌─────────────────────────────────────────┐
│  🔒 #003 - Documento em Uso             │
│                                         │
│  Este documento está sendo indexado     │
│  por: João Silva                        │
│  Desde: 09:45 (15 minutos atrás)        │
│                                         │
│  [Notificar Usuário]  [Voltar à Fila]  │
└─────────────────────────────────────────┘
```

---

## Tela 02 - Indexar Documento

### UC Relacionado
- **UC02:** Indexar Documento
- **Ator:** Indexador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Indexação > Minha Fila > Indexar #001                          │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar à Fila]        Indexando: #001 - Certidão de Nascimento          │   │
│  │                                                                             │   │
│  │ Prioridade: 🔴 URGENTE  │  SLA: 25min restantes  │  Tempo: 00:02:15 ⏱️     │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────┬───────────────────────────────────────┐   │
│  │ VISUALIZADOR DE DOCUMENTO           │ FORMULÁRIO DE INDEXAÇÃO               │   │
│  ├─────────────────────────────────────┼───────────────────────────────────────┤   │
│  │                                     │                                       │   │
│  │ ┌─────────────────────────────────┐ │ Tipo de Documento                     │   │
│  │ │                                 │ │ [Certidão Nascimento      ▼] (fixo)   │   │
│  │ │                                 │ │                                       │   │
│  │ │                                 │ │ ━━━ Dados do Nascido ━━━              │   │
│  │ │                                 │ │                                       │   │
│  │ │      [IMAGEM DO DOCUMENTO]      │ │ Nome Completo *                       │   │
│  │ │                                 │ │ [João da Silva Santos____________]    │   │
│  │ │                                 │ │ 🤖 Sugestão IA (92% confiança)        │   │
│  │ │                                 │ │ [✓ Aceitar]  [✗ Rejeitar]            │   │
│  │ │                                 │ │                                       │   │
│  │ │                                 │ │ Data de Nascimento *                  │   │
│  │ │                                 │ │ [15/01/2025__] 📅                     │   │
│  │ │                                 │ │ 🤖 Sugestão IA (95% confiança)        │   │
│  │ │                                 │ │ [✓ Aceitar]  [✗ Rejeitar]            │   │
│  │ │                                 │ │                                       │   │
│  │ │                                 │ │ Sexo *                                │   │
│  │ │                                 │ │ ◉ Masculino  ○ Feminino               │   │
│  │ └─────────────────────────────────┘ │                                       │   │
│  │                                     │ ━━━ Filiação ━━━                      │   │
│  │ [◀ Anterior] Pág 1/3 [Próximo ▶]   │                                       │   │
│  │                                     │ Nome do Pai                           │   │
│  │ ┌─────────────────────────────────┐ │ [José Santos_____________________]    │   │
│  │ │ Ferramentas:                    │ │                                       │   │
│  │ │ [Zoom +] [Zoom -]               │ │ Nome da Mãe *                         │   │
│  │ │ [Rotacionar ↻] [Ajustar]       │ │ [Maria Santos Oliveira___________]    │   │
│  │ │ [Contraste] [Brilho]            │ │ 🤖 Sugestão IA (88% confiança)        │   │
│  │ └─────────────────────────────────┘ │ [✓ Aceitar]  [✗ Rejeitar]            │   │
│  │                                     │                                       │   │
│  │                                     │ ━━━ Local do Registro ━━━             │   │
│  │                                     │                                       │   │
│  │                                     │ Cartório                              │   │
│  │                                     │ [1º Ofício - São Paulo/SP      ▼]     │   │
│  │                                     │                                       │   │
│  │                                     │ Livro                                 │   │
│  │                                     │ [Livro A - Nascimentos         ▼]     │   │
│  │                                     │                                       │   │
│  │                                     │ Folha          Termo                  │   │
│  │                                     │ [125___]       [001234_______]        │   │
│  │                                     │                                       │   │
│  │                                     │ ━━━ Observações ━━━                   │   │
│  │                                     │                                       │   │
│  │                                     │ [_____________________________]       │   │
│  │                                     │ [_____________________________]       │   │
│  │                                     │ 0 / 500 caracteres                    │   │
│  │                                     │                                       │   │
│  └─────────────────────────────────────┴───────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Atalhos: Tab (próximo campo) | Ctrl+Enter (salvar) | Ctrl+P (pular)      │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │                                                                             │   │
│  │  [Pular Documento]  [Reportar Problema]        [Salvar e Próximo] (Ctrl+↵) │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────────┐
│ ÁREA DE CONTEÚDO              │
├───────────────────────────────┤
│                               │
│ [← Voltar]  #001 Nascimento   │
│                               │
│ 🔴 URGENTE | SLA: 25min       │
│ Tempo: 00:02:15 ⏱️            │
│                               │
│ [● Documento] [Formulário]    │
│ ──────────────────────────    │
│                               │
│ ┌───────────────────────────┐ │
│ │                           │ │
│ │   [IMAGEM DOCUMENTO]      │ │
│ │                           │ │
│ └───────────────────────────┘ │
│                               │
│ [◀] Pág 1/3 [▶]               │
│ [+] [-] [↻]                   │
│                               │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━    │
│                               │
│ Tipo: Certidão Nascimento     │
│                               │
│ Nome Completo *               │
│ [João da Silva Santos__]      │
│ 🤖 92% [✓]                    │
│                               │
│ Data Nascimento *             │
│ [15/01/2025__] 📅             │
│ 🤖 95% [✓]                    │
│                               │
│ Sexo * ◉ M  ○ F               │
│                               │
│ Nome do Pai                   │
│ [José Santos___________]      │
│                               │
│ Nome da Mãe *                 │
│ [Maria Santos Oliveira_]      │
│ 🤖 88% [✓]                    │
│                               │
│ Cartório                      │
│ [1º Ofício - SP       ▼]      │
│                               │
│ Livro                         │
│ [Livro A - Nascimentos ▼]     │
│                               │
│ Folha    Termo                │
│ [125_]   [001234____]         │
│                               │
│ Observações                   │
│ [_____________________]       │
│                               │
│ [Pular]  [Problema]           │
│                               │
│    [Salvar e Próximo]         │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Salvando
```
┌─────────────────────────────────┐
│                                 │
│    ⏳ Salvando indexação...     │
│                                 │
│     [██████████] 100%           │
│                                 │
│   Validando campos...           │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Validação de Campo
```
Campo com Erro:

Nome Completo *
[J_______________________________]
✗ Nome muito curto (mínimo 3 caracteres)

─────────────────────────────────

Campo Válido:

Data de Nascimento *
[15/01/2025__] 📅
✓ Data válida

─────────────────────────────────

Campo com Sugestão IA:

Nome da Mãe *
[Maria Santos Oliveira___________]
🤖 Sugestão IA (88% confiança)
[✓ Aceitar]  [✗ Rejeitar]  [✏️ Editar]
```

---

## Tela 03 - Configuração de Distribuição (Admin/Supervisor)

### UC Relacionado
- **UC03:** Distribuir Documentos
- **Ator:** Supervisor, Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Administração > Indexação > Distribuição                       │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Configuração de Distribuição Automática                                     │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Status do Sistema                                                           │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Fila Geral: 156 docs  │  Indexadores Ativos: 3  │  Média/Indexador: 52    │   │
│  │                                                                             │   │
│  │  Distribuição: ● ATIVA  │  Última execução: há 5min  │  [Executar Agora]   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Algoritmo de Distribuição                                                   │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Selecione o Algoritmo:                                                     │   │
│  │                                                                             │   │
│  │  ○ Round-Robin (Distribuição circular igualitária)                          │   │
│  │  ◉ Carga Balanceada (Menos documentos recebe mais)                          │   │
│  │  ○ Por Especialidade (Baseado na competência do indexador)                  │   │
│  │  ○ Por Produtividade (Mais produtivo recebe mais)                           │   │
│  │                                                                             │   │
│  │  ┌─────────────────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Carga Balanceada                                                  │   │   │
│  │  │                                                                     │   │   │
│  │  │ Este algoritmo distribui documentos priorizando indexadores        │   │   │
│  │  │ com menor quantidade na fila. Ideal para manter equilíbrio.        │   │   │
│  │  └─────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Limites e Restrições                                                        │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Máximo de Documentos por Indexador:                                        │   │
│  │                                                                             │   │
│  │  Na fila individual:    [30_______] documentos                              │   │
│  │  Por hora:              [20_______] documentos                              │   │
│  │  Por dia:               [50_______] documentos                              │   │
│  │                                                                             │   │
│  │  Prioridades na Distribuição:                                               │   │
│  │                                                                             │   │
│  │  ☑ Respeitar especialidade do indexador                                     │   │
│  │  ☑ Considerar produtividade histórica                                       │   │
│  │  ☑ Balancear tipos de documento                                             │   │
│  │  ☐ Priorizar documentos mais antigos (FIFO)                                 │   │
│  │  ☑ Considerar SLA dos documentos                                            │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Indexadores e Especialidades                                                │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────┐│   │
│  │ │ Indexador   │ Status  │ Fila │ Prod/Dia │ Especialidades    │ Ações    ││   │
│  │ ├─────────────┼─────────┼──────┼──────────┼───────────────────┼──────────┤│   │
│  │ │ Maria Santos│ ● Ativo │  23  │   52     │ CIVIL, RTD        │ [✏️] [⚙️]││   │
│  │ │             │         │      │          │ Certidões         │          ││   │
│  │ ├─────────────┼─────────┼──────┼──────────┼───────────────────┼──────────┤│   │
│  │ │ João Silva  │ ● Ativo │  28  │   48     │ NOTAS             │ [✏️] [⚙️]││   │
│  │ │             │         │      │          │ Escrituras        │          ││   │
│  │ ├─────────────┼─────────┼──────┼──────────┼───────────────────┼──────────┤│   │
│  │ │ Pedro Costa │ ○ Férias│   0  │   38     │ IMÓVEIS           │ [✏️] [⚙️]││   │
│  │ │             │         │      │          │ Matrículas        │          ││   │
│  │ └─────────────────────────────────────────────────────────────────────────┘│   │
│  │                                                                             │   │
│  │  [+ Adicionar Indexador]                                                    │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Distribuição Manual                                                         │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ☐ Permitir redistribuição manual de documentos                             │   │
│  │  ☑ Notificar supervisor em caso de desequilíbrio                            │   │
│  │  ☑ Redistribuir automaticamente quando indexador ficar inativo              │   │
│  │                                                                             │   │
│  │  [Abrir Interface de Distribuição Manual]                                   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │                                                                             │   │
│  │           [Cancelar]                    [Salvar Configurações]              │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Modal - Editar Especialidades do Indexador

```
                ┌───────────────────────────────────────────────┐
                │ Editar Indexador: Maria Santos          [×]   │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  Status                                       │
                │  ◉ Ativo    ○ Inativo    ○ Férias            │
                │                                               │
                │  Competências (Especialidades)                │
                │  ☑ CIVIL (Registro Civil)                     │
                │  ☐ NOTAS (Tabelionato de Notas)               │
                │  ☑ RTD (Registro de Títulos e Documentos)     │
                │  ☐ IMÓVEIS (Registro de Imóveis)              │
                │  ☐ PROTESTO (Protesto de Títulos)             │
                │                                               │
                │  Tipos de Documento Preferenciais             │
                │  ☑ Certidões de Nascimento                    │
                │  ☑ Certidões de Casamento                     │
                │  ☑ Certidões de Óbito                         │
                │  ☐ Escrituras Públicas                        │
                │  ☐ Procurações                                │
                │  ☐ Matrículas de Imóveis                      │
                │                                               │
                │  Metas de Produtividade                       │
                │  Documentos por dia: [50______]               │
                │  Horas de trabalho:  [8_______]               │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │        [Cancelar]           [Salvar]          │
                │                                               │
                └───────────────────────────────────────────────┘
```

---

## Tela 04 - Revisão de Indexação (Supervisor)

### UC Relacionado
- **UC04:** Revisar Indexacao
- **Ator:** Supervisor, Revisor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Indexação > Revisão de Qualidade                               │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Revisão de Indexação                                                        │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Fila de Revisão: 12 docs  │  Revisados Hoje: 8  │  Taxa Aprovação: 95%   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                                     │   │
│  │                                                                             │   │
│  │  [Indexador      ▼]  [Tipo Doc       ▼]  [Data         ▼]  [_______🔍]    │   │
│  │  [Limpar Filtros]                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Documento em Revisão: #12345                                                │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Tipo: Certidão de Nascimento        Indexador: Maria Santos               │   │
│  │  Indexado em: 01/12/2025 10:30       Tempo gasto: 2min 15s                 │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌──────────────────────────────────────┬──────────────────────────────────────┐   │
│  │ DOCUMENTO ORIGINAL                   │ CAMPOS INDEXADOS                     │   │
│  ├──────────────────────────────────────┼──────────────────────────────────────┤   │
│  │                                      │                                      │   │
│  │ ┌──────────────────────────────────┐ │ ━━━ Dados Indexados ━━━              │   │
│  │ │                                  │ │                                      │   │
│  │ │                                  │ │ Nome Completo                        │   │
│  │ │                                  │ │ João da Silva Santos            [✓]  │   │
│  │ │    [IMAGEM DO DOCUMENTO]         │ │                                      │   │
│  │ │                                  │ │ Data de Nascimento                   │   │
│  │ │                                  │ │ 15/01/2025                      [✓]  │   │
│  │ │                                  │ │                                      │   │
│  │ │                                  │ │ Sexo                                 │   │
│  │ │                                  │ │ Masculino                       [✓]  │   │
│  │ │                                  │ │                                      │   │
│  │ │                                  │ │ Nome do Pai                          │   │
│  │ └──────────────────────────────────┘ │ José Santos                     [?]  │   │
│  │                                      │ ⚠️ Verificar: sobrenome incompleto?  │   │
│  │ [◀ Anterior] Pág 1/3 [Próximo ▶]    │                                      │   │
│  │                                      │ Nome da Mãe                          │   │
│  │ [Zoom +] [Zoom -] [Rotacionar ↻]    │ Maria Santos Oliveira           [✓]  │   │
│  │ [Contraste] [Brilho] [Ajustar]      │                                      │   │
│  │                                      │ Cartório                             │   │
│  │                                      │ 1º Ofício - São Paulo/SP        [✓]  │   │
│  │                                      │                                      │   │
│  │                                      │ Livro / Folha / Termo                │   │
│  │                                      │ A / 125 / 001234                [✓]  │   │
│  │                                      │                                      │   │
│  │                                      │ ━━━ Avaliação de Qualidade ━━━       │   │
│  │                                      │                                      │   │
│  │                                      │ Campos Corretos:  7/8  (87%)         │   │
│  │                                      │ Campos Suspeitos: 1/8  (13%)         │   │
│  │                                      │                                      │   │
│  │                                      │ Qualidade Geral:                     │   │
│  │                                      │ [████████░░] 80%                     │   │
│  │                                      │                                      │   │
│  └──────────────────────────────────────┴──────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Comentários e Feedback (opcional)                                           │   │
│  │                                                                             │   │
│  │ [Nome do pai parece incompleto. Verificar se existe sobrenome no doc.____] │   │
│  │ [_____________________________________________________________________]     │   │
│  │ [_____________________________________________________________________]     │   │
│  │ 67 / 500 caracteres                                                         │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │                                                                             │   │
│  │  [Reprovar e Devolver]  [Aprovar com Ressalvas]         [✓ Aprovar]        │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Modal - Reprovar Documento

```
                ┌─────────────────────────────────────────┐
                │ Reprovar Indexação                [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ⚠️ Documento será devolvido ao         │
                │     indexador para correção             │
                │                                         │
                │  Documento: #12345                      │
                │  Indexador: Maria Santos                │
                │                                         │
                │  Selecione os campos com problema:      │
                │                                         │
                │  ☐ Nome Completo                        │
                │  ☐ Data de Nascimento                   │
                │  ☑ Nome do Pai                          │
                │  ☐ Nome da Mãe                          │
                │  ☐ Cartório                             │
                │  ☐ Livro/Folha/Termo                    │
                │  ☐ Outros                               │
                │                                         │
                │  Comentário para o indexador *          │
                │  [Nome do pai incompleto._______]       │
                │  [Verificar sobrenome no doc.___]       │
                │  [_____________________________]        │
                │  67 / 500 caracteres                    │
                │                                         │
                │  Categoria do Erro:                     │
                │  ◉ Dado Incompleto                      │
                │  ○ Dado Incorreto                       │
                │  ○ Campo Faltante                       │
                │  ○ Formatação Incorreta                 │
                │  ○ Outro                                │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │    [Cancelar]    [Confirmar Reprovação] │
                │                                         │
                └─────────────────────────────────────────┘
```

### Modal - Aprovar com Ressalvas

```
                ┌─────────────────────────────────────────┐
                │ Aprovar com Ressalvas             [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ✓ Documento será aprovado, mas         │
                │    feedback será enviado ao indexador   │
                │                                         │
                │  Documento: #12345                      │
                │  Indexador: Maria Santos                │
                │                                         │
                │  Feedback construtivo:                  │
                │  [Bom trabalho! Mas atenção ao___]      │
                │  [sobrenome do pai. Sempre verifique__] │
                │  [campos de filiação com cuidado.___]   │
                │  [_____________________________]        │
                │  125 / 500 caracteres                   │
                │                                         │
                │  Pontos de Atenção:                     │
                │  ☑ Nomes de filiação                    │
                │  ☐ Datas                                │
                │  ☐ Números de registro                  │
                │  ☐ Outros                               │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │    [Cancelar]    [Aprovar com Ressalvas]│
                │                                         │
                └─────────────────────────────────────────┘
```

### Toast - Documento Aprovado

```
Sucesso:
┌─────────────────────────────────────┐
│ ✓ Documento #12345 aprovado!        │
│ Carregando próximo...               │
│ [×]                                 │
└─────────────────────────────────────┘
```

---

## Tela 05 - Dashboard de Produtividade

### UC Relacionado
- **UC05:** Medir Produtividade
- **Ator:** Supervisor, Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Relatórios > Produtividade de Indexação                        │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Produtividade - Dezembro 2025                                               │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Período: [01/12/2025] até [01/12/2025] [Aplicar]    [Exportar PDF ▼]     │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ RESUMO GERAL DO DIA                                                         │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ┌───────────────────┐  ┌───────────────────┐  ┌───────────────────────┐  │   │
│  │  │ Total Indexados   │  │ Média por         │  │ Tempo Médio           │  │   │
│  │  │                   │  │ Indexador         │  │ por Documento         │  │   │
│  │  │      1.234        │  │       45          │  │      2min 30s         │  │   │
│  │  │   documentos      │  │   docs/dia        │  │                       │  │   │
│  │  └───────────────────┘  └───────────────────┘  └───────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌───────────────────┐  ┌───────────────────┐  ┌───────────────────────┐  │   │
│  │  │ Taxa de           │  │ Documentos        │  │ Taxa de               │  │   │
│  │  │ Aprovação         │  │ em Revisão        │  │ Reprovação            │  │   │
│  │  │      95%          │  │       12          │  │      5%               │  │   │
│  │  │   (na revisão)    │  │   aguardando      │  │   (retrabalho)        │  │   │
│  │  └───────────────────┘  └───────────────────┘  └───────────────────────┘  │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ PRODUTIVIDADE POR INDEXADOR                                                 │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────┐│   │
│  │ │ Indexador     │Docs│ Média │Tempo  │ Taxa  │Eficiência│ Status │ Ações ││   │
│  │ │               │    │ /Dia  │ Médio │Aprov. │  vs Meta │        │       ││   │
│  │ ├───────────────┼────┼───────┼───────┼───────┼──────────┼────────┼───────┤│   │
│  │ │ Maria Santos  │ 520│  52   │ 2:15  │ 98%   │ 115% ▲   │ ● Ativo│[📊][✉]││   │
│  │ │               │    │       │       │       │[████████]│        │       ││   │
│  │ ├───────────────┼────┼───────┼───────┼───────┼──────────┼────────┼───────┤│   │
│  │ │ João Silva    │ 480│  48   │ 2:30  │ 95%   │ 107% ▲   │ ● Ativo│[📊][✉]││   │
│  │ │               │    │       │       │       │[███████░]│        │       ││   │
│  │ ├───────────────┼────┼───────┼───────┼───────┼──────────┼────────┼───────┤│   │
│  │ │ Pedro Costa   │ 234│  38   │ 3:00  │ 90%   │  84% ▼   │○Férias │[📊][✉]││   │
│  │ │               │    │       │       │       │[█████░░░]│        │       ││   │
│  │ └─────────────────────────────────────────────────────────────────────────┘│   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ GRÁFICO: DOCUMENTOS INDEXADOS POR DIA                                       │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  60│                *                                                       │   │
│  │    │              * *                                                       │   │
│  │  50│            *     *   *                                                 │   │
│  │    │          *         *   *                                               │   │
│  │  40│        *               * *                                             │   │
│  │    │      *                   *                                             │   │
│  │  30│    *                       *                                           │   │
│  │    │  *                           *                                         │   │
│  │  20│*                               *                                       │   │
│  │    │                                                                        │   │
│  │  10│                                                                        │   │
│  │    │                                                                        │   │
│  │   0└────────────────────────────────────────────────────────────────────   │   │
│  │     01  03  05  07  09  11  13  15  17  19  21  23  25  27  29  31        │   │
│  │                                                                             │   │
│  │     ━ Maria Santos    ━ João Silva    ━ Pedro Costa                        │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌──────────────────────────────────────┬──────────────────────────────────────┐   │
│  │ DISTRIBUIÇÃO POR TIPO DE DOCUMENTO   │ TEMPO MÉDIO POR TIPO                 │   │
│  ├──────────────────────────────────────┼──────────────────────────────────────┤   │
│  │                                      │                                      │   │
│  │  Certidão Nascimento    45% [████]   │  Nascimento:     2min 15s            │   │
│  │  Certidão Casamento     25% [██░░]   │  Casamento:      3min 45s            │   │
│  │  Certidão Óbito         15% [█░░░]   │  Óbito:          2min 00s            │   │
│  │  Escritura Pública      10% [█░░░]   │  Escritura:      5min 30s            │   │
│  │  Outros                  5% [░░░░]   │  Outros:         3min 20s            │   │
│  │                                      │                                      │   │
│  └──────────────────────────────────────┴──────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ ALERTAS E NOTIFICAÇÕES                                                      │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ✓ Todas as metas foram atingidas hoje!                                    │   │
│  │  ⚠️ Pedro Costa está em férias - Fila redistribuída                         │   │
│  │  ℹ️ Maria Santos bateu recorde pessoal: 52 docs/dia                         │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │                                                                             │   │
│  │  [Exportar Excel]  [Exportar PDF]  [Enviar Relatório por Email]            │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────────┐
│ ÁREA DE CONTEÚDO              │
├───────────────────────────────┤
│                               │
│ Produtividade - Dezembro 2025 │
│                               │
│ Período:                      │
│ [01/12] até [01/12]           │
│ [Aplicar]                     │
│                               │
│ ━━━ RESUMO GERAL ━━━          │
│                               │
│ ┌───────────────────────────┐ │
│ │ Total Indexados           │ │
│ │       1.234               │ │
│ │   documentos              │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ Média por Indexador       │ │
│ │        45                 │ │
│ │    docs/dia               │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ Tempo Médio               │ │
│ │     2min 30s              │ │
│ │   por documento           │ │
│ └───────────────────────────┘ │
│                               │
│ ━━━ POR INDEXADOR ━━━         │
│                               │
│ ┌───────────────────────────┐ │
│ │ Maria Santos              │ │
│ │ Docs: 520  | Média: 52    │ │
│ │ Tempo: 2:15 | Aprov: 98%  │ │
│ │ Eficiência: 115% ▲        │ │
│ │ [████████] Meta: 50       │ │
│ │ [Ver Detalhes]            │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ João Silva                │ │
│ │ Docs: 480  | Média: 48    │ │
│ │ Tempo: 2:30 | Aprov: 95%  │ │
│ │ Eficiência: 107% ▲        │ │
│ │ [███████░] Meta: 50       │ │
│ │ [Ver Detalhes]            │ │
│ └───────────────────────────┘ │
│                               │
│ ━━━ ALERTAS ━━━               │
│                               │
│ ✓ Metas atingidas!            │
│ ⚠️ Pedro Costa em férias       │
│ ℹ️ Maria bateu recorde!        │
│                               │
│ [Exportar ▼]                  │
│                               │
└───────────────────────────────┘
```

---

## Modal - Confirmação de Pular Documento

```
                ┌─────────────────────────────────────┐
                │ Pular Documento                [×]  │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Este documento será devolvido   │
                │     para a fila geral               │
                │                                     │
                │  Documento: #001                    │
                │  Tipo: Certidão de Nascimento       │
                │                                     │
                │  Motivo (opcional):                 │
                │  [Documento ilegível________]       │
                │  [_____________________________]    │
                │  [_____________________________]    │
                │  25 / 200 caracteres                │
                │                                     │
                │  ☑ Marcar para revisão técnica      │
                │  ☐ Notificar supervisor             │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │      [Cancelar]    [Confirmar Pulo] │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Reportar Problema

```
                ┌─────────────────────────────────────┐
                │ Reportar Problema             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Documento: #001                    │
                │  Tipo: Certidão de Nascimento       │
                │                                     │
                │  Tipo de Problema *                 │
                │  ◉ Documento Ilegível               │
                │  ○ Páginas Faltando                 │
                │  ○ Qualidade da Imagem Ruim         │
                │  ○ Documento Danificado             │
                │  ○ Tipo de Documento Incorreto      │
                │  ○ Outro                            │
                │                                     │
                │  Descrição do Problema *            │
                │  [Documento muito escuro e___]      │
                │  [borrado. Impossível ler____]      │
                │  [nomes e datas. Necessita___]      │
                │  [nova digitalização._______]       │
                │  125 / 500 caracteres               │
                │                                     │
                │  Prioridade                         │
                │  ◉ Alta (Bloqueia indexação)        │
                │  ○ Média (Pode ser indexado)        │
                │  ○ Baixa (Observação apenas)        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │    [Cancelar]    [Enviar Problema]  │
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
│ │ ✓ Indexado!       │ │
│ │    [×]            │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Documento Indexado:
┌─────────────────────────────────────┐
│ ✓ Documento #001 indexado!          │
│ Carregando próximo documento...     │
│ [×]                                 │
└─────────────────────────────────────┘

Aviso - SLA Próximo:
┌─────────────────────────────────────┐
│ ⚠ Doc #002: 10min para vencer SLA   │
│ Prioridade URGENTE                  │
│ [×]                                 │
└─────────────────────────────────────┘

Erro - Falha ao Salvar:
┌─────────────────────────────────────┐
│ ✗ Erro ao salvar indexação          │
│ Campos obrigatórios faltando        │
│ [×]                                 │
└─────────────────────────────────────┘

Informação - Fila Atualizada:
┌─────────────────────────────────────┐
│ ℹ️ 5 novos documentos na sua fila    │
│ [Ver Fila]                          │
│ [×]                                 │
└─────────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Indexação > Minha Fila > Indexar #001
```

### Card de Documento na Fila
```
┌──────────────────────────────┐
│ ● 🔴 #001 URGENTE            │
│   Certidão Nascimento        │
│   15min atrás                │
│   SLA: 30min restantes       │
│   [Ver e Indexar]            │
└──────────────────────────────┘
```

### Indicador de Confiança IA
```
Nome: [João da Silva Santos____________]
🤖 Sugestão IA (92% confiança)
[✓ Aceitar]  [✗ Rejeitar]  [✏️ Editar]
```

### Badge de Prioridade
```
🔴 URGENTE   🟡 ALTA   🟢 NORMAL   🔵 BAIXA
```

### Indicador de Progresso
```
Eficiência vs Meta:
Maria Santos: 115% [████████░░]
João Silva:   107% [███████░░░]
Pedro Costa:   84% [█████░░░░░]
```

### Timeline de Atividades
```
  ○───────────────────────────────────────
  │ 10:30 - Documento #001 indexado
  │ Por: Maria Santos
  │ Tempo: 2min 15s
  │
  ●───────────────────────────────────────
  │ 10:35 - Documento #002 indexado
  │ Por: Maria Santos
  │ Tempo: 2min 45s
  │
  ○───────────────────────────────────────
  │ 10:40 - Documento #003 em revisão
  │ Revisor: Supervisor João
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Layout - Mesa de Indexação

#### Desktop (2 colunas: Fila + Preview/Form)
```
┌──────────────┬────────────────────┐
│ FILA         │ PREVIEW + FORM     │
│              │                    │
│ Doc 1        │ [Imagem]           │
│ Doc 2        │                    │
│ Doc 3        │ [Formulário]       │
└──────────────┴────────────────────┘
```

#### Tablet (2 colunas compactas)
```
┌─────────┬───────────────┐
│ FILA    │ PREVIEW/FORM  │
│         │               │
│ Doc 1   │ [Img]         │
│ Doc 2   │ [Form]        │
└─────────┴───────────────┘
```

#### Mobile (1 coluna com abas)
```
┌─────────────────────┐
│ [● Fila] [Preview]  │
│ [Form]              │
├─────────────────────┤
│ Doc 1               │
│ Doc 2               │
│ Doc 3               │
│                     │
│ [Ver Selecionado]   │
└─────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab         : Navega entre campos do formulário
Shift+Tab   : Volta campo anterior
Enter       : Confirma ação/seleciona documento
Esc         : Fecha modal/cancela ação
Ctrl+Enter  : Salvar e próximo documento
Ctrl+S      : Salvar
Ctrl+P      : Pular documento
Ctrl+Shift+R: Reportar problema
F1          : Ajuda contextual
+/-         : Zoom in/out no visualizador
R           : Rotacionar documento 90°
Setas       : Navegar entre páginas do documento
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque azul)
Botão com foco:  [█ SALVAR █] (borda destacada)
```

### Feedback de Validação

```
Campo Válido:
Nome Completo *
[João da Silva Santos____________]
✓ Campo válido

Campo Inválido:
Data de Nascimento *
[32/13/2025__] 📅
✗ Data inválida

Campo Obrigatório Vazio:
Nome da Mãe *
[_____________________________]
⚠️ Campo obrigatório
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com Fuse Admin Template
- **UI Library:** Material-UI (já incluído no Fuse)
- **Ícones:** Material Icons
- **Visualizador de Documentos:** PDF.js ou react-pdf
- **Gráficos:** Chart.js ou Recharts
- **Validação:** Formik + Yup

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Urgente: #F44336 (vermelho)
  - Alta: #FF9800 (laranja)
  - Normal: #4CAF50 (verde)
  - Baixa: #2196F3 (azul)
- **Tipografia:** Roboto (padrão Fuse)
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
- [x] Atalhos de teclado para produtividade
- [x] Indicadores de confiança IA
- [x] Alertas de SLA
- [x] Métricas em tempo real

### Integrações Necessárias
- **Backend de IA:** Para sugestões de campos
- **OCR Service:** Para extração de texto
- **Sistema de Notificações:** Para alertas de SLA
- **Sistema de Auditoria:** Para logs de indexação
- **Sistema de Métricas:** Para dashboard de produtividade

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial com todas as telas dos UCs |
