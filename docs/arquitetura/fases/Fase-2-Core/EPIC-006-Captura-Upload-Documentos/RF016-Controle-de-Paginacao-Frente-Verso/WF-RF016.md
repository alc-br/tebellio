# Wireframes - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF016 - Controle de Paginacao (Frente/Verso)]
**UC Relacionado:** [UC-RF016]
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
[Tela 01 - Criação de Livro]
         │
         ├─→ [Selecionar Modo] ──→ [Tela 02 - Configuração Paginação]
         │                                  │
         │                                  └─→ [Confirmar] ──→ [Livro Criado]
         │
         └─→ [Após Criação] ──→ [Tela 03 - Upload de Página]
                                         │
                                         ├─→ [Tela 04 - Indicar Face (Duplex)]
                                         │
                                         └─→ [Tela 05 - Visualização Livro]
                                                      │
                                                      └─→ [Tela 06 - Marcar Verso em Branco]
```

---

## Tela 01 - Criação de Livro com Seleção de Paginação

### UC Relacionado
- **UC01:** Definir Modo de Paginacao
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Novo Livro                                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo Livro                                              [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  Código do Livro *                                             │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Máximo 10 caracteres                                       │   │
│  │                                                                 │   │
│  │  Nome do Livro *                                               │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 100 caracteres                                            │   │
│  │                                                                 │   │
│  │  Tipo de Livro *                                               │   │
│  │  [Selecione um tipo                                   ▼]       │   │
│  │                                                                 │   │
│  │  Competência *                                                 │   │
│  │  ◉ CIVIL    ○ NOTAS    ○ IMOVEIS                              │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚙️ Configuração de Paginação *                           │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  Selecione o modo de paginação para este livro:         │  │   │
│  │  │                                                          │  │   │
│  │  │  ┌────────────────────────┐  ┌────────────────────────┐ │  │   │
│  │  │  │ ○ SIMPLEX (Simples)    │  │ ◉ DUPLEX (Frente/Verso)│ │  │   │
│  │  │  │                        │  │                        │ │  │   │
│  │  │  │  ┌─────┐ ┌─────┐      │  │  ┌─────────────┐       │ │  │   │
│  │  │  │  │  1  │ │  2  │      │  │  │  1  │   2   │       │ │  │   │
│  │  │  │  │     │ │     │      │  │  │ (F) │  (V)  │       │ │  │   │
│  │  │  │  └─────┘ └─────┘      │  │  └─────────────┘       │ │  │   │
│  │  │  │  Folha1  Folha2       │  │      Folha 1           │ │  │   │
│  │  │  │                        │  │                        │ │  │   │
│  │  │  │  Cada folha física =  │  │  Cada folha física =   │ │  │   │
│  │  │  │  1 página              │  │  2 páginas             │ │  │   │
│  │  │  │  (apenas frente)       │  │  (frente e verso)      │ │  │   │
│  │  │  │                        │  │                        │ │  │   │
│  │  │  └────────────────────────┘  └────────────────────────┘ │  │   │
│  │  │                                                          │  │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │  │   │
│  │  │  │ ℹ️ Informações sobre o modo selecionado:        │    │  │   │
│  │  │  │                                                 │    │  │   │
│  │  │  │ DUPLEX (Frente/Verso):                          │    │  │   │
│  │  │  │ • Cada folha terá 2 páginas (frente e verso)   │    │  │   │
│  │  │  │ • Páginas ímpares = Frente (1, 3, 5, 7...)     │    │  │   │
│  │  │  │ • Páginas pares = Verso (2, 4, 6, 8...)        │    │  │   │
│  │  │  │ • Ao fazer upload, você indicará se é F ou V   │    │  │   │
│  │  │  │ • Verso pode ser marcado como "em branco"      │    │  │   │
│  │  │  │ • ⚠️ Não pode ser alterado após 1ª página       │    │  │   │
│  │  │  └─────────────────────────────────────────────────┘    │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Observações (opcional)                                        │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Criar Livro]                │   │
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
│ Novo Livro                │
│                           │
│ Código *                  │
│ [___________________]     │
│                           │
│ Nome *                    │
│ [___________________]     │
│                           │
│ Tipo *                    │
│ [Selecione       ▼]       │
│                           │
│ Competência *             │
│ ◉ CIVIL                   │
│ ○ NOTAS                   │
│ ○ IMOVEIS                 │
│                           │
│ ⚙️ Paginação *             │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ SIMPLEX             │ │
│ │                       │ │
│ │ ┌─────┐ ┌─────┐      │ │
│ │ │  1  │ │  2  │      │ │
│ │ └─────┘ └─────┘      │ │
│ │                       │ │
│ │ 1 folha = 1 página    │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ◉ DUPLEX              │ │
│ │                       │ │
│ │ ┌─────────────┐       │ │
│ │ │  1  │   2   │       │ │
│ │ │ (F) │  (V)  │       │ │
│ │ └─────────────┘       │ │
│ │                       │ │
│ │ 1 folha = 2 páginas   │ │
│ └───────────────────────┘ │
│                           │
│ ℹ️ Modo DUPLEX:            │
│ • Frente + Verso          │
│ • Não muda após 1ª pág    │
│                           │
│                           │
│ [Cancelar] [Criar]        │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Modo Simplex Selecionado

```
┌──────────────────────────────────────────────────────────┐
│  ┌────────────────────────┐  ┌────────────────────────┐  │
│  │ ◉ SIMPLEX (Simples)    │  │ ○ DUPLEX (Frente/Verso)│  │
│  │                        │  │                        │  │
│  │  ┌─────┐ ┌─────┐      │  │  ┌─────────────┐       │  │
│  │  │  1  │ │  2  │      │  │  │  1  │   2   │       │  │
│  │  │     │ │     │      │  │  │ (F) │  (V)  │       │  │
│  │  └─────┘ └─────┘      │  │  └─────────────┘       │  │
│  │  Folha1  Folha2       │  │      Folha 1           │  │
│  └────────────────────────┘  └────────────────────────┘  │
│                                                          │
│  ┌─────────────────────────────────────────────────┐    │
│  │ ℹ️ Informações sobre o modo selecionado:        │    │
│  │                                                 │    │
│  │ SIMPLEX (Simples):                              │    │
│  │ • Cada folha física = 1 página                 │    │
│  │ • Apenas a frente da folha é utilizada         │    │
│  │ • Numeração sequencial simples (1, 2, 3...)    │    │
│  │ • Upload mais simples (sem indicação de face)  │    │
│  │ • ⚠️ Não pode ser alterado após 1ª página       │    │
│  └─────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────┘
```

#### Estado: Tipo de Livro com Modo Pré-definido

```
┌──────────────────────────────────────────────────────────┐
│  Tipo de Livro *                                         │
│  [Livro de Notas - Protocolo                    ▼]       │
│                                                          │
│  ┌──────────────────────────────────────────────────┐    │
│  │ ⚙️ Configuração de Paginação *                   │    │
│  ├──────────────────────────────────────────────────┤    │
│  │                                                  │    │
│  │  ℹ️ Este tipo de livro exige modo DUPLEX        │    │
│  │                                                  │    │
│  │  ┌────────────────────────┐                      │    │
│  │  │ ◉ DUPLEX (Frente/Verso)│  🔒 BLOQUEADO        │    │
│  │  │                        │                      │    │
│  │  │  ┌─────────────┐       │                      │    │
│  │  │  │  1  │   2   │       │                      │    │
│  │  │  │ (F) │  (V)  │       │                      │    │
│  │  │  └─────────────┘       │                      │    │
│  │  └────────────────────────┘                      │    │
│  │                                                  │    │
│  │  Este tipo de livro foi configurado para usar   │    │
│  │  obrigatoriamente paginação Duplex (Frente/Verso)│    │
│  │                                                  │    │
│  └──────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────┘
```

---

## Tela 02 - Confirmação de Modo de Paginação

### UC Relacionado
- **UC01:** Definir Modo de Paginacao
- **Ator:** Administrador do Cartorio

### Modal de Confirmação

```
                ┌──────────────────────────────────────────┐
                │ Confirmar Modo de Paginação        [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Atenção: Decisão Importante!         │
                │                                          │
                │  Você selecionou o modo de paginação:    │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │  DUPLEX (Frente/Verso)             │  │
                │  │                                    │  │
                │  │  ┌─────────────┐                   │  │
                │  │  │  1  │   2   │                   │  │
                │  │  │ (F) │  (V)  │                   │  │
                │  │  └─────────────┘                   │  │
                │  │                                    │  │
                │  │  • Cada folha = 2 páginas          │  │
                │  │  • Upload exige indicar face       │  │
                │  │  • Numeração: ímpar=F, par=V       │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ ⚠️ IMPORTANTE:                     │  │
                │  │                                    │  │
                │  │ Este modo NÃO poderá ser alterado │  │
                │  │ após a inserção da primeira página│  │
                │  │                                    │  │
                │  │ Tem certeza da sua escolha?        │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │   [Voltar e Alterar]    [Sim, Confirmar] │
                │                                          │
                └──────────────────────────────────────────┘
```

---

## Tela 03 - Upload de Página (Simplex)

### UC Relacionado
- **UC02:** Inserir Pagina com Face
- **Ator:** Operador/Escrevente

### Layout Desktop - Livro Simplex

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro A > Upload de Páginas               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro A - Nascimentos (SIMPLEX)                    [← Voltar]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Modo: SIMPLEX - Cada folha = 1 página (apenas frente)      │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ 📄 Upload de Página                                    │    │   │
│  │  ├────────────────────────────────────────────────────────┤    │   │
│  │  │                                                        │    │   │
│  │  │  Próxima Página: 15                                   │    │   │
│  │  │  Próxima Folha: 15                                    │    │   │
│  │  │                                                        │    │   │
│  │  │  ┌──────────────────────────────────────────────┐     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │         Arraste arquivos aqui                │     │    │   │
│  │  │  │               ou clique                      │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │         [Selecionar Arquivo]                 │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │  Formatos aceitos: PDF, JPG, PNG, TIFF      │     │    │   │
│  │  │  │  Tamanho máximo: 50MB por arquivo           │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  └──────────────────────────────────────────────┘     │    │   │
│  │  │                                                        │    │   │
│  │  │  Ou fazer upload de múltiplas páginas:                │    │   │
│  │  │  [Upload em Lote]                                     │    │   │
│  │  │                                                        │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ 📊 Últimas Páginas Inseridas                           │    │   │
│  │  ├────────────────────────────────────────────────────────┤    │   │
│  │  │                                                        │    │   │
│  │  │  ┌──────┬─────────┬──────────┬──────────────────┐     │    │   │
│  │  │  │ Pág  │ Folha   │ Preview  │ Data             │     │    │   │
│  │  │  ├──────┼─────────┼──────────┼──────────────────┤     │    │   │
│  │  │  │  14  │   14    │ [thumb]  │ 30/11/25 14:20   │     │    │   │
│  │  │  │  13  │   13    │ [thumb]  │ 30/11/25 14:15   │     │    │   │
│  │  │  │  12  │   12    │ [thumb]  │ 30/11/25 14:10   │     │    │   │
│  │  │  └──────┴─────────┴──────────┴──────────────────┘     │    │   │
│  │  │                                                        │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Upload de Página com Indicação de Face (Duplex)

### UC Relacionado
- **UC02:** Inserir Pagina com Face
- **Ator:** Operador/Escrevente

### Layout Desktop - Livro Duplex

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro B > Upload de Páginas               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro B - Escrituras (DUPLEX)                      [← Voltar]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Modo: DUPLEX - Cada folha = 2 páginas (frente e verso)     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ 📄 Upload de Página                                    │    │   │
│  │  ├────────────────────────────────────────────────────────┤    │   │
│  │  │                                                        │    │   │
│  │  │  Situação Atual:                                      │    │   │
│  │  │                                                        │    │   │
│  │  │  ┌──────────────────────────────────────────────┐     │    │   │
│  │  │  │ Folha 15                                     │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │  ┌──────────┬──────────┐                    │     │    │   │
│  │  │  │  │  FRENTE  │  VERSO   │                    │     │    │   │
│  │  │  │  │ Pág 29   │  Pág 30  │                    │     │    │   │
│  │  │  │  ├──────────┼──────────┤                    │     │    │   │
│  │  │  │  │          │          │                    │     │    │   │
│  │  │  │  │ [imagem] │  [vazio] │ ← Aguardando       │     │    │   │
│  │  │  │  │          │          │                    │     │    │   │
│  │  │  │  │    ✓     │    ?     │                    │     │    │   │
│  │  │  │  └──────────┴──────────┘                    │     │    │   │
│  │  │  └──────────────────────────────────────────────┘     │    │   │
│  │  │                                                        │    │   │
│  │  │  Próxima Página Esperada: 30 (Verso)                  │    │   │
│  │  │                                                        │    │   │
│  │  │  ┌──────────────────────────────────────────────┐     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │         Arraste o arquivo aqui               │     │    │   │
│  │  │  │               ou clique                      │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  │         [Selecionar Arquivo]                 │     │    │   │
│  │  │  │                                              │     │    │   │
│  │  │  └──────────────────────────────────────────────┘     │    │   │
│  │  │                                                        │    │   │
│  │  │  Esta imagem corresponde a qual face?                 │    │   │
│  │  │                                                        │    │   │
│  │  │  ┌────────────────────┐  ┌────────────────────┐      │    │   │
│  │  │  │ ○ FRENTE          │  │ ◉ VERSO (Sugerido) │      │    │   │
│  │  │  │                    │  │                    │      │    │   │
│  │  │  │ Será: Página 31   │  │ Será: Página 30    │      │    │   │
│  │  │  │ (Nova folha 16)   │  │ (Completa folha 15)│      │    │   │
│  │  │  │                    │  │                    │      │    │   │
│  │  │  └────────────────────┘  └────────────────────┘      │    │   │
│  │  │                                                        │    │   │
│  │  │  ┌─────────────────────────────────────────────┐     │    │   │
│  │  │  │ ℹ️ Sistema sugere VERSO pois a frente da    │     │    │   │
│  │  │  │   Folha 15 já está preenchida               │     │    │   │
│  │  │  └─────────────────────────────────────────────┘     │    │   │
│  │  │                                                        │    │   │
│  │  │              [Cancelar]      [Fazer Upload]           │    │   │
│  │  │                                                        │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ 📊 Últimas Folhas Inseridas                            │    │   │
│  │  ├────────────────────────────────────────────────────────┤    │   │
│  │  │                                                        │    │   │
│  │  │  ┌───────┬────────┬────────┬──────────┬──────────┐    │    │   │
│  │  │  │ Folha │ Pág F  │ Pág V  │ Status F │ Status V │    │    │   │
│  │  │  ├───────┼────────┼────────┼──────────┼──────────┤    │    │   │
│  │  │  │  15   │   29   │   30   │    ✓     │  Atual   │    │    │   │
│  │  │  │  14   │   27   │   28   │    ✓     │    ✓     │    │    │   │
│  │  │  │  13   │   25   │   26   │    ✓     │    ✓     │    │    │   │
│  │  │  │  12   │   23   │   24   │    ✓     │  Branco  │    │    │   │
│  │  │  └───────┴────────┴────────┴──────────┴──────────┘    │    │   │
│  │  │                                                        │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal de Confirmação - Face Diferente da Esperada

```
                ┌──────────────────────────────────────────┐
                │ Confirmar Face da Página           [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Atenção: Sequência não usual         │
                │                                          │
                │  Você selecionou:                        │
                │  • Face: FRENTE                          │
                │  • Será: Página 31 (Nova Folha 16)       │
                │                                          │
                │  Mas o sistema esperava:                 │
                │  • Face: VERSO                           │
                │  • Seria: Página 30 (Completar Folha 15) │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ Situação Resultante:               │  │
                │  │                                    │  │
                │  │ Folha 15 ficará incompleta:        │  │
                │  │ ┌──────────┬──────────┐            │  │
                │  │ │  FRENTE  │  VERSO   │            │  │
                │  │ │ Pág 29   │  Pág 30  │            │  │
                │  │ ├──────────┼──────────┤            │  │
                │  │ │ [imagem] │  [vazio] │            │  │
                │  │ │    ✓     │    ⚠️     │            │  │
                │  │ └──────────┴──────────┘            │  │
                │  │                                    │  │
                │  │ Você precisará:                    │  │
                │  │ • Marcar verso 30 como "em branco" │  │
                │  │ • Ou inserir imagem depois         │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  Tem certeza que deseja continuar?       │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │     [Cancelar]    [Sim, Estou Ciente]    │
                │                                          │
                └──────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Validação - Face Já Ocupada

```
                ┌──────────────────────────────────────────┐
                │ Erro: Face Já Preenchida           [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ✗ Não é possível inserir                │
                │                                          │
                │  A face selecionada já possui imagem:    │
                │                                          │
                │  • Folha: 15                             │
                │  • Face: VERSO                           │
                │  • Página: 30                            │
                │  • Inserido em: 30/11/2025 14:20         │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ [Miniatura da imagem existente]    │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  O que deseja fazer?                     │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │  [Cancelar]  [Substituir]  [Ver Detalhes]│
                │                                          │
                └──────────────────────────────────────────┘
```

#### Estado: Loading Upload

```
┌─────────────────────────────────────────┐
│ Fazendo Upload                          │
├─────────────────────────────────────────┤
│                                         │
│         ⏳ Processando...               │
│                                         │
│  Arquivo: pagina_30.pdf                 │
│  Folha: 15                              │
│  Face: Verso                            │
│  Página: 30                             │
│                                         │
│  [████████████████░░░░] 80%             │
│                                         │
│  Etapas:                                │
│  ✓ Upload do arquivo                    │
│  ✓ Validação de formato                 │
│  ⏳ Processamento de imagem              │
│  ○ OCR (se habilitado)                  │
│  ○ Associação ao livro                  │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 05 - Visualização de Livro (Duplex)

### UC Relacionado
- **UC05:** Visualizar Livro com Paginacao
- **Ator:** Usuario Autenticado

### Layout Desktop - Visualizador Duplex

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro B > Visualizar                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro B - Escrituras (DUPLEX)                                   │   │
│  │                                                [← Voltar] [✏️]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Folha 15 de 150 (Páginas 29-30)                               │   │
│  │                                                                 │   │
│  │  Modo de Visualização: [Folha Completa ▼]                      │   │
│  │  Opções: ○ Folha   ◉ Página Única   ○ Miniaturas              │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │                                                           │ │   │
│  │  │  ┌──────────────────────┬──────────────────────┐         │ │   │
│  │  │  │       FRENTE         │        VERSO         │         │ │   │
│  │  │  │      Página 29       │       Página 30      │         │ │   │
│  │  │  ├──────────────────────┼──────────────────────┤         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │   [Imagem da         │   [Imagem do         │         │ │   │
│  │  │  │    Frente            │    Verso             │         │ │   │
│  │  │  │    Página 29]        │    Página 30]        │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │                      │                      │         │ │   │
│  │  │  │  [🔍 Zoom] [⤢]       │  [🔍 Zoom] [⤢]       │         │ │   │
│  │  │  └──────────────────────┴──────────────────────┘         │ │   │
│  │  │                                                           │ │   │
│  │  └───────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ Navegação:                                             │    │   │
│  │  │                                                        │    │   │
│  │  │  [<< Primeira]  [< Folha Anterior]  Folha: [___]      │    │   │
│  │  │                                                        │    │   │
│  │  │  [Próxima Folha >]  [Última >>]         [🔍 Buscar]   │    │   │
│  │  │                                                        │    │   │
│  │  │  Atalhos: ← → (Folhas)  ↑ ↓ (Páginas)                │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ Informações da Folha:                                  │    │   │
│  │  │                                                        │    │   │
│  │  │  Folha: 15                                             │    │   │
│  │  │  Páginas: 29 (Frente), 30 (Verso)                     │    │   │
│  │  │  Status: ✓ Completa                                    │    │   │
│  │  │  Data Inserção Frente: 30/11/2025 14:20               │    │   │
│  │  │  Data Inserção Verso: 30/11/2025 14:25                │    │   │
│  │  │  Inserido por: João Silva                              │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Visualizador Página Única

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Folha 15 (Páginas 29-30)                                              │
│                                                                         │
│  Modo: ○ Folha   ◉ Página Única   ○ Miniaturas                        │
│                                                                         │
│  Página Atual: [29 ▼]  (Opções: 29 - Frente, 30 - Verso)              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    PÁGINA 29 (FRENTE)                           │   │
│  │                       Folha 15                                  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                    [Imagem da Página 29]                        │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │                                                                 │   │
│  │  [🔍 Zoom +] [🔍 Zoom -] [↻ Rotacionar] [⤢ Tela Cheia]        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [<< Pág Anterior (Pág 28 - Verso)]    [Próxima Pág (Pág 30 - Verso) >>]│
│                                                                         │
│  ℹ️ Página 29 - FRENTE da Folha 15                                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Visualizador Miniaturas

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Livro B - Escrituras (DUPLEX)                                         │
│                                                                         │
│  Modo: ○ Folha   ○ Página Única   ◉ Miniaturas                        │
│                                                                         │
│  Agrupamento: [Por Folha ▼]  (Opções: Por Folha, Por Página)          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐     │   │
│  │  │ Folha 13       │ │ Folha 14       │ │ Folha 15       │     │   │
│  │  │                │ │                │ │                │     │   │
│  │  │ ┌────┬────┐    │ │ ┌────┬────┐    │ │ ┌────┬────┐    │     │   │
│  │  │ │ 25 │ 26 │    │ │ │ 27 │ 28 │    │ │ │ 29 │ 30 │    │     │   │
│  │  │ │ F  │ V  │    │ │ │ F  │ V  │    │ │ │ F  │ V  │    │     │   │
│  │  │ │[th]│[th]│    │ │ │[th]│[th]│    │ │ │[th]│[th]│    │     │   │
│  │  │ └────┴────┘    │ │ └────┴────┘    │ │ └────┴────┘    │     │   │
│  │  │                │ │                │ │                │     │   │
│  │  │ ✓ Completa     │ │ ✓ Completa     │ │ ✓ Completa     │     │   │
│  │  │ [Abrir]        │ │ [Abrir]        │ │ [Abrir]        │     │   │
│  │  └────────────────┘ └────────────────┘ └────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐     │   │
│  │  │ Folha 16       │ │ Folha 17       │ │ Folha 18       │     │   │
│  │  │                │ │                │ │                │     │   │
│  │  │ ┌────┬────┐    │ │ ┌────┬────┐    │ │ ┌────┬────┐    │     │   │
│  │  │ │ 31 │ 32 │    │ │ │ 33 │ 34 │    │ │ │ 35 │ 36 │    │     │   │
│  │  │ │ F  │ V  │    │ │ │ F  │ V  │    │ │ │ F  │ V  │    │     │   │
│  │  │ │[th]│[th]│    │ │ │[th]│ ⚠️  │    │ │ │[th]│ -- │    │     │   │
│  │  │ └────┴────┘    │ │ └────┴────┘    │ │ └────┴────┘    │     │   │
│  │  │                │ │                │ │                │     │   │
│  │  │ ✓ Completa     │ │ ⚠️ V. Branco    │ │ 🔶 Parcial     │     │   │
│  │  │ [Abrir]        │ │ [Abrir]        │ │ [Abrir]        │     │   │
│  │  └────────────────┘ └────────────────┘ └────────────────┘     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Legenda:                                                              │
│  ✓ Completa   ⚠️ Verso em Branco   🔶 Parcial (falta verso)             │
│                                                                         │
│  Mostrando 6 de 150 folhas       [1] [2] [3] ... [25] »               │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile - Visualizador Duplex

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Livro B - Escrituras      │
│                           │
│ Folha 15 (Pág 29-30)      │
│                           │
│ Modo: [Folha   ▼]         │
│                           │
│ ┌───────────────────────┐ │
│ │ FRENTE - Página 29    │ │
│ │                       │ │
│ │                       │ │
│ │   [Imagem da          │ │
│ │    Página]            │ │
│ │                       │ │
│ │                       │ │
│ │ [🔍] [⤢]              │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ VERSO - Página 30     │ │
│ │                       │ │
│ │                       │ │
│ │   [Imagem da          │ │
│ │    Página]            │ │
│ │                       │ │
│ │                       │ │
│ │ [🔍] [⤢]              │ │
│ └───────────────────────┘ │
│                           │
│ [<< Anterior] [Próxima >>]│
│                           │
│ ℹ️ Folha 15 de 150         │
│                           │
└───────────────────────────┘
```

---

## Tela 06 - Marcar Verso em Branco

### UC Relacionado
- **UC04:** Marcar Verso em Branco
- **Ator:** Operador/Escrevente

### Layout Desktop - Gerenciar Folha Parcial

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro B > Folha 15                        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Gerenciar Folha 15                              [← Voltar]      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Esta folha está PARCIAL (somente frente preenchida)        │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │                    Folha 15                            │    │   │
│  │  ├────────────────────────────────────────────────────────┤    │   │
│  │  │                                                        │    │   │
│  │  │  ┌──────────────────────┬──────────────────────┐      │    │   │
│  │  │  │       FRENTE         │        VERSO         │      │    │   │
│  │  │  │      Página 29       │       Página 30      │      │    │   │
│  │  │  ├──────────────────────┼──────────────────────┤      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  │   [Miniatura da      │     ┌──────────┐    │      │    │   │
│  │  │  │    Página 29         │     │          │    │      │    │   │
│  │  │  │    Inserida]         │     │  VAZIO   │    │      │    │   │
│  │  │  │                      │     │          │    │      │    │   │
│  │  │  │                      │     └──────────┘    │      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  │   ✓ PREENCHIDA       │   ⚠️ PENDENTE        │      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  │   30/11/25 14:20     │                      │      │    │   │
│  │  │  │   João Silva         │   [Inserir Imagem]   │      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  │                      │  [Marcar em Branco]  │      │    │   │
│  │  │  │                      │                      │      │    │   │
│  │  │  └──────────────────────┴──────────────────────┘      │    │   │
│  │  │                                                        │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ ℹ️ Informações sobre Verso em Branco                   │    │   │
│  │  │                                                        │    │   │
│  │  │ Se o verso físico da folha não possui conteúdo,       │    │   │
│  │  │ você pode marcá-lo como "em branco" para:             │    │   │
│  │  │                                                        │    │   │
│  │  │ • Indicar que a folha está completa                   │    │   │
│  │  │ • Permitir avançar para a próxima folha               │    │   │
│  │  │ • Manter registro de que não há conteúdo              │    │   │
│  │  │                                                        │    │   │
│  │  │ Esta marcação pode ser revertida posteriormente.      │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal de Confirmação - Marcar Verso em Branco

```
                ┌──────────────────────────────────────────┐
                │ Marcar Verso como Branco           [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  Confirmar marcação                      │
                │                                          │
                │  Você está marcando como "em branco":    │
                │                                          │
                │  • Folha: 15                             │
                │  • Face: VERSO                           │
                │  • Página: 30                            │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ Isto indica que o verso físico da  │  │
                │  │ folha não possui conteúdo a ser    │  │
                │  │ digitalizado.                      │  │
                │  │                                    │  │
                │  │ A folha 15 será considerada        │  │
                │  │ completa e você poderá avançar     │  │
                │  │ para a folha 16.                   │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  Motivo (opcional):                      │
                │  [________________________________]       │
                │  [________________________________]       │
                │                                          │
                │  Ex: "Verso sem escrita", "Folha com     │
                │  conteúdo apenas na frente"              │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │      [Cancelar]    [Confirmar Marcação]  │
                │                                          │
                └──────────────────────────────────────────┘
```

### Estado Após Marcação

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Folha 15 - Status: ✓ COMPLETA                                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────────┬──────────────────────┐                       │
│  │       FRENTE         │        VERSO         │                       │
│  │      Página 29       │       Página 30      │                       │
│  ├──────────────────────┼──────────────────────┤                       │
│  │                      │                      │                       │
│  │   [Miniatura da      │     ┌──────────┐    │                       │
│  │    Página 29]        │     │          │    │                       │
│  │                      │     │  BRANCO  │    │                       │
│  │                      │     │          │    │                       │
│  │                      │     └──────────┘    │                       │
│  │                      │                      │                       │
│  │   ✓ PREENCHIDA       │   ✓ EM BRANCO       │                       │
│  │                      │                      │                       │
│  │   30/11/25 14:20     │   30/11/25 14:30     │                       │
│  │   João Silva         │   João Silva         │                       │
│  │                      │                      │                       │
│  │                      │  [Reverter Marcação] │                       │
│  │                      │  [Inserir Imagem]    │                       │
│  └──────────────────────┴──────────────────────┘                       │
│                                                                         │
│  ℹ️ Folha completa. Verso marcado como branco em 30/11/2025 14:30      │
│  Motivo: "Verso sem escrita"                                           │
│                                                                         │
│  [← Folha Anterior]                            [Próxima Folha →]       │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 07 - Validação de Sequência (Erro)

### UC Relacionado
- **UC03:** Validar Sequencia Frente-Verso
- **Ator:** Sistema (automatico)

### Modal de Erro - Sequência Quebrada

```
                ┌──────────────────────────────────────────┐
                │ Erro: Sequência Inválida           [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ✗ Não é possível inserir esta página    │
                │                                          │
                │  Tentativa:                              │
                │  • Inserir Página 33 (Frente - Folha 17) │
                │                                          │
                │  Problema detectado:                     │
                │  • Folha 16 está incompleta              │
                │  • Página 32 (Verso) ainda não inserida  │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ Situação Atual:                    │  │
                │  │                                    │  │
                │  │ Folha 15: ✓ Completa (Pág 29-30)  │  │
                │  │                                    │  │
                │  │ Folha 16: ⚠️ Parcial               │  │
                │  │ ┌──────────┬──────────┐            │  │
                │  │ │  FRENTE  │  VERSO   │            │  │
                │  │ │ Pág 31   │  Pág 32  │            │  │
                │  │ ├──────────┼──────────┤            │  │
                │  │ │ [imagem] │  [vazio] │ ← FALTA    │  │
                │  │ │    ✓     │    ✗     │            │  │
                │  │ └──────────┴──────────┘            │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  O que você precisa fazer:               │
                │                                          │
                │  1. Inserir Página 32 (Verso da Folha 16)│
                │     ou                                   │
                │  2. Marcar Página 32 como "em branco"    │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │  [Voltar]  [Ir para Folha 16]            │
                │                                          │
                └──────────────────────────────────────────┘
```

### Modal de Alerta - Permitir Lacuna com Justificativa

```
                ┌──────────────────────────────────────────┐
                │ Permitir Lacuna na Sequência       [×]   │
                ├──────────────────────────────────────────┤
                │                                          │
                │  ⚠️ Sequência não usual detectada        │
                │                                          │
                │  Você está tentando:                     │
                │  • Inserir Página 35 (Frente - Folha 18) │
                │                                          │
                │  Mas existe lacuna:                      │
                │  • Folha 17, Página 34 (Verso) - VAZIA   │
                │                                          │
                │  ┌────────────────────────────────────┐  │
                │  │ Esta ação criará uma lacuna na     │  │
                │  │ sequência de páginas.              │  │
                │  │                                    │  │
                │  │ Para prosseguir, é necessário      │  │
                │  │ justificar o motivo.               │  │
                │  └────────────────────────────────────┘  │
                │                                          │
                │  Justificativa (obrigatória) *:          │
                │  [________________________________]       │
                │  [________________________________]       │
                │  [________________________________]       │
                │                                          │
                │  Exemplos:                               │
                │  • "Folha rasgada, sem conteúdo"         │
                │  • "Página pulada no livro físico"       │
                │  • "Verso ilegível, descartado"          │
                │                                          │
                │  ☑ Registrar observação no log           │
                │  ☑ Alertar supervisor                    │
                │                                          │
                ├──────────────────────────────────────────┤
                │                                          │
                │  [Cancelar]  [Voltar]  [Permitir Lacuna] │
                │                                          │
                └──────────────────────────────────────────┘
```

---

## Estados da Tela - Folhas com Diferentes Status

### Estado: Folha Completa (Ambas Faces)

```
┌──────────────────────────────────────┐
│ Folha 14                             │
├──────────────────────────────────────┤
│                                      │
│  ┌──────────┬──────────┐             │
│  │  FRENTE  │  VERSO   │             │
│  │ Pág 27   │  Pág 28  │             │
│  ├──────────┼──────────┤             │
│  │ [imagem] │ [imagem] │             │
│  │    ✓     │    ✓     │             │
│  └──────────┴──────────┘             │
│                                      │
│  Status: ✓ COMPLETA                  │
│  Frente: 30/11/25 10:15              │
│  Verso: 30/11/25 10:20               │
│                                      │
└──────────────────────────────────────┘
```

### Estado: Folha Parcial (Só Frente)

```
┌──────────────────────────────────────┐
│ Folha 18                             │
├──────────────────────────────────────┤
│                                      │
│  ┌──────────┬──────────┐             │
│  │  FRENTE  │  VERSO   │             │
│  │ Pág 35   │  Pág 36  │             │
│  ├──────────┼──────────┤             │
│  │ [imagem] │  [vazio] │             │
│  │    ✓     │    ⚠️     │             │
│  └──────────┴──────────┘             │
│                                      │
│  Status: 🔶 PARCIAL                  │
│  Frente: 30/11/25 15:30              │
│  Verso: Aguardando...                │
│                                      │
│  [Inserir Verso] [Marcar em Branco]  │
│                                      │
└──────────────────────────────────────┘
```

### Estado: Folha com Verso em Branco

```
┌──────────────────────────────────────┐
│ Folha 17                             │
├──────────────────────────────────────┤
│                                      │
│  ┌──────────┬──────────┐             │
│  │  FRENTE  │  VERSO   │             │
│  │ Pág 33   │  Pág 34  │             │
│  ├──────────┼──────────┤             │
│  │ [imagem] │  ┌────┐  │             │
│  │          │  │ -- │  │             │
│  │    ✓     │  └────┘  │             │
│  │          │ EM BRANCO│             │
│  └──────────┴──────────┘             │
│                                      │
│  Status: ✓ COMPLETA (Verso Branco)   │
│  Frente: 30/11/25 14:00              │
│  Verso: Marcado branco 14:05         │
│  Motivo: "Sem conteúdo"              │
│                                      │
│  [Reverter] [Inserir Imagem]         │
│                                      │
└──────────────────────────────────────┘
```

---

## Toast Notifications

### Sucesso - Upload

```
┌─────────────────────────────────┐
│ ✓ Página inserida com sucesso   │
│                                 │
│ Folha 15, Página 30 (Verso)     │
│ [×]                             │
└─────────────────────────────────┘
```

### Sucesso - Verso Marcado como Branco

```
┌─────────────────────────────────┐
│ ✓ Verso marcado como branco     │
│                                 │
│ Folha 15, Página 30             │
│ [×]                             │
└─────────────────────────────────┘
```

### Erro - Validação

```
┌─────────────────────────────────┐
│ ✗ Sequência inválida            │
│                                 │
│ Complete Folha 16 primeiro      │
│ [×]                             │
└─────────────────────────────────┘
```

### Aviso - Lacuna Permitida

```
┌─────────────────────────────────┐
│ ⚠ Lacuna registrada              │
│                                 │
│ Pág 34 pulada (justificada)     │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Indicador de Face

```
┌─────────────────┐
│ FRENTE          │
│ Página 29       │
│ ◀ Ímpar         │
└─────────────────┘

┌─────────────────┐
│ VERSO           │
│ Página 30       │
│ ▶ Par           │
└─────────────────┘
```

### Indicador de Status da Folha

```
Status: ✓ COMPLETA       (Verde)
Status: 🔶 PARCIAL        (Laranja)
Status: ⚠️ VERSO BRANCO   (Azul)
Status: ✗ VAZIA          (Cinza)
```

### Breadcrumb de Navegação

```
Home > Livros > Livro B > Folha 15 > Página 29
```

### Calculadora de Página/Folha

```
┌─────────────────────────────────┐
│ 🧮 Calculadora                  │
├─────────────────────────────────┤
│                                 │
│ Folha: [15]                     │
│                                 │
│ Frente → Página: 29             │
│ Verso  → Página: 30             │
│                                 │
│ Ou insira a página:             │
│ Página: [30]                    │
│                                 │
│ Folha: 15 (Verso)               │
│                                 │
└─────────────────────────────────┘
```

---

## Responsividade

### Mobile - Upload com Indicação de Face

```
┌───────────────────────────┐
│ Upload - Livro B          │
├───────────────────────────┤
│                           │
│ Modo: DUPLEX              │
│                           │
│ Folha Atual: 15           │
│                           │
│ ┌───────────────────────┐ │
│ │ FRENTE - Pág 29       │ │
│ │ [thumb] ✓             │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ VERSO - Pág 30        │ │
│ │ [vazio] ⚠️             │ │
│ └───────────────────────┘ │
│                           │
│ Próxima: Pág 30 (Verso)   │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │   Toque para          │ │
│ │   selecionar          │ │
│ │   arquivo             │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ Esta imagem é:            │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ FRENTE (Pág 31)     │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ◉ VERSO (Pág 30)      │ │
│ │ [Sugerido]            │ │
│ └───────────────────────┘ │
│                           │
│ [Cancelar]  [Enviar]      │
│                           │
└───────────────────────────┘
```

### Mobile - Visualizar Folha

```
┌───────────────────────────┐
│ Folha 15                  │
├───────────────────────────┤
│                           │
│ Páginas 29-30             │
│                           │
│ ┌───────────────────────┐ │
│ │ FRENTE                │ │
│ │ Página 29             │ │
│ │                       │ │
│ │ [Imagem               │ │
│ │  da Página]           │ │
│ │                       │ │
│ │ [🔍] [⤢]              │ │
│ └───────────────────────┘ │
│                           │
│ [Swipe para ver verso ↓]  │
│                           │
│ ┌───────────────────────┐ │
│ │ VERSO                 │ │
│ │ Página 30             │ │
│ │                       │ │
│ │ [Imagem               │ │
│ │  da Página]           │ │
│ │                       │ │
│ │ [🔍] [⤢]              │ │
│ └───────────────────────┘ │
│                           │
│ Status: ✓ Completa        │
│                           │
│ [← Ant.] [Próx. →]        │
│                           │
└───────────────────────────┘
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** Angular
- **UI Library:** Angular Material ou Fuse Components
- **Upload:** ng2-file-upload ou ngx-dropzone
- **Visualização:** ng2-pdf-viewer ou ngx-extended-pdf-viewer
- **Zoom/Pan:** panzoom ou ng2-img-zoom

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Verde: Completa/Sucesso
  - Laranja: Parcial/Aviso
  - Azul: Em Branco/Info
  - Vermelho: Erro
  - Cinza: Vazio/Desabilitado
- **Tipografia:** Roboto (padrão Material Design)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Validação de face obrigatória em livros DUPLEX
- [ ] Sugestão inteligente de face baseada em contexto
- [ ] Feedback visual imediato do status da folha
- [ ] Calculadora de página/folha visível
- [ ] Preview antes de confirmar upload
- [ ] Confirmação para ações que quebram sequência
- [ ] Registro de justificativas para lacunas
- [ ] Visualização lado a lado (frente/verso) em desktop
- [ ] Swipe vertical para alternar faces em mobile
- [ ] Indicadores claros de status (completa/parcial/branco)
- [ ] Opção de reverter marcação de verso em branco
- [ ] Miniaturas com indicação visual de status
- [ ] Navegação por folha ou por página
- [ ] Breadcrumb sempre visível

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
