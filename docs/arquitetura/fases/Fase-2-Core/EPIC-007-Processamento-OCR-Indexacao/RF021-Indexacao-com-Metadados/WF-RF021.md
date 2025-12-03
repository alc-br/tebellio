# Wireframes - RF021

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF021 - Indexacao com Metadados]
**UC Relacionado:** [UC-RF021]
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
[Tela 01 - Editar Metadados do Documento]
         │
         ├─→ [Salvar] ──→ Documento Reindexado
         │
         └─→ [Cancelar] ──→ Retorna sem alterações

[Tela 02 - Configurar Schema de Metadados]
         │
         ├─→ [Salvar Schema] ──→ Schema Configurado
         │
         └─→ [Adicionar Campo] ──→ [Tela 03 - Definir Campo]

[Tela 04 - Reindexação em Massa]
         │
         └─→ [Iniciar] ──→ Processo de Reindexação
```

---

## Tela 01 - Editar Metadados do Documento

### UC Relacionado
- **UC03:** Editar Metadados
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > DOC-2025-00123 > Editar Metadados    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Metadados do Documento                           [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Documento: DOC-2025-00123 - Certidão de Nascimento            │   │
│  │  Tipo: CERTIDAO_NASCIMENTO                                     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ ℹ️ Campos com indicador de confiança da extração      │    │   │
│  │  │ ✓ Alta (>90%) | ⚠ Média (70-90%) | ✗ Baixa (<70%)    │    │   │
│  │  └────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Dados Principais ────────────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  Nome Registrado *                                    │     │   │
│  │  │  [Joao da Silva Santos                    ] ✓ 95%    │     │   │
│  │  │                                                        │     │   │
│  │  │  Data de Nascimento *                                 │     │   │
│  │  │  [15/01/2025         ] 📅 ✓ 98%                       │     │   │
│  │  │                                                        │     │   │
│  │  │  Hora de Nascimento                                   │     │   │
│  │  │  [14:30              ]                                │     │   │
│  │  │                                                        │     │   │
│  │  │  Local de Nascimento *                                │     │   │
│  │  │  [São Paulo - SP                      ] ✓ 90%        │     │   │
│  │  │                                                        │     │   │
│  │  │  Matrícula *                                          │     │   │
│  │  │  [NAC-2025-00123                      ] ✓ 99%        │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Filiação ────────────────────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  Nome do Pai                                          │     │   │
│  │  │  [Jose Santos                         ] ⚠ 72%        │     │   │
│  │  │  ℹ️ Baixa confiança - Revisar texto OCR              │     │   │
│  │  │                                                        │     │   │
│  │  │  Nome da Mãe *                                        │     │   │
│  │  │  [Maria Oliveira                      ] ✗ 0%         │     │   │
│  │  │  ⚠️ Não detectado automaticamente                     │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Informações Adicionais ──────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  CPF                                                   │     │   │
│  │  │  [___.___.___-__                      ]               │     │   │
│  │  │                                                        │     │   │
│  │  │  RG                                                    │     │   │
│  │  │  [_________________________           ]               │     │   │
│  │  │                                                        │     │   │
│  │  │  Observações                                          │     │   │
│  │  │  [_____________________________________________]       │     │   │
│  │  │  [_____________________________________________]       │     │   │
│  │  │  [_____________________________________________]       │     │   │
│  │  │  0 / 500 caracteres                                   │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Texto OCR (Referência) ──────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  Aos quinze dias do mês de janeiro do ano de         │     │   │
│  │  │  dois mil e vinte e cinco, nasceu Joao da Silva      │     │   │
│  │  │  Santos, filho de Jose Santos e Maria Oliveira,      │     │   │
│  │  │  na cidade de São Paulo, Estado de São Paulo...      │     │   │
│  │  │                                                        │     │   │
│  │  │  [Ver Texto Completo]                                 │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Livro e Localização ─────────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  Livro: A-001 | Folha: 15 | Termo: 00123             │     │   │
│  │  │  Data de Registro: 20/01/2025                         │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar e Reindexar]         │   │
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
│ Editar Metadados          │
│                           │
│ DOC-2025-00123            │
│ Certidão Nascimento       │
│                           │
│ Dados Principais          │
│ ────────────────          │
│ Nome *                    │
│ [Joao da Silva   ] ✓ 95% │
│                           │
│ Data Nasc *               │
│ [15/01/2025      ] ✓ 98% │
│                           │
│ Local *                   │
│ [São Paulo - SP  ] ✓ 90% │
│                           │
│ Matrícula *               │
│ [NAC-2025-00123  ] ✓ 99% │
│                           │
│ Filiação                  │
│ ────────                  │
│ Nome Pai                  │
│ [Jose Santos     ] ⚠ 72% │
│ ⚠️ Revisar confiança      │
│                           │
│ Nome Mãe *                │
│ [Maria Oliveira  ] ✗ 0%  │
│ ⚠️ Não detectado          │
│                           │
│ ┌───────────────────────┐ │
│ │ Texto OCR (Ref)       │ │
│ │ Aos quinze dias...    │ │
│ │ [Ver Completo]        │ │
│ └───────────────────────┘ │
│                           │
│ [Cancelar]  [Salvar]      │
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
│     Extraindo metadados...      │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Salvando
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Salvando...          │
│                                 │
│     Atualizando metadados...    │
│     Reindexando documento...    │
│                                 │
│     [████████████] 100%         │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro de Validação
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro de Validação           │
│                                 │
│   Campos com problemas:         │
│   • Nome da Mãe: obrigatório    │
│   • CPF: formato inválido       │
│                                 │
│   [Corrigir]                    │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Configurar Schema de Metadados

### UC Relacionado
- **UC04:** Configurar Schema de Metadados
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Schemas de Metadados               │
│                                                          [+ Novo Schema]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Schemas de Metadados por Tipo de Documento                     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Filtros ▼] [Tipo ▼]                    [____________] [🔍]   │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐ │   │
│  │  │ Tipo                │ Campos │ Status  │ Ações            │ │   │
│  │  ├─────────────────────┼────────┼─────────┼──────────────────┤ │   │
│  │  │ Certidão Nascimento │   7    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  │ Certidão Casamento  │   8    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  │ Certidão Óbito      │   6    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  │ Escritura Pública   │  12    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  │ Procuração          │   9    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  │ Registro Imóveis    │  15    │ ● Ativo │ [Editar] [Clonar]│ │   │
│  │  └─────────────────────┴────────┴─────────┴──────────────────┘ │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout de Edição de Schema

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Schemas > Certidão Nascimento      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configurar Schema: Certidão de Nascimento              [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Tipo de Documento                                             │   │
│  │  [CERTIDAO_NASCIMENTO                                  ] 🔒     │   │
│  │  ℹ️ Tipo não pode ser alterado após criação                    │   │
│  │                                                                 │   │
│  │  Nome de Exibição *                                            │   │
│  │  [Certidão de Nascimento_________________________]             │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [Registro civil de nascimento conforme CNJ______]             │   │
│  │  0 / 200 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─ Campos do Schema ────────────────────────────────────┐     │   │
│  │  │                                              [+ Campo] │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 1. Nome Registrado                              │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: text                                      │  │     │   │
│  │  │  │ ☑ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: NER (Pessoa)                          │  │     │   │
│  │  │  │ Validação: min 3, max 200 caracteres            │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 2. Data de Nascimento                           │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: date                                      │  │     │   │
│  │  │  │ ☑ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: Regex (\d{2}/\d{2}/\d{4})             │  │     │   │
│  │  │  │ Validação: formato DD/MM/YYYY                   │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 3. Nome do Pai                                  │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: text                                      │  │     │   │
│  │  │  │ ☐ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: NER (Pessoa)                          │  │     │   │
│  │  │  │ Validação: max 200 caracteres                   │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 4. Nome da Mãe                                  │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: text                                      │  │     │   │
│  │  │  │ ☑ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: NER (Pessoa)                          │  │     │   │
│  │  │  │ Validação: min 3, max 200 caracteres            │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 5. Local de Nascimento                          │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: text                                      │  │     │   │
│  │  │  │ ☑ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: NER (Local)                           │  │     │   │
│  │  │  │ Validação: max 200 caracteres                   │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 6. Matrícula                                    │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: text                                      │  │     │   │
│  │  │  │ ☑ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: Regex ([A-Z]+-\d{4}-\d+)              │  │     │   │
│  │  │  │ Validação: formato NAC-YYYY-NNNNN               │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  │  ┌─────────────────────────────────────────────────┐  │     │   │
│  │  │  │ 7. Hora de Nascimento                           │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ Tipo: time                                      │  │     │   │
│  │  │  │ ☐ Obrigatório                                   │  │     │   │
│  │  │  │ Extrator: Regex (\d{2}:\d{2})                   │  │     │   │
│  │  │  │ Validação: formato HH:MM                        │  │     │   │
│  │  │  │                                                 │  │     │   │
│  │  │  │ [▲] [▼] [Editar] [Deletar]                     │  │     │   │
│  │  │  └─────────────────────────────────────────────────┘  │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Atenção: Alterações em Schemas                │           │   │
│  │  │                                                 │           │   │
│  │  │ Este schema possui 1.234 documentos associados. │           │   │
│  │  │ Alterações podem impactar documentos existentes.│           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │     [Importar JSON]    [Cancelar]         [Salvar Schema]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando...        │
│                                 │
│     Carregando schemas...       │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Schemas)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum schema encontrado      │
│                                 │
│   [+ Criar Primeiro Schema]     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro ao Salvar
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao salvar schema       │
│                                 │
│   Erro: Campo duplicado         │
│   'nome_registrado' já existe   │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 03 - Adicionar/Editar Campo do Schema

### UC Relacionado
- **UC04:** Configurar Schema de Metadados
- **Ator:** Administrador do Cartório

### Modal de Campo

```
                ┌─────────────────────────────────────────────┐
                │ Adicionar Campo ao Schema         [×]       │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Nome do Campo *                            │
                │  [cpf_registrado___________]                │
                │  ℹ️ Use snake_case sem espaços              │
                │                                             │
                │  Label de Exibição *                        │
                │  [CPF do Registrado________]                │
                │  (Como aparece na interface)                │
                │                                             │
                │  Tipo de Dado *                             │
                │  [CPF                      ▼]               │
                │  • text    • number  • date                 │
                │  • time    • cpf     • cnpj                 │
                │  • email   • phone   • select               │
                │                                             │
                │  ☑ Campo Obrigatório                        │
                │                                             │
                │  Método de Extração                         │
                │  [Regex                    ▼]               │
                │  • Manual  • Regex  • NER                   │
                │                                             │
                │  Padrão de Extração (Regex)                 │
                │  [\d{3}\.\d{3}\.\d{3}-\d{2}_]               │
                │  ℹ️ Expressão regular para extração         │
                │                                             │
                │  ┌─ Validações ──────────────────────────┐  │
                │  │                                       │  │
                │  │  Validação                            │  │
                │  │  [CPF válido            ▼]            │  │
                │  │                                       │  │
                │  │  Mensagem de Erro Customizada         │  │
                │  │  [CPF inválido. Verifique.__]         │  │
                │  │                                       │  │
                │  │  Valor Padrão (opcional)              │  │
                │  │  [_________________________]          │  │
                │  │                                       │  │
                │  │  Placeholder                          │  │
                │  │  [000.000.000-00________]             │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ┌─ Configurações Avançadas ────────────┐   │
                │  │                                      │   │
                │  │  ☑ Indexar para busca full-text      │   │
                │  │  ☑ Permitir busca fuzzy              │   │
                │  │  ☐ Campo sensível (LGPD)             │   │
                │  │  ☐ Criptografar em repouso           │   │
                │  │                                      │   │
                │  └──────────────────────────────────────┘   │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Cancelar]            [Adicionar Campo] │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 04 - Reindexação em Massa

### UC Relacionado
- **UC05:** Reindexar Documento
- **Ator:** Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Reindexação em Massa               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Reindexação em Massa de Documentos                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Escopo da Reindexação ───────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  Tipo de Documento                                    │     │   │
│  │  │  [Certidão de Nascimento                       ▼]     │     │   │
│  │  │                                                        │     │   │
│  │  │  Período                                              │     │   │
│  │  │  De: [01/01/2024      ] 📅                            │     │   │
│  │  │  Até: [31/12/2024      ] 📅                           │     │   │
│  │  │                                                        │     │   │
│  │  │  Livro (opcional)                                     │     │   │
│  │  │  [Todos os livros                              ▼]     │     │   │
│  │  │                                                        │     │   │
│  │  │  Status do Documento                                  │     │   │
│  │  │  ☑ Ativos    ☐ Arquivados    ☐ Excluídos             │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Resumo ──────────────────────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  📊 Estatísticas                                      │     │   │
│  │  │                                                        │     │   │
│  │  │  Documentos Selecionados: 15.234                      │     │   │
│  │  │  Total Estimado:          ~2.8 GB                     │     │   │
│  │  │  Tempo Estimado:          ~45 minutos                 │     │   │
│  │  │                                                        │     │   │
│  │  │  ℹ️ Baseado em média de 120 docs/minuto               │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─ Opções de Reindexação ───────────────────────────────┐     │   │
│  │  │                                                        │     │   │
│  │  │  ☐ Reprocessar OCR também                             │     │   │
│  │  │     ℹ️ Aumenta tempo para ~3 horas                    │     │   │
│  │  │                                                        │     │   │
│  │  │  ☑ Aplicar schema atualizado                          │     │   │
│  │  │     ℹ️ Usa configuração mais recente                  │     │   │
│  │  │                                                        │     │   │
│  │  │  ☑ Validar metadados                                  │     │   │
│  │  │     ℹ️ Marca documentos com erros                     │     │   │
│  │  │                                                        │     │   │
│  │  │  ☐ Executar em segundo plano                          │     │   │
│  │  │     ℹ️ Notifica por email ao concluir                 │     │   │
│  │  │                                                        │     │   │
│  │  │  Prioridade                                           │     │   │
│  │  │  ○ Baixa   ◉ Média   ○ Alta                          │     │   │
│  │  │                                                        │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Atenção                                      │           │   │
│  │  │                                                 │           │   │
│  │  │ • Reindexação em massa pode impactar performance│           │   │
│  │  │ • Recomendado executar fora do horário comercial│           │   │
│  │  │ • Processo pode ser pausado/cancelado           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Iniciar Reindexação]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela de Progresso da Reindexação

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Reindexação > Em Andamento         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Reindexação em Andamento                                       │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⏳ Processando...                                              │   │
│  │                                                                 │   │
│  │  ┌─ Progresso Geral ──────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  [████████████████████████░░░░░░░░░░░░] 65%            │    │   │
│  │  │                                                         │    │   │
│  │  │  Documentos: 9.902 / 15.234                            │    │   │
│  │  │  Tempo Decorrido: 28 minutos                           │    │   │
│  │  │  Tempo Restante: ~17 minutos                           │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Detalhes ─────────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Velocidade Atual:    125 docs/min                     │    │   │
│  │  │  Velocidade Média:    120 docs/min                     │    │   │
│  │  │                                                         │    │   │
│  │  │  ✓ Sucesso:           9.850                            │    │   │
│  │  │  ⚠ Com Avisos:        48                               │    │   │
│  │  │  ✗ Com Erros:         4                                │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Log de Processamento (Últimos 10) ───────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  14:32:15 ✓ DOC-2024-09901 reindexado                 │    │   │
│  │  │  14:32:15 ✓ DOC-2024-09902 reindexado                 │    │   │
│  │  │  14:32:16 ⚠ DOC-2024-09903 metadado incompleto        │    │   │
│  │  │  14:32:16 ✓ DOC-2024-09904 reindexado                 │    │   │
│  │  │  14:32:17 ✗ DOC-2024-09905 erro de validação          │    │   │
│  │  │  14:32:17 ✓ DOC-2024-09906 reindexado                 │    │   │
│  │  │  14:32:18 ✓ DOC-2024-09907 reindexado                 │    │   │
│  │  │  14:32:18 ✓ DOC-2024-09908 reindexado                 │    │   │
│  │  │  14:32:19 ✓ DOC-2024-09909 reindexado                 │    │   │
│  │  │  14:32:19 ✓ DOC-2024-09910 reindexado                 │    │   │
│  │  │                                                         │    │   │
│  │  │  [Ver Log Completo]                                    │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Documentos com Erro ──────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  DOC-2024-05423 - CPF inválido em metadados           │    │   │
│  │  │  DOC-2024-07891 - Data de nascimento fora do range    │    │   │
│  │  │  DOC-2024-09905 - Nome da mãe obrigatório ausente     │    │   │
│  │  │  DOC-2024-12045 - Livro não encontrado no sistema     │    │   │
│  │  │                                                         │    │   │
│  │  │  [Exportar Lista de Erros]                             │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Pausar]              [Cancelar Processo]            │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela de Conclusão da Reindexação

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Reindexação > Concluída            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Reindexação Concluída                                          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                         ✓                                       │   │
│  │                                                                 │   │
│  │           Processo concluído com sucesso!                       │   │
│  │                                                                 │   │
│  │  ┌─ Resumo Final ─────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Total Processado:    15.234 documentos                │    │   │
│  │  │  Tempo Total:         45 minutos 23 segundos           │    │   │
│  │  │  Velocidade Média:    120 docs/minuto                  │    │   │
│  │  │                                                         │    │   │
│  │  │  ✓ Sucesso:           15.178 (99.6%)                   │    │   │
│  │  │  ⚠ Com Avisos:        52 (0.3%)                        │    │   │
│  │  │  ✗ Com Erros:         4 (0.1%)                         │    │   │
│  │  │                                                         │    │   │
│  │  │  Início:  14:00:00 - 01/12/2025                        │    │   │
│  │  │  Término: 14:45:23 - 01/12/2025                        │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Documentos Reindexados com Sucesso ──────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  • Todos os metadados atualizados                      │    │   │
│  │  │  • Índice de busca sincronizado                        │    │   │
│  │  │  • Schema mais recente aplicado                        │    │   │
│  │  │  • Validações executadas                               │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Documentos com Avisos (52) ───────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  • 48 docs: campos opcionais vazios                    │    │   │
│  │  │  • 4 docs: baixa confiança em extração NER             │    │   │
│  │  │                                                         │    │   │
│  │  │  [Ver Lista Completa de Avisos]                        │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Documentos com Erros (4) ─────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  DOC-2024-05423 - CPF inválido                         │    │   │
│  │  │  DOC-2024-07891 - Data fora do range                   │    │   │
│  │  │  DOC-2024-09905 - Campo obrigatório ausente            │    │   │
│  │  │  DOC-2024-12045 - Referência de livro inválida         │    │   │
│  │  │                                                         │    │   │
│  │  │  [Exportar Lista]  [Corrigir Erros]                    │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📧 Relatório enviado para:                      │           │   │
│  │  │ admin@cartorio.com.br                           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │   [Baixar Relatório PDF]  [Nova Reindexação]  [Voltar]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Pausada
```
┌─────────────────────────────────┐
│                                 │
│         ⏸ Pausada               │
│                                 │
│     Processo pausado            │
│     em 65% (9.902/15.234)       │
│                                 │
│     [Retomar]  [Cancelar]       │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro Crítico
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro Crítico                │
│                                 │
│   Elasticsearch indisponível    │
│   Processo interrompido         │
│                                 │
│   Progresso: 4.532/15.234       │
│   Retomável: Sim                │
│                                 │
│   [Ver Log]  [Tentar Novamente] │
│                                 │
└─────────────────────────────────┘
```

---

## Modal - Confirmação de Salvamento

### Salvar Metadados

```
                ┌─────────────────────────────────────┐
                │ Salvar Metadados              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✓ Confirmar Alterações             │
                │                                     │
                │  Campos alterados:                  │
                │                                     │
                │  • Nome da Mãe: adicionado          │
                │  • Nome do Pai: corrigido           │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Ações que serão          │    │
                │  │    executadas:              │    │
                │  │                             │    │
                │  │ • Atualizar metadados       │    │
                │  │ • Reindexar documento       │    │
                │  │ • Registrar em auditoria    │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Tempo estimado: ~5 segundos        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Confirmar Salvar]│
                │                                     │
                └─────────────────────────────────────┘
```

### Sucesso ao Salvar

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Metadados salvos com sucesso!      │
                │                                     │
                │  Documento: DOC-2025-00123          │
                │  Reindexado em: 3.2 segundos        │
                │                                     │
                │  O documento já está disponível     │
                │  para busca com os novos dados.     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro de Validação

```
                ┌─────────────────────────────────────┐
                │ Erro de Validação             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível salvar.           │
                │                                     │
                │  Erros encontrados:                 │
                │                                     │
                │  • Nome da Mãe: campo obrigatório   │
                │  • CPF: formato inválido            │
                │    (esperado: 000.000.000-00)       │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes técnicos:          │    │
                │  │ validation_error            │    │
                │  │ required_field_missing      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Detalhes]    [Corrigir]       │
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
│ │  ✓ Metadados      │ │
│ │    salvos!  [×]   │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso:
┌─────────────────────────────┐
│ ✓ Metadados salvos          │
│ Documento reindexado  [×]   │
└─────────────────────────────┘

Erro:
┌─────────────────────────────┐
│ ✗ Erro ao salvar            │
│ Verifique os campos   [×]   │
└─────────────────────────────┘

Aviso:
┌─────────────────────────────┐
│ ⚠ Baixa confiança na        │
│   extração - revisar  [×]   │
└─────────────────────────────┘

Informação:
┌─────────────────────────────┐
│ ℹ️ Reindexação iniciada     │
│ Acompanhe progresso   [×]   │
└─────────────────────────────┘

Processamento:
┌─────────────────────────────┐
│ ⏳ Reindexando...           │
│ 9.902/15.234 (65%)    [×]   │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Indicador de Confiança

```
┌──────────────────────────────┐
│ Campo: [Valor_______] ✓ 95%  │  Alta confiança
│ Campo: [Valor_______] ⚠ 72%  │  Média confiança
│ Campo: [Valor_______] ✗ 0%   │  Não detectado
└──────────────────────────────┘
```

### Progress Bar com Detalhes

```
Reindexação: [████████████░░░░] 65%

Detalhes:
• Processados: 9.902 / 15.234
• Sucesso: 9.850
• Erros: 4
• Tempo: 28 min / ~45 min
```

### Card de Estatísticas

```
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  📊 Total        │  │  ✓ Sucesso       │  │  ✗ Erros         │
│                  │  │                  │  │                  │
│  15.234          │  │  15.178          │  │  4               │
│  documentos      │  │  (99.6%)         │  │  (0.1%)          │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

### Accordion de Logs

```
┌─────────────────────────────────┐
│ ▼ Log de Processamento          │
│                                 │
│   14:32:15 ✓ DOC-2024-09901    │
│   14:32:15 ✓ DOC-2024-09902    │
│   14:32:16 ⚠ DOC-2024-09903    │
│   14:32:17 ✗ DOC-2024-09905    │
│                                 │
│   [Ver Mais] [Exportar]         │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ ► Documentos com Erro (4)       │
└─────────────────────────────────┘
```

### Tags de Status

```
[✓ Indexado] [⚠ Revisão Pendente] [✗ Erro] [⏳ Processando]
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

#### Desktop - Formulário de Metadados (2 colunas)
```
┌──────────────────┬──────────────────┐
│  Nome: [____]    │  Data: [____]    │
│  Pai: [____]     │  Mãe: [____]     │
└──────────────────┴──────────────────┘
```

#### Mobile - Formulário de Metadados (1 coluna)
```
┌──────────────────┐
│  Nome: [____]    │
│  Data: [____]    │
│  Pai: [____]     │
│  Mãe: [____]     │
└──────────────────┘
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
Space     : Marca checkbox
Ctrl+S    : Atalho para salvar
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda destacada)
Erro no campo:   [_____________] (borda vermelha)
                 ✗ Mensagem de erro abaixo
```

### Labels e ARIA

```
<input
  id="nome_registrado"
  aria-label="Nome registrado do nascimento"
  aria-required="true"
  aria-invalid="false"
  aria-describedby="nome-help"
/>
<span id="nome-help">Conforme consta no documento</span>
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular (conforme stack do projeto)
- **UI Library:** Fuse React Admin Template (Material Design)
- **Busca/Indexação:** Elasticsearch
- **OCR:** Tesseract OCR / AWS Textract
- **NER:** spaCy / Stanford NER
- **Validação:** Yup / Joi

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: #4caf50 (verde)
  - Erro: #f44336 (vermelho)
  - Aviso: #ff9800 (laranja)
  - Info: #2196f3 (azul)
- **Tipografia:**
  - Fonte principal: Roboto
  - Fonte mono: Roboto Mono (para códigos/logs)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas (extração, indexação)
- [ ] Validação em tempo real de CPF, datas, formatos
- [ ] Mensagens de erro claras e acionáveis
- [ ] Indicadores de confiança da extração automática
- [ ] Texto OCR disponível para referência durante edição
- [ ] Auto-save em rascunho para evitar perda de dados
- [ ] Confirmação antes de reindexação em massa
- [ ] Logs detalhados de processos batch
- [ ] Exportação de relatórios (PDF, CSV)
- [ ] Breadcrumbs para navegação contextual
- [ ] Responsividade mobile-first

### Performance
- [ ] Lazy loading de schemas com muitos campos
- [ ] Paginação de logs de reindexação
- [ ] Debounce em campos de busca
- [ ] Cache de schemas frequentes
- [ ] WebSockets para progresso em tempo real
- [ ] Compressão de texto OCR longo
- [ ] Indexação incremental quando possível

### Segurança
- [ ] Validação de permissões para edição de metadados
- [ ] Auditoria de todas as alterações
- [ ] Sanitização de inputs (XSS)
- [ ] Rate limiting em API de indexação
- [ ] Criptografia de campos sensíveis (LGPD)
- [ ] Mascaramento de CPF/dados pessoais em logs

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
