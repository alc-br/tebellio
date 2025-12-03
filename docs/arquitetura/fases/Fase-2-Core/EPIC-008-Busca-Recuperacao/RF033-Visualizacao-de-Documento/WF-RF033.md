# Wireframes - RF033

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF033 - Visualizacao de Documento]
**UC Relacionado:** [UC-RF033]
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
[Tela 01 - Visualizador de Documento]
         │
         ├─→ [Zoom +/-] ──→ [UC02 - Zoom e Navegacao]
         │
         ├─→ [Metadados] ──→ [Tela 02 - Painel de Metadados]
         │
         ├─→ [Comparar] ──→ [Tela 03 - Comparacao de Documentos]
         │
         └─→ [Tela Cheia] ──→ [Tela 04 - Visualizacao Fullscreen]
```

---

## Tela 01 - Visualizador de Documento

### UC Relacionado
- **UC01:** Visualizar Documento
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Busca > Visualizacao                  │
│  [← Voltar para Busca]                                                 │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐ │
│  │ 📄 Certidao de Nascimento #12345                                  │ │
│  │                                                   [_][□][X]        │ │
│  ├─────────────────────────────────────┬─────────────────────────────┤ │
│  │                                     │ METADADOS                   │ │
│  │                                     │                             │ │
│  │  ┌─────────────────────────────┐    │ 📋 Dados do Ato             │ │
│  │  │                             │    │ Tipo: Nascimento            │ │
│  │  │                             │    │ Numero: 12345               │ │
│  │  │                             │    │ Data: 15/01/2024            │ │
│  │  │                             │    │ Escrevente: Maria Santos    │ │
│  │  │     [DOCUMENTO EM ALTA      │    │                             │ │
│  │  │      RESOLUCAO - PDF]       │    │ 👤 Registrado               │ │
│  │  │                             │    │ Nome: Joao da Silva Santos  │ │
│  │  │   Certidao de Nascimento    │    │ Nasc: 10/01/2024            │ │
│  │  │                             │    │ Local: Sao Paulo - SP       │ │
│  │  │   Livro A-001               │    │                             │ │
│  │  │   Folha 63 | Pags 125-126   │    │ 👨‍👩‍👦 Filiacao                │ │
│  │  │                             │    │ Pai: Jose Santos            │ │
│  │  │   [Imagem do documento]     │    │ Mae: Maria Oliveira Santos  │ │
│  │  │                             │    │                             │ │
│  │  │                             │    │ 📚 Localizacao              │ │
│  │  │                             │    │ Livro: A-001                │ │
│  │  │                             │    │ Folha: 63                   │ │
│  │  │                             │    │ Paginas: 125-126            │ │
│  │  │                             │    │ Competencia: CIVIL          │ │
│  │  │                             │    │ Serie: SEDE                 │ │
│  │  │                             │    │                             │ │
│  │  └─────────────────────────────┘    ├─────────────────────────────┤ │
│  │                                     │ ACOES                       │ │
│  │  ┌─────────────────────────────┐    │                             │ │
│  │  │ CONTROLES DE VISUALIZACAO   │    │ [📥 Download PDF]           │ │
│  │  ├─────────────────────────────┤    │ [📋 Copiar Link]            │ │
│  │  │                             │    │ [📤 Compartilhar]           │ │
│  │  │ [🔍-] [100% ▼] [🔍+]        │    │ [🖨 Imprimir]               │ │
│  │  │                             │    │ [📝 Editar Metadados]       │ │
│  │  │ [Largura] [Pagina] [100%]   │    │ [⚖️ Comparar]               │ │
│  │  │                             │    │                             │ │
│  │  │ [↻ Rotacionar]  [⤢ Tela    │    │ 📊 Informacoes              │ │
│  │  │                    Cheia]   │    │ Formato: PDF                │ │
│  │  │                             │    │ Tamanho: 2.3 MB             │ │
│  │  └─────────────────────────────┘    │ Paginas: 2                  │ │
│  │                                     │ Resolucao: 300 DPI          │ │
│  │  ┌─────────────────────────────┐    │ Upload: 15/01/2024 14:30    │ │
│  │  │ NAVEGACAO                   │    │                             │ │
│  │  ├─────────────────────────────┤    │ [▼ Ver Mais Detalhes]       │ │
│  │  │                             │    │                             │ │
│  │  │  Pagina [1] de 2            │    │ ┌─────────────────────────┐ │ │
│  │  │                             │    │ │ ℹ️ Dica                  │ │ │
│  │  │     [◀ Anterior] [Proximo ▶]│    │ │ Use Ctrl+Scroll para    │ │ │
│  │  │                             │    │ │ zoom com mouse          │ │ │
│  │  │  [Ir para pagina: [__]]     │    │ └─────────────────────────┘ │ │
│  │  │                             │    │                             │ │
│  │  └─────────────────────────────┘    └─────────────────────────────┘ │
│  │                                                                     │ │
│  └─────────────────────────────────────────────────────────────────────┘ │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────────┐
│ ÁREA DE CONTEÚDO              │
├───────────────────────────────┤
│                               │
│ [← Voltar]  Certidao #12345   │
│                               │
│ ┌───────────────────────────┐ │
│ │                           │ │
│ │                           │ │
│ │   [DOCUMENTO PDF]         │ │
│ │                           │ │
│ │   Certidao de Nascimento  │ │
│ │                           │ │
│ │   Joao da Silva Santos    │ │
│ │                           │ │
│ │   Livro A-001             │ │
│ │   Folha 63                │ │
│ │                           │ │
│ │                           │ │
│ └───────────────────────────┘ │
│                               │
│ [🔍-] [100%] [🔍+]  [⤢]       │
│                               │
│ Pag 1/2  [◀]      [▶]         │
│                               │
│ ┌───────────────────────────┐ │
│ │ [● Documento] [Metadados] │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ ACOES                     │ │
│ ├───────────────────────────┤ │
│ │ [📥 Download]             │ │
│ │ [📋 Copiar Link]          │ │
│ │ [📤 Compartilhar]         │ │
│ │ [🖨 Imprimir]             │ │
│ │ [⚖️ Comparar]             │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ DADOS BASICOS             │ │
│ ├───────────────────────────┤ │
│ │ Tipo: Nascimento          │ │
│ │ Numero: 12345             │ │
│ │ Data: 15/01/2024          │ │
│ │ Nome: Joao da Silva       │ │
│ │ Livro: A-001              │ │
│ │ Folha: 63                 │ │
│ │                           │ │
│ │ [Ver Todos Metadados ▼]   │ │
│ └───────────────────────────┘ │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading (Carregamento Progressivo)
```
┌─────────────────────────────────────────┐
│                                         │
│  ┌─────────────────────────────────┐    │
│  │                                 │    │
│  │      [Thumbnail em Baixa Res]   │    │
│  │                                 │    │
│  │                                 │    │
│  │      ⏳ Carregando alta res...   │    │
│  │                                 │    │
│  │  [████████████░░░░░░] 65%       │    │
│  │                                 │    │
│  └─────────────────────────────────┘    │
│                                         │
│  Etapa 1: ✓ Thumbnail carregado         │
│  Etapa 2: ⏳ Carregando preview...       │
│  Etapa 3: ⏳ Aguardando alta resolucao   │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Vazio (Sem Documento)
```
┌─────────────────────────────────┐
│                                 │
│      📄                         │
│   Nenhum documento selecionado  │
│                                 │
│   Selecione um documento da     │
│   lista para visualizar         │
│                                 │
│   [← Voltar para Busca]         │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro ao Carregar
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar documento  │
│                                 │
│   O arquivo pode estar corrompido│
│   ou nao esta disponivel.       │
│                                 │
│   Detalhes:                     │
│   • Arquivo nao encontrado      │
│   • Hash: sha256:abc123...      │
│                                 │
│   [Tentar Novamente]            │
│   [Reportar Problema]           │
│   [← Voltar]                    │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Documento Corrompido
```
┌─────────────────────────────────┐
│                                 │
│   ⚠️ Documento corrompido        │
│                                 │
│  ┌─────────────────────────┐    │
│  │                         │    │
│  │   [Thumbnail Original]  │    │
│  │   (Ultima versao valida)│    │
│  │                         │    │
│  └─────────────────────────┘    │
│                                 │
│   Nao foi possivel renderizar   │
│   o arquivo completo.           │
│                                 │
│   Acoes disponiveis:            │
│   [📥 Baixar Original]          │
│   [📋 Ver Metadados]            │
│   [⚠️ Reportar Problema]        │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sem Permissao
```
┌─────────────────────────────────┐
│                                 │
│   🔒 Acesso Negado              │
│                                 │
│   Voce nao tem permissao para   │
│   visualizar este documento.    │
│                                 │
│   Documento: Certidao #12345    │
│   Tipo: Nascimento              │
│   Nivel requerido: Escrevente   │
│   Seu nivel: Auxiliar           │
│                                 │
│   Entre em contato com o        │
│   administrador para solicitar  │
│   acesso.                       │
│                                 │
│   [← Voltar]                    │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Painel de Metadados Expandido

### UC Relacionado
- **UC03:** Visualizar Metadados
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Certidao #12345 > Metadados           │
│  [← Voltar para Visualizador]                                          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 📄 Certidao de Nascimento #12345                                │   │
│  │                                                          [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐    │   │
│  │  │ [● Dados] [Arquivo] [Historico] [Relacionados] [OCR]    │    │   │
│  │  ├──────────────────────────────────────────────────────────┤    │   │
│  │  │                                                          │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │    │   │
│  │  │  │ 📋 DADOS DO ATO                                 │     │    │   │
│  │  │  ├─────────────────────────────────────────────────┤     │    │   │
│  │  │  │ Tipo de Ato:      Certidao de Nascimento        │     │    │   │
│  │  │  │ Numero:           12345                         │     │    │   │
│  │  │  │ Data Registro:    15/01/2024 14:30:45           │     │    │   │
│  │  │  │ Escrevente:       Maria Santos (ID: 5678)       │     │    │   │
│  │  │  │ Status:           ● Registrado                  │     │    │   │
│  │  │  │ Observacoes:      Registro regular sem          │     │    │   │
│  │  │  │                   intercorrencias               │     │    │   │
│  │  │  └─────────────────────────────────────────────────┘     │    │   │
│  │  │                                                          │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │    │   │
│  │  │  │ 👤 DADOS DO REGISTRADO                          │     │    │   │
│  │  │  ├─────────────────────────────────────────────────┤     │    │   │
│  │  │  │ Nome Completo:    Joao da Silva Santos          │     │    │   │
│  │  │  │ Data Nascimento:  10/01/2024                    │     │    │   │
│  │  │  │ Hora Nascimento:  08:45                         │     │    │   │
│  │  │  │ Local Nascimento: Hospital das Clinicas         │     │    │   │
│  │  │  │ Cidade:           Sao Paulo                     │     │    │   │
│  │  │  │ Estado:           SP                            │     │    │   │
│  │  │  │ Sexo:             Masculino                     │     │    │   │
│  │  │  │ CPF:              [Nao informado]               │     │    │   │
│  │  │  └─────────────────────────────────────────────────┘     │    │   │
│  │  │                                                          │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │    │   │
│  │  │  │ 👨‍👩‍👦 FILIACAO                                    │     │    │   │
│  │  │  ├─────────────────────────────────────────────────┤     │    │   │
│  │  │  │ Nome do Pai:      Jose Santos                   │     │    │   │
│  │  │  │ Idade:            32 anos                       │     │    │   │
│  │  │  │ Naturalidade:     Rio de Janeiro - RJ           │     │    │   │
│  │  │  │ CPF:              123.456.789-00                │     │    │   │
│  │  │  │                                                 │     │    │   │
│  │  │  │ Nome da Mae:      Maria Oliveira Santos         │     │    │   │
│  │  │  │ Idade:            28 anos                       │     │    │   │
│  │  │  │ Naturalidade:     Sao Paulo - SP                │     │    │   │
│  │  │  │ CPF:              987.654.321-00                │     │    │   │
│  │  │  └─────────────────────────────────────────────────┘     │    │   │
│  │  │                                                          │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │    │   │
│  │  │  │ 📚 LOCALIZACAO NO ACERVO                        │     │    │   │
│  │  │  ├─────────────────────────────────────────────────┤     │    │   │
│  │  │  │ Competencia:      CIVIL                         │     │    │   │
│  │  │  │ Serie:            SEDE                          │     │    │   │
│  │  │  │ Tipo de Livro:    A - Nascimentos               │     │    │   │
│  │  │  │ Numero do Livro:  A-001                         │     │    │   │
│  │  │  │ Folha:            63                            │     │    │   │
│  │  │  │ Paginas:          125-126 (Frente/Verso)        │     │    │   │
│  │  │  │ Termo:            1234                          │     │    │   │
│  │  │  │ Ordem:            12345                         │     │    │   │
│  │  │  └─────────────────────────────────────────────────┘     │    │   │
│  │  │                                                          │    │   │
│  │  │  ┌─────────────────────────────────────────────────┐     │    │   │
│  │  │  │ 🏷️ TAGS E CLASSIFICACAO                         │     │    │   │
│  │  │  ├─────────────────────────────────────────────────┤     │    │   │
│  │  │  │ Tags:  [Nascimento] [2024] [Hospital]           │     │    │   │
│  │  │  │        [Sao Paulo]                              │     │    │   │
│  │  │  │                                                 │     │    │   │
│  │  │  │ [+ Adicionar Tag]                               │     │    │   │
│  │  │  └─────────────────────────────────────────────────┘     │    │   │
│  │  │                                                          │    │   │
│  │  └──────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  [📝 Editar Metadados] [📥 Exportar Metadados] [📋 Copiar]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba: Arquivo (Informacoes Tecnicas)

```
┌──────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ──────────────────────────────────────────────────┐         │
│  │ [Dados] [● Arquivo] [Historico] [Relacionados] [OCR]    │         │
│  ├──────────────────────────────────────────────────────────┤         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📁 INFORMACOES DO ARQUIVO                       │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │ Nome Original:    certidao_12345_nascimento.pdf │     │         │
│  │  │ Formato:          PDF (Portable Document Format)│     │         │
│  │  │ Versao PDF:       1.7                           │     │         │
│  │  │ Tamanho:          2.345.678 bytes (2.3 MB)      │     │         │
│  │  │ Paginas:          2                             │     │         │
│  │  │ Resolucao:        300 DPI                       │     │         │
│  │  │ Orientacao:       Retrato                       │     │         │
│  │  │ Dimensoes:        210 x 297 mm (A4)             │     │         │
│  │  │ Colorido:         Sim (RGB)                     │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 🔐 SEGURANCA E INTEGRIDADE                      │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │ Hash SHA-256:                                   │     │         │
│  │  │ abc123def456789...xyz [📋 Copiar]               │     │         │
│  │  │                                                 │     │         │
│  │  │ Hash MD5:                                       │     │         │
│  │  │ 9876543210abcdef... [📋 Copiar]                 │     │         │
│  │  │                                                 │     │         │
│  │  │ Assinatura Digital: ✓ Valida                    │     │         │
│  │  │ Certificado:        ICP-Brasil                  │     │         │
│  │  │ Emitido para:       Maria Santos                │     │         │
│  │  │ Valido ate:         15/01/2027                  │     │         │
│  │  │                                                 │     │         │
│  │  │ [🔍 Verificar Assinatura] [📜 Ver Certificado]  │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📤 UPLOAD E ARMAZENAMENTO                       │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │ Data Upload:      15/01/2024 14:30:45          │     │         │
│  │  │ Responsavel:      Maria Santos (ID: 5678)       │     │         │
│  │  │ IP de Origem:     192.168.1.100                 │     │         │
│  │  │ Local Fisico:     Servidor Principal (NAS-01)   │     │         │
│  │  │ Caminho:          /acervo/civil/2024/01/        │     │         │
│  │  │ Backup:           ✓ 3 copias (Local, Cloud, DR) │     │         │
│  │  │ Ultima Verificacao: 01/12/2025 08:00           │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 🖼️ MINIATURAS                                    │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │  ┌────────┐  ┌────────┐                         │     │         │
│  │  │  │ Pag 1  │  │ Pag 2  │                         │     │         │
│  │  │  │[Thumb] │  │[Thumb] │                         │     │         │
│  │  │  │        │  │        │                         │     │         │
│  │  │  └────────┘  └────────┘                         │     │         │
│  │  │                                                 │     │         │
│  │  │  [🖼️ Regenerar Miniaturas]                      │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  └──────────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────────┘
```

### Aba: Historico

```
┌──────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ──────────────────────────────────────────────────┐         │
│  │ [Dados] [Arquivo] [● Historico] [Relacionados] [OCR]    │         │
│  ├──────────────────────────────────────────────────────────┤         │
│  │                                                          │         │
│  │  📝 LINHA DO TEMPO                                       │         │
│  │                                                          │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 15/01/2024 14:30:45                                  │         │
│  │  │ 📤 Documento Criado                                  │         │
│  │  │ Por: Maria Santos (maria.santos@cartorio.com)        │         │
│  │  │ Acao: Upload inicial do documento                    │         │
│  │  │ Arquivo: certidao_12345_nascimento.pdf               │         │
│  │  │ Tamanho: 2.3 MB                                      │         │
│  │  │                                                      │         │
│  │  ●───────────────────────────────────────────────────    │         │
│  │  │ 15/01/2024 14:31:20                                  │         │
│  │  │ 🏷️ Metadados Adicionados                             │         │
│  │  │ Por: Maria Santos                                    │         │
│  │  │ Campos preenchidos: Tipo, Numero, Livro, Folha       │         │
│  │  │ Registrado: Joao da Silva Santos                     │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 15/01/2024 14:35:10                                  │         │
│  │  │ 🔍 OCR Processado                                    │         │
│  │  │ Por: Sistema Automatico                              │         │
│  │  │ Texto extraido: 1.234 palavras                       │         │
│  │  │ Confianca media: 94%                                 │         │
│  │  │ Tempo de processamento: 45s                          │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 15/01/2024 15:20:00                                  │         │
│  │  │ 🔐 Assinatura Digital Aplicada                       │         │
│  │  │ Por: Maria Santos                                    │         │
│  │  │ Certificado: ICP-Brasil                              │         │
│  │  │ Algoritmo: SHA-256 with RSA                          │         │
│  │  │ Status: ✓ Valida                                     │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 20/01/2024 10:15:30                                  │         │
│  │  │ 👁️ Documento Visualizado                             │         │
│  │  │ Por: Joao Oliveira (joao.oliveira@cartorio.com)      │         │
│  │  │ IP: 192.168.1.105                                    │         │
│  │  │ Duracao: 5 minutos                                   │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 25/01/2024 14:45:00                                  │         │
│  │  │ 📥 Download Realizado                                │         │
│  │  │ Por: Ana Costa (ana.costa@cartorio.com)              │         │
│  │  │ IP: 192.168.1.110                                    │         │
│  │  │ Formato: PDF original                                │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 01/02/2024 09:30:00                                  │         │
│  │  │ 📝 Metadados Editados                                │         │
│  │  │ Por: Maria Santos                                    │         │
│  │  │ Alteracoes: Correcao de nome do pai                  │         │
│  │  │ De: "Jose da Santos" Para: "Jose Santos"             │         │
│  │  │ Motivo: Erro de digitacao                            │         │
│  │  │                                                      │         │
│  │  ○───────────────────────────────────────────────────    │         │
│  │  │ 01/12/2025 08:00:00                                  │         │
│  │  │ ✓ Verificacao de Integridade                         │         │
│  │  │ Por: Sistema Automatico                              │         │
│  │  │ Hash verificado: ✓ OK                                │         │
│  │  │ Backup verificado: ✓ OK                              │         │
│  │  │                                                      │         │
│  │                                                          │         │
│  │  [Filtrar por Tipo ▼] [Periodo ▼] [Usuario ▼]           │         │
│  │                                                          │         │
│  └──────────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────────┘
```

### Aba: Relacionados

```
┌──────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ──────────────────────────────────────────────────┐         │
│  │ [Dados] [Arquivo] [Historico] [● Relacionados] [OCR]    │         │
│  ├──────────────────────────────────────────────────────────┤         │
│  │                                                          │         │
│  │  🔗 DOCUMENTOS RELACIONADOS                              │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📋 MESMA FAMILIA (3 documentos)                 │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │  ┌────┐  Certidao de Casamento #9876           │     │         │
│  │  │  │ 💍 │  Jose Santos + Maria Oliveira           │     │         │
│  │  │  └────┘  Data: 05/03/2023                       │     │         │
│  │  │          Livro: B-005, Folha: 120               │     │         │
│  │  │          [Visualizar] [Comparar]                │     │         │
│  │  │                                                 │     │         │
│  │  │  ┌────┐  Certidao de Nascimento #12350          │     │         │
│  │  │  │ 👶 │  Ana da Silva Santos (irma)             │     │         │
│  │  │  └────┘  Data: 20/05/2022                       │     │         │
│  │  │          Livro: A-001, Folha: 45                │     │         │
│  │  │          [Visualizar] [Comparar]                │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📚 MESMO LIVRO (12 documentos)                  │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │  Livro A-001 - Nascimentos                      │     │         │
│  │  │  Folhas proximas:                               │     │         │
│  │  │                                                 │     │         │
│  │  │  • Folha 62 - Certidao #12344 [Ver]             │     │         │
│  │  │  • Folha 63 - Certidao #12345 (Este documento)  │     │         │
│  │  │  • Folha 64 - Certidao #12346 [Ver]             │     │         │
│  │  │                                                 │     │         │
│  │  │  [Ver Todos do Livro A-001]                     │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📅 MESMO PERIODO (8 documentos)                 │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │  Janeiro/2024 - Nascimentos                     │     │         │
│  │  │                                                 │     │         │
│  │  │  • 10/01 - Certidao #12342 [Ver]                │     │         │
│  │  │  • 10/01 - Certidao #12343 [Ver]                │     │         │
│  │  │  • 10/01 - Certidao #12345 (Este)               │     │         │
│  │  │  • 12/01 - Certidao #12346 [Ver]                │     │         │
│  │  │                                                 │     │         │
│  │  │  [Ver Todos de Janeiro/2024]                    │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ 📎 ANEXOS E DOCUMENTOS AUXILIARES (2)           │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │  ┌────┐  Declaracao de Nascido Vivo (DNV)       │     │         │
│  │  │  │ 📋 │  Numero: 123456789                      │     │         │
│  │  │  └────┘  Hospital das Clinicas                  │     │         │
│  │  │          [Visualizar] [Download]                │     │         │
│  │  │                                                 │     │         │
│  │  │  ┌────┐  RG do Pai                              │     │         │
│  │  │  │ 🪪 │  Jose Santos - RG 12.345.678-9          │     │         │
│  │  │  └────┘  Copia anexada ao processo              │     │         │
│  │  │          [Visualizar] [Download]                │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  └──────────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────────┘
```

### Aba: OCR (Texto Extraido)

```
┌──────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ──────────────────────────────────────────────────┐         │
│  │ [Dados] [Arquivo] [Historico] [Relacionados] [● OCR]    │         │
│  ├──────────────────────────────────────────────────────────┤         │
│  │                                                          │         │
│  │  🔍 TEXTO EXTRAIDO POR OCR                               │         │
│  │                                                          │         │
│  │  Confianca Media: 94%  |  Processado em: 15/01/2024     │         │
│  │  [📋 Copiar Texto] [📥 Exportar TXT] [🔄 Reprocessar]   │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ PAGINA 1                         Confianca: 96% │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │ REPUBLICA FEDERATIVA DO BRASIL                  │     │         │
│  │  │ ESTADO DE SAO PAULO                             │     │         │
│  │  │ COMARCA DE SAO PAULO                            │     │         │
│  │  │ 1º CARTORIO DE REGISTRO CIVIL                   │     │         │
│  │  │                                                 │     │         │
│  │  │ CERTIDAO DE NASCIMENTO                          │     │         │
│  │  │                                                 │     │         │
│  │  │ Numero: 12345                                   │     │         │
│  │  │ Livro: A-001                                    │     │         │
│  │  │ Folha: 63                                       │     │         │
│  │  │ Termo: 1234                                     │     │         │
│  │  │                                                 │     │         │
│  │  │ Certifico que, aos dez dias do mes de janeiro   │     │         │
│  │  │ do ano de dois mil e vinte e quatro, nesta      │     │         │
│  │  │ cidade de Sao Paulo, Estado de Sao Paulo,       │     │         │
│  │  │ nasceu JOAO DA SILVA SANTOS, do sexo masculino, │     │         │
│  │  │ as 08:45 horas, no Hospital das Clinicas.       │     │         │
│  │  │                                                 │     │         │
│  │  │ Filho de JOSE SANTOS, brasileiro, natural do    │     │         │
│  │  │ Rio de Janeiro, Estado do Rio de Janeiro,       │     │         │
│  │  │ nascido em 15/03/1992, residente e domiciliado  │     │         │
│  │  │ em Sao Paulo, SP.                               │     │         │
│  │  │                                                 │     │         │
│  │  │ E de MARIA OLIVEIRA SANTOS, brasileira,         │     │         │
│  │  │ natural de Sao Paulo, Estado de Sao Paulo,      │     │         │
│  │  │ nascida em 20/08/1996, residente e domiciliada  │     │         │
│  │  │ em Sao Paulo, SP.                               │     │         │
│  │  │                                                 │     │         │
│  │  │ [...]                                           │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ PAGINA 2                         Confianca: 92% │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │                                                 │     │         │
│  │  │ Observacoes: Nenhuma                            │     │         │
│  │  │                                                 │     │         │
│  │  │ Sao Paulo, 15 de janeiro de 2024                │     │         │
│  │  │                                                 │     │         │
│  │  │ _______________________________                 │     │         │
│  │  │ Maria Santos                                    │     │         │
│  │  │ Oficial Escrevente                              │     │         │
│  │  │ Matricula: 5678                                 │     │         │
│  │  │                                                 │     │         │
│  │  │ [Selo do Cartorio]                              │     │         │
│  │  │                                                 │     │         │
│  │  │ [Codigo de Verificacao Digital]                 │     │         │
│  │  │ ABC123XYZ789                                    │     │         │
│  │  │                                                 │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  │  ┌─────────────────────────────────────────────────┐     │         │
│  │  │ ℹ️ ESTATISTICAS DO OCR                           │     │         │
│  │  ├─────────────────────────────────────────────────┤     │         │
│  │  │ Total de palavras: 1.234                        │     │         │
│  │  │ Total de caracteres: 6.543                      │     │         │
│  │  │ Tempo de processamento: 45 segundos             │     │         │
│  │  │ Engine: Tesseract OCR v5.2                      │     │         │
│  │  │ Idioma detectado: Portugues (BR)                │     │         │
│  │  │                                                 │     │         │
│  │  │ Palavras com baixa confianca (<80%): 12         │     │         │
│  │  │ [Ver Detalhes]                                  │     │         │
│  │  └─────────────────────────────────────────────────┘     │         │
│  │                                                          │         │
│  └──────────────────────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Comparacao de Documentos (Visualizacao Lado a Lado)

### UC Relacionado
- **UC04:** Comparar Documentos
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Comparacao                            │
│  [← Voltar]                                                            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Comparar Documentos                                      [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  CONTROLES DE COMPARACAO                                       │   │
│  │  ┌───────────────────────────────────────────────────────────┐  │   │
│  │  │ Layout: ◉ Lado a Lado  ○ Cima/Baixo  ○ Sobreposicao      │  │   │
│  │  │                                                           │  │   │
│  │  │ [🔗 Sincronizar Navegacao]  [📐 Sincronizar Zoom]        │  │   │
│  │  │ [🎨 Destacar Diferencas]    [↔️ Ajustar Divisor]          │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├──────────────────────────────┬──────────────────────────────────┤   │
│  │ DOCUMENTO A                  │ DOCUMENTO B                      │   │
│  │                              │                                  │   │
│  │ Certidao #12345              │ Certidao #12346                  │   │
│  │ Joao da Silva Santos         │ Ana da Silva Santos              │   │
│  │ Nascimento: 10/01/2024       │ Nascimento: 20/05/2022           │   │
│  │                              │                                  │   │
│  │ ┌──────────────────────────┐ │ ┌──────────────────────────┐     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │     [CERTIDAO DE         │ │ │     [CERTIDAO DE         │     │   │
│  │ │      NASCIMENTO]         │ │ │      NASCIMENTO]         │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │   Joao da Silva Santos   │ │ │   Ana da Silva Santos    │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │   Filho de:              │ │ │   Filha de:              │     │   │
│  │ │   Jose Santos            │ │ │   Jose Santos            │     │   │
│  │ │   Maria Oliveira Santos  │ │ │   Maria Oliveira Santos  │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │   Livro A-001            │ │ │   Livro A-001            │     │   │
│  │ │   Folha 63               │ │ │   Folha 45               │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ │                          │ │ │                          │     │   │
│  │ └──────────────────────────┘ │ └──────────────────────────┘     │   │
│  │                              │                                  │   │
│  │ ┌──────────────────────────┐ │ ┌──────────────────────────┐     │   │
│  │ │ CONTROLES DOC A          │ │ │ CONTROLES DOC B          │     │   │
│  │ ├──────────────────────────┤ │ ├──────────────────────────┤     │   │
│  │ │ [🔍-] [100%] [🔍+]       │ │ │ [🔍-] [100%] [🔍+]       │     │   │
│  │ │ Pag [1] de 2             │ │ │ Pag [1] de 1             │     │   │
│  │ │ [◀ Anterior] [Proximo ▶] │ │ │ [◀ Anterior] [Proximo ▶] │     │   │
│  │ └──────────────────────────┘ │ └──────────────────────────┘     │   │
│  │                              │                                  │   │
│  │ [📋 Ver Metadados]           │ [📋 Ver Metadados]               │   │
│  │ [📥 Download]                │ [📥 Download]                    │   │
│  │                              │                                  │   │
│  └──────────────────────────────┴──────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ANALISE COMPARATIVA                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │ Similaridades:                                                  │   │
│  │ • Mesmos pais: Jose Santos e Maria Oliveira Santos              │   │
│  │ • Mesmo livro: A-001                                            │   │
│  │ • Mesma competencia: CIVIL                                      │   │
│  │ • Mesmo cartorio: 1º Registro Civil de Sao Paulo                │   │
│  │                                                                 │   │
│  │ Diferencas:                                                     │   │
│  │ • Datas de nascimento: 10/01/2024 vs 20/05/2022                 │   │
│  │ • Nomes: Joao vs Ana                                            │   │
│  │ • Folhas: 63 vs 45                                              │   │
│  │ • Numeros de registro: 12345 vs 12350                           │   │
│  │                                                                 │   │
│  │ Relacao: Irmaos (mesma filiacao)                                │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [📊 Gerar Relatorio Comparativo] [📋 Copiar Analise] [✕ Fechar]      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modo: Sobreposicao com Controle de Opacidade

```
┌──────────────────────────────────────────────────────────────────────┐
│  MODO SOBREPOSICAO                                                   │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │ Opacidade do Documento A:  [◀────●──────▶] 50%               │    │
│  │                                                              │    │
│  │ Cor de Destaque A: [🟦 Azul]   Cor de Destaque B: [🟥 Vermelho]│    │
│  └──────────────────────────────────────────────────────────────┘    │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │                                                              │    │
│  │                                                              │    │
│  │               [DOCUMENTOS SOBREPOSTOS]                       │    │
│  │                                                              │    │
│  │         Areas em azul: Exclusivo do Doc A                    │    │
│  │         Areas em vermelho: Exclusivo do Doc B                │    │
│  │         Areas em roxo: Comum aos dois                        │    │
│  │                                                              │    │
│  │      (Visualizacao com transparencia ajustavel)              │    │
│  │                                                              │    │
│  │                                                              │    │
│  └──────────────────────────────────────────────────────────────┘    │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │ LEGENDA                                                      │    │
│  │ 🟦 Apenas no Documento A (Joao da Silva Santos)              │    │
│  │ 🟥 Apenas no Documento B (Ana da Silva Santos)               │    │
│  │ 🟪 Comum aos dois documentos                                 │    │
│  └──────────────────────────────────────────────────────────────┘    │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Estados da Comparacao

#### Estado: Selecionando Segundo Documento
```
┌─────────────────────────────────────────┐
│ Selecione o segundo documento           │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ Documento A selecionado:            │ │
│ │ Certidao #12345                     │ │
│ │ Joao da Silva Santos                │ │
│ │                                     │ │
│ │ Aguardando selecao do Documento B   │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ Documentos Sugeridos:                   │
│                                         │
│ ☐ Certidao #12346 (Mesma familia)      │
│ ☐ Certidao #12344 (Folha anterior)     │
│ ☐ Certidao #12350 (Mesmo livro)        │
│                                         │
│ [🔍 Buscar Outro Documento]             │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Visualizacao em Tela Cheia (Fullscreen)

### UC Relacionado
- **UC05:** Visualizacao em Tela Cheia
- **Ator:** Usuario Autenticado

### Layout Fullscreen

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                         [DOCUMENTO EM TELA CHEIA]                       │
│                                                                         │
│                         Certidao de Nascimento                          │
│                         Joao da Silva Santos                            │
│                                                                         │
│                         Livro A-001, Folha 63                           │
│                         Paginas 125-126                                 │
│                                                                         │
│                         [Imagem em alta resolucao]                      │
│                         [Ocupando toda a tela]                          │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│ [🔍-] [100% ▼] [🔍+]   [↻]   Pag 1/2  [◀] [▶]   [ESC: Sair] [📋] [🖨] │
└─────────────────────────────────────────────────────────────────────────┘
```

### Controles no Hover (Aparecem ao Mover Mouse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 📄 Certidao #12345                          [_] [□] [ESC: Sair]        │ ← Barra Superior (Transparente, aparece no hover)
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                         [DOCUMENTO EM TELA CHEIA]                       │
│                                                                         │
│ [◀]                                                               [▶]   │ ← Navegacao de paginas (sempre visivel, transparente)
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
│                                                                         │
├─────────────────────────────────────────────────────────────────────────┤
│ ┌─────────────────────────────────────────────────────────────────────┐ │
│ │ [🔍-] [75%] [100%] [150%] [🔍+]  [↻ Rotacionar]  [Largura] [Pagina]│ │ ← Barra Inferior (Transparente, aparece no hover)
│ │                                                                     │ │
│ │ Pagina 1 de 2   [◀ Anterior] [Proximo ▶]   [📋 Metadados] [🖨]    │ │
│ └─────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
```

### Minimap (Navegacao por Miniatura)

```
┌─────────────────────────────────────────────────┐
│ MODO FULLSCREEN                                 │
│                                                 │
│  ┌─────────────────────────────────────────┐    │
│  │                                         │    │
│  │    [DOCUMENTO EM TELA CHEIA]            │    │
│  │                                         │    │
│  └─────────────────────────────────────────┘    │
│                                                 │
│  ┌─────────────────┐  ← Minimap (canto)        │
│  │ MINIMAP         │                            │
│  ├─────────────────┤                            │
│  │ [Mini]          │                            │
│  │ ┌─────┐         │                            │
│  │ │ █▓▒ │ ← Area  │                            │
│  │ │ ░░░ │   visivel│                           │
│  │ └─────┘         │                            │
│  │                 │                            │
│  │ Pag 1/2         │                            │
│  └─────────────────┘                            │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Atalhos de Teclado (Dica Visivel)

```
┌─────────────────────────────────────────────────┐
│                                                 │
│  [DOCUMENTO EM TELA CHEIA]                      │
│                                                 │
│  ┌────────────────────────────────────────┐     │
│  │ ⌨️ ATALHOS DE TECLADO             [×] │     │
│  ├────────────────────────────────────────┤     │
│  │ ESC ou F11    Sair da tela cheia       │     │
│  │ ← →           Navegar paginas          │     │
│  │ + ou Ctrl+=   Aumentar zoom            │     │
│  │ - ou Ctrl+-   Diminuir zoom            │     │
│  │ 1             Zoom 100%                │     │
│  │ F             Ajustar a pagina         │     │
│  │ W             Ajustar largura          │     │
│  │ R             Rotacionar 90°           │     │
│  │ Space         Proxima pagina           │     │
│  │ Shift+Space   Pagina anterior          │     │
│  │ Ctrl+P        Imprimir                 │     │
│  │ Ctrl+D        Download                 │     │
│  │ ?             Mostrar atalhos          │     │
│  └────────────────────────────────────────┘     │
│                                                 │
│  Pressione ? para mostrar/ocultar esta dica     │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Controles Especiais de Zoom

### Painel de Controles de Zoom Expandido

```
┌─────────────────────────────────────────────────────────────────────┐
│ CONTROLES DE ZOOM                                                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Nivel de Zoom                                               │    │
│  │                                                             │    │
│  │ [🔍-]  ◀─────────────●──────────────────▶  [🔍+]            │    │
│  │        25%          100%              400%                  │    │
│  │                                                             │    │
│  │ Niveis Rapidos:                                             │    │
│  │ [25%] [50%] [75%] [●100%] [125%] [150%] [200%] [300%] [400%]│    │
│  │                                                             │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Modos de Ajuste                                             │    │
│  │                                                             │    │
│  │ ◉ Ajustar a Largura   (Fit Width)                          │    │
│  │ ○ Ajustar a Pagina    (Fit Page)                           │    │
│  │ ○ Tamanho Real        (100%)                               │    │
│  │ ○ Personalizado       [___] %                              │    │
│  │                                                             │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Opcoes Avancadas                                            │    │
│  │                                                             │    │
│  │ ☑ Zoom suave (transicoes animadas)                          │    │
│  │ ☑ Centralizar ao dar zoom                                   │    │
│  │ ☑ Manter posicao ao mudar pagina                            │    │
│  │ ☑ Permitir zoom por scroll (Ctrl+Scroll)                    │    │
│  │                                                             │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Zoom por Selecao de Area

```
┌───────────────────────────────────────────────────┐
│                                                   │
│  ┌─────────────────────────────────────────┐      │
│  │                                         │      │
│  │  [DOCUMENTO]                            │      │
│  │                                         │      │
│  │        ┌─ ─ ─ ─ ─ ─ ─ ─ ─ ┐            │      │
│  │        │  Area Selecionada │            │      │
│  │        │  para Zoom        │            │      │
│  │        │                   │            │      │
│  │        └─ ─ ─ ─ ─ ─ ─ ─ ─ ┘            │      │
│  │                                         │      │
│  │                                         │      │
│  └─────────────────────────────────────────┘      │
│                                                   │
│  ℹ️ Arraste sobre a area que deseja ampliar       │
│                                                   │
│  [Aplicar Zoom] [Cancelar]                        │
│                                                   │
└───────────────────────────────────────────────────┘
```

---

## Modal - Download de Documento

```
                ┌─────────────────────────────────────┐
                │ Download de Documento         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  📥 Opcoes de Download              │
                │                                     │
                │  Formato:                           │
                │  ◉ PDF Original (2.3 MB)            │
                │  ○ PDF Otimizado (1.1 MB)           │
                │  ○ TIFF (4.5 MB)                    │
                │  ○ JPEG - Todas Paginas (1.8 MB)    │
                │  ○ PNG - Todas Paginas (3.2 MB)     │
                │                                     │
                │  Qualidade:                         │
                │  ◀────────●──────▶                  │
                │  Baixa   Alta   Original            │
                │                                     │
                │  Opcoes Adicionais:                 │
                │  ☑ Incluir marca d'agua             │
                │  ☑ Incluir metadados                │
                │  ☐ Incluir certificado digital      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ O download sera registrado│    │
                │  │   no historico do documento │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Baixar Arquivo]  │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Compartilhar Documento

```
                ┌─────────────────────────────────────┐
                │ Compartilhar Documento        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  📤 Link de Compartilhamento        │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ https://ged.cartorio.com/   │    │
                │  │ doc/abc123xyz789            │    │
                │  │                      [📋 ]  │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Validade do Link:                  │
                │  ◉ 24 horas                         │
                │  ○ 7 dias                           │
                │  ○ 30 dias                          │
                │  ○ Permanente                       │
                │                                     │
                │  Permissoes:                        │
                │  ◉ Apenas visualizacao              │
                │  ○ Visualizacao e download          │
                │  ○ Visualizacao, download e impressao│
                │                                     │
                │  Protecao:                          │
                │  ☑ Exigir autenticacao              │
                │  ☑ Limitar a 5 visualizacoes        │
                │  ☐ Senha adicional                  │
                │                                     │
                │  Notificar por E-mail:              │
                │  [_____________________________]    │
                │  [+ Adicionar Destinatario]         │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Cancelar]    [Gerar Link]         │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────┐
│                              ┌────────────────┐ │
│                              │ ✓ Carregado!   │ │
│                              │ [×]            │ │
│                              └────────────────┘ │
│                                                 │
│  [Conteudo da pagina...]                       │
│                                                 │
└─────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Carregado!     │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteudo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Documento Carregado:
┌─────────────────────────────┐
│ ✓ Documento carregado       │
│   com sucesso               │
│ [×]                         │
└─────────────────────────────┘

Erro - Falha ao Carregar:
┌─────────────────────────────┐
│ ✗ Erro ao carregar          │
│   documento                 │
│ [×]                         │
└─────────────────────────────┘

Aviso - Documento Grande:
┌─────────────────────────────┐
│ ⚠ Documento grande          │
│   Carregamento pode demorar │
│ [×]                         │
└─────────────────────────────┘

Informacao - Zoom Alterado:
┌─────────────────────────────┐
│ ℹ️ Zoom ajustado para 150%  │
│ [×]                         │
└─────────────────────────────┘

Progresso - Carregando:
┌─────────────────────────────┐
│ ⏳ Carregando alta res...   │
│ [████████░░░░] 65%          │
│ [×]                         │
└─────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Miniatura de Documento

```
┌──────────────┐
│ ┌──────────┐ │
│ │          │ │
│ │ [Thumb]  │ │
│ │  Pag 1   │ │
│ │          │ │
│ └──────────┘ │
│ Certidao     │
│ #12345       │
│              │
│ [Visualizar] │
└──────────────┘
```

### Indicador de Qualidade/Resolucao

```
┌─────────────────────────────┐
│ QUALIDADE DA IMAGEM         │
├─────────────────────────────┤
│ ●●●●● 300 DPI (Excelente)   │
│                             │
│ Resolucao: 2480 x 3508 px   │
│ Formato: PDF                │
│ Tamanho: 2.3 MB             │
└─────────────────────────────┘
```

### Navegador de Paginas (Thumbnails)

```
┌─────────────────────────────────────────────────┐
│ NAVEGADOR DE PAGINAS                            │
├─────────────────────────────────────────────────┤
│                                                 │
│  [◀]  ┌───┐  ┌───┐  ┌───┐  ┌───┐  ┌───┐  [▶]  │
│       │ 1 │  │ 2 │  │ 3 │  │ 4 │  │ 5 │       │
│       │[■]│  │[ ]│  │[ ]│  │[ ]│  │[ ]│       │
│       └───┘  └───┘  └───┘  └───┘  └───┘       │
│        ●      ○      ○      ○      ○           │
│                                                 │
│  Pagina 1 de 5 selecionada                      │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Barra de Progresso de Carregamento

```
┌─────────────────────────────────────────────────┐
│ Carregando Documento...                         │
├─────────────────────────────────────────────────┤
│                                                 │
│ Etapa 1: ✓ Thumbnail carregado                  │
│ Etapa 2: ⏳ Carregando preview...               │
│          [████████████░░░░░░] 65%               │
│ Etapa 3: ○ Aguardando alta resolucao            │
│                                                 │
│ Tempo estimado: 3 segundos                      │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação do Visualizador

#### Desktop (Painel Lateral + Documento)
```
┌──────────────────────────────┬──────────────┐
│                              │              │
│   [DOCUMENTO GRANDE]         │  Metadados   │
│                              │  (Painel     │
│                              │   Lateral)   │
│                              │              │
└──────────────────────────────┴──────────────┘
```

#### Tablet (Abas Alternadas)
```
┌─────────────────────────────┐
│ [● Documento] [Metadados]   │
├─────────────────────────────┤
│                             │
│   [DOCUMENTO MEDIO]         │
│                             │
│                             │
└─────────────────────────────┘
```

#### Mobile (Empilhado)
```
┌───────────────────────┐
│ [DOCUMENTO PEQUENO]   │
│                       │
├───────────────────────┤
│ Metadados Resumidos   │
│ [Ver Mais ▼]          │
└───────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab           : Navega entre controles
Shift+Tab     : Volta controle anterior
Enter         : Ativa botao/link
Esc           : Fecha modal/sai fullscreen
Setas ← →     : Navega entre paginas
+ / -         : Zoom in/out
Home          : Primeira pagina
End           : Ultima pagina
Page Up/Down  : Scroll vertical
Space         : Proxima pagina
Shift+Space   : Pagina anterior
F11           : Fullscreen
Ctrl+P        : Imprimir
Ctrl+D        : Download
?             : Mostrar atalhos
```

### Indicadores de Foco

```
Controle sem foco:  [Botao]
Controle com foco:  [█Botao█] (destaque azul)
```

### Leitores de Tela

```
- Todos os botoes tem aria-label descritivo
- Imagens do documento tem alt text
- Nivel de zoom e anunciado ao mudar
- Mudanca de pagina e anunciada
- Status de carregamento e anunciado
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **Visualizador PDF:** PDF.js (Mozilla)
- **Visualizador TIFF:** Tiff.js
- **Visualizador de Imagens:** Canvas API / WebGL
- **Zoom/Pan:** React-Zoom-Pan-Pinch ou Panzoom
- **Comparacao:** Pixelmatch ou ResembleJS
- **OCR Display:** Componente customizado com overlay
- **UI Library:** Fuse React Admin Template
- **Icones:** Material Icons

### Padrões de Design
- **Spacing:** Multiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Primaria: Azul (#1976D2)
  - Sucesso: Verde (#4CAF50)
  - Erro: Vermelho (#F44336)
  - Aviso: Laranja (#FF9800)
  - Info: Azul Claro (#2196F3)
- **Tipografia:** Roboto (principal) + Roboto Mono (codigo/dados tecnicos)
- **Animacoes:** Transicoes suaves (200-300ms) para zoom, pan, troca de paginas

### Boas Práticas
- [x] Carregamento progressivo (thumbnail → preview → full → original)
- [x] Cache de paginas adjacentes para navegacao rapida
- [x] Lazy loading de miniaturas
- [x] Virtualizacao para documentos com muitas paginas
- [x] Feedback visual imediato em todas as acoes
- [x] Loading states para operacoes assincronas
- [x] Mensagens de erro claras e acionaveis
- [x] Estados vazios informativos
- [x] Suporte a touch gestures em mobile (pinch zoom, swipe)
- [x] Responsividade mobile-first
- [x] Acessibilidade (WCAG 2.1 AA)
- [x] Registro de todas visualizacoes/downloads em auditoria

### Performance
- Renderizacao em Canvas para alta performance
- Web Workers para processamento de imagens pesadas
- Service Worker para cache offline de documentos frequentes
- Compressao de imagens sob demanda
- CDN para servir assets estaticos

### Seguranca
- Marca d'agua dinamica com usuario/timestamp
- Bloqueio de screenshots (opcional, via flags)
- Controle de permissoes granular
- Log de todas acoes (visualizacao, download, impressao)
- Links compartilhados com expiracao e limite de visualizacoes

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial com todos os 5 casos de uso |
