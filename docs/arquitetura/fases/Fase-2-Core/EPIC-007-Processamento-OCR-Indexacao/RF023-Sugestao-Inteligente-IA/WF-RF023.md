# Wireframes - RF023

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF023 - Sugestao Inteligente (IA)]
**UC Relacionado:** [UC-RF023]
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
🤖 IA/Automação
🔴 Alta prioridade
🟡 Media prioridade
🟢 Baixa prioridade
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Upload/Visualização]
         │
         ├─→ [OCR Executado] ──→ [Tela 02 - Classificação Inteligente]
         │                                    │
         │                                    ├─→ [Confirmar] ──→ [Tela 03 - Campos Auto-preenchidos]
         │                                    │                           │
         │                                    │                           ├─→ [Revisar] ──→ [Tela 04 - Detecção de Anomalias]
         │                                    │                           │                         │
         │                                    │                           │                         └─→ [Salvar] ──→ [Tela 01]
         │                                    │                           │
         │                                    └─→ [Corrigir] ──→ [Tela 03]
         │
         └─→ [Configurações] ──→ [Tela 05 - Dashboard de Aprendizado]
```

---

## Tela 01 - Visualização de Documento com OCR

### UC Relacionado
- **UC01:** Sugerir Classificação de Documento
- **Ator:** Usuário, Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Documentos > Visualizar > Doc #12345                       │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Documento #12345 - certidao_nascimento.pdf                              │   │
│  │                                                                         │   │
│  │  [← Voltar]  [✏️ Editar]  [🗑️ Excluir]  [⬇️ Download]  [🔄 Reprocessar] │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌──────────────────────────────────┬────────────────────────────────────────┐ │
│  │ VISUALIZADOR PDF                 │ METADADOS                              │ │
│  ├──────────────────────────────────┼────────────────────────────────────────┤ │
│  │                                  │                                        │ │
│  │  ┌────────────────────────────┐  │ Status OCR: ✓ Concluído               │ │
│  │  │                            │  │ Confiança: 98%                         │ │
│  │  │    [Prévia do PDF]         │  │                                        │ │
│  │  │                            │  │ ┌────────────────────────────────────┐ │ │
│  │  │    Certidão de             │  │ │ 🤖 Classificação Inteligente       │ │ │
│  │  │    Nascimento              │  │ ├────────────────────────────────────┤ │ │
│  │  │                            │  │ │                                    │ │ │
│  │  │    João da Silva Santos    │  │ │ A IA identificou:                  │ │ │
│  │  │                            │  │ │                                    │ │ │
│  │  │    [Página 1 de 1]         │  │ │ ● Certidão de Nascimento           │ │ │
│  │  │                            │  │ │   Confiança: 92% [████████░░]      │ │ │
│  │  └────────────────────────────┘  │ │                                    │ │ │
│  │                                  │ │ ○ Certidão de Casamento            │ │ │
│  │  [Zoom -] [100%] [Zoom +]        │ │   Confiança: 5% [░░░░░░░░░░]       │ │ │
│  │                                  │ │                                    │ │ │
│  │  [◄ Anterior] [Próximo ►]        │ │ ○ Outros                           │ │ │
│  │                                  │ │   Confiança: 3% [░░░░░░░░░░]       │ │ │
│  │                                  │ │                                    │ │ │
│  │                                  │ │ Palavras-chave:                    │ │ │
│  │                                  │ │ [nasceu] [filho de] [registrado]   │ │ │
│  │                                  │ │ [nascimento] [dia] [mês] [ano]     │ │ │
│  │                                  │ │                                    │ │ │
│  │                                  │ │ [Corrigir Tipo ▼]  [Confirmar ✓]   │ │ │
│  │                                  │ │                                    │ │ │
│  │                                  │ └────────────────────────────────────┘ │ │
│  │                                  │                                        │ │
│  │                                  │ ┌────────────────────────────────────┐ │ │
│  │                                  │ │ ℹ️ Informações do Arquivo          │ │ │
│  │                                  │ ├────────────────────────────────────┤ │ │
│  │                                  │ │ Nome: certidao_nascimento.pdf      │ │ │
│  │                                  │ │ Tamanho: 245 KB                    │ │ │
│  │                                  │ │ Upload: 01/12/2025 14:30           │ │ │
│  │                                  │ │ Por: Maria Santos                  │ │ │
│  │                                  │ │ OCR: Tesseract 5.0                 │ │ │
│  │                                  │ │ Páginas: 1                         │ │ │
│  │                                  │ └────────────────────────────────────┘ │ │
│  │                                  │                                        │ │
│  └──────────────────────────────────┴────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌─────────────────────────────────┐
│ ÁREA DE CONTEÚDO                │
├─────────────────────────────────┤
│                                 │
│ Doc #12345                      │
│ certidao_nascimento.pdf         │
│                                 │
│ ┌─────────────────────────────┐ │
│ │                             │ │
│ │   [Prévia PDF]              │ │
│ │                             │ │
│ │   Certidão de               │ │
│ │   Nascimento                │ │
│ │                             │ │
│ │   [Pág 1/1]                 │ │
│ │                             │ │
│ └─────────────────────────────┘ │
│                                 │
│ [Zoom -] [100%] [Zoom +]        │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🤖 Classificação IA         │ │
│ │                             │ │
│ │ ● Certidão Nascimento       │ │
│ │   92% [████████░░]          │ │
│ │                             │ │
│ │ ○ Certidão Casamento        │ │
│ │   5% [░░░░░░░░░░]           │ │
│ │                             │ │
│ │ ○ Outros  3%                │ │
│ │                             │ │
│ │ Palavras-chave:             │ │
│ │ [nasceu] [filho de]         │ │
│ │ [registrado] [nascimento]   │ │
│ │                             │ │
│ │ [Corrigir ▼] [Confirmar ✓]  │ │
│ └─────────────────────────────┘ │
│                                 │
│ [← Voltar] [Editar] [Excluir]   │
│                                 │
└─────────────────────────────────┘
```

### Estados da Tela

#### Estado: OCR em Processamento
```
┌─────────────────────────────────────────────────┐
│                                                 │
│         🤖 Processando OCR...                   │
│                                                 │
│     [████████████░░░░░░] 65%                    │
│                                                 │
│     Extraindo texto do documento...             │
│     Tempo estimado: 15 segundos                 │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Classificação em Andamento
```
┌─────────────────────────────────────────────────┐
│                                                 │
│         🤖 Classificando documento...           │
│                                                 │
│     ⏳ Aguarde                                   │
│                                                 │
│     Analisando conteúdo com IA...               │
│     Identificando tipo de documento...          │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Erro no OCR
```
┌─────────────────────────────────────────────────┐
│                                                 │
│   ✗ Erro ao processar OCR                       │
│                                                 │
│   Mensagem: Documento ilegível ou              │
│   corrompido. Qualidade muito baixa.            │
│                                                 │
│   Sugestões:                                    │
│   • Faça upload de arquivo com melhor qualidade │
│   • Verifique se o arquivo não está corrompido  │
│                                                 │
│   [Fazer novo upload] [Tentar Novamente]        │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Tela 02 - Modal de Correção de Classificação

### UC Relacionado
- **UC01:** Sugerir Classificação de Documento
- **Ator:** Usuário

### Modal de Correção

```
                    ┌─────────────────────────────────────────────┐
                    │ Corrigir Tipo de Documento          [×]     │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │  ℹ️ A IA sugeriu: Certidão de Nascimento    │
                    │     (92% de confiança)                      │
                    │                                             │
                    │  Selecione o tipo correto:                  │
                    │                                             │
                    │  [Tipo de Documento                    ▼]   │
                    │                                             │
                    │  Opções:                                    │
                    │  ○ Certidão de Nascimento                   │
                    │  ○ Certidão de Casamento                    │
                    │  ○ Certidão de Óbito                        │
                    │  ○ Escritura Pública                        │
                    │  ○ Procuração                               │
                    │  ○ Testamento                               │
                    │  ◉ Outro (especificar)                      │
                    │                                             │
                    │  Especificar tipo:                          │
                    │  [_____________________________________]     │
                    │                                             │
                    │  Motivo da correção (opcional):             │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  0 / 200 caracteres                         │
                    │                                             │
                    │  ┌─────────────────────────────────────┐    │
                    │  │ ℹ️ Sua correção ajudará a IA a      │    │
                    │  │    melhorar futuras classificações  │    │
                    │  └─────────────────────────────────────┘    │
                    │                                             │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │        [Cancelar]      [Salvar Correção]    │
                    │                                             │
                    └─────────────────────────────────────────────┘
```

---

## Tela 03 - Formulário com Campos Auto-preenchidos

### UC Relacionado
- **UC02:** Completar Campos Automaticamente
- **Ator:** Usuário, Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Documentos > Indexar > Certidão de Nascimento              │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Indexar Documento - Certidão de Nascimento                    [× Fechar]│   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ 🤖 IA preencheu 8 campos automaticamente                        │   │   │
│  │  │    Revise os valores sugeridos antes de salvar                  │   │   │
│  │  │    [Limpar Todas Sugestões]  [Aceitar Todas]                   │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────────────┐   │   │
│  │  │ [● Dados Principais] [Partes] [Observações] [Anexos]            │   │   │
│  │  ├──────────────────────────────────────────────────────────────────┤   │   │
│  │  │                                                                  │   │   │
│  │  │  Dados do Registro                                              │   │   │
│  │  │  ───────────────                                                │   │   │
│  │  │                                                                  │   │   │
│  │  │  Livro *                                                         │   │   │
│  │  │  [Livro A - Nascimentos                               ▼]        │   │   │
│  │  │                                                                  │   │   │
│  │  │  Número do Registro *        🤖 98%  [Ver contexto] [✓]         │   │   │
│  │  │  [12345                           ]                             │   │   │
│  │  │  ℹ️ Extraído de: "...registro número 12345..."                  │   │   │
│  │  │                                                                  │   │   │
│  │  │  Folha                          🤖 95%  [Ver contexto] [✓]      │   │   │
│  │  │  [045                             ]                             │   │   │
│  │  │  ℹ️ Extraído de: "...folha quarenta e cinco..."                 │   │   │
│  │  │                                                                  │   │   │
│  │  │  Dados do Nascimento                                            │   │   │
│  │  │  ──────────────────                                             │   │   │
│  │  │                                                                  │   │   │
│  │  │  Nome do Registrado *          🤖 92%  [Ver contexto] [✓]       │   │   │
│  │  │  [Joao da Silva Santos                          ]               │   │   │
│  │  │  ℹ️ Extraído de: "...nasceu JOAO DA SILVA SANTOS..."            │   │   │
│  │  │                                                                  │   │   │
│  │  │  Data de Nascimento *          🤖 98%  [Ver contexto] [✓]       │   │   │
│  │  │  [15] / [01] / [2025]                                           │   │   │
│  │  │  ℹ️ Extraído de: "...quinze dias do mês de janeiro..."          │   │   │
│  │  │                                                                  │   │   │
│  │  │  Hora de Nascimento                                             │   │   │
│  │  │  [10] : [30]                                                    │   │   │
│  │  │                                                                  │   │   │
│  │  │  Sexo *                        🤖 99%  [Ver contexto] [✓]       │   │   │
│  │  │  ◉ Masculino    ○ Feminino                                      │   │   │
│  │  │  ℹ️ Extraído de: "...do sexo masculino..."                      │   │   │
│  │  │                                                                  │   │   │
│  │  │  Local de Nascimento *         🤖 88%  [Ver contexto] [✓]       │   │   │
│  │  │  [Sao Paulo                                       ]             │   │   │
│  │  │  ℹ️ Extraído de: "...nesta cidade de São Paulo..."              │   │   │
│  │  │                                                                  │   │   │
│  │  │  Dados da Filiação                                              │   │   │
│  │  │  ────────────────                                               │   │   │
│  │  │                                                                  │   │   │
│  │  │  Nome do Pai                   🤖 90%  [Ver contexto] [✓]       │   │   │
│  │  │  [Jose Santos                                     ]             │   │   │
│  │  │  ℹ️ Extraído de: "...filho de JOSE SANTOS e..."                 │   │   │
│  │  │                                                                  │   │   │
│  │  │  CPF do Pai                                                     │   │   │
│  │  │  [___.___.___-__]                                               │   │   │
│  │  │                                                                  │   │   │
│  │  │  Nome da Mãe *                 🤖 94%  [Ver contexto] [✓]       │   │   │
│  │  │  [Maria Oliveira                                  ]             │   │   │
│  │  │  ℹ️ Extraído de: "...e MARIA OLIVEIRA..."                       │   │   │
│  │  │                                                                  │   │   │
│  │  │  CPF da Mãe                                                     │   │   │
│  │  │  [___.___.___-__]                                               │   │   │
│  │  │                                                                  │   │   │
│  │  │  ┌────────────────────────────────────────────────────────┐     │   │   │
│  │  │  │ ℹ️ Campos não extraídos                                │     │   │   │
│  │  │  │                                                        │     │   │   │
│  │  │  │ Os seguintes campos não puderam ser preenchidos        │     │   │   │
│  │  │  │ automaticamente e requerem entrada manual:             │     │   │   │
│  │  │  │ • CPF do Pai                                           │     │   │   │
│  │  │  │ • CPF da Mãe                                           │     │   │   │
│  │  │  │ • Hora de Nascimento (opcional)                        │     │   │   │
│  │  │  └────────────────────────────────────────────────────────┘     │   │   │
│  │  │                                                                  │   │   │
│  │  └──────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  [← Cancelar]     [Salvar Rascunho]     [Revisar Anomalias →]         │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Modal: Ver Contexto do Campo

```
                    ┌─────────────────────────────────────────────┐
                    │ Contexto da Extração              [×]       │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │  Campo: Nome do Registrado                  │
                    │  Valor sugerido: Joao da Silva Santos       │
                    │  Confiança: 92%                             │
                    │                                             │
                    │  Texto original (OCR):                      │
                    │  ┌─────────────────────────────────────┐    │
                    │  │ "...Aos quinze dias do mês de       │    │
                    │  │ janeiro de dois mil e vinte e       │    │
                    │  │ cinco, nesta cidade de São Paulo,   │    │
                    │  │ nasceu JOAO DA SILVA SANTOS, do     │    │
                    │  │ sexo masculino, filho de JOSE       │    │
                    │  │ SANTOS e MARIA OLIVEIRA..."         │    │
                    │  │                                     │    │
                    │  │ [JOAO DA SILVA SANTOS] <- Detectado │    │
                    │  └─────────────────────────────────────┘    │
                    │                                             │
                    │  Entidade reconhecida: PESSOA               │
                    │  Posição no texto: caracteres 152-173       │
                    │                                             │
                    │  [Corrigir Valor]                [Fechar]   │
                    │                                             │
                    └─────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌─────────────────────────────────┐
│ ÁREA DE CONTEÚDO                │
├─────────────────────────────────┤
│                                 │
│ Indexar Documento               │
│ Certidão de Nascimento          │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🤖 IA preencheu 8 campos    │ │
│ │    Revise os valores        │ │
│ │    [Limpar] [Aceitar]       │ │
│ └─────────────────────────────┘ │
│                                 │
│ [● Principal] [Partes]          │
│ [Obs.] [Anexos]                 │
│                                 │
│ Livro *                         │
│ [Livro A - Nascimentos    ▼]    │
│                                 │
│ Nº Registro * 🤖 98% [i] [✓]    │
│ [12345                    ]     │
│                                 │
│ Folha 🤖 95% [i] [✓]            │
│ [045                      ]     │
│                                 │
│ Nome * 🤖 92% [i] [✓]           │
│ [Joao da Silva Santos     ]     │
│                                 │
│ Data Nasc. * 🤖 98% [i] [✓]     │
│ [15]/[01]/[2025]                │
│                                 │
│ Sexo * 🤖 99% [i] [✓]           │
│ ◉ M  ○ F                        │
│                                 │
│ Local * 🤖 88% [i] [✓]          │
│ [Sao Paulo                ]     │
│                                 │
│ Pai 🤖 90% [i] [✓]              │
│ [Jose Santos              ]     │
│                                 │
│ Mãe * 🤖 94% [i] [✓]            │
│ [Maria Oliveira           ]     │
│                                 │
│ [← Cancelar] [Salvar]           │
│          [Revisar Anomalias →]  │
│                                 │
└─────────────────────────────────┘
```

### Estados da Tela

#### Estado: Extração em Andamento
```
┌─────────────────────────────────────────────────┐
│                                                 │
│         🤖 Extraindo informações...             │
│                                                 │
│     [████████████████░░] 85%                    │
│                                                 │
│     Identificando entidades (NER)...            │
│     Campos preenchidos: 7 de 10                 │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Múltiplas Opções para Campo

```
┌───────────────────────────────────────────────────┐
│  Nome do Registrado * 🤖 [Ver opções ▼]          │
│                                                   │
│  Múltiplas opções encontradas:                   │
│                                                   │
│  ◉ Joao da Silva Santos        (92%)             │
│  ○ Joao Silva Santos           (68%)             │
│  ○ Joao da Silva               (45%)             │
│                                                   │
│  ○ Nenhuma das opções (digitar manualmente)      │
│                                                   │
│  [Confirmar Seleção]                             │
└───────────────────────────────────────────────────┘
```

---

## Tela 04 - Detecção de Anomalias

### UC Relacionado
- **UC03:** Detectar Anomalias
- **Ator:** Sistema, Usuário

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Documentos > Indexar > Revisão de Anomalias                │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Revisão de Anomalias - Documento #12345                                │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠️ 3 anomalias detectadas pela IA                               │   │   │
│  │  │    Revise e corrija antes de prosseguir                         │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  Filtros: [Todas ▼] [Severidade ▼] [Tipo ▼]     Resolvidas: 0/3       │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ 🔴 ALTA: Data de nascimento inválida                           │   │   │
│  │  ├─────────────────────────────────────────────────────────────────┤   │   │
│  │  │                                                                 │   │   │
│  │  │  Campo: data_nascimento                                         │   │   │
│  │  │  Valor atual: 15/01/2030                                        │   │   │
│  │  │                                                                 │   │   │
│  │  │  Problema: Data de nascimento é futura                          │   │   │
│  │  │  Detalhes: A data informada (15/01/2030) é posterior à         │   │   │
│  │  │  data atual (01/12/2025). Isso é impossível.                   │   │   │
│  │  │                                                                 │   │   │
│  │  │  Sugestão: Verifique se houve erro no ano. Possível valor:     │   │   │
│  │  │  15/01/2020 (baseado no contexto)                              │   │   │
│  │  │                                                                 │   │   │
│  │  │  Corrigir para:                                                │   │   │
│  │  │  [15] / [01] / [2020]         [Aplicar Sugestão]              │   │   │
│  │  │                                                                 │   │   │
│  │  │  [Corrigir Campo]  [Ignorar Anomalia]  [Ver Contexto OCR]     │   │   │
│  │  │                                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟡 MÉDIA: Possível documento duplicado                         │   │   │
│  │  ├─────────────────────────────────────────────────────────────────┤   │   │
│  │  │                                                                 │   │   │
│  │  │  Tipo: DUPLICATA                                                │   │   │
│  │  │  Similaridade: 95%                                              │   │   │
│  │  │                                                                 │   │   │
│  │  │  Problema: Documento similar encontrado no sistema             │   │   │
│  │  │  Detalhes: Existe um documento (#11890) com dados muito        │   │   │
│  │  │  similares aos deste registro.                                  │   │   │
│  │  │                                                                 │   │   │
│  │  │  Documento Similar: #11890                                      │   │   │
│  │  │  • Nome: Joao da Silva Santos                                   │   │   │
│  │  │  • Data: 15/01/2020                                             │   │   │
│  │  │  • Pai: Jose Santos                                             │   │   │
│  │  │  • Mãe: Maria Oliveira                                          │   │   │
│  │  │  • Cadastrado em: 15/11/2025 por João Silva                    │   │   │
│  │  │                                                                 │   │   │
│  │  │  [Ver Documento Similar]  [Não é Duplicata]  [Marcar como Dup]│   │   │
│  │  │                                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ 🟢 BAIXA: Formatação incomum no nome                           │   │   │
│  │  ├─────────────────────────────────────────────────────────────────┤   │   │
│  │  │                                                                 │   │   │
│  │  │  Campo: nome_registrado                                         │   │   │
│  │  │  Valor atual: "JOAO DA SILVA SANTOS"                            │   │   │
│  │  │                                                                 │   │   │
│  │  │  Problema: Nome está todo em maiúsculas                         │   │   │
│  │  │  Detalhes: O padrão do sistema é usar capitalização adequada   │   │   │
│  │  │  (primeira letra maiúscula).                                    │   │   │
│  │  │                                                                 │   │   │
│  │  │  Sugestão: Normalizar para "Joao da Silva Santos"              │   │   │
│  │  │                                                                 │   │   │
│  │  │  [Normalizar Automaticamente]  [Manter Original]               │   │   │
│  │  │                                                                 │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ⚠️ 1 anomalia ALTA pendente - Correção obrigatória                    │   │
│  │                                                                         │   │
│  │  [← Voltar para Edição]              [Salvar com Revisão ✓]            │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Modal: Ignorar Anomalia

```
                    ┌─────────────────────────────────────────────┐
                    │ Ignorar Anomalia                  [×]       │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │  ⚠️ Atenção!                                │
                    │                                             │
                    │  Você está prestes a ignorar uma anomalia   │
                    │  de severidade ALTA:                        │
                    │                                             │
                    │  • Campo: data_nascimento                   │
                    │  • Problema: Data futura                    │
                    │  • Valor: 15/01/2030                        │
                    │                                             │
                    │  Esta ação pode resultar em dados           │
                    │  inconsistentes no sistema.                 │
                    │                                             │
                    │  Justificativa (obrigatória): *             │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  0 / 200 caracteres                         │
                    │                                             │
                    │  ☑ Entendo os riscos desta ação             │
                    │                                             │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │        [Cancelar]      [Confirmar Ignorar]  │
                    │                                             │
                    └─────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌─────────────────────────────────┐
│ ÁREA DE CONTEÚDO                │
├─────────────────────────────────┤
│                                 │
│ Revisão de Anomalias            │
│ Documento #12345                │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ⚠️ 3 anomalias detectadas   │ │
│ │    Revise antes de salvar   │ │
│ └─────────────────────────────┘ │
│                                 │
│ Filtros: [Todas ▼] [Tipo ▼]    │
│ Resolvidas: 0/3                 │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🔴 ALTA                     │ │
│ │ Data inválida               │ │
│ ├─────────────────────────────┤ │
│ │ Campo: data_nascimento      │ │
│ │ Valor: 15/01/2030           │ │
│ │                             │ │
│ │ Problema: Data futura       │ │
│ │                             │ │
│ │ Sugestão: 15/01/2020        │ │
│ │                             │ │
│ │ Corrigir:                   │ │
│ │ [15]/[01]/[2020]            │ │
│ │                             │ │
│ │ [Aplicar] [Ignorar]         │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🟡 MÉDIA                    │ │
│ │ Possível duplicata          │ │
│ ├─────────────────────────────┤ │
│ │ Similaridade: 95%           │ │
│ │ Doc Similar: #11890         │ │
│ │                             │ │
│ │ [Ver] [Não é Dup]           │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🟢 BAIXA                    │ │
│ │ Formatação incomum          │ │
│ ├─────────────────────────────┤ │
│ │ Nome em maiúsculas          │ │
│ │                             │ │
│ │ [Normalizar] [Manter]       │ │
│ └─────────────────────────────┘ │
│                                 │
│ ⚠️ 1 ALTA pendente             │
│                                 │
│ [← Voltar] [Salvar ✓]          │
│                                 │
└─────────────────────────────────┘
```

### Estados da Tela

#### Estado: Detectando Anomalias
```
┌─────────────────────────────────────────────────┐
│                                                 │
│         🤖 Detectando anomalias...              │
│                                                 │
│     [████████████████████] 100%                 │
│                                                 │
│     Analisando consistência dos dados...        │
│     Verificando duplicatas...                   │
│     Validando regras de negócio...              │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Nenhuma Anomalia
```
┌─────────────────────────────────────────────────┐
│                                                 │
│      ✓ Nenhuma anomalia detectada               │
│                                                 │
│      Todos os dados estão consistentes!         │
│                                                 │
│      Você pode prosseguir com segurança.        │
│                                                 │
│      [Salvar Documento]                         │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Tela 05 - Dashboard de Aprendizado da IA

### UC Relacionado
- **UC04:** Aprender com Correções
- **Ator:** Administrador, Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Configurações > IA > Dashboard de Aprendizado              │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Dashboard de Aprendizado - Modelos de IA                                │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌──────────────────────────┬──────────────────────────┬────────────────────┐  │
│  │ 📊 Feedbacks Coletados   │ ✓ Taxa de Aceitação      │ 🎯 Accuracy Atual  │  │
│  ├──────────────────────────┼──────────────────────────┼────────────────────┤  │
│  │                          │                          │                    │  │
│  │       15.234             │         87%              │        89%         │  │
│  │   [+523 esta semana]     │    [████████░░] 87%      │   [████████░░] 89% │  │
│  │                          │                          │                    │  │
│  └──────────────────────────┴──────────────────────────┴────────────────────┘  │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Modelo Atual                                                            │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  Versão: v2.3                                                           │   │
│  │  Data de Deploy: 01/11/2025 14:30                                       │   │
│  │  Tipo: BERT Fine-tuned + NER (spaCy)                                    │   │
│  │  Status: ● Em Produção                                                  │   │
│  │                                                                         │   │
│  │  Métricas de Performance:                                               │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │  Accuracy:     89%  [████████░░] Meta: 90%  (↑ 2% vs v2.2)     │     │   │
│  │  │  Precision:    86%  [████████░░] Meta: 85%  (↑ 3% vs v2.2)     │     │   │
│  │  │  Recall:       82%  [████████░░] Meta: 80%  (↑ 1% vs v2.2)     │     │   │
│  │  │  F1-Score:     84%  [████████░░] Meta: 82%  (↑ 2% vs v2.2)     │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                         │   │
│  │  Documentos Processados: 8.542                                          │   │
│  │  Tempo Médio de Inferência: 245ms                                       │   │
│  │                                                                         │   │
│  │  [Ver Detalhes do Modelo]  [Download Modelo]  [Histórico de Versões]   │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Modelo em Treinamento                                                   │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  Versão: v2.4 (Candidato)                                               │   │
│  │  Início do Treino: 25/11/2025 08:00                                     │   │
│  │  Status: ⏳ Treinando (Epoch 8/10)                                       │   │
│  │  Progresso: [████████████████░░░░] 80%                                  │   │
│  │  Tempo Restante: ~2 horas                                               │   │
│  │                                                                         │   │
│  │  Dataset de Treino:                                                     │   │
│  │  • Total de amostras: 15.234                                            │   │
│  │  • Treino: 12.187 (80%)                                                 │   │
│  │  • Validação: 1.523 (10%)                                               │   │
│  │  • Teste: 1.524 (10%)                                                   │   │
│  │                                                                         │   │
│  │  Métricas Preliminares (Validação):                                     │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │  Accuracy:     91%  [█████████░] (+2% vs v2.3) ✓ Melhorou     │     │   │
│  │  │  Precision:    88%  [████████░░] (+2% vs v2.3) ✓ Melhorou     │     │   │
│  │  │  Recall:       84%  [████████░░] (+2% vs v2.3) ✓ Melhorou     │     │   │
│  │  │  F1-Score:     86%  [████████░░] (+2% vs v2.3) ✓ Melhorou     │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Novo modelo supera o atual em todas as métricas!             │   │   │
│  │  │   Recomendação: Promover para produção após conclusão           │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  [Cancelar Treino]  [Ver Log de Treino]  [Configurar Auto-Deploy]     │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Distribuição de Feedbacks (Últimos 30 dias)                            │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │  CONFIRMAÇÃO (IA acertou)        4.521  (87%) [█████████░]     │     │   │
│  │  │  CORREÇÃO (IA errou)               572  (11%) [█░░░░░░░░░]     │     │   │
│  │  │  REJEIÇÃO (IA rejeitada)           104   (2%) [░░░░░░░░░░]     │     │   │
│  │  │                                                                │     │   │
│  │  │  Total: 5.197 feedbacks                                        │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Top Campos com Mais Correções (Últimos 30 dias)                        │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ Campo                │ Correções │ Taxa Erro │ Ação Sugerida     │   │   │
│  │  ├──────────────────────┼───────────┼───────────┼───────────────────┤   │   │
│  │  │ data_nascimento      │    142    │   18%     │ [Retreinar]       │   │   │
│  │  │ local_nascimento     │     98    │   15%     │ [Retreinar]       │   │   │
│  │  │ nome_mae             │     87    │   12%     │ [Monitorar]       │   │   │
│  │  │ numero_registro      │     45    │    8%     │ [OK]              │   │   │
│  │  │ nome_pai             │     38    │    7%     │ [OK]              │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  [Exportar Relatório]  [Ver Detalhes]  [Configurar Alertas]            │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │ Histórico de Modelos                                                    │   │
│  ├─────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │ Versão │ Deploy     │ Accuracy │ Status        │ Ações          │   │   │
│  │  ├────────┼────────────┼──────────┼───────────────┼────────────────┤   │   │
│  │  │ v2.4   │ -          │   91%    │ ⏳ Treinando   │ [Cancelar]     │   │   │
│  │  │ v2.3   │ 01/11/2025 │   89%    │ ● Produção    │ [Detalhes]     │   │   │
│  │  │ v2.2   │ 15/10/2025 │   87%    │ ○ Arquivado   │ [Restaurar]    │   │   │
│  │  │ v2.1   │ 01/10/2025 │   84%    │ ○ Arquivado   │ [Restaurar]    │   │   │
│  │  │ v2.0   │ 15/09/2025 │   81%    │ ○ Arquivado   │ [Restaurar]    │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  [Ver Todos] [Comparar Versões]                                        │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Modal: Promover Novo Modelo

```
                    ┌─────────────────────────────────────────────────────┐
                    │ Promover Modelo para Produção          [×]          │
                    ├─────────────────────────────────────────────────────┤
                    │                                                     │
                    │  ⚠️ Atenção: Operação Crítica                       │
                    │                                                     │
                    │  Você está prestes a promover o modelo v2.4         │
                    │  para produção, substituindo o modelo atual (v2.3)  │
                    │                                                     │
                    │  Comparação de Métricas:                            │
                    │  ┌───────────────────────────────────────────────┐  │
                    │  │           │  v2.3 (Atual) │  v2.4 (Novo)     │  │
                    │  ├───────────┼───────────────┼──────────────────┤  │
                    │  │ Accuracy  │     89%       │    91% (+2%)     │  │
                    │  │ Precision │     86%       │    88% (+2%)     │  │
                    │  │ Recall    │     82%       │    84% (+2%)     │  │
                    │  │ F1-Score  │     84%       │    86% (+2%)     │  │
                    │  └───────────────────────────────────────────────┘  │
                    │                                                     │
                    │  Estratégia de Deploy:                              │
                    │  ◉ Imediato (substitui v2.3 agora)                  │
                    │  ○ Gradual (Canary: 10% -> 50% -> 100%)             │
                    │  ○ Agendado (definir data/hora)                     │
                    │                                                     │
                    │  ☑ Manter v2.3 como backup (rollback automático)    │
                    │  ☑ Notificar equipe após deploy                     │
                    │  ☐ Executar testes A/B por 7 dias                   │
                    │                                                     │
                    │  Observações (opcional):                            │
                    │  [___________________________________________]       │
                    │  [___________________________________________]       │
                    │                                                     │
                    ├─────────────────────────────────────────────────────┤
                    │                                                     │
                    │     [Cancelar]         [Promover para Produção]     │
                    │                                                     │
                    └─────────────────────────────────────────────────────┘
```

### Modal: Rollback de Modelo

```
                    ┌─────────────────────────────────────────────┐
                    │ Reverter para Modelo Anterior     [×]       │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │  ⚠️ Rollback de Modelo                      │
                    │                                             │
                    │  Modelo Atual: v2.4 (Produção)              │
                    │  Reverter para: v2.3                        │
                    │                                             │
                    │  Motivo do Rollback: *                      │
                    │  ◉ Performance inferior ao esperado         │
                    │  ○ Erros em produção                        │
                    │  ○ Problemas de latência                    │
                    │  ○ Outro                                    │
                    │                                             │
                    │  Detalhes (obrigatório):                    │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  [_____________________________________]     │
                    │  0 / 500 caracteres                         │
                    │                                             │
                    │  ☑ Notificar equipe técnica                 │
                    │  ☑ Criar incident report                    │
                    │                                             │
                    ├─────────────────────────────────────────────┤
                    │                                             │
                    │        [Cancelar]      [Executar Rollback]  │
                    │                                             │
                    └─────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌─────────────────────────────────┐
│ ÁREA DE CONTEÚDO                │
├─────────────────────────────────┤
│                                 │
│ Dashboard de Aprendizado        │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 📊 Feedbacks: 15.234        │ │
│ │    [+523 esta semana]       │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ ✓ Taxa Aceitação: 87%       │ │
│ │    [████████░░] 87%         │ │
│ └─────────────────────────────┘ │
│                                 │
│ ┌─────────────────────────────┐ │
│ │ 🎯 Accuracy: 89%            │ │
│ │    [████████░░] 89%         │ │
│ └─────────────────────────────┘ │
│                                 │
│ Modelo Atual                    │
│ ┌─────────────────────────────┐ │
│ │ Versão: v2.3                │ │
│ │ Status: ● Produção          │ │
│ │ Deploy: 01/11/2025          │ │
│ │                             │ │
│ │ Métricas:                   │ │
│ │ • Accuracy:   89%           │ │
│ │ • Precision:  86%           │ │
│ │ • Recall:     82%           │ │
│ │ • F1-Score:   84%           │ │
│ │                             │ │
│ │ Docs: 8.542                 │ │
│ │ Tempo: 245ms                │ │
│ │                             │ │
│ │ [Detalhes] [Histórico]      │ │
│ └─────────────────────────────┘ │
│                                 │
│ Modelo em Treino                │
│ ┌─────────────────────────────┐ │
│ │ Versão: v2.4                │ │
│ │ Status: ⏳ Treinando         │ │
│ │                             │ │
│ │ [████████████████░░] 80%    │ │
│ │ Epoch 8/10                  │ │
│ │ Tempo: ~2h                  │ │
│ │                             │ │
│ │ Métricas (Validação):       │ │
│ │ • Accuracy:  91% (+2%) ✓    │ │
│ │ • Precision: 88% (+2%) ✓    │ │
│ │ • Recall:    84% (+2%) ✓    │ │
│ │ • F1-Score:  86% (+2%) ✓    │ │
│ │                             │ │
│ │ ✓ Melhor que atual!         │ │
│ │                             │ │
│ │ [Cancelar] [Ver Log]        │ │
│ └─────────────────────────────┘ │
│                                 │
│ [Ver Feedbacks] [Configurar]    │
│                                 │
└─────────────────────────────────┘
```

### Estados da Tela

#### Estado: Modelo Treinando
```
┌─────────────────────────────────────────────────┐
│                                                 │
│         🤖 Treinando novo modelo...             │
│                                                 │
│     [████████████████░░░░] 70%                  │
│                                                 │
│     Epoch 7/10                                  │
│     Loss: 0.234 (decrescendo)                   │
│     Val Accuracy: 90.5%                         │
│     Tempo restante: ~3 horas                    │
│                                                 │
│     [Pausar Treino] [Cancelar Treino]           │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Dados Insuficientes
```
┌─────────────────────────────────────────────────┐
│                                                 │
│      ⚠️ Dados insuficientes para treino         │
│                                                 │
│      Feedbacks coletados: 245                   │
│      Mínimo necessário: 1.000                   │
│                                                 │
│      Aguardando mais correções de usuários      │
│      para iniciar próximo ciclo de treino.      │
│                                                 │
│      Faltam: 755 feedbacks (75.5%)              │
│      [████░░░░░░░░░░░░] 24.5%                   │
│                                                 │
└─────────────────────────────────────────────────┘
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
│ │  ✓ Item salvo!    │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast - Específicos para IA

```
Sucesso - Classificação:
┌──────────────────────────────────┐
│ ✓ IA classificou com sucesso     │
│   92% de confiança               │
│ [×]                              │
└──────────────────────────────────┘

Sucesso - Campos Preenchidos:
┌──────────────────────────────────┐
│ ✓ 8 campos preenchidos pela IA   │
│   Revise antes de salvar         │
│ [×]                              │
└──────────────────────────────────┘

Aviso - Confiança Baixa:
┌──────────────────────────────────┐
│ ⚠ Confiança baixa (45%)          │
│   Revise a classificação         │
│ [×]                              │
└──────────────────────────────────┘

Erro - IA Indisponível:
┌──────────────────────────────────┐
│ ✗ Serviço de IA offline          │
│   Classificação manual necessária│
│ [×]                              │
└──────────────────────────────────┘

Info - Modelo Atualizado:
┌──────────────────────────────────┐
│ ℹ️ Novo modelo v2.4 em produção   │
│   +2% de accuracy                │
│ [×]                              │
└──────────────────────────────────┘

Info - Feedback Registrado:
┌──────────────────────────────────┐
│ ℹ️ Obrigado pelo feedback!        │
│   Isso ajuda a melhorar a IA     │
│ [×]                              │
└──────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Badge de Confiança da IA

```
🤖 98%  [Ver contexto] [✓]
🤖 85%  [Ver contexto] [✓]
🤖 62%  [Ver contexto] [⚠]
```

### Barra de Confiança

```
Alta (> 90%):    [████████░░] 92%
Média (70-90%):  [██████░░░░] 75%
Baixa (< 70%):   [████░░░░░░] 45%
```

### Card de Anomalia

```
┌─────────────────────────────────────┐
│ 🔴 ALTA: [Descrição]                │
├─────────────────────────────────────┤
│ Campo: [nome_campo]                 │
│ Problema: [descrição]               │
│ Sugestão: [correção]                │
│                                     │
│ [Corrigir] [Ignorar] [Ver Contexto] │
└─────────────────────────────────────┘
```

### Progresso de Treinamento

```
┌─────────────────────────────────────┐
│ 🤖 Treinando v2.4                   │
│                                     │
│ [████████████████░░░░] 80%          │
│ Epoch 8/10                          │
│                                     │
│ Loss: 0.234 ↓                       │
│ Accuracy: 90.5% ↑                   │
│ Tempo: ~2h                          │
└─────────────────────────────────────┘
```

### Comparação de Modelos

```
┌───────────────────────────────────────┐
│         │  v2.3 (Atual) │  v2.4 (Novo)│
├─────────┼───────────────┼─────────────┤
│ Accuracy│     89%       │   91% (+2%) │
│ Precision│    86%       │   88% (+2%) │
│ Recall  │     82%       │   84% (+2%) │
│ F1-Score│     84%       │   86% (+2%) │
└───────────────────────────────────────┘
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

#### Desktop (2 colunas - Visualizador + Metadados)
```
┌──────────────────┬──────────────────┐
│  Visualizador    │  Metadados       │
│  PDF             │  + Classificação │
│                  │  + Info IA       │
└──────────────────┴──────────────────┘
```

#### Mobile (1 coluna - Stacked)
```
┌──────────────────┐
│  Visualizador    │
│  PDF             │
├──────────────────┤
│  Metadados       │
│  + Classificação │
│  + Info IA       │
└──────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões de confirmação IA
Shift+Tab : Volta campo anterior
Enter     : Confirma sugestão da IA/envia formulário
Esc       : Fecha modal/cancela ação
Setas     : Navega em lista de sugestões
Space     : Marca checkbox de aceitar sugestão
```

### Indicadores de Foco

```
Campo sem foco:           [_____________]
Campo com foco:           [█████████████]
Sugestão IA com foco:     🤖 98% [█████]
```

### Labels Descritivos para Screen Readers

```
aria-label="Campo preenchido pela IA com 92% de confiança"
aria-label="Ver contexto da extração no texto original"
aria-label="Confirmar sugestão da IA"
aria-label="Anomalia de alta severidade: Data inválida"
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Backend ML:** Python (FastAPI), TensorFlow/PyTorch, spaCy, Transformers (Hugging Face)
- **Frontend:** Angular, RxJS para real-time updates
- **IA/ML:** BERT fine-tuned, NER models, Anomaly detection models
- **Armazenamento:** PostgreSQL (dados), MinIO/S3 (modelos), Redis (cache de inferência)
- **Monitoramento:** MLflow, Weights & Biases, Prometheus

### Padrões de Design - Específicos para IA
- **Feedback Visual:** Sempre mostrar nível de confiança da IA
- **Transparência:** Permitir visualizar contexto de extração
- **Controle do Usuário:** Sempre permitir correção/rejeição
- **Progressive Disclosure:** Mostrar detalhes técnicos sob demanda
- **Indicadores de Estado:** Loading, processando, treinando, etc.

### Boas Práticas - IA/UX
- [ ] Mostrar confiança da IA em todas as sugestões
- [ ] Permitir visualizar contexto OCR de onde dado foi extraído
- [ ] Feedback loop: registrar todas correções de usuário
- [ ] Degradação graceful: funcionar sem IA se serviço offline
- [ ] Explicabilidade: mostrar por que IA fez determinada classificação
- [ ] Controle de qualidade: bloquear salvamento se anomalia ALTA não resolvida
- [ ] Monitoramento: dashboard de performance dos modelos
- [ ] Versionamento: manter histórico de modelos e permitir rollback
- [ ] A/B Testing: comparar versões de modelos em produção

---

## Fluxos de Erro - Específicos para IA

### Erro: Serviço de IA Indisponível

```
┌─────────────────────────────────────────────────┐
│                                                 │
│   ⚠️ Serviço de IA Temporariamente              │
│      Indisponível                               │
│                                                 │
│   O sistema de classificação inteligente está   │
│   temporariamente offline.                      │
│                                                 │
│   Você pode:                                    │
│   • Prosseguir com classificação manual         │
│   • Aguardar restauração do serviço (ETA: 5min) │
│                                                 │
│   [Classificar Manualmente] [Aguardar]          │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Erro: Modelo Corrompido

```
┌─────────────────────────────────────────────────┐
│                                                 │
│   ✗ Erro Crítico no Modelo de IA                │
│                                                 │
│   Modelo v2.4 apresentou erro durante           │
│   inferência. Executando rollback automático    │
│   para v2.3...                                  │
│                                                 │
│   [████████████░░░░] Revertendo... 70%          │
│                                                 │
│   Equipe técnica foi notificada.                │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial - Wireframes completos para RF023 |
