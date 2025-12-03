# Wireframes - RF032

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF032 - Busca por Intervalo de Paginas]
**UC Relacionado:** [UC-RF032]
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
◀ ▶  Anterior/Próxima
|◀ ▶|  Primeira/Última
★  Marcador
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Busca por Pagina Especifica]
         │
         └─→ [Ver Documento] ──→ [Tela 03 - Visualizador com Navegacao]
                                           │
                                           ├─→ [Proxima/Anterior]
                                           ├─→ [Ir para Pagina] ──→ [Modal: Navegacao Avancada]
                                           └─→ [Buscar Intervalo] ──→ [Tela 02 - Busca por Intervalo]

[Tela 02 - Busca por Intervalo]
         │
         └─→ [Selecionar Documento] ──→ [Tela 03 - Visualizador com Navegacao]
```

---

## Tela 01 - Busca por Pagina Especifica

### UC Relacionado
- **UC01:** Buscar por Pagina Especifica
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca e Recuperacao > Localizar Pagina             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Localizar Pagina                                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Selecione o Livro *                                           │   │
│  │  [A-001 - Nascimentos SEDE (2024)                         ▼]   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Informacoes do Livro Selecionado             │           │   │
│  │  │                                                 │           │   │
│  │  │ • Codigo: A-001                                │           │   │
│  │  │ • Competencia: CIVIL - Nascimentos             │           │   │
│  │  │ • Status: ● Aberto                             │           │   │
│  │  │ • Intervalo de Paginas: 1 a 350                │           │   │
│  │  │ • Modo de Paginacao: Duplex (frente/verso)     │           │   │
│  │  │ • Folhas: 175                                  │           │   │
│  │  │ • Data Abertura: 02/01/2024                    │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Numero da Pagina *                                            │   │
│  │  [_________125_________]                                       │   │
│  │  ℹ️ Digite um numero entre 1 e 350                             │   │
│  │                                                                 │   │
│  │                                         [Limpar]  [Localizar]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 📄 Resultado da Busca                                          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ✓ Pagina Localizada                                           │   │
│  │                                                                 │   │
│  │  Folha: 63                                                     │   │
│  │  Pagina: 125 (Frente)                                          │   │
│  │                                                                 │   │
│  │  Documento Associado:                                          │   │
│  │  • Tipo: Certidao de Nascimento                               │   │
│  │  • Numero do Ato: #12345                                      │   │
│  │  • Nome: Joao Carlos Silva                                    │   │
│  │  • Data do Registro: 15/06/2024                               │   │
│  │  • Paginas do Ato: 125-126                                    │   │
│  │                                                                 │   │
│  │                                          [Ver Documento Completo]│  │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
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
│ Localizar Pagina          │
│                           │
│ Livro: *                  │
│ [A-001 - Nascimentos  ▼]  │
│                           │
│ ┌───────────────────────┐ │
│ │ Info do Livro:        │ │
│ │ • Status: ● Aberto    │ │
│ │ • Paginas: 1 a 350    │ │
│ │ • Modo: Duplex        │ │
│ └───────────────────────┘ │
│                           │
│ Pagina: *                 │
│ [_____125_____]           │
│ (entre 1 e 350)           │
│                           │
│ [Limpar] [Localizar]      │
│                           │
│ ┌───────────────────────┐ │
│ │ Resultado:            │ │
│ │                       │ │
│ │ ✓ Pagina Localizada   │ │
│ │                       │ │
│ │ Folha 63 - Pag 125 (F)│ │
│ │                       │ │
│ │ Ato: #12345           │ │
│ │ Joao Carlos Silva     │ │
│ │ 15/06/2024            │ │
│ │                       │ │
│ │ [Ver Documento]       │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Nenhum Livro Selecionado
```
┌─────────────────────────────────────────────────────────────────┐
│  Selecione o Livro *                                           │
│  [Selecione um livro...                                    ▼]  │
│                                                                 │
│  ℹ️ Selecione um livro para visualizar suas informacoes         │
│     e buscar paginas                                           │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Validacao - Pagina Vazia
```
┌─────────────────────────────────────────────────────────────────┐
│  Numero da Pagina *                                            │
│  [_____________________________]                               │
│  ✗ Informe o numero da pagina                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Validacao - Pagina Invalida (< 1)
```
┌─────────────────────────────────────────────────────────────────┐
│  Numero da Pagina *                                            │
│  [_________-5__________]                                       │
│  ✗ A pagina deve ser maior que zero                           │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Validacao - Pagina Fora do Range
```
┌─────────────────────────────────────────────────────────────────┐
│  Numero da Pagina *                                            │
│  [_________500_________]                                       │
│  ✗ Pagina nao existe neste livro (maximo: 350)                │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Pagina em Branco
```
┌─────────────────────────────────────────────────────────────────┐
│ 📄 Resultado da Busca                                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ⚠️ Pagina Localizada - Em Branco                              │
│                                                                 │
│  Folha: 63                                                     │
│  Pagina: 125 (Frente)                                          │
│                                                                 │
│  ℹ️ Esta pagina foi marcada como em branco.                    │
│     Nao ha documento registrado nesta pagina.                  │
│                                                                 │
│                                          [Ver Proxima Pagina]  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Pagina Nao Digitalizada
```
┌─────────────────────────────────────────────────────────────────┐
│ 📄 Resultado da Busca                                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ⚠️ Pagina Encontrada - Nao Digitalizada                       │
│                                                                 │
│  Folha: 63                                                     │
│  Pagina: 125 (Frente)                                          │
│                                                                 │
│  ┌─────────────────────────────────────────────────┐           │
│  │ ⚠️ Esta pagina ainda nao foi digitalizada.     │           │
│  │                                                 │           │
│  │    [Placeholder de imagem nao disponivel]      │           │
│  │                                                 │           │
│  └─────────────────────────────────────────────────┘           │
│                                                                 │
│  ℹ️ Entre em contato com o administrador para solicitar        │
│     a digitalizacao desta pagina.                              │
│                                                                 │
│                              [Voltar]  [Solicitar Digitalizacao]│
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Loading
```
┌─────────────────────────────────────────────────────────────────┐
│ 📄 Buscando Pagina...                                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│                     ⏳ Carregando...                           │
│                                                                 │
│              [████████████░░░░] 75%                            │
│                                                                 │
│          Localizando pagina no livro...                        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────────────────────────────────────┐
│ 📄 Erro na Busca                                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ✗ Erro ao buscar pagina                                     │
│                                                                 │
│   Mensagem: Falha ao conectar com o servidor                   │
│   de documentos. Tente novamente.                              │
│                                                                 │
│   Codigo: ERR_CONN_REFUSED                                     │
│                                                                 │
│                              [Tentar Novamente]  [Cancelar]    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 02 - Busca por Intervalo de Paginas

### UC Relacionado
- **UC02:** Buscar por Intervalo
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca e Recuperacao > Busca por Intervalo          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Buscar por Intervalo de Paginas                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Selecione o Livro *                                           │   │
│  │  [A-001 - Nascimentos SEDE (2024)                         ▼]   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Livro: A-001 (Nascimentos)                   │           │   │
│  │  │ • Paginas disponiveis: 1 a 350                 │           │   │
│  │  │ • Modo: Duplex (frente/verso)                  │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Definir Intervalo *                                           │   │
│  │                                                                 │   │
│  │  Da pagina:                    Ate pagina:                     │   │
│  │  [______100______]             [______150______]               │   │
│  │                                                                 │   │
│  │  ℹ️ Cada numero deve estar entre 1 e 350                       │   │
│  │                                                                 │   │
│  │                                         [Limpar]  [Buscar]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 📊 Resultados da Busca                                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Intervalo: Paginas 100 a 150 (51 paginas)                    │   │
│  │  Encontrados: 25 documentos em 26 folhas                       │   │
│  │                                                    [Exportar ▼]│   │
│  │                                                                 │   │
│  │  ┌────┬──────────┬───────────────┬──────────────┬─────────────┐│   │
│  │  │Pag │Folha     │Tipo           │Numero        │Nome Principal││  │
│  │  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│   │
│  │  │100-│Folha 50  │Certidao Nasc. │#12300        │Joao Silva   ││  │
│  │  │101 │          │               │              │             ││  │
│  │  │    │          │15/06/2024     │              │  [Ver Doc]  ││  │
│  │  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│   │
│  │  │102-│Folha 51  │Certidao Nasc. │#12301        │Maria Santos ││  │
│  │  │103 │          │               │              │             ││  │
│  │  │    │          │16/06/2024     │              │  [Ver Doc]  ││  │
│  │  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│   │
│  │  │104-│Folha 52  │Certidao Nasc. │#12302        │Pedro Olivei-││  │
│  │  │105 │          │               │              │ra           ││  │
│  │  │    │          │17/06/2024     │              │  [Ver Doc]  ││  │
│  │  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│   │
│  │  │106-│Folha 53  │Certidao Nasc. │#12303        │Ana Costa    ││  │
│  │  │107 │          │               │              │             ││  │
│  │  │    │          │18/06/2024     │              │  [Ver Doc]  ││  │
│  │  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│   │
│  │  │... │...       │...            │...           │...          ││  │
│  │  └────┴──────────┴───────────────┴──────────────┴─────────────┘│   │
│  │                                                                 │   │
│  │  Exibindo 10 de 25 registros         « [1] [2] [3] »          │   │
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
│ Busca por Intervalo       │
│                           │
│ Livro: *                  │
│ [A-001 - Nascimentos  ▼]  │
│                           │
│ ┌───────────────────────┐ │
│ │ Paginas: 1 a 350      │ │
│ │ Modo: Duplex          │ │
│ └───────────────────────┘ │
│                           │
│ Intervalo:                │
│ Da pagina:                │
│ [_____100_____]           │
│                           │
│ Ate pagina:               │
│ [_____150_____]           │
│                           │
│ [Limpar]  [Buscar]        │
│                           │
│ ┌───────────────────────┐ │
│ │ Resultados: 25 docs   │ │
│ │ Paginas 100-150       │ │
│ │                       │ │
│ │ ┌─────────────────┐   │ │
│ │ │ Pag 100-101     │   │ │
│ │ │ #12300          │   │ │
│ │ │ Joao Silva      │   │ │
│ │ │ 15/06/2024      │   │ │
│ │ │ [Ver]           │   │ │
│ │ └─────────────────┘   │ │
│ │                       │ │
│ │ ┌─────────────────┐   │ │
│ │ │ Pag 102-103     │   │ │
│ │ │ #12301          │   │ │
│ │ │ Maria Santos    │   │ │
│ │ │ 16/06/2024      │   │ │
│ │ │ [Ver]           │   │ │
│ │ └─────────────────┘   │ │
│ │                       │ │
│ │ [← ] [1] [2] [→ ]     │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Validacao - Intervalo Invertido
```
┌─────────────────────────────────────────────────────────────────┐
│  Da pagina:                    Ate pagina:                     │
│  [______150______]             [______100______]               │
│                                                                 │
│  ⚠️ O intervalo foi corrigido automaticamente.                 │
│     Intervalo ajustado: 100 a 150                              │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Alerta - Intervalo Muito Grande
```
┌─────────────────────────────────────────────────────────────────┐
│                ┌─────────────────────────────────────┐          │
│                │ ⚠️ Atencao - Intervalo Grande [×]   │          │
│                ├─────────────────────────────────────┤          │
│                │                                     │          │
│                │  O intervalo selecionado e muito    │          │
│                │  grande (501 paginas).              │          │
│                │                                     │          │
│                │  Isso pode afetar a performance     │          │
│                │  da busca.                          │          │
│                │                                     │          │
│                │  Recomendamos intervalos de ate     │          │
│                │  500 paginas.                       │          │
│                │                                     │          │
│                │  Deseja continuar?                  │          │
│                │                                     │          │
│                ├─────────────────────────────────────┤          │
│                │                                     │          │
│                │   [Cancelar]  [Sim, Continuar]      │          │
│                │                                     │          │
│                └─────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Resultado - Intervalo com Paginas em Branco
```
┌─────────────────────────────────────────────────────────────────┐
│ 📊 Resultados da Busca                                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Intervalo: Paginas 100 a 150                                  │
│  Encontrados: 23 documentos em 26 folhas                       │
│  ⚠️ Paginas em branco: 2 (pag 110, pag 130)                    │
│                                                                 │
│  ┌────┬──────────┬───────────────┬──────────────┬─────────────┐│
│  │Pag │Folha     │Tipo           │Numero        │Nome         ││
│  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│
│  │100-│Folha 50  │Certidao Nasc. │#12300        │Joao Silva   ││
│  │101 │          │               │              │  [Ver Doc]  ││
│  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│
│  │110 │Folha 55  │⚠️ EM BRANCO   │-             │-            ││
│  │    │          │               │              │             ││
│  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│
│  │111-│Folha 56  │Certidao Nasc. │#12305        │Carlos Souza ││
│  │112 │          │               │              │  [Ver Doc]  ││
│  └────┴──────────┴───────────────┴──────────────┴─────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Atos Multipaginas
```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────┬──────────┬───────────────┬──────────────┬─────────────┐│
│  │Pag │Folha     │Tipo           │Numero        │Nome         ││
│  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│
│  │120-│Folhas    │Escritura      │#5678         │Joao e Maria ││
│  │125 │60-63     │Publica        │              │Compradores  ││
│  │    │          │(6 paginas)    │              │  [Ver Doc]  ││
│  ├────┼──────────┼───────────────┼──────────────┼─────────────┤│
│  │126-│Folha 64  │Certidao Nasc. │#12310        │Paulo Santos ││
│  │127 │          │               │              │  [Ver Doc]  ││
│  └────┴──────────┴───────────────┴──────────────┴─────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Loading
```
┌─────────────────────────────────────────────────────────────────┐
│ 📊 Buscando Documentos...                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│                     ⏳ Processando...                          │
│                                                                 │
│              [████████████████░░] 85%                          │
│                                                                 │
│          Analisando 51 paginas no intervalo...                 │
│          Encontrados 20 documentos ate agora...                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────────────────────────────────────┐
│ 📊 Resultados da Busca                                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│      📭                                                        │
│   Nenhum documento encontrado                                  │
│                                                                 │
│   Intervalo: Paginas 200 a 250                                 │
│                                                                 │
│   Todas as paginas neste intervalo estao em branco             │
│   ou ainda nao foram digitalizadas.                            │
│                                                                 │
│   [Tentar Outro Intervalo]                                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Visualizador com Navegacao

### UC Relacionado
- **UC03:** Navegar entre Paginas
- **UC04:** Ir para Pagina
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Busca > A-001 > Pagina 125                         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 📖 Livro: A-001 - Nascimentos SEDE (2024)                      │   │
│  │    Pagina 125 de 350                          [× Fechar]       │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Barra de Ferramentas ──────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │ [🔍-] [🔍+] [⟲] [↺] [⬇️ Download] [🖨️ Imprimir]          │   │   │
│  │  │                                                          │   │   │
│  │  │ Zoom: [100% ▼]  Rotacao: [0° ▼]  Modo: [Pagina Unica ▼]│   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │                                                         │   │   │
│  │  │                                                         │   │   │
│  │  │             ┌─────────────────────┐                     │   │   │
│  │  │             │                     │                     │   │   │
│  │  │             │                     │                     │   │   │
│  │  │  [◀]        │   IMAGEM DO         │        [▶]         │   │   │
│  │  │  Anterior   │   DOCUMENTO         │        Proxima     │   │   │
│  │  │             │   (Pagina 125)      │                     │   │   │
│  │  │             │                     │                     │   │   │
│  │  │             │                     │                     │   │   │
│  │  │             └─────────────────────┘                     │   │   │
│  │  │                                                         │   │   │
│  │  │                                                         │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Controles de Navegacao ────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │ [|◀]    [◀◀]    Pagina [___125___] de 350    [▶▶]  [▶|]│   │   │
│  │  │ Primeira -10                                  +10  Ultima│  │   │
│  │  │                                                          │   │   │
│  │  │ Modo de Navegacao:                                      │   │   │
│  │  │ ◉ Por Pagina  ○ Por Folha  ○ Por Documento             │   │   │
│  │  │                                                          │   │   │
│  │  │ [★ Adicionar Marcador]  [📑 Ver Marcadores]  [🔍 Ir Para]│  │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Informacoes do Documento ──────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │ Tipo: Certidao de Nascimento                            │   │   │
│  │  │ Numero do Ato: #12345                                   │   │   │
│  │  │ Nome: Joao Carlos Silva                                 │   │   │
│  │  │ Data do Registro: 15/06/2024                            │   │   │
│  │  │ Folha: 63 (Frente)                                      │   │   │
│  │  │ Paginas do Ato: 125-126                                 │   │   │
│  │  │                                                          │   │   │
│  │  │                          [Ver Detalhes Completos]       │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ℹ️ Atalhos: ← Anterior | → Proxima | Home: Primeira | End: Ultima    │
│            Ctrl+G: Ir Para | Ctrl++: Zoom In | Ctrl+-: Zoom Out       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ A-001 | Pag 125/350   [×] │
│                           │
│ [🔍-] [🔍+] [⟲] [⬇️]      │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │                       │ │
│ │                       │ │
│ │    [IMAGEM DO         │ │
│ │     DOCUMENTO]        │ │
│ │                       │ │
│ │                       │ │
│ │                       │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ [◀ Ant]  [125/350]  [Prox▶]│
│                           │
│ [|◀] [-10] [Ir] [+10] [▶|]│
│                           │
│ ┌───────────────────────┐ │
│ │ Info do Documento:    │ │
│ │                       │ │
│ │ Ato: #12345           │ │
│ │ Joao Carlos Silva     │ │
│ │ 15/06/2024            │ │
│ │ Folha 63 (Frente)     │ │
│ │                       │ │
│ │ [★] [📑] [🔍]          │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela - Visualizador

#### Estado: Primeira Pagina (Controles Desabilitados)
```
┌──────────────────────────────────────────────────────────────┐
│ [|◀]        [◀◀]    Pagina [___1___] de 350    [▶▶]    [▶|] │
│ (disabled) (disabled)                                        │
└──────────────────────────────────────────────────────────────┘
```

#### Estado: Ultima Pagina (Controles Desabilitados)
```
┌──────────────────────────────────────────────────────────────┐
│ [|◀]    [◀◀]    Pagina [___350___] de 350    [▶▶]      [▶|] │
│                                            (disabled)(disabled)│
└──────────────────────────────────────────────────────────────┘
```

#### Estado: Modo Folha (Duplex)
```
┌─────────────────────────────────────────────────────────────────┐
│  Modo de Navegacao:                                            │
│  ○ Por Pagina  ◉ Por Folha  ○ Por Documento                   │
│                                                                 │
│  Folha 63 de 175                                               │
│                                                                 │
│  ┌─────────────────────┐      ┌─────────────────────┐         │
│  │                     │      │                     │         │
│  │  PAGINA 125         │      │  PAGINA 126         │         │
│  │  (Frente)           │      │  (Verso)            │         │
│  │                     │      │                     │         │
│  │                     │      │                     │         │
│  └─────────────────────┘      └─────────────────────┘         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Navegacao por Documento
```
┌─────────────────────────────────────────────────────────────────┐
│  Modo de Navegacao:                                            │
│  ○ Por Pagina  ○ Por Folha  ◉ Por Documento                   │
│                                                                 │
│  Documento 1 de 150                                            │
│  Ato #12345 - Joao Carlos Silva (pag 125-126)                 │
│                                                                 │
│  [◀ Documento Anterior]              [Proximo Documento ▶]     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Pagina em Branco
```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                                                                 │
│                      ⚠️ PAGINA EM BRANCO                       │
│                                                                 │
│               Esta pagina foi marcada como vazia.              │
│                  Nao ha documento registrado.                  │
│                                                                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Estado: Loading Imagem
```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                                                                 │
│                     ⏳ Carregando imagem...                    │
│                                                                 │
│                  [████████████░░░░] 75%                        │
│                                                                 │
│                   Pagina 125 de 350                            │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Modal - Navegacao Avancada (Ir Para)

### Layout Desktop

```
                ┌─────────────────────────────────────────────┐
                │ 🔍 Navegacao Avancada               [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Livro: A-001 - Nascimentos SEDE            │
                │  Pagina Atual: 125 de 350                   │
                │                                             │
                │  ┌─ Ir Para ─────────────────────────────┐  │
                │  │                                       │  │
                │  │ Selecione o tipo de navegacao:       │  │
                │  │                                       │  │
                │  │ ◉ Pagina:  [___________]             │  │
                │  │   (1 a 350)                          │  │
                │  │                                       │  │
                │  │ ○ Folha:   [___________]             │  │
                │  │   (1 a 175)                          │  │
                │  │                                       │  │
                │  │ ○ Numero do Ato:  [___________]      │  │
                │  │   (Ex: 12345)                        │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌─ Marcadores ──────────────────────────┐  │
                │  │                                       │  │
                │  │ ★ Inicio casamentos 2024 (pag 200)   │  │
                │  │   15/08/2024 10:30                    │  │
                │  │   [Ir]  [✏️]  [🗑️]                     │  │
                │  │                                       │  │
                │  │ ★ Ultimo ato revisado (pag 315)      │  │
                │  │   28/11/2024 16:45                    │  │
                │  │   [Ir]  [✏️]  [🗑️]                     │  │
                │  │                                       │  │
                │  │ ★ Termo de abertura (pag 1)          │  │
                │  │   02/01/2024 08:00                    │  │
                │  │   [Ir]  [✏️]  [🗑️]                     │  │
                │  │                                       │  │
                │  │              [+ Adicionar Marcador]   │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌─ Navegacao Rapida ────────────────────┐  │
                │  │                                       │  │
                │  │ [|◀ Primeira] [◀ -50] [+50 ▶] [Ultima ▶|]│
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]           [Ir]            │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Adicionar Marcador

```
                ┌─────────────────────────────────────────────┐
                │ ★ Adicionar Marcador                [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Marcar pagina atual:                       │
                │                                             │
                │  Pagina: 125                                │
                │  Livro: A-001 - Nascimentos SEDE            │
                │                                             │
                │  Descricao do Marcador: *                   │
                │  [_____________________________________]    │
                │  [_____________________________________]    │
                │                                             │
                │  Exemplo: "Inicio dos registros de julho"   │
                │                                             │
                │  Categoria (opcional):                      │
                │  [Selecione uma categoria...          ▼]    │
                │                                             │
                │  Opcoes:                                    │
                │  ☑ Compartilhar com equipe                  │
                │  ☐ Definir como marcador importante        │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]    [Salvar Marcador]      │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Validacao Ir para Numero de Ato

```
                ┌─────────────────────────────────────────────┐
                │ 🔍 Buscar Ato                       [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Numero do Ato: 12345                       │
                │                                             │
                │  ┌─ Ato Encontrado ─────────────────────┐   │
                │  │                                      │   │
                │  │ ✓ Ato localizado                     │   │
                │  │                                      │   │
                │  │ Numero: #12345                       │   │
                │  │ Tipo: Certidao de Nascimento         │   │
                │  │ Nome: Joao Carlos Silva              │   │
                │  │ Data: 15/06/2024                     │   │
                │  │                                      │   │
                │  │ Localizacao:                         │   │
                │  │ • Livro: A-001                       │   │
                │  │ • Paginas: 125-126                   │   │
                │  │ • Folha: 63                          │   │
                │  │                                      │   │
                │  └──────────────────────────────────────┘   │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]       [Ir para Ato]       │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Ato Nao Encontrado

```
                ┌─────────────────────────────────────────────┐
                │ 🔍 Buscar Ato                       [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Numero do Ato: 99999                       │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ ✗ Ato nao encontrado                │    │
                │  │                                     │    │
                │  │ O ato #99999 nao foi localizado    │    │
                │  │ neste livro.                        │    │
                │  │                                     │    │
                │  │ Sugestoes:                          │    │
                │  │ • Verifique o numero digitado       │    │
                │  │ • Tente buscar em outro livro       │    │
                │  │ • Consulte o indice de atos         │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  [Buscar em Outro Livro]        [Fechar]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Confirmacoes

### Confirmacao de Saida (Documento em Visualizacao)

```
                ┌─────────────────────────────────────────────┐
                │ ⚠️ Confirmar Saida                  [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Deseja realmente fechar o visualizador?    │
                │                                             │
                │  Documento atual:                           │
                │  • Livro: A-001                             │
                │  • Pagina: 125                              │
                │  • Ato: #12345                              │
                │                                             │
                │  ℹ️ Sua posicao sera salva para retomar     │
                │     a visualizacao posteriormente.          │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]           [Sim, Fechar]   │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Pagina       │ │
│                                  │   localizada!  │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │ ✓ Marcador salvo! │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Pagina Localizada:
┌─────────────────────────────┐
│ ✓ Pagina 125 localizada     │
│   Carregando documento...   │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Marcador Adicionado:
┌─────────────────────────────┐
│ ✓ Marcador salvo            │
│   Pagina 125 marcada        │
│ [×]                         │
└─────────────────────────────┘

Aviso - Intervalo Grande:
┌─────────────────────────────┐
│ ⚠ Intervalo muito grande    │
│   Busca pode demorar...     │
│ [×]                         │
└─────────────────────────────┘

Erro - Falha na Busca:
┌─────────────────────────────┐
│ ✗ Erro ao buscar pagina     │
│   Tente novamente           │
│ [×]                         │
└─────────────────────────────┘

Informacao - Navegacao:
┌─────────────────────────────┐
│ ℹ️ Voce esta na primeira    │
│   pagina do livro           │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Mapeamento de Paginas (Duplex)

```
┌─────────────────────────────────────────────────────────────────┐
│ ℹ️ Mapeamento de Paginas - Modo Duplex                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Pagina 125 corresponde a:                                     │
│                                                                 │
│  ┌─────────────────────┐                                       │
│  │ Folha: 63           │                                       │
│  │ Lado: Frente        │                                       │
│  │                     │                                       │
│  │ [Pag 125]  [Pag 126]│                                       │
│  │  (Frente)  (Verso)  │                                       │
│  └─────────────────────┘                                       │
│                                                                 │
│  Folha anterior: 62 (pag 123-124)                              │
│  Folha seguinte: 64 (pag 127-128)                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Lista de Marcadores (Painel Lateral)

```
┌─────────────────────────────────┐
│ ★ Marcadores                    │
├─────────────────────────────────┤
│                                 │
│ Meus Marcadores:                │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Pag 200                   │ │
│ │ Inicio casamentos 2024      │ │
│ │ 15/08/2024 10:30            │ │
│ │ [Ir]  [Editar]  [Remover]   │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Pag 315                   │ │
│ │ Ultimo ato revisado         │ │
│ │ 28/11/2024 16:45            │ │
│ │ [Ir]  [Editar]  [Remover]   │ │
│ └─────────────────────────────┘ │
│                                 │
│ Compartilhados:                 │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ★ Pag 1                     │ │
│ │ Termo de abertura           │ │
│ │ Por: Admin                  │ │
│ │ 02/01/2024 08:00            │ │
│ │ [Ir]  [Ver Info]            │ │
│ └─────────────────────────────┘ │
│                                 │
│ [+ Novo Marcador]               │
│                                 │
└─────────────────────────────────┘
```

### Indicador de Posicao no Livro

```
┌─────────────────────────────────────────────────────────────────┐
│ 📍 Posicao no Livro                                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  [■■■■■■■■■■■■■■■■■■■■■■░░░░░░░░░░░░░░░░░░░░░░░░] 35%        │
│                          ▲                                      │
│                     Pag 125/350                                 │
│                                                                 │
│  ├──────────┼──────────┼──────────┼──────────┼──────────┤      │
│  Pag 1    Pag 70   Pag 140  Pag 210  Pag 280   Pag 350        │
│  (Inicio)                                       (Fim)          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Miniaturas de Navegacao

```
┌─────────────────────────────────┐
│ 🖼️ Miniaturas                   │
├─────────────────────────────────┤
│                                 │
│ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ │
│ │122│ │123│ │124│ │125│ │126│ │
│ │   │ │   │ │   │ │###│ │   │ │
│ └───┘ └───┘ └───┘ └###┘ └───┘ │
│                     ▲           │
│                  Atual          │
│                                 │
│ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ │
│ │127│ │128│ │129│ │130│ │131│ │
│ │   │ │   │ │   │ │   │ │   │ │
│ └───┘ └───┘ └───┘ └───┘ └───┘ │
│                                 │
│       [← Ant]  [Prox →]         │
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

### Adaptação de Visualizador

#### Desktop - Modo Pagina Dupla
```
┌────────────────────────────────────────┐
│  ┌─────────────┐  ┌─────────────┐     │
│  │             │  │             │     │
│  │  Pag 125    │  │  Pag 126    │     │
│  │  (Frente)   │  │  (Verso)    │     │
│  │             │  │             │     │
│  └─────────────┘  └─────────────┘     │
└────────────────────────────────────────┘
```

#### Tablet - Modo Pagina Unica (maior)
```
┌──────────────────────┐
│  ┌────────────────┐  │
│  │                │  │
│  │   Pagina 125   │  │
│  │                │  │
│  │                │  │
│  └────────────────┘  │
└──────────────────────┘
```

#### Mobile - Modo Pagina Unica (ajustada)
```
┌──────────────┐
│┌────────────┐│
││            ││
││  Pag 125   ││
││            ││
││            ││
│└────────────┘│
└──────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre controles
Shift+Tab : Volta controle anterior
Enter     : Ativa botao/link
Esc       : Fecha modal/sai do visualizador
←         : Pagina anterior
→         : Pagina proxima
Home      : Primeira pagina
End       : Ultima pagina
PgUp      : Volta 10 paginas
PgDn      : Avanca 10 paginas
Ctrl+G    : Abre "Ir Para"
Ctrl++    : Zoom In
Ctrl+-    : Zoom Out
Ctrl+0    : Zoom 100%
Ctrl+P    : Imprimir
Ctrl+S    : Download
Ctrl+B    : Adicionar marcador
```

### Indicadores de Foco

```
Botao sem foco:      [Localizar]
Botao com foco:      [█Localizar█]

Campo sem foco:      [_____________]
Campo com foco:      [█████████████]

Radio sem foco:      ◉ Por Pagina
Radio com foco:      ◉█Por Pagina█
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React 18+
- **UI Library:** Material-UI v5 / Fuse React Admin Template
- **Visualizador de Imagens:** React-PDF, PDF.js ou similar
- **Zoom/Pan:** React-Zoom-Pan-Pinch
- **Ícones:** Material Icons
- **State Management:** Redux / Context API

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Primaria: #1976d2 (azul)
  - Sucesso: #4caf50 (verde)
  - Alerta: #ff9800 (laranja)
  - Erro: #f44336 (vermelho)
  - Info: #2196f3 (azul claro)
- **Tipografia:** Roboto (principal), Roboto Mono (codigo)
- **Animações:** Transições suaves (200-300ms)

### Performance
- Lazy loading de imagens
- Cache de paginas adjacentes (prefetch)
- Thumbnails com resolucao reduzida
- Virtualizacao de lista de resultados
- Debounce em campos de busca (300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real de campos
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações importantes
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Atalhos de teclado para power users
- [x] Marcadores para organizacao
- [x] Historico de navegacao

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
