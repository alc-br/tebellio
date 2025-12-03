# Wireframes - RF034

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF034 - Exportacao de Resultados]
**UC Relacionado:** [UC-RF034]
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
[Tela 01 - Resultados de Busca]
         │
         ├─→ [Exportar ▼] ──→ [Tela 02 - Modal Exportar Excel]
         │                            │
         │                            └─→ [Exportar] ──→ [Download]
         │
         ├─→ [Exportar ▼] ──→ [Tela 03 - Modal Exportar PDF]
         │                            │
         │                            └─→ [Gerar PDF] ──→ [Download]
         │
         ├─→ [Baixar Selecionados] ──→ [Tela 04 - Modal Download Lote]
         │                            │
         │                            └─→ [Baixar ZIP] ──→ [Download]
         │
         └─→ [Agendar ▼] ──→ [Tela 05 - Modal Agendar Exportacao]
                                      │
                                      └─→ [Agendar] ──→ [Tela 06 - Agendamentos]
```

---

## Tela 01 - Resultados de Busca com Opcoes de Exportacao

### UC Relacionado
- **UC01:** Exportar Lista para Excel
- **UC02:** Exportar para PDF
- **UC03:** Exportar Documentos em Lote
- **UC04:** Agendar Exportacao
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca > Resultados                                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Resultados da Busca                                            │   │
│  │                                                                 │   │
│  │  Query: "joao silva" + Tipo: Nascimento + Ano: 2024           │   │
│  │  [✏️ Editar Busca]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  234 documentos encontrados                  [Exportar ▼] [Agendar ▼] │
│                                                                         │
│  [☐] Selecionar Todos | 15 selecionados    [Baixar Selecionados]      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ☐ │ Numero │ Tipo      │ Nome          │ Data       │ Livro    │   │
│  ├───┼────────┼───────────┼───────────────┼────────────┼──────────┤   │
│  │ ☑ │ 12345  │ Nascimento│ Joao da Silva │ 15/01/2024 │ A-001/125│   │
│  │ ☑ │ 12346  │ Nascimento│ Joao Silva Jr │ 16/01/2024 │ A-001/127│   │
│  │ ☐ │ 12347  │ Nascimento│ Maria Silva   │ 17/01/2024 │ A-001/129│   │
│  │ ☑ │ 12348  │ Nascimento│ Joao Santos   │ 18/01/2024 │ A-001/131│   │
│  │ ☐ │ 12349  │ Nascimento│ Ana Silva     │ 19/01/2024 │ A-001/133│   │
│  │ ☐ │ 12350  │ Nascimento│ Pedro Silva   │ 20/01/2024 │ A-001/135│   │
│  │ ☑ │ 12351  │ Nascimento│ Joao Oliveira │ 21/01/2024 │ A-001/137│   │
│  │ ☐ │ 12352  │ Nascimento│ Carlos Silva  │ 22/01/2024 │ A-001/139│   │
│  │ ☑ │ 12353  │ Nascimento│ Joao Pereira  │ 23/01/2024 │ A-001/141│   │
│  │ ☐ │ 12354  │ Nascimento│ Lucas Silva   │ 24/01/2024 │ A-001/143│   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Mostrando 10 de 234                        « [1] [2] [3] ... [24] »  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown de Exportacao Aberto

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  234 documentos encontrados                  [Exportar ▼] [Agendar ▼] │
│                                               ┌──────────────────┐      │
│                                               │ 📊 Excel (.xlsx) │      │
│  [☐] Selecionar Todos | 15 selecionados      │ 📄 CSV (.csv)    │      │
│                                               │ 📑 PDF Relatorio │      │
│                                               └──────────────────┘      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown de Agendar Aberto

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  234 documentos encontrados                  [Exportar ▼] [Agendar ▼] │
│                                                             ┌─────────────────────┐
│                                                             │ ⏰ Agendar Exportacao│
│  [☐] Selecionar Todos | 15 selecionados                    │ 📋 Ver Agendamentos │
│                                                             └─────────────────────┘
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
│ Busca > Resultados        │
│                           │
│ "joao silva" + Nascimento │
│ 234 resultados            │
│                           │
│ [Exportar ▼] [Agendar ▼] │
│                           │
│ [☐] Todos | 15 selecionad │
│ [Baixar Selecionados]     │
│                           │
│ ┌───────────────────────┐ │
│ │ ☑ 12345              │ │
│ │ Nascimento           │ │
│ │ Joao da Silva        │ │
│ │ 15/01/2024 - A-001   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ☑ 12346              │ │
│ │ Nascimento           │ │
│ │ Joao Silva Jr        │ │
│ │ 16/01/2024 - A-001   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ☐ 12347              │ │
│ │ Nascimento           │ │
│ │ Maria Silva          │ │
│ │ 17/01/2024 - A-001   │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading de Exportacao
```
┌─────────────────────────────────────────┐
│                                         │
│   ⏳ Preparando exportacao...           │
│                                         │
│   [████████████░░░░░░] 60%              │
│                                         │
│   Processando 140 de 234 registros      │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Sem Selecao (para download em lote)
```
┌─────────────────────────────────────────┐
│                                         │
│   ℹ️ Nenhum documento selecionado       │
│                                         │
│   Selecione pelo menos 1 documento      │
│   para fazer o download em lote         │
│                                         │
│   [OK]                                  │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro de Exportacao
```
┌─────────────────────────────────────────┐
│                                         │
│   ✗ Erro ao exportar documentos         │
│                                         │
│   Mensagem: Timeout ao gerar arquivo    │
│                                         │
│   Tente novamente com menos registros   │
│   ou agende a exportacao                │
│                                         │
│   [Tentar Novamente] [Agendar]          │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 02 - Modal Exportar para Excel

### UC Relacionado
- **UC01:** Exportar Lista para Excel
- **Ator:** Usuario Autenticado

### Layout Desktop (Modal)

```
                ┌─────────────────────────────────────────────────┐
                │ Exportar Resultados                       [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  Formato:                                       │
                │  ◉ Excel (.xlsx)                               │
                │  ○ CSV (.csv)                                  │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ 📊 Resumo da Exportacao                 │   │
                │  │                                         │   │
                │  │ Total de registros: 234 documentos      │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Registros a Exportar:                          │
                │  ◉ Todos os resultados (234)                   │
                │  ○ Apenas selecionados (15)                    │
                │  ○ Pagina atual (10)                           │
                │                                                 │
                │  Colunas a Exportar:                            │
                │  ☑ Numero do Registro                          │
                │  ☑ Tipo de Documento                           │
                │  ☑ Nome Principal                              │
                │  ☑ Data do Registro                            │
                │  ☑ Livro/Pagina                                │
                │  ☑ Competencia                                 │
                │  ☑ Serie                                       │
                │  ☐ CPF                                         │
                │  ☐ Texto OCR (completo)                        │
                │  ☐ Metadados Completos                         │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ [Selecionar Todos] [Limpar Selecao]     │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ℹ️ Informacao                            │   │
                │  │                                         │   │
                │  │ • Limite: 10.000 registros              │   │
                │  │ • Tamanho estimado: 2.5 MB              │   │
                │  │ • Tempo estimado: 15 segundos           │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │           [Cancelar]          [Exportar]        │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal Excel - Muitos Registros

```
                ┌─────────────────────────────────────────────────┐
                │ Exportar Resultados                       [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  Formato:                                       │
                │  ◉ Excel (.xlsx)                               │
                │  ○ CSV (.csv)                                  │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ⚠️ Atencao: Muitos Registros             │   │
                │  │                                         │   │
                │  │ Total: 25.400 documentos                │   │
                │  │ Limite: 10.000 documentos               │   │
                │  │                                         │   │
                │  │ Sugestoes:                              │   │
                │  │ • Refine sua busca                      │   │
                │  │ • Exporte em partes                     │   │
                │  │ • Agende a exportacao completa          │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Registros a Exportar:                          │
                │  ◉ Primeiros 10.000 registros                  │
                │  ○ Apenas selecionados (15)                    │
                │                                                 │
                │  [...]                                          │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  [Agendar]  [Cancelar]  [Exportar Primeiros]    │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Preview das Colunas

```
                ┌─────────────────────────────────────────────────┐
                │ Preview da Exportacao                           │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  Primeiras 3 linhas do arquivo:                 │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ # │Numero│Tipo      │Nome        │Data    │  │
                │  ├───┼──────┼──────────┼────────────┼────────┤  │
                │  │ 1 │12345 │Nascimento│Joao Silva  │15/01/24│  │
                │  │ 2 │12346 │Nascimento│Joao Silva J│16/01/24│  │
                │  │ 3 │12348 │Nascimento│Joao Santos │18/01/24│  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                │  [Voltar]                       [Confirmar]     │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Layout Mobile (Modal)

```
┌───────────────────────────┐
│ Exportar Resultados  [×] │
├───────────────────────────┤
│                           │
│ Formato:                  │
│ ◉ Excel (.xlsx)          │
│ ○ CSV (.csv)             │
│                           │
│ Registros:                │
│ 234 documentos            │
│                           │
│ Exportar:                 │
│ ◉ Todos (234)            │
│ ○ Selecionados (15)      │
│ ○ Pagina atual (10)      │
│                           │
│ Colunas:                  │
│ ☑ Numero                 │
│ ☑ Tipo                   │
│ ☑ Nome                   │
│ ☑ Data                   │
│ ☑ Livro/Pag              │
│ ☑ Competencia            │
│ ☐ CPF                    │
│ ☐ Texto OCR              │
│                           │
│ [Todos] [Limpar]          │
│                           │
│ Tamanho: ~2.5 MB          │
│ Tempo: ~15s               │
│                           │
│ [Cancelar] [Exportar]     │
│                           │
└───────────────────────────┘
```

---

## Tela 03 - Modal Exportar para PDF

### UC Relacionado
- **UC02:** Exportar para PDF
- **Ator:** Usuario Autenticado

### Layout Desktop (Modal)

```
                ┌─────────────────────────────────────────────────┐
                │ Gerar Relatorio PDF                       [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ 📊 Resumo                               │   │
                │  │                                         │   │
                │  │ Resultados: 234 documentos              │   │
                │  │ Criterios: "joao silva" + Nascimento    │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Modelo de Relatorio:                           │
                │  ◉ Lista Simples (Tabela compacta)             │
                │  ○ Lista com Thumbnails (Miniatura + Dados)    │
                │  ○ Relatorio Detalhado (Metadados completos)   │
                │  ○ Ficha Individual (1 documento por pagina)   │
                │                                                 │
                │  Cabecalho:                                     │
                │  ☑ Logo do Cartorio                            │
                │  ☑ Data de Geracao                             │
                │  ☑ Criterios da Busca                          │
                │  ☑ Nome do Usuario                             │
                │                                                 │
                │  Rodape:                                        │
                │  ☑ Numeracao de Paginas                        │
                │  ☑ Total de Registros                          │
                │  ☐ Assinatura Digital (ICP-Brasil)             │
                │  ☐ QR Code para Verificacao                    │
                │                                                 │
                │  Layout:                                        │
                │  Orientacao: [Retrato       ▼]                 │
                │  Tamanho:    [A4            ▼]                 │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ℹ️ Informacao                            │   │
                │  │                                         │   │
                │  │ • Paginas estimadas: 12 paginas         │   │
                │  │ • Tamanho estimado: 3.8 MB              │   │
                │  │ • Tempo estimado: 25 segundos           │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │     [Cancelar]  [Pre-visualizar]  [Gerar PDF]   │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal PDF - Relatorio Muito Grande

```
                ┌─────────────────────────────────────────────────┐
                │ Gerar Relatorio PDF                       [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ⚠️ Relatorio Muito Grande                │   │
                │  │                                         │   │
                │  │ Registros: 25.400 documentos            │   │
                │  │ Paginas estimadas: 1.270 paginas        │   │
                │  │ Tamanho estimado: 185 MB                │   │
                │  │                                         │   │
                │  │ O arquivo pode demorar e ser dificil    │   │
                │  │ de visualizar.                          │   │
                │  │                                         │   │
                │  │ Sugestoes:                              │   │
                │  │ • Refine sua busca                      │   │
                │  │ • Escolha modelo Lista Simples          │   │
                │  │ • Divida em varios PDFs                 │   │
                │  │ • Agende a geracao                      │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Modelo de Relatorio:                           │
                │  ◉ Lista Simples (Mais leve)                   │
                │  ○ Lista com Thumbnails (Pesado)               │
                │  ○ Relatorio Detalhado (Muito pesado)          │
                │  ○ Ficha Individual (Extremamente pesado)      │
                │                                                 │
                │  [...]                                          │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │     [Agendar]     [Cancelar]     [Gerar Mesmo]  │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Preview do PDF (Modal Pre-visualizacao)

```
                ┌──────────────────────────────────────────────────────┐
                │ Pre-visualizacao do PDF                        [×]   │
                ├──────────────────────────────────────────────────────┤
                │                                                      │
                │  Pagina: [1      ▼]  de 12                 [- 100% +]│
                │                                                      │
                │  ┌────────────────────────────────────────────────┐ │
                │  │ ╔══════════════════════════════════════════╗   │ │
                │  │ ║ [LOGO]  Cartorio XYZ                     ║   │ │
                │  │ ║         Relatorio de Busca               ║   │ │
                │  │ ║         Gerado em: 01/12/2025 14:30      ║   │ │
                │  │ ╠══════════════════════════════════════════╣   │ │
                │  │ ║ Criterios: "joao silva" + Nascimento     ║   │ │
                │  │ ║ Resultados: 234 documentos               ║   │ │
                │  │ ╠══════════════════════════════════════════╣   │ │
                │  │ ║                                          ║   │ │
                │  │ ║ #│Numero│Tipo    │Nome       │Data      ║   │ │
                │  │ ║──┼──────┼────────┼───────────┼──────────║   │ │
                │  │ ║ 1│12345 │Nasc.   │Joao Silva │15/01/24  ║   │ │
                │  │ ║ 2│12346 │Nasc.   │Joao Silva │16/01/24  ║   │ │
                │  │ ║ 3│12348 │Nasc.   │Joao Santos│18/01/24  ║   │ │
                │  │ ║ ...                                      ║   │ │
                │  │ ║                                          ║   │ │
                │  │ ╠══════════════════════════════════════════╣   │ │
                │  │ ║                      Pagina 1 de 12      ║   │ │
                │  │ ╚══════════════════════════════════════════╝   │ │
                │  └────────────────────────────────────────────────┘ │
                │                                                      │
                ├──────────────────────────────────────────────────────┤
                │                                                      │
                │     [Voltar]               [Baixar PDF]              │
                │                                                      │
                └──────────────────────────────────────────────────────┘
```

### Layout Mobile (Modal)

```
┌───────────────────────────┐
│ Relatorio PDF        [×] │
├───────────────────────────┤
│                           │
│ 📊 234 documentos         │
│ "joao silva" + Nascimento │
│                           │
│ Modelo:                   │
│ ◉ Lista Simples          │
│ ○ Com Thumbnails         │
│ ○ Detalhado              │
│ ○ Ficha Individual       │
│                           │
│ Cabecalho:                │
│ ☑ Logo                   │
│ ☑ Data                   │
│ ☑ Criterios              │
│                           │
│ Rodape:                   │
│ ☑ Num. Paginas           │
│ ☐ Assinatura Digital     │
│                           │
│ Orientacao: [Retrato  ▼] │
│ Tamanho: [A4          ▼] │
│                           │
│ ~12 pag | ~3.8 MB | ~25s  │
│                           │
│ [Cancelar]                │
│ [Pre-visualizar]          │
│ [Gerar PDF]               │
│                           │
└───────────────────────────┘
```

---

## Tela 04 - Modal Download em Lote

### UC Relacionado
- **UC03:** Exportar Documentos em Lote
- **Ator:** Usuario Autenticado

### Layout Desktop (Modal)

```
                ┌─────────────────────────────────────────────────┐
                │ Download em Lote                          [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ 📦 Resumo do Download                   │   │
                │  │                                         │   │
                │  │ Documentos Selecionados: 15             │   │
                │  │ Tamanho Estimado: 45 MB                 │   │
                │  │ Tempo Estimado: 30 segundos             │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Formato dos Arquivos:                          │
                │  ◉ PDF Pesquisavel (recomendado)               │
                │  ○ PDF/A (para arquivamento)                   │
                │  ○ Imagem Original (TIFF/JPEG)                 │
                │                                                 │
                │  Organizacao:                                   │
                │  ◉ Pasta Unica (todos juntos)                  │
                │  ○ Por Tipo de Documento (pastas separadas)    │
                │  ○ Por Livro (organizado por livro)            │
                │  ○ Por Data (organizado por data registro)     │
                │                                                 │
                │  Nomenclatura dos Arquivos:                     │
                │  [numero_tipo_nome.pdf              ▼]         │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ Preview:                                │   │
                │  │ 12345_nascimento_joao_silva.pdf         │   │
                │  │ 12346_nascimento_joao_silva_jr.pdf      │   │
                │  │ 12348_nascimento_joao_santos.pdf        │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Incluir:                                       │
                │  ☑ Relatorio de Indice (Excel)                 │
                │  ☑ Metadados (JSON)                            │
                │  ☐ Texto OCR (TXT separado)                    │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ℹ️ Informacao                            │   │
                │  │                                         │   │
                │  │ O arquivo ZIP sera gerado e o download  │   │
                │  │ iniciara automaticamente.               │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │           [Cancelar]            [Baixar ZIP]    │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Opcoes de Nomenclatura

```
Opcoes disponiveis no dropdown:

numero_tipo_nome.pdf             → 12345_nascimento_joao_silva.pdf
numero_nome.pdf                  → 12345_joao_silva.pdf
tipo_numero_nome.pdf             → nascimento_12345_joao_silva.pdf
livro_pagina_numero.pdf          → a001_125_12345.pdf
data_numero_nome.pdf             → 20240115_12345_joao_silva.pdf
numero.pdf                       → 12345.pdf
```

### Modal Download Grande (Background)

```
                ┌─────────────────────────────────────────────────┐
                │ Download em Lote                          [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ⚠️ Download Grande                       │   │
                │  │                                         │   │
                │  │ Documentos: 87                          │   │
                │  │ Tamanho: 245 MB                         │   │
                │  │ Tempo estimado: 8 minutos               │   │
                │  │                                         │   │
                │  │ Este download sera processado em        │   │
                │  │ background. Voce sera notificado quando │   │
                │  │ o arquivo estiver pronto.               │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Formato: ◉ PDF Pesquisavel                    │
                │  Organizacao: ◉ Por Tipo                       │
                │                                                 │
                │  Notificar por:                                 │
                │  ☑ E-mail (usuario@cartorio.com.br)            │
                │  ☑ Notificacao no Sistema                      │
                │                                                 │
                │  O link de download ficara disponivel por:      │
                │  ◉ 24 horas                                    │
                │  ○ 48 horas                                    │
                │  ○ 7 dias                                      │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │           [Cancelar]        [Processar]         │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Layout Mobile (Modal)

```
┌───────────────────────────┐
│ Download em Lote     [×] │
├───────────────────────────┤
│                           │
│ 📦 15 documentos          │
│ Tamanho: ~45 MB           │
│ Tempo: ~30s               │
│                           │
│ Formato:                  │
│ ◉ PDF Pesquisavel        │
│ ○ PDF/A                  │
│ ○ Imagem Original        │
│                           │
│ Organizacao:              │
│ ◉ Pasta Unica            │
│ ○ Por Tipo               │
│ ○ Por Livro              │
│ ○ Por Data               │
│                           │
│ Nomenclatura:             │
│ [numero_tipo_nome ▼]     │
│                           │
│ Preview:                  │
│ 12345_nascimento_        │
│ joao_silva.pdf            │
│                           │
│ Incluir:                  │
│ ☑ Indice Excel           │
│ ☑ Metadados JSON         │
│                           │
│ [Cancelar] [Baixar ZIP]   │
│                           │
└───────────────────────────┘
```

---

## Tela 05 - Modal Agendar Exportacao

### UC Relacionado
- **UC04:** Agendar Exportacao
- **Ator:** Usuario Autenticado / Administrador

### Layout Desktop (Modal)

```
                ┌─────────────────────────────────────────────────┐
                │ Agendar Exportacao Automatica             [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ 📊 Busca/Filtros a Exportar             │   │
                │  │                                         │   │
                │  │ Query: "nascimento" + Ano: ultimo mes   │   │
                │  │ Resultados atuais: ~450 documentos/mes  │   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                │  Nome do Agendamento:                           │
                │  [Relatorio Mensal Nascimentos                ] │
                │                                                 │
                │  Frequencia:                                    │
                │  ○ Diario                                      │
                │  ○ Semanal                                     │
                │  ◉ Mensal                                      │
                │  ○ Personalizado (Cron)                        │
                │                                                 │
                │  ┌─ Configuracao Mensal ─────────────────┐     │
                │  │                                        │     │
                │  │  Dia do Mes: [1         ▼]            │     │
                │  │  Horario:    [06:00     ▼]            │     │
                │  │                                        │     │
                │  │  Primeiro agendamento: 01/01/2026      │     │
                │  │                                        │     │
                │  └────────────────────────────────────────┘     │
                │                                                 │
                │  Formato de Exportacao:                         │
                │  [Excel (.xlsx)                         ▼]     │
                │                                                 │
                │  Destino:                                       │
                │  ☑ Enviar por e-mail                           │
                │     Para: [relatorios@cartorio.com.br         ] │
                │     CC:   [admin@cartorio.com.br              ] │
                │     Assunto: [Relatorio Mensal - Nascimentos  ] │
                │                                                 │
                │  ☐ Salvar em pasta compartilhada               │
                │     Caminho: [\\servidor\relatorios\          ] │
                │                                                 │
                │  ☐ Enviar para Webhook/API                     │
                │     URL: [https://                            ] │
                │                                                 │
                │  ☐ Upload para FTP/SFTP                        │
                │     Servidor: [                               ] │
                │                                                 │
                │  ┌─────────────────────────────────────────┐   │
                │  │ ℹ️ Informacao                            │   │
                │  │                                         │   │
                │  │ • Exportacao sera executada             │   │
                │  │   automaticamente na frequencia         │   │
                │  │ • Voce sera notificado em caso de erro  │   │
                │  │ • Historico disponivel em "Agendamentos"│   │
                │  └─────────────────────────────────────────┘   │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  [Executar Agora]    [Cancelar]    [Agendar]    │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Configuracoes de Frequencia

#### Diaria
```
┌─ Configuracao Diaria ──────────────┐
│                                    │
│  Executar:                         │
│  ◉ Todos os dias                  │
│  ○ Apenas dias uteis              │
│  ○ Apenas finais de semana        │
│                                    │
│  Horario: [06:00     ▼]           │
│                                    │
│  Proximo agendamento: 02/12/2025   │
│                                    │
└────────────────────────────────────┘
```

#### Semanal
```
┌─ Configuracao Semanal ─────────────┐
│                                    │
│  Dia da Semana:                    │
│  ☐ Dom  ☑ Seg  ☐ Ter  ☐ Qua      │
│  ☐ Qui  ☐ Sex  ☐ Sab              │
│                                    │
│  Horario: [06:00     ▼]           │
│                                    │
│  Proximo agendamento: 02/12/2025   │
│  (Segunda-feira)                   │
│                                    │
└────────────────────────────────────┘
```

#### Personalizada (Cron)
```
┌─ Configuracao Personalizada ───────┐
│                                    │
│  Expressao Cron:                   │
│  [0 6 1 * *                      ] │
│                                    │
│  Descricao:                        │
│  Todo dia 1 as 06:00               │
│                                    │
│  [Ajuda com Cron]                  │
│                                    │
│  Proximo agendamento: 01/01/2026   │
│                                    │
└────────────────────────────────────┘
```

### Layout Mobile (Modal)

```
┌───────────────────────────┐
│ Agendar Exportacao   [×] │
├───────────────────────────┤
│                           │
│ Query: "nascimento" +     │
│ Ano: ultimo mes           │
│ ~450 docs/mes             │
│                           │
│ Nome:                     │
│ [Rel. Mensal Nascimentos] │
│                           │
│ Frequencia:               │
│ ○ Diario                 │
│ ○ Semanal                │
│ ◉ Mensal                 │
│ ○ Personalizado          │
│                           │
│ Dia: [1        ▼]        │
│ Hora: [06:00   ▼]        │
│                           │
│ Formato:                  │
│ [Excel (.xlsx)    ▼]     │
│                           │
│ Destino:                  │
│ ☑ E-mail                 │
│   [relatorios@cart...]   │
│ ☐ Pasta                  │
│ ☐ Webhook                │
│                           │
│ Proximo: 01/01/2026       │
│                           │
│ [Executar Agora]          │
│ [Cancelar] [Agendar]      │
│                           │
└───────────────────────────┘
```

---

## Tela 06 - Gerenciamento de Agendamentos

### UC Relacionado
- **UC04:** Agendar Exportacao
- **Ator:** Usuario Autenticado / Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Exportacao > Agendamentos                          │
│                                                        [+ Novo Agendamento]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Meus Agendamentos                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Filtros: [Todos  ▼] [Todos Formatos ▼]      [___________] [🔍]       │
│                                                                         │
│  3 agendamentos ativos                                                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nome                  │ Freq.   │ Prox.Exec│ Status │ Acoes     │   │
│  ├───────────────────────┼─────────┼──────────┼────────┼───────────┤   │
│  │ Rel. Semanal Nascim.  │ Seg     │ 02/12    │ ✓ Ativo│[E][⏸][🗑️] │   │
│  │                       │ 06:00   │ 06:00    │        │           │   │
│  │ Query: "nascimento"   │         │          │        │           │   │
│  │ Formato: Excel        │         │          │        │           │   │
│  │ Destino: E-mail       │         │          │        │           │   │
│  ├───────────────────────┼─────────┼──────────┼────────┼───────────┤   │
│  │ Rel. Mensal Completo  │ Dia 1   │ 01/01/26 │ ✓ Ativo│[E][⏸][🗑️] │   │
│  │                       │ 00:00   │ 00:00    │        │           │   │
│  │ Query: * (todos)      │         │          │        │           │   │
│  │ Formato: Excel        │         │          │        │           │   │
│  │ Destino: Pasta, Email │         │          │        │           │   │
│  ├───────────────────────┼─────────┼──────────┼────────┼───────────┤   │
│  │ Backup Diario         │ Diario  │ Hoje     │ ⏸ Pausa│[E][▶][🗑️] │   │
│  │                       │ 23:00   │ 23:00    │        │           │   │
│  │ Query: data:hoje      │         │          │        │           │   │
│  │ Formato: ZIP          │         │          │        │           │   │
│  │ Destino: FTP          │         │          │        │           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Legenda: [E] Editar  [⏸] Pausar  [▶] Retomar  [🗑️] Excluir            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Card Expandido de Agendamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ▼ Rel. Semanal Nascimentos                     ✓ Ativo  [E][⏸][🗑️]   │
│  ├─────────────────────────────────────────────────────────────────────┤
│  │                                                                     │
│  │  Configuracao:                                                      │
│  │  • Frequencia: Toda Segunda-feira as 06:00                         │
│  │  • Proximo agendamento: 02/12/2025 06:00                           │
│  │  • Formato: Excel (.xlsx)                                          │
│  │  • Destino: relatorios@cartorio.com.br                             │
│  │                                                                     │
│  │  Busca/Filtros:                                                    │
│  │  • Query: "nascimento"                                             │
│  │  • Filtros: Ano = ultimo mes                                       │
│  │  • Resultados medio: ~450 documentos                               │
│  │                                                                     │
│  │  Historico de Execucoes (ultimas 5):                               │
│  │  ┌───────────┬────────┬──────────┬─────────────────┐              │
│  │  │ Data/Hora │ Status │ Registros│ Arquivo         │              │
│  │  ├───────────┼────────┼──────────┼─────────────────┤              │
│  │  │ 25/11 06:00│ ✓ OK  │ 478      │ [Baixar]        │              │
│  │  │ 18/11 06:00│ ✓ OK  │ 423      │ [Baixar]        │              │
│  │  │ 11/11 06:00│ ✗ Erro│ -        │ [Ver Log]       │              │
│  │  │ 04/11 06:00│ ✓ OK  │ 501      │ [Expirado]      │              │
│  │  │ 28/10 06:00│ ✓ OK  │ 445      │ [Expirado]      │              │
│  │  └───────────┴────────┴──────────┴─────────────────┘              │
│  │                                                                     │
│  │  Auditoria:                                                        │
│  │  • Criado em: 15/10/2025 14:30 por admin@cartorio.com.br          │
│  │  • Ultima edicao: 20/10/2025 10:15 por admin@cartorio.com.br      │
│  │                                                                     │
│  │  [Executar Agora]  [Editar]  [Pausar]  [Excluir]                  │
│  │                                                                     │
│  └─────────────────────────────────────────────────────────────────────┘
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Exportacao > Agendamentos │
│                           │
│ [+ Novo Agendamento]      │
│                           │
│ Filtros: [Todos  ▼]      │
│ [_________] [🔍]          │
│                           │
│ 3 agendamentos            │
│                           │
│ ┌───────────────────────┐ │
│ │ ✓ Rel. Semanal Nasc. │ │
│ │ Seg 06:00            │ │
│ │ Prox: 02/12 06:00    │ │
│ │ Excel → E-mail       │ │
│ │ [E] [⏸] [🗑️]         │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ✓ Rel. Mensal Complet│ │
│ │ Dia 1 00:00          │ │
│ │ Prox: 01/01/26       │ │
│ │ Excel → Pasta+Email  │ │
│ │ [E] [⏸] [🗑️]         │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ⏸ Backup Diario      │ │
│ │ Diario 23:00         │ │
│ │ Prox: Hoje 23:00     │ │
│ │ ZIP → FTP            │ │
│ │ [E] [▶] [🗑️]         │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│   ⏳ Carregando agendamentos... │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Agendamentos)
```
┌─────────────────────────────────┐
│                                 │
│      📅                         │
│   Nenhum agendamento criado     │
│                                 │
│   Crie seu primeiro agendamento │
│   para exportar automaticamente │
│                                 │
│   [+ Criar Agendamento]         │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro ao Carregar
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar            │
│      agendamentos               │
│                                 │
│   Mensagem: Timeout na consulta │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Modal - Confirmacao de Exclusao de Agendamento

```
                ┌─────────────────────────────────────┐
                │ Confirmar Exclusao            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atencao!                        │
                │                                     │
                │  Tem certeza que deseja excluir o   │
                │  agendamento:                       │
                │                                     │
                │  • Nome: Rel. Semanal Nascimentos   │
                │  • Frequencia: Seg 06:00            │
                │  • Destino: E-mail                  │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ O agendamento sera       │    │
                │  │    permanentemente removido │    │
                │  │    e nao sera mais executado│    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Progresso de Exportacao

### Exportando Excel

```
                ┌─────────────────────────────────────┐
                │ Exportando...                 [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │   📊 Gerando arquivo Excel          │
                │                                     │
                │   [████████████████░░] 85%          │
                │                                     │
                │   Processando 200 de 234 registros  │
                │                                     │
                │   Tempo estimado: 3 segundos        │
                │                                     │
                └─────────────────────────────────────┘
```

### Gerando PDF

```
                ┌─────────────────────────────────────┐
                │ Gerando PDF...                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │   📑 Criando relatorio PDF          │
                │                                     │
                │   [████████████░░░░░░] 65%          │
                │                                     │
                │   Gerando pagina 8 de 12            │
                │                                     │
                │   Tempo estimado: 8 segundos        │
                │                                     │
                └─────────────────────────────────────┘
```

### Compactando ZIP

```
                ┌─────────────────────────────────────┐
                │ Compactando Arquivos...       [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │   📦 Gerando arquivo ZIP            │
                │                                     │
                │   [██████████████████] 100%         │
                │                                     │
                │   Compactando: 12348_nascimento...  │
                │   Arquivo 14 de 15                  │
                │                                     │
                │   Tamanho: 42.8 MB de 45 MB         │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Sucesso

### Exportacao Excel Concluida

```
                ┌─────────────────────────────────────┐
                │ Exportacao Concluida!         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Arquivo Excel gerado com sucesso!  │
                │                                     │
                │  Registros: 234 documentos          │
                │  Tamanho: 2.5 MB                    │
                │  Nome: resultados_20251201_143000.xlsx│
                │                                     │
                │  O download sera iniciado           │
                │  automaticamente.                   │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Baixar Novamente]       [OK]      │
                │                                     │
                └─────────────────────────────────────┘
```

### PDF Gerado

```
                ┌─────────────────────────────────────┐
                │ PDF Gerado com Sucesso!       [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Relatorio PDF criado!              │
                │                                     │
                │  Paginas: 12                        │
                │  Tamanho: 3.8 MB                    │
                │  Nome: relatorio_20251201_143000.pdf│
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Visualizar]  [Baixar]    [OK]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Download em Lote Concluido

```
                ┌─────────────────────────────────────┐
                │ Download Concluido!           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Arquivo ZIP gerado com sucesso!    │
                │                                     │
                │  Documentos: 15                     │
                │  Tamanho: 45 MB                     │
                │  Nome: download_20251201_143000.zip │
                │                                     │
                │  Conteudo:                          │
                │  • 15 arquivos PDF                  │
                │  • 1 indice.xlsx                    │
                │  • 1 metadados.json                 │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Baixar Novamente]       [OK]      │
                │                                     │
                └─────────────────────────────────────┘
```

### Agendamento Criado

```
                ┌─────────────────────────────────────┐
                │ Agendamento Criado!           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Agendamento criado com sucesso!    │
                │                                     │
                │  Nome: Rel. Semanal Nascimentos     │
                │  Frequencia: Segunda-feira 06:00    │
                │  Proximo agendamento: 02/12/2025    │
                │                                     │
                │  Voce sera notificado por e-mail    │
                │  apos cada execucao.                │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Agendamentos]       [OK]      │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erro

### Erro ao Exportar Excel

```
                ┌─────────────────────────────────────┐
                │ Erro ao Exportar              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Nao foi possivel exportar o        │
                │  arquivo Excel.                     │
                │                                     │
                │  Erro: Timeout ao processar dados   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Sugestoes:                  │    │
                │  │ • Reduza o numero de colunas│    │
                │  │ • Exporte menos registros   │    │
                │  │ • Agende a exportacao       │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes tecnicos:          │    │
                │  │ HTTP 504 Gateway Timeout    │    │
                │  │ export_timeout_exceeded     │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Agendar] [Tentar Novamente]       │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro ao Gerar PDF

```
                ┌─────────────────────────────────────┐
                │ Erro ao Gerar PDF             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Nao foi possivel gerar o PDF.      │
                │                                     │
                │  Erro: Memoria insuficiente         │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Sugestoes:                  │    │
                │  │ • Use modelo Lista Simples  │    │
                │  │ • Remova thumbnails         │    │
                │  │ • Divida em varios PDFs     │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ajustar Opcoes] [Fechar]          │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro ao Baixar ZIP

```
                ┌─────────────────────────────────────┐
                │ Erro no Download              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Erro ao gerar arquivo ZIP.         │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Documentos processados:     │    │
                │  │ • Sucesso: 12 de 15         │    │
                │  │ • Falha: 3                  │    │
                │  │                             │    │
                │  │ Documentos com erro:        │    │
                │  │ • 12350 - PDF nao encontrado│    │
                │  │ • 12352 - Arquivo corrompido│    │
                │  │ • 12354 - Acesso negado     │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Deseja baixar mesmo assim com os   │
                │  12 documentos disponiveis?         │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Cancelar] [Baixar Parcial]        │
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
│                                  │ ✓ Exportado!   │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Exportado!     │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Exportacao:
┌─────────────────────────────┐
│ ✓ Arquivo exportado!        │
│   Download iniciado         │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Agendamento:
┌─────────────────────────────┐
│ ✓ Agendamento criado!       │
│   Prox. exec: 02/12 06:00   │
│ [×]                         │
└─────────────────────────────┘

Erro - Exportacao:
┌─────────────────────────────┐
│ ✗ Erro ao exportar          │
│   Tente novamente           │
│ [×]                         │
└─────────────────────────────┘

Aviso - Limite:
┌─────────────────────────────┐
│ ⚠ Muitos registros          │
│   Refine a busca            │
│ [×]                         │
└─────────────────────────────┘

Informacao - Processando:
┌─────────────────────────────┐
│ ℹ️ Processando em background │
│   Voce sera notificado      │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Busca > Resultados
Home > Exportacao > Agendamentos
```

### Dropdown de Exportacao
```
┌──────────────────┐
│ 📊 Excel (.xlsx) │
│ 📄 CSV (.csv)    │
│ 📑 PDF Relatorio │
└──────────────────┘
```

### Progress Bar
```
Exportando: [████████████████░░░░] 80%

Com etapas:
[✓ Consulta] [✓ Processamento] [⏳ Geracao] [○ Download]
```

### Tags de Status
```
[✓ Ativo] [⏸ Pausado] [✗ Erro] [ℹ️ Agendado] [⏳ Processando]
```

### Card de Resumo
```
┌─────────────────────────────────┐
│ 📊 Resumo da Exportacao         │
│                                 │
│ Registros: 234 documentos       │
│ Tamanho: 2.5 MB                 │
│ Tempo: ~15 segundos             │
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

### Adaptação de Modais

#### Desktop (Modal Grande)
```
Modal: 600px - 800px largura
Altura: max 90vh
```

#### Tablet (Modal Medio)
```
Modal: 500px largura
Altura: max 85vh
```

#### Mobile (Modal Fullscreen)
```
Modal: 100% largura
Altura: 100vh
Ocupacao total da tela
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma acao/inicia exportacao
Esc       : Fecha modal/cancela
Setas     : Navega em listas/selects
Space     : Marca checkbox/radio
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque azul)
```

### Labels ARIA

```
<button aria-label="Exportar resultados para Excel">
<input aria-label="Selecionar todas as colunas">
<select aria-label="Escolher formato de exportacao">
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **UI Library:** Material-UI (Fuse)
- **Geracao Excel:** SheetJS (xlsx)
- **Geracao PDF:** jsPDF ou PDFMake
- **Compactacao:** JSZip
- **Agendamento:** node-cron ou Bull Queue

### Padrões de Design
- **Spacing:** Multiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta Fuse + cores de status
- **Tipografia:** Roboto (padrao Material-UI)
- **Animacoes:** Transicoes suaves (200-300ms)

### Limites e Performance
- **Excel:** Max 10.000 registros, 50 MB
- **PDF:** Max 100 paginas por arquivo
- **ZIP:** Max 100 documentos, 500 MB
- **Timeout:** 5 minutos para exportacao sincrona

### Boas Práticas
- [ ] Feedback visual imediato em todas as acoes
- [ ] Loading states para operacoes assincronas
- [ ] Estimativas de tempo e tamanho
- [ ] Mensagens de erro claras e acionaveis
- [ ] Confirmacao para acoes destrutivas
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Processamento em background para arquivos grandes
- [ ] Notificacao ao usuario quando concluir
- [ ] Limpeza de arquivos temporarios
- [ ] Logs de auditoria

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
