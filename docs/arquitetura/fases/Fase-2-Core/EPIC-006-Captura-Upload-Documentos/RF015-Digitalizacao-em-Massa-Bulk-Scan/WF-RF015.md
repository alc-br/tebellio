# Wireframes - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF015 - Digitalizacao em Massa (Bulk Scan)]
**UC Relacionado:** [UC-RF015]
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
[Tela 01 - Configurar Upload em Massa]
         │
         ├─→ [Selecionar Arquivo] ──→ [Tela 02 - Preview e Validação]
         │                                        │
         │                                        └─→ [Processar] ──→ [Tela 03 - Processamento]
         │                                                                      │
         │                                                                      └─→ [Tela 04 - Revisão de Páginas]
         │                                                                                  │
         │                                                                                  └─→ [Confirmar] ──→ [Tela 05 - Resultado]
         │
         └─→ [Acompanhar Jobs] ──→ [Tela 06 - Monitoramento de Jobs]
```

---

## Tela 01 - Configurar Upload em Massa

### UC Relacionado
- **UC01:** Enviar PDF de Livro Completo
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Upload em Massa                       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload em Massa de Páginas                                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ℹ️ Envie PDF único contendo livro completo. Sistema dividirá  │   │
│  │     automaticamente em páginas individuais.                    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Passo 1: Selecione o Livro Destino                      │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Livro Destino *                                       │   │   │
│  │  │  [Selecione o livro                                 ▼] │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────────────────────────────────────────┐     │   │   │
│  │  │  │ Livro Selecionado: A-001                      │     │   │   │
│  │  │  │ Tipo: Livro A - Nascimentos                   │     │   │   │
│  │  │  │ Competência: CIVIL                            │     │   │   │
│  │  │  │ Última Página: 50                             │     │   │   │
│  │  │  │ Status: ● Aberto                              │     │   │   │
│  │  │  └───────────────────────────────────────────────┘     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Passo 2: Configure as Opções de Upload                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Página Inicial *                                      │   │   │
│  │  │  [51________]  (Próxima página disponível)             │   │   │
│  │  │  ℹ️ Numeração começará desta página                    │   │   │
│  │  │                                                         │   │   │
│  │  │  Modo de Paginação *                                   │   │   │
│  │  │  ◉ Simplex (uma face)   ○ Duplex (frente/verso)       │   │   │
│  │  │                                                         │   │   │
│  │  │  ☑ Auto-rotacionar páginas                             │   │   │
│  │  │     Corrige automaticamente orientação                 │   │   │
│  │  │                                                         │   │   │
│  │  │  ☑ Remover páginas em branco                           │   │   │
│  │  │     Detecta e remove páginas brancas                   │   │   │
│  │  │                                                         │   │   │
│  │  │  Qualidade OCR                                         │   │   │
│  │  │  [Normal                                            ▼] │   │   │
│  │  │  (Normal / Alta / Ultra)                               │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Passo 3: Selecione o Arquivo                           │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐   │   │   │
│  │  │  │                                                 │   │   │   │
│  │  │  │            📄                                   │   │   │   │
│  │  │  │                                                 │   │   │   │
│  │  │  │     Arraste o arquivo PDF aqui                 │   │   │   │
│  │  │  │            ou                                   │   │   │   │
│  │  │  │     [Selecionar Arquivo]                       │   │   │   │
│  │  │  │                                                 │   │   │   │
│  │  │  │  Formatos aceitos: PDF                         │   │   │   │
│  │  │  │  Tamanho máximo: 500 MB                        │   │   │   │
│  │  │  │  Páginas máximas: 2000                         │   │   │   │
│  │  │  │                                                 │   │   │   │
│  │  │  └─────────────────────────────────────────────────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ☐ Permitir múltiplos arquivos (serão concatenados)    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Informações Importantes                              │   │   │
│  │  │                                                         │   │   │
│  │  │ • Arquivos grandes (>50MB) serão processados em         │   │   │
│  │  │   background - você será notificado quando concluir     │   │   │
│  │  │ • Você poderá revisar as páginas antes de confirmar    │   │   │
│  │  │ • Correções de orientação e qualidade são aplicadas    │   │   │
│  │  │   automaticamente                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Iniciar Upload]             │   │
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
│ Upload em Massa           │
│                           │
│ Livro Destino *           │
│ [Selecione          ▼]    │
│                           │
│ ┌───────────────────────┐ │
│ │ A-001                │ │
│ │ Livro A - Nascimentos│ │
│ │ Última: 50           │ │
│ └───────────────────────┘ │
│                           │
│ Página Inicial *          │
│ [51___]                   │
│                           │
│ Modo de Paginação         │
│ ◉ Simplex                 │
│ ○ Duplex                  │
│                           │
│ ☑ Auto-rotacionar         │
│ ☑ Remover brancas         │
│                           │
│ Qualidade OCR             │
│ [Normal             ▼]    │
│                           │
│ ┌───────────────────────┐ │
│ │       📄             │ │
│ │  Arraste PDF aqui    │ │
│ │        ou            │ │
│ │ [Selecionar Arquivo] │ │
│ │                      │ │
│ │  Max: 500 MB         │ │
│ └───────────────────────┘ │
│                           │
│    [Iniciar Upload]       │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading (Validando Livro)
```
┌─────────────────────────────────┐
│                                 │
│   ⏳ Carregando livro...        │
│                                 │
│   [████████░░░░] 60%            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Arquivo Selecionado
```
┌─────────────────────────────────────────────────┐
│ Arquivo Selecionado                             │
├─────────────────────────────────────────────────┤
│                                                 │
│  📄 livro-completo.pdf                          │
│                                                 │
│  Tamanho: 125 MB                                │
│  Páginas detectadas: 150                        │
│  Status: ✓ Válido                               │
│                                                 │
│  [× Remover]                                    │
│                                                 │
└─────────────────────────────────────────────────┘
```

#### Estado: Erro (Arquivo Muito Grande)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Arquivo muito grande        │
│                                 │
│   Tamanho: 650 MB               │
│   Máximo: 500 MB                │
│                                 │
│   ⚠️ Sugestão: Divida o arquivo │
│      em partes menores          │
│                                 │
│   [Selecionar Outro]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Preview e Validação do Upload

### UC Relacionado
- **UC01:** Enviar PDF de Livro Completo
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Upload em Massa > Preview             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Preview do Upload - Livro A-001                          [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Resumo do Upload                                     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Livro Destino:     A-001 - Livro A (Nascimentos)      │   │   │
│  │  │  Arquivo:           livro-completo.pdf                 │   │   │
│  │  │  Tamanho:           125 MB                             │   │   │
│  │  │  Páginas Detectadas: 150 páginas                       │   │   │
│  │  │  Numeração:         51 a 200                           │   │   │
│  │  │  Modo:              Simplex                            │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚙️ Validações Automáticas                               │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Arquivo PDF válido                                  │   │   │
│  │  │  ✓ Tamanho dentro do limite (500 MB)                   │   │   │
│  │  │  ✓ Número de páginas OK (máx 2000)                     │   │   │
│  │  │  ✓ Livro destino está aberto                           │   │   │
│  │  │  ✓ Numeração não conflita com existente                │   │   │
│  │  │  ⚠️  3 páginas podem estar em branco                    │   │   │
│  │  │  ⚠️  5 páginas com orientação incorreta                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📊 Estatísticas                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Tempo Estimado:      ~5 minutos                       │   │   │
│  │  │  Espaço Necessário:   380 MB (imagens + metadados)     │   │   │
│  │  │  Processamento:       Background (arquivo > 50MB)      │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠️ Avisos e Recomendações                               │   │   │
│  │  │                                                         │   │   │
│  │  │ • Você será notificado quando o processamento concluir │   │   │
│  │  │ • Páginas com orientação incorreta serão corrigidas    │   │   │
│  │  │ • Páginas em branco serão removidas automaticamente    │   │   │
│  │  │ • Você poderá revisar antes de confirmar vinculação    │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │     [← Voltar]         [Editar Config]      [Processar →]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

#### Validação: Arquivo Válido
```
┌─────────────────────────────────────────┐
│  ⚙️ Validando Arquivo...                 │
│                                         │
│  ✓ Formato PDF válido                   │
│  ✓ 150 páginas detectadas               │
│  ✓ Todas as páginas podem ser extraídas │
│                                         │
│  Status: Pronto para processar          │
└─────────────────────────────────────────┘
```

#### Validação: PDF Protegido
```
┌─────────────────────────────────────────┐
│  ⚠️ PDF Protegido                        │
│                                         │
│  Este PDF está protegido por senha.    │
│                                         │
│  Digite a senha para continuar:        │
│  [_____________________]                │
│                                         │
│  [Validar]                              │
└─────────────────────────────────────────┘
```

#### Validação: Páginas Corrompidas
```
┌─────────────────────────────────────────┐
│  ✗ Erro na Validação                    │
│                                         │
│  Algumas páginas não podem ser lidas:   │
│                                         │
│  • Página 23: Corrompida                │
│  • Página 45: Corrompida                │
│  • Página 78: Corrompida                │
│                                         │
│  Deseja continuar sem essas páginas?    │
│                                         │
│  [Cancelar]  [Continuar Mesmo Assim]    │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Processamento em Background

### UC Relacionado
- **UC02:** Dividir PDF em Páginas
- **UC05:** Processar Lote em Background
- **Ator:** Sistema (automático)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Upload em Massa > Processando         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Processamento em Andamento                                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                        ⏳                                │   │   │
│  │  │                                                         │   │   │
│  │  │         Processando livro-completo.pdf                 │   │   │
│  │  │                                                         │   │   │
│  │  │  [█████████████████████████░░░░░░░░░░] 65%             │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📊 Status Atual                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Job ID:             bulk-upload-12345                 │   │   │
│  │  │  Status:             SPLITTING                         │   │   │
│  │  │  Progresso:          65% (98 de 150 páginas)           │   │   │
│  │  │  Tempo Decorrido:    2 minutos 15 segundos             │   │   │
│  │  │  Tempo Estimado:     3 minutos (restam 1m 45s)         │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚙️ Etapas do Processamento                              │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Upload completo                                     │   │   │
│  │  │  ✓ Validação inicial                                   │   │   │
│  │  │  ⏳ Dividindo em páginas (65%)                          │   │   │
│  │  │     • Extração de imagens                              │   │   │
│  │  │     • Geração de thumbnails                            │   │   │
│  │  │     • Aplicação de correções                           │   │   │
│  │  │  ○ Aguardando revisão                                  │   │   │
│  │  │  ○ Numeração final                                     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📝 Detalhes do Processamento                            │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Páginas Processadas:       98                         │   │   │
│  │  │  Páginas com Correção:      12 (rotação aplicada)      │   │   │
│  │  │  Páginas em Branco:         3 (removidas)              │   │   │
│  │  │  Thumbnails Gerados:        98                         │   │   │
│  │  │  Tamanho Atual:             298 MB                     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Informações                                          │   │   │
│  │  │                                                         │   │   │
│  │  │ • Você pode fechar esta janela. Notificaremos quando   │   │   │
│  │  │   o processamento for concluído.                       │   │   │
│  │  │ • O progresso pode ser acompanhado em "Meus Jobs"      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │               [Cancelar Job]            [Fechar e Acompanhar]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados do Processamento

#### Estado: QUEUED (Na Fila)
```
┌─────────────────────────────────────────┐
│         ⏳ Aguardando na Fila            │
│                                         │
│  Status: QUEUED                         │
│  Posição: 3 de 5                        │
│                                         │
│  Tempo estimado de início: 2 minutos    │
└─────────────────────────────────────────┘
```

#### Estado: PROCESSING (Processando)
```
┌─────────────────────────────────────────┐
│         ⏳ Processando                   │
│                                         │
│  [██████████░░░░░░░░░░] 50%             │
│                                         │
│  75 de 150 páginas                      │
│  Tempo restante: ~2 minutos             │
└─────────────────────────────────────────┘
```

#### Estado: COMPLETED (Concluído)
```
┌─────────────────────────────────────────┐
│         ✓ Processamento Concluído       │
│                                         │
│  147 páginas prontas para revisão       │
│  (3 páginas em branco removidas)        │
│                                         │
│  Tempo total: 4 minutos 32 segundos     │
│                                         │
│  [Ir para Revisão]                      │
└─────────────────────────────────────────┘
```

#### Estado: FAILED (Falhou)
```
┌─────────────────────────────────────────┐
│         ✗ Erro no Processamento         │
│                                         │
│  Erro: Memória insuficiente             │
│                                         │
│  Páginas processadas: 45 de 150         │
│  Progresso salvo: Sim                   │
│                                         │
│  [Ver Detalhes]  [Retomar de onde parou]│
└─────────────────────────────────────────┘
```

---

## Tela 04 - Revisão de Páginas

### UC Relacionado
- **UC03:** Revisar Divisão de Páginas
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Upload em Massa > Revisão             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Revisão de Páginas - Livro A-001                         [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Resumo                                               │   │   │
│  │  │                                                         │   │   │
│  │  │  Total: 147 páginas | Numeração: 51 a 197             │   │   │
│  │  │  Livro: A-001 - Livro A (Nascimentos)                 │   │   │
│  │  │  Modo: Simplex                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Ferramentas                                            │   │   │
│  │  │                                                         │   │   │
│  │  │ [☐ Selecionar Todas]  [Rotacionar 90°]  [Excluir]     │   │   │
│  │  │ [Reordenar]  [Inserir Página]  [Dividir]  [Mesclar]   │   │   │
│  │  │                                                         │   │   │
│  │  │ Visualização: [Grid ▼]  Zoom: [100% ▼]                │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Grid de Thumbnails                                     │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐   │   │   │
│  │  │  │ ☐     │ │ ☐     │ │ ☐     │ │ ☐     │ │ ☐     │   │   │   │
│  │  │  │┌─────┐│ │┌─────┐│ │┌─────┐│ │┌─────┐│ │┌─────┐│   │   │   │
│  │  │  ││     ││ ││     ││ ││     ││ ││     ││ ││     ││   │   │   │
│  │  │  ││Img 1││ ││Img 2││ ││Img 3││ ││Img 4││ ││Img 5││   │   │   │
│  │  │  ││     ││ ││     ││ ││     ││ ││     ││ ││     ││   │   │   │
│  │  │  │└─────┘│ │└─────┘│ │└─────┘│ │└─────┘│ │└─────┘│   │   │   │
│  │  │  │ P. 51 │ │ P. 52 │ │ P. 53 │ │ P. 54 │ │ P. 55 │   │   │   │
│  │  │  │ [🔍]  │ │ [🔍]  │ │ [🔍]  │ │ [🔍]  │ │ [🔍]  │   │   │   │
│  │  │  └───────┘ └───────┘ └───────┘ └───────┘ └───────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐ ┌───────┐   │   │   │
│  │  │  │ ☐     │ │ ☐     │ │ ☐ ⚠️  │ │ ☐     │ │ ☐     │   │   │   │
│  │  │  │┌─────┐│ │┌─────┐│ │┌─────┐│ │┌─────┐│ │┌─────┐│   │   │   │
│  │  │  ││     ││ ││     ││ ││     ││ ││     ││ ││     ││   │   │   │
│  │  │  ││Img 6││ ││Img 7││ ││Img 8││ ││Img 9││ ││Img10││   │   │   │
│  │  │  ││     ││ ││     ││ ││ 🔄  ││ ││     ││ ││     ││   │   │   │
│  │  │  │└─────┘│ │└─────┘│ │└─────┘│ │└─────┘│ │└─────┘│   │   │   │
│  │  │  │ P. 56 │ │ P. 57 │ │ P. 58 │ │ P. 59 │ │ P. 60 │   │   │   │
│  │  │  │ [🔍]  │ │ [🔍]  │ │ [🔍]  │ │ [🔍]  │ │ [🔍]  │   │   │   │
│  │  │  └───────┘ └───────┘ └───────┘ └───────┘ └───────┘   │   │   │
│  │  │                                                         │   │   │
│  │  │  ... (mais 137 páginas)                                │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Legenda                                                │   │   │
│  │  │                                                         │   │   │
│  │  │  ⚠️  Orientação corrigida | 🔄 Rotação pendente        │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [← Voltar]  « [1] [2] [3] ... [15] »  [Confirmar Todas →]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Preview de Página Individual

```
                ┌─────────────────────────────────────────────┐
                │ Preview - Página 58                   [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │                                     │    │
                │  │                                     │    │
                │  │          [IMAGEM DA PÁGINA]         │    │
                │  │                                     │    │
                │  │          (Preview ampliado)         │    │
                │  │                                     │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  Numeração: Página 58                       │
                │  Dimensões: 2100 x 2970 px                  │
                │  Tamanho: 1.2 MB                            │
                │  Formato: PNG                               │
                │                                             │
                │  Ações:                                     │
                │  [◀ Anterior]  [Rotacionar 90°]  [Próxima ▶]│
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Excluir Página]            [Fechar]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Reordenar Páginas

```
                ┌─────────────────────────────────────────────┐
                │ Reordenar Páginas                     [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Arraste para reordenar:                    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ ☰ Página 51 [Thumbnail]             │    │
                │  ├─────────────────────────────────────┤    │
                │  │ ☰ Página 52 [Thumbnail]             │    │
                │  ├─────────────────────────────────────┤    │
                │  │ ☰ Página 53 [Thumbnail]             │    │
                │  ├─────────────────────────────────────┤    │
                │  │ ☰ Página 54 [Thumbnail]             │    │
                │  ├─────────────────────────────────────┤    │
                │  │ ☰ Página 55 [Thumbnail]             │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ℹ️ Arraste pelo ícone ☰ para reordenar     │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │          [Cancelar]      [Aplicar Ordem]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Inserir Página Faltante

```
                ┌─────────────────────────────────────────────┐
                │ Inserir Página                        [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Inserir nova página na posição:            │
                │                                             │
                │  Após página: [58__________]                │
                │  (será a nova página 59)                    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │           📄                        │    │
                │  │                                     │    │
                │  │  Arraste arquivo aqui ou            │    │
                │  │  [Selecionar Arquivo]               │    │
                │  │                                     │    │
                │  │  Formatos: JPG, PNG, PDF            │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ⚠️ As páginas seguintes serão renumeradas  │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │          [Cancelar]         [Inserir]       │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Selecionando Múltiplas Páginas
```
┌─────────────────────────────────────────┐
│ 5 páginas selecionadas                  │
│                                         │
│ Ações disponíveis:                      │
│ [Rotacionar]  [Excluir]  [Mover]        │
│                                         │
│ [Desselecionar Todas]                   │
└─────────────────────────────────────────┘
```

#### Estado: Página com Problema
```
┌───────┐
│ ☐ ✗   │
│┌─────┐│
││     ││
││ ERR ││
││     ││
│└─────┘│
│ P. 75 │
│ [🔧]  │
└───────┘

⚠️ Erro ao processar esta página
[Reprocessar] [Substituir]
```

#### Estado: Loading Thumbnails
```
┌───────┐
│ ☐     │
│┌─────┐│
││     ││
││ ⏳  ││
││     ││
│└─────┘│
│ P. 51 │
│ ...   │
└───────┘
```

---

## Tela 05 - Resultado e Confirmação Final

### UC Relacionado
- **UC04:** Numerar Páginas Sequencialmente
- **Ator:** Sistema/Operador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Upload em Massa > Confirmação         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Confirmação Final - Vincular Páginas ao Livro                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Resumo Final                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Livro Destino:     A-001 - Livro A (Nascimentos)      │   │   │
│  │  │  Total de Páginas:  147 páginas                        │   │   │
│  │  │  Numeração:         51 a 197                           │   │   │
│  │  │  Modo:              Simplex                            │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Validações Finais                                    │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Todas as páginas revisadas                          │   │   │
│  │  │  ✓ Numeração sequencial válida (sem lacunas)           │   │   │
│  │  │  ✓ Não há conflitos com páginas existentes             │   │   │
│  │  │  ✓ Livro destino está aberto                           │   │   │
│  │  │  ✓ Espaço em disco suficiente (380 MB)                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📊 Estatísticas do Processamento                       │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Páginas Originais:        150                         │   │   │
│  │  │  Páginas em Branco:        3 (removidas)               │   │   │
│  │  │  Páginas com Correção:     15 (rotação aplicada)       │   │   │
│  │  │  Páginas Finais:           147                         │   │   │
│  │  │                                                         │   │   │
│  │  │  Tempo Total:              4 minutos 32 segundos       │   │   │
│  │  │  Tamanho Final:            380 MB                      │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📋 Detalhamento da Numeração                           │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Modo: Simplex (uma face por página)                   │   │   │
│  │  │                                                         │   │   │
│  │  │  Página 51 ← livro-completo.pdf, p. 1                 │   │   │
│  │  │  Página 52 ← livro-completo.pdf, p. 2                 │   │   │
│  │  │  Página 53 ← livro-completo.pdf, p. 3                 │   │   │
│  │  │  ...                                                   │   │   │
│  │  │  Página 197 ← livro-completo.pdf, p. 147              │   │   │
│  │  │                                                         │   │   │
│  │  │  [Ver Mapeamento Completo ▼]                           │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠️ Atenção                                              │   │   │
│  │  │                                                         │   │   │
│  │  │ • Esta ação não pode ser desfeita                      │   │   │
│  │  │ • As páginas serão permanentemente vinculadas ao livro │   │   │
│  │  │ • A numeração atual do livro será atualizada           │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │     [← Revisar Novamente]              [Confirmar e Vincular]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Confirmar Vinculação

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Vinculação                  [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Confirmação Necessária                   │
                │                                             │
                │  Você está prestes a vincular 147 páginas   │
                │  ao Livro A-001.                            │
                │                                             │
                │  Resumo:                                    │
                │  • Livro: A-001 - Livro A (Nascimentos)     │
                │  • Páginas: 51 a 197                        │
                │  • Modo: Simplex                            │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser desfeita! │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  Motivo/Observação (opcional):              │
                │  [_________________________________]         │
                │  [_________________________________]         │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Cancelar]      [Sim, Vincular Agora]   │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Modal - Sucesso

```
                ┌─────────────────────────────────────────────┐
                │ Sucesso!                              [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │               ✓                             │
                │                                             │
                │  Upload em Massa Concluído!                 │
                │                                             │
                │  147 páginas foram vinculadas com sucesso   │
                │  ao Livro A-001.                            │
                │                                             │
                │  Numeração: Páginas 51 a 197                │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ As páginas já estão disponíveis     │    │
                │  │ para visualização e consulta.       │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  [Ver Livro]  [Novo Upload]  [Fechar]       │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 06 - Monitoramento de Jobs

### UC Relacionado
- **UC05:** Processar Lote em Background
- **Ator:** Operador/Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Meus Jobs de Upload                   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Meus Jobs de Upload em Massa                             [🔄]  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Filtros                                                 │   │   │
│  │  │                                                         │   │   │
│  │  │  [Status ▼]  [Período ▼]  [____________] [🔍 Buscar]   │   │   │
│  │  │  [Limpar Filtros]                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Jobs Ativos: 2 | Concluídos: 15 | Com Erro: 1                │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Job ID | Arquivo | Livro | Status | Progresso | Ações  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ 12345 | livro-completo.pdf | A-001 |                   │   │   │
│  │  │        ⏳ PROCESSING | [█████████░] 65% | [Ver] [×]    │   │   │
│  │  │        98 de 150 páginas | ~2 min restantes            │   │   │
│  │  │                                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ 12344 | livro-b.pdf | B-005 |                          │   │   │
│  │  │        ✓ COMPLETED | [██████████] 100% | [Ver] [📥]    │   │   │
│  │  │        200 páginas | Concluído há 15 min               │   │   │
│  │  │                                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ 12343 | livro-antigo.pdf | C-010 |                     │   │   │
│  │  │        ○ REVIEWING | Aguardando revisão | [Revisar]    │   │   │
│  │  │        120 páginas processadas | Há 2 horas            │   │   │
│  │  │                                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ 12342 | grande.pdf | A-002 |                           │   │   │
│  │  │        ✗ FAILED | [████░░░░░░] 40% | [Ver] [🔄]        │   │   │
│  │  │        Erro: Memória insuficiente | Há 1 hora          │   │   │
│  │  │                                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │ 12341 | livro-teste.pdf | NOTAS-001 |                  │   │   │
│  │  │        ⏳ QUEUED | Posição 2 na fila | [×]             │   │   │
│  │  │        Aguardando início | Há 5 min                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  « [1] [2] [3] ... [8] »                                       │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Detalhes do Job

```
                ┌─────────────────────────────────────────────┐
                │ Detalhes do Job #12345                [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Status: ⏳ PROCESSING                       │
                │  Progresso: 65% (98 de 150 páginas)         │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Informações                         │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │  Job ID:        bulk-upload-12345   │    │
                │  │  Arquivo:       livro-completo.pdf  │    │
                │  │  Tamanho:       125 MB              │    │
                │  │  Livro:         A-001               │    │
                │  │  Criado em:     01/12/2025 14:30    │    │
                │  │  Criado por:    João Silva          │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Progresso Detalhado                 │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │  ✓ Upload completo                  │    │
                │  │  ✓ Validação inicial                │    │
                │  │  ⏳ Dividindo páginas (65%)          │    │
                │  │  ○ Aguardando revisão               │    │
                │  │  ○ Numeração final                  │    │
                │  │                                     │    │
                │  │  Tempo decorrido: 2m 15s            │    │
                │  │  Tempo estimado: 3m (restam 1m 45s) │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Estatísticas                        │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │  Páginas processadas:      98       │    │
                │  │  Páginas com correção:     12       │    │
                │  │  Páginas em branco:        3        │    │
                │  │  Tamanho atual:            298 MB   │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Cancelar Job]              [Fechar]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

### Estados do Job

#### QUEUED (Aguardando)
```
┌─────────────────────────────────────────┐
│ Job #12341                              │
│                                         │
│ Status: ⏳ QUEUED                        │
│ Posição na fila: 2 de 5                 │
│                                         │
│ Tempo estimado de início: ~2 minutos    │
│                                         │
│ [Cancelar]                              │
└─────────────────────────────────────────┘
```

#### PROCESSING (Processando)
```
┌─────────────────────────────────────────┐
│ Job #12345                              │
│                                         │
│ Status: ⏳ PROCESSING                    │
│ [█████████████░░░░░░░] 65%              │
│                                         │
│ 98 de 150 páginas                       │
│ Tempo restante: ~2 minutos              │
│                                         │
│ [Ver Detalhes] [Cancelar]               │
└─────────────────────────────────────────┘
```

#### REVIEWING (Aguardando Revisão)
```
┌─────────────────────────────────────────┐
│ Job #12343                              │
│                                         │
│ Status: ○ REVIEWING                     │
│ 120 páginas prontas para revisão        │
│                                         │
│ Aguardando sua revisão há 2 horas       │
│                                         │
│ [Ir para Revisão]                       │
└─────────────────────────────────────────┘
```

#### COMPLETED (Concluído)
```
┌─────────────────────────────────────────┐
│ Job #12344                              │
│                                         │
│ Status: ✓ COMPLETED                     │
│ 200 páginas vinculadas com sucesso      │
│                                         │
│ Concluído há 15 minutos                 │
│ Tempo total: 4m 32s                     │
│                                         │
│ [Ver Livro] [Download Relatório]        │
└─────────────────────────────────────────┘
```

#### FAILED (Falhou)
```
┌─────────────────────────────────────────┐
│ Job #12342                              │
│                                         │
│ Status: ✗ FAILED                        │
│ Erro: Memória insuficiente              │
│                                         │
│ Progresso salvo: 60 páginas (40%)       │
│ Falhou há 1 hora                        │
│                                         │
│ [Ver Detalhes] [Retomar] [Cancelar]     │
└─────────────────────────────────────────┘
```

---

## Modal - Cancelar Job

```
                ┌─────────────────────────────────────────────┐
                │ Cancelar Job                          [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Atenção!                                 │
                │                                             │
                │  Tem certeza que deseja cancelar este job?  │
                │                                             │
                │  Job ID: bulk-upload-12345                  │
                │  Arquivo: livro-completo.pdf                │
                │  Progresso: 65% (98 de 150 páginas)         │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ ⚠️ O progresso será perdido!        │    │
                │  │    Arquivos temporários serão       │    │
                │  │    removidos.                       │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  Motivo (opcional):                         │
                │  [___________________________________]       │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Não, Continuar]    [Sim, Cancelar Job] │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Retomar Job Falhado

```
                ┌─────────────────────────────────────────────┐
                │ Retomar Job                           [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Job #12342 falhou durante processamento.   │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Status Salvo                        │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │  Progresso: 40%                     │    │
                │  │  Páginas processadas: 60 de 150     │    │
                │  │  Erro: Memória insuficiente         │    │
                │  │  Falhou em: 01/12/2025 13:45        │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  Opções de retomada:                        │
                │                                             │
                │  ◉ Retomar de onde parou (página 61)        │
                │     Mais rápido, aproveita progresso        │
                │                                             │
                │  ○ Reprocessar tudo desde o início          │
                │     Garante consistência total              │
                │                                             │
                │  ℹ️ Sistema tentará alocar mais memória     │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │          [Cancelar]         [Retomar Job]   │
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
│                                  │ ✓ Upload OK!   │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Upload OK!     │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Upload Iniciado:
┌───────────────────────────────┐
│ ✓ Upload iniciado             │
│   Processando em background   │
│ [×]                           │
└───────────────────────────────┘

Info - 50% Concluído:
┌───────────────────────────────┐
│ ℹ️ 50% concluído               │
│   75 de 150 páginas           │
│ [×]                           │
└───────────────────────────────┘

Sucesso - Concluído:
┌───────────────────────────────┐
│ ✓ Upload concluído!           │
│   147 páginas prontas         │
│ [Ver]                    [×]  │
└───────────────────────────────┘

Erro:
┌───────────────────────────────┐
│ ✗ Erro no processamento       │
│   Verifique o job #12345      │
│ [Ver Detalhes]           [×]  │
└───────────────────────────────┘

Aviso:
┌───────────────────────────────┐
│ ⚠ Job aguardando revisão      │
│   120 páginas prontas         │
│ [Revisar]                [×]  │
└───────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Documentos > Upload em Massa > Revisão
```

### Paginação
```
« Anterior  [1] [2] [3] ... [15]  Próximo »
```

### Tabs (Abas)
```
[● Geral] [Configurações] [Histórico] [Jobs]
────────────────────────────────────────────
Conteúdo da aba ativa...
```

### Progress Bar
```
Processando: [█████████████████░░░] 85%

Com etapas:
[✓ Upload] [✓ Validação] [⏳ Splitting] [○ Revisão] [○ Numeração]
```

### Cards - Resumo do Job
```
┌──────────────────────────────────────────┐
│  Job #12345                              │
│  ⏳ PROCESSING                            │
│                                          │
│  livro-completo.pdf                      │
│  A-001 - Livro A                         │
│                                          │
│  [████████████░░░░░░░] 65%               │
│  98 de 150 páginas                       │
│                                          │
│  [Ver Detalhes]                          │
└──────────────────────────────────────────┘
```

### Tags/Badges
```
[⏳ QUEUED] [⏳ PROCESSING] [○ REVIEWING] [✓ COMPLETED] [✗ FAILED]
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

#### Desktop - Grid de Thumbnails (5 colunas)
```
┌───────┬───────┬───────┬───────┬───────┐
│ P. 51 │ P. 52 │ P. 53 │ P. 54 │ P. 55 │
├───────┼───────┼───────┼───────┼───────┤
│ P. 56 │ P. 57 │ P. 58 │ P. 59 │ P. 60 │
└───────┴───────┴───────┴───────┴───────┘
```

#### Tablet - Grid de Thumbnails (3 colunas)
```
┌───────┬───────┬───────┐
│ P. 51 │ P. 52 │ P. 53 │
├───────┼───────┼───────┤
│ P. 54 │ P. 55 │ P. 56 │
└───────┴───────┴───────┘
```

#### Mobile - Grid de Thumbnails (2 colunas)
```
┌───────┬───────┐
│ P. 51 │ P. 52 │
├───────┼───────┤
│ P. 53 │ P. 54 │
└───────┴───────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e thumbnails
Shift+Tab : Volta campo/thumbnail anterior
Enter     : Confirma ação/abre preview
Esc       : Fecha modal/cancela ação
Setas     : Navega em grid de thumbnails
Space     : Marca checkbox de página
Delete    : Exclui página selecionada
```

### Indicadores de Foco

```
Thumbnail sem foco:  ┌─────┐
                     │[img]│
                     └─────┘

Thumbnail com foco:  ┏━━━━━┓
                     ┃[img]┃ (borda destacada)
                     ┗━━━━━┛
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Frontend:** Angular (conforme stack do projeto)
- **UI Components:** Angular Material + Fuse Template
- **Upload:** ng2-file-upload ou ngx-dropzone
- **PDF Processing:** PDF.js (client-side preview)
- **Image Preview:** ngx-image-viewer
- **Drag & Drop:** Angular CDK Drag & Drop

### Backend (Python)
- **PDF Splitting:** PyPDF2, pdf2image
- **Image Processing:** Pillow, OpenCV
- **OCR:** Tesseract (se necessário)
- **Jobs:** Celery + Redis
- **Storage:** MinIO/S3

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta do Fuse Template
- **Tipografia:** Roboto (padrão Material)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Processamento em background para arquivos grandes
- [x] Notificações push quando job concluir
- [x] Validação em tempo real quando possível
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Permitir cancelar/retomar jobs
- [x] Salvar progresso em caso de falha
- [x] Preview de páginas antes de confirmar

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
