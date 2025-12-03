# Wireframes - RF025

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF025 - OCR Sob Demanda (Retroativo)]
**UC Relacionado:** [UC-RF025]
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
🔴 Sem OCR
🟡 OCR Antigo
🟠 OCR Baixa Qualidade
🟢 OCR Atualizado
🔄 Em Processamento
⏳ Na Fila
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Detalhes do Documento]
         │
         ├─→ [Processar OCR] ──→ [Tela 02 - Configurar OCR]
         │                              │
         │                              └─→ [Processar] ──→ [Tela 01]
         │
         └─→ [Histórico OCR] ──→ [Tela 03 - Comparar Versões]


[Tela 04 - OCR em Lote]
         │
         ├─→ [Buscar] ──→ [Lista de Documentos]
         │                      │
         │                      └─→ [Iniciar Lote] ──→ [Tela 05 - Monitor]
         │
         └─→ [Agendar] ──→ [Configuração de Agendamento]


[Tela 06 - Fila de OCR]
         │
         └─→ [Visualizar Detalhes] ──→ [Item da Fila]
```

---

## Tela 01 - Detalhes do Documento com Status OCR

### UC Relacionado
- **UC01:** Solicitar OCR Retroativo
- **Ator:** Operador/Escrevente, Usuário Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Livro A-001 > Certidão #12345         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Certidão de Nascimento #12345                          [✏️ Editar]│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌──────────────────┐  ┌─────────────────────────────────────┐ │   │
│  │  │                  │  │ João da Silva Santos                │ │   │
│  │  │   [Miniatura     │  │                                     │ │   │
│  │  │    Documento]    │  │ Livro: A-001                        │ │   │
│  │  │                  │  │ Folha: 15v                          │ │   │
│  │  │    3 páginas     │  │ Data: 15/01/2023                    │ │   │
│  │  │                  │  │                                     │ │   │
│  │  └──────────────────┘  └─────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────────┐ │   │
│  │  │ 📄 Status OCR                                               │ │   │
│  │  ├─────────────────────────────────────────────────────────────┤ │   │
│  │  │                                                             │ │   │
│  │  │  Status Atual: 🔴 SEM OCR                                  │ │   │
│  │  │  Último Processamento: Nunca                               │ │   │
│  │  │  Texto Pesquisável: Não                                    │ │   │
│  │  │                                                             │ │   │
│  │  │  ⚠️ Este documento não possui OCR processado               │ │   │
│  │  │     Você pode solicitar o processamento sob demanda.       │ │   │
│  │  │                                                             │ │   │
│  │  │  Motivos para Processar:                                   │ │   │
│  │  │  • Tornar documento pesquisável                            │ │   │
│  │  │  • Habilitar indexação automática                          │ │   │
│  │  │  • Gerar PDF pesquisável                                   │ │   │
│  │  │                                                             │ │   │
│  │  │                            [📋 Processar OCR]              │ │   │
│  │  │                                                             │ │   │
│  │  └─────────────────────────────────────────────────────────────┘ │   │
│  │                                                                 │   │
│  │  [● Detalhes] [Anexos] [Histórico] [Auditoria]                 │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados de Status OCR

#### Status: SEM_OCR (🔴)
```
┌─────────────────────────────────────────────────────┐
│ 📄 Status OCR                                       │
├─────────────────────────────────────────────────────┤
│ Status Atual: 🔴 SEM OCR                            │
│ Último Processamento: Nunca                         │
│                                                     │
│ [📋 Processar OCR]                                  │
└─────────────────────────────────────────────────────┘
```

#### Status: OCR_ANTIGO (🟡)
```
┌─────────────────────────────────────────────────────┐
│ 📄 Status OCR                                       │
├─────────────────────────────────────────────────────┤
│ Status Atual: 🟡 OCR ANTIGO                         │
│ Processado: 15/01/2023 com Tesseract v4            │
│ Confiança: 75%                                      │
│                                                     │
│ ⚠️ Novo motor disponível com melhor qualidade       │
│                                                     │
│ [🔄 Reprocessar OCR] [👁️ Ver Histórico]            │
└─────────────────────────────────────────────────────┘
```

#### Status: OCR_BAIXA_QUALIDADE (🟠)
```
┌─────────────────────────────────────────────────────┐
│ 📄 Status OCR                                       │
├─────────────────────────────────────────────────────┤
│ Status Atual: 🟠 BAIXA QUALIDADE                    │
│ Processado: 20/11/2025 com Tesseract               │
│ Confiança: 62%                                      │
│                                                     │
│ ⚠️ Qualidade abaixo do recomendado (<70%)           │
│                                                     │
│ [🔄 Reprocessar com Azure] [👁️ Ver Texto]          │
└─────────────────────────────────────────────────────┘
```

#### Status: OCR_ATUALIZADO (🟢)
```
┌─────────────────────────────────────────────────────┐
│ 📄 Status OCR                                       │
├─────────────────────────────────────────────────────┤
│ Status Atual: 🟢 ATUALIZADO                         │
│ Processado: 01/12/2025 com Azure Vision            │
│ Confiança: 94%                                      │
│ Palavras Reconhecidas: 478                          │
│                                                     │
│ ✓ Texto pesquisável disponível                     │
│                                                     │
│ [👁️ Ver Texto] [📄 Baixar PDF] [📊 Histórico]      │
└─────────────────────────────────────────────────────┘
```

---

## Tela 02 - Configurar OCR Sob Demanda

### UC Relacionado
- **UC01:** Solicitar OCR Retroativo
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > #12345 > Processar OCR                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Processar OCR - Documento #12345                        [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Documento: Certidão de Nascimento - João da Silva             │   │
│  │  Livro: A-001  |  Folha: 15v  |  Páginas: 3                    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Status Atual                                    │           │   │
│  │  │ 🔴 SEM OCR                                      │           │   │
│  │  │ Último Processamento: Nunca                    │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Configurações de Processamento                                │   │
│  │  ─────────────────────────────                                 │   │
│  │                                                                 │   │
│  │  Motor OCR *                                                   │   │
│  │  ◉ Azure Vision (Recomendado - Alta precisão)                  │   │
│  │  ○ Tesseract (Local - Processamento rápido)                    │   │
│  │  ○ Google Cloud Vision (Experimental)                          │   │
│  │                                                                 │   │
│  │  Idioma *                                                      │   │
│  │  [Português (Brasil)                             ▼]            │   │
│  │                                                                 │   │
│  │  Qualidade de Processamento *                                  │   │
│  │  [Alta (Recomendado)                             ▼]            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Estimativas                                  │           │   │
│  │  │                                                 │           │   │
│  │  │ • Tempo de processamento: ~30 segundos         │           │   │
│  │  │ • Custo estimado: R$ 0.15                      │           │   │
│  │  │ • Confiança esperada: 90-95%                   │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Opções Adicionais                                             │   │
│  │  ─────────────────                                             │   │
│  │                                                                 │   │
│  │  ☑ Reindexar documento após OCR                                │   │
│  │  ☑ Gerar PDF pesquisável                                       │   │
│  │  ☑ Notificar quando concluído                                  │   │
│  │  ☐ Processar como urgente (priorizar na fila)                  │   │
│  │                                                                 │   │
│  │  Motivo do Processamento (opcional)                            │   │
│  │  [Documento migrado do sistema legado sem OCR_____________]    │   │
│  │  [_______________________________________________________]     │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Processar OCR]              │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Processamento Iniciado

```
                ┌─────────────────────────────────────┐
                │ OCR Iniciado                  [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  OCR enfileirado com sucesso!       │
                │                                     │
                │  Documento: #12345                  │
                │  Posição na fila: 3                 │
                │  Estimativa: ~2 minutos             │
                │                                     │
                │  Você será notificado quando o      │
                │  processamento for concluído.       │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Fila]              [OK]       │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 03 - Comparar Versões de OCR

### UC Relacionado
- **UC04:** Comparar Resultados OCR
- **Ator:** Operador/Escrevente, Supervisor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > #12345 > Histórico OCR                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Histórico de OCR - Documento #12345                    [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Versões Disponíveis: 3                                        │   │
│  │                                                                 │   │
│  │  Selecione duas versões para comparar:                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ◉ V3 (Atual) - Azure Vision                            │   │   │
│  │  │   Data: 01/12/2025 10:30  |  Confiança: 94%  |  🟢     │   │   │
│  │  │   Palavras: 478  |  Motor: azure-v3.2                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │ ☑ V2 - Azure Vision                                    │   │   │
│  │  │   Data: 15/03/2024 14:20  |  Confiança: 87%  |  🟡     │   │   │
│  │  │   Palavras: 465  |  Motor: azure-v2.1                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │ ○ V1 - Tesseract                                       │   │   │
│  │  │   Data: 15/01/2023 09:15  |  Confiança: 75%  |  🟠     │   │   │
│  │  │   Palavras: 450  |  Motor: tesseract-4.0               │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │                              [Comparar Selecionadas]           │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Tela de Comparação Lado a Lado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Comparação de OCR - Documento #12345                         [← Voltar]│
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────────────────────┬──────────────────────────────────┐   │
│  │ V2 - Azure Vision (2024)     │ V3 - Azure Vision (2025) ✓       │   │
│  │ Confiança: 87%               │ Confiança: 94%                   │   │
│  ├──────────────────────────────┴──────────────────────────────────┤   │
│  │                                                                  │   │
│  │  Métricas de Qualidade                                          │   │
│  │                                                                  │   │
│  │  ┌──────────────────────┬─────────┬─────────┬──────────┐        │   │
│  │  │ Métrica              │ V2      │ V3      │ Melhor   │        │   │
│  │  ├──────────────────────┼─────────┼─────────┼──────────┤        │   │
│  │  │ Confiança Geral      │ 87%     │ 94%     │ V3 ✓     │        │   │
│  │  │ Palavras             │ 465     │ 478     │ V3 ✓     │        │   │
│  │  │ Acentuação Correta   │ 75%     │ 98%     │ V3 ✓     │        │   │
│  │  │ Erros de Leitura     │ 8       │ 1       │ V3 ✓     │        │   │
│  │  └──────────────────────┴─────────┴─────────┴──────────┘        │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Comparação de Texto                                             │   │
│  ├──────────────────────────────┬──────────────────────────────────┤   │
│  │ "Aos quinze dias do mes      │ "Aos quinze dias do mês          │   │
│  │ de janeiro de dois mil e     │ de janeiro de dois mil e         │   │
│  │ vinte e cinco, nesta cida    │ vinte e cinco, nesta cidade      │   │
│  │ de de S_ao Paulo, nasceu     │ de São Paulo, nasceu             │   │
│  │ J0AO DA SILVA SANT0S..."     │ JOÃO DA SILVA SANTOS..."         │   │
│  │                              │                                  │   │
│  │ [!] 8 diferenças encontradas │ [✓] Texto limpo                  │   │
│  └──────────────────────────────┴──────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Principais Diferenças Detectadas:                               │   │
│  │                                                                  │   │
│  │ • "mes" → "mês" (acentuação)                                    │   │
│  │ • "cida de de" → "cidade" (quebra de linha corrigida)           │   │
│  │ • "S_ao" → "São" (caractere especial)                           │   │
│  │ • "J0AO" → "JOÃO" (confusão 0/O)                                │   │
│  │ • "SANT0S" → "SANTOS" (confusão 0/O)                            │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [Usar V2]        [Usar V3 (Recomendado)]        [Exportar Comparação] │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - OCR em Lote

### UC Relacionado
- **UC02:** Processar Lote Retroativo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > OCR em Lote                        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ OCR Retroativo em Lote                                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros de Seleção                                            │   │
│  │  ─────────────────                                             │   │
│  │                                                                 │   │
│  │  Status OCR *                                                  │   │
│  │  [Sem OCR                                        ▼]            │   │
│  │                                                                 │   │
│  │  Tipo de Documento                                             │   │
│  │  [Todos os Tipos                                 ▼]            │   │
│  │                                                                 │   │
│  │  Período                                                       │   │
│  │  De: [01/01/2020] até [31/12/2023]                            │   │
│  │                                                                 │   │
│  │  Livro                                                         │   │
│  │  [Todos os Livros                                ▼]            │   │
│  │                                                                 │   │
│  │  Competência                                                   │   │
│  │  [Todas                                          ▼]            │   │
│  │                                                                 │   │
│  │                                          [🔍 Buscar Documentos] │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Resultado: 1.234 documentos encontrados                       │   │
│  │                                                                 │   │
│  │  ☑ Selecionar Todos (página atual)                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ☑ │ Doc      │ Tipo       │ Livro  │ Data       │ Status │   │   │
│  │  ├───┼──────────┼────────────┼────────┼────────────┼────────┤   │   │
│  │  │ ☑ │ #001     │ Certidão   │ A-001  │ 15/03/2020 │ 🔴     │   │   │
│  │  │ ☑ │ #002     │ Certidão   │ B-001  │ 20/03/2020 │ 🔴     │   │   │
│  │  │ ☑ │ #003     │ Escritura  │ N-001  │ 25/03/2020 │ 🔴     │   │   │
│  │  │ ☑ │ #004     │ Protocolo  │ P-001  │ 30/03/2020 │ 🔴     │   │   │
│  │  │ ☑ │ #005     │ Certidão   │ A-001  │ 05/04/2020 │ 🔴     │   │   │
│  │  │ ...                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [◄] [1] [2] [3] ... [25] [►]          25 selecionados         │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Configuração do Lote                                          │   │
│  │  ────────────────────                                          │   │
│  │                                                                 │   │
│  │  Motor OCR:        [Tesseract (local)             ▼]           │   │
│  │  Prioridade:       [Normal                        ▼]           │   │
│  │  Workers Paralelos: [4                            ]            │   │
│  │                                                                 │   │
│  │  ☑ Gerar PDF pesquisável                                       │   │
│  │  ☑ Reindexar após processamento                                │   │
│  │  ☐ Processar fora do horário comercial                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Estimativas                                  │           │   │
│  │  │                                                 │           │   │
│  │  │ • Total de documentos: 25                      │           │   │
│  │  │ • Tempo estimado: ~12 minutos                  │           │   │
│  │  │ • Custo estimado: R$ 0.00 (Tesseract local)    │           │   │
│  │  │ • Workers: 4 paralelos                         │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  [Cancelar]  [Agendar]                    [Iniciar Lote Agora] │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Vazio (Sem Resultados)

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                      📭                                     │
│           Nenhum documento encontrado                       │
│                                                             │
│  Os filtros aplicados não retornaram resultados.           │
│  Tente ajustar os critérios de busca.                      │
│                                                             │
│                  [Limpar Filtros]                           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Monitor de Lote em Execução

### UC Relacionado
- **UC02:** Processar Lote Retroativo
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > OCR em Lote > Monitor #456         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Lote OCR #456 - Em Andamento                    [Atualizar]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Progresso Geral                                         │   │   │
│  │  │                                                         │   │   │
│  │  │ [████████████████████░░░░░░░░] 60%                      │   │   │
│  │  │                                                         │   │   │
│  │  │ 740 de 1.234 documentos processados                     │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌──────────────────┬──────────────────┬──────────────────┐   │   │
│  │  │ Total            │ Processados      │ Restantes        │   │   │
│  │  │ 1.234           │ 740              │ 494              │   │   │
│  │  ├──────────────────┼──────────────────┼──────────────────┤   │   │
│  │  │ Sucesso          │ Falhas           │ Em Processo      │   │   │
│  │  │ 725 (98%)       │ 15 (2%)          │ 4                │   │   │
│  │  └──────────────────┴──────────────────┴──────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Tempo                                                   │   │   │
│  │  │                                                         │   │   │
│  │  │ Decorrido: 2h 30min                                     │   │   │
│  │  │ Estimado: 1h 40min restantes                            │   │   │
│  │  │ Velocidade: 5.2 docs/min                                │   │   │
│  │  │                                                         │   │   │
│  │  │ Iniciado: 01/12/2025 08:00                              │   │   │
│  │  │ Término previsto: 01/12/2025 12:10                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Configurações                                           │   │   │
│  │  │                                                         │   │   │
│  │  │ Motor: Tesseract 4.0                                    │   │   │
│  │  │ Workers: 4 paralelos                                    │   │   │
│  │  │ Prioridade: Normal                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Últimas Atividades                                      │   │   │
│  │  │                                                         │   │   │
│  │  │ 10:45 - ✓ #740 processado com sucesso (95%)            │   │   │
│  │  │ 10:45 - ✓ #739 processado com sucesso (91%)            │   │   │
│  │  │ 10:44 - ✗ #738 falhou - arquivo corrompido             │   │   │
│  │  │ 10:44 - ✓ #737 processado com sucesso (89%)            │   │   │
│  │  │ 10:43 - ✓ #736 processado com sucesso (93%)            │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [⏸ Pausar]  [✗ Cancelar]  [📄 Ver Falhas]  [📊 Relatório]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Lote Concluído

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Lote OCR #456 - Concluído                                    [× Fechar]│
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                            ✓                                    │   │
│  │                  Lote Concluído!                                │   │
│  │                                                                 │   │
│  │  Total processado: 1.234 documentos                             │   │
│  │  Sucesso: 1.219 (98.8%)                                         │   │
│  │  Falhas: 15 (1.2%)                                              │   │
│  │                                                                 │   │
│  │  Tempo total: 4h 10min                                          │   │
│  │  Velocidade média: 4.9 docs/min                                 │   │
│  │                                                                 │   │
│  │  [📄 Ver Relatório]  [📋 Ver Falhas]  [✉️ Enviar Relatório]   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 06 - Fila de OCR Retroativo

### UC Relacionado
- **UC03:** Priorizar OCR Retroativo
- **Ator:** Sistema (automático), Administrador (configuração)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Fila de OCR                        │
│                                                   [🔄 Atualizar (5s)]   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Fila de OCR Retroativo                   Total: 156 itens      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Resumo da Fila                                  │           │   │
│  │  │                                                 │           │   │
│  │  │ Em Processamento: 4    Na Fila: 152            │           │   │
│  │  │ Urgentes: 12          Pausados: 0              │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Filtros: [Todos os Status ▼]  [Todas Prioridades ▼]  [Limpar] │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ # │Score│ Doc    │ Tipo      │Urgente│Na Fila│ Status  │   │   │
│  │  ├───┼─────┼────────┼───────────┼───────┼───────┼─────────┤   │   │
│  │  │ 1 │15.3 │ #12345 │ Certidão  │  Sim  │  2h   │🔄 Proc  │   │   │
│  │  │ 2 │14.0 │ #12346 │ Escritura │  Não  │  5h   │⏳ Fila  │   │   │
│  │  │ 3 │12.5 │ #12347 │ Certidão  │  Não  │  3h   │⏳ Fila  │   │   │
│  │  │ 4 │10.2 │ #12348 │ Protocolo │  Não  │  1h   │⏳ Fila  │   │   │
│  │  │ 5 │10.0 │ #12349 │ Certidão  │  Sim  │ 30min │🔄 Proc  │   │   │
│  │  │ 6 │ 9.8 │ #12350 │ Escritura │  Não  │  4h   │⏳ Fila  │   │   │
│  │  │ 7 │ 9.5 │ #12351 │ Certidão  │  Não  │  2h   │⏳ Fila  │   │   │
│  │  │ ...                                                     │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  [◄] [1] [2] [3] ... [8] [►]                                   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Ações: [⏸ Pausar Fila]  [🗑️ Limpar Concluídos]               │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Detalhes de Item na Fila (Expandido)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Item da Fila - Documento #12346                              [× Fechar]│
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Documento: Escritura Pública #12346                                   │
│  Livro: N-001  |  Folha: 45v  |  Data: 15/03/2020                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Status: ⏳ Aguardando na Fila                                   │   │
│  │ Posição: 2 de 156                                               │   │
│  │ Tempo na fila: 5h 23min                                         │   │
│  │ Estimativa: ~8 minutos                                          │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Priorização                                                     │   │
│  │                                                                 │   │
│  │ Score Total: 14.0                                               │   │
│  │                                                                 │   │
│  │ • Urgência Manual: 0.0 (não urgente)                            │   │
│  │ • Tipo Crítico: 3.0 (escritura)                                 │   │
│  │ • Tempo na Fila: 10.6 (5h)                                      │   │
│  │ • Tamanho: 0.1 (10 páginas)                                     │   │
│  │ • Horário: 0.0 (horário comercial)                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configurações                                                   │   │
│  │                                                                 │   │
│  │ Motor: Azure Vision                                             │   │
│  │ Idioma: Português (Brasil)                                      │   │
│  │ Qualidade: Alta                                                 │   │
│  │ Solicitante: admin@cartorio.com                                 │   │
│  │ Solicitado em: 01/12/2025 05:00                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [🚀 Priorizar]  [⏸ Pausar]  [🗑️ Remover da Fila]                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Ações

### Cancelar Lote em Andamento

```
                ┌─────────────────────────────────────┐
                │ Cancelar Lote                 [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja cancelar    │
                │  o lote em andamento?               │
                │                                     │
                │  Lote: #456                         │
                │  Processados: 740 de 1.234          │
                │  Tempo decorrido: 2h 30min          │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Os documentos já         │    │
                │  │    processados serão        │    │
                │  │    mantidos. Apenas os      │    │
                │  │    pendentes serão          │    │
                │  │    cancelados.              │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Não]       [Sim, Cancelar Lote]  │
                │                                     │
                └─────────────────────────────────────┘
```

### Priorizar Item Manualmente

```
                ┌─────────────────────────────────────┐
                │ Priorizar Documento           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Documento: #12348                  │
                │  Tipo: Protocolo                    │
                │                                     │
                │  Posição Atual: 4 de 156            │
                │  Score Atual: 10.2                  │
                │                                     │
                │  Motivo da Priorização:             │
                │  [Solicitação urgente do cliente__] │
                │  [______________________________]   │
                │                                     │
                │  Nova Prioridade:                   │
                │  ◉ Urgente (mover para o topo)      │
                │  ○ Alta (aumentar score)            │
                │  ○ Normal (manter)                  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │    [Cancelar]      [Priorizar]      │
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
│                                  │ ✓ OCR iniciado │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Tipos de Toast Específicos

```
Sucesso - OCR Concluído:
┌──────────────────────────────┐
│ ✓ OCR concluído - #12345     │
│   Confiança: 94%             │
│ [×]                          │
└──────────────────────────────┘

Aviso - OCR Baixa Qualidade:
┌──────────────────────────────┐
│ ⚠ OCR com baixa qualidade    │
│   Confiança: 62% - #12345    │
│ [×]                          │
└──────────────────────────────┘

Erro - OCR Falhou:
┌──────────────────────────────┐
│ ✗ Falha no OCR - #12345      │
│   Arquivo corrompido         │
│ [×]                          │
└──────────────────────────────┘

Info - Lote Iniciado:
┌──────────────────────────────┐
│ ℹ️ Lote #456 iniciado         │
│   1.234 documentos           │
│ [×]                          │
└──────────────────────────────┘
```

---

## Estados Especiais

### Loading - Processando OCR

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│              🔄 Processando OCR...                  │
│                                                     │
│     [████████████████░░░░░░░░] 75%                  │
│                                                     │
│     Página 3 de 4                                   │
│     Tempo estimado: 8 segundos                      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Error - Falha no Processamento

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│   ✗ Falha no Processamento de OCR                  │
│                                                     │
│   Documento: #12345                                 │
│   Erro: Arquivo corrompido ou ilegível             │
│                                                     │
│   ┌─────────────────────────────────────────┐      │
│   │ Detalhes técnicos:                      │      │
│   │ OCR_ERROR_FILE_CORRUPTED               │      │
│   │ Unable to read image file               │      │
│   └─────────────────────────────────────────┘      │
│                                                     │
│   [Tentar Novamente]  [Reportar Problema]          │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Badge de Status OCR
```
🔴 SEM OCR
🟡 OCR ANTIGO
🟠 BAIXA QUALIDADE
🟢 ATUALIZADO
🔄 PROCESSANDO
⏳ NA FILA
```

### Progress Bar com Detalhes
```
Processamento: [████████████░░░░░░] 60%
740 de 1.234 documentos | 5.2 docs/min | 1h 40min restantes
```

### Card de Métricas
```
┌──────────────────┐
│  Sucesso         │
│  725 (98%)       │
│  ✓               │
└──────────────────┘
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React (Fuse Admin Template)
- **UI Library:** Material-UI
- **Ícones:** Material Icons
- **Gráficos:** Recharts (para métricas de lote)

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores de Status:**
  - 🔴 Vermelho: #f44336 (Sem OCR)
  - 🟡 Amarelo: #ff9800 (OCR Antigo)
  - 🟠 Laranja: #ff5722 (Baixa Qualidade)
  - 🟢 Verde: #4caf50 (Atualizado)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Feedback visual imediato ao solicitar OCR
- [ ] Atualização automática da fila (polling ou WebSocket)
- [ ] Notificações toast para conclusões
- [ ] Estados de loading durante processamento
- [ ] Validação de seleção de motores OCR
- [ ] Confirmação para ações destrutivas (cancelar lote)
- [ ] Exportação de relatórios de lote
- [ ] Monitoramento em tempo real com auto-refresh

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
