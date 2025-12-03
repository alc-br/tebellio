# Wireframes - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF063 - Fechamento de Livro]
**UC Relacionado:** [UC-RF063]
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
[Tela 01 - Visualizar Livro Aberto]
         │
         ├─→ [Fechar Livro] ──→ [Tela 02 - Resumo de Fechamento]
         │                                  │
         │                                  └─→ [Confirmar] ──→ [Tela 03 - Termo Gerado]
         │
[Tela 04 - Visualizar Livro Fechado]
         │
         ├─→ [Reabrir Livro] ──→ [Tela 05 - Solicitar Reabertura]
         │                                  │
         │                                  └─→ [Enviar] ──→ [Aguarda Aprovação]
         │
         ├─→ [Retificar Ato] ──→ [Tela 06 - Registrar Retificação]
         │
         └─→ [Arquivar Livro] ──→ [Tela 07 - Confirmar Arquivamento]
```

---

## Tela 01 - Visualizar Livro (Status: ABERTO)

### UC Relacionado
- **UC01:** Fechar Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Livro A-2025          │
│                                                 [✏️ Editar]  [🗑️ Excluir]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro A - Nascimentos (2025)                                   │   │
│  │                                                         ● ABERTO│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─── Abas ─────────────────────────────────────────────────┐  │   │
│  │  │ [● Geral] [Atos] [Estatísticas] [Configurações]          │  │   │
│  │  ├───────────────────────────────────────────────────────────┤  │   │
│  │  │                                                           │  │   │
│  │  │  Informações do Livro                                    │  │   │
│  │  │  ────────────────────                                    │  │   │
│  │  │                                                           │  │   │
│  │  │  Código:          A                                      │  │   │
│  │  │  Tipo:            Livro de Registro de Nascimentos       │  │   │
│  │  │  Competência:     CIVIL                                  │  │   │
│  │  │  Número:          2025                                   │  │   │
│  │  │  Status:          ● ABERTO                               │  │   │
│  │  │                                                           │  │   │
│  │  │  Data Abertura:   02/01/2025                             │  │   │
│  │  │  Termo Abertura:  Termo-A-2025-Abertura.pdf              │  │   │
│  │  │                                                           │  │   │
│  │  │  Estatísticas de Uso                                     │  │   │
│  │  │  ───────────────────                                     │  │   │
│  │  │                                                           │  │   │
│  │  │  Primeiro Ato:    N° 001 - 05/01/2025                    │  │   │
│  │  │  Último Ato:      N° 847 - 28/11/2025                    │  │   │
│  │  │  Total de Atos:   847 atos registrados                   │  │   │
│  │  │                                                           │  │   │
│  │  │  Folhas:          850 de 1000 utilizadas (85%)           │  │   │
│  │  │  [████████████████░░░░] 85%                              │  │   │
│  │  │                                                           │  │   │
│  │  │  Páginas:         1700 preenchidas                       │  │   │
│  │  │  Pendências:      3 atos em rascunho ⚠️                  │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌───────────────────────────────────────────────────┐   │  │   │
│  │  │  │ ⚠️ Ações Disponíveis                              │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  │  [🔒 Fechar Livro]      [📋 Ver Atos]            │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  │  ℹ️ O fechamento impede novas inserções.         │   │  │   │
│  │  │  │     Retificações ainda serão permitidas.         │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  └───────────────────────────────────────────────────┘   │  │   │
│  │  │                                                           │  │   │
│  │  │  Auditoria                                               │  │   │
│  │  │  ─────────                                               │  │   │
│  │  │                                                           │  │   │
│  │  │  Criado em:       02/01/2025 08:00                       │  │   │
│  │  │  Criado por:      João Silva (admin@cartorio.com)        │  │   │
│  │  │  Última alteração: 28/11/2025 16:45                      │  │   │
│  │  │  Alterado por:    Maria Santos (maria@cartorio.com)      │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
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
│ Livro A-2025              │
│ ● ABERTO                  │
│                           │
│ ┌───────────────────────┐ │
│ │ Informações           │ │
│ ├───────────────────────┤ │
│ │                       │ │
│ │ Código: A             │ │
│ │ Tipo: Nascimentos     │ │
│ │ Competência: CIVIL    │ │
│ │                       │ │
│ │ Primeiro: 001         │ │
│ │ Último: 847           │ │
│ │ Total: 847 atos       │ │
│ │                       │ │
│ │ Folhas: 850/1000      │ │
│ │ [████████░░] 85%      │ │
│ │                       │ │
│ │ ⚠️ 3 atos pendentes   │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ [🔒 Fechar Livro]         │
│ [📋 Ver Atos]             │
│                           │
└───────────────────────────┘
```

---

## Tela 02 - Resumo de Fechamento

### UC Relacionado
- **UC01:** Fechar Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Fechar Livro A-2025   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Fechamento de Livro                                     [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Atenção: Esta ação bloqueará novas inserções no livro      │   │
│  │                                                                 │   │
│  │  Resumo do Livro                                               │   │
│  │  ───────────────                                               │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Livro A - Nascimentos (2025)                            │  │   │
│  │  │                                                          │  │   │
│  │  │ Código:          A                                      │  │   │
│  │  │ Competência:     CIVIL                                  │  │   │
│  │  │ Status Atual:    ● ABERTO                               │  │   │
│  │  │                                                          │  │   │
│  │  │ Primeiro Ato:    N° 001 - 05/01/2025                    │  │   │
│  │  │ Último Ato:      N° 847 - 28/11/2025                    │  │   │
│  │  │ Total de Atos:   847 atos registrados                   │  │   │
│  │  │                                                          │  │   │
│  │  │ Folhas Utilizadas:  850 de 1000 (85%)                   │  │   │
│  │  │ Páginas Preenchidas: 1700                               │  │   │
│  │  │ Folhas em Branco:   150 (serão inutilizadas)            │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Validações Pré-Fechamento                                     │   │
│  │  ─────────────────────────                                     │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✗ Atos Pendentes (BLOQUEANTE)                           │  │   │
│  │  │                                                          │  │   │
│  │  │   ⚠️ Existem 3 atos em rascunho:                        │  │   │
│  │  │      • Ato N° 845 - Criado em 27/11/2025                │  │   │
│  │  │      • Ato N° 846 - Criado em 27/11/2025                │  │   │
│  │  │      • Ato N° 848 - Criado em 28/11/2025                │  │   │
│  │  │                                                          │  │   │
│  │  │   ⚠️ Finalize ou remova estes atos antes de fechar.     │  │   │
│  │  │                                                          │  │   │
│  │  │   [📋 Ver Atos Pendentes]                               │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Digitalização (OPCIONAL)                              │  │   │
│  │  │   Todos os atos estão digitalizados (847/847)           │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Assinaturas (OPCIONAL)                                │  │   │
│  │  │   Todos os atos estão assinados (847/847)               │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ Lacunas de Numeração (ALERTA)                        │  │   │
│  │  │   Não foram detectadas lacunas na sequência.            │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Não é possível fechar o livro com pendências bloqueantes   │   │
│  │                                                                 │   │
│  │                    [Cancelar]    [Fechar Livro] (desabilitado) │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Sem Pendências (Fechamento Habilitado)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Fechar Livro A-2025   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Fechamento de Livro                                     [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Atenção: Esta ação bloqueará novas inserções no livro      │   │
│  │                                                                 │   │
│  │  Resumo do Livro                                               │   │
│  │  ───────────────                                               │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Livro A - Nascimentos (2025)                            │  │   │
│  │  │                                                          │  │   │
│  │  │ Código:          A                                      │  │   │
│  │  │ Competência:     CIVIL                                  │  │   │
│  │  │ Status Atual:    ● ABERTO                               │  │   │
│  │  │                                                          │  │   │
│  │  │ Primeiro Ato:    N° 001 - 05/01/2025                    │  │   │
│  │  │ Último Ato:      N° 850 - 01/12/2025                    │  │   │
│  │  │ Total de Atos:   850 atos registrados                   │  │   │
│  │  │                                                          │  │   │
│  │  │ Folhas Utilizadas:  850 de 1000 (85%)                   │  │   │
│  │  │ Páginas Preenchidas: 1700                               │  │   │
│  │  │ Folhas em Branco:   150 (serão inutilizadas)            │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Validações Pré-Fechamento                                     │   │
│  │  ─────────────────────────                                     │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Atos Pendentes                                        │  │   │
│  │  │   Todos os atos estão finalizados                       │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Digitalização                                         │  │   │
│  │  │   Todos os atos estão digitalizados (850/850)           │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Assinaturas                                           │  │   │
│  │  │   Todos os atos estão assinados (850/850)               │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Lacunas de Numeração                                  │  │   │
│  │  │   Não foram detectadas lacunas na sequência.            │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Motivo do Fechamento *                                        │   │
│  │  [Selecione um motivo                                  ▼]      │   │
│  │                                                                 │   │
│  │  Observações (opcional)                                        │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ℹ️ Ao confirmar:                                        │  │   │
│  │  │                                                          │  │   │
│  │  │ • O livro será fechado para novas inserções             │  │   │
│  │  │ • Retificações ainda serão permitidas                   │  │   │
│  │  │ • Um Termo de Encerramento será gerado automaticamente  │  │   │
│  │  │ • As 150 folhas em branco serão marcadas como           │  │   │
│  │  │   inutilizadas                                          │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                    [Cancelar]              [Fechar Livro]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown: Motivos de Fechamento

```
┌─────────────────────────────────────┐
│ Motivo do Fechamento *              │
│ [Selecione um motivo          ▼]    │
│ ┌─────────────────────────────────┐ │
│ │ LIMITE_FOLHAS                   │ │
│ │ ENCERRAMENTO_ANUAL              │ │
│ │ SUBSTITUICAO                    │ │
│ │ ORDEM_JUDICIAL                  │ │
│ │ OUTRO                           │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘
```

---

## Modal - Confirmação de Fechamento

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Fechamento de Livro         [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Atenção!                                │
                │                                             │
                │  Tem certeza que deseja FECHAR este livro?  │
                │                                             │
                │  Livro: A - Nascimentos (2025)              │
                │  Motivo: Limite de Folhas                   │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Após o fechamento:                  │    │
                │  │                                     │    │
                │  │ ✓ Novas inserções serão bloqueadas │    │
                │  │ ✓ Retificações permitidas          │    │
                │  │ ✓ Termo gerado automaticamente     │    │
                │  │ ⚠️ Ação registrada na auditoria    │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]    [Sim, Fechar Livro]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 03 - Termo de Encerramento Gerado

### UC Relacionado
- **UC02:** Gerar Termo de Encerramento
- **Ator:** Sistema (automático)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Livro A-2025          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro Fechado com Sucesso!                              [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                          ✓                                      │   │
│  │                                                                 │   │
│  │           Livro A - Nascimentos (2025)                          │   │
│  │              foi fechado com sucesso!                           │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Resumo do Fechamento                                    │  │   │
│  │  │                                                          │  │   │
│  │  │ Data/Hora:        01/12/2025 14:30:45                   │  │   │
│  │  │ Responsável:      João Silva (admin@cartorio.com)       │  │   │
│  │  │ Motivo:           Limite de Folhas                      │  │   │
│  │  │                                                          │  │   │
│  │  │ Total de Atos:    850 atos registrados                  │  │   │
│  │  │ Período:          05/01/2025 a 01/12/2025               │  │   │
│  │  │ Folhas Utilizadas: 850 de 1000 (85%)                    │  │   │
│  │  │ Folhas Inutilizadas: 150                                │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Termo de Encerramento                                         │   │
│  │  ─────────────────────                                         │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ 📄 Termo-Encerramento-A-2025.pdf                        │  │   │
│  │  │                                                          │  │   │
│  │  │ Gerado em: 01/12/2025 14:30:45                          │  │   │
│  │  │ Tamanho: 245 KB                                         │  │   │
│  │  │ Páginas: 1                                              │  │   │
│  │  │                                                          │  │   │
│  │  │ Status: ⚠️ Pendente de Assinatura Digital               │  │   │
│  │  │                                                          │  │   │
│  │  │ [📥 Baixar PDF]  [👁️ Visualizar]  [✍️ Assinar]          │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Preview do Termo                                              │   │
│  │  ────────────────                                              │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │                                                          │  │   │
│  │  │            TERMO DE ENCERRAMENTO                        │  │   │
│  │  │                                                          │  │   │
│  │  │  Contém este Livro de Registro de Nascimentos numero    │  │   │
│  │  │  A-2025, da Serie A, 1000 folhas, das quais 850 foram   │  │   │
│  │  │  utilizadas e 150 encontram-se em branco, devidamente   │  │   │
│  │  │  inutilizadas.                                          │  │   │
│  │  │                                                          │  │   │
│  │  │  O primeiro ato foi registrado em 05/01/2025, sob       │  │   │
│  │  │  numero 001, e o ultimo em 01/12/2025, sob numero       │  │   │
│  │  │  850, perfazendo um total de 850 atos registrados.      │  │   │
│  │  │                                                          │  │   │
│  │  │  Encerro o presente livro por ter atingido o limite     │  │   │
│  │  │  de folhas estabelecido.                                │  │   │
│  │  │                                                          │  │   │
│  │  │  São Paulo, 01 de dezembro de 2025.                     │  │   │
│  │  │                                                          │  │   │
│  │  │  _____________________________                          │  │   │
│  │  │  João Silva                                             │  │   │
│  │  │  Oficial de Registro Civil                              │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ℹ️ Próximos Passos:                                     │  │   │
│  │  │                                                          │  │   │
│  │  │ 1. Assinar digitalmente o Termo de Encerramento         │  │   │
│  │  │ 2. Arquivar o livro (opcional)                          │  │   │
│  │  │ 3. Retificações ainda podem ser realizadas              │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                [Ver Livro Fechado]              [OK]            │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Visualizar Livro (Status: FECHADO)

### UC Relacionado
- **UC03:** Reabrir Livro
- **UC04:** Registrar Retificação
- **UC05:** Arquivar Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Livro A-2025          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro A - Nascimentos (2025)                                   │   │
│  │                                                       🔒 FECHADO│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─── Abas ─────────────────────────────────────────────────┐  │   │
│  │  │ [● Geral] [Atos] [Estatísticas] [Termo] [Retificações]   │  │   │
│  │  ├───────────────────────────────────────────────────────────┤  │   │
│  │  │                                                           │  │   │
│  │  │  Informações do Livro                                    │  │   │
│  │  │  ────────────────────                                    │  │   │
│  │  │                                                           │  │   │
│  │  │  Código:          A                                      │  │   │
│  │  │  Tipo:            Livro de Registro de Nascimentos       │  │   │
│  │  │  Competência:     CIVIL                                  │  │   │
│  │  │  Número:          2025                                   │  │   │
│  │  │  Status:          🔒 FECHADO                             │  │   │
│  │  │                                                           │  │   │
│  │  │  Data Abertura:   02/01/2025                             │  │   │
│  │  │  Data Fechamento: 01/12/2025 14:30:45                    │  │   │
│  │  │  Motivo:          Limite de Folhas                       │  │   │
│  │  │  Fechado por:     João Silva                             │  │   │
│  │  │                                                           │  │   │
│  │  │  Estatísticas de Uso                                     │  │   │
│  │  │  ───────────────────                                     │  │   │
│  │  │                                                           │  │   │
│  │  │  Primeiro Ato:    N° 001 - 05/01/2025                    │  │   │
│  │  │  Último Ato:      N° 850 - 01/12/2025                    │  │   │
│  │  │  Total de Atos:   850 atos registrados                   │  │   │
│  │  │                                                           │  │   │
│  │  │  Folhas Utilizadas:  850 de 1000 (85%)                   │  │   │
│  │  │  Folhas Inutilizadas: 150                                │  │   │
│  │  │  Páginas Preenchidas: 1700                               │  │   │
│  │  │                                                           │  │   │
│  │  │  Retificações:    2 retificações registradas             │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌───────────────────────────────────────────────────┐   │  │   │
│  │  │  │ 🔒 Livro Fechado - Ações Disponíveis              │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  │  [🔓 Reabrir Livro]  [📋 Ver Atos]               │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  │  [📦 Arquivar Livro]  [📄 Ver Termo]             │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  │  ℹ️ Novas inserções bloqueadas.                  │   │  │   │
│  │  │  │     Retificações ainda permitidas.               │   │  │   │
│  │  │  │                                                   │   │  │   │
│  │  │  └───────────────────────────────────────────────────┘   │  │   │
│  │  │                                                           │  │   │
│  │  │  Termo de Encerramento                                   │  │   │
│  │  │  ─────────────────────                                   │  │   │
│  │  │                                                           │  │   │
│  │  │  📄 Termo-Encerramento-A-2025.pdf                        │  │   │
│  │  │  Gerado em: 01/12/2025 14:30:45                          │  │   │
│  │  │  Status: ✓ Assinado                                      │  │   │
│  │  │                                                           │  │   │
│  │  │  [📥 Baixar]  [👁️ Visualizar]                            │  │   │
│  │  │                                                           │  │   │
│  │  │  Auditoria                                               │  │   │
│  │  │  ─────────                                               │  │   │
│  │  │                                                           │  │   │
│  │  │  Criado em:       02/01/2025 08:00                       │  │   │
│  │  │  Criado por:      João Silva (admin@cartorio.com)        │  │   │
│  │  │  Fechado em:      01/12/2025 14:30:45                    │  │   │
│  │  │  Fechado por:     João Silva (admin@cartorio.com)        │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Solicitar Reabertura de Livro

### UC Relacionado
- **UC03:** Reabrir Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Reabrir Livro A-2025  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Solicitação de Reabertura de Livro                     [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ ATENÇÃO: A reabertura de livro é uma ação excepcional!     │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ Esta solicitação requer aprovação superior          │  │   │
│  │  │                                                          │  │   │
│  │  │ A reabertura do livro:                                  │  │   │
│  │  │ • Invalida o Termo de Encerramento                      │  │   │
│  │  │ • Permite novas inserções novamente                     │  │   │
│  │  │ • Registra evento detalhado na auditoria                │  │   │
│  │  │ • Pode impactar sequência de livros                     │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Dados do Livro                                                │   │
│  │  ──────────────                                                │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Livro A - Nascimentos (2025)                            │  │   │
│  │  │                                                          │  │   │
│  │  │ Status Atual:     🔒 FECHADO                            │  │   │
│  │  │ Fechado em:       01/12/2025 14:30:45                   │  │   │
│  │  │ Fechado por:      João Silva                            │  │   │
│  │  │ Motivo Fechamento: Limite de Folhas                     │  │   │
│  │  │                                                          │  │   │
│  │  │ Total de Atos:    850                                   │  │   │
│  │  │ Retificações:     2                                     │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Solicitação de Reabertura                                     │   │
│  │  ─────────────────────────                                     │   │
│  │                                                                 │   │
│  │  Motivo da Reabertura *                                        │   │
│  │  [Selecione um motivo                                  ▼]      │   │
│  │                                                                 │   │
│  │  Justificativa Detalhada *                                     │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  0 / 1000 caracteres                                           │   │
│  │  ℹ️ Descreva de forma clara e detalhada a necessidade de       │   │
│  │     reabertura deste livro.                                    │   │
│  │                                                                 │   │
│  │  Documento Comprobatório (Opcional)                            │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │  Arraste o arquivo aqui ou [📎 Selecionar Arquivo]      │  │   │
│  │  │                                                          │  │   │
│  │  │  Formatos aceitos: PDF, JPG, PNG                        │  │   │
│  │  │  Tamanho máximo: 10 MB                                  │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Aprovação Superior                                            │   │
│  │  ──────────────────                                            │   │
│  │                                                                 │   │
│  │  Responsável pela Aprovação *                                  │   │
│  │  [Selecione um Super Admin                             ▼]      │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ℹ️ Após o envio:                                        │  │   │
│  │  │                                                          │  │   │
│  │  │ • A solicitação será enviada para análise               │  │   │
│  │  │ • Você receberá notificação da decisão                  │  │   │
│  │  │ • Em caso de aprovação, o livro será reaberto           │  │   │
│  │  │   automaticamente                                       │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                    [Cancelar]              [Enviar Solicitação] │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown: Motivos de Reabertura

```
┌─────────────────────────────────────┐
│ Motivo da Reabertura *              │
│ [Selecione um motivo          ▼]    │
│ ┌─────────────────────────────────┐ │
│ │ ERRO_FECHAMENTO                 │ │
│ │ ORDEM_JUDICIAL                  │ │
│ │ CORRECAO                        │ │
│ │ COMPLEMENTO                     │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘
```

---

## Modal - Confirmação de Envio de Solicitação

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Solicitação de Reabertura   [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Confirmar Solicitação                   │
                │                                             │
                │  Livro: A - Nascimentos (2025)              │
                │  Motivo: Erro de Fechamento                 │
                │                                             │
                │  A solicitação será enviada para:           │
                │  Maria Costa (Super Admin)                  │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Após o envio:                       │    │
                │  │                                     │    │
                │  │ • Aguarde análise do aprovador     │    │
                │  │ • Você receberá notificação        │    │
                │  │ • Status: Pendente de Aprovação    │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │           [Cancelar]    [Confirmar Envio]   │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 06 - Registrar Retificação em Livro Fechado

### UC Relacionado
- **UC04:** Registrar Retificação
- **Ator:** Escrevente/Registrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro A-2025 > Ato 123 > Retificar       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Registrar Retificação                                   [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Livro Fechado: Retificações permitidas                     │   │
│  │                                                                 │   │
│  │  Ato Original                                                  │   │
│  │  ───────────                                                   │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Livro: A - Nascimentos (2025) - 🔒 FECHADO              │  │   │
│  │  │                                                          │  │   │
│  │  │ Número do Ato:  123                                     │  │   │
│  │  │ Data Registro:  15/03/2025                              │  │   │
│  │  │ Tipo:           Nascimento                              │  │   │
│  │  │ Registrado:     José da Silva                           │  │   │
│  │  │                                                          │  │   │
│  │  │ [👁️ Ver Ato Completo]                                   │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Dados da Retificação                                          │   │
│  │  ────────────────────                                          │   │
│  │                                                                 │   │
│  │  Tipo de Retificação *                                         │   │
│  │  [Selecione o tipo                                     ▼]      │   │
│  │                                                                 │   │
│  │  Fundamento Legal *                                            │   │
│  │  [_________________________________________________________]    │   │
│  │  ℹ️ Ex: Lei 6.015/73, Art. 110                                 │   │
│  │                                                                 │   │
│  │  Descrição da Alteração *                                      │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  0 / 500 caracteres                                            │   │
│  │  ℹ️ Descreva de forma clara a alteração a ser realizada        │   │
│  │                                                                 │   │
│  │  Campo a Retificar *                                           │   │
│  │  [Selecione o campo                                    ▼]      │   │
│  │                                                                 │   │
│  │  Valor Anterior *                                              │   │
│  │  [_________________________________________________________]    │   │
│  │                                                                 │   │
│  │  Valor Corrigido *                                             │   │
│  │  [_________________________________________________________]    │   │
│  │                                                                 │   │
│  │  Número do Processo (Se judicial)                              │   │
│  │  [_____________________]                                       │   │
│  │                                                                 │   │
│  │  Documento Base (Opcional)                                     │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │  Arraste o arquivo aqui ou [📎 Selecionar Arquivo]      │  │   │
│  │  │                                                          │  │   │
│  │  │  Formatos: PDF, JPG, PNG | Máximo: 10 MB                │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ℹ️ Importante:                                          │  │   │
│  │  │                                                          │  │   │
│  │  │ • A retificação será vinculada ao ato original          │  │   │
│  │  │ • Um novo registro será criado no livro corrente        │  │   │
│  │  │ • O histórico completo ficará disponível                │  │   │
│  │  │ • Todas as alterações são auditadas                     │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                    [Cancelar]              [Registrar Retificação]│
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Dropdown: Tipos de Retificação

```
┌─────────────────────────────────────┐
│ Tipo de Retificação *               │
│ [Selecione o tipo             ▼]    │
│ ┌─────────────────────────────────┐ │
│ │ ADMINISTRATIVA                  │ │
│ │ JUDICIAL                        │ │
│ │ AVERBACAO                       │ │
│ │ CANCELAMENTO                    │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘
```

---

## Modal - Confirmação de Retificação

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Retificação                 [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Confirmar Retificação                   │
                │                                             │
                │  Ato: N° 123 - Livro A-2025                 │
                │  Tipo: Retificação Administrativa           │
                │                                             │
                │  Campo:    Nome do Registrado               │
                │  De:       José da Silva                    │
                │  Para:     José dos Santos Silva            │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Esta retificação irá:               │    │
                │  │                                     │    │
                │  │ • Criar registro no livro corrente │    │
                │  │ • Vincular ao ato original         │    │
                │  │ • Registrar na auditoria           │    │
                │  │ • Notificar responsáveis           │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │           [Cancelar]    [Confirmar]         │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 07 - Arquivar Livro

### UC Relacionado
- **UC05:** Arquivar Livro
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livros > Arquivar Livro A-2025 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Arquivamento de Livro                                   [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Arquivar livro: mover para área histórica de consulta      │   │
│  │                                                                 │   │
│  │  Dados do Livro                                                │   │
│  │  ──────────────                                                │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Livro A - Nascimentos (2025)                            │  │   │
│  │  │                                                          │  │   │
│  │  │ Código:           A                                     │  │   │
│  │  │ Status:           🔒 FECHADO                            │  │   │
│  │  │ Fechado em:       01/12/2025                            │  │   │
│  │  │ Tempo decorrido:  30 dias                               │  │   │
│  │  │                                                          │  │   │
│  │  │ Total de Atos:    850                                   │  │   │
│  │  │ Retificações:     2                                     │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Critérios de Arquivamento                                     │   │
│  │  ─────────────────────────                                     │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ Tempo desde fechamento (ALERTA)                      │  │   │
│  │  │                                                          │  │   │
│  │  │   Decorrido: 30 dias                                    │  │   │
│  │  │   Mínimo:    365 dias (1 ano)                           │  │   │
│  │  │                                                          │  │   │
│  │  │   ⚠️ O tempo mínimo recomendado não foi atingido.       │  │   │
│  │  │      Deseja arquivar mesmo assim?                       │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Retificações pendentes                                │  │   │
│  │  │   Nenhuma retificação pendente                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ✓ Digitalização completa                                │  │   │
│  │  │   Todos os atos estão digitalizados (850/850)           │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Impacto do Arquivamento                                       │   │
│  │  ───────────────────────                                       │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Após o arquivamento:                                    │  │   │
│  │  │                                                          │  │   │
│  │  │ ✓ Consulta:      Permitida (área de arquivo)           │  │   │
│  │  │ ✓ Retificação:   Permitida                              │  │   │
│  │  │ ✗ Reabertura:    BLOQUEADA                              │  │   │
│  │  │ ℹ️ Listagem:     Área separada (Arquivo Histórico)      │  │   │
│  │  │ ℹ️ Backup:       Cold storage                           │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Observações (Opcional)                                        │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  0 / 300 caracteres                                            │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                    [Cancelar]              [Arquivar Livro]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Arquivamento

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Arquivamento                [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Confirmar Arquivamento                  │
                │                                             │
                │  Livro: A - Nascimentos (2025)              │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Após o arquivamento:                │    │
                │  │                                     │    │
                │  │ • O livro será movido para arquivo │    │
                │  │ • Consultas ainda serão possíveis  │    │
                │  │ • Reabertura será BLOQUEADA        │    │
                │  │ • Aparecerá em área separada       │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ⚠️ Tempo desde fechamento: 30 dias         │
                │     (recomendado: 365 dias)                 │
                │                                             │
                │  Deseja prosseguir mesmo assim?             │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │           [Cancelar]    [Sim, Arquivar]     │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Estados da Tela

### Estado: Loading (Verificando Pendências)

```
┌─────────────────────────────────────┐
│                                     │
│         ⏳ Verificando...           │
│                                     │
│   Analisando pendências do livro    │
│                                     │
│     [████████░░░░] 60%              │
│                                     │
└─────────────────────────────────────┘
```

### Estado: Loading (Gerando Termo)

```
┌─────────────────────────────────────┐
│                                     │
│    ⏳ Gerando Termo de Encerramento │
│                                     │
│   Por favor, aguarde...             │
│                                     │
│     [████████████] 100%             │
│                                     │
└─────────────────────────────────────┘
```

### Estado: Erro (Livro com Pendências)

```
┌─────────────────────────────────────┐
│                                     │
│   ✗ Não é possível fechar o livro   │
│                                     │
│   Pendências bloqueantes:           │
│   • 3 atos em rascunho              │
│                                     │
│   [Ver Pendências]                  │
│                                     │
└─────────────────────────────────────┘
```

### Estado: Sucesso (Livro Fechado)

```
┌─────────────────────────────────────┐
│                                     │
│         ✓ Livro Fechado!            │
│                                     │
│   Termo de encerramento gerado      │
│   com sucesso.                      │
│                                     │
│   [Ver Termo]                       │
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
│                                  │ ✓ Livro fechado│ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Tipos de Toast

```
Sucesso - Livro Fechado:
┌─────────────────────────────────┐
│ ✓ Livro fechado com sucesso     │
│ Termo gerado: A-2025.pdf        │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Solicitação Enviada:
┌─────────────────────────────────┐
│ ✓ Solicitação enviada           │
│ Aguardando aprovação            │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Retificação Registrada:
┌─────────────────────────────────┐
│ ✓ Retificação registrada        │
│ Ato N° 123 - Livro A-2025       │
│ [×]                             │
└─────────────────────────────────┘

Erro - Fechamento Bloqueado:
┌─────────────────────────────────┐
│ ✗ Não é possível fechar         │
│ 3 atos pendentes                │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Tempo Mínimo:
┌─────────────────────────────────┐
│ ⚠ Tempo mínimo não atingido     │
│ Recomendado: 1 ano              │
│ [×]                             │
└─────────────────────────────────┘

Info - Aprovação Pendente:
┌─────────────────────────────────┐
│ ℹ️ Aguardando aprovação          │
│ Solicitação em análise          │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Gestão de Livros > Livros > Livro A-2025
```

### Badge de Status
```
● ABERTO       🔒 FECHADO       📦 ARQUIVADO
```

### Progress Bar (Utilização de Folhas)
```
Folhas: 850 de 1000 utilizadas (85%)
[████████████████░░░░] 85%
```

### Card de Alerta
```
┌───────────────────────────────────────┐
│ ⚠️ Atenção: Livro próximo do limite   │
│                                       │
│ Folhas utilizadas: 850/1000 (85%)     │
│ Considere abrir novo livro em breve.  │
│                                       │
└───────────────────────────────────────┘
```

### Timeline de Eventos
```
  ○───────────────────────────────────────
  │ 02/01/2025 08:00 - Livro criado
  │ Por: João Silva
  │
  ●───────────────────────────────────────
  │ 01/12/2025 14:30 - Livro fechado
  │ Por: João Silva
  │ Motivo: Limite de Folhas
  │
  ○───────────────────────────────────────
  │ 01/12/2025 14:31 - Termo gerado
  │ Sistema automático
  │ Arquivo: Termo-A-2025.pdf
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Layout Mobile - Resumo de Fechamento

```
┌───────────────────────────┐
│ Fechar Livro A-2025       │
├───────────────────────────┤
│                           │
│ ⚠️ Bloqueará inserções    │
│                           │
│ ┌───────────────────────┐ │
│ │ Resumo                │ │
│ ├───────────────────────┤ │
│ │                       │ │
│ │ Primeiro: 001         │ │
│ │ Último: 850           │ │
│ │ Total: 850 atos       │ │
│ │                       │ │
│ │ Folhas: 850/1000      │ │
│ │ [████████░░] 85%      │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ Validações:               │
│ ✓ Sem pendências          │
│ ✓ Digitalizado            │
│ ✓ Assinado                │
│                           │
│ Motivo:                   │
│ [Selecione      ▼]        │
│                           │
│ Observações:              │
│ [_______________]         │
│ [_______________]         │
│                           │
│ [Cancelar]                │
│ [Fechar Livro]            │
│                           │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/abre modal
Esc       : Fecha modal/cancela ação
Setas     : Navega em dropdowns
Space     : Marca checkboxes
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque azul)
Botão com foco:  [█ Fechar Livro █] (borda destacada)
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular (Fuse Admin Template)
- **Backend:** Python (FastAPI ou Django)
- **Banco:** PostgreSQL
- **PDFs:** ReportLab ou WeasyPrint
- **Assinaturas:** ICP-Brasil integration

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Alerta: Amarelo (#ff9800)
  - Info: Azul (#2196f3)
  - Fechado: Cinza (#757575)
- **Tipografia:** Roboto (principal) + Roboto Mono (código)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas/críticas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Indicadores de status claros (badges)
- [x] Logs de auditoria completos

### Validações Importantes
- Verificar pendências antes de permitir fechamento
- Validar sequência de numeração de atos
- Confirmar digitalização completa (se configurado)
- Verificar assinaturas (se configurado)
- Validar permissões do usuário
- Registrar todas as ações em auditoria

### Geração de Termo
- Template configurável por tipo de livro
- Substituição automática de variáveis
- Geração síncrona (bloqueante)
- Integração com sistema de assinatura digital
- Versionamento de termos

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
