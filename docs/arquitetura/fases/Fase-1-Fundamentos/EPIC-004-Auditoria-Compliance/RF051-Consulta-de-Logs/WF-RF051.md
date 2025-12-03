# Wireframes - RF051

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF051 - Consulta de Logs]
**UC Relacionado:** [UC-RF051]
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
[Tela 01 - Listagem de Logs]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 02 - Detalhe do Log]
         │                              │
         │                              ├─→ [Ver Histórico] ──→ [Tela 04 - Histórico de Entidade]
         │                              │
         │                              └─→ [← Voltar] ──→ [Tela 01]
         │
         ├─→ [Exportar] ──→ [Tela 03 - Exportação]
         │                        │
         │                        └─→ [Fechar] ──→ [Tela 01]
         │
         └─→ [Salvar Filtro] ──→ [Tela 05 - Gerenciar Filtros]
                                      │
                                      └─→ [Fechar] ──→ [Tela 01]
```

---

## Tela 01 - Consulta de Logs de Auditoria (Listagem)

### UC Relacionado
- **UC01:** Consultar Logs de Auditoria
- **Ator:** Administrador do Cartório, Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Auditoria > Logs                                               │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 📊 Logs de Auditoria                                                        │   │
│  │                                                                             │   │
│  │  ┌─ Filtros Salvos ────────────────────────────────────────────────────┐   │   │
│  │  │  [Meus Filtros ▼]  [⭐ Erros Hoje] [⭐ Acessos Negados]            │   │   │
│  │  │  [💾 Salvar Filtro Atual]                                          │   │   │
│  │  └─────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌─ Filtros de Pesquisa ──────────────────────────────────────────────┐   │   │
│  │  │                                                                     │   │   │
│  │  │  Período *                                                         │   │   │
│  │  │  [30/11/2025 00:00] até [01/12/2025 23:59]  [Últimas 24h ▼]      │   │   │
│  │  │                                                                     │   │   │
│  │  │  Usuário                    Ação                                   │   │   │
│  │  │  [Selecione...      ▼]      [Todas           ▼]                   │   │   │
│  │  │                             ☐ CREATE  ☐ READ  ☐ UPDATE  ☐ DELETE │   │   │
│  │  │                             ☐ LOGIN   ☐ LOGOUT ☐ ACCESS_DENIED    │   │   │
│  │  │                                                                     │   │   │
│  │  │  Recurso                    ID do Recurso                          │   │   │
│  │  │  [Todos            ▼]       [_____________________]                │   │   │
│  │  │  ☐ Livro    ☐ Ato                                                 │   │   │
│  │  │  ☐ Usuário  ☐ Sistema                                             │   │   │
│  │  │                                                                     │   │   │
│  │  │  Status                     Severidade                             │   │   │
│  │  │  [Todos     ▼]              [Todas     ▼]                         │   │   │
│  │  │  ☐ SUCCESS  ☐ ERROR         ☐ INFO     ☐ WARNING                 │   │   │
│  │  │  ☐ DENIED                   ☐ ERROR    ☐ CRITICAL                │   │   │
│  │  │                                                                     │   │   │
│  │  │  IP de Origem               Sessão                                 │   │   │
│  │  │  [_____________________]    [_____________________]                │   │   │
│  │  │                                                                     │   │   │
│  │  │  Busca Rápida (todos os campos)                                   │   │   │
│  │  │  [_________________________________________________] [🔍 Buscar]   │   │   │
│  │  │                                                                     │   │   │
│  │  │                    [Limpar Filtros]  [Pesquisar]                  │   │   │
│  │  └─────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ⚠️ Período muito amplo pode afetar performance (>90 dias)                 │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  Resultados: 1.247 registros encontrados          [Exportar ▼]  [Atualizar 🔄]    │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Data/Hora          │ Usuário        │ Ação    │ Recurso      │ Status │ IP  │   │
│  ├────────────────────┼────────────────┼─────────┼──────────────┼────────┼─────┤   │
│  │ 01/12 10:45:23    │ joao@email.com │ UPDATE  │ Livro #001   │ ✓ OK   │ 192.│   │
│  │                    │ João Silva     │         │              │        │ 168 │   │
│  │                    │                │         │              │  [Ver Detalhes]│   │
│  ├────────────────────┼────────────────┼─────────┼──────────────┼────────┼─────┤   │
│  │ 01/12 10:30:15    │ maria@email.com│ CREATE  │ Ato #5432    │ ✓ OK   │ 192.│   │
│  │                    │ Maria Santos   │         │              │        │ 168 │   │
│  │                    │                │         │              │  [Ver Detalhes]│   │
│  ├────────────────────┼────────────────┼─────────┼──────────────┼────────┼─────┤   │
│  │ 01/12 10:15:08    │ pedro@email.com│ DELETE  │ Usuário #23  │ ✗ ERR  │ 10. │   │
│  │ ⚠️ CRITICAL        │ Pedro Costa    │         │              │        │ 0.1 │   │
│  │                    │                │         │              │  [Ver Detalhes]│   │
│  ├────────────────────┼────────────────┼─────────┼──────────────┼────────┼─────┤   │
│  │ 01/12 09:50:42    │ ana@email.com  │ LOGIN   │ Sistema      │ 🚫 DEN │ 203.│   │
│  │ ⚠️ WARNING         │ Ana Oliveira   │         │              │        │ 45. │   │
│  │                    │                │         │              │  [Ver Detalhes]│   │
│  ├────────────────────┼────────────────┼─────────┼──────────────┼────────┼─────┤   │
│  │ 01/12 09:30:17    │ carlos@email.  │ READ    │ Livro #002   │ ✓ OK   │ 192.│   │
│  │                    │ Carlos Mendes  │         │              │        │ 168 │   │
│  │                    │                │         │              │  [Ver Detalhes]│   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  Ordenação: [Data/Hora ▼ Decrescente]                                             │
│                                                                                     │
│  Exibindo 1-50 de 1.247        « [1] [2] [3] ... [25] »      [100 por página ▼]   │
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
│ 📊 Logs de Auditoria          │
│                               │
│ Filtros:                      │
│ [Período          ▼]          │
│ [30/11 - 01/12]               │
│                               │
│ [Usuário          ▼]          │
│ [Todos]                       │
│                               │
│ [Ação             ▼]          │
│ [Todas]                       │
│                               │
│ [Status           ▼]          │
│ [Todos]                       │
│                               │
│ [___________] [🔍]            │
│                               │
│ [Pesquisar]                   │
│                               │
│ 1.247 resultados              │
│                               │
│ ┌───────────────────────────┐ │
│ │ 01/12 10:45               │ │
│ │ João Silva                │ │
│ │ UPDATE - Livro #001       │ │
│ │ ✓ SUCCESS                 │ │
│ │ [Ver Detalhes]            │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 01/12 10:30               │ │
│ │ Maria Santos              │ │
│ │ CREATE - Ato #5432        │ │
│ │ ✓ SUCCESS                 │ │
│ │ [Ver Detalhes]            │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 01/12 10:15               │ │
│ │ Pedro Costa               │ │
│ │ DELETE - Usuário #23      │ │
│ │ ✗ ERROR - ⚠️ CRITICAL     │ │
│ │ [Ver Detalhes]            │ │
│ └───────────────────────────┘ │
│                               │
│      [←] [1] [2] [→]          │
│                               │
│      [Exportar]               │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando logs...   │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
│  Processando 1.247 registros... │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum log encontrado         │
│                                 │
│   Sugestões:                    │
│   • Amplie o período            │
│   • Remova alguns filtros       │
│   • Tente a busca rápida        │
│                                 │
│   [Limpar Todos os Filtros]     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar logs       │
│                                 │
│   Mensagem: Timeout na          │
│   consulta ao banco de dados    │
│                                 │
│   Sugestões:                    │
│   • Reduza o período            │
│   • Adicione mais filtros       │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Alerta - Muitos Resultados
```
┌─────────────────────────────────────────────────┐
│  ⚠️ Atenção: Muitos resultados                  │
│                                                 │
│  Sua consulta retornou 45.782 registros.        │
│  Exibindo apenas os primeiros 10.000.           │
│                                                 │
│  Sugestões:                                     │
│  • Refine os filtros para resultados precisos  │
│  • Use a exportação para análise completa      │
│                                                 │
│  [Refinar Filtros]  [Exportar Tudo]            │
└─────────────────────────────────────────────────┘
```

#### Estado: Alerta - Logs Arquivados
```
┌─────────────────────────────────────────────────┐
│  ℹ️ Informação: Consultando logs arquivados     │
│                                                 │
│  Parte dos logs solicitados está em            │
│  armazenamento de longo prazo (cold storage).  │
│                                                 │
│  Esta consulta pode demorar alguns minutos.     │
│                                                 │
│  [████░░░░] Restaurando dados... 40%            │
│                                                 │
│  [Cancelar Consulta]                            │
└─────────────────────────────────────────────────┘
```

---

## Tela 02 - Detalhe do Log

### UC Relacionado
- **UC02:** Visualizar Detalhe do Log
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Auditoria > Logs > Detalhe                                     │
│  [← Voltar para Lista]                                                             │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 📄 Detalhe do Log                                       [📋 Copiar JSON]    │   │
│  │                                                         [← Anterior] [Próximo →]│   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ┌─ Cabeçalho ──────────────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  ID: a1b2c3d4-e5f6-7890-abcd-ef1234567890                            │  │   │
│  │  │                                                                       │  │   │
│  │  │  🕐 Timestamp: 01/12/2025 10:45:23.456 BRT                           │  │   │
│  │  │                (2025-12-01T13:45:23.456Z UTC)                        │  │   │
│  │  │                                                                       │  │   │
│  │  │  Severidade: [⚠️ WARNING]     Status: [✓ SUCCESS]                    │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Usuário e Sessão ───────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  👤 Usuário:      João Silva                                         │  │   │
│  │  │     Email:        joao@email.com                                     │  │   │
│  │  │     Perfil:       Administrador                                      │  │   │
│  │  │                                                                       │  │   │
│  │  │  🔐 Sessão:       sess_9876543210abcdef                              │  │   │
│  │  │     Duração:      2h 15min (ativa)                                   │  │   │
│  │  │                                                                       │  │   │
│  │  │  🌍 IP:           192.168.1.100                                      │  │   │
│  │  │     Localização:  São Paulo, SP - Brasil                             │  │   │
│  │  │     ISP:          Telecom Brasil                                     │  │   │
│  │  │                                                                       │  │   │
│  │  │  💻 Dispositivo:  Chrome 120.0 / Windows 10                          │  │   │
│  │  │     User-Agent:   Mozilla/5.0 (Windows NT 10.0; Win64...)           │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Ação e Recurso ─────────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  🔧 Ação:         UPDATE                                             │  │   │
│  │  │     Descrição:    Atualização de registro de livro                   │  │   │
│  │  │                                                                       │  │   │
│  │  │  📚 Recurso:      Livro                                              │  │   │
│  │  │     ID:           001                                                │  │   │
│  │  │     Nome:         Livro de Notas 001                                 │  │   │
│  │  │     Link:         [Ver Livro →]                                      │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Dados Alterados (Diff) ─────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  Campos modificados: 3                                               │  │   │
│  │  │                                                                       │  │   │
│  │  │  ┌─ Antes ──────────────┐  ┌─ Depois ─────────────┐                │  │   │
│  │  │  │ {                    │  │ {                    │                │  │   │
│  │  │  │   "nome":            │  │   "nome":            │                │  │   │
│  │  │  │   "Livro de Notas 1",│  │   "Livro de Notas    │                │  │   │
│  │  │  │                      │  │    001",             │                │  │   │
│  │  │  │   "status":          │  │   "status":          │                │  │   │
│  │  │  │   "ABERTO",          │  │   "ENCERRADO",       │                │  │   │
│  │  │  │                      │  │                      │                │  │   │
│  │  │  │   "folhas_usadas":   │  │   "folhas_usadas":   │                │  │   │
│  │  │  │   150,               │  │   200,               │                │  │   │
│  │  │  │                      │  │                      │                │  │   │
│  │  │  │   "data_edicao":     │  │   "data_edicao":     │                │  │   │
│  │  │  │   "2025-11-30"       │  │   "2025-12-01"       │                │  │   │
│  │  │  │ }                    │  │ }                    │                │  │   │
│  │  │  └──────────────────────┘  └──────────────────────┘                │  │   │
│  │  │                                                                       │  │   │
│  │  │  Resumo das Alterações:                                              │  │   │
│  │  │  • nome: "Livro de Notas 1" → "Livro de Notas 001"                  │  │   │
│  │  │  • status: "ABERTO" → "ENCERRADO"                                   │  │   │
│  │  │  • folhas_usadas: 150 → 200                                         │  │   │
│  │  │  • data_edicao: "2025-11-30" → "2025-12-01"                         │  │   │
│  │  │                                                                       │  │   │
│  │  │  [Ver JSON Completo ▼]                                               │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Metadados Técnicos ─────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  🔗 Request ID:      req_abc123def456                                │  │   │
│  │  │  ⏱️  Duração:         127ms                                           │  │   │
│  │  │  #️⃣  Hash SHA-256:    a1b2c3d4e5f6...                                │  │   │
│  │  │  ✍️  Assinatura:      [✓ Válida]                                     │  │   │
│  │  │                                                                       │  │   │
│  │  │  📡 Endpoint:        PUT /api/v1/livros/001                          │  │   │
│  │  │  📊 Status HTTP:     200 OK                                          │  │   │
│  │  │  💾 Tamanho:         2.4 KB                                          │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Contexto Adicional ─────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  📝 Motivo:          Encerramento de livro completo                  │  │   │
│  │  │  🏢 Tenant:          Cartório 1º Ofício - São Paulo                  │  │   │
│  │  │  🎯 Competência:     NOTAS                                           │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                             │   │
│  │  ┌─ Ações Relacionadas ─────────────────────────────────────────────────┐  │   │
│  │  │                                                                       │  │   │
│  │  │  [Ver Histórico Completo do Recurso]                                 │  │   │
│  │  │  [Ver Outros Logs desta Sessão]                                      │  │   │
│  │  │  [Ver Logs do Mesmo Usuário]                                         │  │   │
│  │  │  [Exportar Este Log]                                                 │  │   │
│  │  │                                                                       │  │   │
│  │  └───────────────────────────────────────────────────────────────────────┘  │   │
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
│ [← Voltar]                    │
│                               │
│ 📄 Detalhe do Log             │
│                               │
│ ┌───────────────────────────┐ │
│ │ Cabeçalho                 │ │
│ │                           │ │
│ │ 01/12/2025 10:45          │ │
│ │ [⚠️ WARNING] [✓ SUCCESS]  │ │
│ │                           │ │
│ │ ID: a1b2c3d4...           │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 👤 Usuário                │ │
│ │                           │ │
│ │ João Silva                │ │
│ │ joao@email.com            │ │
│ │ Administrador             │ │
│ │                           │ │
│ │ 🌍 IP: 192.168.1.100      │ │
│ │ São Paulo, SP             │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 🔧 Ação                   │ │
│ │                           │ │
│ │ UPDATE                    │ │
│ │ Livro #001                │ │
│ │ [Ver Recurso →]           │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ Dados Alterados           │ │
│ │                           │ │
│ │ nome:                     │ │
│ │ - Livro de Notas 1        │ │
│ │ + Livro de Notas 001      │ │
│ │                           │ │
│ │ status:                   │ │
│ │ - ABERTO                  │ │
│ │ + ENCERRADO               │ │
│ │                           │ │
│ │ [Ver JSON Completo ▼]     │ │
│ └───────────────────────────┘ │
│                               │
│ [Ver Histórico Completo]      │
│ [📋 Copiar JSON]              │
│                               │
│ [← Anterior] [Próximo →]      │
│                               │
└───────────────────────────────┘
```

### Estados Especiais

#### Estado: Hash Inválido (Possível Adulteração)
```
┌─────────────────────────────────────────────────┐
│  ⚠️ ALERTA DE SEGURANÇA                         │
│                                                 │
│  A verificação de integridade deste log falhou. │
│                                                 │
│  Hash esperado:   a1b2c3d4e5f6...               │
│  Hash calculado:  x9y8z7w6v5u4...               │
│                                                 │
│  Possíveis causas:                              │
│  • Adulteração do registro                      │
│  • Corrupção de dados                           │
│  • Erro no sistema de auditoria                 │
│                                                 │
│  Ações recomendadas:                            │
│  • Notificar equipe de segurança                │
│  • Investigar logs relacionados                 │
│  • Verificar backups                            │
│                                                 │
│  [🚨 Reportar Incidente]  [Ver Backups]         │
└─────────────────────────────────────────────────┘
```

#### Estado: Log Arquivado (Cold Storage)
```
┌─────────────────────────────────────────────────┐
│  ℹ️ Log em Armazenamento de Longo Prazo         │
│                                                 │
│  Este log foi arquivado em cold storage.        │
│                                                 │
│  Data de arquivamento: 15/10/2025               │
│  Política de retenção: 7 anos                   │
│                                                 │
│  [████████░░] Restaurando dados... 80%          │
│                                                 │
│  Tempo estimado: 2 minutos                      │
│                                                 │
│  [Cancelar]                                     │
└─────────────────────────────────────────────────┘
```

---

## Tela 03 - Exportar Logs

### UC Relacionado
- **UC03:** Exportar Logs
- **Ator:** Administrador do Cartório

### Modal de Exportação

```
                ┌───────────────────────────────────────────────────┐
                │ 📥 Exportar Logs de Auditoria             [×]     │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Você está prestes a exportar 1.247 registros    │
                │  com os filtros aplicados.                        │
                │                                                   │
                │  ┌─ Configurações de Exportação ──────────────┐  │
                │  │                                             │  │
                │  │  Formato *                                  │  │
                │  │  ◉ CSV (Comma-Separated Values)            │  │
                │  │  ○ JSON (JavaScript Object Notation)       │  │
                │  │  ○ JSON Lines (um objeto por linha)        │  │
                │  │                                             │  │
                │  │  Campos a Incluir *                         │  │
                │  │  ☑ Data/Hora                                │  │
                │  │  ☑ Usuário (nome e email)                   │  │
                │  │  ☑ Ação                                     │  │
                │  │  ☑ Recurso (tipo e ID)                      │  │
                │  │  ☑ Status                                   │  │
                │  │  ☑ IP de Origem                             │  │
                │  │  ☑ Sessão                                   │  │
                │  │  ☐ User-Agent                               │  │
                │  │  ☐ Request ID                               │  │
                │  │  ☐ Duração da Operação                      │  │
                │  │                                             │  │
                │  │  [☑ Selecionar Todos]                       │  │
                │  │                                             │  │
                │  │  Dados Detalhados                           │  │
                │  │  ☑ Incluir valores anteriores (old_values)  │  │
                │  │  ☑ Incluir valores novos (new_values)       │  │
                │  │  ☐ Incluir metadados técnicos               │  │
                │  │  ☐ Incluir hash de integridade              │  │
                │  │                                             │  │
                │  │  Compactação                                │  │
                │  │  ☑ Gerar arquivo ZIP                        │  │
                │  │                                             │  │
                │  │  Nome do Arquivo                            │  │
                │  │  [logs_auditoria_20251201_104523___]        │  │
                │  │                                             │  │
                │  └─────────────────────────────────────────────┘  │
                │                                                   │
                │  ℹ️ Informações                                   │
                │  • Tamanho estimado: ~2.5 MB                     │
                │  • Tempo estimado: ~15 segundos                  │
                │  • O arquivo será gerado em segundo plano        │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │            [Cancelar]        [Exportar]           │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Preview do CSV

```
                ┌───────────────────────────────────────────────────┐
                │ 👁️ Preview da Exportação (primeiras 5 linhas)    │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  id,timestamp,usuario,acao,recurso,status        │
                │  a1b2...,2025-12-01T10:45:23Z,joao@...,UPDATE... │
                │  c3d4...,2025-12-01T10:30:15Z,maria@...,CREATE..│
                │  e5f6...,2025-12-01T10:15:08Z,pedro@...,DELETE..│
                │  g7h8...,2025-12-01T09:50:42Z,ana@...,LOGIN...   │
                │  i9j0...,2025-12-01T09:30:17Z,carlos@...,READ... │
                │                                                   │
                │  [Ver Mais ▼]                                     │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Estado: Exportação em Andamento

```
                ┌───────────────────────────────────────────────────┐
                │ ⏳ Gerando Exportação...                          │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Processando 1.247 registros                      │
                │                                                   │
                │  [████████████████░░] 85%                         │
                │                                                   │
                │  Etapa atual: Compactando arquivo...              │
                │  Tempo decorrido: 12s                             │
                │  Tempo restante: ~3s                              │
                │                                                   │
                │  [Cancelar Exportação]                            │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Estado: Exportação Grande (Background)

```
                ┌───────────────────────────────────────────────────┐
                │ 📧 Exportação Agendada                     [×]    │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  ℹ️ Devido ao volume de dados, sua exportação     │
                │     será processada em segundo plano.             │
                │                                                   │
                │  Registros a exportar: 45.782                     │
                │  Tamanho estimado: ~85 MB                         │
                │  Tempo estimado: 10-15 minutos                    │
                │                                                   │
                │  Você receberá uma notificação quando o arquivo   │
                │  estiver pronto para download.                    │
                │                                                   │
                │  Email de notificação:                            │
                │  [joao@email.com___________________________]       │
                │                                                   │
                │  ☑ Enviar email quando concluir                   │
                │  ☑ Notificar no sistema                           │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │            [Cancelar]        [Iniciar]            │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Toast: Exportação Concluída

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Pronto!      │ │
│                                  │ Download inicia│ │
│                                  │ em 3s... [×]   │ │
│                                  │ [Baixar Agora] │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Estado: Erro - Limite Excedido

```
                ┌───────────────────────────────────────────────────┐
                │ ⚠️ Limite de Exportação Excedido           [×]    │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Sua consulta retorna 125.430 registros.          │
                │                                                   │
                │  O limite máximo de exportação é 100.000          │
                │  registros por arquivo.                           │
                │                                                   │
                │  Sugestões:                                       │
                │  • Refine os filtros para reduzir resultados     │
                │  • Divida a exportação em períodos menores       │
                │  • Entre em contato com suporte para exports     │
                │    customizados                                   │
                │                                                   │
                │  Filtros atuais:                                  │
                │  • Período: 01/01/2025 - 01/12/2025 (11 meses)  │
                │  • Usuário: Todos                                 │
                │  • Ação: Todas                                    │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │        [Voltar]        [Refinar Filtros]          │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

---

## Tela 04 - Histórico de Entidade (Timeline)

### UC Relacionado
- **UC04:** Consultar Histórico de Entidade
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Auditoria > Histórico de Entidade                              │
│  [← Voltar]                                                                         │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 📚 Histórico: Livro de Notas 001                                            │   │
│  │                                                                             │   │
│  │  Tipo: Livro    ID: 001    Status Atual: [ENCERRADO]                       │   │
│  │                                                                             │   │
│  │  [Exportar Histórico PDF]  [Comparar Versões]  [Filtrar ▼]                │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  Exibindo 12 eventos no histórico                                          │   │
│  │                                                                             │   │
│  │  ┌─ Timeline ──────────────────────────────────────────────────────────┐   │   │
│  │  │                                                                     │   │   │
│  │  │  ●───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 HOJE - 01/12/2025 10:45:23                                   │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ 🔧 UPDATE por João Silva (joao@email.com)                      │   │   │
│  │  │  │ IP: 192.168.1.100 | Sessão: sess_9876543210abcdef              │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Campos alterados:                                               │   │   │
│  │  │  │ • nome: "Livro de Notas 1" → "Livro de Notas 001"              │   │   │
│  │  │  │ • status: "ABERTO" → "ENCERRADO"                               │   │   │
│  │  │  │ • folhas_usadas: 150 → 200                                     │   │   │
│  │  │  │ • data_edicao: "2025-11-30" → "2025-12-01"                     │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Motivo: Encerramento de livro completo                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ [Ver Detalhes Completos]  [☐ Comparar]                        │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  ○───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 ONTEM - 30/11/2025 15:45:10                                 │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ 🔧 UPDATE por Maria Santos (maria@email.com)                   │   │   │
│  │  │  │ IP: 192.168.1.105 | Sessão: sess_abc1234567890def              │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Campos alterados:                                               │   │   │
│  │  │  │ • folhas_usadas: 120 → 150                                     │   │   │
│  │  │  │ • data_edicao: "2025-11-29" → "2025-11-30"                     │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ [Ver Detalhes Completos]  [☐ Comparar]                        │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  ○───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 15/11/2025 09:20:33                                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ 🔧 UPDATE por Pedro Costa (pedro@email.com)                    │   │   │
│  │  │  │ IP: 192.168.1.102                                              │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Campos alterados:                                               │   │   │
│  │  │  │ • folhas_usadas: 80 → 120                                      │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ [Ver Detalhes Completos]  [☐ Comparar]                        │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  ○───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 05/11/2025 11:15:00                                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ 🔧 UPDATE por João Silva (joao@email.com)                      │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Campos alterados:                                               │   │   │
│  │  │  │ • descricao: "Registro de notas" → "Registro de notas e..."   │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ [Ver Detalhes Completos]  [☐ Comparar]                        │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  ○───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 01/11/2025 09:00:00                                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ ➕ CREATE por Admin Sistema (admin@email.com)                  │   │   │
│  │  │  │ IP: 192.168.1.1                                                │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Livro criado com valores iniciais:                             │   │   │
│  │  │  │ • nome: "Livro de Notas 1"                                     │   │   │
│  │  │  │ • codigo: "001"                                                │   │   │
│  │  │  │ • competencia: "NOTAS"                                         │   │   │
│  │  │  │ • status: "ABERTO"                                             │   │   │
│  │  │  │ • folhas_usadas: 0                                             │   │   │
│  │  │  │ • folhas_total: 200                                            │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ [Ver Detalhes Completos]  [☐ Comparar]                        │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  └─────────────────────────────────────────────────────────────   │   │   │
│  │  │                                                                     │   │   │
│  │  │  Exibindo 5 de 12 eventos     [Carregar Mais ▼]                   │   │   │
│  │  │                                                                     │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌─ Ações ─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                                 │   │   │
│  │  │  Versões selecionadas para comparação: 0                       │   │   │
│  │  │                                                                 │   │   │
│  │  │  ℹ️ Selecione 2 versões para comparar                           │   │   │
│  │  │                                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Comparação de Versões (2 selecionadas)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Auditoria > Histórico > Comparar Versões                       │
│  [← Voltar para Histórico]                                                         │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 🔄 Comparação de Versões - Livro de Notas 001                              │   │
│  │                                                                             │   │
│  │  [Exportar Comparação PDF]                                                 │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ┌─ Versão A (Mais Antiga) ──────┐  ┌─ Versão B (Mais Recente) ───────┐   │   │
│  │  │                                │  │                                  │   │   │
│  │  │ 📅 01/11/2025 09:00:00        │  │ 📅 01/12/2025 10:45:23          │   │   │
│  │  │ 👤 Admin Sistema               │  │ 👤 João Silva                    │   │   │
│  │  │    admin@email.com             │  │    joao@email.com                │   │   │
│  │  │                                │  │                                  │   │   │
│  │  └────────────────────────────────┘  └──────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌─ Diferenças Encontradas: 5 campos ─────────────────────────────────┐   │   │
│  │  │                                                                     │   │   │
│  │  │  Campo: nome                                                       │   │   │
│  │  │  ┌─ Versão A ──────────────┐  ┌─ Versão B ──────────────┐         │   │   │
│  │  │  │ "Livro de Notas 1"      │  │ "Livro de Notas 001"    │         │   │   │
│  │  │  └─────────────────────────┘  └─────────────────────────┘         │   │   │
│  │  │                                                                     │   │   │
│  │  │  Campo: status                                                     │   │   │
│  │  │  ┌─ Versão A ──────────────┐  ┌─ Versão B ──────────────┐         │   │   │
│  │  │  │ "ABERTO"                │  │ "ENCERRADO"             │         │   │   │
│  │  │  └─────────────────────────┘  └─────────────────────────┘         │   │   │
│  │  │                                                                     │   │   │
│  │  │  Campo: folhas_usadas                                              │   │   │
│  │  │  ┌─ Versão A ──────────────┐  ┌─ Versão B ──────────────┐         │   │   │
│  │  │  │ 0                       │  │ 200                     │         │   │   │
│  │  │  └─────────────────────────┘  └─────────────────────────┘         │   │   │
│  │  │                                                                     │   │   │
│  │  │  Campo: data_criacao                                               │   │   │
│  │  │  ┌─ Versão A ──────────────┐  ┌─ Versão B ──────────────┐         │   │   │
│  │  │  │ "2025-11-01"            │  │ "2025-11-01"            │         │   │   │
│  │  │  │ (sem alteração)         │  │ (sem alteração)         │         │   │   │
│  │  │  └─────────────────────────┘  └─────────────────────────┘         │   │   │
│  │  │                                                                     │   │   │
│  │  │  Campo: data_edicao                                                │   │   │
│  │  │  ┌─ Versão A ──────────────┐  ┌─ Versão B ──────────────┐         │   │   │
│  │  │  │ "2025-11-01"            │  │ "2025-12-01"            │         │   │   │
│  │  │  └─────────────────────────┘  └─────────────────────────┘         │   │   │
│  │  │                                                                     │   │   │
│  │  │  [Ver JSON Completo ▼]                                             │   │   │
│  │  │                                                                     │   │   │
│  │  └─────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  │  ┌─ Resumo ────────────────────────────────────────────────────────┐   │   │
│  │  │                                                                 │   │   │
│  │  │  Período entre versões: 30 dias                                │   │   │
│  │  │  Total de alterações: 12 eventos                               │   │   │
│  │  │  Campos diferentes: 5                                          │   │   │
│  │  │  Campos iguais: 8                                              │   │   │
│  │  │                                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Estado: Entidade Excluída

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 📚 Histórico: Livro de Notas 002 (EXCLUÍDO)                                │   │
│  │                                                                             │   │
│  │  ⚠️ Esta entidade foi excluída do sistema                                  │   │
│  │                                                                             │   │
│  │  Data de exclusão: 15/11/2025 14:30:00                                     │   │
│  │  Excluído por: Admin Sistema (admin@email.com)                             │   │
│  │  Motivo: Livro criado por engano                                           │   │
│  │                                                                             │   │
│  │  O histórico está disponível apenas para consulta.                         │   │
│  │  A restauração não é possível através desta interface.                     │   │
│  │                                                                             │   │
│  │  ┌─ Timeline (até exclusão) ──────────────────────────────────────────┐   │   │
│  │  │                                                                     │   │   │
│  │  │  ×───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 15/11/2025 14:30:00                                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ 🗑️ DELETE por Admin Sistema (admin@email.com)                 │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ Entidade excluída permanentemente                              │   │   │
│  │  │  │ Motivo: Livro criado por engano                                │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  ○───────────────────────────────────────────────────────────────   │   │   │
│  │  │  │ 📅 10/11/2025 10:00:00                                         │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  │ ➕ CREATE por Admin Sistema (admin@email.com)                  │   │   │
│  │  │  │                                                                 │   │   │
│  │  │  └─────────────────────────────────────────────────────────────   │   │   │
│  │  │                                                                     │   │   │
│  │  └─────────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Gerenciar Filtros Salvos

### UC Relacionado
- **UC05:** Salvar Filtro de Consulta
- **Ator:** Administrador do Cartório

### Modal: Salvar Filtro

```
                ┌───────────────────────────────────────────────────┐
                │ 💾 Salvar Filtro de Consulta              [×]     │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Nome do Filtro *                                 │
                │  [Erros do Dia_______________________________]    │
                │  0 / 50 caracteres                                │
                │                                                   │
                │  Descrição (opcional)                             │
                │  [Consulta de logs com status ERROR das últimas   │
                │   24 horas para monitoramento diário_______]      │
                │  0 / 200 caracteres                               │
                │                                                   │
                │  Cor de Identificação                             │
                │  [#ff5252] [🎨]                                   │
                │  ◉ Vermelho  ○ Azul  ○ Verde  ○ Amarelo          │
                │                                                   │
                │  ┌─ Filtros que serão salvos ─────────────────┐  │
                │  │                                             │  │
                │  │  • Período: Últimas 24 horas                │  │
                │  │  • Status: ERROR                            │  │
                │  │  • Severidade: ERROR, CRITICAL              │  │
                │  │  • Ordenação: Data/Hora decrescente         │  │
                │  │                                             │  │
                │  └─────────────────────────────────────────────┘  │
                │                                                   │
                │  Compartilhamento                                 │
                │  ☐ Compartilhar com outros administradores        │
                │     (Todos os admins do tenant poderão usar)      │
                │                                                   │
                │  ☐ Definir como filtro padrão                     │
                │     (Aplicado automaticamente ao abrir tela)      │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │            [Cancelar]        [Salvar]             │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Painel de Filtros Salvos

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Auditoria > Logs > Gerenciar Filtros                           │
│  [← Voltar para Logs]                                                              │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ ⭐ Meus Filtros Salvos                                       [+ Novo Filtro] │   │
│  │                                                                             │   │
│  │  [Buscar filtros_____________________________] [🔍]                        │   │
│  │                                                                             │   │
│  ├─────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                             │   │
│  │  ┌─ Filtros Sugeridos pelo Sistema ──────────────────────────────────────┐ │   │
│  │  │                                                                       │ │   │
│  │  │  🔴 Erros Hoje                                         [Aplicar] [+]  │ │   │
│  │  │     Status ERROR das últimas 24h                                      │ │   │
│  │  │     Usado 45 vezes | Última vez: hoje às 09:30                       │ │   │
│  │  │                                                                       │ │   │
│  │  │  🚫 Acessos Negados                                    [Aplicar] [+]  │ │   │
│  │  │     Logs de ACCESS_DENIED                                             │ │   │
│  │  │     Usado 12 vezes | Última vez: ontem às 15:20                      │ │   │
│  │  │                                                                       │ │   │
│  │  │  ⚙️  Alterações Críticas                               [Aplicar] [+]  │ │   │
│  │  │     Updates em configurações do sistema                               │ │   │
│  │  │     Usado 8 vezes | Última vez: há 3 dias                            │ │   │
│  │  │                                                                       │ │   │
│  │  │  🔒 Logins Suspeitos                                   [Aplicar] [+]  │ │   │
│  │  │     Logins de IPs desconhecidos ou bloqueados                         │ │   │
│  │  │     Usado 3 vezes | Última vez: há 1 semana                          │ │   │
│  │  │                                                                       │ │   │
│  │  └───────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                             │   │
│  │  ┌─ Meus Filtros Personalizados ─────────────────────────────────────────┐ │   │
│  │  │                                                                       │ │   │
│  │  │  🔴 Erros do João Silva                   [Aplicar] [✏️] [🗑️] [⭐]   │ │   │
│  │  │     Erros do usuário joao@email.com                                   │ │   │
│  │  │     Criado: 15/11/2025 | Privado                                      │ │   │
│  │  │     Usado 23 vezes | Última vez: hoje às 10:00                       │ │   │
│  │  │                                                                       │ │   │
│  │  │  🟢 Atos Criados Hoje                     [Aplicar] [✏️] [🗑️] [☆]    │ │   │
│  │  │     CREATE de atos nas últimas 24h                                    │ │   │
│  │  │     Criado: 10/11/2025 | Compartilhado (5 usuários)                  │ │   │
│  │  │     Usado 67 vezes | Última vez: hoje às 09:45                       │ │   │
│  │  │                                                                       │ │   │
│  │  │  🟡 Auditoria Semanal                     [Aplicar] [✏️] [🗑️] [⭐]   │ │   │
│  │  │     Logs dos últimos 7 dias para relatório                            │ │   │
│  │  │     Criado: 01/11/2025 | Privado | ⭐ PADRÃO                         │ │   │
│  │  │     Usado 12 vezes | Última vez: ontem às 17:00                      │ │   │
│  │  │                                                                       │ │   │
│  │  └───────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                             │   │
│  │  ┌─ Filtros Compartilhados Comigo ───────────────────────────────────────┐ │   │
│  │  │                                                                       │ │   │
│  │  │  🔵 Updates de Livros                     [Aplicar] [+]              │ │   │
│  │  │     Alterações em livros nos últimos 30 dias                          │ │   │
│  │  │     Criado por: Maria Santos | 20/11/2025                             │ │   │
│  │  │     Usado 5 vezes | Última vez: há 2 dias                            │ │   │
│  │  │                                                                       │ │   │
│  │  └───────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                             │   │
│  │  Exibindo 7 filtros                                                        │   │
│  │                                                                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### Modal: Editar Filtro

```
                ┌───────────────────────────────────────────────────┐
                │ ✏️ Editar Filtro                          [×]     │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Nome do Filtro *                                 │
                │  [Erros do João Silva_________________________]   │
                │                                                   │
                │  Descrição                                        │
                │  [Erros do usuário joao@email.com para____________│
                │   acompanhamento diário_________________]         │
                │                                                   │
                │  Cor: [#ff5252] [🎨]                              │
                │                                                   │
                │  ┌─ Filtros Configurados ──────────────────────┐ │
                │  │                                             │ │
                │  │  • Período: Últimas 24 horas                │ │
                │  │  • Usuário: joao@email.com                  │ │
                │  │  • Status: ERROR                            │ │
                │  │                                             │ │
                │  │  [Editar Filtros]                           │ │
                │  │                                             │ │
                │  └─────────────────────────────────────────────┘ │
                │                                                   │
                │  ☐ Compartilhar com outros administradores        │
                │  ☐ Definir como filtro padrão                     │
                │                                                   │
                │  ┌─ Estatísticas ──────────────────────────────┐ │
                │  │                                             │ │
                │  │  • Criado em: 15/11/2025 09:30              │ │
                │  │  • Usado 23 vezes                           │ │
                │  │  • Última utilização: hoje às 10:00         │ │
                │  │                                             │ │
                │  └─────────────────────────────────────────────┘ │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │            [Cancelar]        [Salvar]             │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

### Modal: Confirmação de Exclusão

```
                ┌───────────────────────────────────────────────────┐
                │ ⚠️ Confirmar Exclusão                      [×]    │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │  Tem certeza que deseja excluir o filtro:         │
                │                                                   │
                │  🔴 "Erros do João Silva"                         │
                │                                                   │
                │  ┌─────────────────────────────────────────────┐  │
                │  │ ℹ️ Informações do filtro:                    │  │
                │  │                                             │  │
                │  │ • Criado em: 15/11/2025                     │  │
                │  │ • Usado 23 vezes                            │  │
                │  │ • Tipo: Privado                             │  │
                │  │                                             │  │
                │  └─────────────────────────────────────────────┘  │
                │                                                   │
                │  ⚠️ Esta ação não pode ser desfeita!              │
                │                                                   │
                ├───────────────────────────────────────────────────┤
                │                                                   │
                │            [Cancelar]        [Sim, Excluir]       │
                │                                                   │
                └───────────────────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Log salvo!   │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Filtro salvo!  │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Pesquisa:
┌─────────────────────────┐
│ ✓ 1.247 logs encontrados│
│ [×]                     │
└─────────────────────────┘

Sucesso - Exportação:
┌─────────────────────────┐
│ ✓ Exportação concluída  │
│ Download iniciando...   │
│ [×]                     │
└─────────────────────────┘

Sucesso - Filtro Salvo:
┌─────────────────────────┐
│ ✓ Filtro "Erros Hoje"   │
│ salvo com sucesso!      │
│ [×]                     │
└─────────────────────────┘

Erro - Consulta:
┌─────────────────────────┐
│ ✗ Erro na consulta      │
│ Tente novamente         │
│ [×]                     │
└─────────────────────────┘

Aviso - Muitos Resultados:
┌─────────────────────────┐
│ ⚠ 45.782 resultados     │
│ Considere refinar       │
│ [×]                     │
└─────────────────────────┘

Informação - Background:
┌─────────────────────────┐
│ ℹ️ Exportação iniciada   │
│ Você será notificado    │
│ [×]                     │
└─────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Auditoria > Logs > Detalhe
```

### Paginação
```
« Anterior  [1] [2] [3] ... [25]  Próximo »    [100 por página ▼]

Ou compacta (mobile):
« [1] [2] [3] ... [25] »
```

### Badges de Status
```
[✓ SUCCESS]  [✗ ERROR]  [🚫 DENIED]
```

### Badges de Severidade
```
[ℹ️ INFO]  [⚠️ WARNING]  [✗ ERROR]  [🔥 CRITICAL]
```

### Timeline Marker
```
●  Evento mais recente
○  Evento anterior
×  Exclusão
```

### Diff Indicator
```
- Valor removido (vermelho)
+ Valor adicionado (verde)
  Valor sem mudança (cinza)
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

#### Tabela de Logs - Desktop
```
┌────────────┬─────────┬────────┬──────────┬────────┬──────┐
│ Data/Hora  │ Usuário │ Ação   │ Recurso  │ Status │ IP   │
├────────────┼─────────┼────────┼──────────┼────────┼──────┤
│ (5 colunas visíveis)                                    │
└────────────┴─────────┴────────┴──────────┴────────┴──────┘
```

#### Cards de Logs - Mobile
```
┌───────────────────────────┐
│ 01/12 10:45               │
│ João Silva                │
│ UPDATE - Livro #001       │
│ ✓ SUCCESS                 │
│ [Ver Detalhes]            │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta ao campo/botão anterior
Enter     : Aplica filtro/abre detalhe
Esc       : Fecha modal/painel
Setas     : Navega em dropdowns
Space     : Marca/desmarca checkboxes
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda destacada)
```

### Labels e ARIA

```
- Todos os campos têm labels associados
- Ícones têm aria-label descritivos
- Filtros têm role="search"
- Tabela usa role="table" com headers
- Timeline usa role="list"
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular (conforme especificado)
- **UI Library:** Angular Material ou Fuse Components
- **Ícones:** Material Icons
- **Gráficos:** Chart.js (se necessário para dashboards futuros)
- **Diff Viewer:** ngx-diff ou similar

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Aviso: Amarelo/Laranja (#ff9800)
  - Info: Azul (#2196f3)
  - Critical: Vermelho escuro (#b71c1c)
- **Tipografia:**
  - Fonte principal: Roboto
  - Fonte de código: Roboto Mono
- **Animações:** Transições suaves (200-300ms)

### Performance
- **Paginação:** Máximo 100 registros por página
- **Lazy Loading:** Carregar timeline sob demanda
- **Debounce:** 500ms em campos de busca
- **Cache:** 15 minutos para filtros salvos

### Segurança
- **CSRF:** Tokens em todas as requisições
- **XSS:** Sanitização de JSON exibido
- **Rate Limiting:** Máximo 100 consultas/minuto por usuário
- **Auditoria:** Todas as consultas são registradas

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas (excluir filtro)
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Diff visual para comparações
- [x] Exportação em múltiplos formatos
- [x] Filtros salvos e compartilháveis

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial com todos os UCs |
