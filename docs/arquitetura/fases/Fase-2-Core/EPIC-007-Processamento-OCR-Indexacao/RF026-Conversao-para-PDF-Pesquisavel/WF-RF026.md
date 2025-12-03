# Wireframes - RF026

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF026 - Conversao para PDF Pesquisavel]
**UC Relacionado:** [UC-RF026]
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
[Tela 01 - Visualizar Documento]
         │
         ├─→ [Exportar PDF] ──→ [Tela 02 - Opcoes de Exportacao]
         │                               │
         │                               └─→ [Confirmar] ──→ [Download]
         │
         └─→ [Admin: Conversao em Lote] ──→ [Tela 03 - Conversao em Lote]
                                                     │
                                                     └─→ [Iniciar] ──→ [Tela 04 - Monitoramento]
```

---

## Tela 01 - Visualizar Documento com PDF Pesquisavel

### UC Relacionado
- **UC01:** Gerar PDF Pesquisavel
- **UC03:** Exportar PDF Pesquisavel
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Certidoes > #12345                    │
│                                                                         │
│  ┌───────────────────────┬─────────────────────────────────────────┐   │
│  │                       │  Certidao de Nascimento - #12345        │   │
│  │                       │  Tipo: Nascimento | Livro: A            │   │
│  │                       │  Data: 15/03/2023 | Folha: 120v         │   │
│  │   [VISUALIZADOR       │                                         │   │
│  │    DE DOCUMENTO]      │  Status OCR: ✓ Concluido               │   │
│  │                       │  PDF Pesquisavel: ✓ Disponivel         │   │
│  │   Pagina 1 de 2       │                                         │   │
│  │                       │  [← Voltar]  [Exportar PDF ▼]  [✏️ Editar] │   │
│  │   [← →]  [+ -]       │                                         │   │
│  │   [Ajustar]          ├─────────────────────────────────────────┤   │
│  │                       │                                         │   │
│  │                       │  ┌─ Abas ────────────────────────────┐  │   │
│  │                       │  │ [● Dados] [OCR] [PDF] [Historico] │  │   │
│  │                       │  ├────────────────────────────────────┤  │   │
│  │                       │  │                                    │  │   │
│  │                       │  │  DADOS DO DOCUMENTO                │  │   │
│  │                       │  │                                    │  │   │
│  │                       │  │  Registrado: Jose da Silva         │  │   │
│  │                       │  │  Filiacao: Maria Silva             │  │   │
│  │                       │  │            Joao Silva              │  │   │
│  │                       │  │  Nascimento: 10/03/2023            │  │   │
│  │                       │  │  Naturalidade: Sao Paulo/SP        │  │   │
│  │                       │  │                                    │  │   │
│  │                       │  │  ┌─────────────────────────────┐   │  │   │
│  │                       │  │  │ ℹ️ PDF Pesquisavel           │   │  │   │
│  │                       │  │  │                             │   │  │   │
│  │                       │  │  │ Status: Gerado em           │   │  │   │
│  │                       │  │  │         15/03/2023 14:30    │   │  │   │
│  │                       │  │  │ Formato: PDF/A-2u           │   │  │   │
│  │                       │  │  │ Tamanho: 2.3 MB             │   │  │   │
│  │                       │  │  │ Qualidade: Alta (200 DPI)   │   │  │   │
│  │                       │  │  │                             │   │  │   │
│  │                       │  │  │ [Baixar PDF] [Visualizar]   │   │  │   │
│  │                       │  │  └─────────────────────────────┘   │  │   │
│  │                       │  │                                    │  │   │
│  │                       │  └────────────────────────────────────┘  │   │
│  └───────────────────────┴─────────────────────────────────────────┘   │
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
│ Certidao #12345           │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │  [PREVIEW DOCUMENTO]  │ │
│ │                       │ │
│ │   Pagina 1/2          │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ [← →]  [+ -]  [Ajustar]  │
│                           │
│ Tipo: Nascimento          │
│ Data: 15/03/2023          │
│ OCR: ✓  PDF: ✓           │
│                           │
│ [← Voltar]                │
│ [Exportar PDF ▼]          │
│ [✏️ Editar Dados]          │
│                           │
│ ┌───────────────────────┐ │
│ │ ℹ️ PDF Pesquisavel     │ │
│ │                       │ │
│ │ Formato: PDF/A-2u     │ │
│ │ Tamanho: 2.3 MB       │ │
│ │ Qualidade: Alta       │ │
│ │                       │ │
│ │ [Baixar] [Visualizar] │ │
│ └───────────────────────┘ │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Gerando PDF Pesquisavel

```
┌─────────────────────────────────────────┐
│                                         │
│         ⏳ Gerando PDF Pesquisavel      │
│                                         │
│     [████████████░░░░] 75%              │
│                                         │
│     Processando camada de texto...     │
│     Pagina 1 de 2 concluida            │
│                                         │
│     Tempo estimado: ~30 segundos       │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: PDF Nao Disponivel

```
┌─────────────────────────────────────────┐
│                                         │
│         ⚠️ PDF Pesquisavel              │
│           Nao Disponivel                │
│                                         │
│     OCR ainda nao foi processado       │
│     neste documento.                   │
│                                         │
│     [Processar OCR Agora]              │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Erro na Geracao

```
┌─────────────────────────────────────────┐
│                                         │
│   ✗ Erro ao gerar PDF pesquisavel      │
│                                         │
│   Falha ao processar camada de texto   │
│                                         │
│   Detalhes: Coordenadas OCR invalidas  │
│                                         │
│   [Tentar Novamente]  [Reportar Erro]  │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 02 - Opcoes de Exportacao de PDF

### UC Relacionado
- **UC03:** Exportar PDF Pesquisavel
- **Ator:** Usuario Autenticado

### Layout Desktop (Modal - Área de Conteúdo Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                  ┌─────────────────────────────────────────┐            │
│                  │ Exportar Documento                [×]   │            │
│                  ├─────────────────────────────────────────┤            │
│                  │                                         │            │
│                  │  Documento: Certidao #12345             │            │
│                  │  Tipo: Nascimento | Paginas: 2          │            │
│                  │                                         │            │
│                  │  Formato de Exportacao:                 │            │
│                  │                                         │            │
│                  │  ◉ PDF Pesquisavel (Recomendado)       │            │
│                  │     Imagem + texto selecionavel        │            │
│                  │     Tamanho: ~2.3 MB                   │            │
│                  │                                         │            │
│                  │  ○ PDF/A-2u (Arquivamento)             │            │
│                  │     Formato padrao preservacao digital │            │
│                  │     Tamanho: ~2.5 MB                   │            │
│                  │                                         │            │
│                  │  ○ PDF Simples (Apenas Imagem)         │            │
│                  │     Menor tamanho, sem texto           │            │
│                  │     Tamanho: ~1.8 MB                   │            │
│                  │                                         │            │
│                  │  ○ Imagem Original (TIFF)              │            │
│                  │     Alta resolucao, multiplas paginas  │            │
│                  │     Tamanho: ~8.5 MB                   │            │
│                  │                                         │            │
│                  │  ○ Imagem Comprimida (JPEG)            │            │
│                  │     Compressao maxima                  │            │
│                  │     Tamanho: ~1.2 MB                   │            │
│                  │                                         │            │
│                  │  ┌───────────────────────────────────┐ │            │
│                  │  │ Opcoes Adicionais                 │ │            │
│                  │  ├───────────────────────────────────┤ │            │
│                  │  │                                   │ │            │
│                  │  │ ☐ Incluir marca d'agua           │ │            │
│                  │  │   Texto: [Cartorio XYZ - Copia]  │ │            │
│                  │  │                                   │ │            │
│                  │  │ ☐ Proteger contra edicao         │ │            │
│                  │  │   Senha: [_______________]       │ │            │
│                  │  │                                   │ │            │
│                  │  │ ☑ Incluir metadados do cartorio  │ │            │
│                  │  │                                   │ │            │
│                  │  │ ☑ Registrar log de exportacao    │ │            │
│                  │  │                                   │ │            │
│                  │  └───────────────────────────────────┘ │            │
│                  │                                         │            │
│                  │  ┌───────────────────────────────────┐ │            │
│                  │  │ ℹ️ Sobre PDF Pesquisavel          │ │            │
│                  │  │                                   │ │            │
│                  │  │ • Permite busca por palavras      │ │            │
│                  │  │ • Texto selecionavel e copiavel  │ │            │
│                  │  │ • Baseado no OCR processado      │ │            │
│                  │  │ • Compativel com leitores padrao │ │            │
│                  │  └───────────────────────────────────┘ │            │
│                  │                                         │            │
│                  ├─────────────────────────────────────────┤            │
│                  │                                         │            │
│                  │         [Cancelar]      [Exportar]      │            │
│                  │                                         │            │
│                  └─────────────────────────────────────────┘            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validacao de Opcoes

```
┌─────────────────────────────────────────┐
│  ⚠️ Protecao por Senha                  │
│                                         │
│  Para proteger o PDF contra edicao,    │
│  defina uma senha de permissoes:       │
│                                         │
│  Senha: [_______________]              │
│  Confirmar: [_______________]          │
│                                         │
│  ✗ As senhas nao coincidem             │
│                                         │
└─────────────────────────────────────────┘
```

### Preview de Marca D'Agua

```
┌─────────────────────────────────────────┐
│  Preview da Marca D'Agua                │
├─────────────────────────────────────────┤
│                                         │
│           CARTORIO XYZ                  │
│           Copia Digital                 │
│       Exportado em 01/12/2025           │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │                                   │  │
│  │   [DOCUMENTO AQUI]                │  │
│  │                                   │  │
│  └───────────────────────────────────┘  │
│                                         │
│  Posicao: ○ Superior  ◉ Centro         │
│           ○ Inferior  ○ Rodape         │
│                                         │
│  Opacidade: [████████░░] 80%           │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Conversao em Lote

### UC Relacionado
- **UC04:** Converter em Lote
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Ferramentas > Conversao em Lote > PDF Pesquisavel  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Conversao para PDF Pesquisavel - Processamento em Lote         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  FILTROS DE SELECAO                                            │   │
│  │  ──────────────────                                            │   │
│  │                                                                 │   │
│  │  Status PDF: [Sem PDF Pesquisavel           ▼]                │   │
│  │  Status OCR: [Concluido                     ▼]                │   │
│  │                                                                 │   │
│  │  Periodo Registro:                                             │   │
│  │  De: [01/01/2020]  Ate: [31/12/2024]                          │   │
│  │                                                                 │   │
│  │  Tipo Documento: [Todos                     ▼]                │   │
│  │  Livro:          [Todos                     ▼]                │   │
│  │  Competencia:    [Todas                     ▼]                │   │
│  │                                                                 │   │
│  │  [Limpar Filtros]                          [🔍 Buscar]        │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  RESULTADO DA BUSCA                                            │   │
│  │  ──────────────────                                            │   │
│  │                                                                 │   │
│  │  Total Encontrado: 2.345 documentos                            │   │
│  │  Elegiveis (com OCR): 2.100 documentos                         │   │
│  │  Nao Elegiveis (sem OCR): 245 documentos                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ☑ Selecionar Todos os Elegiveis (2.100)                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Selecionados: 2.100 documentos                        │   │   │
│  │  │                                                         │   │   │
│  │  │  Distribuicao por Tipo:                                │   │   │
│  │  │  • Nascimento: 850 docs                                │   │   │
│  │  │  • Casamento: 620 docs                                 │   │   │
│  │  │  • Obito: 430 docs                                     │   │   │
│  │  │  • Outros: 200 docs                                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  CONFIGURACAO DA CONVERSAO                                     │   │
│  │  ─────────────────────────                                     │   │
│  │                                                                 │   │
│  │  Formato de Saida:                                             │   │
│  │  ◉ PDF/A-2u (Recomendado para arquivamento)                   │   │
│  │  ○ PDF Pesquisavel Padrao                                     │   │
│  │  ○ PDF/A-1b (Basico)                                          │   │
│  │                                                                 │   │
│  │  Qualidade de Imagem:                                          │   │
│  │  [Alta                              ▼]  DPI: 200              │   │
│  │                                                                 │   │
│  │  Compressao:                                                   │   │
│  │  [JPEG (Balanceada)                 ▼]                        │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────┐         │   │
│  │  │ Opcoes Avancadas                          [▼]     │         │   │
│  │  ├───────────────────────────────────────────────────┤         │   │
│  │  │                                                   │         │   │
│  │  │ ☐ Sobrescrever PDFs existentes                   │         │   │
│  │  │ ☑ Manter arquivo original apos conversao         │         │   │
│  │  │ ☑ Validar conformidade PDF/A                     │         │   │
│  │  │ ☑ Incluir metadados XMP                          │         │   │
│  │  │ ☐ Gerar relatorio detalhado por documento        │         │   │
│  │  │ ☑ Notificar via email ao concluir                │         │   │
│  │  │                                                   │         │   │
│  │  │ Prioridade: [Normal              ▼]             │         │   │
│  │  │                                                   │         │   │
│  │  │ Executar: ◉ Imediatamente  ○ Agendar            │         │   │
│  │  │                                                   │         │   │
│  │  └───────────────────────────────────────────────────┘         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📊 ESTIMATIVAS                                          │   │   │
│  │  │                                                         │   │   │
│  │  │ Tempo Estimado: ~3 horas 30 minutos                    │   │   │
│  │  │ Espaco Necessario: ~4.2 GB                             │   │   │
│  │  │ Velocidade Media: 10-12 docs/min                       │   │   │
│  │  │                                                         │   │   │
│  │  │ Inicio Previsto: 01/12/2025 10:30                      │   │   │
│  │  │ Termino Previsto: 01/12/2025 14:00                     │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Iniciar Conversao]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Confirmacao de Inicio

```
┌─────────────────────────────────────────┐
│ Confirmar Conversao em Lote       [×]   │
├─────────────────────────────────────────┤
│                                         │
│  ⚠️ Confirmacao Necessaria              │
│                                         │
│  Voce esta prestes a iniciar a         │
│  conversao em lote de:                 │
│                                         │
│  • Total: 2.100 documentos             │
│  • Formato: PDF/A-2u                   │
│  • Tempo estimado: ~3h 30min           │
│  • Espaco necessario: ~4.2 GB          │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ ✓ Espaco em disco verificado      │  │
│  │ ✓ Recursos do sistema disponiveis │  │
│  │ ⚠️ Processo executara em background│  │
│  └───────────────────────────────────┘  │
│                                         │
│  Esta operacao pode consumir recursos │
│  do servidor. Recomendamos executar   │
│  fora do horario comercial.           │
│                                         │
│  Deseja continuar?                     │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│     [Cancelar]    [Sim, Iniciar]        │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Monitoramento de Conversao em Lote

### UC Relacionado
- **UC04:** Converter em Lote
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Ferramentas > Conversao em Lote > Lote #789        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Conversao Lote #789 - Em Andamento                      [↻]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Status: ● Processando                                         │   │
│  │  Iniciado: 01/12/2025 10:30:15                                 │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ PROGRESSO GERAL                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  [████████████████░░░░] 80%                            │   │   │
│  │  │                                                         │   │   │
│  │  │  1.680 de 2.100 documentos processados                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌──────────────────┬──────────────────┬──────────────────┐   │   │
│  │  │ TOTAL            │ SUCESSO          │ FALHAS           │   │   │
│  │  ├──────────────────┼──────────────────┼──────────────────┤   │   │
│  │  │ 2.100            │ 1.670            │ 10               │   │   │
│  │  │                  │ (99.4%)          │ (0.6%)           │   │   │
│  │  └──────────────────┴──────────────────┴──────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ METRICAS DE PERFORMANCE                                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Velocidade Atual: 12 docs/min                         │   │   │
│  │  │  Velocidade Media: 11 docs/min                         │   │   │
│  │  │                                                         │   │   │
│  │  │  Tempo Decorrido: 2h 32min                             │   │   │
│  │  │  Tempo Restante: ~35 minutos                           │   │   │
│  │  │  Termino Previsto: 13:45                               │   │   │
│  │  │                                                         │   │   │
│  │  │  Espaco Usado: 3.4 GB                                  │   │   │
│  │  │  Espaco Estimado Total: 4.2 GB                         │   │   │
│  │  │                                                         │   │   │
│  │  │  Uso CPU: [████████░░] 80%                             │   │   │
│  │  │  Uso Memoria: [██████░░░░] 60%                         │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ PROCESSAMENTO POR TIPO                                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Nascimento:  [████████████████] 850/850  ✓            │   │   │
│  │  │  Casamento:   [████████████░░░░] 495/620  ●            │   │   │
│  │  │  Obito:       [░░░░░░░░░░░░░░░░]   0/430  ○            │   │   │
│  │  │  Outros:      [░░░░░░░░░░░░░░░░]   0/200  ○            │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ DOCUMENTO ATUAL                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  #14523 - Certidao de Casamento                        │   │   │
│  │  │  Tipo: Casamento | Livro: B | Folha: 89v              │   │   │
│  │  │                                                         │   │   │
│  │  │  Etapa: Gerando camada de texto... [██████░░] 75%     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠️ FALHAS RECENTES (10)                                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  #12345 - OCR incompleto (faltam coordenadas)          │   │   │
│  │  │  #12678 - Imagem corrompida                            │   │   │
│  │  │  #13021 - Falha ao embutir fontes                      │   │   │
│  │  │  #13456 - Timeout na conversao                         │   │   │
│  │  │  #14002 - Arquivo fonte nao encontrado                 │   │   │
│  │  │                                                         │   │   │
│  │  │  [Ver Todas as Falhas]                                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Pausar]  [Cancelar Lote]  [Ver Log Completo]  [Exportar]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Pausado

```
┌─────────────────────────────────────────────────────────────┐
│ Conversao Lote #789 - Pausado                        [↻]    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Status: ⏸️ Pausado pelo usuario                            │
│  Pausado em: 01/12/2025 12:15:30                           │
│                                                             │
│  Progresso: [████████████████░░░░] 80%                     │
│  Processados ate o momento: 1.680 de 2.100                 │
│                                                             │
│  Tempo Decorrido: 2h 32min                                 │
│  Restante Estimado: ~35 minutos                            │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ℹ️ Processo Pausado                                 │   │
│  │                                                     │   │
│  │ O processamento foi pausado e pode ser             │   │
│  │ retomado a qualquer momento. Os documentos         │   │
│  │ ja processados estao salvos.                       │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  [Retomar]  [Cancelar Lote]  [Ver Processados]            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Estado: Concluido

```
┌─────────────────────────────────────────────────────────────┐
│ Relatorio - Conversao Lote #789                      [↻]    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Status: ✓ Concluido com Sucesso                           │
│  Iniciado: 01/12/2025 10:30:15                             │
│  Finalizado: 01/12/2025 14:05:42                           │
│  Duracao Total: 3h 35min                                   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ RESULTADO FINAL                                     │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │                                                     │   │
│  │  Total Processados: 2.100                          │   │
│  │  Sucesso: 2.090 (99.5%)  ✓                         │   │
│  │  Falhas: 10 (0.5%)       ✗                         │   │
│  │                                                     │   │
│  │  Velocidade Media: 11 docs/min                     │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ESPACO E ARMAZENAMENTO                              │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │                                                     │   │
│  │  Tamanho Total Gerado: 4.1 GB                      │   │
│  │  Tamanho Medio por Doc: 2.0 MB                     │   │
│  │  Espaco Liberado (originais): 0 GB                 │   │
│  │    (originais mantidos conforme config)            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ESTATISTICAS POR TIPO                               │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │                                                     │   │
│  │  Nascimento:  850/850  (100%)  ✓                   │   │
│  │  Casamento:   620/620  (100%)  ✓                   │   │
│  │  Obito:       426/430  (99.1%) ⚠️ 4 falhas         │   │
│  │  Outros:      194/200  (97.0%) ⚠️ 6 falhas         │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ⚠️ FALHAS DETALHADAS (10)                           │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │                                                     │   │
│  │  #12345 - OCR incompleto (sem coordenadas)         │   │
│  │  #12678 - Imagem corrompida                        │   │
│  │  #13021 - Falha ao embutir fontes                  │   │
│  │  #13456 - Timeout na conversao (>5min)             │   │
│  │  #14002 - Arquivo fonte nao encontrado             │   │
│  │  #14567 - Erro de validacao PDF/A                  │   │
│  │  #15234 - Memoria insuficiente                     │   │
│  │  #15789 - Formato de imagem nao suportado          │   │
│  │  #16123 - Metadados XMP invalidos                  │   │
│  │  #16890 - Disco cheio (temporariamente)            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ 📊 QUALIDADE DOS PDFs GERADOS                       │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │                                                     │   │
│  │  Conformidade PDF/A: 2.090/2.090 (100%)            │   │
│  │  Taxa de Compressao Media: 42%                     │   │
│  │  Resolucao Media: 200 DPI                          │   │
│  │  Fontes Embutidas: 100%                            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  [Exportar Relatorio PDF]  [Exportar CSV]                 │
│  [Reprocessar Falhas]      [Fechar]                       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Visualizacao de PDF Pesquisavel

### UC Relacionado
- **UC03:** Exportar PDF Pesquisavel
- **Ator:** Usuario Autenticado

### Layout Desktop com Visualizador PDF (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Certidoes > #12345 > Preview PDF      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Certidao #12345 - PDF Pesquisavel                   [↻] [×]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Controles ──────────────────────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  [← Anterior]  Pagina: [1] de 2  [Proximo →]           │   │   │
│  │  │                                                          │   │   │
│  │  │  Zoom: [- 75% +]  [Ajustar] [Largura] [Altura]         │   │   │
│  │  │                                                          │   │   │
│  │  │  [🔍 Buscar no PDF: _______________] [Buscar]           │   │   │
│  │  │                                                          │   │   │
│  │  │  [⬇️ Baixar]  [🖨️ Imprimir]  [📧 Enviar]  [🔗 Compartilhar] │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │                                                         │   │   │
│  │  │                                                         │   │   │
│  │  │              VISUALIZADOR DE PDF                        │   │   │
│  │  │                                                         │   │   │
│  │  │   ┌─────────────────────────────────────────────┐       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │         CERTIDAO DE NASCIMENTO              │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │   Aos quinze dias do mes de marco...       │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │   Nome: Jose da Silva                      │       │   │   │
│  │  │   │   Filiacao: Maria Silva e Joao Silva      │       │   │   │
│  │  │   │   Nascimento: 10/03/2023                   │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │   [Texto completo do documento...]         │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   │   ___________________________              │       │   │   │
│  │  │   │   Assinatura do Oficial                    │       │   │   │
│  │  │   │                                             │       │   │   │
│  │  │   └─────────────────────────────────────────────┘       │   │   │
│  │  │                                                         │   │   │
│  │  │   ℹ️ Texto selecionavel e pesquisavel                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📋 INFORMACOES DO PDF                                   │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Formato: PDF/A-2u                                     │   │   │
│  │  │  Versao PDF: 1.7                                       │   │   │
│  │  │  Tamanho: 2.3 MB                                       │   │   │
│  │  │  Paginas: 2                                            │   │   │
│  │  │  Resolucao: 200 DPI                                    │   │   │
│  │  │  Compressao: JPEG                                      │   │   │
│  │  │                                                         │   │   │
│  │  │  ✓ Texto pesquisavel                                   │   │   │
│  │  │  ✓ Conforme PDF/A                                      │   │   │
│  │  │  ✓ Metadados XMP                                       │   │   │
│  │  │  ✓ Fontes embutidas                                    │   │   │
│  │  │                                                         │   │   │
│  │  │  Gerado: 15/03/2023 14:30:25                           │   │   │
│  │  │  Por: Sistema GED (OCR + Conversao)                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Busca no PDF

```
┌─────────────────────────────────────────┐
│  🔍 Buscar no PDF: Silva                │
│                                         │
│  Resultados: 3 ocorrencias encontradas  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ Pagina 1 (2 resultados)           │  │
│  │ • "Jose da Silva" - linha 4       │  │
│  │ • "Maria Silva" - linha 5         │  │
│  │                                   │  │
│  │ Pagina 2 (1 resultado)            │  │
│  │ • "Silva" - linha 12              │  │
│  └───────────────────────────────────┘  │
│                                         │
│  [Anterior]  [Proximo]  [Fechar]       │
│                                         │
└─────────────────────────────────────────┘
```

---

## Modal - Confirmacao de Download

### Download Multiplo

```
                ┌─────────────────────────────────────┐
                │ Preparando Download           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Voce selecionou 5 documentos      │
                │  para download em PDF pesquisavel.  │
                │                                     │
                │  Os arquivos serao compactados     │
                │  em um arquivo ZIP.                │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Tamanho estimado: ~12 MB    │    │
                │  │ Formato: ZIP                │    │
                │  │ Conteudo: 5 PDFs            │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Nome do arquivo:                   │
                │  [certidoes_12345_12349.zip__]     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Baixar ZIP]      │
                │                                     │
                └─────────────────────────────────────┘
```

### Download Sucesso

```
                ┌─────────────────────────────────────┐
                │ Download Concluido!           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Arquivo baixado com sucesso!       │
                │                                     │
                │  certidao_12345.pdf                 │
                │  Tamanho: 2.3 MB                   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ O download foi registrado│    │
                │  │   no log de auditoria.      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Abrir Pasta]      [Fechar]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Erro de Download

```
                ┌─────────────────────────────────────┐
                │ Erro no Download              [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Nao foi possivel baixar o arquivo. │
                │                                     │
                │  Erro: PDF ainda esta sendo gerado. │
                │  Tente novamente em alguns minutos. │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes tecnicos:          │    │
                │  │ HTTP 202 Accepted           │    │
                │  │ pdf_generation_in_progress  │    │
                │  │ Progresso: 45%              │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Fechar]    [Verificar Status]     │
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
│                                  │ ✓ PDF Gerado!  │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ PDF gerado!    │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Geracao:
┌─────────────────────────────────┐
│ ✓ PDF pesquisavel gerado!       │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Download:
┌─────────────────────────────────┐
│ ✓ Download concluido (2.3 MB)   │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Lote:
┌─────────────────────────────────┐
│ ✓ Conversao em lote iniciada    │
│ Processando 2.100 documentos    │
│ [×]                             │
└─────────────────────────────────┘

Erro - Geracao:
┌─────────────────────────────────┐
│ ✗ Erro ao gerar PDF             │
│ OCR incompleto                  │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Espaco:
┌─────────────────────────────────┐
│ ⚠ Espaco em disco baixo         │
│ Apenas 1.2 GB disponiveis       │
│ [×]                             │
└─────────────────────────────────┘

Info - Fila:
┌─────────────────────────────────┐
│ ℹ️ PDF adicionado a fila         │
│ Posicao: 3 (tempo: ~5 min)      │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Indicador de Status PDF

```
┌─────────────────────────────────┐
│ Status do PDF Pesquisavel       │
├─────────────────────────────────┤
│                                 │
│ ✓ Disponivel                    │
│ Gerado: 15/03/2023 14:30       │
│ Formato: PDF/A-2u              │
│ Tamanho: 2.3 MB                │
│                                 │
│ [Baixar] [Visualizar]          │
│                                 │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ Status do PDF Pesquisavel       │
├─────────────────────────────────┤
│                                 │
│ ⏳ Em Processamento             │
│ Progresso: 45%                 │
│ Tempo restante: ~2 min         │
│                                 │
│ [Cancelar]                     │
│                                 │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ Status do PDF Pesquisavel       │
├─────────────────────────────────┤
│                                 │
│ ○ Nao Disponivel                │
│ OCR necessario                 │
│                                 │
│ [Processar OCR]                │
│                                 │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ Status do PDF Pesquisavel       │
├─────────────────────────────────┤
│                                 │
│ ✗ Erro na Geracao               │
│ Falha: Coordenadas invalidas   │
│ Em: 15/03/2023 14:30           │
│                                 │
│ [Tentar Novamente] [Detalhes]  │
│                                 │
└─────────────────────────────────┘
```

### Progress Card (Conversao)

```
┌─────────────────────────────────────────┐
│ Documento #12345                        │
├─────────────────────────────────────────┤
│                                         │
│ Etapa 1: Carregando imagem...   ✓      │
│ Etapa 2: Carregando texto OCR... ✓     │
│ Etapa 3: Mapeando coordenadas... ●     │
│   [████████████░░░░] 75%               │
│ Etapa 4: Gerando PDF...          ○     │
│ Etapa 5: Validando conformidade  ○     │
│                                         │
│ Tempo decorrido: 25s                   │
│ Tempo estimado: 8s                     │
│                                         │
└─────────────────────────────────────────┘
```

### Timeline de Processamento

```
  ●───────────────────────────────────────
  │ 15/03/2023 14:28:15
  │ Documento enviado para conversao
  │
  ●───────────────────────────────────────
  │ 15/03/2023 14:28:20
  │ OCR carregado (850 palavras)
  │
  ●───────────────────────────────────────
  │ 15/03/2023 14:28:45
  │ Camada de texto criada
  │
  ●───────────────────────────────────────
  │ 15/03/2023 14:29:10
  │ PDF/A gerado (2.3 MB)
  │
  ●───────────────────────────────────────
  │ 15/03/2023 14:29:30
  │ Validacao concluida - ✓ Conforme
  │
  ●───────────────────────────────────────
  │ 15/03/2023 14:29:35
  │ PDF disponibilizado para download
```

### Comparacao de Formatos

```
┌─────────────────────────────────────────────────────────────┐
│ Comparacao de Formatos de Exportacao                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Formato         Tamanho  Pesquisa  Selecao  Arquivamento   │
│ ──────────────  ───────  ────────  ───────  ─────────────  │
│                                                             │
│ PDF Pesquisavel  2.3 MB    ✓         ✓         ○          │
│ PDF/A-2u         2.5 MB    ✓         ✓         ✓          │
│ PDF Simples      1.8 MB    ✗         ✗         ○          │
│ TIFF             8.5 MB    ✗         ✗         ✓          │
│ JPEG             1.2 MB    ✗         ✗         ✗          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Validacao PDF/A

```
┌─────────────────────────────────────────┐
│ Validacao de Conformidade PDF/A        │
├─────────────────────────────────────────┤
│                                         │
│ ✓ Versao PDF: 1.7                      │
│ ✓ Nivel: PDF/A-2u                      │
│ ✓ Fontes: Todas embutidas              │
│ ✓ Cores: Perfil ICC presente           │
│ ✓ Metadados: XMP valido                │
│ ✓ Transparencia: Achatada              │
│ ✓ Criptografia: Ausente                │
│ ✓ JavaScript: Ausente                  │
│                                         │
│ Validador: VeraPDF 1.22                │
│ Status: ✓ CONFORME                      │
│                                         │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Validacao de Conformidade PDF/A        │
├─────────────────────────────────────────┤
│                                         │
│ ✓ Versao PDF: 1.7                      │
│ ✓ Nivel: PDF/A-2u                      │
│ ✗ Fontes: 2 nao embutidas              │
│ ✓ Cores: Perfil ICC presente           │
│ ⚠ Metadados: XMP com avisos            │
│ ✓ Transparencia: Achatada              │
│ ✓ Criptografia: Ausente                │
│ ✓ JavaScript: Ausente                  │
│                                         │
│ Validador: VeraPDF 1.22                │
│ Status: ✗ NAO CONFORME                  │
│                                         │
│ [Ver Detalhes]  [Tentar Corrigir]     │
│                                         │
└─────────────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Visualizador PDF

#### Desktop (Dual Pane)
```
┌────────────────┬──────────────────┐
│                │                  │
│   Thumbnail    │   PDF Viewer     │
│   Pagina 1     │   [Documento]    │
│   Pagina 2     │                  │
│                │                  │
└────────────────┴──────────────────┘
```

#### Tablet (Single Pane com Drawer)
```
┌──────────────────────────────────┐
│  [☰]  PDF Viewer                 │
│                                  │
│       [Documento]                │
│                                  │
│  [1] [2]  Navegacao              │
└──────────────────────────────────┘
```

#### Mobile (Stack)
```
┌──────────────┐
│  Controles   │
│  [← 1/2 →]   │
├──────────────┤
│              │
│  [Doc]       │
│              │
├──────────────┤
│  [Baixar]    │
└──────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre controles
Shift+Tab : Volta campo anterior
Enter     : Confirma download/exportacao
Esc       : Fecha modal
Ctrl+F    : Buscar no PDF
Ctrl+P    : Imprimir
Ctrl+S    : Salvar/Baixar
+/-       : Zoom in/out
Setas     : Navegar paginas
```

### Leitores de Tela

```
Documento PDF Pesquisavel
- Formato: PDF/A-2u
- Paginas: 2
- Tamanho: 2.3 megabytes
- Status: Disponivel para download
- Botao: Baixar PDF
- Botao: Visualizar PDF
- Texto pesquisavel: Sim
- Conformidade PDF/A: Validada
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **PDF Generation:** PyPDF2, ReportLab, Ghostscript
- **PDF/A Validation:** VeraPDF
- **PDF Viewer:** PDF.js, React-PDF
- **OCR Integration:** Tesseract OCR
- **Queue Management:** Celery, RabbitMQ

### Bibliotecas de Conversao
- **Python:**
  - `pypdf` - Manipulacao PDF
  - `reportlab` - Geracao PDF
  - `pikepdf` - Edicao PDF
  - `img2pdf` - Imagem para PDF
  - `ocrmypdf` - OCR + PDF sandwich

- **Validacao:**
  - `verapdf` - Validador PDF/A oficial
  - `pdfid` - Analise estrutura PDF

### Padrões PDF/A
- **PDF/A-1b:** Reprodução visual (básico)
- **PDF/A-1a:** Acessibilidade + estrutura
- **PDF/A-2u:** Unicode + pesquisa (recomendado)
- **PDF/A-3:** Permite anexos

### Boas Práticas
- [ ] Gerar PDF em background (async)
- [ ] Cache de PDFs gerados
- [ ] Validacao automatica de conformidade
- [ ] Fallback para PDF simples se falhar
- [ ] Monitoramento de espaco em disco
- [ ] Queue para conversoes em lote
- [ ] Retry automatico em falhas temporarias
- [ ] Log detalhado de cada conversao
- [ ] Metadados XMP completos
- [ ] Fontes sempre embutidas
- [ ] Perfil ICC para cores
- [ ] Limite de timeout (5 min/documento)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial - wireframes completos |
