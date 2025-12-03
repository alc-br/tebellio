# Wireframes - RF030

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF030 - Busca Unificada (Google-like)]
**UC Relacionado:** [UC-RF030]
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
⭐ Favorito
📄 Documento
📋 Lista
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Busca Inicial]
         │
         ├─→ [Digite termo] ──→ [Tela 02 - Sugestões]
         │                               │
         │                               └─→ [Seleciona/Enter] ──→ [Tela 03 - Resultados]
         │                                                                   │
         ├──────────────────────────────────────────────────────────────────┘
         │
         └─→ [★ Favoritos] ──→ [Tela 04 - Buscas Favoritas]
                                         │
                                         └─→ [Executa] ──→ [Tela 03 - Resultados]
```

---

## Tela 01 - Busca Inicial (Tela Principal)

### UC Relacionado
- **UC01:** Realizar Busca Simples
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca                                              │
│                                                                         │
│                                                                         │
│                                                                         │
│                        GED Notarial - Busca                            │
│                                                                         │
│            ┌───────────────────────────────────────────────┐            │
│            │                                            🔍│            │
│            │ Digite sua busca...                          │            │
│            └───────────────────────────────────────────────┘            │
│                                                                         │
│            Buscar em: ◉ Todos  ○ Atos  ○ Documentos  ○ Pessoas        │
│                                                                         │
│            ┌───────────────────────────────────────────────┐            │
│            │ 💡 Dicas de Busca:                           │            │
│            │                                               │            │
│            │  • Use aspas para busca exata: "joao silva"  │            │
│            │  • Use AND, OR, NOT para operadores lógicos   │            │
│            │  • Use campo:valor para buscar em campos     │            │
│            │    Exemplo: nome:joao tipo:NASCIMENTO        │            │
│            │  • Use * para busca parcial: joa*            │            │
│            │  • Use ~ para busca aproximada: joao~        │            │
│            │                                               │            │
│            │  [Ver Mais Dicas]                            │            │
│            └───────────────────────────────────────────────┘            │
│                                                                         │
│            ┌───────────────────────────────────────────────┐            │
│            │ ⭐ Buscas Favoritas (3)                      │            │
│            │                                               │            │
│            │  ► Nascimentos Joao 2024      15 resultados   │            │
│            │  ► Escrituras Dezembro        8 resultados    │            │
│            │  ► Casamentos Pendentes       3 resultados    │            │
│            │                                               │            │
│            │  [Gerenciar Favoritas]                       │            │
│            └───────────────────────────────────────────────┘            │
│                                                                         │
│            ┌───────────────────────────────────────────────┐            │
│            │ 📋 Buscas Recentes                           │            │
│            │                                               │            │
│            │  🔍 joao da silva                            │            │
│            │  🔍 escritura 2024                           │            │
│            │  🔍 nome:maria tipo:CASAMENTO                │            │
│            │                                               │            │
│            │  [Limpar Histórico]                          │            │
│            └───────────────────────────────────────────────┘            │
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
│   GED Notarial - Busca    │
│                           │
│ ┌───────────────────────┐ │
│ │                    🔍│ │
│ │ Digite...             │ │
│ └───────────────────────┘ │
│                           │
│ Buscar em:                │
│ ◉ Todos                   │
│ ○ Atos                    │
│ ○ Documentos              │
│ ○ Pessoas                 │
│                           │
│ ┌───────────────────────┐ │
│ │ 💡 Dicas de Busca    │ │
│ │                       │ │
│ │ • Aspas: "termo"     │ │
│ │ • AND, OR, NOT       │ │
│ │ • campo:valor        │ │
│ │                       │ │
│ │ [Ver Mais]           │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ⭐ Favoritas (3)     │ │
│ │                       │ │
│ │ ► Nascimentos 2024   │ │
│ │ ► Escrituras Dez     │ │
│ │                       │ │
│ │ [Gerenciar]          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 📋 Recentes          │ │
│ │                       │ │
│ │ 🔍 joao da silva     │ │
│ │ 🔍 escritura 2024    │ │
│ │                       │ │
│ │ [Limpar]             │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Vazio (Sem Busca)
```
┌─────────────────────────────────┐
│                                 │
│      🔍                         │
│   Comece uma nova busca         │
│                                 │
│   Digite um termo acima         │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Busca com Sugestões (Autocomplete)

### UC Relacionado
- **UC03:** Busca com Sugestões
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca                                              │
│                                                                         │
│                                                                         │
│                        GED Notarial - Busca                            │
│                                                                         │
│            ┌───────────────────────────────────────────────┐            │
│            │ joa                                        🔍│            │
│            ├───────────────────────────────────────────────┤            │
│            │ 📋 Sugestões:                                │            │
│            │    joao da silva santos                      │            │
│            │    joao carlos pereira                       │            │
│            │    joao pedro oliveira                       │            │
│            │    joana maria souza                         │            │
│            │                                               │            │
│            │ 📄 Documentos Recentes:                      │            │
│            │    Certidão #12345 - Joao Silva              │            │
│            │    Escritura #67890 - Joao Pereira           │            │
│            │    Nascimento #11111 - Joao Carlos           │            │
│            │                                               │            │
│            │ 🔍 Buscas Anteriores:                        │            │
│            │    joao silva nascimento 2024                │            │
│            │    joao AND tipo:ESCRITURA                   │            │
│            └───────────────────────────────────────────────┘            │
│                                                                         │
│            Buscar em: ◉ Todos  ○ Atos  ○ Documentos  ○ Pessoas        │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│   GED Notarial - Busca    │
│                           │
│ ┌───────────────────────┐ │
│ │ joa                🔍│ │
│ ├───────────────────────┤ │
│ │ 📋 Sugestões:        │ │
│ │  joao da silva       │ │
│ │  joao carlos         │ │
│ │  joao pedro          │ │
│ │                       │ │
│ │ 📄 Recentes:         │ │
│ │  Cert. #12345        │ │
│ │  Escr. #67890        │ │
│ │                       │ │
│ │ 🔍 Buscas:           │ │
│ │  joao silva 2024     │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading Sugestões
```
┌─────────────────────────────────┐
│ joa                          🔍│
├─────────────────────────────────┤
│                                 │
│   ⏳ Buscando sugestões...      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sem Sugestões
```
┌─────────────────────────────────┐
│ xyz123                       🔍│
├─────────────────────────────────┤
│                                 │
│   Nenhuma sugestão encontrada   │
│                                 │
│   Pressione Enter para buscar   │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 03 - Resultados da Busca

### UC Relacionado
- **UC01:** Realizar Busca Simples
- **UC02:** Busca por Operadores
- **UC04:** Exibir Resultados
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca > Resultados                                 │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ joao da silva                                                  🔍│ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  Buscar em: ◉ Todos  ○ Atos  ○ Documentos  ○ Pessoas    [⭐ Salvar]   │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ Filtros Avançados                                          [▼]   │ │
│  ├───────────────────────────────────────────────────────────────────┤ │
│  │                                                                   │ │
│  │  Tipo: [Todos       ▼]  Data: [________] a [________]           │ │
│  │  Livro: [Todos     ▼]  Competência: [Todas     ▼]               │ │
│  │                                                                   │ │
│  │  [Limpar Filtros]                           [Aplicar Filtros]    │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  Resultados: 1.234 encontrados em 0.23s                                │
│                                                                         │
│  Ordenar: [Relevância      ▼]  Exibir: [20 por página ▼]              │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Certidão de Nascimento #12345                Relevância: 98% │ │
│  │ Livro: A-001, Páginas: 15-16             Data: 15/01/2024        │ │
│  │ Competência: Registro Civil                                       │ │
│  │                                                                   │ │
│  │ ...nasceu **Joao da Silva** Santos, filho de Jose **da Silva**   │ │
│  │ Pereira e de Maria Santos **Silva**, nascido em...               │ │
│  │                                                                   │ │
│  │ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar]     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Escritura de Compra e Venda #67890           Relevância: 85% │ │
│  │ Livro: N-002, Páginas: 45                Data: 20/03/2024        │ │
│  │ Competência: Notas                                                │ │
│  │                                                                   │ │
│  │ ...vendedor **Joao da Silva** Pereira, CPF 123.456.789-00,       │ │
│  │ residente na Rua **Silva** Santos, 123...                        │ │
│  │                                                                   │ │
│  │ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar]     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Certidão de Casamento #45678                 Relevância: 82% │ │
│  │ Livro: B-003, Páginas: 78-79             Data: 10/05/2024        │ │
│  │ Competência: Registro Civil                                       │ │
│  │                                                                   │ │
│  │ ...contraíram matrimônio **Joao da Silva** Santos e Ana Maria    │ │
│  │ Costa, conforme habilitação prévia...                            │ │
│  │                                                                   │ │
│  │ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar]     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Procuração #98765                            Relevância: 75% │ │
│  │ Livro: N-005, Páginas: 120               Data: 02/07/2024        │ │
│  │ Competência: Notas                                                │ │
│  │                                                                   │ │
│  │ ...outorgante **Joao da Silva** Santos, portador do RG           │ │
│  │ 12.345.678-X, nomeia como procurador...                          │ │
│  │                                                                   │ │
│  │ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar]     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Testamento #22334                            Relevância: 68% │ │
│  │ Livro: N-007, Páginas: 234-235           Data: 15/09/2024        │ │
│  │ Competência: Notas                                                │ │
│  │                                                                   │ │
│  │ ...testador **Joao da Silva** Santos, em pleno gozo de suas      │ │
│  │ faculdades mentais, declara...                                   │ │
│  │                                                                   │ │
│  │ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar]     │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  [◀ Anterior]  Página 1 de 62  [Próxima ▶]                            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ ┌───────────────────────┐ │
│ │ joao da silva      🔍│ │
│ └───────────────────────┘ │
│                           │
│ ◉ Todos ○ Atos          │
│                           │
│ [Filtros ▼]    [⭐]       │
│                           │
│ 1.234 resultados (0.23s)  │
│                           │
│ Ordenar: [Relevância ▼]  │
│                           │
│ ┌───────────────────────┐ │
│ │ 📄 Certidão #12345   │ │
│ │ Nascimento           │ │
│ │ Relevância: 98%      │ │
│ │ Data: 15/01/2024     │ │
│ │                       │ │
│ │ ...nasceu **Joao da  │ │
│ │ Silva** Santos...    │ │
│ │                       │ │
│ │ [Ver] [Baixar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 📄 Escritura #67890  │ │
│ │ Compra e Venda       │ │
│ │ Relevância: 85%      │ │
│ │ Data: 20/03/2024     │ │
│ │                       │ │
│ │ ...vendedor **Joao   │ │
│ │ da Silva**...        │ │
│ │                       │ │
│ │ [Ver] [Baixar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 📄 Casamento #45678  │ │
│ │ Relevância: 82%      │ │
│ │ Data: 10/05/2024     │ │
│ │                       │ │
│ │ ...contraíram        │ │
│ │ **Joao da Silva**... │ │
│ │                       │ │
│ │ [Ver] [Baixar]       │ │
│ └───────────────────────┘ │
│                           │
│   [◀]  1 de 62  [▶]      │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading Resultados
```
┌─────────────────────────────────┐
│                                 │
│      ⏳ Buscando...             │
│                                 │
│   [████████░░░░] 65%            │
│                                 │
│   Processando 1.234 documentos  │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Nenhum Resultado
```
┌─────────────────────────────────────────┐
│                                         │
│      🔍                                 │
│   Nenhum resultado encontrado           │
│                                         │
│   Busca: "joao xyz abc"                 │
│                                         │
│   Sugestões:                            │
│   • Verifique a ortografia              │
│   • Use termos mais genéricos           │
│   • Tente operadores diferentes         │
│   • Remova filtros aplicados            │
│                                         │
│   Você quis dizer:                      │
│   • joao da silva abc                   │
│   • joao xyz                            │
│                                         │
│   [Tentar Novamente] [Limpar Busca]     │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro na Busca
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao processar busca     │
│                                 │
│   Não foi possível completar    │
│   a operação.                   │
│                                 │
│   Erro: Timeout na consulta     │
│   (excedeu 30 segundos)         │
│                                 │
│   [Tentar Novamente]            │
│   [Simplificar Busca]           │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Muitos Resultados
```
┌─────────────────────────────────────────┐
│   ⚠ Muitos Resultados Encontrados       │
│                                         │
│   Foram encontrados mais de 10.000      │
│   resultados para sua busca.            │
│                                         │
│   Recomendamos refinar usando:          │
│   • Filtros de data                     │
│   • Filtros de tipo                     │
│   • Termos mais específicos             │
│   • Operadores AND                      │
│                                         │
│   [Aplicar Filtros]  [Ver Mesmo Assim]  │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Gerenciar Buscas Favoritas

### UC Relacionado
- **UC05:** Salvar Busca Favorita
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca > Buscas Favoritas                           │
│                                                       [+ Nova Favorita] │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ Minhas Buscas Favoritas                                          │ │
│  ├───────────────────────────────────────────────────────────────────┤ │
│  │                                                                   │ │
│  │  Total: 3 buscas salvas                                          │ │
│  │                                                                   │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ ⭐ Nascimentos Joao 2024                                         │ │
│  │                                                                   │ │
│  │ Query: joao AND tipo:NASCIMENTO AND data:[2024 TO *]             │ │
│  │ Escopo: Todos os documentos                                       │ │
│  │                                                                   │ │
│  │ Última execução: 30/11/2025 às 14:30                            │ │
│  │ Resultados atuais: 15 documentos                                 │ │
│  │ Notificações: ☑ Ativas (Diária)                                  │ │
│  │                                                                   │ │
│  │ [▶ Executar]  [✏️ Editar]  [🗑️ Excluir]  [🔔 Notificações]        │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ ⭐ Escrituras Dezembro                                           │ │
│  │                                                                   │ │
│  │ Query: tipo:ESCRITURA AND data:[2024-12-01 TO 2024-12-31]        │ │
│  │ Escopo: Competência Notas                                         │ │
│  │                                                                   │ │
│  │ Última execução: 29/11/2025 às 10:15                            │ │
│  │ Resultados atuais: 8 documentos                                  │ │
│  │ Notificações: ☐ Inativas                                         │ │
│  │                                                                   │ │
│  │ [▶ Executar]  [✏️ Editar]  [🗑️ Excluir]  [🔔 Notificações]        │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ ⭐ Casamentos Pendentes                                          │ │
│  │                                                                   │ │
│  │ Query: tipo:CASAMENTO AND status:PENDENTE                        │ │
│  │ Escopo: Registro Civil                                            │ │
│  │                                                                   │ │
│  │ Última execução: 28/11/2025 às 16:45                            │ │
│  │ Resultados atuais: 3 documentos                                  │ │
│  │ Notificações: ☑ Ativas (Semanal)                                 │ │
│  │                                                                   │ │
│  │ [▶ Executar]  [✏️ Editar]  [🗑️ Excluir]  [🔔 Notificações]        │ │
│  └───────────────────────────────────────────────────────────────────┘ │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Buscas Favoritas          │
│                [+ Nova]   │
│                           │
│ ┌───────────────────────┐ │
│ │ ⭐ Nascimentos 2024  │ │
│ │                       │ │
│ │ Query:                │ │
│ │ joao AND tipo:        │ │
│ │ NASCIMENTO...         │ │
│ │                       │ │
│ │ Resultados: 15        │ │
│ │ Notif: ☑ Diária      │ │
│ │                       │ │
│ │ [▶] [✏️] [🗑️] [🔔]     │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ⭐ Escrituras Dez    │ │
│ │                       │ │
│ │ Query:                │ │
│ │ tipo:ESCRITURA...     │ │
│ │                       │ │
│ │ Resultados: 8         │ │
│ │ Notif: ☐ Inativa     │ │
│ │                       │ │
│ │ [▶] [✏️] [🗑️] [🔔]     │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ⭐ Casamentos Pend   │ │
│ │                       │ │
│ │ Query:                │ │
│ │ tipo:CASAMENTO...     │ │
│ │                       │ │
│ │ Resultados: 3         │ │
│ │ Notif: ☑ Semanal     │ │
│ │                       │ │
│ │ [▶] [✏️] [🗑️] [🔔]     │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Vazio (Sem Favoritas)
```
┌─────────────────────────────────┐
│                                 │
│      ⭐                         │
│   Nenhuma busca favorita        │
│                                 │
│   Salve suas buscas frequentes  │
│   para acesso rápido            │
│                                 │
│   [+ Criar Primeira Favorita]   │
│                                 │
└─────────────────────────────────┘
```

---

## Modal - Salvar Busca Favorita

### Interface

```
                ┌─────────────────────────────────────────────┐
                │ Salvar Busca Favorita                 [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Query:                                     │
                │  joao AND tipo:NASCIMENTO AND               │
                │  data:[2024 TO *]                           │
                │                                             │
                │  Nome da Busca: *                           │
                │  [_________________________________]         │
                │  Ex: Nascimentos Joao 2024                  │
                │                                             │
                │  Descrição (opcional):                      │
                │  [_________________________________]         │
                │  [_________________________________]         │
                │                                             │
                │  Escopo:                                    │
                │  [Todos os documentos          ▼]           │
                │                                             │
                │  Notificações:                              │
                │  ☑ Receber quando houver novos resultados   │
                │                                             │
                │  Frequência:                                │
                │  ◉ Diária  ○ Semanal  ○ Mensal              │
                │                                             │
                │  ┌───────────────────────────────────┐      │
                │  │ ℹ️ Informação                     │      │
                │  │                                   │      │
                │  │ Você receberá notificações por    │      │
                │  │ email sempre que novos documentos │      │
                │  │ corresponderem a esta busca.      │      │
                │  └───────────────────────────────────┘      │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │         [Cancelar]         [Salvar]         │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Editar Busca Favorita

### Interface

```
                ┌─────────────────────────────────────────────┐
                │ Editar Busca Favorita                 [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Query:                                     │
                │  [_________________________________]         │
                │  joao AND tipo:NASCIMENTO AND               │
                │  data:[2024 TO *]                           │
                │                                             │
                │  Nome da Busca: *                           │
                │  [Nascimentos Joao 2024           ]         │
                │                                             │
                │  Descrição (opcional):                      │
                │  [Certidões de nascimento do Joao ]         │
                │  [emitidas em 2024 ou posterior     ]       │
                │                                             │
                │  Escopo:                                    │
                │  [Registro Civil               ▼]           │
                │                                             │
                │  Notificações:                              │
                │  ☑ Receber quando houver novos resultados   │
                │                                             │
                │  Frequência:                                │
                │  ◉ Diária  ○ Semanal  ○ Mensal              │
                │                                             │
                │  Última execução: 30/11/2025 às 14:30       │
                │  Resultados atuais: 15 documentos           │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │         [Cancelar]         [Salvar]         │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Excluir Busca Favorita

### Interface

```
                ┌─────────────────────────────────────┐
                │ Excluir Busca Favorita        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja excluir:    │
                │                                     │
                │  • Nome: Nascimentos Joao 2024      │
                │  • Query: joao AND tipo:NASCIMENTO  │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser   │    │
                │  │    desfeita!                │    │
                │  │                             │    │
                │  │ Notificações configuradas   │    │
                │  │ também serão removidas.     │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Configurar Notificações

### Interface

```
                ┌─────────────────────────────────────────────┐
                │ Configurar Notificações               [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Busca: Nascimentos Joao 2024               │
                │                                             │
                │  Status:                                    │
                │  ◉ Ativas  ○ Inativas                       │
                │                                             │
                │  Frequência:                                │
                │  ◉ Diária  ○ Semanal  ○ Mensal              │
                │                                             │
                │  Horário de Envio:                          │
                │  [09:00    ▼]                               │
                │                                             │
                │  Email de Destino:                          │
                │  [usuario@cartorio.com.br         ]         │
                │  ☑ Usar email do perfil                     │
                │                                             │
                │  Condições:                                 │
                │  ☑ Notificar apenas quando houver novos     │
                │  ☐ Notificar mesmo sem novos resultados     │
                │                                             │
                │  ┌───────────────────────────────────┐      │
                │  │ 💡 Dica                           │      │
                │  │                                   │      │
                │  │ Você receberá um email resumido   │      │
                │  │ com os novos documentos que       │      │
                │  │ correspondem a esta busca.        │      │
                │  └───────────────────────────────────┘      │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │         [Cancelar]         [Salvar]         │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Busca Avançada (Operadores)

### Interface

```
                ┌─────────────────────────────────────────────────────┐
                │ Busca Avançada                                [×]   │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │  Query Builder:                                     │
                │                                                     │
                │  ┌─────────────────────────────────────────────┐    │
                │  │ [Nome           ▼]                          │    │
                │  │ [contém         ▼]                          │    │
                │  │ [joao                                    ]  │    │
                │  │                              [× Remover]    │    │
                │  └─────────────────────────────────────────────┘    │
                │                                                     │
                │  ┌─────────────────────────────────────────────┐    │
                │  │ [AND ▼]                                     │    │
                │  │ [Tipo           ▼]                          │    │
                │  │ [é igual a      ▼]                          │    │
                │  │ [NASCIMENTO     ▼]                          │    │
                │  │                              [× Remover]    │    │
                │  └─────────────────────────────────────────────┘    │
                │                                                     │
                │  ┌─────────────────────────────────────────────┐    │
                │  │ [AND ▼]                                     │    │
                │  │ [Data           ▼]                          │    │
                │  │ [entre          ▼]                          │    │
                │  │ [01/01/2024] e [31/12/2024]                │    │
                │  │                              [× Remover]    │    │
                │  └─────────────────────────────────────────────┘    │
                │                                                     │
                │  [+ Adicionar Condição]                             │
                │                                                     │
                │  Query Gerada:                                      │
                │  ┌─────────────────────────────────────────────┐    │
                │  │ nome:joao AND tipo:NASCIMENTO AND           │    │
                │  │ data:[2024-01-01 TO 2024-12-31]             │    │
                │  └─────────────────────────────────────────────┘    │
                │                                                     │
                │  ┌──────────────────────────────────────────┐       │
                │  │ 💡 Modo Avançado                         │       │
                │  │ [Editar Query Manualmente]               │       │
                │  └──────────────────────────────────────────┘       │
                │                                                     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │  [Cancelar]  [Limpar]  [Testar]  [Buscar]          │
                │                                                     │
                └─────────────────────────────────────────────────────┘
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
│ │  ✓ Busca salva!   │ │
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
│ ✓ Busca favorita salva!         │
│ [×]                             │
└─────────────────────────────────┘

Erro:
┌─────────────────────────────────┐
│ ✗ Erro ao processar busca       │
│ [×]                             │
└─────────────────────────────────┘

Aviso:
┌─────────────────────────────────┐
│ ⚠ Query muito complexa          │
│ [×]                             │
└─────────────────────────────────┘

Informação:
┌─────────────────────────────────┐
│ ℹ️ Busca executada com sucesso  │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Busca > Resultados
```

### Paginação
```
« Anterior  [1] [2] [3] ... [62]  Próxima »

Ou compacta:
[◀ Anterior]  Página 1 de 62  [Próxima ▶]
```

### Card de Resultado
```
┌───────────────────────────────────────────────────────────────┐
│ 📄 [Tipo] #[Número]                         Relevância: [%] │
│ Livro: [Livro], Páginas: [Pags]       Data: [Data]          │
│ Competência: [Competência]                                   │
│                                                               │
│ [Snippet com **termos** destacados em negrito...]            │
│                                                               │
│ [Ver Documento]  [Copiar Link]  [Baixar PDF]  [Compartilhar] │
└───────────────────────────────────────────────────────────────┘
```

### Card de Favorita
```
┌───────────────────────────────────────────────────────────────┐
│ ⭐ [Nome da Busca]                                           │
│                                                               │
│ Query: [Query completa]                                       │
│ Escopo: [Escopo]                                              │
│                                                               │
│ Última execução: [Data/Hora]                                 │
│ Resultados atuais: [N] documentos                            │
│ Notificações: [Status]                                        │
│                                                               │
│ [▶ Executar]  [✏️ Editar]  [🗑️ Excluir]  [🔔 Notificações]    │
└───────────────────────────────────────────────────────────────┘
```

### Dropdown de Sugestões
```
┌───────────────────────────────────────┐
│ [Termo de busca]                   🔍│
├───────────────────────────────────────┤
│ 📋 Sugestões:                        │
│    [sugestão 1]                       │
│    [sugestão 2]                       │
│                                       │
│ 📄 Recentes:                         │
│    [documento 1]                      │
│    [documento 2]                      │
│                                       │
│ 🔍 Buscas Anteriores:                │
│    [busca 1]                          │
│    [busca 2]                          │
└───────────────────────────────────────┘
```

### Badge de Relevância
```
Relevância: [98%]  - Alta (verde)
Relevância: [75%]  - Média (amarelo)
Relevância: [45%]  - Baixa (laranja)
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

#### Desktop (Cards de resultado em linha)
```
┌────────────────────────────────────────┐
│ [Resultado 1 - Card completo]          │
├────────────────────────────────────────┤
│ [Resultado 2 - Card completo]          │
├────────────────────────────────────────┤
│ [Resultado 3 - Card completo]          │
└────────────────────────────────────────┘
```

#### Mobile (Cards compactos empilhados)
```
┌──────────────────┐
│ [Resultado 1]    │
│ Versão compacta  │
├──────────────────┤
│ [Resultado 2]    │
│ Versão compacta  │
├──────────────────┤
│ [Resultado 3]    │
│ Versão compacta  │
└──────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e resultados
Shift+Tab : Volta campo anterior
Enter     : Executa busca / Seleciona resultado
Esc       : Fecha modais / Limpa sugestões
Setas ↑↓  : Navega em sugestões
Ctrl+K    : Foco no campo de busca (atalho)
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual azul)
```

### ARIA Labels

```
<input aria-label="Campo de busca principal">
<button aria-label="Executar busca">
<div role="listbox" aria-label="Sugestões de busca">
<div role="option" aria-selected="true">
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular + Fuse React Admin Template
- **Backend:** Python (FastAPI ou Django)
- **Search Engine:** Elasticsearch 8.x
- **UI Components:** Material-UI
- **Ícones:** Material Icons
- **State Management:** NgRx ou RxJS

### Elasticsearch Configuration

```json
{
  "settings": {
    "analysis": {
      "analyzer": {
        "autocomplete": {
          "tokenizer": "autocomplete",
          "filter": ["lowercase", "asciifolding"]
        }
      },
      "tokenizer": {
        "autocomplete": {
          "type": "edge_ngram",
          "min_gram": 3,
          "max_gram": 20,
          "token_chars": ["letter", "digit"]
        }
      }
    }
  },
  "mappings": {
    "properties": {
      "nome": {
        "type": "text",
        "analyzer": "autocomplete",
        "boost": 5
      },
      "conteudo_ocr": {
        "type": "text",
        "boost": 3
      },
      "numero_registro": {
        "type": "keyword",
        "boost": 4
      }
    }
  }
}
```

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Material Design palette
- **Tipografia:** Roboto (principal) + Roboto Mono (código/queries)
- **Animações:** Transições suaves (200-300ms)
- **Debounce:** 300ms para autocomplete
- **Timeout:** 30s para buscas complexas

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Sugestões em tempo real (debounce 300ms)
- [ ] Highlight de termos nos resultados
- [ ] Mensagens de erro claras e acionáveis
- [ ] Salvamento automático de histórico
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Validação de queries complexas
- [ ] Cache de sugestões (15 min)
- [ ] Paginação eficiente (scroll infinito opcional)

### Performance

```
Metas:
- Autocomplete: < 300ms
- Busca simples: < 1s
- Busca complexa: < 5s
- Carregamento de página: < 2s
- FCP (First Contentful Paint): < 1.5s
- TTI (Time to Interactive): < 3s
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
