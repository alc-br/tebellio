# Wireframes - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF062 - Termo de Abertura]
**UC Relacionado:** [UC-RF062]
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
[Tela 01 - Visualização do Livro]
         │
         ├─→ [Tab Termo de Abertura] ──→ [Tela 02 - Visualizar Termo]
         │                                        │
         │                                        ├─→ [Assinar] ──→ [Tela 03 - Assinar Termo]
         │                                        │                         │
         │                                        │                         └─→ [Confirmar] ──→ [Tela 02]
         │                                        │
         │                                        └─→ [Reimprimir] ──→ [Modal Download/Impressão]
         │
         └─→ [Menu Admin] ──→ [Tela 04 - Configurar Modelos]
                                        │
                                        ├─→ [Editar Modelo] ──→ [Tela 05 - Editor de Template]
                                        │                                │
                                        │                                └─→ [Preview] ──→ [Tela 06 - Preview Modelo]
                                        │
                                        └─→ [Importar Padrão] ──→ [Modal Importação]
```

---

## Tela 01 - Visualização do Livro (com Termo)

### UC Relacionado
- **UC01:** Gerar Termo de Abertura
- **UC03:** Visualizar Termo
- **Ator:** Administrador, Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livro 025 - Nascimentos         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livro 025 - Nascimentos (SEDE)                    [⚙️ Editar]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Tipo: Livro A - Nascimentos                                   │   │
│  │  Competência: CIVIL                                            │   │
│  │  Série: SEDE                                                   │   │
│  │  Status: ● Aberto (Ativo)                                      │   │
│  │  Total de Folhas: 500                                          │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Dados Gerais] [● Termo de Abertura] [Registros] [Hist.]│   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────────┐  │   │   │
│  │  │  │ 📄 Termo de Abertura                              │  │   │   │
│  │  │  ├────────────────────────────────────────────────────┤  │   │   │
│  │  │  │                                                    │  │   │   │
│  │  │  │  Status: ✓ Assinado                               │  │   │   │
│  │  │  │  Data de Geração: 30/11/2025 10:30               │  │   │   │
│  │  │  │  Assinado por: João da Silva                      │  │   │   │
│  │  │  │  Data de Assinatura: 30/11/2025 14:45            │  │   │   │
│  │  │  │  Certificado: João da Silva - ICP-Brasil          │  │   │   │
│  │  │  │                                                    │  │   │   │
│  │  │  │  ┌──────────────────────────────────────────────┐ │  │   │   │
│  │  │  │  │ Preview do Documento                         │ │  │   │   │
│  │  │  │  │                                              │ │  │   │   │
│  │  │  │  │  [Visualização do PDF - Página 1/1]         │ │  │   │   │
│  │  │  │  │                                              │ │  │   │   │
│  │  │  │  │  TERMO DE ABERTURA                           │ │  │   │   │
│  │  │  │  │                                              │ │  │   │   │
│  │  │  │  │  Aos 30 de novembro de 2025, neste 1º       │ │  │   │   │
│  │  │  │  │  Ofício de Registro Civil, da Comarca       │ │  │   │   │
│  │  │  │  │  de São Paulo/SP, João da Silva, abro       │ │  │   │   │
│  │  │  │  │  o presente Livro A - Nascimentos,          │ │  │   │   │
│  │  │  │  │  número 025, pertencente à Série SEDE,      │ │  │   │   │
│  │  │  │  │  contendo 500 (quinhentas) folhas...        │ │  │   │   │
│  │  │  │  │                                              │ │  │   │   │
│  │  │  │  │  [Zoom: + - ] [Página: 1/1]                 │ │  │   │   │
│  │  │  │  │                                              │ │  │   │   │
│  │  │  │  └──────────────────────────────────────────────┘ │  │   │   │
│  │  │  │                                                    │  │   │   │
│  │  │  │  [📥 Download PDF]  [🖨️ Imprimir]  [🔍 Validar]  │  │   │   │
│  │  │  │                                                    │  │   │   │
│  │  │  └────────────────────────────────────────────────────┘  │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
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
│ Livro 025 - Nascimentos   │
│ Série: SEDE               │
│                           │
│ [Dados] [● Termo] [Reg.]  │
│ ─────────────────────────│
│                           │
│ 📄 Termo de Abertura      │
│ ┌───────────────────────┐ │
│ │ Status: ✓ Assinado    │ │
│ │ Gerado: 30/11/2025    │ │
│ │ Assinado: João Silva  │ │
│ │                       │ │
│ │ [Visualização do PDF] │ │
│ │                       │ │
│ │ TERMO DE ABERTURA     │ │
│ │                       │ │
│ │ Aos 30 de novembro... │ │
│ │                       │ │
│ │ [Zoom +] [-]          │ │
│ └───────────────────────┘ │
│                           │
│ [📥 Download]             │
│ [🖨️ Imprimir]             │
│ [🔍 Validar Assinatura]   │
│                           │
└───────────────────────────┘
```

### Estado: Termo Pendente de Assinatura

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ 📄 Termo de Abertura                                   │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │  Status: ⚠️ Pendente de Assinatura                     │     │
│  │  Data de Geração: 30/11/2025 10:30                    │     │
│  │  Gerado por: Sistema (Automático)                     │     │
│  │                                                        │     │
│  │  ┌──────────────────────────────────────────────────┐  │     │
│  │  │ ⚠️ Ação Necessária                                │  │     │
│  │  │                                                   │  │     │
│  │  │ O Termo de Abertura foi gerado e aguarda         │  │     │
│  │  │ assinatura digital do responsável.               │  │     │
│  │  │                                                   │  │     │
│  │  │ Responsável: João da Silva                       │  │     │
│  │  │                                                   │  │     │
│  │  └──────────────────────────────────────────────────┘  │     │
│  │                                                        │     │
│  │  [Visualizar Termo]  [✍️ Assinar Agora]               │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

### Estado: Loading (Gerando Termo)

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ 📄 Termo de Abertura                                   │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │              ⏳ Gerando Termo de Abertura...           │     │
│  │                                                        │     │
│  │              [████████████░░░░] 75%                    │     │
│  │                                                        │     │
│  │  Etapas:                                               │     │
│  │  ✓ Carregando modelo                                   │     │
│  │  ✓ Coletando dados do livro                            │     │
│  │  ⏳ Substituindo variáveis                              │     │
│  │  ○ Gerando PDF                                         │     │
│  │  ○ Vinculando ao livro                                 │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

### Estado: Erro ao Gerar Termo

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ 📄 Termo de Abertura                                   │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │  ✗ Erro ao Gerar Termo de Abertura                    │     │
│  │                                                        │     │
│  │  ┌──────────────────────────────────────────────────┐  │     │
│  │  │ ⚠️ Erro Técnico                                   │  │     │
│  │  │                                                   │  │     │
│  │  │ Mensagem: Modelo de termo não configurado para   │  │     │
│  │  │ a competência CIVIL.                             │  │     │
│  │  │                                                   │  │     │
│  │  │ Ação Necessária:                                 │  │     │
│  │  │ • Configure o modelo em "Configurações > Modelos"│  │     │
│  │  │ • Ou use o modelo padrão do sistema              │  │     │
│  │  │                                                   │  │     │
│  │  │ Detalhes técnicos:                               │  │     │
│  │  │ Error Code: TERMO_MODEL_NOT_FOUND                │  │     │
│  │  │ Timestamp: 2025-12-01 10:30:45                   │  │     │
│  │  └──────────────────────────────────────────────────┘  │     │
│  │                                                        │     │
│  │  [⚙️ Configurar Modelo]  [🔄 Usar Padrão]  [↻ Retry]  │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 02 - Visualizar Termo (Detalhado)

### UC Relacionado
- **UC03:** Visualizar Termo
- **Ator:** Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro 025 > Termo de Abertura             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]  Termo de Abertura - Livro 025                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Visualizador de PDF ────────────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Controles: [↻ Rotacionar] [🔍+ Zoom In] [🔍- Zoom Out]  │  │   │
│  │  │            [📥 Download] [🖨️ Imprimir] [✍️ Assinar]       │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌─────────────────────────────────────────────────────┐ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │           TERMO DE ABERTURA                         │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │  Aos 30 (trinta) dias do mês de novembro do ano   │ │  │   │
│  │  │  │  de 2025, neste 1º Ofício de Registro Civil,      │ │  │   │
│  │  │  │  da Comarca de São Paulo/SP, Estado de São Paulo, │ │  │   │
│  │  │  │  EU, João da Silva, Oficial Titular, abro o       │ │  │   │
│  │  │  │  presente Livro A - Nascimentos, número 025       │ │  │   │
│  │  │  │  (vinte e cinco), pertencente à Série SEDE,       │ │  │   │
│  │  │  │  contendo 500 (quinhentas) folhas numeradas e     │ │  │   │
│  │  │  │  rubricadas, destinado ao registro de nascimentos │ │  │   │
│  │  │  │  e documentos correlatos.                         │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │  O referido é verdade e dou fé.                   │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │  São Paulo, 30 de novembro de 2025.               │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │  ____________________________________               │ │  │   │
│  │  │  │  João da Silva                                     │ │  │   │
│  │  │  │  Oficial Titular                                   │ │  │   │
│  │  │  │  1º Ofício de Registro Civil - SP                 │ │  │   │
│  │  │  │  CNS: 12345-6                                      │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │  [🔐 Assinatura Digital ICP-Brasil]               │ │  │   │
│  │  │  │  Certificado: João da Silva                        │ │  │   │
│  │  │  │  Data: 30/11/2025 14:45:32                        │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  └─────────────────────────────────────────────────────┘ │  │   │
│  │  │                                                           │  │   │
│  │  │  Página 1 de 1    Zoom: 100%     [◄] [►]                │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Informações da Assinatura ──────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Status: ✓ Assinado Digitalmente                         │  │   │
│  │  │                                                           │  │   │
│  │  │  Assinante: João da Silva                                │  │   │
│  │  │  E-mail: joao.silva@cartorio.com                         │  │   │
│  │  │  CPF: 123.456.789-00                                     │  │   │
│  │  │                                                           │  │   │
│  │  │  Certificado Digital:                                    │  │   │
│  │  │  • Tipo: A3 (Smart Card)                                 │  │   │
│  │  │  • Emissor: AC Certisign RFB G5                          │  │   │
│  │  │  • Validade: 15/06/2023 até 15/06/2026                  │  │   │
│  │  │  • Serial: 3A:4B:5C:6D:7E:8F                            │  │   │
│  │  │                                                           │  │   │
│  │  │  Timestamp:                                              │  │   │
│  │  │  • Data/Hora: 30/11/2025 14:45:32 (GMT-3)              │  │   │
│  │  │  • Servidor de Tempo: ITI (TSA)                          │  │   │
│  │  │                                                           │  │   │
│  │  │  Hash do Documento:                                      │  │   │
│  │  │  SHA-256: 3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b...  │  │   │
│  │  │                                                           │  │   │
│  │  │  [🔍 Validar Assinatura]  [📋 Detalhes Técnicos]        │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Histórico de Ações ──────────────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  📝 30/11/2025 10:30 - Termo gerado automaticamente      │  │   │
│  │  │     Por: Sistema                                         │  │   │
│  │  │                                                           │  │   │
│  │  │  ✍️ 30/11/2025 14:45 - Termo assinado digitalmente       │  │   │
│  │  │     Por: João da Silva                                   │  │   │
│  │  │                                                           │  │   │
│  │  │  📥 30/11/2025 15:20 - Download realizado                │  │   │
│  │  │     Por: Maria Santos                                    │  │   │
│  │  │                                                           │  │   │
│  │  │  🖨️ 30/11/2025 16:10 - Impressão realizada               │  │   │
│  │  │     Por: João da Silva (2ª via)                          │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Assinar Termo Digitalmente

### UC Relacionado
- **UC04:** Assinar Termo Digitalmente
- **Ator:** Responsável (Tabelião/Registrador)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro 025 > Assinar Termo                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Assinatura Digital - Termo de Abertura                   [× ]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Passo 1 de 3: Verificação de Identidade ─────────────────┐ │   │
│  │  │                                                             │ │   │
│  │  │  Progresso: [████████░░░░░░░░░░░░] 33%                     │ │   │
│  │  │                                                             │ │   │
│  │  │  ✓ Passo 1: Verificação de Identidade (Em andamento)      │ │   │
│  │  │  ○ Passo 2: Seleção de Certificado                         │ │   │
│  │  │  ○ Passo 3: Confirmação e Assinatura                       │ │   │
│  │  │                                                             │ │   │
│  │  └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌─ Verificação de Identidade ──────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Documento a ser assinado:                               │  │   │
│  │  │  • Termo de Abertura - Livro 025 (Nascimentos)           │  │   │
│  │  │  • Série: SEDE                                           │  │   │
│  │  │  • Competência: CIVIL                                    │  │   │
│  │  │                                                           │  │   │
│  │  │  Responsável Autorizado:                                 │  │   │
│  │  │  • Nome: João da Silva                                   │  │   │
│  │  │  • Cargo: Oficial Titular                                │  │   │
│  │  │  • CPF: 123.456.789-00                                   │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌───────────────────────────────────────────────┐       │  │   │
│  │  │  │ ℹ️ Importante                                  │       │  │   │
│  │  │  │                                               │       │  │   │
│  │  │  │ Você está prestes a assinar digitalmente     │       │  │   │
│  │  │  │ este documento. A assinatura digital tem     │       │  │   │
│  │  │  │ validade jurídica equivalente à assinatura   │       │  │   │
│  │  │  │ manuscrita.                                   │       │  │   │
│  │  │  └───────────────────────────────────────────────┘       │  │   │
│  │  │                                                           │  │   │
│  │  │  ☑ Confirmo que sou o responsável autorizado             │  │   │
│  │  │  ☑ Li e concordo com os termos de assinatura digital     │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │               [Cancelar]              [Próximo →]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Passo 2 - Seleção de Certificado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro 025 > Assinar Termo                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Assinatura Digital - Termo de Abertura                   [× ]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Passo 2 de 3: Seleção de Certificado ────────────────────┐ │   │
│  │  │                                                             │ │   │
│  │  │  Progresso: [████████████████░░░░] 66%                     │ │   │
│  │  │                                                             │ │   │
│  │  │  ✓ Passo 1: Verificação de Identidade (Concluído)         │ │   │
│  │  │  ✓ Passo 2: Seleção de Certificado (Em andamento)         │ │   │
│  │  │  ○ Passo 3: Confirmação e Assinatura                       │ │   │
│  │  │                                                             │ │   │
│  │  └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌─ Selecione o Certificado Digital ────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Certificados Detectados:                                │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌─────────────────────────────────────────────────────┐ │  │   │
│  │  │  │ ◉ João da Silva (A3 - Token USB)                    │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │   Emissor: AC Certisign RFB G5                      │ │  │   │
│  │  │  │   CPF: 123.456.789-00                               │ │  │   │
│  │  │  │   Validade: 15/06/2023 - 15/06/2026                │ │  │   │
│  │  │  │   Status: ✓ Válido                                  │ │  │   │
│  │  │  │   Tipo: ICP-Brasil (A3)                             │ │  │   │
│  │  │  │   Dispositivo: Token SafeNet eToken 5110            │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  └─────────────────────────────────────────────────────┘ │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌─────────────────────────────────────────────────────┐ │  │   │
│  │  │  │ ○ Maria Santos (A1 - Arquivo)                       │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  │   Emissor: Serasa Experian                          │ │  │   │
│  │  │  │   CPF: 987.654.321-00                               │ │  │   │
│  │  │  │   Validade: 10/03/2024 - 10/03/2025                │ │  │   │
│  │  │  │   Status: ✓ Válido                                  │ │  │   │
│  │  │  │   Tipo: ICP-Brasil (A1)                             │ │  │   │
│  │  │  │                                                     │ │  │   │
│  │  │  └─────────────────────────────────────────────────────┘ │  │   │
│  │  │                                                           │  │   │
│  │  │  [➕ Importar Certificado]  [🔄 Atualizar Lista]         │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌───────────────────────────────────────────────┐       │  │   │
│  │  │  │ ℹ️ Informação                                  │       │  │   │
│  │  │  │                                               │       │  │   │
│  │  │  │ • Conecte seu token/smart card USB            │       │  │   │
│  │  │  │ • Certifique-se de que o driver está instalado│       │  │   │
│  │  │  │ • Apenas certificados ICP-Brasil são aceitos  │       │  │   │
│  │  │  └───────────────────────────────────────────────┘       │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │            [← Voltar]   [Cancelar]   [Próximo →]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Passo 3 - Confirmação e Assinatura

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Livros > Livro 025 > Assinar Termo                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Assinatura Digital - Termo de Abertura                   [× ]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Passo 3 de 3: Confirmação e Assinatura ──────────────────┐ │   │
│  │  │                                                             │ │   │
│  │  │  Progresso: [████████████████████████] 100%                │ │   │
│  │  │                                                             │ │   │
│  │  │  ✓ Passo 1: Verificação de Identidade (Concluído)         │ │   │
│  │  │  ✓ Passo 2: Seleção de Certificado (Concluído)            │ │   │
│  │  │  ✓ Passo 3: Confirmação e Assinatura (Em andamento)       │ │   │
│  │  │                                                             │ │   │
│  │  └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌─ Confirmação Final ───────────────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Resumo da Assinatura:                                   │  │   │
│  │  │                                                           │  │   │
│  │  │  Documento:                                              │  │   │
│  │  │  • Termo de Abertura - Livro 025 (Nascimentos)           │  │   │
│  │  │  • Hash SHA-256: 3a4b5c6d7e8f9a0b1c2d3e4f...            │  │   │
│  │  │                                                           │  │   │
│  │  │  Certificado Selecionado:                                │  │   │
│  │  │  • Titular: João da Silva                                │  │   │
│  │  │  • CPF: 123.456.789-00                                   │  │   │
│  │  │  • Emissor: AC Certisign RFB G5                          │  │   │
│  │  │  • Tipo: A3 (Token USB)                                  │  │   │
│  │  │  • Validade: 15/06/2026                                  │  │   │
│  │  │                                                           │  │   │
│  │  │  Timestamp:                                              │  │   │
│  │  │  • Servidor: ITI - Instituto Nacional de TI              │  │   │
│  │  │  • Carimbo de tempo será aplicado automaticamente        │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │  │   │
│  │  │  │ 🔐 Informe o PIN do Certificado                │     │  │   │
│  │  │  │                                                 │     │  │   │
│  │  │  │  PIN/Senha: [●●●●●●●●]                         │     │  │   │
│  │  │  │                                                 │     │  │   │
│  │  │  │  ℹ️ Digite a senha do seu certificado digital   │     │  │   │
│  │  │  │                                                 │     │  │   │
│  │  │  └─────────────────────────────────────────────────┘     │  │   │
│  │  │                                                           │  │   │
│  │  │  ┌───────────────────────────────────────────────┐       │  │   │
│  │  │  │ ⚠️ Atenção                                     │       │  │   │
│  │  │  │                                               │       │  │   │
│  │  │  │ Ao clicar em "Assinar", você estará          │       │  │   │
│  │  │  │ aplicando sua assinatura digital legalmente   │       │  │   │
│  │  │  │ vinculante neste documento. Esta ação não     │       │  │   │
│  │  │  │ pode ser desfeita.                            │       │  │   │
│  │  │  └───────────────────────────────────────────────┘       │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │          [← Voltar]   [Cancelar]   [✍️ Assinar Documento]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Assinando (Loading)

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ Assinando Documento...                          [× ]   │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │              ⏳ Processando Assinatura Digital...      │     │
│  │                                                        │     │
│  │              [████████████████░░░░] 80%                │     │
│  │                                                        │     │
│  │  Etapas:                                               │     │
│  │  ✓ Validando certificado                               │     │
│  │  ✓ Verificando revogação (CRL/OCSP)                    │     │
│  │  ✓ Calculando hash do documento                        │     │
│  │  ✓ Aplicando assinatura digital                        │     │
│  │  ⏳ Obtendo carimbo de tempo (TSA)                      │     │
│  │  ○ Salvando documento assinado                         │     │
│  │                                                        │     │
│  │  ⚠️ Não remova o token USB durante o processo         │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

### Estado: Assinatura Concluída (Sucesso)

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ Assinatura Concluída                            [× ]   │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │                      ✓                                 │     │
│  │                                                        │     │
│  │          Termo Assinado com Sucesso!                   │     │
│  │                                                        │     │
│  │  ┌──────────────────────────────────────────────────┐  │     │
│  │  │ Detalhes da Assinatura:                          │  │     │
│  │  │                                                  │  │     │
│  │  │ • Documento: Termo de Abertura - Livro 025       │  │     │
│  │  │ • Assinado por: João da Silva                    │  │     │
│  │  │ • Data/Hora: 30/11/2025 14:45:32 (GMT-3)        │  │     │
│  │  │ • Certificado: AC Certisign RFB G5               │  │     │
│  │  │ • Timestamp: ITI (TSA)                           │  │     │
│  │  │                                                  │  │     │
│  │  │ Hash do Documento Assinado:                      │  │     │
│  │  │ SHA-256: 7f8e9d0c1b2a3f4e5d6c7b8a9f0e1d2c...    │  │     │
│  │  └──────────────────────────────────────────────────┘  │     │
│  │                                                        │     │
│  │  O termo de abertura foi assinado digitalmente e      │     │
│  │  está pronto para uso. O livro pode ser utilizado.    │     │
│  │                                                        │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │  [📥 Download PDF]  [🖨️ Imprimir]  [✓ Concluir]      │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Configurar Modelos de Termo

### UC Relacionado
- **UC02:** Configurar Modelo de Termo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Modelos > Termo de Abertura        │
│                                                                 [+ Novo]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Modelos de Termo de Abertura                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros:                                                       │   │
│  │  [Competência: Todas     ▼]  [Status: Todos      ▼] [🔍 Buscar]│   │
│  │                                                                 │   │
│  │  Resultados: 3 modelos encontrados                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────────┐│   │
│  │  │ ☰ │ Competência │ Nome Modelo    │ Versão │ Status │ Ações││   │
│  │  ├───┼─────────────┼────────────────┼────────┼────────┼───────┤│   │
│  │  │   │ CIVIL       │ Padrão CNJ     │ 2.0    │ ● Ativo│ [✏️][📋]││   │
│  │  │   │             │                │        │        │ [👁️]││   │
│  │  ├───┼─────────────┼────────────────┼────────┼────────┼───────┤│   │
│  │  │   │ NOTAS       │ Customizado SP │ 1.5    │ ● Ativo│ [✏️][📋]││   │
│  │  │   │             │                │        │        │ [👁️]││   │
│  │  ├───┼─────────────┼────────────────┼────────┼────────┼───────┤│   │
│  │  │   │ IMOVEIS     │ Padrão CNJ     │ 2.0    │ ● Ativo│ [✏️][📋]││   │
│  │  │   │             │                │        │        │ [👁️]││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  Legenda:                                                       │   │
│  │  [✏️] Editar   [📋] Duplicar   [👁️] Visualizar                 │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Informações sobre Modelos                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  • Cada competência pode ter apenas um modelo ativo             │   │
│  │  • Modelos usam variáveis para preenchimento automático         │   │
│  │  • Alterações não afetam termos já gerados                      │   │
│  │  • Utilize o modelo padrão CNJ como base                        │   │
│  │                                                                 │   │
│  │  [📖 Ver Documentação]  [🔧 Gerenciar Variáveis]               │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Modelos de Termo          │
│                           │
│ Filtros:                  │
│ [Competência      ▼]      │
│ [Status           ▼]      │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ CIVIL                 │ │
│ │ Padrão CNJ v2.0       │ │
│ │ Status: ● Ativo       │ │
│ │                       │ │
│ │ [✏️ Editar] [👁️ Ver]  │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ NOTAS                 │ │
│ │ Customizado SP v1.5   │ │
│ │ Status: ● Ativo       │ │
│ │                       │ │
│ │ [✏️ Editar] [👁️ Ver]  │ │
│ └───────────────────────┘ │
│                           │
│      [+ Novo Modelo]      │
│                           │
└───────────────────────────┘
```

### Estado: Vazio (Nenhum Modelo)

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ Modelos de Termo de Abertura                          │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │                    📭                                  │     │
│  │                                                        │     │
│  │         Nenhum modelo configurado ainda                │     │
│  │                                                        │     │
│  │  Configure modelos de termo para cada competência     │     │
│  │  ou use os modelos padrão do CNJ.                     │     │
│  │                                                        │     │
│  │  [📥 Importar Padrão CNJ]  [+ Criar Novo Modelo]      │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Editor de Template de Termo

### UC Relacionado
- **UC02:** Configurar Modelo de Termo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config. > Modelos > Editar: CIVIL                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editor de Modelo - CIVIL                                 [× ]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Informações do Modelo ────────────────────────────────────┐│   │
│  │  │                                                             ││   │
│  │  │  Competência: [CIVIL (Registro Civil)    ] (bloqueado)     ││   │
│  │  │                                                             ││   │
│  │  │  Nome do Modelo *                                           ││   │
│  │  │  [Padrão CNJ - Registro Civil___________________________]   ││   │
│  │  │                                                             ││   │
│  │  │  Versão: [2.1__]    Status: ◉ Ativo  ○ Inativo            ││   │
│  │  │                                                             ││   │
│  │  │  Descrição:                                                 ││   │
│  │  │  [Modelo padrão conforme Provimento CNJ 45/2015_______]     ││   │
│  │  │  [___________________________________________________]       ││   │
│  │  │  75 / 500 caracteres                                        ││   │
│  │  │                                                             ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─ Editor de Template ────────────────────────────────────────┐│   │
│  │  │                                                             ││   │
│  │  │  Ferramentas: [B] [I] [U] [Alinhar ▼] [Fonte ▼]           ││   │
│  │  │              [Variáveis ▼] [Desfazer] [Refazer]            ││   │
│  │  │                                                             ││   │
│  │  │  ┌─────────────────────────────────────────────────────┐   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │          TERMO DE ABERTURA                          │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  Aos {{DATA_EXTENSO}}, neste {{CARTORIO_NOME}},    │   ││   │
│  │  │  │  da Comarca de {{COMARCA}}, Estado de              │   ││   │
│  │  │  │  {{ESTADO}}, EU, {{RESPONSAVEL}},                  │   ││   │
│  │  │  │  {{CARGO}}, abro o presente {{TIPO_LIVRO}},        │   ││   │
│  │  │  │  número {{NUMERO_LIVRO}}, pertencente à Série      │   ││   │
│  │  │  │  {{SERIE}}, contendo {{TOTAL_FOLHAS_EXTENSO}}      │   ││   │
│  │  │  │  folhas numeradas e rubricadas, destinado ao       │   ││   │
│  │  │  │  registro de {{FINALIDADE}}.                       │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  O referido é verdade e dou fé.                    │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  {{LOCAL}}, {{DATA_ABERTURA}}.                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  _______________________________                    │   ││   │
│  │  │  │  {{RESPONSAVEL}}                                    │   ││   │
│  │  │  │  {{CARGO}}                                          │   ││   │
│  │  │  │  {{CARTORIO_NOME}}                                  │   ││   │
│  │  │  │  CNS: {{CNS}}                                       │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  └─────────────────────────────────────────────────────┘   ││   │
│  │  │                                                             ││   │
│  │  │  1250 caracteres                                            ││   │
│  │  │                                                             ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─ Variáveis Disponíveis ──────────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Clique para inserir no template:                        │  │   │
│  │  │                                                           │  │   │
│  │  │  📅 Datas:                                                │  │   │
│  │  │  [{{DATA_ABERTURA}}] [{{DATA_EXTENSO}}] [{{ANO}}]        │  │   │
│  │  │                                                           │  │   │
│  │  │  📚 Livro:                                                │  │   │
│  │  │  [{{NUMERO_LIVRO}}] [{{TIPO_LIVRO}}] [{{SERIE}}]         │  │   │
│  │  │  [{{TOTAL_FOLHAS}}] [{{TOTAL_FOLHAS_EXTENSO}}]           │  │   │
│  │  │                                                           │  │   │
│  │  │  🏢 Cartório:                                             │  │   │
│  │  │  [{{CARTORIO_NOME}}] [{{CNS}}] [{{COMARCA}}]             │  │   │
│  │  │  [{{ESTADO}}] [{{ENDERECO}}] [{{LOCAL}}]                 │  │   │
│  │  │                                                           │  │   │
│  │  │  👤 Responsável:                                          │  │   │
│  │  │  [{{RESPONSAVEL}}] [{{CARGO}}] [{{CPF}}]                 │  │   │
│  │  │                                                           │  │   │
│  │  │  📝 Outros:                                               │  │   │
│  │  │  [{{FINALIDADE}}] [{{OBSERVACOES}}]                      │  │   │
│  │  │                                                           │  │   │
│  │  │  [ℹ️ Ver Documentação Completa]                           │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Cancelar] [💾 Salvar] [👁️ Preview] [📤 Exportar PDF]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação de Template

```
┌─────────────────────────────────────────────────────────────────┐
│  ┌────────────────────────────────────────────────────────┐     │
│  │ ⚠️ Erros no Template                             [× ]  │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │  Foram encontrados os seguintes problemas:             │     │
│  │                                                        │     │
│  │  ✗ Linha 15: Variável inválida "{{DATAA_ABERTURA}}"   │     │
│  │    Você quis dizer: {{DATA_ABERTURA}}?                │     │
│  │                                                        │     │
│  │  ✗ Linha 22: Variável "{{OBSERVACOES}}" não fechada   │     │
│  │    Faltou o fechamento "}}"                           │     │
│  │                                                        │     │
│  │  ⚠️ Linha 8: Variável "{{FINALIDADE}}" opcional        │     │
│  │    Esta variável pode estar vazia em alguns casos     │     │
│  │                                                        │     │
│  │  ┌──────────────────────────────────────────────────┐  │     │
│  │  │ ℹ️ Dica                                           │  │     │
│  │  │                                                  │  │     │
│  │  │ Use o botão "Validar Template" antes de salvar  │  │     │
│  │  │ para verificar se todas as variáveis estão      │  │     │
│  │  │ corretas.                                        │  │     │
│  │  └──────────────────────────────────────────────────┘  │     │
│  │                                                        │     │
│  ├────────────────────────────────────────────────────────┤     │
│  │                                                        │     │
│  │              [🔍 Ver Detalhes]  [OK]                  │     │
│  │                                                        │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 06 - Preview de Modelo

### UC Relacionado
- **UC02:** Configurar Modelo de Termo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config. > Modelos > Preview: CIVIL                 │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Preview do Modelo - CIVIL                                [× ]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Esta é uma prévia com dados de exemplo                      │   │
│  │                                                                 │   │
│  │  ┌─ Dados de Exemplo ──────────────────────────────────────────┐│   │
│  │  │                                                             ││   │
│  │  │  Livro: [Livro A - Nascimentos ▼]  Número: [025]          ││   │
│  │  │  Série: [SEDE ▼]  Total Folhas: [500]                     ││   │
│  │  │                                                             ││   │
│  │  │  [🔄 Atualizar Preview]                                    ││   │
│  │  │                                                             ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─ Preview do Documento ──────────────────────────────────────┐│   │
│  │  │                                                             ││   │
│  │  │  Zoom: [🔍-] [100%] [🔍+]       [📥 Download PDF]          ││   │
│  │  │                                                             ││   │
│  │  │  ┌─────────────────────────────────────────────────────┐   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │           TERMO DE ABERTURA                         │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  Aos 30 (trinta) dias do mês de novembro do ano   │   ││   │
│  │  │  │  de 2025, neste 1º Ofício de Registro Civil,      │   ││   │
│  │  │  │  da Comarca de São Paulo, Estado de São Paulo,    │   ││   │
│  │  │  │  EU, João da Silva, Oficial Titular, abro o       │   ││   │
│  │  │  │  presente Livro A - Nascimentos, número 025       │   ││   │
│  │  │  │  (vinte e cinco), pertencente à Série SEDE,       │   ││   │
│  │  │  │  contendo 500 (quinhentas) folhas numeradas e     │   ││   │
│  │  │  │  rubricadas, destinado ao registro de nascimentos │   ││   │
│  │  │  │  e documentos correlatos.                         │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  O referido é verdade e dou fé.                   │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  São Paulo, 30 de novembro de 2025.               │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │  _______________________________                    │   ││   │
│  │  │  │  João da Silva                                     │   ││   │
│  │  │  │  Oficial Titular                                   │   ││   │
│  │  │  │  1º Ofício de Registro Civil - SP                 │   ││   │
│  │  │  │  CNS: 12345-6                                      │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  │                                                     │   ││   │
│  │  │  └─────────────────────────────────────────────────────┘   ││   │
│  │  │                                                             ││   │
│  │  │  Página 1 de 1                                              ││   │
│  │  │                                                             ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────────┐│   │
│  │  │ ✓ Validação do Template                                    ││   │
│  │  │                                                             ││   │
│  │  │ ✓ Todas as variáveis foram substituídas corretamente       ││   │
│  │  │ ✓ Formatação está correta                                  ││   │
│  │  │ ✓ Tamanho do documento: 1 página (A4)                      ││   │
│  │  │                                                             ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │         [← Voltar ao Editor]   [💾 Salvar Modelo]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Importar Modelo Padrão

### Layout

```
                ┌─────────────────────────────────────────────┐
                │ Importar Modelo Padrão              [×]    │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Selecione o modelo padrão a importar:     │
                │                                             │
                │  ┌─────────────────────────────────────┐   │
                │  │ ◉ CNJ - Provimento 45/2015          │   │
                │  │                                     │   │
                │  │   Modelo oficial do Conselho        │   │
                │  │   Nacional de Justiça para          │   │
                │  │   Termos de Abertura                │   │
                │  │                                     │   │
                │  │   Última atualização: 2024          │   │
                │  │                                     │   │
                │  └─────────────────────────────────────┘   │
                │                                             │
                │  ┌─────────────────────────────────────┐   │
                │  │ ○ CNJ - Modelo Simplificado         │   │
                │  │                                     │   │
                │  │   Versão resumida do modelo CNJ     │   │
                │  │   para livros auxiliares            │   │
                │  │                                     │   │
                │  │   Última atualização: 2024          │   │
                │  │                                     │   │
                │  └─────────────────────────────────────┘   │
                │                                             │
                │  Competência de Destino:                   │
                │  [Selecione a competência           ▼]     │
                │                                             │
                │  ┌───────────────────────────────────────┐ │
                │  │ ℹ️ Nota                                │ │
                │  │                                       │ │
                │  │ O modelo importado poderá ser editado │ │
                │  │ após a importação para se adequar às  │ │
                │  │ necessidades específicas do cartório. │ │
                │  └───────────────────────────────────────┘ │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │      [Cancelar]      [📥 Importar]         │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Download/Impressão de Termo

### UC Relacionado
- **UC05:** Reimprimir Termo

### Layout

```
                ┌─────────────────────────────────────────────┐
                │ Imprimir Termo de Abertura          [×]    │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Documento: Termo Abertura - Livro 025      │
                │                                             │
                │  Opções de Impressão:                       │
                │                                             │
                │  Tipo de Cópia:                             │
                │  ◉ Cópia Integral (Original)                │
                │  ○ Segunda Via (Marca d'água)               │
                │                                             │
                │  Recursos Adicionais:                       │
                │  ☑ Incluir QR Code de Validação             │
                │  ☑ Incluir Informações de Assinatura        │
                │  ☐ Incluir Rodapé com Data/Hora             │
                │                                             │
                │  Qualidade:                                 │
                │  ◉ Alta (300 DPI)                           │
                │  ○ Média (150 DPI)                          │
                │  ○ Rascunho (72 DPI)                        │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ 🖨️ Configurações de Impressora        │  │
                │  │                                       │  │
                │  │ Impressora: [HP LaserJet P2055  ▼]   │  │
                │  │ Tamanho: A4                           │  │
                │  │ Orientação: Retrato                   │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ ℹ️ Informação                          │  │
                │  │                                       │  │
                │  │ Um registro de impressão será criado  │  │
                │  │ para fins de auditoria.               │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  [Cancelar] [📥 Salvar PDF] [🖨️ Imprimir]  │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Validar Assinatura Digital

### Layout

```
                ┌─────────────────────────────────────────────┐
                │ Validação de Assinatura Digital     [×]    │
                ├─────────────────────────────────────────────┤
                │                                             │
                │              ✓                              │
                │                                             │
                │      Assinatura Digital Válida!             │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ Informações do Signatário             │  │
                │  │                                       │  │
                │  │ Nome: João da Silva                   │  │
                │  │ CPF: 123.456.789-00                   │  │
                │  │ E-mail: joao.silva@cartorio.com       │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ Certificado Digital                   │  │
                │  │                                       │  │
                │  │ Tipo: ICP-Brasil A3                   │  │
                │  │ Emissor: AC Certisign RFB G5          │  │
                │  │ Serial: 3A:4B:5C:6D:7E:8F             │  │
                │  │ Validade: 15/06/2023 - 15/06/2026    │  │
                │  │ Status: ✓ Válido                      │  │
                │  │                                       │  │
                │  │ Verificações Realizadas:              │  │
                │  │ ✓ Cadeia de certificados válida       │  │
                │  │ ✓ Não revogado (OCSP)                 │  │
                │  │ ✓ Dentro do período de validade       │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ Timestamp (Carimbo de Tempo)          │  │
                │  │                                       │  │
                │  │ Data/Hora: 30/11/2025 14:45:32       │  │
                │  │ Servidor TSA: ITI                     │  │
                │  │ Status: ✓ Válido                      │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ Hash do Documento                     │  │
                │  │                                       │  │
                │  │ SHA-256:                              │  │
                │  │ 7f8e9d0c1b2a3f4e5d6c7b8a9f0e1d2c    │  │
                │  │ 3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d    │  │
                │  │                                       │  │
                │  │ ✓ Integridade verificada              │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  [📋 Copiar Detalhes]  [🖨️ Imprimir]  [OK] │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Assinatura em Lote

### Layout

```
                ┌─────────────────────────────────────────────┐
                │ Assinatura em Lote                  [×]    │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Assinar múltiplos termos de uma vez:       │
                │                                             │
                │  Termos Selecionados: 5                     │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ ☑ Termo - Livro 024 (Nascimentos)    │  │
                │  │   Status: Pendente                    │  │
                │  ├───────────────────────────────────────┤  │
                │  │ ☑ Termo - Livro 025 (Nascimentos)    │  │
                │  │   Status: Pendente                    │  │
                │  ├───────────────────────────────────────┤  │
                │  │ ☑ Termo - Livro 003 (Casamentos)     │  │
                │  │   Status: Pendente                    │  │
                │  ├───────────────────────────────────────┤  │
                │  │ ☑ Termo - Livro 015 (Óbitos)         │  │
                │  │   Status: Pendente                    │  │
                │  ├───────────────────────────────────────┤  │
                │  │ ☑ Termo - Livro 100 (Notas)          │  │
                │  │   Status: Pendente                    │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  Certificado a Utilizar:                    │
                │  [João da Silva - A3 (Token USB)     ▼]    │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ ⚠️ Atenção                             │  │
                │  │                                       │  │
                │  │ Você está prestes a assinar 5         │  │
                │  │ documentos de uma só vez. Verifique   │  │
                │  │ cada um antes de confirmar.           │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  PIN do Certificado:                        │
                │  [●●●●●●●●]                                │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │      [Cancelar]      [✍️ Assinar Todos]     │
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
│                                  │ ✓ Termo salvo! │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Termo gerado!  │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Termo Gerado:
┌─────────────────────────────────┐
│ ✓ Termo gerado com sucesso!     │
│ Livro 025 - Nascimentos         │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Termo Assinado:
┌─────────────────────────────────┐
│ ✓ Termo assinado com sucesso!   │
│ Livro pronto para uso           │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Modelo Salvo:
┌─────────────────────────────────┐
│ ✓ Modelo salvo com sucesso!     │
│ Será aplicado aos novos livros  │
│ [×]                             │
└─────────────────────────────────┘

Erro - Falha na Assinatura:
┌─────────────────────────────────┐
│ ✗ Erro ao assinar termo         │
│ PIN do certificado incorreto    │
│ [×]                             │
└─────────────────────────────────┘

Erro - Certificado Inválido:
┌─────────────────────────────────┐
│ ✗ Certificado digital inválido  │
│ Verifique a validade            │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Modelo Não Configurado:
┌─────────────────────────────────┐
│ ⚠ Modelo não configurado        │
│ Configure antes de gerar termos │
│ [×]                             │
└─────────────────────────────────┘

Info - Download Iniciado:
┌─────────────────────────────────┐
│ ℹ️ Download iniciado              │
│ Termo_Livro_025.pdf             │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Progress Bar - Assinatura

```
Processando Assinatura:
[✓ Validar] [✓ Hash] [⏳ Assinar] [○ Timestamp] [○ Salvar]
────────────────────────────────────────────────────────
[████████████████████░░░░░░░░] 60%
```

### Timeline de Histórico

```
  ●───────────────────────────────────────
  │ 30/11/2025 10:30 - Termo gerado
  │ Por: Sistema (Automático)
  │ Status: Sucesso
  │
  ○───────────────────────────────────────
  │ 30/11/2025 14:45 - Termo assinado
  │ Por: João da Silva
  │ Certificado: AC Certisign
  │ Status: Sucesso
  │
  ○───────────────────────────────────────
  │ 30/11/2025 15:20 - Download realizado
  │ Por: Maria Santos
  │ Tipo: Cópia Integral
  │
  ○───────────────────────────────────────
  │ 30/11/2025 16:10 - Impressão
  │ Por: João da Silva
  │ Tipo: 2ª Via com QR Code
```

### Status Badges

```
Status de Termo:
[✓ Assinado] [⚠️ Pendente] [🔄 Gerando] [✗ Erro]

Status de Certificado:
[✓ Válido] [⚠️ Expira em 30 dias] [✗ Expirado] [✗ Revogado]

Tipo de Certificado:
[🔐 A3 - Token] [📄 A1 - Arquivo] [☁️ Cloud]
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab         : Navega entre campos e botões
Shift+Tab   : Volta campo anterior
Enter       : Confirma ação/avança wizard
Esc         : Fecha modal/cancela assinatura
Ctrl+P      : Impressão rápida
Ctrl+S      : Salvar modelo
```

### Indicadores de Foco

```
Campo sem foco:  [PIN: ●●●●●●●●]
Campo com foco:  [PIN: ████████] (destaque azul)
Botão com foco:  [█ Assinar █] (borda destacada)
```

---

## Responsividade

### Adaptação para Tablet

```
┌───────────────────────────────────────┐
│ Termo de Abertura - Livro 025         │
├───────────────────────────────────────┤
│                                       │
│ [Preview do Termo em 2 colunas]       │
│                                       │
│ ┌─────────────┬─────────────────────┐ │
│ │ Informações │ Preview do PDF      │ │
│ │             │                     │ │
│ │ Status      │ [Visualizador]      │ │
│ │ Assinatura  │                     │ │
│ │             │                     │ │
│ └─────────────┴─────────────────────┘ │
│                                       │
│ [Ações]                               │
│                                       │
└───────────────────────────────────────┘
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Editor WYSIWYG:** TinyMCE, CKEditor ou Quill
- **Visualizador PDF:** PDF.js ou React-PDF
- **Assinatura Digital:** Biblioteca ICP-Brasil compatível
- **Validação:** CryptoAPI para validação de certificados
- **QR Code:** qrcode.js para geração de QR codes

### Bibliotecas de Assinatura Digital
- **Web PKI:** Lacuna Web PKI (integração com ICP-Brasil)
- **Validação:** OpenSSL para validação de certificados
- **TSA:** Integração com servidores de timestamp ITI

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Pendente: Laranja (#ff9800)
  - Erro: Vermelho (#f44336)
  - Certificado Válido: Verde (#4caf50)
- **Animações:**
  - Loading: 300ms
  - Wizard Steps: 200ms fade
  - Toast: 250ms slide-in

### Boas Práticas
- [x] Validação em tempo real de certificados
- [x] Feedback visual durante assinatura
- [x] Wizard com progresso claro
- [x] Preview antes de assinar
- [x] Log completo de ações
- [x] Validação de integridade do PDF
- [x] Suporte a assinatura em lote
- [x] Histórico de impressões
- [x] QR Code para validação externa

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial com todos os wireframes |
