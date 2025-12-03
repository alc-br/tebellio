# Wireframes - RF011

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF011 - Upload de Arquivo Individual]
**UC Relacionado:** [UC-RF011]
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
📁 Pasta/Arquivo
📤 Upload
📷 Camera
🖨  Scanner
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Área de Upload]
         │
         ├─→ [Selecionar Arquivo] ──→ [Tela 02 - Upload em Progresso]
         │                                        │
         │                                        ├─→ [Cancelar] ──→ [Tela 01]
         │                                        │
         │                                        └─→ [Upload Completo] ──→ [Tela 03 - Preview e Validação]
         │                                                                            │
         │                                                                            ├─→ [Confirmar] ──→ [Tela 04 - Processamento]
         │                                                                            │
         │                                                                            └─→ [Substituir] ──→ [Tela 01]
         │
         └─→ [Substituir Arquivo Existente] ──→ [Tela 05 - Substituição de Arquivo]
```

---

## Tela 01 - Área de Upload (Estado Inicial)

### UC Relacionado
- **UC01:** Fazer Upload de Arquivo
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Captura > Upload de Documento                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload de Arquivo Individual                                    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │                        📤                               │   │   │
│  │  │                                                         │   │   │
│  │  │         Arraste arquivos aqui ou clique                │   │   │
│  │  │            para selecionar do computador               │   │   │
│  │  │                                                         │   │   │
│  │  │              [📁 Selecionar Arquivo]                   │   │   │
│  │  │                                                         │   │   │
│  │  │  ────────────────────  ou  ─────────────────────       │   │   │
│  │  │                                                         │   │   │
│  │  │         [📷 Capturar da Câmera]                        │   │   │
│  │  │         [🖨 Digitalizar do Scanner]                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Formatos Aceitos                                     │   │   │
│  │  │                                                         │   │   │
│  │  │  • PDF - Documentos (application/pdf)                  │   │   │
│  │  │  • TIFF - Digitalizações (image/tiff)                  │   │   │
│  │  │  • JPEG - Fotos (image/jpeg)                           │   │   │
│  │  │  • PNG - Imagens (image/png)                           │   │   │
│  │  │                                                         │   │   │
│  │  │  Tamanho Máximo: 50 MB por arquivo                     │   │   │
│  │  │  Resolução Recomendada: 300 DPI                        │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📋 Histórico de Uploads Recentes                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ✓  Certidao_Nascimento.pdf        Hoje, 10:30        │   │   │
│  │  │     2.4 MB | 3 páginas | Processado                   │   │   │
│  │  │                                                         │   │   │
│  │  │  ✓  Escritura_Imovel_001.pdf       Hoje, 09:15        │   │   │
│  │  │     5.8 MB | 12 páginas | Processado                  │   │   │
│  │  │                                                         │   │   │
│  │  │  ✓  Foto_Documento_Scan.tiff       Ontem, 16:45       │   │   │
│  │  │     12.3 MB | 1 página | Processado                   │   │   │
│  │  │                                                         │   │   │
│  │  │  [Ver Todos os Uploads]                               │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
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
│ Upload de Documento       │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │        📤             │ │
│ │                       │ │
│ │  Arraste ou clique    │ │
│ │                       │ │
│ │ [Selecionar Arquivo]  │ │
│ │                       │ │
│ │  ──────  ou  ──────   │ │
│ │                       │ │
│ │ [📷 Câmera]           │ │
│ │ [🖨 Scanner]          │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ ℹ️ Formatos              │
│ PDF, TIFF, JPEG, PNG     │
│ Máx: 50 MB               │
│ Resolução: 300 DPI       │
│                           │
│ ┌───────────────────────┐ │
│ │ 📋 Recentes           │ │
│ ├───────────────────────┤ │
│ │ ✓ Certidao.pdf        │ │
│ │   2.4 MB | 10:30      │ │
│ │                       │ │
│ │ ✓ Escritura.pdf       │ │
│ │   5.8 MB | 09:15      │ │
│ │                       │ │
│ │ [Ver Todos]           │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Drag Over (Arquivo sendo arrastado)
```
┌─────────────────────────────────────────┐
│  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓  │
│  ┃                                 ┃  │
│  ┃           📤                    ┃  │
│  ┃                                 ┃  │
│  ┃      Solte o arquivo aqui       ┃  │
│  ┃                                 ┃  │
│  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛  │
│                                         │
│  (Borda destacada em azul)              │
└─────────────────────────────────────────┘
```

#### Estado: Vazio (Sem histórico)
```
┌─────────────────────────────────────────┐
│  ┌─────────────────────────────────┐   │
│  │ 📋 Histórico de Uploads         │   │
│  ├─────────────────────────────────┤   │
│  │                                 │   │
│  │         📭                      │   │
│  │   Nenhum upload realizado ainda │   │
│  │                                 │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

---

## Tela 02 - Upload em Progresso

### UC Relacionado
- **UC01:** Fazer Upload de Arquivo
- **UC05:** Cancelar Upload
- **Ator:** Operador/Escrevente e Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Captura > Upload de Documento > Enviando           │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload em Andamento                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Arquivo: Certidao_Nascimento_2025.pdf                   │   │   │
│  │  │ Tamanho: 2.4 MB                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Enviando...                                           │   │   │
│  │  │                                                         │   │   │
│  │  │  [████████████████████████████░░░░░░░░] 75%            │   │   │
│  │  │                                                         │   │   │
│  │  │  1.8 MB de 2.4 MB enviados                             │   │   │
│  │  │  Velocidade: 512 KB/s                                  │   │   │
│  │  │  Tempo estimado: 2 segundos                            │   │   │
│  │  │                                                         │   │   │
│  │  │                      [× Cancelar Upload]               │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ O que está acontecendo?                              │   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Arquivo selecionado                                 │   │   │
│  │  │  ✓ Validação de formato concluída                      │   │   │
│  │  │  ⏳ Enviando arquivo para o servidor...                │   │   │
│  │  │  ○ Validação de integridade pendente                   │   │   │
│  │  │  ○ Processamento pendente                              │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Iniciando Upload
```
┌─────────────────────────────────────────┐
│  Arquivo: Certidao_Nascimento_2025.pdf  │
│  Tamanho: 2.4 MB                        │
│  ────────────────────────────────────   │
│                                         │
│  Preparando upload...                   │
│                                         │
│  [░░░░░░░░░░░░░░░░░░░░░░░░] 0%         │
│                                         │
│  Aguarde...                             │
│                                         │
│              [× Cancelar]               │
└─────────────────────────────────────────┘
```

#### Estado: Upload Interrompido (Conexão Perdida)
```
┌─────────────────────────────────────────┐
│  ⚠️ Conexão Interrompida                │
│  ────────────────────────────────────   │
│                                         │
│  [████████████░░░░░░░░░░░░] 45%        │
│                                         │
│  A conexão com o servidor foi perdida.  │
│                                         │
│  Tentando reconectar...                 │
│  Tentativa 2 de 5                       │
│                                         │
│  [Retomar]  [Cancelar]                  │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Preview e Validação

### UC Relacionado
- **UC02:** Validar Arquivo Enviado
- **Ator:** Sistema (com interação do usuário)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Captura > Upload de Documento > Validação          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload Concluído - Validação                                    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌──────────────────────┐  ┌──────────────────────────────────┐│   │
│  │  │                      │  │ Certidao_Nascimento_2025.pdf     ││   │
│  │  │                      │  │                                  ││   │
│  │  │    [PREVIEW DO      │  │ ✓ Upload Completo                ││   │
│  │  │     DOCUMENTO]       │  │                                  ││   │
│  │  │                      │  │ Informações do Arquivo:          ││   │
│  │  │   (Thumbnail da      │  │ ──────────────────────────       ││   │
│  │  │   primeira página)   │  │ Tamanho: 2.4 MB                  ││   │
│  │  │                      │  │ Formato: PDF                     ││   │
│  │  │                      │  │ Páginas: 3                       ││   │
│  │  │                      │  │ Resolução: 300 DPI               ││   │
│  │  │     [🔍 Ampliar]     │  │ Hash SHA-256: abc123def...       ││   │
│  │  │                      │  │                                  ││   │
│  │  │  Página 1 de 3       │  │ Validações:                      ││   │
│  │  │  [◄] [►]            │  │ ──────────                       ││   │
│  │  │                      │  │ ✓ Formato válido (PDF)           ││   │
│  │  └──────────────────────┘  │ ✓ Integridade verificada         ││   │
│  │                             │ ✓ Nenhum vírus detectado         ││   │
│  │                             │ ✓ Tamanho dentro do limite       ││   │
│  │                             │ ✓ Resolução adequada (300 DPI)   ││   │
│  │                             │                                  ││   │
│  │                             └──────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────────┐│   │
│  │  │ ✓ Validação Concluída com Sucesso                          ││   │
│  │  │                                                             ││   │
│  │  │ O arquivo está pronto para ser processado e armazenado.    ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────────┐│   │
│  │  │ Metadados Extraídos (EXIF):                                ││   │
│  │  │                                                             ││   │
│  │  │ • Data de Criação: 2025-12-01 08:30:15                     ││   │
│  │  │ • Software Criador: Adobe Acrobat DC                       ││   │
│  │  │ • Autor: Sistema Cartorário                                ││   │
│  │  │ • Versão PDF: 1.7                                          ││   │
│  │  └─────────────────────────────────────────────────────────────┘│   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Substituir Arquivo]        [Cancelar]    [Confirmar Upload]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Validação em Andamento
```
┌─────────────────────────────────────────┐
│  Validando arquivo...                   │
│  ────────────────────────────────────   │
│                                         │
│  ✓ Verificando formato                  │
│  ⏳ Calculando hash SHA-256...          │
│  ○ Verificando integridade              │
│  ○ Escaneando vírus                     │
│  ○ Analisando qualidade                 │
│                                         │
│  [████████░░░░░░░░░░░░] 40%            │
│                                         │
│  Aguarde...                             │
└─────────────────────────────────────────┘
```

#### Estado: Validação com Avisos
```
┌─────────────────────────────────────────┐
│  ⚠️ Validação Concluída com Avisos      │
│  ────────────────────────────────────   │
│                                         │
│  Validações:                            │
│  ✓ Formato válido (PDF)                 │
│  ✓ Integridade verificada               │
│  ✓ Nenhum vírus detectado               │
│  ✓ Tamanho dentro do limite             │
│  ⚠️ Resolução baixa detectada (150 DPI) │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ ⚠️ Atenção                       │   │
│  │                                 │   │
│  │ A resolução do documento está   │   │
│  │ abaixo do recomendado (300 DPI).│   │
│  │                                 │   │
│  │ Pode afetar a legibilidade.     │   │
│  │                                 │   │
│  │ Deseja continuar mesmo assim?   │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Substituir]  [Cancelar]  [Continuar] │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Validação com Erro
```
┌─────────────────────────────────────────┐
│  ✗ Falha na Validação                   │
│  ────────────────────────────────────   │
│                                         │
│  Validações:                            │
│  ✓ Formato válido (PDF)                 │
│  ✗ Arquivo corrompido                   │
│  - Verificações restantes canceladas    │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ ✗ Erro Crítico                   │   │
│  │                                 │   │
│  │ O arquivo está corrompido e não │   │
│  │ pode ser processado.            │   │
│  │                                 │   │
│  │ Por favor, verifique o arquivo  │   │
│  │ original e tente novamente.     │   │
│  │                                 │   │
│  │ Código de erro: INTEGRITY_FAIL  │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Tentar Outro Arquivo]  [Voltar]      │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Processamento e Armazenamento

### UC Relacionado
- **UC03:** Processar Arquivo
- **Ator:** Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Captura > Upload de Documento > Processando        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Processando Documento                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Certidao_Nascimento_2025.pdf                            │   │   │
│  │  │ 2.4 MB | 3 páginas | PDF                                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Pipeline de Processamento:                            │   │   │
│  │  │                                                         │   │   │
│  │  │  [✓ Upload]→[✓ Validação]→[⏳ Processamento]→[○ Armazenamento]→[○ Indexação]→[○ OCR]
│  │  │                                                         │   │   │
│  │  │  ─────────────────────────────────────────────────     │   │   │
│  │  │                                                         │   │   │
│  │  │  Progresso Geral:                                      │   │   │
│  │  │  [████████████████████░░░░░░░░░░] 65%                 │   │   │
│  │  │                                                         │   │   │
│  │  │  Etapa Atual: Gerando thumbnail e extraindo metadados │   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Recebido no servidor                                │   │   │
│  │  │  ✓ Validação concluída                                 │   │   │
│  │  │  ✓ Thumbnail gerado                                    │   │   │
│  │  │  ⏳ Extraindo metadados EXIF...                        │   │   │
│  │  │  ○ Convertendo para formato padrão                     │   │   │
│  │  │  ○ Armazenando no storage                              │   │   │
│  │  │  ○ Indexando para busca                                │   │   │
│  │  │  ○ Enfileirando para OCR                               │   │   │
│  │  │                                                         │   │   │
│  │  │  Tempo estimado: 15 segundos                           │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Processamento em Segundo Plano                       │   │   │
│  │  │                                                         │   │   │
│  │  │ Você pode fechar esta janela. O processamento          │   │   │
│  │  │ continuará em segundo plano e você será notificado     │   │   │
│  │  │ quando concluído.                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Fechar e Continuar em Background]                   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Processamento Concluído
```
┌─────────────────────────────────────────┐
│  ✓ Processamento Concluído              │
│  ────────────────────────────────────   │
│                                         │
│  Certidao_Nascimento_2025.pdf           │
│  ID do Documento: DOC-2025-001234       │
│                                         │
│  [✓ Upload]→[✓ Validação]→[✓ Processamento]→[✓ Armazenamento]→[✓ Indexação]→[⏳ OCR]
│                                         │
│  [██████████████████████████████] 100%  │
│                                         │
│  ✓ Arquivo armazenado com sucesso       │
│  ✓ Metadados extraídos                  │
│  ✓ Thumbnail gerado                     │
│  ✓ Indexado para busca                  │
│  ⏳ OCR em andamento (background)       │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ Armazenamento:                  │   │
│  │                                 │   │
│  │ Local: Hot Storage (SSD)        │   │
│  │ Caminho: /2025/12/ab/cd/        │   │
│  │         DOC-2025-001234/        │   │
│  │ Hash: abc123def456...           │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Ver Documento]  [Novo Upload]  [OK]  │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro no Processamento
```
┌─────────────────────────────────────────┐
│  ✗ Erro no Processamento                │
│  ────────────────────────────────────   │
│                                         │
│  Certidao_Nascimento_2025.pdf           │
│                                         │
│  [✓ Upload]→[✓ Validação]→[✗ Processamento]
│                                         │
│  [████████████████░░░░░░] 60%          │
│                                         │
│  ✓ Recebido no servidor                 │
│  ✓ Validação concluída                  │
│  ✓ Thumbnail gerado                     │
│  ✗ Falha ao extrair metadados           │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ ✗ Erro Técnico                   │   │
│  │                                 │   │
│  │ Não foi possível processar o    │   │
│  │ arquivo devido a um erro        │   │
│  │ interno.                        │   │
│  │                                 │   │
│  │ Erro: METADATA_EXTRACTION_FAIL  │   │
│  │ Código: ERR_PROC_003            │   │
│  │                                 │   │
│  │ O arquivo foi salvo e pode ser  │   │
│  │ reprocessado posteriormente.    │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Tentar Novamente]  [Reportar Erro]   │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 05 - Substituição de Arquivo

### UC Relacionado
- **UC04:** Substituir Arquivo
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > DOC-2025-001234 > Substituir Arquivo  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Substituir Arquivo do Documento                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Atenção: Substituição de Arquivo                            │   │
│  │                                                                 │   │
│  │  Documento: DOC-2025-001234                                     │   │
│  │  Tipo: Certidão de Nascimento - Pasta                           │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Arquivo Atual                                            │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ┌────────────┐  Certidao_Nascimento_2025.pdf           │  │   │
│  │  │  │            │                                          │  │   │
│  │  │  │ [PREVIEW]  │  Versão: v2 (Atual)                     │  │   │
│  │  │  │            │  Tamanho: 2.4 MB                         │  │   │
│  │  │  │            │  Páginas: 3                              │  │   │
│  │  │  │            │  Upload: 01/12/2025 10:30               │  │   │
│  │  │  └────────────┘  Usuário: João Silva                    │  │   │
│  │  │                                                          │  │   │
│  │  │  [🔍 Visualizar]  [📥 Baixar]                           │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Histórico de Versões                                     │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  v2 (Atual) - Certidao_Nascimento_2025.pdf              │  │   │
│  │  │  01/12/2025 10:30 | João Silva | 2.4 MB                 │  │   │
│  │  │  Motivo: Correção de dados cadastrais                   │  │   │
│  │  │                                                          │  │   │
│  │  │  v1 - Certidao_Original.pdf                             │  │   │
│  │  │  28/11/2025 14:15 | Maria Santos | 2.2 MB               │  │   │
│  │  │  [Visualizar v1]  [Baixar v1]                           │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ Regras de Substituição                                │  │   │
│  │  │                                                          │  │   │
│  │  │  Status do Documento: Documento de Pasta                │  │   │
│  │  │  Substituição: ✓ Permitida                              │  │   │
│  │  │                                                          │  │   │
│  │  │  ℹ️ Documentos de pasta permitem substituição livre.    │  │   │
│  │  │  O arquivo anterior será mantido como versão histórica. │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Novo Arquivo                                             │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │         📤                                               │  │   │
│  │  │                                                          │  │   │
│  │  │   Arraste o novo arquivo aqui ou clique                 │  │   │
│  │  │                                                          │  │   │
│  │  │         [📁 Selecionar Novo Arquivo]                    │  │   │
│  │  │                                                          │  │   │
│  │  │   Formatos: PDF, TIFF, JPG, PNG                         │  │   │
│  │  │   Tamanho máximo: 50MB                                  │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Motivo da Substituição (Obrigatório):                         │   │
│  │  [_________________________________________________________]    │   │
│  │  [_________________________________________________________]    │   │
│  │  0 / 200 caracteres                                            │   │
│  │                                                                 │   │
│  │  Opções:                                                        │   │
│  │  ☑ Notificar equipe sobre a alteração                          │   │
│  │  ☐ Manter versões anteriores disponíveis                       │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]                    [Substituir Arquivo]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Documento Bloqueado para Substituição
```
┌─────────────────────────────────────────┐
│  Substituir Arquivo do Documento        │
│  ────────────────────────────────────   │
│                                         │
│  Documento: DOC-2025-005678             │
│  Tipo: Ato de Livro - Escritura        │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ ✗ Substituição Bloqueada         │   │
│  │                                 │   │
│  │ Status do Documento: Assinado   │   │
│  │ Substituição: ✗ Não Permitida   │   │
│  │                                 │   │
│  │ ⚠️ Este documento já foi        │   │
│  │ assinado e não pode ter o       │   │
│  │ arquivo substituído.            │   │
│  │                                 │   │
│  │ Para fazer alterações, será     │   │
│  │ necessário criar uma retificação│   │
│  │ ou averbação conforme as regras │   │
│  │ do cartório.                    │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Ver Documento]  [Voltar]              │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Substituição Restrita
```
┌─────────────────────────────────────────┐
│  Substituir Arquivo do Documento        │
│  ────────────────────────────────────   │
│                                         │
│  Documento: DOC-2025-003456             │
│  Tipo: Ato de Livro - Nascimento       │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │ ⚠️ Substituição Restrita         │   │
│  │                                 │   │
│  │ Status: Aguardando Assinatura   │   │
│  │ Substituição: Permitida (Restrito)│   │
│  │                                 │   │
│  │ ⚠️ Este ato ainda não foi       │   │
│  │ assinado. Você pode substituir  │   │
│  │ o arquivo, mas apenas ANTES da  │   │
│  │ assinatura.                     │   │
│  │                                 │   │
│  │ Após assinatura, substituições  │   │
│  │ não serão permitidas.           │   │
│  │                                 │   │
│  │ Deseja continuar?               │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [Cancelar]  [Sim, Substituir]          │
│                                         │
└─────────────────────────────────────────┘
```

---

## Modal - Confirmação de Substituição

### Confirmação Antes de Substituir

```
                ┌─────────────────────────────────────┐
                │ Confirmar Substituição        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Você está prestes a substituir:    │
                │                                     │
                │  Documento: DOC-2025-001234         │
                │  Arquivo Atual:                     │
                │  Certidao_Nascimento_2025.pdf       │
                │  Versão: v2                         │
                │                                     │
                │  Novo Arquivo:                      │
                │  Certidao_Corrigida_2025.pdf        │
                │  Tamanho: 2.6 MB                    │
                │                                     │
                │  Motivo:                            │
                │  "Correção de dados cadastrais"     │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ O arquivo anterior será   │    │
                │  │ mantido como versão v2      │    │
                │  │ (histórico). A nova versão  │    │
                │  │ será v3.                    │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Confirmar]       │
                │                                     │
                └─────────────────────────────────────┘
```

### Substituição Concluída

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Arquivo substituído com sucesso!   │
                │                                     │
                │  Documento: DOC-2025-001234         │
                │  Nova Versão: v3                    │
                │  Arquivo: Certidao_Corrigida_2025.pdf│
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ✓ Arquivo validado          │    │
                │  │ ✓ Versão anterior preservada│    │
                │  │ ✓ Equipe notificada         │    │
                │  │ ✓ Log registrado            │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Documento]         [OK]       │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Cancelamento de Upload

### Confirmação de Cancelamento

```
                ┌─────────────────────────────────────┐
                │ Cancelar Upload?              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Upload em Andamento             │
                │                                     │
                │  Arquivo: Certidao_Nascimento.pdf   │
                │  Progresso: 45% (1.1 MB de 2.4 MB)  │
                │                                     │
                │  Tem certeza que deseja cancelar    │
                │  este upload?                       │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Os dados enviados serão   │    │
                │  │ descartados e você precisará│    │
                │  │ começar novamente.          │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Continuar Upload]  [Sim, Cancelar]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erros de Validação

### Formato Inválido

```
                ┌─────────────────────────────────────┐
                │ Formato Não Suportado         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  O arquivo selecionado não é        │
                │  compatível com o sistema.          │
                │                                     │
                │  Arquivo: documento.docx            │
                │  Formato Detectado: Word Document   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ Formatos Aceitos:        │    │
                │  │                             │    │
                │  │ • PDF (.pdf)                │    │
                │  │ • TIFF (.tif, .tiff)        │    │
                │  │ • JPEG (.jpg, .jpeg)        │    │
                │  │ • PNG (.png)                │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │        [Selecionar Outro Arquivo]   │
                │                                     │
                └─────────────────────────────────────┘
```

### Arquivo Muito Grande

```
                ┌─────────────────────────────────────┐
                │ Tamanho Excede Limite         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  O arquivo é muito grande para      │
                │  ser enviado.                       │
                │                                     │
                │  Arquivo: scan_documento_hq.pdf     │
                │  Tamanho: 75.3 MB                   │
                │  Limite: 50 MB                      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ 💡 Sugestões:                │    │
                │  │                             │    │
                │  │ • Comprima o arquivo PDF    │    │
                │  │ • Reduza a resolução        │    │
                │  │ • Divida em múltiplos arquivos│   │
                │  │ • Entre em contato com TI   │    │
                │  │   para ajustes no limite    │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │        [Selecionar Outro Arquivo]   │
                │                                     │
                └─────────────────────────────────────┘
```

### Vírus Detectado

```
                ┌─────────────────────────────────────┐
                │ Ameaça Detectada              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ⚠️                        │
                │                                     │
                │  ATENÇÃO: Possível Ameaça de        │
                │  Segurança Detectada                │
                │                                     │
                │  Arquivo: documento_anexo.pdf       │
                │  Ameaça: Trojan.Generic.Malware     │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ✗ O arquivo foi bloqueado   │    │
                │  │ por segurança.              │    │
                │  │                             │    │
                │  │ Este incidente foi registrado│   │
                │  │ e a equipe de segurança     │    │
                │  │ será notificada.            │    │
                │  │                             │    │
                │  │ Não tente enviar este       │    │
                │  │ arquivo novamente.          │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  ID do Incidente: SEC-2025-0042     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │        [Entendi]   [Reportar Falso Positivo]│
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
│                                  │ ✓ Upload       │ │
│                                  │   concluído!   │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Upload         │ │
│ │    concluído!     │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Upload Concluído:
┌─────────────────────────────┐
│ ✓ Upload concluído!         │
│   Processando documento...  │
│ [×]                         │
└─────────────────────────────┘

Sucesso - Processamento Concluído:
┌─────────────────────────────┐
│ ✓ Documento processado      │
│   DOC-2025-001234           │
│ [×]                         │
└─────────────────────────────┘

Aviso - Resolução Baixa:
┌─────────────────────────────┐
│ ⚠ Resolução abaixo de 300 DPI│
│   Pode afetar legibilidade  │
│ [×]                         │
└─────────────────────────────┘

Erro - Upload Falhou:
┌─────────────────────────────┐
│ ✗ Falha no upload           │
│   Tente novamente           │
│ [×]                         │
└─────────────────────────────┘

Info - Upload em Background:
┌─────────────────────────────┐
│ ℹ️ Upload em andamento       │
│   Você será notificado      │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Área de Drag-and-Drop

```
Estado Padrão:
┌─────────────────────────────────────┐
│                                     │
│            📤                       │
│                                     │
│   Arraste arquivos aqui ou clique   │
│                                     │
│      [Selecionar Arquivo]           │
│                                     │
└─────────────────────────────────────┘

Estado Hover (Arquivo sobre área):
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                                 ┃
┃            📤                   ┃
┃                                 ┃
┃    Solte o arquivo aqui         ┃
┃                                 ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Estado Erro (Arquivo inválido):
┌─────────────────────────────────────┐
│                                     │
│            ✗                        │
│                                     │
│   Formato não suportado             │
│   Use PDF, TIFF, JPEG ou PNG        │
│                                     │
│      [Tentar Outro Arquivo]         │
│                                     │
└─────────────────────────────────────┘
```

### Barra de Progresso de Upload

```
Iniciando:
[░░░░░░░░░░░░░░░░░░░░░░░░] 0%
Preparando...

Progresso:
[████████████░░░░░░░░░░░░] 45%
1.1 MB de 2.4 MB | 512 KB/s | 2s restantes

Concluído:
[████████████████████████] 100%
Upload completo! Processando...
```

### Card de Arquivo no Histórico

```
┌─────────────────────────────────────┐
│ ✓  Certidao_Nascimento_2025.pdf     │
│                                     │
│    Hoje, 10:30 | João Silva         │
│    2.4 MB | 3 páginas | PDF         │
│    Status: Processado               │
│                                     │
│    [Visualizar] [Baixar] [Detalhes] │
└─────────────────────────────────────┘
```

### Preview de Documento

```
┌──────────────────────┐
│                      │
│                      │
│    [THUMBNAIL DA     │
│     PRIMEIRA         │
│     PÁGINA DO        │
│     DOCUMENTO]       │
│                      │
│                      │
│                      │
│                      │
│                      │
│    [🔍 Ampliar]      │
│                      │
│  Página 1 de 3       │
│  [◄] [►]             │
│                      │
└──────────────────────┘
```

### Indicador de Pipeline de Processamento

```
Desktop - Horizontal:
[✓ Upload] → [✓ Validação] → [⏳ Processamento] → [○ Armazenamento] → [○ Indexação] → [○ OCR]

Mobile - Vertical:
┌─────────────────┐
│ ✓ Upload        │
│ ↓               │
│ ✓ Validação     │
│ ↓               │
│ ⏳ Processamento│
│ ↓               │
│ ○ Armazenamento │
│ ↓               │
│ ○ Indexação     │
│ ↓               │
│ ○ OCR           │
└─────────────────┘
```

### Lista de Validações

```
┌─────────────────────────────────────┐
│ Validações:                         │
│ ─────────────                       │
│                                     │
│ ✓ Formato válido (PDF)              │
│ ✓ Integridade verificada            │
│ ✓ Nenhum vírus detectado            │
│ ✓ Tamanho dentro do limite (2.4 MB) │
│ ⚠️ Resolução baixa (150 DPI)        │
│ ✓ Hash SHA-256 calculado            │
│                                     │
└─────────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação da Área de Upload

#### Desktop
```
┌───────────────────────────────────────┐
│                                       │
│              📤                       │
│                                       │
│    Arraste arquivos aqui ou clique    │
│                                       │
│        [Selecionar Arquivo]           │
│                                       │
│   ────────────  ou  ─────────────     │
│                                       │
│   [📷 Câmera]    [🖨 Scanner]         │
│                                       │
└───────────────────────────────────────┘
```

#### Tablet
```
┌─────────────────────────┐
│                         │
│          📤             │
│                         │
│   Arraste ou clique     │
│                         │
│  [Selecionar Arquivo]   │
│                         │
│   ──────  ou  ──────    │
│                         │
│  [📷 Câmera]            │
│  [🖨 Scanner]           │
│                         │
└─────────────────────────┘
```

#### Mobile
```
┌───────────────────┐
│                   │
│       📤          │
│                   │
│  Clique para      │
│  selecionar       │
│                   │
│ [Arquivo]         │
│                   │
│ [📷 Câmera]       │
│                   │
└───────────────────┘
```

### Adaptação do Preview

#### Desktop - Lado a Lado
```
┌──────────────┬────────────────────┐
│              │ Informações:       │
│              │                    │
│   PREVIEW    │ • Tamanho: 2.4 MB  │
│              │ • Páginas: 3       │
│              │ • Formato: PDF     │
│              │                    │
└──────────────┴────────────────────┘
```

#### Mobile - Empilhado
```
┌──────────────┐
│              │
│   PREVIEW    │
│              │
├──────────────┤
│ Informações: │
│              │
│ Tamanho:     │
│ 2.4 MB       │
│              │
│ Páginas: 3   │
│              │
│ Formato: PDF │
│              │
└──────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab          : Navega entre campos e botões
Shift+Tab    : Volta ao campo/botão anterior
Enter        : Confirma upload/ação
Esc          : Fecha modal/cancela ação
Space        : Marca checkbox (opções)
Ctrl+V       : Cola arquivo copiado
```

### Indicadores de Foco

```
Área de upload sem foco:
┌─────────────────────────────────┐
│    Arraste arquivos aqui        │
└─────────────────────────────────┘

Área de upload com foco:
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃    Arraste arquivos aqui        ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
(Borda azul destacada)

Botão sem foco:
[Selecionar Arquivo]

Botão com foco:
[▌Selecionar Arquivo▐]
(Borda destacada + indicador visual)
```

### Labels e ARIA

```html
Área de Upload:
- aria-label="Área de upload de arquivo"
- aria-describedby="upload-instructions"
- role="button" tabindex="0"

Barra de Progresso:
- role="progressbar"
- aria-valuenow="45"
- aria-valuemin="0"
- aria-valuemax="100"
- aria-label="Progresso do upload: 45%"

Validações:
- role="status" aria-live="polite"
```

---

## Notas de Implementação

### Tecnologias Sugeridas

- **Framework UI:** React + Fuse Template
- **Upload:** react-dropzone ou similar
- **Preview:** PDF.js para PDFs, canvas para imagens
- **Validação Client-Side:** file-type, crypto-js para hash
- **Barra de Progresso:** axios com onUploadProgress
- **Ícones:** Material Icons
- **Notificações:** notistack ou react-toastify

### Padrões de Design

- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores Semânticas:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Aviso: Laranja (#ff9800)
  - Info: Azul (#2196f3)
- **Animações:**
  - Drag-over: Escala 1.05 (200ms)
  - Upload progress: Smooth transition (300ms)
  - Toast: Fade in/out (250ms)

### Configurações de Upload

```javascript
uploadConfig = {
  maxFileSize: 50 * 1024 * 1024, // 50 MB
  acceptedFormats: [
    'application/pdf',
    'image/tiff',
    'image/jpeg',
    'image/png'
  ],
  chunkSize: 1024 * 1024, // 1 MB chunks
  maxRetries: 3,
  timeout: 300000 // 5 minutos
}
```

### Validação Client-Side

```javascript
validations = {
  format: checkMimeType,
  size: checkFileSize,
  extension: checkExtension,
  magicBytes: checkMagicBytes (PDF: %PDF, TIFF: 49 49/4D 4D, etc)
}
```

### Boas Práticas

- [x] Drag-and-drop com feedback visual
- [x] Upload com chunking para arquivos grandes
- [x] Retry automático em caso de falha de conexão
- [x] Validação client-side antes do upload
- [x] Preview do arquivo antes de confirmar
- [x] Barra de progresso detalhada
- [x] Possibilidade de cancelar upload
- [x] Histórico de uploads recentes
- [x] Versionamento de arquivos substituídos
- [x] Validação server-side completa
- [x] Scan de antivírus obrigatório
- [x] Notificações de sucesso/erro
- [x] Estados vazios informativos
- [x] Responsividade completa
- [x] Acessibilidade (ARIA, teclado)
- [x] Suporte a múltiplas fontes (arquivo, câmera, scanner)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude | Versão inicial - Wireframes completos para RF011 |
