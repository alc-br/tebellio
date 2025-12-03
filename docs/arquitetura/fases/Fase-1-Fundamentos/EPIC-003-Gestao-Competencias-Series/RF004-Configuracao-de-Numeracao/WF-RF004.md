# Wireframes - RF004

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF004 - Configuracao de Numeracao]
**UC Relacionado:** [UC-RF004]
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
[Tela 01 - Listagem de Competências]
         │
         └─→ [Configurar Numeração] ──→ [Tela 02 - Configurar Numeração da Competência]
                                                 │
                                                 ├─→ [Visualizar Preview] ──→ [Tela 03 - Preview do Formato]
                                                 │
                                                 └─→ [Salvar] ──→ [Tela 01]

[Tela 04 - Configuração por Série]
         │
         └─→ [Configurar] ──→ [Tela 05 - Configurar Numeração da Série]
                                   │
                                   └─→ [Salvar] ──→ [Tela 04]

[Tela 06 - Reservar Faixa de Números]
         │
         ├─→ [Nova Reserva] ──→ [Tela 07 - Criar Reserva]
         │
         └─→ [Cancelar Reserva] ──→ [Modal de Confirmação]

[Tela 08 - Correção de Numeração]
         │
         └─→ [Aplicar Correção] ──→ [Modal de Confirmação Dupla]

[Tela 09 - Histórico de Numeração]
         │
         ├─→ [Exportar] ──→ [Download PDF/Excel]
         │
         └─→ [Detalhes de Anomalia] ──→ [Tela 10 - Detalhes da Anomalia]
```

---

## Tela 01 - Listagem de Competências (Acesso à Configuração)

### UC Relacionado
- **UC01:** Configurar Numeracao da Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências                       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Competências do Cartório                                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Resultados: 3 competências encontradas                        │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Código │ Nome          │ Status  │ Numeração │ Ações    │   │   │
│  │  ├────────┼───────────────┼─────────┼───────────┼──────────┤   │   │
│  │  │ CIVIL  │ Registro Civil│ ● Ativo │ Config.   │ [⚙️ Num] │   │   │
│  │  │ NOTAS  │ Tabelionato   │ ● Ativo │ Config.   │ [⚙️ Num] │   │   │
│  │  │ IMOVEIS│ Registro Imóv.│ ● Ativo │ Config.   │ [⚙️ Num] │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ℹ️ Clique em [⚙️ Num] para configurar a numeração             │   │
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
│ Competências              │
│                           │
│ ┌───────────────────────┐ │
│ │ Registro Civil       │ │
│ │ Código: CIVIL        │ │
│ │ Status: ● Ativo      │ │
│ │ Numeração: Config.   │ │
│ │ [⚙️ Configurar Num]   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Tabelionato de Notas │ │
│ │ Código: NOTAS        │ │
│ │ Status: ● Ativo      │ │
│ │ Numeração: Config.   │ │
│ │ [⚙️ Configurar Num]   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Registro de Imóveis  │ │
│ │ Código: IMOVEIS      │ │
│ │ Status: ● Ativo      │ │
│ │ Numeração: Config.   │ │
│ │ [⚙️ Configurar Num]   │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando...        │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar dados      │
│                                 │
│   Mensagem: Falha na conexão    │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Configurar Numeração da Competência

### UC Relacionado
- **UC01:** Configurar Numeracao da Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Competências > CIVIL > Numeração   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configuração de Numeração - Registro Civil              [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Tipo de Numeração *                                           │   │
│  │  ◉ SEQUENCIAL_SIMPLES    Número sequencial contínuo           │   │
│  │     Exemplo: 1, 2, 3, 4...                                     │   │
│  │                                                                 │   │
│  │  ○ SEQUENCIAL_ANO        Reinicia todo ano                     │   │
│  │     Exemplo: 2025/0001, 2025/0002...                           │   │
│  │                                                                 │   │
│  │  ○ POR_LIVRO             Sequência independente por livro      │   │
│  │     Exemplo: Livro-A/001, Livro-B/001                          │   │
│  │                                                                 │   │
│  │  ○ POR_TIPO_ATO          Sequência por tipo de ato             │   │
│  │     Exemplo: ESC-001, PROC-001                                 │   │
│  │                                                                 │   │
│  │  ○ MANUAL                Usuário informa o número              │   │
│  │     Exemplo: Qualquer                                          │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Formato do Número                               │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Prefixo (Opcional)                            │           │   │
│  │  │  [_____________________]                       │           │   │
│  │  │  ℹ️ Texto antes do número (máx. 10 caracteres) │           │   │
│  │  │                                                 │           │   │
│  │  │  Sufixo (Opcional)                             │           │   │
│  │  │  [_____________________]                       │           │   │
│  │  │  ℹ️ Texto após o número (máx. 10 caracteres)   │           │   │
│  │  │                                                 │           │   │
│  │  │  Quantidade de Dígitos *                       │           │   │
│  │  │  [Selecione                           ▼]       │           │   │
│  │  │  Opções: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10        │           │   │
│  │  │                                                 │           │   │
│  │  │  Separador                                     │           │   │
│  │  │  [Selecione                           ▼]       │           │   │
│  │  │  Opções: Nenhum, / (Barra), - (Hífen), . (Ponto)│          │   │
│  │  │                                                 │           │   │
│  │  │  ☐ Incluir Ano no Formato                      │           │   │
│  │  │                                                 │           │   │
│  │  │  Formato do Ano (Se marcado acima)             │           │   │
│  │  │  ○ YYYY (2025)    ○ YY (25)                    │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Próximo Número *                                              │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Próximo número a ser gerado                                │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 👁️ Preview do Formato                           │           │   │
│  │  │                                                 │           │   │
│  │  │  Com as configurações atuais, os próximos      │           │   │
│  │  │  números serão gerados assim:                  │           │   │
│  │  │                                                 │           │   │
│  │  │  1º número: 1                                  │           │   │
│  │  │  2º número: 2                                  │           │   │
│  │  │  3º número: 3                                  │           │   │
│  │  │                                                 │           │   │
│  │  │  [Atualizar Preview]                           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Informações Importantes                      │           │   │
│  │  │                                                 │           │   │
│  │  │ • A numeração é única por competência          │           │   │
│  │  │ • Após salvar, os atos usarão esta configuração│           │   │
│  │  │ • Mudanças afetam apenas atos futuros          │           │   │
│  │  │ • Para corrigir erros, use "Correção de Num."  │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Importar de Outra Competência]    [Cancelar]    [Salvar]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Variação: Tipo SEQUENCIAL_ANO Selecionado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Tipo de Numeração *                                                    │
│  ○ SEQUENCIAL_SIMPLES    Número sequencial contínuo                    │
│                                                                         │
│  ◉ SEQUENCIAL_ANO        Reinicia todo ano                             │
│     Exemplo: 2025/0001, 2025/0002...                                   │
│                                                                         │
│  ┌─────────────────────────────────────────────────┐                   │
│  │ Formato do Número                               │                   │
│  ├─────────────────────────────────────────────────┤                   │
│  │                                                 │                   │
│  │  Prefixo (Opcional): [ESC___]                  │                   │
│  │  Sufixo (Opcional): [_______]                  │                   │
│  │  Quantidade de Dígitos: [5        ▼]           │                   │
│  │  Separador: [/ (Barra)           ▼]            │                   │
│  │                                                 │                   │
│  │  ☑ Incluir Ano no Formato                      │                   │
│  │  Formato do Ano: ◉ YYYY (2025)  ○ YY (25)      │                   │
│  │                                                 │                   │
│  └─────────────────────────────────────────────────┘                   │
│                                                                         │
│  Próximo Número *: [1___]                                              │
│                                                                         │
│  ┌─────────────────────────────────────────────────┐                   │
│  │ 👁️ Preview do Formato                           │                   │
│  │                                                 │                   │
│  │  1º número: ESC/2025/00001                     │                   │
│  │  2º número: ESC/2025/00002                     │                   │
│  │  3º número: ESC/2025/00003                     │                   │
│  │                                                 │                   │
│  │  ⚠️ Em 01/01/2026, a numeração reiniciará em:  │                   │
│  │     ESC/2026/00001                             │                   │
│  │                                                 │                   │
│  └─────────────────────────────────────────────────┘                   │
└─────────────────────────────────────────────────────────────────────────┘
```

### Variação: Tipo MANUAL Selecionado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Tipo de Numeração *                                                    │
│                                                                         │
│  ◉ MANUAL                Usuário informa o número                      │
│     Exemplo: Qualquer                                                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────┐                   │
│  │ ⚠️ Atenção: Numeração Manual                    │                   │
│  │                                                 │                   │
│  │ Com esta opção, o sistema NÃO gerará números   │                   │
│  │ automaticamente. O usuário deverá informar o    │                   │
│  │ número manualmente em cada ato.                │                   │
│  │                                                 │                   │
│  │ Certifique-se de que há processos de controle   │                   │
│  │ para evitar duplicações.                       │                   │
│  └─────────────────────────────────────────────────┘                   │
│                                                                         │
│  ℹ️ Campos de formato não se aplicam à numeração manual                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Validação - Próximo Número Inválido
```
┌─────────────────────────────────────────┐
│  Próximo Número *                       │
│  [50__________________]                 │
│  ✗ Próximo número deve ser maior que 127│
│  (último número gerado)                 │
└─────────────────────────────────────────┘
```

#### Estado: Alerta - Configuração em Uso
```
┌───────────────────────────────────────────────────┐
│ ⚠️ Configuração em Uso                            │
├───────────────────────────────────────────────────┤
│                                                   │
│  Já existem 45 atos com a numeração atual.       │
│                                                   │
│  Alterar a configuração afetará apenas os        │
│  próximos atos. Os números já gerados            │
│  permanecerão inalterados.                       │
│                                                   │
│  Deseja continuar?                               │
│                                                   │
│              [Cancelar]    [Sim, Continuar]      │
│                                                   │
└───────────────────────────────────────────────────┘
```

---

## Tela 03 - Preview do Formato de Numeração

### UC Relacionado
- **UC01:** Configurar Numeracao da Competencia
- **Ator:** Administrador do Cartorio

### Modal de Preview Expandido

```
                ┌─────────────────────────────────────────────┐
                │ Preview de Numeração                  [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Configuração Atual:                        │
                │  ─────────────────                          │
                │  Tipo: SEQUENCIAL_ANO                       │
                │  Prefixo: ESC                               │
                │  Sufixo: (nenhum)                           │
                │  Dígitos: 5                                 │
                │  Separador: /                               │
                │  Ano: Sim (YYYY)                            │
                │  Próximo: 1                                 │
                │                                             │
                │  Exemplos de Números Gerados:               │
                │  ────────────────────────────               │
                │                                             │
                │  Em 2025:                                   │
                │  1º → ESC/2025/00001                        │
                │  2º → ESC/2025/00002                        │
                │  3º → ESC/2025/00003                        │
                │  ...                                        │
                │  100º → ESC/2025/00100                      │
                │                                             │
                │  Em 2026 (após virada):                     │
                │  1º → ESC/2026/00001                        │
                │  2º → ESC/2026/00002                        │
                │                                             │
                │  ℹ️ A numeração reinicia automaticamente    │
                │     no dia 01/01 de cada ano.               │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │                    [Fechar]                 │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 04 - Configuração de Numeração por Série

### UC Relacionado
- **UC02:** Configurar Numeracao por Serie
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Séries > NOTAS > Livro de Notas    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Série: Livro de Notas - Competência NOTAS                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Geral] [● Numeração] [Configurações] [Estatísticas]          │   │
│  │  ────────────────────────────────────────────────────           │   │
│  │                                                                 │   │
│  │  ⚠️ Pré-requisito: A competência NOTAS deve estar configurada  │   │
│  │  com o tipo de numeração "POR_LIVRO"                           │   │
│  │                                                                 │   │
│  │  Configuração Atual da Competência:                            │   │
│  │  ─────────────────────────────────                             │   │
│  │  Tipo: POR_LIVRO                                               │   │
│  │  Formato Base: {SERIE}/{ANO}/{NUM}                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Numeração Específica desta Série               │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Usar Configuração da Competência            │           │   │
│  │  │                                                 │           │   │
│  │  │  ℹ️ Desmarcando, você pode definir valores     │           │   │
│  │  │     específicos para esta série                │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Próximo Número da Série *                                     │   │
│  │  [523________________]                                         │   │
│  │  ℹ️ Próximo número a ser gerado para esta série                │   │
│  │                                                                 │   │
│  │  Prefixo Específico da Série (Opcional)                        │   │
│  │  [LN__________________]                                        │   │
│  │  ℹ️ Sobrescreve o prefixo padrão da competência                │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 👁️ Preview para esta Série                      │           │   │
│  │  │                                                 │           │   │
│  │  │  Próximos números gerados:                     │           │   │
│  │  │                                                 │           │   │
│  │  │  1º → LN/2025/00523                            │           │   │
│  │  │  2º → LN/2025/00524                            │           │   │
│  │  │  3º → LN/2025/00525                            │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📊 Estatísticas da Série                        │           │   │
│  │  │                                                 │           │   │
│  │  │ • Último número gerado: 522                    │           │   │
│  │  │ • Total de atos: 522                           │           │   │
│  │  │ • Primeiro ato: 01/01/2024                     │           │   │
│  │  │ • Último ato: 30/11/2025                       │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Configuração]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Variação: Configuração Personalizada

```
┌─────────────────────────────────────────────────┐
│ Numeração Específica desta Série               │
├─────────────────────────────────────────────────┤
│                                                 │
│  ☐ Usar Configuração da Competência            │
│                                                 │
│  Próximo Número da Série *: [89___]            │
│                                                 │
│  Prefixo Específico da Série: [LP___]          │
│                                                 │
│  Sufixo Específico da Série: [____]            │
│                                                 │
│  Quantidade de Dígitos: [5        ▼]           │
│                                                 │
│  ┌───────────────────────────────────────────┐ │
│  │ 👁️ Preview para esta Série                │ │
│  │                                           │ │
│  │  1º → LP/2025/00089                      │ │
│  │  2º → LP/2025/00090                      │ │
│  │  3º → LP/2025/00091                      │ │
│  │                                           │ │
│  └───────────────────────────────────────────┘ │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Estado: Tipo de Numeração Incompatível

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Séries > CIVIL > Livro A           │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [Geral] [● Numeração] [Configurações]                          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Numeração por Série Não Disponível                         │   │
│  │                                                                 │   │
│  │  A competência CIVIL está configurada com o tipo de            │   │
│  │  numeração "SEQUENCIAL_SIMPLES", que não permite               │   │
│  │  configuração individual por série.                            │   │
│  │                                                                 │   │
│  │  Para habilitar numeração específica por série, altere         │   │
│  │  a configuração da competência para o tipo "POR_LIVRO".        │   │
│  │                                                                 │   │
│  │  [Configurar Competência]                                      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Reservar Faixa de Números

### UC Relacionado
- **UC04:** Reservar Faixa de Numeros
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Numeração > Reservas               │
│                                                                 [+ Nova]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Reservas de Numeração                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros:                                                       │   │
│  │  [Competência ▼] [Série ▼] [Status ▼]  [🔍 Buscar]             │   │
│  │                                                                 │   │
│  │  Resultados: 8 reservas encontradas                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Competência│ Faixa      │ Status  │ Validade │ Ações   │   │   │
│  │  ├────────────┼────────────┼─────────┼──────────┼─────────┤   │   │
│  │  │ NOTAS      │ 500-550    │ ● ATIVA │05/12/2025│[Ver][×] │   │   │
│  │  │ CIVIL      │ 1200-1250  │ UTILIZADA│01/12/2025│[Ver]    │   │   │
│  │  │ IMOVEIS    │ 800-850    │ ⚠EXPIRADA│25/11/2025│[Ver]    │   │   │
│  │  │ NOTAS      │ 600-650    │ ● ATIVA │10/12/2025│[Ver][×] │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [Exportar Relatório]                      « [1] [2] »         │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal: Nova Reserva

```
                ┌─────────────────────────────────────────┐
                │ Nova Reserva de Números           [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  Competência *                          │
                │  [Selecione a competência       ▼]     │
                │                                         │
                │  Série (se aplicável)                   │
                │  [Selecione a série             ▼]     │
                │  ℹ️ Apenas para tipo POR_LIVRO          │
                │                                         │
                │  Quantidade de Números *                │
                │  [_____]                                │
                │  ℹ️ Máximo: 100 números                 │
                │                                         │
                │  Motivo da Reserva *                    │
                │  [________________________________]     │
                │  [________________________________]     │
                │  [________________________________]     │
                │  0 / 200 caracteres                     │
                │                                         │
                │  Validade *                             │
                │  [__/__/____] [📅]                      │
                │  ℹ️ Data limite para uso dos números    │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ ℹ️ Informação                     │  │
                │  │                                   │  │
                │  │ Números reservados serão pulados  │  │
                │  │ na sequência automática.          │  │
                │  │                                   │  │
                │  │ Se não utilizados até a validade, │  │
                │  │ ficarão marcados como EXPIRADOS.  │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Cancelar]         [Criar Reserva]  │
                │                                         │
                └─────────────────────────────────────────┘
```

### Modal: Confirmação de Reserva

```
                ┌─────────────────────────────────────────┐
                │ Reserva Criada com Sucesso!       [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │              ✓                          │
                │                                         │
                │  Reserva Nº: RES-2025-0015              │
                │                                         │
                │  Competência: NOTAS                     │
                │  Faixa Reservada: 700 a 750             │
                │  Quantidade: 50 números                 │
                │  Validade: 15/12/2025                   │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Comprovante gerado com sucesso    │  │
                │  │                                   │  │
                │  │ [📄 Baixar Comprovante (PDF)]     │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │                  [OK]                   │
                │                                         │
                └─────────────────────────────────────────┘
```

### Modal: Cancelar Reserva

```
                ┌─────────────────────────────────────────┐
                │ Cancelar Reserva                  [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ⚠️ Atenção!                            │
                │                                         │
                │  Tem certeza que deseja cancelar:       │
                │                                         │
                │  • Reserva: RES-2025-0015               │
                │  • Competência: NOTAS                   │
                │  • Faixa: 700 a 750                     │
                │  • Status: ATIVA                        │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ ℹ️ Ao cancelar:                   │  │
                │  │                                   │  │
                │  │ • Números não usados retornam ao  │  │
                │  │   pool geral de numeração         │  │
                │  │ • Números já utilizados NÃO são   │  │
                │  │   afetados                        │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                │  Motivo do Cancelamento (opcional):     │
                │  [________________________________]     │
                │  [________________________________]     │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Voltar]       [Sim, Cancelar]      │
                │                                         │
                └─────────────────────────────────────────┘
```

### Estado: Validação - Quantidade Excede Limite

```
┌─────────────────────────────────────┐
│  Quantidade de Números *            │
│  [150__]                            │
│  ✗ Máximo de 100 números por reserva│
└─────────────────────────────────────┘
```

---

## Tela 06 - Correção de Numeração

### UC Relacionado
- **UC05:** Corrigir Numeracao
- **Ator:** Administrador do Cartorio / Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Numeração > Correção               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ⚠️ Correção de Numeração - Área Restrita                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ ATENÇÃO: Esta funcionalidade deve ser usada apenas em      │   │
│  │  casos excepcionais e com extrema cautela. Todas as ações      │   │
│  │  são registradas em log de auditoria nível CRÍTICO.            │   │
│  │                                                                 │   │
│  │  Selecione a Competência                                       │   │
│  │  [CIVIL                                             ▼]         │   │
│  │                                                                 │   │
│  │  Série (se aplicável)                                          │   │
│  │  [Todas as séries                                  ▼]         │   │
│  │                                                                 │   │
│  │  [Carregar Histórico]                                          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Histórico de Numeração Carregado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Histórico de Numeração - CIVIL                                  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status Atual: ● Normal                                        │   │
│  │  Último Número Gerado: 1.247                                   │   │
│  │  Próximo Número: 1.248                                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Timeline de Numeração                                   │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ○───── 30/11/2025 14:30                               │   │   │
│  │  │  │ Nº 1.247 gerado automaticamente                     │   │   │
│  │  │  │ Por: Maria Santos                                   │   │   │
│  │  │  │                                                      │   │   │
│  │  │  ○───── 30/11/2025 10:15                               │   │   │
│  │  │  │ Nº 1.246 gerado automaticamente                     │   │   │
│  │  │  │ Por: João Silva                                     │   │   │
│  │  │  │                                                      │   │   │
│  │  │  ⚠───── 29/11/2025 16:45                               │   │   │
│  │  │  │ Nº 1.244 PULADO (Reserva RES-2025-0010)            │   │   │
│  │  │  │                                                      │   │   │
│  │  │  ○───── 29/11/2025 09:20                               │   │   │
│  │  │  │ Nº 1.243 gerado automaticamente                     │   │   │
│  │  │  │ Por: Pedro Costa                                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Inconsistências Detectadas                   │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │ • Lacuna: Nº 1.244 foi pulado                  │           │   │
│  │  │   Motivo: Reserva de numeração                 │           │   │
│  │  │   [Ver Detalhes]                               │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  [Aplicar Correção]                                            │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal: Aplicar Correção

```
                ┌─────────────────────────────────────────────────┐
                │ Aplicar Correção de Numeração           [×]     │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  Tipo de Correção *                             │
                │  ◉ Avançar Contador         (Risco: Baixo)     │
                │     Pula para número maior                      │
                │                                                 │
                │  ○ Retroceder Contador      (Risco: ALTO)      │
                │     Volta para número menor                     │
                │                                                 │
                │  ○ Preencher Lacuna         (Risco: Médio)     │
                │     Marca números pulados como "anulados"       │
                │                                                 │
                │  ○ Corrigir Duplicidade     (Risco: ALTO)      │
                │     Remove número duplicado                     │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ Valores                                   │  │
                │  │                                           │  │
                │  │  Valor Atual: 1.247                       │  │
                │  │  Novo Valor *: [________]                 │  │
                │  │                                           │  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                │  Justificativa Detalhada *                      │
                │  [________________________________________]     │
                │  [________________________________________]     │
                │  [________________________________________]     │
                │  [________________________________________]     │
                │  0 / 500 caracteres                             │
                │                                                 │
                │  Documento Comprobatório (Opcional)             │
                │  [Escolher arquivo...]                          │
                │  ℹ️ PDF, DOC ou imagem (máx. 5MB)               │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ ⚠️ ATENÇÃO CRÍTICA                        │  │
                │  │                                           │  │
                │  │ • Backup automático será criado           │  │
                │  │ • Log de auditoria nível CRÍTICO          │  │
                │  │ • Super Admin será notificado             │  │
                │  │ • Confirmação de senha obrigatória        │  │
                │  │ • Correções de ALTO risco requerem        │  │
                │  │   aprovação de Super Admin                │  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │     [Cancelar]          [Prosseguir]            │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Modal: Confirmação Dupla (Senha)

```
                ┌─────────────────────────────────────────┐
                │ Confirmação de Segurança          [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ⚠️ Confirmação Necessária              │
                │                                         │
                │  Para aplicar a correção, confirme      │
                │  sua identidade digitando sua senha:    │
                │                                         │
                │  Senha *                                │
                │  [_________________________]            │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Resumo da Correção:               │  │
                │  │                                   │  │
                │  │ • Tipo: Avançar Contador          │  │
                │  │ • De: 1.247                       │  │
                │  │ • Para: 1.300                     │  │
                │  │ • Competência: CIVIL              │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Cancelar]      [Confirmar]         │
                │                                         │
                └─────────────────────────────────────────┘
```

### Modal: Aprovação de Super Admin (Risco ALTO)

```
                ┌─────────────────────────────────────────┐
                │ Aprovação Necessária              [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ⚠️ Operação de ALTO Risco              │
                │                                         │
                │  A correção solicitada é classificada   │
                │  como ALTO RISCO e requer aprovação de  │
                │  um Super Administrador.                │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Detalhes:                         │  │
                │  │                                   │  │
                │  │ • Tipo: Retroceder Contador       │  │
                │  │ • Solicitante: Maria Santos       │  │
                │  │ • Data: 01/12/2025 10:30          │  │
                │  │ • Justificativa: [Ver completa]   │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                │  Super Admin *                          │
                │  [Selecione o Super Admin       ▼]     │
                │                                         │
                │  Uma notificação será enviada para      │
                │  aprovação.                             │
                │                                         │
                │  Status: ⏳ Aguardando Aprovação        │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │              [OK, Entendi]              │
                │                                         │
                └─────────────────────────────────────────┘
```

### Estado: Correção Aplicada com Sucesso

```
                ┌─────────────────────────────────────────┐
                │ Correção Aplicada                 [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │              ✓                          │
                │                                         │
                │  Correção aplicada com sucesso!         │
                │                                         │
                │  Competência: CIVIL                     │
                │  Valor Anterior: 1.247                  │
                │  Valor Atual: 1.300                     │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ ℹ️ Registros criados:             │  │
                │  │                                   │  │
                │  │ • Log de Auditoria: LOG-2025-4521 │  │
                │  │ • Backup: BCK-2025-1201-1030      │  │
                │  │ • Notificação enviada ao Super    │  │
                │  │   Admin                           │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │  [Ver Log]              [OK]            │
                │                                         │
                └─────────────────────────────────────────┘
```

---

## Tela 07 - Histórico de Numeração

### UC Relacionado
- **UC06:** Visualizar Historico de Numeracao
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Histórico de Numeração                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Histórico de Numeração                                          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros de Consulta                                           │   │
│  │                                                                 │   │
│  │  Competência                                                   │   │
│  │  [Todas                                    ▼]                  │   │
│  │                                                                 │   │
│  │  Série                                                         │   │
│  │  [Todas                                    ▼]                  │   │
│  │                                                                 │   │
│  │  Período                                                       │   │
│  │  De: [__/__/____] [📅]  Até: [__/__/____] [📅]                │   │
│  │                                                                 │   │
│  │  Tipo de Evento                                                │   │
│  │  ☑ Geração Automática  ☑ Manual  ☑ Reserva  ☑ Correção        │   │
│  │                                                                 │   │
│  │  Faixa de Números                                              │   │
│  │  De: [________]  Até: [________]                               │   │
│  │                                                                 │   │
│  │  [Limpar Filtros]                             [Consultar]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Resultados da Consulta

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Resultados da Consulta                         [Exportar ▼]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Período: 01/11/2025 a 01/12/2025                              │   │
│  │  Total de Números: 523                                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Nº    │ Data/Hora      │ Tipo  │ Usuário │ Ato  │Status│   │   │
│  │  ├───────┼────────────────┼───────┼─────────┼──────┼──────┤   │   │
│  │  │ 1.247 │01/12 10:30:15 │ Auto  │ M.Santos│ #4521│ ● Usado│  │   │
│  │  │ 1.246 │30/11 14:22:40 │ Auto  │ J.Silva │ #4520│ ● Usado│  │   │
│  │  │ 1.245 │30/11 09:15:20 │ Auto  │ P.Costa │ #4519│ ● Usado│  │   │
│  │  │ 1.244 │29/11 16:45:00 │ Reserva│Admin   │  -   │⚠Pulado│  │   │
│  │  │ 1.243 │29/11 11:30:10 │ Auto  │ M.Santos│ #4518│ ● Usado│  │   │
│  │  │ 1.242 │28/11 15:20:35 │ Auto  │ J.Silva │ #4517│ ● Usado│  │   │
│  │  │ 1.241 │28/11 10:10:50 │ Manual│ Admin   │ #4516│ ● Usado│  │   │
│  │  │ 1.240 │27/11 16:05:25 │ Auto  │ P.Costa │ #4515│ ● Usado│  │   │
│  │  │ ...   │      ...       │  ...  │   ...   │ ...  │   ...  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📊 Indicadores                                  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │ ● Usado: 520      ⚠ Lacuna: 2                  │           │   │
│  │  │ ● Reservado: 1    ✗ Duplicado: 0               │           │   │
│  │  │ 🔧 Corrigido: 0                                 │           │   │
│  │  │                                                 │           │   │
│  │  │ [Ver Anomalias]                                │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  [Exportar PDF]  [Exportar Excel]        « [1] [2] [3] »      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Detalhes de Número (Expandido)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Detalhes do Número 1.247                               [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Número: 1.247                                                 │   │
│  │  Formato Completo: 2025/01247                                  │   │
│  │  Status: ● Usado                                               │   │
│  │                                                                 │   │
│  │  Informações de Geração                                        │   │
│  │  ─────────────────────                                         │   │
│  │  Data/Hora: 01/12/2025 10:30:15                                │   │
│  │  Tipo: Geração Automática                                      │   │
│  │  Usuário: Maria Santos (maria.santos@cartorio.com)             │   │
│  │                                                                 │   │
│  │  Ato Vinculado                                                 │   │
│  │  ──────────────                                                │   │
│  │  Código: #4521                                                 │   │
│  │  Tipo: Escritura de Compra e Venda                             │   │
│  │  Partes: João Comprador / Maria Vendedora                      │   │
│  │  [Ver Ato Completo]                                            │   │
│  │                                                                 │   │
│  │  Timeline                                                      │   │
│  │  ────────                                                      │   │
│  │  • 01/12 10:30:15 - Número gerado automaticamente              │   │
│  │  • 01/12 10:30:20 - Associado ao ato #4521                     │   │
│  │  • 01/12 10:35:40 - Ato lavrado e salvo                        │   │
│  │  • 01/12 11:20:10 - Ato assinado digitalmente                  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                          [Fechar]                              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela de Anomalias

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Histórico > Anomalias                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Anomalias Detectadas                                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Período: 01/11/2025 a 01/12/2025                              │   │
│  │  Total de Anomalias: 2                                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠ Lacuna Detectada                                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Número: 1.244                                          │   │   │
│  │  │ Data: 29/11/2025 16:45                                 │   │   │
│  │  │ Motivo: Reserva de numeração (RES-2025-0010)           │   │   │
│  │  │ Status: Número pulado na sequência                     │   │   │
│  │  │                                                         │   │   │
│  │  │ Detalhes:                                              │   │   │
│  │  │ Reserva criada pelo usuário Admin para uso offline.    │   │   │
│  │  │ O número foi incluído na faixa 1.244-1.244.            │   │   │
│  │  │                                                         │   │   │
│  │  │ [Ver Log de Auditoria]  [Ver Reserva]                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠ Reserva Expirada                                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ Faixa: 800-850                                         │   │   │
│  │  │ Competência: IMOVEIS                                   │   │   │
│  │  │ Data de Expiração: 25/11/2025                          │   │   │
│  │  │ Números Utilizados: 20 de 50                           │   │   │
│  │  │ Números Perdidos: 30                                   │   │   │
│  │  │                                                         │   │   │
│  │  │ Detalhes:                                              │   │   │
│  │  │ Reserva RES-2025-0008 expirou sem uso completo.        │   │   │
│  │  │ Os 30 números não utilizados ficaram "pulados".        │   │   │
│  │  │                                                         │   │   │
│  │  │ [Ver Detalhes da Reserva]  [Gerar Relatório]          │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Período Muito Longo

```
                ┌─────────────────────────────────────────┐
                │ Alerta de Performance             [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  ⚠️ Período Muito Longo                 │
                │                                         │
                │  O período selecionado é maior que      │
                │  1 ano, o que pode afetar a performance │
                │  da consulta.                           │
                │                                         │
                │  Recomendações:                         │
                │  • Reduza o período de consulta         │
                │  • Utilize filtros adicionais           │
                │  • Ou exporte os dados para análise     │
                │    offline                              │
                │                                         │
                │  Período selecionado:                   │
                │  01/01/2024 a 01/12/2025                │
                │  (700 dias - aprox. 15.000 registros)   │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │  [Ajustar Filtros]    [Exportar Dados]  │
                │                                         │
                └─────────────────────────────────────────┘
```

---

## Modal - Importar Configuração de Outra Competência

### Importar Configuração

```
                ┌─────────────────────────────────────────┐
                │ Importar Configuração             [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  Selecione a competência de origem:     │
                │                                         │
                │  [Selecione                     ▼]     │
                │  • CIVIL                                │
                │  • NOTAS                                │
                │  • IMOVEIS                              │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Preview da Configuração:          │  │
                │  │                                   │  │
                │  │ (Selecione uma competência        │  │
                │  │  para visualizar)                 │  │
                │  │                                   │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Cancelar]         [Importar]       │
                │                                         │
                └─────────────────────────────────────────┘
```

### Após Seleção de Competência

```
                ┌─────────────────────────────────────────┐
                │ Importar Configuração             [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  Competência de Origem:                 │
                │  [NOTAS                         ▼]     │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Preview da Configuração:          │  │
                │  │                                   │  │
                │  │ Tipo: SEQUENCIAL_ANO              │  │
                │  │ Prefixo: ESC                      │  │
                │  │ Sufixo: (nenhum)                  │  │
                │  │ Dígitos: 5                        │  │
                │  │ Separador: /                      │  │
                │  │ Ano: Sim (YYYY)                   │  │
                │  │                                   │  │
                │  │ Exemplo: ESC/2025/00001           │  │
                │  │                                   │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                │  ℹ️ O próximo número NÃO será importado.│
                │     Você deverá configurá-lo manualmente│
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Cancelar]         [Importar]       │
                │                                         │
                └─────────────────────────────────────────┘
```

---

## Modal - Confirmação de Salvamento

### Salvar Configuração

```
                ┌─────────────────────────────────────────┐
                │ Confirmar Salvamento              [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │  Confirma o salvamento da configuração? │
                │                                         │
                │  Competência: CIVIL                     │
                │  Tipo: SEQUENCIAL_SIMPLES               │
                │  Próximo Número: 1                      │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ ℹ️ Esta configuração será aplicada│  │
                │  │    a todos os atos futuros desta  │  │
                │  │    competência.                   │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │     [Cancelar]         [Sim, Salvar]    │
                │                                         │
                └─────────────────────────────────────────┘
```

### Sucesso

```
                ┌─────────────────────────────────────────┐
                │ Sucesso!                          [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │              ✓                          │
                │                                         │
                │  Configuração salva com sucesso!        │
                │                                         │
                │  Competência: CIVIL                     │
                │  Tipo: SEQUENCIAL_SIMPLES               │
                │  Próximo Número: 1                      │
                │                                         │
                │  Os próximos atos usarão esta           │
                │  configuração de numeração.             │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │              [OK]                       │
                │                                         │
                └─────────────────────────────────────────┘
```

### Erro

```
                ┌─────────────────────────────────────────┐
                │ Erro ao Salvar                    [×]   │
                ├─────────────────────────────────────────┤
                │                                         │
                │              ✗                          │
                │                                         │
                │  Não foi possível salvar a configuração.│
                │                                         │
                │  Erro: Próximo número deve ser maior    │
                │  que o último número gerado (127).      │
                │                                         │
                │  ┌───────────────────────────────────┐  │
                │  │ Detalhes técnicos:                │  │
                │  │ HTTP 400 Bad Request              │  │
                │  │ invalid_next_number               │  │
                │  └───────────────────────────────────┘  │
                │                                         │
                ├─────────────────────────────────────────┤
                │                                         │
                │  [Ver Detalhes]    [Tentar Novamente]   │
                │                                         │
                └─────────────────────────────────────────┘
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
│ │  ✓ Config. salva! │ │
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
┌────────────────────────────────┐
│ ✓ Configuração salva com sucesso│
│ [×]                            │
└────────────────────────────────┘

Erro:
┌────────────────────────────────┐
│ ✗ Erro ao salvar configuração  │
│ [×]                            │
└────────────────────────────────┘

Aviso:
┌────────────────────────────────┐
│ ⚠ Próximo número inválido      │
│ [×]                            │
└────────────────────────────────┘

Informação:
┌────────────────────────────────┐
│ ℹ️ Configuração copiada         │
│ [×]                            │
└────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Competências > CIVIL > Numeração
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »
```

### Tabs (Abas)
```
[● Geral] [Numeração] [Configurações] [Estatísticas]
────────────────────────────────────────────────────
Conteúdo da aba ativa...
```

### Timeline
```
  ○───────────────────────────────────────
  │ 01/12/2025 10:30 - Configuração criada
  │ Por: Admin
  │
  ●───────────────────────────────────────
  │ 15/11/2025 14:20 - Configuração editada
  │ Por: Maria Santos
  │ Alterações: Próximo número: 100 → 150
  │
  ○───────────────────────────────────────
  │ 01/11/2025 09:00 - Importado de NOTAS
  │ Por: Admin
```

### Progress Bar
```
Processando: [████████████████░░░░] 80%
```

### Tags/Badges
```
[● Ativo] [⚠️ Atenção] [✓ Concluído] [🔒 Bloqueado]
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Layout Mobile - Configuração de Numeração

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Configuração de Numeração │
│ Competência: CIVIL        │
│                           │
│ Tipo de Numeração *       │
│                           │
│ ◉ SEQUENCIAL_SIMPLES      │
│   Número sequencial       │
│   contínuo                │
│                           │
│ ○ SEQUENCIAL_ANO          │
│   Reinicia todo ano       │
│                           │
│ ○ POR_LIVRO               │
│   Independente por livro  │
│                           │
│ ○ POR_TIPO_ATO            │
│   Por tipo de ato         │
│                           │
│ ○ MANUAL                  │
│   Usuário informa         │
│                           │
│ ┌───────────────────────┐ │
│ │ Formato do Número     │ │
│ ├───────────────────────┤ │
│ │                       │ │
│ │ Prefixo (Opcional)    │ │
│ │ [_________________]   │ │
│ │                       │ │
│ │ Sufixo (Opcional)     │ │
│ │ [_________________]   │ │
│ │                       │ │
│ │ Qtd Dígitos *         │ │
│ │ [5              ▼]    │ │
│ │                       │ │
│ │ Separador             │ │
│ │ [Nenhum         ▼]    │ │
│ │                       │ │
│ │ ☐ Incluir Ano         │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ Próximo Número *          │
│ [_________________]       │
│                           │
│ [Ver Preview]             │
│                           │
│ [Importar Config]         │
│                           │
│ [Cancelar]  [Salvar]      │
│                           │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/selects
Space     : Marca checkbox/radio
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual)
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular
- **Backend:** Python (FastAPI ou Django)
- **Banco de Dados:** PostgreSQL
- **UI Library:** Fuse React Admin Template (Material Design)
- **Ícones:** Material Icons
- **Validação:** Angular Reactive Forms

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta Material Design do Fuse
- **Tipografia:** Roboto (padrão Material)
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
- [x] Preview de configurações antes de salvar
- [x] Log de auditoria para operações críticas
- [x] Confirmação dupla para operações de alto risco

### Regras de Validação Específicas

#### Configuração de Numeração
- Prefixo: máximo 10 caracteres alfanuméricos
- Sufixo: máximo 10 caracteres alfanuméricos
- Dígitos: entre 1 e 10
- Próximo Número: deve ser maior que o último número gerado
- Tipo MANUAL: desabilita campos de formato

#### Reserva de Números
- Quantidade: entre 1 e 100
- Validade: data futura obrigatória
- Motivo: máximo 200 caracteres

#### Correção de Numeração
- Justificativa: mínimo 50 caracteres, máximo 500
- Documento: PDF, DOC, DOCX ou imagem (máx. 5MB)
- Senha obrigatória para confirmação
- Backup automático antes da operação

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial |
