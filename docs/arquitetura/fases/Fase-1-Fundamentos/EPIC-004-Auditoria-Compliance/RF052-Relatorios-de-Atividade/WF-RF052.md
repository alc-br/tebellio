# Wireframes - RF052

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF052 - Relatorios de Atividade]
**UC Relacionado:** [UC-RF052]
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
[Tela 01 - Dashboard de Atividade]
         │
         ├─→ [Gerar Relatório] ──→ [Tela 02 - Gerar sob Demanda]
         │                                   │
         │                                   └─→ [Gerar] ──→ [Tela 04 - Preview]
         │
         ├─→ [Configurar] ──→ [Tela 03 - Configurar Relatório Automático]
         │                            │
         │                            └─→ [Salvar] ──→ [Tela 01]
         │
         └─→ [Histórico] ──→ [Tela 05 - Consultar Relatórios Gerados]
```

---

## Tela 01 - Dashboard de Atividade

### UC Relacionado
- **UC03:** Visualizar Dashboard de Atividade
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Dashboard de Atividade                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  Período: [Hoje      ▼]  Competência: [Todas     ▼]            │   │
│  │                                                                 │   │
│  │  ○ Hoje  ○ 7 dias  ◉ 30 dias  ○ Customizado                   │   │
│  │                                                                 │   │
│  │  Atualização: ◉ Tempo real (5s)  ○ Manual  [🔄 Atualizar]     │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐         │
│  │ Atos Hoje    │ Usuários     │ Uploads Hoje │ Erros 24h    │         │
│  │              │ Online       │              │              │         │
│  │      45      │      8       │     123      │      2       │         │
│  │  ↑ +12% vs   │  ↑ +2 vs     │  ↓ -5% vs    │  ✓ Normal    │         │
│  │  ontem       │  média       │  média       │              │         │
│  └──────────────┴──────────────┴──────────────┴──────────────┘         │
│                                                                         │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐         │
│  │ Storage      │ Tempo Médio  │ Acessos Hoje │ Taxa Sucesso │         │
│  │ Utilizado    │ Operação     │              │              │         │
│  │  68% (6.8GB) │    2.3s      │     156      │    99.2%     │         │
│  │  [████░░] 75%│  ✓ < SLA 3s  │  ↑ +8% vs    │  ✓ > 99%     │         │
│  │  de 10GB     │              │  média       │              │         │
│  └──────────────┴──────────────┴──────────────┴──────────────┘         │
│                                                                         │
│  ┌─────────────────────────────────────┬─────────────────────────┐     │
│  │ Atividade por Hora (Últimas 24h)    │ Atos por Competência    │     │
│  │                                     │                         │     │
│  │  50┤                          ╭╮    │   CIVIL    ████████ 45% │     │
│  │  40┤              ╭╮          ││    │   NOTAS    █████ 30%    │     │
│  │  30┤        ╭╮    ││    ╭╮    ││    │   IMOVEIS  ███ 25%      │     │
│  │  20┤    ╭╮  ││    ││    ││    ││    │                         │     │
│  │  10┤    ││  ││╭╮  ││╭╮  ││╭╮  ││    │   Total: 180 atos       │     │
│  │   0└────┴┴──┴┴┴┴──┴┴┴┴──┴┴┴┴──┴┴    │                         │     │
│  │     00h  06h  12h  18h  24h         │                         │     │
│  └─────────────────────────────────────┴─────────────────────────┘     │
│                                                                         │
│  ┌─────────────────────────────────────┬─────────────────────────┐     │
│  │ Top 5 Usuários Mais Ativos          │ Erros Recentes          │     │
│  │                                     │                         │     │
│  │  João Silva      ████████ 45 atos   │ ⚠ Upload falhou         │     │
│  │  Maria Santos    ██████ 32 atos     │   15:42 - user_42       │     │
│  │  Pedro Costa     █████ 28 atos      │                         │     │
│  │  Ana Oliveira    ████ 21 atos       │ ⚠ Timeout na busca      │     │
│  │  Carlos Souza    ███ 18 atos        │   14:28 - user_15       │     │
│  │                                     │                         │     │
│  │  [Ver Detalhes]                     │  [Ver Todos os Erros]   │     │
│  └─────────────────────────────────────┴─────────────────────────┘     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Tendência Semanal                                               │   │
│  │                                                                 │   │
│  │ 200┤                                           ╭────╮           │   │
│  │ 150┤                          ╭────╮          │    │           │   │
│  │ 100┤         ╭────╮          │    │          │    │           │   │
│  │  50┤  ╭────╮ │    │  ╭────╮  │    │  ╭────╮  │    │           │   │
│  │   0└──┴────┴─┴────┴──┴────┴──┴────┴──┴────┴──┴────┴───        │   │
│  │      Seg    Ter    Qua    Qui    Sex    Sab    Dom             │   │
│  │                                                                 │   │
│  │  ─── Atos  ─ ─ Uploads                                         │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [Personalizar Dashboard]  [Exportar Dashboard]  [🔍 Gerar Relatório]  │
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
│ Dashboard de Atividade    │
│                           │
│ Período: [Hoje     ▼]     │
│ Competência: [Todas ▼]    │
│                           │
│ ┌───────────────────────┐ │
│ │ Atos Hoje            │ │
│ │      45              │ │
│ │  ↑ +12% vs ontem     │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Usuários Online      │ │
│ │       8              │ │
│ │  ↑ +2 vs média       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Uploads Hoje         │ │
│ │      123             │ │
│ │  ↓ -5% vs média      │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Erros 24h            │ │
│ │       2              │ │
│ │  ✓ Normal            │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Atividade Hora       │ │
│ │                      │ │
│ │ 50┤          ╭╮      │ │
│ │ 25┤    ╭╮    ││      │ │
│ │  0└────┴┴────┴┴      │ │
│ │   06h  12h  18h      │ │
│ └───────────────────────┘ │
│                           │
│ [Personalizar]            │
│ [Exportar]                │
│ [Gerar Relatório]         │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│    ⏳ Carregando dashboard...   │
│                                 │
│    [████████░░░░] 60%           │
│                                 │
│    Coletando métricas...        │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│         📊                      │
│   Nenhuma atividade registrada  │
│   no período selecionado        │
│                                 │
│   Selecione outro período ou    │
│   aguarde novas atividades      │
│                                 │
│   [Selecionar Período]          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar métricas   │
│                                 │
│   Não foi possível conectar ao  │
│   serviço de métricas.          │
│                                 │
│   [Tentar Novamente]            │
│   [Usar Dados em Cache]         │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Gerar Relatório sob Demanda

### UC Relacionado
- **UC02:** Gerar Relatorio sob Demanda
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Gerar Relatório                       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Gerar Relatório sob Demanda                              [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  Tipo de Relatório *                                           │   │
│  │  [Selecione o tipo de relatório                       ▼]       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ○ Atividade Diária                              │           │   │
│  │  │   Resumo das operações: atos, uploads, acessos  │           │   │
│  │  │                                                 │           │   │
│  │  │ ○ Acessos                                       │           │   │
│  │  │   Logins, falhas, IPs, dispositivos             │           │   │
│  │  │                                                 │           │   │
│  │  │ ○ Uploads                                       │           │   │
│  │  │   Documentos carregados: quantidade, tamanho    │           │   │
│  │  │                                                 │           │   │
│  │  │ ◉ Erros                                         │           │   │
│  │  │   Erros e exceções: frequência, tipos, impacto  │           │   │
│  │  │                                                 │           │   │
│  │  │ ○ Usuários                                      │           │   │
│  │  │   Atividade por usuário: ações, tempo online    │           │   │
│  │  │                                                 │           │   │
│  │  │ ○ Segurança                                     │           │   │
│  │  │   Eventos de segurança: bloqueios, alertas      │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Período *                                                     │   │
│  │  ○ Hoje  ○ Ontem  ◉ Esta Semana  ○ Este Mês  ○ Customizado   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Período Customizado                             │           │   │
│  │  │                                                 │           │   │
│  │  │  Data Início *     Data Fim *                   │           │   │
│  │  │  [25/11/2025]      [01/12/2025]                 │           │   │
│  │  │  [📅]              [📅]                         │           │   │
│  │  │                                                 │           │   │
│  │  │  ℹ️ Período máximo: 1 ano                       │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Filtros Avançados                                             │   │
│  │                                                                 │   │
│  │  Competência                                                   │   │
│  │  [Todas as competências                           ▼]           │   │
│  │  □ CIVIL  □ NOTAS  □ IMOVEIS                                  │   │
│  │                                                                 │   │
│  │  Usuário                                                       │   │
│  │  [Todos os usuários                               ▼]           │   │
│  │  [_____________________________________] [🔍]                  │   │
│  │                                                                 │   │
│  │  Nível de Detalhe                                             │   │
│  │  ◉ Resumido    ○ Detalhado                                    │   │
│  │                                                                 │   │
│  │  Formato de Saída *                                           │   │
│  │  [PDF                                             ▼]           │   │
│  │  ○ PDF (Documento formatado)                                  │   │
│  │  ○ Excel (Planilha com dados)                                 │   │
│  │  ○ HTML (Visualização online)                                 │   │
│  │  ○ CSV (Dados brutos para integração)                         │   │
│  │                                                                 │   │
│  │  Opções Adicionais                                            │   │
│  │  ☑ Incluir gráficos                                           │   │
│  │  ☐ Enviar por e-mail após gerar                               │   │
│  │  ☐ Salvar parâmetros como modelo                              │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📧 Enviar por E-mail                            │           │   │
│  │  │                                                 │           │   │
│  │  │  Destinatários (separar por vírgula)           │           │   │
│  │  │  [admin@cartorio.com.br________________]        │           │   │
│  │  │  [__________________________________]           │           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Incluir resumo no corpo do e-mail           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Estimativa de Geração                        │           │   │
│  │  │                                                 │           │   │
│  │  │ • Período: 7 dias (25/11 a 01/12/2025)         │           │   │
│  │  │ • Tipo: Relatório de Erros                     │           │   │
│  │  │ • Tamanho estimado: ~500 KB                    │           │   │
│  │  │ • Tempo estimado: 30-45 segundos               │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]    [Salvar Modelo]    [Gerar Relatório]   │   │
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
│ Gerar Relatório           │
│                           │
│ Tipo *                    │
│ [Selecione      ▼]        │
│                           │
│ ○ Atividade Diária        │
│ ○ Acessos                 │
│ ○ Uploads                 │
│ ◉ Erros                   │
│ ○ Usuários                │
│ ○ Segurança               │
│                           │
│ Período *                 │
│ ○ Hoje                    │
│ ○ Ontem                   │
│ ◉ Esta Semana             │
│ ○ Este Mês                │
│ ○ Customizado             │
│                           │
│ [▼ Filtros Avançados]     │
│                           │
│ Formato *                 │
│ [PDF            ▼]        │
│                           │
│ ☑ Incluir gráficos        │
│ ☐ Enviar por e-mail       │
│                           │
│ [Cancelar]                │
│ [Gerar Relatório]         │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Gerando Relatório
```
┌─────────────────────────────────────────┐
│                                         │
│    Gerando Relatório...                 │
│                                         │
│    [████████████████░░░░] 80%           │
│                                         │
│    Coletando dados de erros...          │
│    Processando 1.234 registros          │
│                                         │
│    Por favor, aguarde.                  │
│    Não feche esta janela.               │
│                                         │
│    Tempo estimado: 15 segundos          │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Período Muito Longo
```
┌─────────────────────────────────────────┐
│ ⚠ Atenção: Período Muito Longo    [×]  │
├─────────────────────────────────────────┤
│                                         │
│  O período selecionado é muito longo:   │
│  • 368 dias (01/01/2025 a 01/12/2025)   │
│                                         │
│  Isso pode resultar em:                 │
│  • Tempo de geração longo (> 5 min)     │
│  • Arquivo muito grande (> 50 MB)       │
│  • Possível timeout                     │
│                                         │
│  Recomendações:                         │
│  ☑ Gerar em background                  │
│  ☑ Notificar por e-mail ao concluir     │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│   [Reduzir Período]  [Gerar Mesmo Assim]│
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Sem Dados
```
┌─────────────────────────────────────────┐
│ ℹ️ Nenhum Dado Encontrado          [×]  │
├─────────────────────────────────────────┤
│                                         │
│  Não há dados de erros para o período:  │
│                                         │
│  • 25/11/2025 a 01/12/2025              │
│  • Competência: Todas                   │
│  • Usuário: Todos                       │
│                                         │
│  ✓ Parabéns! Nenhum erro registrado     │
│    no período selecionado.              │
│                                         │
│  Sugestões:                             │
│  • Selecione outro período              │
│  • Escolha outro tipo de relatório      │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│    [Alterar Período]  [Escolher Outro]  │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Configurar Relatório Automático

### UC Relacionado
- **UC01:** Configurar Relatorio Automatico
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Configurações                         │
│                                                            [+ Novo]     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configurações de Relatórios Automáticos                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Relatórios Configurados                                       │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐    │   │
│  │  │ ● │ Tipo      │ Periodicidade │ Horário │ Status │ Ações│    │   │
│  │  ├───┼───────────┼───────────────┼─────────┼────────┼──────┤    │   │
│  │  │ ☑ │ Atividade │ Diário        │ 06:00   │ ● Ativo│ [✏️][🗑️]│    │   │
│  │  │   │ Diária    │               │         │        │ [⚙️][📧]│    │   │
│  │  │   │           │ Destinatários: admin@cartorio.com.br       │    │   │
│  │  │   │           │ Formato: PDF  │ Última exec: 01/12 06:00  │    │   │
│  │  ├───┼───────────┼───────────────┼─────────┼────────┼──────┤    │   │
│  │  │ ☑ │ Acessos   │ Semanal       │ Segunda │ ● Ativo│ [✏️][🗑️]│    │   │
│  │  │   │           │               │ 06:00   │        │ [⚙️][📧]│    │   │
│  │  │   │           │ Destinatários: admin@cartorio, ti@cart..  │    │   │
│  │  │   │           │ Formato: Excel│ Última exec: 25/11 06:00 │    │   │
│  │  ├───┼───────────┼───────────────┼─────────┼────────┼──────┤    │   │
│  │  │ ☐ │ Erros     │ Mensal        │ Dia 1   │ ○ Pausa│ [✏️][🗑️]│    │   │
│  │  │   │           │               │ 06:00   │        │ [⚙️][📧]│    │   │
│  │  │   │           │ Destinatários: dev@cartorio.com.br        │    │   │
│  │  │   │           │ Formato: PDF  │ Última exec: 01/11 06:00 │    │   │
│  │  └────────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  [Ações em lote ▼]                                             │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Nova Configuração de Relatório Automático               [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Configurações Básicas                                         │   │
│  │                                                                 │   │
│  │  Tipo de Relatório *                                           │   │
│  │  [Atividade Diária                                    ▼]       │   │
│  │  Opções: Atividade, Acessos, Uploads, Erros, Usuários, Seg.   │   │
│  │                                                                 │   │
│  │  Periodicidade *                                               │   │
│  │  ◉ Diário    ○ Semanal    ○ Mensal                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configuração: Diário                            │           │   │
│  │  │                                                 │           │   │
│  │  │  Horário de Execução *                          │           │   │
│  │  │  [06:00] [🕐]                                   │           │   │
│  │  │                                                 │           │   │
│  │  │  Dados Incluídos: Últimas 24 horas             │           │   │
│  │  │  Execução: Todos os dias às 06:00              │           │   │
│  │  │  Próxima execução: 02/12/2025 06:00            │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Formato de Saída *                                            │   │
│  │  [PDF                                             ▼]           │   │
│  │  ○ PDF  ○ Excel  ○ HTML  ○ CSV                                │   │
│  │                                                                 │   │
│  │  Destinatários *                                               │   │
│  │  [admin@cartorio.com.br_______________________________]        │   │
│  │  [_________________________________________________]  [+ E-mail]│   │
│  │  ℹ️ Separe múltiplos e-mails por vírgula ou use [+ E-mail]     │   │
│  │                                                                 │   │
│  │  Tags de E-mail:                                               │   │
│  │  ● admin@cartorio.com.br  [×]                                  │   │
│  │  ● ti@cartorio.com.br     [×]                                  │   │
│  │                                                                 │   │
│  │  Filtros Avançados                                             │   │
│  │                                                                 │   │
│  │  Competência                                                   │   │
│  │  [Todas as competências                           ▼]           │   │
│  │  ☑ CIVIL  ☑ NOTAS  ☑ IMOVEIS                                  │   │
│  │                                                                 │   │
│  │  Opções Adicionais                                             │   │
│  │  ☑ Incluir gráficos                                            │   │
│  │  ☑ Incluir resumo no corpo do e-mail                           │   │
│  │  ☐ Notificar se houver erros                                   │   │
│  │  ☐ Pular se não houver dados                                   │   │
│  │                                                                 │   │
│  │  Status Inicial                                                │   │
│  │  ◉ Ativo    ○ Pausado                                          │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Resumo da Configuração                       │           │   │
│  │  │                                                 │           │   │
│  │  │ • Relatório: Atividade Diária                  │           │   │
│  │  │ • Frequência: Diário às 06:00                  │           │   │
│  │  │ • Formato: PDF com gráficos                    │           │   │
│  │  │ • Destinatários: 2 e-mails                     │           │   │
│  │  │ • Próxima execução: 02/12/2025 06:00           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │      [Cancelar]    [Testar Agora]    [Salvar Configuração]     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Variações de Periodicidade

#### Semanal
```
┌─────────────────────────────────────────────────┐
│ Configuração: Semanal                           │
│                                                 │
│  Dia da Semana *                                │
│  [Segunda-feira                         ▼]      │
│                                                 │
│  Horário de Execução *                          │
│  [06:00] [🕐]                                   │
│                                                 │
│  Dados Incluídos: Semana anterior (seg-dom)     │
│  Execução: Todas as segundas-feiras às 06:00    │
│  Próxima execução: 02/12/2025 (Segunda) 06:00   │
└─────────────────────────────────────────────────┘
```

#### Mensal
```
┌─────────────────────────────────────────────────┐
│ Configuração: Mensal                            │
│                                                 │
│  Dia do Mês *                                   │
│  [Dia 1                                 ▼]      │
│  Opções: Dia 1, Dia 5, Dia 10, Dia 15, Último  │
│                                                 │
│  Horário de Execução *                          │
│  [06:00] [🕐]                                   │
│                                                 │
│  Dados Incluídos: Mês anterior completo         │
│  Execução: Todo dia 1 às 06:00                  │
│  Próxima execução: 01/01/2026 06:00             │
└─────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Testando Configuração
```
┌─────────────────────────────────────────┐
│ Testando Configuração...          [×]   │
├─────────────────────────────────────────┤
│                                         │
│    ⏳ Gerando relatório de teste...     │
│                                         │
│    [████████████░░░░] 75%               │
│                                         │
│    • Coletando dados                    │
│    • Gerando PDF                        │
│    • Enviando para 2 destinatários      │
│                                         │
│    Aguarde...                           │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Teste Concluído
```
┌─────────────────────────────────────────┐
│ ✓ Teste Concluído com Sucesso!    [×]  │
├─────────────────────────────────────────┤
│                                         │
│  Relatório de teste gerado e enviado:   │
│                                         │
│  • Formato: PDF (487 KB)                │
│  • Destinatários:                       │
│    ✓ admin@cartorio.com.br              │
│    ✓ ti@cartorio.com.br                 │
│  • Tempo de geração: 32 segundos        │
│                                         │
│  [📥 Baixar Relatório de Teste]         │
│                                         │
│  Deseja salvar esta configuração?       │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│    [Ajustar]  [Salvar Configuração]     │
│                                         │
└─────────────────────────────────────────┘
```

#### Estado: Email Inválido
```
┌─────────────────────────────────────────┐
│ ✗ E-mail Inválido                 [×]  │
├─────────────────────────────────────────┤
│                                         │
│  O e-mail informado é inválido:         │
│                                         │
│  • "admin@cartorio" (sem domínio)       │
│                                         │
│  Por favor, corrija para um formato     │
│  válido: exemplo@dominio.com            │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│              [OK]                       │
│                                         │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Preview e Download de Relatório

### UC Relacionado
- **UC02:** Gerar Relatorio sob Demanda
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Gerar > Preview                       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Relatório Gerado com Sucesso!                           [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ✓ Relatório de Erros gerado com sucesso                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Informações do Relatório                        │           │   │
│  │  │                                                 │           │   │
│  │  │  Tipo:           Relatório de Erros            │           │   │
│  │  │  Período:        25/11/2025 a 01/12/2025       │           │   │
│  │  │  Formato:        PDF                           │           │   │
│  │  │  Tamanho:        487 KB                        │           │   │
│  │  │  Gerado em:      01/12/2025 15:42:33           │           │   │
│  │  │  Gerado por:     João Silva (admin)            │           │   │
│  │  │  Nível detalhe:  Resumido                      │           │   │
│  │  │                                                 │           │   │
│  │  │  Resumo dos Dados:                             │           │   │
│  │  │  • Total de erros: 23                          │           │   │
│  │  │  • Tipos de erros: 8                           │           │   │
│  │  │  • Usuários afetados: 12                       │           │   │
│  │  │  • Severidade média: Baixa                     │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Preview do Relatório                                    │   │   │
│  │  │                                                         │   │   │
│  │  │ ┌─────────────────────────────────────────────────────┐ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     RELATÓRIO DE ERROS                              │ │   │   │
│  │  │ │     Sistema GED Notarial                            │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     Período: 25/11/2025 a 01/12/2025                │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     ─────────────────────────────────────────       │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     RESUMO EXECUTIVO                                │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     Total de Erros: 23                              │ │   │   │
│  │  │ │     Tipos de Erros: 8                               │ │   │   │
│  │  │ │     Usuários Afetados: 12                           │ │   │   │
│  │  │ │     Severidade Média: Baixa                         │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     DISTRIBUIÇÃO POR TIPO                           │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     Timeout Upload    ████████ 35% (8)              │ │   │   │
│  │  │ │     Validação         █████ 22% (5)                 │ │   │   │
│  │  │ │     Conexão           ████ 17% (4)                  │ │   │   │
│  │  │ │     Outros            ███ 13% (3)                   │ │   │   │
│  │  │ │     ...                                             │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ │     [Página 1 de 5]                                 │ │   │   │
│  │  │ │                                                     │ │   │   │
│  │  │ └─────────────────────────────────────────────────────┘ │   │   │
│  │  │                                                         │   │   │
│  │  │  [◄ Página Anterior]  Página 1 de 5  [Próxima ►]       │   │   │
│  │  │  [Zoom -] 100% [Zoom +]                                │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Ações Disponíveis:                                            │   │
│  │                                                                 │   │
│  │  [📥 Baixar PDF]  [📧 Enviar por E-mail]  [🖨️ Imprimir]        │   │
│  │  [📋 Copiar Link]  [💾 Salvar no Histórico]                    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Gerar Novo Relatório]              [Fechar]         │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Enviar por E-mail

```
                ┌─────────────────────────────────────┐
                │ Enviar Relatório por E-mail   [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Destinatários *                    │
                │  [admin@cartorio.com.br_______]     │
                │  [___________________________]      │
                │  [+ Adicionar E-mail]               │
                │                                     │
                │  Tags:                              │
                │  ● admin@cartorio.com.br  [×]       │
                │  ● ti@cartorio.com.br     [×]       │
                │                                     │
                │  Mensagem (opcional)                │
                │  [Segue relatório solicitado__]     │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                │  ☑ Incluir resumo no corpo          │
                │  ☐ Solicitar confirmação de leitura │
                │                                     │
                │  Anexo: relatorio_erros_20251201.pdf│
                │  Tamanho: 487 KB                    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │       [Cancelar]    [Enviar]        │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Enviando

```
                ┌─────────────────────────────────────┐
                │ Enviando Relatório...         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │    ⏳ Enviando para 2 destinatários │
                │                                     │
                │    [████████████░░░░] 75%           │
                │                                     │
                │    ✓ admin@cartorio.com.br          │
                │    ⏳ ti@cartorio.com.br            │
                │                                     │
                │    Aguarde...                       │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Enviado com Sucesso

```
                ┌─────────────────────────────────────┐
                │ ✓ E-mail Enviado!             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Relatório enviado com sucesso para:│
                │                                     │
                │  ✓ admin@cartorio.com.br            │
                │     Enviado às 15:45:12             │
                │                                     │
                │  ✓ ti@cartorio.com.br               │
                │     Enviado às 15:45:14             │
                │                                     │
                │  Total: 2 e-mails enviados          │
                │  Tempo: 3 segundos                  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 05 - Consultar Relatórios Gerados (Histórico)

### UC Relacionado
- **UC05:** Consultar Relatorios Gerados
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Relatórios > Histórico                             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  Tipo: [Todos       ▼]  Período: [Últimos 30 dias ▼]           │   │
│  │  Status: [Todos     ▼]  Gerado por: [Todos      ▼]             │   │
│  │                                                                 │   │
│  │  [Limpar Filtros]                            [🔍 Buscar]        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 47 relatórios encontrados            [Exportar Lista ▼]   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Data/Hora│Tipo      │Período    │Formato│Tamanho│Status │Ações│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 01/12    │ Atividade│ 30/11     │ PDF   │ 523KB │ ✓ OK  │[📥]│   │
│  │ 06:02    │ Diária   │           │       │       │       │[📧]│   │
│  │          │          │ Auto      │       │       │       │[⭐]│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 01/12    │ Erros    │ 25/11-    │ PDF   │ 487KB │ ✓ OK  │[📥]│   │
│  │ 15:42    │          │ 01/12     │       │       │       │[📧]│   │
│  │          │          │ João Silva│       │       │       │[⭐]│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 30/11    │ Acessos  │ Semana    │ Excel │ 342KB │ ✓ OK  │[📥]│   │
│  │ 06:01    │          │ 48        │       │       │       │[📧]│   │
│  │          │          │ Auto      │       │       │ ⭐    │[×]│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 29/11    │ Atividade│ 28/11     │ PDF   │ 498KB │ ✓ OK  │[📥]│   │
│  │ 06:03    │ Diária   │           │       │       │       │[📧]│   │
│  │          │          │ Auto      │       │       │       │[⭐]│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 28/11    │ Uploads  │ 21/11-    │ CSV   │ 156KB │ ✓ OK  │[📥]│   │
│  │ 14:15    │          │ 27/11     │       │       │       │[📧]│   │
│  │          │          │ Maria S.  │       │       │       │[⭐]│   │
│  ├──────────┼──────────┼───────────┼───────┼───────┼───────┼─────┤   │
│  │ 27/11    │ Usuários │ Novembro  │ PDF   │ 612KB │ ✗ Erro│[🔄]│   │
│  │ 10:23    │          │           │       │       │       │[🗑️]│   │
│  │          │          │ João Silva│       │       │       │    │   │
│  │          │          │ Erro: Timeout ao gerar gráficos      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  « [1] [2] [3] [4] [5] »                                               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Política de Retenção                                         │   │
│  │                                                                 │   │
│  │ • Automáticos: 90 dias (regeneráveis)                          │   │
│  │ • Sob Demanda: 30 dias (salve os importantes)                  │   │
│  │ • Marcados (⭐): Retidos indefinidamente                        │   │
│  │                                                                 │   │
│  │ Relatórios próximos à expiração: 8                             │   │
│  │ Espaço utilizado: 23.4 MB de 100 MB                            │   │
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
│ Histórico de Relatórios   │
│                           │
│ Tipo: [Todos     ▼]       │
│ Período: [30 dias ▼]      │
│                           │
│ ┌───────────────────────┐ │
│ │ 01/12 06:02          │ │
│ │ Atividade Diária     │ │
│ │ PDF • 523KB          │ │
│ │ ✓ Automático         │ │
│ │ [📥] [📧] [⭐]        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 01/12 15:42          │ │
│ │ Erros (25/11-01/12)  │ │
│ │ PDF • 487KB          │ │
│ │ ✓ João Silva         │ │
│ │ [📥] [📧] [⭐]        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 30/11 06:01  ⭐      │ │
│ │ Acessos Semanal      │ │
│ │ Excel • 342KB        │ │
│ │ ✓ Automático         │ │
│ │ [📥] [📧] [×]        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 27/11 10:23          │ │
│ │ Usuários (Novembro)  │ │
│ │ PDF • 612KB          │ │
│ │ ✗ Erro: Timeout      │ │
│ │ [🔄] [🗑️]            │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│ Retenção: 23.4 MB/100 MB  │
│                           │
└───────────────────────────┘
```

### Modal - Detalhes do Relatório

```
                ┌─────────────────────────────────────┐
                │ Detalhes do Relatório         [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Relatório de Atividade Diária      │
                │                                     │
                │  Informações Gerais                 │
                │  ─────────────────                  │
                │  ID: REL-2025-001-0234              │
                │  Tipo: Atividade Diária             │
                │  Período: 30/11/2025                │
                │  Formato: PDF                       │
                │  Tamanho: 523 KB                    │
                │                                     │
                │  Geração                            │
                │  ────────                           │
                │  Data/Hora: 01/12/2025 06:02:15     │
                │  Tipo: Automático (agendado)        │
                │  Tempo de geração: 28 segundos      │
                │  Status: ✓ Sucesso                  │
                │                                     │
                │  Distribuição                       │
                │  ────────────                       │
                │  Destinatários:                     │
                │  • admin@cartorio.com.br            │
                │    ✓ Enviado às 06:02:45            │
                │  • ti@cartorio.com.br               │
                │    ✓ Enviado às 06:02:47            │
                │                                     │
                │  Dados do Período                   │
                │  ─────────────────                  │
                │  • Atos lavrados: 42                │
                │  • Uploads: 118                     │
                │  • Usuários ativos: 7               │
                │  • Erros: 1                         │
                │                                     │
                │  Marcado como importante: Não       │
                │  Expira em: 28/02/2026 (89 dias)    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [📥 Baixar]  [📧 Reenviar]  [⭐]   │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Regenerar Relatório

```
                ┌─────────────────────────────────────┐
                │ Regenerar Relatório           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Você está prestes a regenerar:     │
                │                                     │
                │  • Tipo: Relatório de Usuários      │
                │  • Período: Novembro/2025           │
                │  • Motivo: Erro ao gerar gráficos   │
                │                                     │
                │  O relatório será gerado novamente  │
                │  com os mesmos parâmetros.          │
                │                                     │
                │  Configurações:                     │
                │  ☑ Usar mesmos parâmetros           │
                │  ☐ Incluir gráficos (causou erro)   │
                │  ☑ Notificar ao concluir            │
                │                                     │
                │  Tempo estimado: 45-60 segundos     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │    [Cancelar]    [Regenerar]        │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Reenviar Relatório

```
                ┌─────────────────────────────────────┐
                │ Reenviar Relatório            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Relatório: Acessos Semanal         │
                │  Arquivo: relatorio_acessos_sem48   │
                │  Tamanho: 342 KB                    │
                │                                     │
                │  Enviado originalmente para:        │
                │  • admin@cartorio.com.br            │
                │  • ti@cartorio.com.br               │
                │                                     │
                │  Reenviar para:                     │
                │  ☑ admin@cartorio.com.br            │
                │  ☑ ti@cartorio.com.br               │
                │  ☐ Outros destinatários:            │
                │    [_______________________]        │
                │    [+ Adicionar E-mail]             │
                │                                     │
                │  Mensagem (opcional):               │
                │  [Reenvio do relatório semanal]     │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │       [Cancelar]    [Enviar]        │
                │                                     │
                └─────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│   ⏳ Carregando histórico...    │
│                                 │
│   [████████░░░░] 60%            │
│                                 │
│   Buscando relatórios...        │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Relatórios)
```
┌─────────────────────────────────┐
│                                 │
│         📊                      │
│  Nenhum relatório gerado ainda  │
│                                 │
│  Comece gerando seu primeiro    │
│  relatório ou configure um      │
│  relatório automático.          │
│                                 │
│  [Gerar Relatório]              │
│  [Configurar Automático]        │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Relatório Expirado
```
┌─────────────────────────────────────────┐
│ ⚠ Relatório Expirado              [×]  │
├─────────────────────────────────────────┤
│                                         │
│  Este relatório foi removido do         │
│  armazenamento de acordo com a          │
│  política de retenção.                  │
│                                         │
│  Informações:                           │
│  • Tipo: Atividade Diária               │
│  • Período: 15/08/2025                  │
│  • Removido em: 15/11/2025              │
│  • Motivo: 90 dias de retenção          │
│                                         │
│  Você pode regenerar este relatório     │
│  com os mesmos parâmetros.              │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│      [Fechar]    [Regenerar]            │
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
│ │  ✓ Relatório OK!  │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso - Relatório Gerado:
┌─────────────────────────────────┐
│ ✓ Relatório gerado com sucesso  │
│   Disponível para download      │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - E-mail Enviado:
┌─────────────────────────────────┐
│ ✓ Relatório enviado por e-mail  │
│   2 destinatários                │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Configuração Salva:
┌─────────────────────────────────┐
│ ✓ Configuração salva            │
│   Próxima execução: 02/12 06:00 │
│ [×]                             │
└─────────────────────────────────┘

Erro - Falha na Geração:
┌─────────────────────────────────┐
│ ✗ Erro ao gerar relatório       │
│   Tente novamente em instantes  │
│ [×]                             │
└─────────────────────────────────┘

Aviso - Período Longo:
┌─────────────────────────────────┐
│ ⚠ Período muito longo           │
│   Geração pode demorar          │
│ [×]                             │
└─────────────────────────────────┘

Informação - Processamento:
┌─────────────────────────────────┐
│ ℹ️ Gerando relatório...          │
│   Você será notificado          │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Relatórios > Dashboard de Atividade
Home > Relatórios > Gerar Relatório
Home > Relatórios > Configurações
Home > Relatórios > Histórico
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »

Ou com setas:
« [1] [2] [3] [4] [5] »
```

### Cards de KPI
```
┌──────────────────┐
│ Métrica          │
│                  │
│      123         │
│  ↑ +15% vs média │
└──────────────────┘
```

### Filtros de Período
```
○ Hoje  ○ 7 dias  ◉ 30 dias  ○ Customizado

[Início: 01/11/2025] [Fim: 01/12/2025]
```

### Tags de Status
```
[● Ativo] [○ Pausado] [✓ Sucesso] [✗ Erro] [⏳ Processando]
```

### Gráficos ASCII

#### Linha
```
50┤                          ╭╮
40┤              ╭╮          ││
30┤        ╭╮    ││    ╭╮    ││
20┤    ╭╮  ││    ││    ││    ││
10┤    ││  ││╭╮  ││╭╮  ││╭╮  ││
 0└────┴┴──┴┴┴┴──┴┴┴┴──┴┴┴┴──┴┴
```

#### Barra Horizontal
```
Item A    ████████████ 60%
Item B    ████████ 40%
Item C    ████ 20%
```

#### Pizza (Texto)
```
CIVIL    ████████ 45%
NOTAS    █████ 30%
IMOVEIS  ███ 25%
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

#### Desktop (Cards em Grid 2x3)
```
┌──────────┬──────────┬──────────┐
│  KPI 1   │  KPI 2   │  KPI 3   │
├──────────┼──────────┼──────────┤
│  KPI 4   │  KPI 5   │  KPI 6   │
└──────────┴──────────┴──────────┘
```

#### Tablet (Cards em Grid 2x2)
```
┌──────────┬──────────┐
│  KPI 1   │  KPI 2   │
├──────────┼──────────┤
│  KPI 3   │  KPI 4   │
└──────────┴──────────┘
```

#### Mobile (Cards Empilhados)
```
┌──────────┐
│  KPI 1   │
├──────────┤
│  KPI 2   │
├──────────┤
│  KPI 3   │
└──────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e botões
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/gera relatório
Esc       : Fecha modal/cancela ação
Setas     : Navega em listas/selects
Space     : Marca checkbox/radio
F5        : Atualiza dashboard
```

### Indicadores de Foco

```
Campo sem foco:  [Selecione tipo      ▼]
Campo com foco:  [█████████████████████] (destaque visual)
```

### Labels Descritivos

Todos os campos possuem labels claros:
- "Tipo de Relatório *" (indica obrigatoriedade)
- "Período *" (com ajuda contextual)
- "Destinatários *" (com exemplo de formato)

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com Fuse Template
- **Gráficos:** Chart.js ou Recharts
- **Geração PDF:** jsPDF ou PDFKit
- **Geração Excel:** SheetJS (xlsx)
- **Agendamento:** Node-cron ou Bull Queue
- **E-mail:** Nodemailer

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta do Fuse Template
- **Tipografia:** Fonte do Fuse (Roboto/Inter)
- **Animações:** Transições suaves (200-300ms)
- **KPIs:** Cards com indicadores visuais de variação
- **Gráficos:** Responsivos e interativos

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real de e-mails
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Preview de relatórios antes do download
- [x] Estimativas de tempo e tamanho
- [x] Histórico com política de retenção clara

### Performance
- Cache de métricas do dashboard (5 segundos)
- Lazy loading de relatórios no histórico
- Paginação de listas longas
- Compressão de arquivos grandes
- Geração em background para períodos longos

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Code | Versão inicial com wireframes completos |
