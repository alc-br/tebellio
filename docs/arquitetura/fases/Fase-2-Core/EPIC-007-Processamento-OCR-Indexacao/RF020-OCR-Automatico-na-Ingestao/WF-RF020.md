# Wireframes - RF020

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF020 - OCR Automatico na Ingestao]
**UC Relacionado:** [UC-RF020]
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
[Tela 01 - Dashboard OCR]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 02 - Detalhes Documento]
         │                              │
         │                              └─→ [Reprocessar] ──→ [Modal 01]
         │
         ├─→ [Configurações] ──→ [Tela 03 - Configurar Motor OCR]
         │                              │
         │                              └─→ [Testar] ──→ [Modal 02]
         │
         └─→ [Monitor Fila] ──→ [Tela 04 - Monitor de Fila OCR]
```

---

## Tela 01 - Dashboard de OCR

### UC Relacionado
- **UC01:** Executar OCR na Ingestao
- **UC03:** Monitorar Fila de OCR
- **Ator:** Sistema (automático), Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Processamento > OCR > Dashboard                    │
│                                                          [⚙ Configurar]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Monitor de OCR em Tempo Real                                    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐   │   │
│  │  │ FILA           │  │ PROCESSANDO    │  │ CONCLUÍDOS     │   │   │
│  │  │                │  │                │  │                │   │   │
│  │  │      23        │  │     4/8        │  │    1.234       │   │   │
│  │  │   documentos   │  │   workers      │  │     hoje       │   │   │
│  │  │                │  │                │  │                │   │   │
│  │  │ [Ver Fila]     │  │ [Detalhes]     │  │ [Relatório]    │   │   │
│  │  └────────────────┘  └────────────────┘  └────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐   │   │
│  │  │ FALHAS         │  │ TEMPO MÉDIO    │  │ TAXA SUCESSO   │   │   │
│  │  │                │  │                │  │                │   │   │
│  │  │      12        │  │    2.3s        │  │    99.1%       │   │   │
│  │  │     hoje       │  │   por página   │  │                │   │   │
│  │  │                │  │                │  │                │   │   │
│  │  │ ⚠ [Revisar]    │  │ [Histórico]    │  │ [Métricas]     │   │   │
│  │  └────────────────┘  └────────────────┘  └────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Prioridades da Fila                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  🔴 Alta Prioridade:     5 documentos                           │   │
│  │  🟡 Prioridade Normal:  18 documentos                           │   │
│  │                                                                 │   │
│  │  [Ver Lista Completa]                                           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Documentos Processados Recentemente                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Doc │ Nome                  │ Status      │ Motor  │ Ações    │   │
│  ├──────┼───────────────────────┼─────────────┼────────┼──────────┤   │
│  │ 4521 │ Certidao-001.pdf      │ ✓ Concluído │ Azure  │ [👁] [↻] │   │
│  │ 4520 │ Escritura-045.pdf     │ ✓ Concluído │ Tess.  │ [👁] [↻] │   │
│  │ 4519 │ Protocolo-123.pdf     │ ⏳ Em Proc. │ Azure  │ [👁] [×] │   │
│  │ 4518 │ Certidao-Nasc-88.pdf  │ ✗ Falha     │ Tess.  │ [👁] [↻] │   │
│  │ 4517 │ Escritura-Compra.pdf  │ ✓ Concluído │ Azure  │ [👁] [↻] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [Ver Todos os Documentos]              « [1] [2] [3] ... [10] »       │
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
│ OCR Dashboard             │
│                   [⚙]     │
│                           │
│ ┌───────────────────────┐ │
│ │ FILA                  │ │
│ │        23             │ │
│ │    documentos         │ │
│ │ [Ver Fila]            │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ PROCESSANDO           │ │
│ │        4/8            │ │
│ │      workers          │ │
│ │ [Detalhes]            │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ CONCLUÍDOS HOJE       │ │
│ │       1.234           │ │
│ │ [Relatório]           │ │
│ └───────────────────────┘ │
│                           │
│ Recentes:                 │
│                           │
│ ┌───────────────────────┐ │
│ │ Certidao-001.pdf      │ │
│ │ ✓ Concluído (Azure)   │ │
│ │ [Ver] [Reprocessar]   │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Protocolo-123.pdf     │ │
│ │ ⏳ Em Processamento   │ │
│ │ [Ver] [Cancelar]      │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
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
│     Buscando dados de OCR...    │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sistema Inativo
```
┌─────────────────────────────────┐
│                                 │
│      ⚠ Sistema OCR Inativo      │
│                                 │
│   O processamento OCR está      │
│   desabilitado ou pausado       │
│                                 │
│   [Configurar OCR]              │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro de Conexão
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao conectar motor OCR  │
│                                 │
│   Não foi possível acessar o    │
│   serviço de OCR.               │
│                                 │
│   [Verificar Configuração]      │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Detalhes do Documento Processado

### UC Relacionado
- **UC01:** Executar OCR na Ingestao
- **UC05:** Reprocessar OCR
- **Ator:** Operador/Escrevente, Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Processamento > OCR > Documento #4521              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                        [↻ Reprocessar] [📥 Exportar] │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Certidao-001.pdf                                               │   │
│  │  Status: ✓ Processado com Sucesso                              │   │
│  │  Confiança Média: 92.5%                                         │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Resultado] [Configuração] [Histórico] [Estatísticas] │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações de Processamento                           │   │   │
│  │  │  ───────────────────────────                            │   │   │
│  │  │                                                          │   │   │
│  │  │  Documento ID:       #4521                              │   │   │
│  │  │  Nome Arquivo:       Certidao-001.pdf                   │   │   │
│  │  │  Tipo:               Certidão de Nascimento             │   │   │
│  │  │  Páginas:            3                                  │   │   │
│  │  │  Tamanho:            2.4 MB                             │   │   │
│  │  │                                                          │   │   │
│  │  │  Motor OCR:          Azure Computer Vision              │   │   │
│  │  │  Idioma:             Português (pt-BR)                  │   │   │
│  │  │  Pré-Processamento:  Alto                               │   │   │
│  │  │  Data Processamento: 30/11/2025 14:35:22                │   │   │
│  │  │  Tempo Total:        6.8s (2.3s/página)                 │   │   │
│  │  │  Confiança Média:    92.5%                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Texto Extraído                                         │   │   │
│  │  │  ──────────────                                         │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ REPÚBLICA FEDERATIVA DO BRASIL                 │     │   │   │
│  │  │  │ ESTADO DE SÃO PAULO                            │     │   │   │
│  │  │  │ CARTÓRIO DE REGISTRO CIVIL                     │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ CERTIDÃO DE NASCIMENTO                         │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ Nome: JOÃO DA SILVA SANTOS                     │     │   │   │
│  │  │  │ Data de Nascimento: 15/01/2025                 │     │   │   │
│  │  │  │ Filiação:                                      │     │   │   │
│  │  │  │   - Pai: JOSÉ SANTOS                           │     │   │   │
│  │  │  │   - Mãe: MARIA DA SILVA                        │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ Livro: A-001 | Folha: 125 | Termo: 1234       │     │   │   │
│  │  │  │ ...                                            │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ [Rolagem vertical para ver mais texto]         │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  [📋 Copiar Texto]  [🔍 Buscar no Texto]                │   │   │
│  │  │                                                          │   │   │
│  │  │  Estatísticas por Página                                │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─────────┬──────────┬────────────┬────────────┐       │   │   │
│  │  │  │ Página  │ Tempo    │ Confiança  │ Palavras   │       │   │   │
│  │  │  ├─────────┼──────────┼────────────┼────────────┤       │   │   │
│  │  │  │ 1       │ 2.1s     │ 95.2%      │ 248        │       │   │   │
│  │  │  │ 2       │ 2.4s     │ 91.8%      │ 265        │       │   │   │
│  │  │  │ 3       │ 2.3s     │ 90.5%      │ 231        │       │   │   │
│  │  │  └─────────┴──────────┴────────────┴────────────┘       │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba "Histórico" - Rastreamento de Processamentos

```
┌─────────────────────────────────────────────────────────────────────┐
│  Histórico de Processamento                                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Timeline:                                                          │
│                                                                     │
│  ●─────────────────────────────────────────────────                │
│  │ 30/11/2025 14:35:22 - Processamento Concluído                   │
│  │ Motor: Azure Computer Vision                                    │
│  │ Confiança: 92.5% | Tempo: 6.8s                                  │
│  │ Por: Sistema (automático)                                       │
│  │                                                                  │
│  ○─────────────────────────────────────────────────                │
│  │ 30/11/2025 14:35:15 - Pré-processamento Iniciado                │
│  │ Aplicado: Deskew, Binarização, Normalização                     │
│  │ Por: Sistema (automático)                                       │
│  │                                                                  │
│  ○─────────────────────────────────────────────────                │
│  │ 30/11/2025 14:35:10 - Enfileirado para OCR                      │
│  │ Prioridade: Normal                                              │
│  │ Por: Sistema (automático, após upload)                          │
│  │                                                                  │
│  ○─────────────────────────────────────────────────                │
│  │ 28/11/2025 10:20:45 - Reprocessamento Manual                    │
│  │ Motor: Tesseract (tentativa anterior)                           │
│  │ Confiança: 78.2% | Tempo: 12.3s                                 │
│  │ Por: Admin (João Silva)                                         │
│  │ Motivo: "Melhorar precisão com motor Azure"                     │
│  │                                                                  │
│  ○─────────────────────────────────────────────────                │
│  │ 25/11/2025 09:15:30 - Processamento Inicial                     │
│  │ Motor: Tesseract                                                │
│  │ Confiança: 78.2% | Tempo: 12.3s                                 │
│  │ Por: Sistema (automático)                                       │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Estado: Processamento em Andamento

```
┌─────────────────────────────────────────────────────────────────────┐
│  Certidao-001.pdf                                                   │
│  Status: ⏳ Processando... (Página 2 de 3)                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Motor: Azure Computer Vision                                       │
│  Tempo Decorrido: 4.2s                                              │
│                                                                     │
│  Progresso: [████████████░░░░░░] 67%                               │
│                                                                     │
│  ┌───────────────────────────────────────────────────┐             │
│  │ ⏳ Processando página 2 de 3...                   │             │
│  │                                                   │             │
│  │ Página 1: ✓ Concluída (95.2% confiança)          │             │
│  │ Página 2: ⏳ Processando...                       │             │
│  │ Página 3: ○ Aguardando...                        │             │
│  └───────────────────────────────────────────────────┘             │
│                                                                     │
│  [× Cancelar Processamento]                                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Estado: Falha no Processamento

```
┌─────────────────────────────────────────────────────────────────────┐
│  Certidao-001.pdf                                                   │
│  Status: ✗ Falha no Processamento                                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────────────────────────────────────────┐             │
│  │ ✗ Erro: TIMEOUT                                   │             │
│  │                                                   │             │
│  │ Página 3 excedeu o limite de 30s                  │             │
│  │                                                   │             │
│  │ Motor: Tesseract                                  │             │
│  │ Tentativa: 2 de 5                                 │             │
│  │ Tempo Decorrido: 30.0s                            │             │
│  │ Data: 30/11/2025 14:42:10                         │             │
│  │                                                   │             │
│  │ Detalhes Técnicos:                                │             │
│  │ error_code: OCR_TIMEOUT                           │             │
│  │ page_number: 3                                    │             │
│  │ file_size: 2.4MB                                  │             │
│  └───────────────────────────────────────────────────┘             │
│                                                                     │
│  Páginas Processadas:                                               │
│  - Página 1: ✓ Concluída (95.2% confiança)                         │
│  - Página 2: ✓ Concluída (91.8% confiança)                         │
│  - Página 3: ✗ Falhou (timeout)                                    │
│                                                                     │
│  [↻ Reprocessar]  [⚙ Mudar Configuração]  [📝 Ver Log Completo]   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Configurar Motor OCR

### UC Relacionado
- **UC02:** Configurar Motor OCR
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > OCR > Motor                        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configuração do Motor OCR                              [× ]     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Configurações Globais                         │           │   │
│  │  │                                                 │           │   │
│  │  │ Estas configurações serão aplicadas a novos     │           │   │
│  │  │ documentos. Você pode definir configurações     │           │   │
│  │  │ específicas por tipo de documento abaixo.       │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Motor Padrão *                                                │   │
│  │  [Azure Computer Vision                             ▼]         │   │
│  │  ℹ️ Motor utilizado quando tipo não tem config específica      │   │
│  │                                                                 │   │
│  │  Idiomas Reconhecidos *                                        │   │
│  │  ☑ Português (pt-BR)                                           │   │
│  │  ☐ Inglês (en)                                                 │   │
│  │  ☐ Espanhol (es)                                               │   │
│  │                                                                 │   │
│  │  Qualidade de Imagem                                           │   │
│  │  ───────────────────                                           │   │
│  │                                                                 │   │
│  │  DPI Mínimo Aceito *                                           │   │
│  │  [300          ]                                               │   │
│  │  ℹ️ Documentos abaixo deste DPI receberão alerta               │   │
│  │                                                                 │   │
│  │  Processamento                                                 │   │
│  │  ─────────────                                                 │   │
│  │                                                                 │   │
│  │  Timeout por Página (segundos) *                               │   │
│  │  [30           ]                                               │   │
│  │                                                                 │   │
│  │  Número de Retentativas *                                      │   │
│  │  [3            ]                                               │   │
│  │  ℹ️ Tentativas antes de marcar como falha                      │   │
│  │                                                                 │   │
│  │  Workers Simultâneos *                                         │   │
│  │  [8            ]                                               │   │
│  │  ℹ️ Documentos processados em paralelo (max: 16)               │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Pré-Processamento de Imagem                [▼]  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Correção de Inclinação (Deskew)             │           │   │
│  │  │  ☑ Binarização (Preto e Branco)                │           │   │
│  │  │  ☑ Remoção de Ruído                            │           │   │
│  │  │  ☑ Normalização de Contraste                   │           │   │
│  │  │  ☐ Redimensionamento Automático                │           │   │
│  │  │                                                 │           │   │
│  │  │  Nível de Pré-Processamento:                   │           │   │
│  │  │  ○ Baixo   ◉ Médio   ○ Alto   ○ Máximo         │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configuração por Tipo de Documento         [▼]  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─ Certidão ────────────────────────────┐     │           │   │
│  │  │  │ Motor: [Azure Computer Vision    ▼]   │     │           │   │
│  │  │  │ Pré-Proc: [Alto                  ▼]   │     │           │   │
│  │  │  │ ☑ Habilitado                          │     │           │   │
│  │  │  └───────────────────────────────────────┘     │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─ Escritura ───────────────────────────┐     │           │   │
│  │  │  │ Motor: [Tesseract                ▼]   │     │           │   │
│  │  │  │ Pré-Proc: [Médio                 ▼]   │     │           │   │
│  │  │  │ ☑ Habilitado                          │     │           │   │
│  │  │  └───────────────────────────────────────┘     │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─ Protocolo ───────────────────────────┐     │           │   │
│  │  │  │ Motor: [Tesseract                ▼]   │     │           │   │
│  │  │  │ Pré-Proc: [Baixo                 ▼]   │     │           │   │
│  │  │  │ ☑ Habilitado                          │     │           │   │
│  │  │  └───────────────────────────────────────┘     │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─ Manuscrito ──────────────────────────┐     │           │   │
│  │  │  │ Motor: [Azure Computer Vision    ▼]   │     │           │   │
│  │  │  │ Pré-Proc: [Máximo                ▼]   │     │           │   │
│  │  │  │ ☑ Habilitado                          │     │           │   │
│  │  │  └───────────────────────────────────────┘     │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Credenciais de API                         [▼]  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Azure Computer Vision:                        │           │   │
│  │  │  API Key: [●●●●●●●●●●●●●●●●●●●●●●] [👁]       │           │   │
│  │  │  Endpoint: [https://eastus.api.cognitive...]   │           │   │
│  │  │  Status: ✓ Conectado                           │           │   │
│  │  │                                                 │           │   │
│  │  │  Tesseract:                                     │           │   │
│  │  │  Instalação Local                              │           │   │
│  │  │  Versão: 5.3.0                                 │           │   │
│  │  │  Status: ✓ Disponível                          │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │    [Cancelar]    [Testar Configuração]    [Salvar Alterações]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Salvando Configurações

```
┌─────────────────────────────────────────┐
│  ⏳ Salvando configurações...           │
│                                         │
│  Validando credenciais de API...        │
│  [████████████░░░░] 75%                 │
│                                         │
└─────────────────────────────────────────┘
```

### Estado: Erro de Validação

```
┌─────────────────────────────────────────────────────────────────┐
│  Configuração do Motor OCR                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────────────────────────────────┐           │
│  │ ✗ Erro de Validação                             │           │
│  │                                                 │           │
│  │ Não foi possível salvar as configurações:       │           │
│  │                                                 │           │
│  │ • API Key do Azure é inválida ou expirada       │           │
│  │ • Workers Simultâneos excede máximo (16)        │           │
│  │                                                 │           │
│  │ [Ver Detalhes]                                  │           │
│  └─────────────────────────────────────────────────┘           │
│                                                                 │
│  Motor Padrão *                                                │
│  [Azure Computer Vision                             ▼]         │
│                                                                 │
│  Workers Simultâneos *                                         │
│  [20           ] ✗ Máximo permitido: 16                        │
│                                                                 │
│  ┌─────────────────────────────────────────────────┐           │
│  │ Credenciais de API                         [▼]  │           │
│  ├─────────────────────────────────────────────────┤           │
│  │                                                 │           │
│  │  Azure Computer Vision:                        │           │
│  │  API Key: [●●●●●●●●●●●●●●●●●●●●●●] [👁]       │           │
│  │  Endpoint: [https://eastus.api.cognitive...]   │           │
│  │  Status: ✗ Falha na Autenticação               │           │
│  │          [Testar Conexão]                      │           │
│  │                                                 │           │
│  └─────────────────────────────────────────────────┘           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Monitor de Fila OCR

### UC Relacionado
- **UC03:** Monitorar Fila de OCR
- **Ator:** Sistema (automático), Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Processamento > OCR > Monitor de Fila              │
│                                                          [🔄 Atualizar] │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Fila de Processamento OCR                    Auto-refresh: ✓ 5s│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status Atual:                                                  │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │   │
│  │  │ AGUARDANDO   │  │ PROCESSANDO  │  │ WORKERS      │         │   │
│  │  │              │  │              │  │              │         │   │
│  │  │      23      │  │      4       │  │     4/8      │         │   │
│  │  │  documentos  │  │  ativos      │  │   ativos     │         │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘         │   │
│  │                                                                 │   │
│  │  Filtros:                                                       │   │
│  │  [Prioridade ▼]  [Status ▼]  [Motor ▼]  [____________] [🔍]   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Documentos na Fila                                              │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │ ID   │ Documento          │ Prior.│ Status    │ Motor │ Ações  │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4525 │ Certidao-005.pdf   │ 🔴    │ ⏳ Proc.  │ Azure │ [👁][×]│   │
│  │      │ Página 2/4         │ Alta  │ 2.5s      │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4524 │ Escritura-048.pdf  │ 🔴    │ ⏳ Proc.  │ Tess. │ [👁][×]│   │
│  │      │ Página 1/8         │ Alta  │ 1.2s      │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4523 │ Protocolo-200.pdf  │ 🔴    │ ⏳ Proc.  │ Azure │ [👁][×]│   │
│  │      │ Página 5/6         │ Alta  │ 5.8s      │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4522 │ Certidao-004.pdf   │ 🔴    │ ⏳ Proc.  │ Azure │ [👁][×]│   │
│  │      │ Página 1/2         │ Alta  │ 0.8s      │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4521 │ Certidao-003.pdf   │ 🔴    │ 📋 Fila   │ Azure │ [👁][×]│   │
│  │      │ 3 páginas          │ Alta  │ 0s        │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4520 │ Escritura-047.pdf  │ 🔴    │ 📋 Fila   │ Tess. │ [👁][×]│   │
│  │      │ 12 páginas         │ Alta  │ 0s        │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4519 │ Protocolo-199.pdf  │ 🟡    │ 📋 Fila   │ Tess. │ [👁][×]│   │
│  │      │ 1 página           │ Norm. │ 0s        │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4518 │ Certidao-002.pdf   │ 🟡    │ 📋 Fila   │ Azure │ [👁][×]│   │
│  │      │ 3 páginas          │ Norm. │ 0s        │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4517 │ Escritura-046.pdf  │ 🟡    │ 📋 Fila   │ Tess. │ [👁][×]│   │
│  │      │ 15 páginas         │ Norm. │ 0s        │       │        │   │
│  ├──────┼────────────────────┼───────┼───────────┼───────┼────────┤   │
│  │ 4516 │ Protocolo-198.pdf  │ 🟡    │ 📋 Fila   │ Tess. │ [👁][×]│   │
│  │      │ 2 páginas          │ Norm. │ 0s        │       │        │   │
│  │      │                    │       │           │       │        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  « [1] [2] [3] ... [10] »                                              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Estatísticas da Fila                                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Tempo Médio de Espera:        8.5s                             │   │
│  │  Tempo Médio de Processamento: 2.3s/página                      │   │
│  │  Taxa de Ocupação Workers:     50% (4/8)                        │   │
│  │  Throughput:                   245 páginas/hora                 │   │
│  │  Estimativa Conclusão Fila:    ~2 minutos                       │   │
│  │                                                                 │   │
│  │  [📊 Ver Métricas Detalhadas]                                   │   │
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
│ Monitor de Fila    [🔄]   │
│                           │
│ ┌───────────────────────┐ │
│ │ AGUARDANDO            │ │
│ │         23            │ │
│ │     documentos        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ PROCESSANDO           │ │
│ │          4            │ │
│ │       ativos          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ WORKERS               │ │
│ │         4/8           │ │
│ │       ativos          │ │
│ └───────────────────────┘ │
│                           │
│ Documentos:               │
│                           │
│ ┌───────────────────────┐ │
│ │ 🔴 Certidao-005.pdf   │ │
│ │ ⏳ Processando        │ │
│ │ Página 2/4 | Azure    │ │
│ │ [Ver] [Cancelar]      │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 🔴 Escritura-048.pdf  │ │
│ │ ⏳ Processando        │ │
│ │ Página 1/8 | Tess.    │ │
│ │ [Ver] [Cancelar]      │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
└───────────────────────────┘
```

### Estado: Fila Vazia

```
┌─────────────────────────────────┐
│                                 │
│      ✓ Fila Vazia               │
│                                 │
│   Nenhum documento aguardando   │
│   processamento OCR             │
│                                 │
│   [Ver Histórico]               │
│                                 │
└─────────────────────────────────┘
```

### Estado: Fila Bloqueada

```
┌─────────────────────────────────┐
│                                 │
│   ⚠ Fila Bloqueada              │
│                                 │
│   Workers travados detectados   │
│   há mais de 2 minutos          │
│                                 │
│   Documentos afetados: 4        │
│                                 │
│   [Reiniciar Workers]           │
│   [Ver Detalhes]                │
│                                 │
└─────────────────────────────────┘
```

---

## Modal 01 - Reprocessar OCR

### Relacionado a UC05

```
                ┌─────────────────────────────────────┐
                │ Reprocessar OCR               [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Documento: Certidao-001.pdf        │
                │  OCR Atual: Tesseract               │
                │  Confiança: 85%                     │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Configurações de         │    │
                │  │    Reprocessamento          │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motor OCR:                         │
                │  [Azure Computer Vision       ▼]    │
                │                                     │
                │  Idioma:                            │
                │  [Português (pt-BR)           ▼]    │
                │                                     │
                │  Pré-Processamento:                 │
                │  [Alto                        ▼]    │
                │                                     │
                │  Páginas:                           │
                │  ◉ Todas as páginas (3)             │
                │  ○ Apenas páginas específicas       │
                │    [___________________]            │
                │    Exemplo: 1,3-5,7                 │
                │                                     │
                │  Prioridade:                        │
                │  ○ Normal   ◉ Alta                  │
                │                                     │
                │  Motivo (opcional):                 │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Nota: O processamento    │    │
                │  │    atual será substituído   │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Reprocessar]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Enfileirando

```
                ┌─────────────────────────────────────┐
                │ Reprocessar OCR               [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⏳ Enfileirando documento...       │
                │                                     │
                │  Validando configurações...         │
                │  [████████████░░░░] 75%             │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Sucesso

```
                ┌─────────────────────────────────────┐
                │ Reprocessar OCR               [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Documento enfileirado com sucesso! │
                │                                     │
                │  Posição na fila: #3                │
                │  Estimativa: ~30 segundos           │
                │                                     │
                │  Você será notificado quando o      │
                │  processamento for concluído.       │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │   [Ver Fila]            [OK]        │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal 02 - Testar Configuração OCR

### Relacionado a UC02

```
                ┌─────────────────────────────────────┐
                │ Testar Configuração OCR       [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Envie um documento de teste para   │
                │  validar as configurações atuais.   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │                             │    │
                │  │   [📁]                      │    │
                │  │                             │    │
                │  │   Arraste um arquivo aqui   │    │
                │  │   ou clique para selecionar │    │
                │  │                             │    │
                │  │   PDF, JPG, PNG (max 10MB)  │    │
                │  │                             │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Configuração de Teste:             │
                │                                     │
                │  Motor: [Azure Computer Vision ▼]   │
                │  Idioma: [Português (pt-BR)    ▼]   │
                │  Pré-Proc: [Alto               ▼]   │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │        [Cancelar]    [Testar]       │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Testando

```
                ┌─────────────────────────────────────┐
                │ Testar Configuração OCR       [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Arquivo: teste-certidao.pdf        │
                │  Páginas: 2                         │
                │                                     │
                │  ⏳ Testando configuração...        │
                │                                     │
                │  Progresso: [████████░░] 80%        │
                │                                     │
                │  Página 1: ✓ Concluída (2.1s)      │
                │  Página 2: ⏳ Processando...        │
                │                                     │
                │  Motor: Azure Computer Vision       │
                │  Pré-Processamento: Alto            │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Resultado do Teste

```
                ┌─────────────────────────────────────┐
                │ Resultado do Teste            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✓ Teste Concluído com Sucesso      │
                │                                     │
                │  Arquivo: teste-certidao.pdf        │
                │  Páginas: 2                         │
                │  Tempo Total: 4.5s                  │
                │  Tempo Médio: 2.25s/página          │
                │  Confiança Média: 94.2%             │
                │                                     │
                │  Resultados por Página:             │
                │  ┌─────────────────────────────┐    │
                │  │ Pág. │ Tempo │ Conf.  │ Pal. │    │
                │  ├──────┼───────┼────────┼──────┤    │
                │  │  1   │ 2.1s  │ 95.8%  │  312 │    │
                │  │  2   │ 2.4s  │ 92.6%  │  289 │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motor: Azure Computer Vision       │
                │  Pré-Processamento: Alto            │
                │                                     │
                │  [Ver Texto Extraído]               │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │      [Fechar]    [Salvar Config]    │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Teste com Falha

```
                ┌─────────────────────────────────────┐
                │ Resultado do Teste            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✗ Teste Falhou                     │
                │                                     │
                │  Arquivo: teste-certidao.pdf        │
                │  Erro: AUTHENTICATION_FAILED        │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes do Erro:           │    │
                │  │                             │    │
                │  │ API Key do Azure é inválida │    │
                │  │ ou expirou.                 │    │
                │  │                             │    │
                │  │ Código: 401 Unauthorized    │    │
                │  │ Motor: Azure CV             │    │
                │  │ Timestamp: 14:52:30         │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Sugestões:                         │
                │  • Verifique a API Key              │
                │  • Verifique o endpoint             │
                │  • Verifique a região               │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Verificar Config]    [Fechar]     │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal 03 - Confirmação de Cancelamento

### Cancelar Processamento em Andamento

```
                ┌─────────────────────────────────────┐
                │ Cancelar Processamento        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja cancelar o  │
                │  processamento OCR?                 │
                │                                     │
                │  Documento: Certidao-005.pdf        │
                │  Status: Página 2 de 4              │
                │  Tempo Decorrido: 2.5s              │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Páginas já processadas      │    │
                │  │ serão perdidas.             │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motivo (opcional):                 │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Continuar]    [Sim, Cancelar]  │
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
│                                  │ ✓ Processado!  │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ OCR Concluído! │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - OCR Concluído:
┌─────────────────────────────────┐
│ ✓ OCR concluído com sucesso     │
│   Certidao-001.pdf (92.5%)      │
│ [×]                             │
└─────────────────────────────────┘

Erro - Falha no OCR:
┌─────────────────────────────────┐
│ ✗ Falha no processamento OCR    │
│   Protocolo-123.pdf (TIMEOUT)   │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Baixa Confiança:
┌─────────────────────────────────┐
│ ⚠ OCR com baixa confiança       │
│   Escritura-048.pdf (62.3%)     │
│ [×]                             │
└─────────────────────────────────┘

Informação - Enfileirado:
┌─────────────────────────────────┐
│ ℹ️ Documento enfileirado para OCR│
│   Posição: #5 (est. 45s)        │
│ [×]                             │
└─────────────────────────────────┘

Processando:
┌─────────────────────────────────┐
│ ⏳ Processando OCR...            │
│   Página 2 de 5                 │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Indicador de Status OCR

```
┌─────────────────────────────────┐
│ ✓ Concluído      (Verde)        │
│ ⏳ Processando    (Azul)         │
│ 📋 Na Fila       (Cinza)        │
│ ✗ Falhou         (Vermelho)     │
│ 🔄 Reprocessando (Laranja)      │
└─────────────────────────────────┘
```

### Barra de Confiança

```
Alta (>90%):    [████████████████████] 95.2% ✓
Média (70-90%): [██████████████░░░░░░] 85.5%
Baixa (<70%):   [██████░░░░░░░░░░░░░░] 62.3% ⚠
```

### Card de Métrica

```
┌──────────────────┐
│  CONCLUÍDOS      │
│                  │
│      1.234       │
│       hoje       │
│                  │
│  Taxa: 99.1% ✓   │
│  [Ver Detalhes]  │
└──────────────────┘
```

### Timeline de Processamento

```
  ●─────────────────────────────────────
  │ 14:35:22 - Concluído
  │ Motor: Azure | Conf: 92.5%
  │
  ○─────────────────────────────────────
  │ 14:35:15 - Pré-processamento
  │ Deskew, Binarização
  │
  ○─────────────────────────────────────
  │ 14:35:10 - Enfileirado
  │ Prioridade: Normal
```

### Progress Indicator - Multi-Página

```
┌───────────────────────────────────────┐
│ Processando: Página 3 de 5            │
│                                       │
│ [████████████████░░░░░░] 60%          │
│                                       │
│ ✓ Página 1  ✓ Página 2  ⏳ Página 3  │
│ ○ Página 4  ○ Página 5                │
│                                       │
│ Tempo: 6.2s | Est. Restante: 4.1s     │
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

### Adaptação de Layout - Dashboard OCR

#### Desktop (3 colunas)
```
┌──────────┬──────────┬──────────┐
│  FILA    │  PROC.   │  CONCL.  │
├──────────┼──────────┼──────────┤
│  FALHAS  │  TEMPO   │  TAXA    │
└──────────┴──────────┴──────────┘
```

#### Tablet (2 colunas)
```
┌──────────┬──────────┐
│  FILA    │  PROC.   │
├──────────┼──────────┤
│  CONCL.  │  FALHAS  │
├──────────┼──────────┤
│  TEMPO   │  TAXA    │
└──────────┴──────────┘
```

#### Mobile (1 coluna)
```
┌──────────┐
│  FILA    │
├──────────┤
│  PROC.   │
├──────────┤
│  CONCL.  │
├──────────┤
│  FALHAS  │
└──────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação
Esc       : Fecha modal
Setas     : Navega em dropdowns
Space     : Marca checkbox
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque azul)
Botão com foco:  [█ Reprocessar █] (outline)
```

### Labels ARIA

```
[🔄 Atualizar]
aria-label="Atualizar dados da fila de OCR"

[👁]
aria-label="Visualizar detalhes do documento"

[↻]
aria-label="Reprocessar OCR do documento"
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React ou Angular
- **UI Library:** Material-UI ou Ant Design
- **Ícones:** Material Icons
- **Gráficos:** Chart.js (para métricas)
- **WebSockets:** Para atualização em tempo real da fila

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Processando: Azul (#2196f3)
  - Aguardando: Cinza (#9e9e9e)
- **Tipografia:** Roboto ou Inter
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Auto-refresh do dashboard (configurável)
- [ ] Notificações push quando OCR completa
- [ ] Indicadores de progresso em tempo real
- [ ] Logs detalhados de erro
- [ ] Confirmação para cancelamento de processamento
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] WebSockets para atualização em tempo real
- [ ] Cache de configurações

### Integração Backend
- **API Endpoints:**
  - `GET /api/ocr/dashboard` - Dados do dashboard
  - `GET /api/ocr/queue` - Lista de fila
  - `GET /api/ocr/document/{id}` - Detalhes do documento
  - `POST /api/ocr/reprocess` - Reprocessar documento
  - `PUT /api/ocr/config` - Salvar configurações
  - `POST /api/ocr/test` - Testar configuração
  - `DELETE /api/ocr/cancel/{id}` - Cancelar processamento

- **WebSocket:**
  - `ws://api/ocr/realtime` - Updates em tempo real

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
