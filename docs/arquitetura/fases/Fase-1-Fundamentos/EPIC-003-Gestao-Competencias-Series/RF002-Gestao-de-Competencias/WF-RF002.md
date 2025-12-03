# Wireframes - RF002

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF002 - Gestao de Competencias](./RF002.md)
**UC Relacionado:** [UC-RF002](./UC-RF002.md)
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
🎨 Color Picker
📊 Estatísticas
📭 Vazio
⏳ Carregando
```

---

## Navegação entre Telas

### Fluxo Principal
```
[Tela 01 - Listagem de Competências]
         │
         ├─→ [+ Adicionar Competência] ──→ [Tela 02 - Criar Competência]
         │                                           │
         │                                           └─→ [Salvar] ──→ [Tela 05 - Configurar]
         │
         ├─→ [Editar] ──→ [Tela 03 - Editar Competência]
         │                        │
         │                        └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Configurar] ──→ [Tela 05 - Configurar Competência]
         │                            │
         │                            └─→ [Salvar] ──→ [Tela 01]
         │
         └─→ [Ativar/Desativar] ──→ [Modal Confirmação] ──→ [Tela 01]

[Header - Seletor de Competência] (Presente em todas as telas)
         │
         └─→ [Tela 06 - Seletor de Competência Ativa]
```

---

## Tela 01 - Listagem de Competências

### UC Relacionado
- **UC01:** Listar Competências
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  Breadcrumb: Home > Configurações > Competências                                   │
│                                                                   [+ Adicionar Competência]│
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ 📋 Competências do Cartório                                                 │   │
│  │                                                                             │   │
│  │ Gerencie as competências notariais e registrais do seu cartório            │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                                     │   │
│  │                                                                             │   │
│  │  [Status ▼]  [Configuração ▼]  [___________________________] [🔍 Buscar]   │   │
│  │  Status: Todas, Ativa, Inativa | Configuração: Todas, Completa, Pendente   │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  Competências: 3 de 5 possíveis                                 [Exportar PDF ▼]   │
│                                                                                     │
│  ┌────────────────────────────────────────────────────────────────────────────────┐│
│  │                                                                                ││
│  │  ┌──────────────────────────────────────────────────────────────────────┐    ││
│  │  │  📝  TABELIONATO DE NOTAS                        ● Ativo  ✓ Completa │    ││
│  │  ├──────────────────────────────────────────────────────────────────────┤    ││
│  │  │                                                                      │    ││
│  │  │  Código: NOTAS                                                       │    ││
│  │  │  Responsável: João Silva                                             │    ││
│  │  │  Livros Cadastrados: 15                                              │    ││
│  │  │  Último Ato: 30/11/2025 às 17:45                                     │    ││
│  │  │  Número do Tabelionato: 1º Ofício de Notas                           │    ││
│  │  │  Comarca: São Paulo - Capital                                        │    ││
│  │  │                                                                      │    ││
│  │  │  [Configurar] [Editar] [Desativar]                                   │    ││
│  │  └──────────────────────────────────────────────────────────────────────┘    ││
│  │                                                                                ││
│  │  ┌──────────────────────────────────────────────────────────────────────┐    ││
│  │  │  👶  REGISTRO CIVIL                              ● Ativo  ✓ Completa │    ││
│  │  ├──────────────────────────────────────────────────────────────────────┤    ││
│  │  │                                                                      │    ││
│  │  │  Código: CIVIL                                                       │    ││
│  │  │  Responsável: Maria Santos                                           │    ││
│  │  │  Livros Cadastrados: 8                                               │    ││
│  │  │  Último Ato: 01/12/2025 às 09:30                                     │    ││
│  │  │  Número RCPN: 32.07.1234.5                                           │    ││
│  │  │  Circunscrição: 32ª Circunscrição de RCPN                            │    ││
│  │  │                                                                      │    ││
│  │  │  [Configurar] [Editar] [Desativar]                                   │    ││
│  │  └──────────────────────────────────────────────────────────────────────┘    ││
│  │                                                                                ││
│  │  ┌──────────────────────────────────────────────────────────────────────┐    ││
│  │  │  🏠  REGISTRO DE IMÓVEIS                         ○ Inativo ⚠ Pendente│    ││
│  │  ├──────────────────────────────────────────────────────────────────────┤    ││
│  │  │                                                                      │    ││
│  │  │  Código: IMOVEIS                                                     │    ││
│  │  │  Responsável: Carlos Mendes                                          │    ││
│  │  │  Livros Cadastrados: 0                                               │    ││
│  │  │  Último Ato: Nunca                                                   │    ││
│  │  │  Configuração incompleta: Complete a aba de Numeração                │    ││
│  │  │                                                                      │    ││
│  │  │  [Configurar] [Editar] [Ativar]                                      │    ││
│  │  └──────────────────────────────────────────────────────────────────────┘    ││
│  │                                                                                ││
│  └────────────────────────────────────────────────────────────────────────────────┘│
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Competências Disponíveis para Cadastro                                   │   │
│  │                                                                             │   │
│  │ • RTD - Registro de Títulos e Documentos                                    │   │
│  │ • PROTESTO - Protesto de Títulos                                            │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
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
│ Competências                  │
│                               │
│ [Status ▼] [Config ▼]         │
│ [_______________] [🔍]        │
│                               │
│ 3 de 5 competências           │
│                               │
│ ┌───────────────────────────┐ │
│ │ 📝 NOTAS                  │ │
│ │                           │ │
│ │ ● Ativo  ✓ Completa       │ │
│ │ Livros: 15                │ │
│ │ Resp: João Silva          │ │
│ │ Último ato: 30/11 17:45   │ │
│ │                           │ │
│ │ [Ver] [Configurar]        │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 👶 CIVIL                  │ │
│ │                           │ │
│ │ ● Ativo  ✓ Completa       │ │
│ │ Livros: 8                 │ │
│ │ Resp: Maria Santos        │ │
│ │ Último ato: 01/12 09:30   │ │
│ │                           │ │
│ │ [Ver] [Configurar]        │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 🏠 IMÓVEIS                │ │
│ │                           │ │
│ │ ○ Inativo ⚠ Pendente      │ │
│ │ Livros: 0                 │ │
│ │ Resp: Carlos Mendes       │ │
│ │ Config incompleta         │ │
│ │                           │ │
│ │ [Ver] [Configurar]        │ │
│ └───────────────────────────┘ │
│                               │
│  [+ Adicionar Competência]    │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│      ⏳ Carregando...           │
│                                 │
│   Buscando competências do      │
│   cartório...                   │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Competências)
```
┌─────────────────────────────────────────┐
│                                         │
│             📭                          │
│   Nenhuma competência cadastrada        │
│                                         │
│   Configure a primeira competência      │
│   do seu cartório para começar.         │
│                                         │
│   [+ Adicionar Primeira Competência]    │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────────────┐
│                                         │
│   ✗ Erro ao carregar competências      │
│                                         │
│   Não foi possível carregar as          │
│   competências do cartório.             │
│                                         │
│   Erro: Timeout ao conectar ao banco    │
│                                         │
│   [Tentar Novamente] [Reportar Erro]    │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 02 - Criar Nova Competência

### UC Relacionado
- **UC02:** Criar Competência
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > Nova                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nova Competência                                         [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  ┌──── Passo 1/2: Selecione o Tipo ───────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Selecione o tipo de competência *                      │    │   │
│  │  │                                                         │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │    │   │
│  │  │  │  ○  📝  TABELIONATO DE NOTAS                    │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  │     Escrituras públicas, procurações,           │    │    │   │
│  │  │  │     reconhecimentos de firma, autenticações     │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  └─────────────────────────────────────────────────┘    │    │   │
│  │  │                                                         │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │    │   │
│  │  │  │  ◉  👶  REGISTRO CIVIL                          │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  │     Nascimentos, casamentos, óbitos,            │    │    │   │
│  │  │  │     emancipações, interdições                   │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  └─────────────────────────────────────────────────┘    │    │   │
│  │  │                                                         │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │    │   │
│  │  │  │  ○  📄  REGISTRO DE TÍTULOS E DOCUMENTOS        │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  │     Contratos, títulos de crédito,              │    │    │   │
│  │  │  │     documentos diversos                         │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  └─────────────────────────────────────────────────┘    │    │   │
│  │  │                                                         │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │    │   │
│  │  │  │  ○  💰  PROTESTO DE TÍTULOS                     │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  │     Protestos de títulos de crédito,            │    │    │   │
│  │  │  │     duplicatas, cheques                         │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  └─────────────────────────────────────────────────┘    │    │   │
│  │  │                                                         │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │    │   │
│  │  │  │  ○  🏠  REGISTRO DE IMÓVEIS                     │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  │     Matrículas, averbações, registros           │    │    │   │
│  │  │  │     de escrituras de compra e venda             │    │    │   │
│  │  │  │                                                 │    │    │   │
│  │  │  └─────────────────────────────────────────────────┘    │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Próximo →]                  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela 02 - Passo 2: Configurações Iniciais (REGISTRO CIVIL)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > Nova                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nova Competência: Registro Civil                         [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [✓ Tipo] [● Configurações] [○ Revisar]                        │   │
│  │  ──────────────────────────────────────────                    │   │
│  │                                                                 │   │
│  │  ┌──── Passo 2/3: Configurações Obrigatórias ──────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Tipo selecionado: 👶 REGISTRO CIVIL                    │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Dados Identificadores ───────────────────────┐    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Número RCPN *                                  │    │   │   │
│  │  │  │  [32.07.1234.5_____________________________]    │    │   │   │
│  │  │  │  ℹ️ Formato: XX.XX.XXXX.X                       │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Circunscrição *                                │    │   │   │
│  │  │  │  [32ª Circunscrição de RCPN________________]    │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Subdistrito                                    │    │   │   │
│  │  │  │  [_________________________________________]    │    │   │   │
│  │  │  │  ℹ️ Opcional - Se aplicável                     │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Configurações Gerais ────────────────────────┐    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Nome Personalizado                             │    │   │   │
│  │  │  │  [Registro Civil - Comarca SP_______________]    │    │   │   │
│  │  │  │  ℹ️ Opcional - Nome para exibição na interface  │    │   │   │
│  │  │  │  0 / 100 caracteres                             │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Código Interno                                 │    │   │   │
│  │  │  │  [CIVIL_______]                                 │    │   │   │
│  │  │  │  ℹ️ Gerado automaticamente, pode ser alterado   │    │   │   │
│  │  │  │  0 / 20 caracteres                              │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Responsável *                                  │    │   │   │
│  │  │  │  [Selecione um usuário              ▼]          │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  Cor de Identificação                           │    │   │   │
│  │  │  │  [#2196F3] [🎨]  ███                            │    │   │   │
│  │  │  │  ℹ️ Cor para identificação visual no sistema    │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Observações ─────────────────────────────────┐    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │  [__________________________________________]    │    │   │   │
│  │  │  │  [__________________________________________]    │    │   │   │
│  │  │  │  [__________________________________________]    │    │   │   │
│  │  │  │  0 / 500 caracteres                             │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Próximos Passos                                      │   │   │
│  │  │                                                         │   │   │
│  │  │ Após salvar, você poderá configurar:                    │   │   │
│  │  │ • Sistema de numeração de atos                          │   │   │
│  │  │ • Séries e livros da competência                        │   │   │
│  │  │ • Modelos de atos e documentos                          │   │   │
│  │  │ • Integrações externas                                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │      [← Voltar]     [Cancelar]     [Revisar e Salvar →]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela 02 - Passo 3: Revisar e Confirmar

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > Nova > Revisar      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nova Competência: Registro Civil                         [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [✓ Tipo] [✓ Configurações] [● Revisar]                        │   │
│  │  ─────────────────────────────────────                         │   │
│  │                                                                 │   │
│  │  ┌──── Passo 3/3: Revisar Informações ─────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Revise as informações antes de salvar                   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Tipo de Competência ──────────────────────────┐   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  👶  REGISTRO CIVIL                              │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  Nascimentos, casamentos, óbitos,                │   │   │   │
│  │  │  │  emancipações, interdições                       │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  └──────────────────────────────────────────────────┘   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Dados Identificadores ────────────────────────┐   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  Número RCPN:      32.07.1234.5                  │   │   │   │
│  │  │  │  Circunscrição:    32ª Circunscrição de RCPN     │   │   │   │
│  │  │  │  Subdistrito:      -                             │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  └──────────────────────────────────────────────────┘   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Configurações Gerais ─────────────────────────┐   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  Nome:             Registro Civil - Comarca SP   │   │   │   │
│  │  │  │  Código:           CIVIL                         │   │   │   │
│  │  │  │  Responsável:      Maria Santos                  │   │   │   │
│  │  │  │                    (maria.santos@cartorio.com)   │   │   │   │
│  │  │  │  Cor:              #2196F3 ███                   │   │   │   │
│  │  │  │  Observações:      Nenhuma                       │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  └──────────────────────────────────────────────────┘   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─── Status Inicial ───────────────────────────────┐   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  A competência será criada como: ● ATIVA         │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  │  Configuração inicial: ⚠ PENDENTE               │   │   │   │
│  │  │  │  (Configure numeração e séries após salvar)      │   │   │   │
│  │  │  │                                                  │   │   │   │
│  │  │  └──────────────────────────────────────────────────┘   │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Após salvar                                           │   │   │
│  │  │                                                         │   │   │
│  │  │ • A competência será criada e ativada                   │   │   │
│  │  │ • O responsável receberá notificação por email          │   │   │
│  │  │ • Você será direcionado para configurações avançadas    │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │      [← Voltar]     [Cancelar]     [✓ Confirmar e Salvar]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real - Número RCPN

```
┌─────────────────────────────────────────┐
│  Número RCPN *                          │
│  [32.07.1234.5]                         │
│  ✓ Formato válido                       │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Número RCPN *                          │
│  [32071234]                             │
│  ✗ Formato inválido                     │
│  Use: XX.XX.XXXX.X                      │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Editar Competência

### UC Relacionado
- **UC03:** Editar Competência
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > Editar: CIVIL       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Competência: Registro Civil                      [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Campos bloqueados não podem ser alterados                  │   │
│  │                                                                 │   │
│  │  ┌─── Tipo de Competência (Bloqueado) ─────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Tipo (🔒 Bloqueado)                                     │   │   │
│  │  │  👶  REGISTRO CIVIL                                      │   │   │
│  │  │  ℹ️ O tipo não pode ser alterado após a criação          │   │   │
│  │  │                                                          │   │   │
│  │  │  Código (🔒 Bloqueado)                                   │   │   │
│  │  │  [CIVIL                ] (campo desabilitado)            │   │   │
│  │  │  ℹ️ O código não pode ser alterado após a criação        │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─── Dados Identificadores ────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Número RCPN *                                           │   │   │
│  │  │  [32.07.1234.5_____________________________]             │   │   │
│  │  │                                                          │   │   │
│  │  │  Circunscrição *                                         │   │   │
│  │  │  [32ª Circunscrição de RCPN________________]             │   │   │
│  │  │                                                          │   │   │
│  │  │  Subdistrito                                             │   │   │
│  │  │  [Vila Mariana______________________________]            │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─── Configurações Gerais ─────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Nome Personalizado                                      │   │   │
│  │  │  [Registro Civil - Comarca SP_______________]            │   │   │
│  │  │  35 / 100 caracteres                                     │   │   │
│  │  │                                                          │   │   │
│  │  │  Responsável *                                           │   │   │
│  │  │  [Maria Santos                          ▼]               │   │   │
│  │  │                                                          │   │   │
│  │  │  Cor de Identificação                                    │   │   │
│  │  │  [#2196F3] [🎨]  ███                                     │   │   │
│  │  │                                                          │   │   │
│  │  │  Status                                                  │   │   │
│  │  │  ◉ Ativo    ○ Inativo                                   │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─── Observações ──────────────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  [Competência principal do cartório_____________]        │   │   │
│  │  │  [Atende toda a região da comarca_______________]        │   │   │
│  │  │  [__________________________________________]            │   │   │
│  │  │  85 / 500 caracteres                                     │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─── Estatísticas de Uso ──────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  📊 Informações                                          │   │   │
│  │  │                                                          │   │   │
│  │  │  • Livros cadastrados: 8                                 │   │   │
│  │  │  • Atos lavrados (total): 1.247                          │   │   │
│  │  │  • Último ato: 01/12/2025 às 09:30                       │   │   │
│  │  │  • Criada em: 15/01/2025 10:30                           │   │   │
│  │  │  • Criada por: João Silva (admin@cartorio.com)           │   │   │
│  │  │  • Última alteração: 20/11/2025 14:20                    │   │   │
│  │  │  • Alterada por: Maria Santos (maria@cartorio.com)       │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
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

## Tela 04 - Modal Ativar/Desativar Competência

### UC Relacionado
- **UC04:** Ativar/Desativar Competência
- **Ator:** Administrador do Cartório

### Modal: Confirmar Desativação

```
                ┌───────────────────────────────────────────────┐
                │ Desativar Competência?              [×]       │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  ⚠️ Atenção! Ação Importante                  │
                │                                               │
                │  Você está prestes a desativar:               │
                │                                               │
                │  👶 REGISTRO CIVIL                            │
                │  Código: CIVIL                                │
                │  Responsável: Maria Santos                    │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ Impacto da desativação:                 │  │
                │  │                                         │  │
                │  │ ✗ Novos atos não poderão ser lavrados   │  │
                │  │ ✓ Consulta de atos existentes permitida │  │
                │  │ ✗ 12 usuários perderão acesso           │  │
                │  │ ✗ 8 livros ficarão inacessíveis         │  │
                │  │ ✗ Relatórios excluirão esta competência │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ Usuários afetados:                      │  │
                │  │                                         │  │
                │  │ • Maria Santos (Responsável)            │  │
                │  │ • João Silva                            │  │
                │  │ • Carlos Mendes                         │  │
                │  │ • Ana Paula Costa                       │  │
                │  │ + 8 outros usuários                     │  │
                │  │                        [Ver todos ▼]    │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  Motivo da desativação (opcional):            │
                │  [___________________________________]         │
                │  [___________________________________]         │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ ⚠️ Esta ação pode ser revertida         │  │
                │  │    posteriormente, mas requer           │  │
                │  │    reconfiguração de acessos.           │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │     [Cancelar]    [Sim, Desativar]            │
                │                                               │
                └───────────────────────────────────────────────┘
```

### Modal: Confirmar Ativação

```
                ┌───────────────────────────────────────────────┐
                │ Ativar Competência?                 [×]       │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  ✓ Confirmação                                │
                │                                               │
                │  Você está prestes a ativar:                  │
                │                                               │
                │  🏠 REGISTRO DE IMÓVEIS                       │
                │  Código: IMOVEIS                              │
                │  Responsável: Carlos Mendes                   │
                │                                               │
                │  ⚠️ Configuração: PENDENTE                    │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ Itens pendentes de configuração:        │  │
                │  │                                         │  │
                │  │ ⚠️ Sistema de numeração não configurado │  │
                │  │ ⚠️ Nenhum livro cadastrado              │  │
                │  │ ⚠️ Nenhum modelo de ato definido        │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ ℹ️ Recomendação                          │  │
                │  │                                         │  │
                │  │ Configure a numeração e cadastre ao     │  │
                │  │ menos um livro antes de ativar a        │  │
                │  │ competência para uso operacional.       │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  ☐ Configurar agora após ativar               │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  [Cancelar]  [Ativar e Configurar]  [Ativar]  │
                │                                               │
                └───────────────────────────────────────────────┘
```

### Modal: Erro - Última Competência Ativa

```
                ┌───────────────────────────────────────────────┐
                │ Não é Possível Desativar          [×]         │
                ├───────────────────────────────────────────────┤
                │                                               │
                │           ✗                                   │
                │                                               │
                │  Não é possível desativar esta competência.   │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ ⚠️ Regra de Negócio                     │  │
                │  │                                         │  │
                │  │ O cartório deve ter pelo menos uma      │  │
                │  │ competência ativa.                      │  │
                │  │                                         │  │
                │  │ Esta é a única competência ativa        │  │
                │  │ no momento.                             │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  Solução:                                     │
                │  Ative outra competência antes de             │
                │  desativar esta.                              │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │              [Entendi]                        │
                │                                               │
                └───────────────────────────────────────────────┘
```

---

## Tela 05 - Configurar Competência (Abas)

### UC Relacionado
- **UC05:** Configurar Competência
- **Ator:** Administrador do Cartório

### Layout Desktop - Aba: Geral

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Configurar  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Configurar: Registro Civil                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso de Configuração: [████████████░░] 75% (3 de 4 abas) │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ [● Geral] [Numeração] [Séries] [Modelos] [Integração]   │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Informações de Exibição ──────────────────────┐   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Nome para Exibição *                            │   │  │   │
│  │  │  │  [Registro Civil - SP_________________]          │   │  │   │
│  │  │  │  ℹ️ Como será exibido na interface                │   │  │   │
│  │  │  │  22 / 100 caracteres                             │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Descrição                                       │   │  │   │
│  │  │  │  [Competência de Registro Civil responsável___]   │   │  │   │
│  │  │  │  [por nascimentos, casamentos e óbitos na____]   │   │  │   │
│  │  │  │  [comarca de São Paulo_______________________]   │   │  │   │
│  │  │  │  124 / 500 caracteres                            │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  └──────────────────────────────────────────────────┘   │  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Responsabilidade ─────────────────────────────┐   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Responsável *                                   │   │  │   │
│  │  │  │  [Maria Santos                          ▼]       │   │  │   │
│  │  │  │  maria.santos@cartorio.com                       │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Email para Notificações                         │   │  │   │
│  │  │  │  [civil@cartorio.com___________________]         │   │  │   │
│  │  │  │  ℹ️ Alertas e notificações importantes            │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Responsável Substituto                          │   │  │   │
│  │  │  │  [João Silva                            ▼]       │   │  │   │
│  │  │  │  ℹ️ Assume em caso de ausência                    │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  └──────────────────────────────────────────────────┘   │  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Apresentação Visual ──────────────────────────┐   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Cor de Identificação                            │   │  │   │
│  │  │  │  [#2196F3] [🎨]  ███████                         │   │  │   │
│  │  │  │  ℹ️ Usada em badges, gráficos e indicadores       │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Ícone                                           │   │  │   │
│  │  │  │  [👶] [Alterar...]                               │   │  │   │
│  │  │  │  ℹ️ Ícone padrão do tipo de competência           │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  └──────────────────────────────────────────────────┘   │  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Horário de Funcionamento ─────────────────────┐   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Horário de atendimento:                         │   │  │   │
│  │  │  │  De [09:00] às [17:00]                           │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  Dias de funcionamento:                          │   │  │   │
│  │  │  │  ☑ Segunda  ☑ Terça  ☑ Quarta                    │   │  │   │
│  │  │  │  ☑ Quinta   ☑ Sexta  ☐ Sábado  ☐ Domingo        │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  │  ℹ️ Usado para cálculo de prazos e alertas        │   │  │   │
│  │  │  │                                                  │   │  │   │
│  │  │  └──────────────────────────────────────────────────┘   │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ✓ Aba completa         [Cancelar]  [Salvar]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Aba: Numeração

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Configurar  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Configurar: Registro Civil                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso de Configuração: [████████████░░] 75% (3 de 4 abas) │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ [Geral] [● Numeração] [Séries] [Modelos] [Integração]   │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Sistema de Numeração de Atos ────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Formato de Numeração *                              ││  │   │
│  │  │  │  ◉ Sequencial Geral                                  ││  │   │
│  │  │  │     Um contador para todos os atos da competência    ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ○ Por Tipo de Ato                                   ││  │   │
│  │  │  │     Contador separado por tipo (Nascimento,          ││  │   │
│  │  │  │     Casamento, Óbito)                                ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ○ Por Livro                                         ││  │   │
│  │  │  │     Numeração controlada por cada livro              ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ○ Manual                                            ││  │   │
│  │  │  │     Número informado pelo usuário a cada ato         ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Configuração do Contador ────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Próximo Número *                                    ││  │   │
│  │  │  │  [00001_____]                                        ││  │   │
│  │  │  │  ℹ️ Número que será usado no próximo ato              ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Prefixo                                             ││  │   │
│  │  │  │  [RC-__________]                                     ││  │   │
│  │  │  │  ℹ️ Exemplo: RC-00001                                 ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Sufixo                                              ││  │   │
│  │  │  │  [/2025_______]                                      ││  │   │
│  │  │  │  ℹ️ Exemplo: RC-00001/2025                            ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Dígitos                                             ││  │   │
│  │  │  │  [5] dígitos com zeros à esquerda                    ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Preview do formato:                            │ ││  │   │
│  │  │  │  │                                                │ ││  │   │
│  │  │  │  │ RC-00001/2025                                  │ ││  │   │
│  │  │  │  │ RC-00002/2025                                  │ ││  │   │
│  │  │  │  │ RC-00003/2025                                  │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Controle de Reinício ─────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Reiniciar numeração:                                ││  │   │
│  │  │  │  ☑ Anualmente (1º de janeiro)                        ││  │   │
│  │  │  │  ☐ Mensalmente (1º dia do mês)                       ││  │   │
│  │  │  │  ☐ Por livro (ao abrir novo livro)                   ││  │   │
│  │  │  │  ☐ Nunca (contador contínuo)                         ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ℹ️ Se anual, o sufixo será atualizado automaticamente││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Validações ───────────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ☑ Impedir números duplicados                        ││  │   │
│  │  │  │  ☑ Impedir números retroativos                       ││  │   │
│  │  │  │  ☑ Alertar em caso de saltos na sequência            ││  │   │
│  │  │  │  ☐ Permitir correção de numeração (Admin apenas)     ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ⚠️ Pendente            [Cancelar]  [Salvar]           │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Aba: Séries (Livros)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Configurar  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Configurar: Registro Civil                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso de Configuração: [████████████░░] 75% (3 de 4 abas) │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ [Geral] [Numeração] [● Séries] [Modelos] [Integração]   │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Séries Padrão da Competência ────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Séries padrão para Registro Civil:                 ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ☑ Livro A - Nascimentos                            ││  │   │
│  │  │  │  ☑ Livro B - Casamentos                             ││  │   │
│  │  │  │  ☑ Livro C - Óbitos                                 ││  │   │
│  │  │  │  ☑ Livro D - Proclamas                              ││  │   │
│  │  │  │  ☑ Livro E - Emancipações, Interdições e Ausências  ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ℹ️ Séries padrão segundo legislação                 ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Configurações de Séries ──────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Permitir criação de novas séries:                   ││  │   │
│  │  │  │  ◉ Sim, por administradores                          ││  │   │
│  │  │  │  ○ Sim, por qualquer usuário autorizado              ││  │   │
│  │  │  │  ○ Não, apenas séries pré-cadastradas                ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Formato padrão de nome de série:                    ││  │   │
│  │  │  │  [Livro {LETRA} - {DESCRIÇÃO}__________]             ││  │   │
│  │  │  │  ℹ️ Exemplo: Livro A - Nascimentos                    ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Permitir sublivros (A1, A2, etc):                   ││  │   │
│  │  │  │  ☑ Sim                                               ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Séries Cadastradas (8) ───────────────────────────┐│  │   │
│  │  │  │                                    [+ Adicionar Série]││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Livro A - Nascimentos        ● Ativo  [Editar]│ ││  │   │
│  │  │  │  │ Código: A | 3 volumes | 1.247 registros        │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Livro B - Casamentos         ● Ativo  [Editar]│ ││  │   │
│  │  │  │  │ Código: B | 2 volumes | 823 registros          │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Livro C - Óbitos             ● Ativo  [Editar]│ ││  │   │
│  │  │  │  │ Código: C | 2 volumes | 654 registros          │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [Ver todas as séries...]                            ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─────────────────────────────────────────────────────┐│  │   │
│  │  │  │ ℹ️ Informação                                        ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │ As séries serão gerenciadas no módulo               ││  │   │
│  │  │  │ RF003 - Gestão de Séries. Aqui você define          ││  │   │
│  │  │  │ apenas as configurações iniciais.                   ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ✓ Aba completa         [Cancelar]  [Salvar]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Aba: Modelos

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Configurar  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Configurar: Registro Civil                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso de Configuração: [████████████░░] 75% (3 de 4 abas) │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ [Geral] [Numeração] [Séries] [● Modelos] [Integração]   │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Modelos de Atos ──────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Modelos cadastrados: 5                              ││  │   │
│  │  │  │                                  [+ Importar Modelo] ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Certidão de Nascimento       [Padrão] [Editar]│ ││  │   │
│  │  │  │  │ Tipo: Certidão | Série: Livro A               │ ││  │   │
│  │  │  │  │ Última atualização: 15/11/2025                 │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Certidão de Casamento                 [Editar]│ ││  │   │
│  │  │  │  │ Tipo: Certidão | Série: Livro B               │ ││  │   │
│  │  │  │  │ Última atualização: 15/11/2025                 │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ Certidão de Óbito                     [Editar]│ ││  │   │
│  │  │  │  │ Tipo: Certidão | Série: Livro C               │ ││  │   │
│  │  │  │  │ Última atualização: 15/11/2025                 │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [Ver todos os modelos...]                           ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Modelo Padrão ─────────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Modelo padrão para novos atos:                      ││  │   │
│  │  │  │  [Certidão de Nascimento            ▼]               ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ℹ️ Será pré-selecionado ao criar novo ato            ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Configurações de Modelos ──────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ☑ Permitir edição de modelos por usuários           ││  │   │
│  │  │  │  ☑ Exigir aprovação para novos modelos               ││  │   │
│  │  │  │  ☑ Manter histórico de versões                       ││  │   │
│  │  │  │  ☐ Bloquear exclusão de modelos em uso               ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─────────────────────────────────────────────────────┐│  │   │
│  │  │  │ ℹ️ Informação                                        ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │ Os modelos contêm os templates de documentos        ││  │   │
│  │  │  │ e atos que serão usados na lavratura.               ││  │   │
│  │  │  │ Você pode importar modelos prontos ou criar         ││  │   │
│  │  │  │ seus próprios.                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ✓ Aba completa         [Cancelar]  [Salvar]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Aba: Integração

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Configurar  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Configurar: Registro Civil                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso de Configuração: [████████████████] 100% (4 de 4)   │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ [Geral] [Numeração] [Séries] [Modelos] [● Integração]   │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── API de Integração ─────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Status da API:                                      ││  │   │
│  │  │  │  ◉ Habilitada    ○ Desabilitada                      ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Chave de API (Somente Leitura):                     ││  │   │
│  │  │  │  [civil_abc123def456ghi789_____________] [Copiar]    ││  │   │
│  │  │  │  ℹ️ Use esta chave para integrações externas          ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [Regenerar Chave]  [Ver Documentação API]           ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Webhooks ──────────────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Webhook URL:                                        ││  │   │
│  │  │  │  [https://sistema.cartorio.com/webhook__]            ││  │   │
│  │  │  │  ℹ️ Endpoint que receberá notificações de eventos     ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Eventos habilitados:                                ││  │   │
│  │  │  │  ☑ Novo ato lavrado                                  ││  │   │
│  │  │  │  ☑ Ato cancelado                                     ││  │   │
│  │  │  │  ☑ Certidão emitida                                  ││  │   │
│  │  │  │  ☐ Livro aberto                                      ││  │   │
│  │  │  │  ☐ Livro fechado                                     ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [Testar Webhook]                                    ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Integrações Externas ──────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Sistemas integrados:                                ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ ● RCPN Nacional                  [Configurado]│ ││  │   │
│  │  │  │  │ Status: Conectado                             │ ││  │   │
│  │  │  │  │ Última sincronização: 01/12/2025 10:30        │ ││  │   │
│  │  │  │  │ [Testar] [Editar]                             │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  ┌────────────────────────────────────────────────┐ ││  │   │
│  │  │  │  │ ○ Sistema Integrado XYZ          [Configurar] │ ││  │   │
│  │  │  │  │ Status: Não configurado                       │ ││  │   │
│  │  │  │  │ [Adicionar]                                   │ ││  │   │
│  │  │  │  └────────────────────────────────────────────────┘ ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [+ Adicionar Nova Integração]                       ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─── Logs de Integração ────────────────────────────────┐│  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  Últimas atividades:                                 ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  • 01/12/2025 10:30 - Sincronização RCPN (Sucesso)  ││  │   │
│  │  │  │  • 01/12/2025 09:15 - Webhook enviado (200 OK)       ││  │   │
│  │  │  │  • 30/11/2025 17:45 - API consulta (Sucesso)         ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  │  [Ver Log Completo]                                  ││  │   │
│  │  │  │                                                      ││  │   │
│  │  │  └──────────────────────────────────────────────────────┘│  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ✓ Aba completa         [Cancelar]  [Salvar]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 06 - Seletor de Competência Ativa (Header Component)

### UC Relacionado
- **UC06:** Selecionar Competência Ativa
- **Ator:** Usuário Autenticado

### Seletor no Header (Sempre Visível)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  HEADER DO FUSE (Fixo em todas as páginas)                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [☰]  [Logo GED]     [👶 Registro Civil ▼]     [🔍] [🔔] [👤 User]     │
│                            │                                            │
│                            └─→ Dropdown de Seleção                      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown Expandido - Múltiplas Competências

```
┌─────────────────────────────────────────────────────────────────────────┐
│  [☰]  [Logo]      [👶 Registro Civil ▼]      [🔍] [🔔] [👤 User]       │
│                          │                                              │
│                          │  ┌────────────────────────────────────────┐  │
│                          └─→│ Selecionar Competência                │  │
│                             ├────────────────────────────────────────┤  │
│                             │                                        │  │
│                             │  [_________________________] [🔍]      │  │
│                             │  Buscar competência...                 │  │
│                             │                                        │  │
│                             │  ┌──────────────────────────────────┐ │  │
│                             │  │ 👶  Registro Civil      ● Ativa  │ │  │
│                             │  │     (Selecionada)       ✓        │ │  │
│                             │  │     8 livros • 1.247 atos        │ │  │
│                             │  └──────────────────────────────────┘ │  │
│                             │                                        │  │
│                             │  ┌──────────────────────────────────┐ │  │
│                             │  │ 📝  Tabelionato de Notas         │ │  │
│                             │  │     ● Ativa                      │ │  │
│                             │  │     15 livros • 3.521 atos       │ │  │
│                             │  └──────────────────────────────────┘ │  │
│                             │                                        │  │
│                             │  ┌──────────────────────────────────┐ │  │
│                             │  │ 🏠  Registro de Imóveis          │ │  │
│                             │  │     ○ Inativa                    │ │  │
│                             │  │     0 livros • 0 atos            │ │  │
│                             │  └──────────────────────────────────┘ │  │
│                             │                                        │  │
│                             ├────────────────────────────────────────┤  │
│                             │                                        │  │
│                             │  [📊 Todas as Competências]            │  │
│                             │  (Visão consolidada)                   │  │
│                             │                                        │  │
│                             │  [⚙️ Gerenciar Competências]           │  │
│                             │  (Admin apenas)                        │  │
│                             │                                        │  │
│                             └────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown Expandido - Competência Única

```
┌─────────────────────────────────────────────────────────────────────────┐
│  [☰]  [Logo]      [👶 Registro Civil]          [🔍] [🔔] [👤 User]     │
│                                                                         │
│  (Não há dropdown - competência única fixada no contexto)              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Comportamento Após Seleção

```
Antes da seleção:
┌─────────────────────────────────────────┐
│  [📝 Tabelionato de Notas ▼]            │
│                                         │
│  Dashboard exibe dados de NOTAS         │
│  Menu mostra opções de NOTAS            │
└─────────────────────────────────────────┘

Usuário seleciona Registro Civil:
┌─────────────────────────────────────────┐
│  ⏳ Alternando competência...            │
│                                         │
│  Carregando Registro Civil...           │
└─────────────────────────────────────────┘

Após seleção:
┌─────────────────────────────────────────┐
│  [👶 Registro Civil ▼]                  │
│                                         │
│  ✓ Contexto atualizado                  │
│  Dashboard exibe dados de CIVIL         │
│  Menu mostra opções de CIVIL            │
└─────────────────────────────────────────┘
```

### Indicador Visual de Contexto Ativo

```
Em toda a interface, há indicação visual da competência ativa:

┌─────────────────────────────────────────────────────────────────────────┐
│  Breadcrumb: Home > Atos > Listar                                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 👶 Registro Civil │ Atos Lavrados                               │   │
│  │ ███ (Cor da competência)                                        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Todos os dados e ações estão no contexto de: Registro Civil           │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Salvamento

### Modal: Sucesso ao Criar

```
                ┌───────────────────────────────────────────────┐
                │ Sucesso!                            [×]       │
                ├───────────────────────────────────────────────┤
                │                                               │
                │           ✓                                   │
                │                                               │
                │  Competência criada com sucesso!              │
                │                                               │
                │  👶 Registro Civil                            │
                │  Código: CIVIL                                │
                │  Status: Ativa                                │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ ℹ️ Próximos passos recomendados          │  │
                │  │                                         │  │
                │  │ • Configure o sistema de numeração      │  │
                │  │ • Cadastre as séries (livros)           │  │
                │  │ • Importe modelos de atos               │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  [Ver Competência]  [Configurar Agora]        │
                │                                               │
                └───────────────────────────────────────────────┘
```

### Modal: Sucesso ao Editar

```
                ┌───────────────────────────────────────────────┐
                │ Alterações Salvas                   [×]       │
                ├───────────────────────────────────────────────┤
                │                                               │
                │           ✓                                   │
                │                                               │
                │  As alterações foram salvas com sucesso!      │
                │                                               │
                │  👶 Registro Civil                            │
                │                                               │
                │  Campos alterados:                            │
                │  • Responsável: João Silva → Maria Santos     │
                │  • Subdistrito: - → Vila Mariana              │
                │  • Observações: Atualizado                    │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │              [OK]                             │
                │                                               │
                └───────────────────────────────────────────────┘
```

### Modal: Erro ao Salvar

```
                ┌───────────────────────────────────────────────┐
                │ Erro ao Salvar                      [×]       │
                ├───────────────────────────────────────────────┤
                │                                               │
                │           ✗                                   │
                │                                               │
                │  Não foi possível salvar a competência.       │
                │                                               │
                │  Erro: Número RCPN já cadastrado em           │
                │  outro cartório.                              │
                │                                               │
                │  ┌─────────────────────────────────────────┐  │
                │  │ Detalhes técnicos:                      │  │
                │  │ HTTP 409 Conflict                       │  │
                │  │ duplicate_rcpn_number                   │  │
                │  │ Valor: 32.07.1234.5                     │  │
                │  └─────────────────────────────────────────┘  │
                │                                               │
                │  Solução:                                     │
                │  Verifique o número RCPN e tente              │
                │  novamente com um valor diferente.            │
                │                                               │
                ├───────────────────────────────────────────────┤
                │                                               │
                │  [Ver Detalhes]    [Tentar Novamente]         │
                │                                               │
                └───────────────────────────────────────────────┘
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
│ │  ✓ Competência    │ │
│ │     ativada!      │ │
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
│ ✓ Competência ativada           │
│ [×]                             │
└─────────────────────────────────┘

Erro:
┌─────────────────────────────────┐
│ ✗ Erro ao desativar competência │
│ [×]                             │
└─────────────────────────────────┘

Aviso:
┌─────────────────────────────────┐
│ ⚠ Complete a configuração       │
│ [×]                             │
└─────────────────────────────────┘

Informação:
┌─────────────────────────────────┐
│ ℹ️ Contexto alterado para CIVIL  │
│ [×]                             │
└─────────────────────────────────┘

Carregando:
┌─────────────────────────────────┐
│ ⏳ Alternando competência...     │
│                                 │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Competências > Criar
Home > Configurações > Competências > CIVIL > Editar
```

### Card de Competência (Listagem)
```
┌──────────────────────────────────────────────────────────────────────┐
│  📝  TABELIONATO DE NOTAS                        ● Ativo  ✓ Completa │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Código: NOTAS                                                       │
│  Responsável: João Silva                                             │
│  Livros Cadastrados: 15                                              │
│  Último Ato: 30/11/2025 às 17:45                                     │
│  Número do Tabelionato: 1º Ofício de Notas                           │
│  Comarca: São Paulo - Capital                                        │
│                                                                      │
│  [Configurar] [Editar] [Desativar]                                   │
└──────────────────────────────────────────────────────────────────────┘
```

### Badge de Status
```
● Ativo       Status ativo (verde)
○ Inativo     Status inativo (cinza)
✓ Completa    Configuração completa (verde)
⚠ Pendente    Configuração pendente (amarelo)
```

### Progress Bar (Wizard)
```
Configuração: [████████████░░] 75% (3 de 4 abas completas)

Com etapas:
[✓ Tipo] [✓ Configurações] [● Revisar] [○ Confirmar]
```

### Indicador de Campo Bloqueado
```
┌─────────────────────────────────────────┐
│  Código (🔒 Bloqueado)                  │
│  [CIVIL                ] (desabilitado) │
│  ℹ️ Não pode ser alterado após criação   │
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

### Adaptação de Layout - Cards de Competência

#### Desktop (Grid 1 coluna expandida)
```
┌─────────────────────────────────────┐
│  Competência 1 (Card expandido)     │
│  Todos os detalhes visíveis         │
└─────────────────────────────────────┘
┌─────────────────────────────────────┐
│  Competência 2 (Card expandido)     │
└─────────────────────────────────────┘
```

#### Mobile (Cards compactos)
```
┌───────────────────────┐
│  Competência 1        │
│  (Detalhes resumidos) │
│  [Expandir ▼]         │
└───────────────────────┘
┌───────────────────────┐
│  Competência 2        │
└───────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/dropdown/cancela ação
Setas     : Navega em listas/selects/radio
Space     : Marca checkbox/radio
Alt+C     : Abre seletor de competência (atalho)
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda destacada)
Botão com foco:  [█ Salvar █] (outline visível)
```

### ARIA Labels

```
Seletor de Competência:
  aria-label="Selecionar competência ativa"
  aria-expanded="true/false"

Cards de Competência:
  aria-label="Competência Registro Civil, Ativa, Configuração completa"

Botões de Ação:
  aria-label="Editar competência Registro Civil"
  aria-label="Desativar competência Tabelionato de Notas"
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular (conforme especificação)
- **UI Library:** Fuse React Admin Template (já definido no projeto)
- **Ícones:** Material Icons
- **Forms:** Reactive Forms (Angular)
- **Validação:** Class Validator (backend) + Angular Validators (frontend)

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Primária: Definida por competência (customizável)
  - Sucesso: Verde (#4CAF50)
  - Erro: Vermelho (#F44336)
  - Aviso: Amarelo (#FFC107)
  - Info: Azul (#2196F3)
- **Tipografia:** Roboto (padrão Material Design)
- **Animações:** Transições suaves (200-300ms)

### Regras de Validação

#### Campos Obrigatórios
- Tipo de competência
- Responsável
- Campos específicos por tipo (RCPN, Número RI, etc.)

#### Validações Específicas
- **Número RCPN:** Formato XX.XX.XXXX.X
- **Email:** Formato de email válido
- **URL Webhook:** URL válida (http/https)
- **Código Interno:** Alfanumérico, max 20 caracteres
- **Nome:** Max 100 caracteres
- **Observações:** Max 500 caracteres

### Comportamentos Especiais

#### Cache de Contexto
- Competência selecionada é salva em localStorage
- Ao recarregar página, mantém competência ativa
- Se competência foi desativada, seleciona primeira disponível

#### Notificações
- Toast aparecem por 5 segundos (auto-dismiss)
- Podem ser fechados manualmente (X)
- Máximo 3 toasts simultâneos
- Novos empilham de baixo para cima

#### Confirmações
- Ações destrutivas sempre exigem confirmação
- Modal com detalhes do impacto
- Botão de confirmação em destaque (danger)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Indicadores visuais de competência ativa
- [x] Campos bloqueados claramente identificados

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Claude | Versão inicial com todas as telas dos UCs |
