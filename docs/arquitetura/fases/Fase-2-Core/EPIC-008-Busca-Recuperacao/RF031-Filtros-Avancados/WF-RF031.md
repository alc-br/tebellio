# Wireframes - RF031

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF031 - Filtros Avancados]
**UC Relacionado:** [UC-RF031]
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
●  Ativo/Selecionado
○  Inativo/Não selecionado
⚠  Alerta
ℹ  Informação
← → ↑ ↓  Navegação
🔒 Bloqueado
📋 Tipo
📅 Data
📚 Livro
📄 Página
★  Favorito
👥 Compartilhado
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Busca com Filtros]
         │
         ├─→ [Aplicar Filtro por Tipo] ──→ UC01
         │
         ├─→ [Aplicar Filtro por Data] ──→ UC02
         │
         ├─→ [Aplicar Filtro por Livro/Página] ──→ UC03
         │
         ├─→ [Combinar Filtros] ──→ UC04
         │
         └─→ [Salvar Preset] ──→ [Tela 02 - Gerenciar Presets] ──→ UC05
```

---

## Tela 01 - Busca com Painel de Filtros

### UC Relacionado
- **UC01:** Aplicar Filtro por Tipo
- **UC02:** Filtrar por Data
- **UC03:** Filtrar por Livro/Pagina
- **UC04:** Combinar Filtros
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                                │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  Breadcrumb: Home > Busca e Recuperação > Busca Avançada                                        │
│                                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Busca Textual                                                                        │   │
│  │                                                                                         │   │
│  │  [_______________________________________________________________] [🔍 Buscar]          │   │
│  │  Digite nome, CPF, termos ou qualquer texto para buscar                                │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                 │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────────────────────────┐   │
│  │ FILTROS                       │  │ RESULTADOS DA BUSCA                                  │   │
│  │                               │  │                                                      │   │
│  │ Filtros Ativos: 0 [Limpar]   │  │ 1.234 documentos encontrados         [Exportar ▼]    │   │
│  │                               │  │                                                      │   │
│  ├───────────────────────────────┤  │ ┌──────────────────────────────────────────────────┐ │   │
│  │                               │  │ │ Doc │ Tipo        │ Livro  │ Data       │ Ações │ │   │
│  │ ► Tipo de Documento           │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │                               │  │ │ 001 │ Nascimento  │ A-001  │ 15/01/2024 │ [👁️]  │ │   │
│  │ ► Data do Registro            │  │ │     │ João Silva  │ Fl. 25 │            │       │ │   │
│  │                               │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ ► Localização (Livro/Página)  │  │ │ 002 │ Casamento   │ B-005  │ 20/02/2024 │ [👁️]  │ │   │
│  │                               │  │ │     │ Maria/José  │ Fl. 42 │            │       │ │   │
│  │ ► Status do Documento         │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │                               │  │ │ 003 │ Nascimento  │ A-002  │ 10/03/2024 │ [👁️]  │ │   │
│  │ ► Competência                 │  │ │     │ Pedro Costa │ Fl. 18 │            │       │ │   │
│  │                               │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ ─────────────────────────     │  │ │ 004 │ Escritura   │ N-123  │ 05/04/2024 │ [👁️]  │ │   │
│  │                               │  │ │     │ Imóvel XYZ  │ Fl. 67 │            │       │ │   │
│  │ 💾 Meus Presets               │  │ └──────────────────────────────────────────────────┘ │   │
│  │                               │  │                                                      │   │
│  │ ★ Certidões Civil 2024        │  │                                                      │   │
│  │ ★ Escrituras do Mês           │  │  « Anterior  [1] [2] [3] ... [25]  Próximo »        │   │
│  │ ★ Pendentes Indexação         │  │                                                      │   │
│  │                               │  │  Mostrando 1-50 de 1.234 resultados                  │   │
│  │ [+ Salvar Filtros Atuais]     │  │                                                      │   │
│  │                               │  └──────────────────────────────────────────────────────┘   │
│  └───────────────────────────────┘                                                             │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌─────────────────────────────────┐
│ ÁREA DE CONTEÚDO                │
├─────────────────────────────────┤
│                                 │
│ Busca Avançada                  │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ [___________________] [🔍]  │ │
│ │ Digite para buscar...       │ │
│ └─────────────────────────────┘ │
│                                 │
│ [☰ Filtros (0)]  [★ Presets]   │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 1.234 resultados            │ │
│ ├─────────────────────────────┤ │
│ │ 📄 Nascimento - João Silva  │ │
│ │ Livro: A-001, Fl. 25        │ │
│ │ Data: 15/01/2024            │ │
│ │              [Visualizar]   │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 📄 Casamento - Maria/José   │ │
│ │ Livro: B-005, Fl. 42        │ │
│ │ Data: 20/02/2024            │ │
│ │              [Visualizar]   │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 📄 Nascimento - Pedro Costa │ │
│ │ Livro: A-002, Fl. 18        │ │
│ │ Data: 10/03/2024            │ │
│ │              [Visualizar]   │ │
│ └─────────────────────────────┘ │
│                                 │
│     [←] [1] [2] [3] [→]         │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 01A - Painel de Filtros Expandido (Filtro por Tipo)

### UC Relacionado
- **UC01:** Aplicar Filtro por Tipo
- **Ator:** Usuario Autenticado

### Layout Desktop - Filtro de Tipo Expandido

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                               │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────────────────────────┐   │
│  │ FILTROS                       │  │ RESULTADOS DA BUSCA                                  │   │
│  │                               │  │                                                      │   │
│  │ Filtros Ativos: 2 [Limpar]   │  │ Filtros Aplicados:                                   │   │
│  │                               │  │ [Nascimento ✕] [Casamento ✕]                        │   │
│  ├───────────────────────────────┤  │                                                      │   │
│  │                               │  │ 835 documentos encontrados           [Exportar ▼]    │   │
│  │ ▼ Tipo de Documento           │  │                                                      │   │
│  │ ┌───────────────────────────┐ │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │ │ ☑ Certidão de Nascimento  │ │  │ │ Doc │ Tipo        │ Livro  │ Data       │ Ações │ │   │
│  │ │   (523 docs)              │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │                           │ │  │ │ 001 │ Nascimento  │ A-001  │ 15/01/2024 │ [👁️]  │ │   │
│  │ │ ☑ Certidão de Casamento   │ │  │ │     │ João Silva  │ Fl. 25 │            │       │ │   │
│  │ │   (312 docs)              │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │                           │ │  │ │ 005 │ Casamento   │ B-005  │ 20/02/2024 │ [👁️]  │ │   │
│  │ │ ☐ Certidão de Óbito       │ │  │ │     │ Maria/José  │ Fl. 42 │            │       │ │   │
│  │ │   (89 docs)               │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │                           │ │  │ │ 007 │ Nascimento  │ A-002  │ 10/03/2024 │ [👁️]  │ │   │
│  │ │ ☐ Escritura               │ │  │ │     │ Pedro Costa │ Fl. 18 │            │       │ │   │
│  │ │   (1.245 docs)            │ │  │ └──────────────────────────────────────────────────┘ │   │
│  │ │                           │ │  │                                                      │   │
│  │ │ ☐ Procuração              │ │  │  « Anterior  [1] [2] [3] ... [17]  Próximo »        │   │
│  │ │   (456 docs)              │ │  │                                                      │   │
│  │ │                           │ │  │  Mostrando 1-50 de 835 resultados                    │   │
│  │ │ ☐ Testamento              │ │  │                                                      │   │
│  │ │   (78 docs)               │ │  └──────────────────────────────────────────────────────┘   │
│  │ │                           │ │                                                             │
│  │ │ ☐ Ata Notarial            │ │                                                             │
│  │ │   (234 docs)              │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ☐ Outros                  │ │                                                             │
│  │ │   (145 docs)              │ │                                                             │
│  │ └───────────────────────────┘ │                                                             │
│  │                               │                                                             │
│  │ ► Data do Registro            │                                                             │
│  │                               │                                                             │
│  │ ► Localização (Livro/Página)  │                                                             │
│  │                               │                                                             │
│  │ ► Status do Documento         │                                                             │
│  │                               │                                                             │
│  │ ► Competência                 │                                                             │
│  │                               │                                                             │
│  └───────────────────────────────┘                                                             │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading (Aplicando Filtro)
```
┌─────────────────────────────────┐
│                                 │
│      ⏳ Aplicando filtros...    │
│                                 │
│     [████████████░░] 80%        │
│                                 │
│   Processando 1.234 documentos  │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sem Resultados
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum documento encontrado   │
│                                 │
│   Os filtros aplicados são      │
│   muito restritivos.            │
│                                 │
│   Sugestões:                    │
│   • Remova alguns filtros       │
│   • Amplie o período de datas   │
│   • Tente outros tipos          │
│                                 │
│   [Limpar Todos os Filtros]     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao aplicar filtros     │
│                                 │
│   Não foi possível processar    │
│   a busca.                      │
│                                 │
│   Erro: Timeout na consulta     │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 01B - Painel de Filtros Expandido (Filtro por Data)

### UC Relacionado
- **UC02:** Filtrar por Data
- **Ator:** Usuario Autenticado

### Layout Desktop - Filtro de Data Expandido

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                               │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────────────────────────┐   │
│  │ FILTROS                       │  │ RESULTADOS DA BUSCA                                  │   │
│  │                               │  │                                                      │   │
│  │ Filtros Ativos: 1 [Limpar]   │  │ Filtros Aplicados:                                   │   │
│  │                               │  │ [📅 2024 ✕]                                         │   │
│  ├───────────────────────────────┤  │                                                      │   │
│  │                               │  │ 456 documentos encontrados           [Exportar ▼]    │   │
│  │ ► Tipo de Documento           │  │                                                      │   │
│  │                               │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │ ▼ Data do Registro            │  │ │ Doc │ Tipo        │ Livro  │ Data       │ Ações │ │   │
│  │ ┌───────────────────────────┐ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │ Campo de Data:            │ │  │ │ 001 │ Nascimento  │ A-001  │ 15/01/2024 │ [👁️]  │ │   │
│  │ │ ◉ Data do Registro        │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │ ○ Data de Upload          │ │  │ │ 002 │ Casamento   │ B-005  │ 20/02/2024 │ [👁️]  │ │   │
│  │ │ ○ Data do Evento          │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │ ○ Data de Indexação       │ │  │ │ 003 │ Nascimento  │ A-002  │ 10/03/2024 │ [👁️]  │ │   │
│  │ │                           │ │  │ └──────────────────────────────────────────────────┘ │   │
│  │ │ Períodos Rápidos:         │ │  │                                                      │   │
│  │ │ ○ Qualquer data           │ │  │  « Anterior  [1] [2] [3] ... [10]  Próximo »        │   │
│  │ │ ○ Hoje                    │ │  │                                                      │   │
│  │ │ ○ Ontem                   │ │  │  Mostrando 1-50 de 456 resultados                    │   │
│  │ │ ○ Última semana           │ │  │                                                      │   │
│  │ │ ○ Último mês              │ │  └──────────────────────────────────────────────────────┘   │
│  │ │ ○ Último trimestre        │ │                                                             │
│  │ │ ○ Último ano              │ │                                                             │
│  │ │ ◉ Este ano (2024)         │ │                                                             │
│  │ │ ○ Ano anterior (2023)     │ │                                                             │
│  │ │ ○ Personalizado           │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ─────────────────────     │ │                                                             │
│  │ │ Intervalo Personalizado:  │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ De:  [01/01/2024   ] 📅  │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ Até: [31/12/2024   ] 📅  │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │      [Aplicar]            │ │                                                             │
│  │ └───────────────────────────┘ │                                                             │
│  │                               │                                                             │
│  │ ► Localização (Livro/Página)  │                                                             │
│  │                               │                                                             │
│  │ ► Status do Documento         │                                                             │
│  │                               │                                                             │
│  │ ► Competência                 │                                                             │
│  │                               │                                                             │
│  └───────────────────────────────┘                                                             │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Validação de Data em Tempo Real

```
┌─────────────────────────────────────┐
│ Intervalo Personalizado:            │
│                                     │
│ De:  [01/01/2024   ] 📅  ✓          │
│                                     │
│ Até: [31/12/2024   ] 📅  ✓          │
│                                     │
│ ℹ️ Intervalo de 365 dias            │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Intervalo Personalizado:            │
│                                     │
│ De:  [31/12/2024   ] 📅  ✓          │
│                                     │
│ Até: [01/01/2024   ] 📅  ✗          │
│                                     │
│ ✗ Data final deve ser posterior     │
│   à data inicial                    │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Intervalo Personalizado:            │
│                                     │
│ De:  [01/01/2024   ] 📅  ✓          │
│                                     │
│ Até: [01/01/2030   ] 📅  ⚠          │
│                                     │
│ ⚠ Data futura detectada             │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘
```

---

## Tela 01C - Painel de Filtros Expandido (Filtro por Livro/Página)

### UC Relacionado
- **UC03:** Filtrar por Livro/Pagina
- **Ator:** Usuario Autenticado

### Layout Desktop - Filtro de Localização Expandido

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                               │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────────────────────────┐   │
│  │ FILTROS                       │  │ RESULTADOS DA BUSCA                                  │   │
│  │                               │  │                                                      │   │
│  │ Filtros Ativos: 3 [Limpar]   │  │ Filtros Aplicados:                                   │   │
│  │                               │  │ [📋 CIVIL ✕] [📚 A-001 ✕] [📄 Fl. 1-100 ✕]         │   │
│  ├───────────────────────────────┤  │                                                      │   │
│  │                               │  │ 78 documentos encontrados            [Exportar ▼]    │   │
│  │ ► Tipo de Documento           │  │                                                      │   │
│  │                               │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │ ► Data do Registro            │  │ │ Doc │ Tipo        │ Livro  │ Data       │ Ações │ │   │
│  │                               │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ ▼ Localização (Livro/Página)  │  │ │ 001 │ Nascimento  │ A-001  │ 15/01/2024 │ [👁️]  │ │   │
│  │ ┌───────────────────────────┐ │  │ │     │ João Silva  │ Fl. 25 │            │       │ │   │
│  │ │ Competência:              │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │ [CIVIL               ▼]   │ │  │ │ 007 │ Nascimento  │ A-001  │ 10/03/2024 │ [👁️]  │ │   │
│  │ │                           │ │  │ │     │ Pedro Costa │ Fl. 18 │            │       │ │   │
│  │ │ ℹ️ 15 livros disponíveis   │ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │                           │ │  │ │ 012 │ Nascimento  │ A-001  │ 22/03/2024 │ [👁️]  │ │   │
│  │ │ Série (Acervo):           │ │  │ │     │ Ana Santos  │ Fl. 45 │            │       │ │   │
│  │ │ [SEDE                ▼]   │ │  │ └──────────────────────────────────────────────────┘ │   │
│  │ │                           │ │  │                                                      │   │
│  │ │ ℹ️ 3 séries disponíveis    │ │  │  « Anterior  [1] [2]  Próximo »                     │   │
│  │ │                           │ │  │                                                      │   │
│  │ │ Livro:                    │ │  │  Mostrando 1-50 de 78 resultados                     │   │
│  │ │ [A-001 (Nascimentos) ▼]   │ │  │                                                      │   │
│  │ │                           │ │  └──────────────────────────────────────────────────────┘   │
│  │ │ ℹ️ Livro com 250 folhas    │ │                                                             │
│  │ │ Status: ● Ativo           │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ─────────────────────     │ │                                                             │
│  │ │ Intervalo de Páginas:     │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ De: [1        ]           │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ Até: [100      ]          │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ℹ️ Intervalo de 100 folhas │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ─────────────────────     │ │                                                             │
│  │ │ Opções Adicionais:        │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │ ☐ Incluir livros fechados │ │                                                             │
│  │ │ ☐ Incluir todas as séries │ │                                                             │
│  │ │                           │ │                                                             │
│  │ │      [Aplicar]            │ │                                                             │
│  │ └───────────────────────────┘ │                                                             │
│  │                               │                                                             │
│  │ ► Status do Documento         │                                                             │
│  │                               │                                                             │
│  │ ► Competência                 │                                                             │
│  │                               │                                                             │
│  └───────────────────────────────┘                                                             │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Hierarquia de Seleção - Dropdown

```
┌─────────────────────────────────────────────────────────┐
│ Competência:                                            │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ [CIVIL                                          ▲] │ │
│ ├─────────────────────────────────────────────────────┤ │
│ │ ● CIVIL - Registro Civil de Pessoas Naturais       │ │
│ │ ○ NOTAS - Tabelionato de Notas                     │ │
│ │ ○ RTD - Registro de Títulos e Documentos           │ │
│ │ ○ PROTESTO - Tabelionato de Protesto               │ │
│ │ ○ IMOVEIS - Registro de Imóveis                    │ │
│ └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ Livro:                                                  │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ [A-001 (Nascimentos)                            ▲] │ │
│ ├─────────────────────────────────────────────────────┤ │
│ │ ● A-001 - Livro A-001 (Nascimentos) - 250 fls      │ │
│ │ ○ A-002 - Livro A-002 (Nascimentos) - 200 fls      │ │
│ │ ○ B-001 - Livro B-001 (Casamentos) - 180 fls       │ │
│ │ ○ B-002 - Livro B-002 (Casamentos) - 150 fls       │ │
│ │ ○ C-001 - Livro C-001 (Óbitos) - 120 fls           │ │
│ │ ○ D-001 - Livro D-001 (Proclamas) - 100 fls        │ │
│ │ ...                                                 │ │
│ │                                                     │ │
│ │ [Buscar livro: ___________________________]         │ │
│ └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

### Validação de Páginas em Tempo Real

```
┌─────────────────────────────────────┐
│ Intervalo de Páginas:               │
│                                     │
│ De: [1        ]  ✓                  │
│                                     │
│ Até: [100      ]  ✓                 │
│                                     │
│ ℹ️ Intervalo de 100 folhas          │
│ ✓ Dentro do limite do livro (250)   │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Intervalo de Páginas:               │
│                                     │
│ De: [1        ]  ✓                  │
│                                     │
│ Até: [300      ]  ⚠                 │
│                                     │
│ ⚠ Livro possui apenas 250 folhas    │
│ Ajustando automaticamente para 250   │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Intervalo de Páginas:               │
│                                     │
│ De: [100      ]  ✓                  │
│                                     │
│ Até: [1        ]  ✗                 │
│                                     │
│ ✗ Página final deve ser maior que   │
│   página inicial                    │
│                                     │
│      [Aplicar]                      │
└─────────────────────────────────────┘
```

---

## Tela 01D - Painel de Filtros com Múltiplos Filtros Ativos

### UC Relacionado
- **UC04:** Combinar Filtros
- **Ator:** Usuario Autenticado

### Layout Desktop - Múltiplos Filtros Combinados

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                               │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  ┌───────────────────────────────┐  ┌──────────────────────────────────────────────────────┐   │
│  │ FILTROS                       │  │ RESULTADOS DA BUSCA                                  │   │
│  │                               │  │                                                      │   │
│  │ Filtros Ativos: 4 [Limpar]   │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │                               │  │ │ Filtros Aplicados:                               │ │   │
│  ├───────────────────────────────┤  │ │ [📋 Nascimento ✕] [📋 Casamento ✕]              │ │   │
│  │                               │  │ │ [📅 2024 ✕] [📚 Livro A-001 ✕]                  │ │   │
│  │ ▼ Tipo de Documento           │  │ └──────────────────────────────────────────────────┘ │   │
│  │ ┌───────────────────────────┐ │  │                                                      │   │
│  │ │ ☑ Certidão de Nascimento  │ │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │ │   (523 → 45 docs)         │ │  │ │ Query Resultante (ElasticSearch):                │ │   │
│  │ │                           │ │  │ │ ────────────────────────────────────────────      │ │   │
│  │ │ ☑ Certidão de Casamento   │ │  │ │ (tipo:NASCIMENTO OR tipo:CASAMENTO)              │ │   │
│  │ │   (312 → 18 docs)         │ │  │ │ AND                                              │ │   │
│  │ │                           │ │  │ │ (data:[2024-01-01 TO 2024-12-31])                │ │   │
│  │ │ ☐ Certidão de Óbito       │ │  │ │ AND                                              │ │   │
│  │ │   (89 docs)               │ │  │ │ (livro_codigo:A-001)                             │ │   │
│  │ └───────────────────────────┘ │  │ └──────────────────────────────────────────────────┘ │   │
│  │                               │  │                                                      │   │
│  │ ▼ Data do Registro            │  │ 63 documentos encontrados            [Exportar ▼]    │   │
│  │ ┌───────────────────────────┐ │  │                                                      │   │
│  │ │ ◉ Este ano (2024)         │ │  │ ┌──────────────────────────────────────────────────┐ │   │
│  │ │   (456 → 63 docs)         │ │  │ │ Doc │ Tipo        │ Livro  │ Data       │ Ações │ │   │
│  │ └───────────────────────────┘ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │                               │  │ │ 001 │ Nascimento  │ A-001  │ 15/01/2024 │ [👁️]  │ │   │
│  │ ▼ Localização (Livro/Página)  │  │ │     │ João Silva  │ Fl. 25 │            │       │ │   │
│  │ ┌───────────────────────────┐ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ │ Livro: A-001 (Nascimentos)│ │  │ │ 005 │ Casamento   │ A-001  │ 20/02/2024 │ [👁️]  │ │   │
│  │ │   (250 → 63 docs)         │ │  │ │     │ Maria/José  │ Fl. 42 │            │       │ │   │
│  │ └───────────────────────────┘ │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │                               │  │ │ 007 │ Nascimento  │ A-001  │ 10/03/2024 │ [👁️]  │ │   │
│  │ ► Status do Documento         │  │ │     │ Pedro Costa │ Fl. 18 │            │       │ │   │
│  │                               │  │ ├─────┼─────────────┼────────┼────────────┼───────┤ │   │
│  │ ► Competência                 │  │ │ 008 │ Casamento   │ A-001  │ 12/03/2024 │ [👁️]  │ │   │
│  │                               │  │ │     │ Carlos/Ana  │ Fl. 55 │            │       │ │   │
│  │ ─────────────────────────     │  │ └──────────────────────────────────────────────────┘ │   │
│  │                               │  │                                                      │   │
│  │ 💾 Meus Presets               │  │  « Anterior  [1] [2]  Próximo »                      │   │
│  │                               │  │                                                      │   │
│  │ ★ Certidões Civil 2024        │  │  Mostrando 1-50 de 63 resultados                     │   │
│  │ ★ Escrituras do Mês           │  │                                                      │   │
│  │ ★ Pendentes Indexação         │  │  ℹ️ Refinamento aplicado com sucesso                │   │
│  │                               │  │  1.234 docs → 63 docs (95% filtrado)                 │   │
│  │ [+ Salvar Filtros Atuais]     │  │                                                      │   │
│  │                               │  └──────────────────────────────────────────────────────┘   │
│  └───────────────────────────────┘                                                             │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Indicador Visual de Refinamento

```
┌─────────────────────────────────────────────────────────┐
│ Estatísticas de Refinamento                            │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ Total inicial:           1.234 documentos              │
│                                                         │
│ Após filtro por tipo:      835 documentos  (↓ 32%)    │
│ Após filtro por data:      456 documentos  (↓ 45%)    │
│ Após filtro por livro:      63 documentos  (↓ 86%)    │
│                                                         │
│ ┌─────────────────────────────────────────────────┐    │
│ │ [████████████████████████████████████░░░░░] 95% │    │
│ │ 1.171 documentos filtrados                      │    │
│ └─────────────────────────────────────────────────┘    │
│                                                         │
│ Resultado final:            63 documentos  ✓           │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Tela 02 - Salvar e Gerenciar Presets de Filtros

### UC Relacionado
- **UC05:** Salvar Preset de Filtros
- **Ator:** Usuario Autenticado

### Modal - Salvar Preset

```
                ┌─────────────────────────────────────────────────────────┐
                │ 💾 Salvar Preset de Filtros                       [×]   │
                ├─────────────────────────────────────────────────────────┤
                │                                                         │
                │  Os seguintes filtros serão salvos:                    │
                │                                                         │
                │  ┌───────────────────────────────────────────────────┐  │
                │  │ Filtros a Salvar:                                 │  │
                │  │                                                   │  │
                │  │ 📋 Tipo de Documento:                            │  │
                │  │    • Certidão de Nascimento                      │  │
                │  │    • Certidão de Casamento                       │  │
                │  │                                                   │  │
                │  │ 📅 Data do Registro:                             │  │
                │  │    • De: 01/01/2024 até 31/12/2024              │  │
                │  │    • Campo: Data do Registro                     │  │
                │  │                                                   │  │
                │  │ 📚 Localização:                                  │  │
                │  │    • Competência: CIVIL                          │  │
                │  │    • Livro: A-001 (Nascimentos)                 │  │
                │  │                                                   │  │
                │  │ Total de documentos: 63                          │  │
                │  └───────────────────────────────────────────────────┘  │
                │                                                         │
                │  Nome do Preset: *                                     │
                │  [Certidões Civil 2024 - Livro A-001_____________]     │
                │  0 / 100 caracteres                                    │
                │                                                         │
                │  Descrição (opcional):                                 │
                │  [Busca de certidões de nascimento e casamento do___]  │
                │  [livro A-001 para o ano de 2024___________________]  │
                │  45 / 500 caracteres                                   │
                │                                                         │
                │  ┌───────────────────────────────────────────────────┐  │
                │  │ Opções de Compartilhamento:                       │  │
                │  │                                                   │  │
                │  │ ◉ Privado (apenas eu)                            │  │
                │  │ ○ Compartilhar com minha equipe                  │  │
                │  │ ○ Compartilhar com todo o cartório               │  │
                │  │                                                   │  │
                │  │ ☑ Definir como preset padrão                     │  │
                │  │ ☐ Notificar quando resultados mudarem            │  │
                │  └───────────────────────────────────────────────────┘  │
                │                                                         │
                ├─────────────────────────────────────────────────────────┤
                │                                                         │
                │           [Cancelar]              [Salvar Preset]       │
                │                                                         │
                └─────────────────────────────────────────────────────────┘
```

### Layout Desktop - Menu de Presets Expandido

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                               │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                 │
│  Breadcrumb: Home > Busca e Recuperação > Gerenciar Presets                                     │
│                                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────────────────────┐   │
│  │ 💾 Meus Presets de Filtros                                               [+ Novo Preset] │   │
│  ├─────────────────────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                                         │   │
│  │ [Buscar preset: ________________________________]  [Ordenar: Recentes ▼]               │   │
│  │                                                                                         │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────────────────┐ │   │
│  │ │ ★ Certidões Civil 2024 - Livro A-001                           [Aplicar] [✏️] [🗑️]  │ │   │
│  │ ├─────────────────────────────────────────────────────────────────────────────────────┤ │   │
│  │ │ Criado em: 25/11/2024 14:30                             Última aplicação: Hoje      │ │   │
│  │ │                                                                                     │ │   │
│  │ │ Filtros: Tipo (Nascimento, Casamento) • Data (2024) • Livro (A-001)               │ │   │
│  │ │ Resultados: 63 documentos                                                          │ │   │
│  │ │                                                                                     │ │   │
│  │ │ 🔒 Privado • ⭐ Preset Padrão                                                      │ │   │
│  │ └─────────────────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                                         │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────────────────┐ │   │
│  │ │ ★ Escrituras do Mês                                            [Aplicar] [✏️] [🗑️]  │ │   │
│  │ ├─────────────────────────────────────────────────────────────────────────────────────┤ │   │
│  │ │ Criado em: 20/11/2024 09:15                          Última aplicação: 28/11/2024   │ │   │
│  │ │                                                                                     │ │   │
│  │ │ Filtros: Tipo (Escritura) • Data (Último mês) • Competência (NOTAS)               │ │   │
│  │ │ Resultados: 145 documentos                                                         │ │   │
│  │ │                                                                                     │ │   │
│  │ │ 🔒 Privado                                                                         │ │   │
│  │ └─────────────────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                                         │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────────────────┐ │   │
│  │ │ ★ Pendentes de Indexação                                       [Aplicar] [✏️] [🗑️]  │ │   │
│  │ ├─────────────────────────────────────────────────────────────────────────────────────┤ │   │
│  │ │ Criado em: 15/11/2024 16:00                          Última aplicação: 27/11/2024   │ │   │
│  │ │                                                                                     │ │   │
│  │ │ Filtros: Status (Pendente Indexação) • Data (Última semana)                       │ │   │
│  │ │ Resultados: 23 documentos                                                          │ │   │
│  │ │                                                                                     │ │   │
│  │ │ 🔒 Privado • 🔔 Notificações ativas                                                │ │   │
│  │ └─────────────────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                                         │   │
│  │ ─────────────────────────────────────────────────────────────────────────────────────   │   │
│  │                                                                                         │   │
│  │ 👥 Presets Compartilhados com Minha Equipe                                             │   │
│  │                                                                                         │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────────────────┐ │   │
│  │ │ 👥 Buscas Diárias - Admin                                      [Aplicar] [👁️]       │ │   │
│  │ ├─────────────────────────────────────────────────────────────────────────────────────┤ │   │
│  │ │ Compartilhado por: João Silva (Admin)               Última aplicação: Ontem         │ │   │
│  │ │                                                                                     │ │   │
│  │ │ Filtros: Status (Ativo) • Data (Hoje)                                             │ │   │
│  │ │ Resultados: 12 documentos                                                          │ │   │
│  │ │                                                                                     │ │   │
│  │ │ 👥 Compartilhado com Equipe                                                        │ │   │
│  │ └─────────────────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                                         │   │
│  │ ┌─────────────────────────────────────────────────────────────────────────────────────┐ │   │
│  │ │ 👥 Verificação Semanal                                         [Aplicar] [👁️]       │ │   │
│  │ ├─────────────────────────────────────────────────────────────────────────────────────┤ │   │
│  │ │ Compartilhado por: Maria Santos (Supervisor)        Última aplicação: Hoje          │ │   │
│  │ │                                                                                     │ │   │
│  │ │ Filtros: Data (Última semana) • Competência (Todas)                               │ │   │
│  │ │ Resultados: 234 documentos                                                         │ │   │
│  │ │                                                                                     │ │   │
│  │ │ 👥 Compartilhado com Equipe                                                        │ │   │
│  │ └─────────────────────────────────────────────────────────────────────────────────────┘ │   │
│  │                                                                                         │   │
│  │                                                                                         │   │
│  │  « Anterior  [1] [2] [3]  Próximo »                    Mostrando 5 presets             │   │
│  │                                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile - Lista de Presets

```
┌─────────────────────────────────┐
│ Meus Presets                    │
├─────────────────────────────────┤
│                                 │
│ [Buscar: _____________]         │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Certidões Civil 2024      │ │
│ │ Livro A-001                 │ │
│ │                             │ │
│ │ 63 docs • Hoje              │ │
│ │                             │ │
│ │ [Aplicar]        [✏️] [🗑️]  │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Escrituras do Mês         │ │
│ │                             │ │
│ │ 145 docs • 28/11/2024       │ │
│ │                             │ │
│ │ [Aplicar]        [✏️] [🗑️]  │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Pendentes Indexação       │ │
│ │                             │ │
│ │ 23 docs • 27/11/2024 🔔     │ │
│ │                             │ │
│ │ [Aplicar]        [✏️] [🗑️]  │ │
│ └─────────────────────────────┘ │
│                                 │
│ ───────────────────────────     │
│                                 │
│ 👥 Presets Compartilhados       │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 👥 Buscas Diárias - Admin   │ │
│ │                             │ │
│ │ 12 docs • Ontem             │ │
│ │                             │ │
│ │ [Aplicar]            [👁️]   │ │
│ └─────────────────────────────┘ │
│                                 │
│      [+ Novo Preset]            │
│                                 │
└─────────────────────────────────┘
```

### Modal - Editar Preset

```
                ┌─────────────────────────────────────────────────────────┐
                │ ✏️ Editar Preset                                  [×]   │
                ├─────────────────────────────────────────────────────────┤
                │                                                         │
                │  Nome do Preset: *                                     │
                │  [Certidões Civil 2024 - Livro A-001_____________]     │
                │  37 / 100 caracteres                                   │
                │                                                         │
                │  Descrição:                                            │
                │  [Busca de certidões de nascimento e casamento do___]  │
                │  [livro A-001 para o ano de 2024___________________]  │
                │  45 / 500 caracteres                                   │
                │                                                         │
                │  ┌───────────────────────────────────────────────────┐  │
                │  │ Filtros Salvos:                                   │  │
                │  │                                                   │  │
                │  │ [📋 Nascimento ✕] [📋 Casamento ✕]              │  │
                │  │ [📅 2024 ✕] [📚 A-001 ✕]                        │  │
                │  │                                                   │  │
                │  │ [Editar Filtros]                                 │  │
                │  └───────────────────────────────────────────────────┘  │
                │                                                         │
                │  Opções:                                               │
                │  ◉ Privado                                             │
                │  ○ Compartilhar com equipe                             │
                │                                                         │
                │  ☑ Preset padrão                                       │
                │  ☐ Notificar mudanças                                  │
                │                                                         │
                ├─────────────────────────────────────────────────────────┤
                │                                                         │
                │           [Cancelar]              [Salvar Alterações]  │
                │                                                         │
                └─────────────────────────────────────────────────────────┘
```

### Modal - Deletar Preset

```
                ┌─────────────────────────────────────┐
                │ Excluir Preset                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja excluir     │
                │  este preset?                       │
                │                                     │
                │  • Nome: Certidões Civil 2024       │
                │  • Criado em: 25/11/2024            │
                │  • Aplicado 15 vezes                │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser   │    │
                │  │    desfeita!                │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Confirmações e Mensagens

### Sucesso - Preset Salvo

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Preset salvo com sucesso!          │
                │                                     │
                │  Nome: Certidões Civil 2024         │
                │  Filtros: 4 ativos                  │
                │  Resultados: 63 documentos          │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │    [Aplicar Agora]        [OK]      │
                │                                     │
                └─────────────────────────────────────┘
```

### Sucesso - Preset Aplicado

```
                ┌─────────────────────────────────────┐
                │ Preset Aplicado!              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Filtros aplicados:                 │
                │                                     │
                │  • 4 filtros ativos                 │
                │  • 63 documentos encontrados        │
                │                                     │
                │  Redirecionando para resultados...  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro - Nome Duplicado

```
                ┌─────────────────────────────────────┐
                │ Erro ao Salvar                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível salvar o preset.  │
                │                                     │
                │  Erro: Você já possui um preset     │
                │  com este nome.                     │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Sugestões:                  │    │
                │  │ • Certidões Civil 2024 (2)  │    │
                │  │ • Certidões A-001 2024      │    │
                │  │ • Civil 2024 - A-001        │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Cancelar]    [Escolher Outro Nome]│
                │                                     │
                └─────────────────────────────────────┘
```

### Aviso - Filtros Muito Restritivos

```
                ┌─────────────────────────────────────┐
                │ Poucos Resultados                [×] │
                ├─────────────────────────────────────┤
                │                                     │
                │           ⚠️                        │
                │                                     │
                │  Os filtros aplicados são muito     │
                │  restritivos.                       │
                │                                     │
                │  Apenas 3 documentos encontrados.   │
                │                                     │
                │  Deseja relaxar os filtros?         │
                │                                     │
                │  Sugestões:                         │
                │  • Ampliar período de datas         │
                │  • Remover filtro de livro          │
                │  • Adicionar mais tipos             │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Manter]  [Ajustar]  [Limpar Tudo] │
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
│                                  │ ✓ Filtro       │ │
│                                  │   aplicado!    │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Filtro aplicado│ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Filtro Aplicado:
┌─────────────────────────┐
│ ✓ Filtro aplicado       │
│ 234 documentos          │
│ [×]                     │
└─────────────────────────┘

Sucesso - Preset Salvo:
┌─────────────────────────┐
│ ✓ Preset salvo!         │
│ Certidões Civil 2024    │
│ [×]                     │
└─────────────────────────┘

Aviso - Filtro Removido:
┌─────────────────────────┐
│ ⚠ Filtro removido       │
│ Resultados atualizados  │
│ [×]                     │
└─────────────────────────┘

Informação - Preset Aplicado:
┌─────────────────────────┐
│ ℹ️ Preset aplicado       │
│ 4 filtros ativos        │
│ [×]                     │
└─────────────────────────┘

Erro - Falha ao Aplicar:
┌─────────────────────────┐
│ ✗ Erro ao aplicar       │
│ Tente novamente         │
│ [×]                     │
└─────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Busca e Recuperação > Busca Avançada
Home > Busca e Recuperação > Gerenciar Presets
```

### Paginação
```
« Anterior  [1] [2] [3] ... [25]  Próximo »

Mostrando 1-50 de 1.234 resultados
```

### Tabs (Abas)
```
[● Filtros] [Presets] [Histórico]
────────────────────────────────────
Conteúdo da aba ativa...
```

### Tags de Filtros Ativos
```
[📋 Nascimento ✕] [📋 Casamento ✕] [📅 2024 ✕] [📚 A-001 ✕]
```

### Accordion - Filtros
```
┌─────────────────────────────────┐
│ ► Tipo de Documento            │
├─────────────────────────────────┤
│ ▼ Data do Registro             │
│                                 │
│   ◉ Este ano (2024)            │
│   ○ Ano anterior               │
│   ○ Personalizado              │
│                                 │
├─────────────────────────────────┤
│ ► Localização (Livro/Página)   │
└─────────────────────────────────┘
```

### Cards de Preset
```
┌──────────────────────────────────────────────┐
│  ★ Certidões Civil 2024 - Livro A-001       │
├──────────────────────────────────────────────┤
│  Criado: 25/11/2024      Aplicado: Hoje     │
│                                              │
│  Filtros: 4 ativos • 63 documentos          │
│                                              │
│  🔒 Privado • ⭐ Preset Padrão              │
│                                              │
│  [Aplicar]              [✏️] [🗑️]           │
└──────────────────────────────────────────────┘
```

### Progress Bar - Refinamento
```
Refinando resultados: [████████████████░░░░] 80%

1.234 docs → 234 docs → 63 docs

[✓ Tipo] [✓ Data] [⏳ Livro] [○ Status]
```

### Timeline de Filtros Aplicados
```
  ●───────────────────────────────────────
  │ 14:30:15 - Filtro por tipo aplicado
  │ Nascimento, Casamento → 835 docs
  │
  ●───────────────────────────────────────
  │ 14:30:22 - Filtro por data aplicado
  │ 2024 → 456 docs
  │
  ●───────────────────────────────────────
  │ 14:30:30 - Filtro por livro aplicado
  │ A-001 → 63 docs
  │
  ○───────────────────────────────────────
  │ 14:30:45 - Preset salvo
  │ Nome: Certidões Civil 2024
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

#### Desktop - Painel Lateral
```
┌─────────────┬──────────────────────┐
│   FILTROS   │    RESULTADOS        │
│             │                      │
│   [Tipos]   │  [Doc 1]             │
│   [Datas]   │  [Doc 2]             │
│   [Livros]  │  [Doc 3]             │
│             │                      │
└─────────────┴──────────────────────┘
```

#### Tablet - Painel Colapsável
```
┌────────────────────────────────────┐
│ [☰ Filtros (4)] [★ Presets]       │
├────────────────────────────────────┤
│                                    │
│  RESULTADOS                        │
│                                    │
│  [Doc 1]                           │
│  [Doc 2]                           │
│  [Doc 3]                           │
│                                    │
└────────────────────────────────────┘
```

#### Mobile - Filtros em Modal
```
┌─────────────────────────────────┐
│ [☰ Filtros]  [★ Presets]        │
├─────────────────────────────────┤
│                                 │
│ 234 resultados                  │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ [Doc 1]                     │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ [Doc 2]                     │ │
│ └─────────────────────────────┘ │
│                                 │
└─────────────────────────────────┘

Modal de Filtros (quando aberto):
┌─────────────────────────────────┐
│ Filtros                    [×]  │
├─────────────────────────────────┤
│                                 │
│ ► Tipo de Documento             │
│ ▼ Data do Registro              │
│   ◉ Este ano (2024)             │
│ ► Localização                   │
│                                 │
│ ─────────────────────────────   │
│                                 │
│ [Limpar]         [Aplicar (4)]  │
│                                 │
└─────────────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre filtros
Shift+Tab : Volta filtro anterior
Enter     : Aplica filtro/abre dropdown
Esc       : Fecha modal/dropdown
Setas     : Navega em checkboxes/radios
Space     : Marca checkbox/radio
/         : Foco no campo de busca
```

### Indicadores de Foco

```
Filtro sem foco:  ☐ Nascimento
Filtro com foco:  ☐ Nascimento  (com borda destacada)

Botão sem foco:   [Aplicar]
Botão com foco:   [Aplicar]     (com borda destacada)
```

### ARIA Labels

```html
<button aria-label="Aplicar filtros selecionados">Aplicar</button>
<checkbox aria-label="Filtrar por Certidão de Nascimento (523 documentos)">
<input aria-label="Data inicial do período" type="date">
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React (já utilizado pelo Fuse)
- **UI Library:** Material-UI (integrado ao Fuse)
- **Ícones:** Material Icons
- **Date Picker:** Material-UI DatePicker
- **State Management:** Redux ou Context API
- **Backend:** ElasticSearch para filtros avançados

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta do Fuse Template
- **Tipografia:** Roboto (padrão do Material-UI)
- **Animações:** Transições suaves (200-300ms)

### Performance
- **Debounce:** 300ms em filtros de texto
- **Lazy Loading:** Resultados paginados
- **Cache:** Armazenar últimos presets aplicados
- **Indexação:** ElasticSearch para buscas rápidas

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Contagem dinâmica de resultados
- [x] Indicadores visuais de refinamento
- [x] Histórico de filtros aplicados
- [x] Presets salvos e compartilháveis

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial com wireframes completos |
