# Wireframes - RF053

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF053 - Deteccao de Anomalias]
**UC Relacionado:** [UC-RF053]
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
[Tela 01 - Dashboard de Seguranca]
         │
         ├─→ [Ver Anomalias] ──→ [Tela 02 - Listagem de Anomalias]
         │                                │
         │                                └─→ [Investigar] ──→ [Tela 03 - Investigação]
         │
         └─→ [Regras] ──→ [Tela 04 - Configurar Regras]
                                  │
                                  └─→ [Editar Regra] ──→ [Tela 05 - Editar Regra]
```

---

## Tela 01 - Dashboard de Segurança

### UC Relacionado
- **UC05:** Visualizar Dashboard de Seguranca
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Segurança > Dashboard                                      │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Dashboard de Segurança                         Última atualização: 14:35 │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────┐ │
│  │  ANOMALIAS      │ │  SEVERIDADE     │ │  USUÁRIOS       │ │  TEMPO      │ │
│  │  ABERTAS        │ │  CRÍTICA        │ │  BLOQUEADOS     │ │  MÉDIO      │ │
│  │                 │ │                 │ │                 │ │  RESOLUÇÃO  │ │
│  │      27         │ │       2         │ │       3         │ │   45 min    │ │
│  │  ↑ 15%         │ │  ⚠ CRÍTICO     │ │  ↓ 25%         │ │  ↓ 12%      │ │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────┘ │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Anomalias por Severidade (Últimas 24h)                    [Ver Todas]    │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  ┌─────────────────────────────────────────────────────────┐            │  │
│  │  │                                                         │            │  │
│  │  │  CRÍTICA   ███  2                                       │            │  │
│  │  │  ALTA      ██████████  5                                │            │  │
│  │  │  MÉDIA     ███████████████████████████  12              │            │  │
│  │  │  BAIXA     ████████████████  8                          │            │  │
│  │  │                                                         │            │  │
│  │  └─────────────────────────────────────────────────────────┘            │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌────────────────────────────────┐ ┌──────────────────────────────────────┐  │
│  │ Top Regras Violadas            │ │ Anomalias Recentes                   │  │
│  ├────────────────────────────────┤ ├──────────────────────────────────────┤  │
│  │                                │ │                                      │  │
│  │ 1. BRUTE_FORCE         15 ⚠   │ │ ⚠ 14:35 - BRUTE_FORCE               │  │
│  │ 2. OFF_HOURS            8      │ │   joao@cartorio.com                 │  │
│  │ 3. MASS_DOWNLOAD        3      │ │   IP: 192.168.1.100                 │  │
│  │ 4. UNUSUAL_IP           1      │ │   [Investigar]                      │  │
│  │                                │ │                                      │  │
│  │ [Ver Detalhes]                 │ │ ○ 14:20 - OFF_HOURS                 │  │
│  │                                │ │   maria@cartorio.com                │  │
│  └────────────────────────────────┘ │   IP: 10.0.0.45                     │  │
│                                     │   [Investigar]                      │  │
│                                     │                                      │  │
│                                     │ ○ 13:55 - MASS_DOWNLOAD             │  │
│                                     │   carlos@cartorio.com               │  │
│                                     │   IP: 192.168.1.87                  │  │
│                                     │   [Investigar]                      │  │
│                                     │                                      │  │
│                                     │ [Ver Todas Anomalias]               │  │
│                                     └──────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Tendência de Anomalias (Últimos 7 dias)                                 │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  30 │                                        ●                           │  │
│  │     │                                   ●         ●                      │  │
│  │  20 │                              ●                   ●                 │  │
│  │     │                         ●                             ●            │  │
│  │  10 │                    ●                                                │  │
│  │     │               ●                                                    │  │
│  │   0 └─────┴─────┴─────┴─────┴─────┴─────┴─────                          │  │
│  │     Seg  Ter  Qua  Qui  Sex  Sab  Dom                                   │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Mapa de Ameaças (Origem dos IPs)                           [Mapa]        │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │          [Mapa mundial com pontos indicando origem dos ataques]          │  │
│  │                                                                          │  │
│  │          ● CRÍTICA   ● ALTA   ● MÉDIA   ● BAIXA                         │  │
│  │                                                                          │  │
│  │  Principais localizações:                                               │  │
│  │  • São Paulo, BR (12 anomalias)                                         │  │
│  │  • Rio de Janeiro, BR (5 anomalias)                                     │  │
│  │  • Unknown Location (10 anomalias)                                      │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Dashboard Segurança       │
│                           │
│ ┌───────────────────────┐ │
│ │ ANOMALIAS ABERTAS     │ │
│ │      27               │ │
│ │  ↑ 15%               │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ SEVERIDADE CRÍTICA    │ │
│ │       2  ⚠           │ │
│ │  CRÍTICO             │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ USUÁRIOS BLOQUEADOS   │ │
│ │       3               │ │
│ │  ↓ 25%               │ │
│ └───────────────────────┘ │
│                           │
│ Anomalias Recentes:       │
│                           │
│ ┌───────────────────────┐ │
│ │ ⚠ 14:35              │ │
│ │ BRUTE_FORCE          │ │
│ │ joao@cartorio.com    │ │
│ │ [Investigar]         │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ 14:20              │ │
│ │ OFF_HOURS            │ │
│ │ maria@cartorio.com   │ │
│ │ [Investigar]         │ │
│ └───────────────────────┘ │
│                           │
│ [Ver Todas Anomalias]     │
│                           │
│ [Configurar Regras]       │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│    ⏳ Carregando Dashboard...   │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Sem Anomalias
```
┌─────────────────────────────────┐
│                                 │
│      ✓                          │
│   Nenhuma anomalia detectada    │
│                                 │
│   Tudo funcionando normalmente  │
│                                 │
│   [Configurar Regras]           │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar dados      │
│                                 │
│   Mensagem: Sistema de detecção │
│   temporariamente indisponível  │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Listagem de Anomalias

### UC Relacionado
- **UC04:** Investigar Anomalia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Segurança > Anomalias                                      │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Anomalias Detectadas                                      [Atualizar ↻]  │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Filtros                                                                  │  │
│  │                                                                          │  │
│  │  [Severidade ▼]  [Status ▼]  [Regra ▼]  [Período ▼]                    │  │
│  │  [_________________] [🔍 Buscar por usuário/IP]      [Limpar Filtros]   │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  Resultados: 27 anomalias encontradas                      [Exportar PDF ▼]    │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Sev │ Data/Hora     │ Regra          │ Usuário           │ IP          │A│  │
│  ├─────┼───────────────┼────────────────┼───────────────────┼─────────────┼─┤  │
│  │ ⚠  │ 01/12 14:35  │ BRUTE_FORCE    │ joao@cartorio.com │ 192.168.1.100│●│  │
│  │     │ Aberta        │ 7 tentativas   │ Usuario Bloqueado │ SP, BR      │ │  │
│  │     │               │                │ [Investigar] [Resolver]         │ │  │
│  ├─────┼───────────────┼────────────────┼───────────────────┼─────────────┼─┤  │
│  │ ○  │ 01/12 14:20  │ OFF_HOURS      │ maria@cartorio.com│ 10.0.0.45   │●│  │
│  │     │ Aberta        │ Acesso às 23:15│ Usuario Ativo     │ RJ, BR      │ │  │
│  │     │               │                │ [Investigar] [Resolver]         │ │  │
│  ├─────┼───────────────┼────────────────┼───────────────────┼─────────────┼─┤  │
│  │ ○  │ 01/12 13:55  │ MASS_DOWNLOAD  │ carlos@cartorio.com│ 192.168.1.87│●│  │
│  │     │ Aberta        │ 75 downloads   │ Usuario Ativo     │ SP, BR      │ │  │
│  │     │               │                │ [Investigar] [Resolver]         │ │  │
│  ├─────┼───────────────┼────────────────┼───────────────────┼─────────────┼─┤  │
│  │ ●  │ 01/12 12:30  │ UNUSUAL_IP     │ ana@cartorio.com  │ 203.0.113.45│●│  │
│  │     │ Aberta        │ IP da China    │ Usuario Ativo     │ Beijing, CN │ │  │
│  │     │               │                │ [Investigar] [Resolver]         │ │  │
│  ├─────┼───────────────┼────────────────┼───────────────────┼─────────────┼─┤  │
│  │ ○  │ 01/12 11:45  │ BRUTE_FORCE    │ pedro@cartorio.com│ 192.168.1.55│○│  │
│  │     │ Resolvida     │ 5 tentativas   │ Falso Positivo    │ SP, BR      │ │  │
│  │     │               │ Resolvido por: admin@cartorio.com  │             │ │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  [Ações em Lote ▼]                     « [1] [2] [3] ... [6] »                │
│                                                                                 │
│  Legenda: ⚠ Crítica │ ● Alta │ ○ Média/Baixa │ ● Aberta │ ○ Resolvida         │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Anomalias (27)            │
│                           │
│ Filtros:                  │
│ [Severidade       ▼]      │
│ [Status           ▼]      │
│ [Regra            ▼]      │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ ⚠ BRUTE_FORCE        │ │
│ │ 01/12 14:35          │ │
│ │ joao@cartorio.com    │ │
│ │ 7 tentativas         │ │
│ │ IP: 192.168.1.100    │ │
│ │ Status: Bloqueado    │ │
│ │ [Investigar]         │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ○ OFF_HOURS          │ │
│ │ 01/12 14:20          │ │
│ │ maria@cartorio.com   │ │
│ │ Acesso às 23:15      │ │
│ │ IP: 10.0.0.45        │ │
│ │ Status: Ativo        │ │
│ │ [Investigar]         │ │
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
│   ⏳ Carregando anomalias...    │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Anomalias)
```
┌─────────────────────────────────┐
│                                 │
│      ✓                          │
│   Nenhuma anomalia encontrada   │
│                                 │
│   Ajuste os filtros ou          │
│   aguarde novas detecções       │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 03 - Painel de Investigação

### UC Relacionado
- **UC04:** Investigar Anomalia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Segurança > Anomalias > Investigação: alrt-uuid-001        │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ [← Voltar]  Investigação de Anomalia                    [Resolver]  [×] │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ ⚠ RESUMO DA ANOMALIA                                                     │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  ID: alrt-uuid-001                    Data/Hora: 01/12/2025 14:35:00    │  │
│  │  Regra: BRUTE_FORCE                   Severidade: ⚠ CRÍTICA             │  │
│  │  Status: ● Aberta - Em Análise        Tempo Decorrido: 25 minutos       │  │
│  │                                                                          │  │
│  │  Descrição: Múltiplas tentativas de login falharam                      │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌────────────────────────────────┐ ┌──────────────────────────────────────┐  │
│  │ CONTEXTO DO USUÁRIO            │ │ ORIGEM DO ACESSO                     │  │
│  ├────────────────────────────────┤ ├──────────────────────────────────────┤  │
│  │                                │ │                                      │  │
│  │ Nome: João da Silva            │ │ IP: 192.168.1.100                    │  │
│  │ Email: joao@cartorio.com       │ │ Localização: São Paulo, BR           │  │
│  │ Perfil: Tabelião               │ │ ISP: Vivo Fibra                      │  │
│  │                                │ │ Dispositivo: Chrome/Windows 11       │  │
│  │ Última Anomalia: 15/11/2025    │ │ Primeira Conexão: 01/01/2024         │  │
│  │ Total de Anomalias: 2          │ │ Confiável: Sim                       │  │
│  │                                │ │                                      │  │
│  │ Status Atual:                  │ │ ┌────────────────────────┐           │  │
│  │ 🔒 BLOQUEADO                   │ │ │    [Mapa de Origem]    │           │  │
│  │ Bloqueio Automático            │ │ │                        │           │  │
│  │ Desbloqueio: 14:50:00          │ │ │    • SP (confiável)    │           │  │
│  │                                │ │ │                        │           │  │
│  │ [Desbloquear Agora]            │ │ └────────────────────────┘           │  │
│  │                                │ │                                      │  │
│  └────────────────────────────────┘ └──────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ TIMELINE DE EVENTOS                                                      │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  ●───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:35:00 - Login falhou                                              │  │
│  │  │ Usuário: joao@cartorio.com                                           │  │
│  │  │ Motivo: Senha incorreta                                              │  │
│  │  │ IP: 192.168.1.100                                                    │  │
│  │  │                                                                      │  │
│  │  ●───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:35:15 - Login falhou                                              │  │
│  │  │ Usuário: joao@cartorio.com                                           │  │
│  │  │ Motivo: Senha incorreta                                              │  │
│  │  │ IP: 192.168.1.100                                                    │  │
│  │  │                                                                      │  │
│  │  ●───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:35:30 - Login falhou                                              │  │
│  │  │ Usuário: joao@cartorio.com                                           │  │
│  │  │ Motivo: Senha incorreta                                              │  │
│  │  │ IP: 192.168.1.100                                                    │  │
│  │  │                                                                      │  │
│  │  ●───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:35:45 - Login falhou                                              │  │
│  │  │ Usuário: joao@cartorio.com                                           │  │
│  │  │ Motivo: Senha incorreta                                              │  │
│  │  │ IP: 192.168.1.100                                                    │  │
│  │  │                                                                      │  │
│  │  ●───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:36:00 - ALERTA: Brute Force detectado                             │  │
│  │  │ Threshold excedido: 5 falhas em 5 minutos                            │  │
│  │  │ Severidade: CRÍTICA                                                  │  │
│  │  │                                                                      │  │
│  │  ⚠───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:36:01 - AÇÃO: Usuário bloqueado automaticamente                   │  │
│  │  │ Duração: 15 minutos                                                  │  │
│  │  │ Desbloqueio: 14:51:00                                                │  │
│  │  │                                                                      │  │
│  │  ○───────────────────────────────────────────────────────────────        │  │
│  │  │ 14:36:02 - Notificação enviada                                       │  │
│  │  │ Destinatários: admin@cartorio.com, joao@cartorio.com                 │  │
│  │  │ Canais: Email, Push                                                  │  │
│  │  │                                                                      │  │
│  │  [Carregar Mais Eventos]                                                │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ LOGS RELACIONADOS                                           [Expandir ▼] │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  [Tipo ▼]  [Ação ▼]  [__________] [🔍]                                 │  │
│  │                                                                          │  │
│  │  14:35:00 [AUTH] Login attempt failed - joao@cartorio.com               │  │
│  │  14:35:15 [AUTH] Login attempt failed - joao@cartorio.com               │  │
│  │  14:35:30 [AUTH] Login attempt failed - joao@cartorio.com               │  │
│  │  14:35:45 [AUTH] Login attempt failed - joao@cartorio.com               │  │
│  │  14:36:00 [SEC] Anomaly detected - BRUTE_FORCE                          │  │
│  │  14:36:01 [SEC] User blocked - joao@cartorio.com                        │  │
│  │                                                                          │  │
│  │  [Exportar Logs]                                                        │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ ANOMALIAS CORRELACIONADAS                                                │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  ○ 15/11/2025 - BRUTE_FORCE - joao@cartorio.com (Resolvida)             │  │
│  │    Falso Positivo - Usuário esqueceu senha                              │  │
│  │                                                                          │  │
│  │  Nenhuma outra anomalia encontrada para este usuário                    │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ RESOLUÇÃO                                                                │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  Decisão *                                                               │  │
│  │  ◉ Confirmar Incidente  ○ Falso Positivo  ○ Escalar                     │  │
│  │  ○ Solicitar Informação ao Usuário                                      │  │
│  │                                                                          │  │
│  │  Ação Adicional                                                          │  │
│  │  ☑ Desbloquear Usuário                                                   │  │
│  │  ☐ Manter Bloqueio Permanente                                            │  │
│  │  ☐ Bloquear IP de Origem                                                 │  │
│  │  ☑ Solicitar Redefinição de Senha                                        │  │
│  │  ☐ Alertar Equipe de Segurança                                           │  │
│  │                                                                          │  │
│  │  Justificativa *                                                         │  │
│  │  [_________________________________________________________________]     │  │
│  │  [_________________________________________________________________]     │  │
│  │  [_________________________________________________________________]     │  │
│  │  [_________________________________________________________________]     │  │
│  │  0 / 500 caracteres                                                      │  │
│  │                                                                          │  │
│  │  Anexos (opcional)                                                       │  │
│  │  [Escolher Arquivo]                                                      │  │
│  │                                                                          │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │           [Cancelar]              [Resolver e Fechar]                    │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ [← Voltar]                │
│                           │
│ Investigação: alrt-001    │
│                           │
│ ┌───────────────────────┐ │
│ │ ⚠ BRUTE_FORCE        │ │
│ │ 01/12/2025 14:35     │ │
│ │ Severidade: CRÍTICA  │ │
│ │ Status: Aberta       │ │
│ └───────────────────────┘ │
│                           │
│ Usuário:                  │
│ João da Silva             │
│ joao@cartorio.com         │
│ 🔒 BLOQUEADO             │
│                           │
│ IP: 192.168.1.100         │
│ São Paulo, BR             │
│                           │
│ ▼ Timeline (6 eventos)    │
│                           │
│ ● 14:35:00 Login falhou   │
│   Senha incorreta         │
│                           │
│ ● 14:35:15 Login falhou   │
│   Senha incorreta         │
│                           │
│ [Ver Mais Eventos]        │
│                           │
│ ▼ Resolução               │
│                           │
│ Decisão:                  │
│ ◉ Confirmar Incidente     │
│ ○ Falso Positivo          │
│ ○ Escalar                 │
│                           │
│ Ações:                    │
│ ☑ Desbloquear Usuário     │
│ ☑ Redefinir Senha         │
│                           │
│ Justificativa:            │
│ [___________________]     │
│ [___________________]     │
│                           │
│ [Resolver e Fechar]       │
│                           │
└───────────────────────────┘
```

---

## Tela 04 - Configurar Regras de Detecção

### UC Relacionado
- **UC01:** Configurar Regras de Deteccao
- **Ator:** Administrador do Cartorio, Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Segurança > Regras de Detecção                             │
│                                                                [+ Nova Regra]   │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Regras de Detecção de Anomalias                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Filtros                                                                  │  │
│  │                                                                          │  │
│  │  [Status ▼]  [Categoria ▼]  [__________] [🔍 Buscar]   [Limpar Filtros] │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  8 regras configuradas                                    [Exportar Config ▼]  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ ● │ Nome da Regra        │ Categoria   │ Threshold      │ Ação     │ A  │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ BRUTE_FORCE          │ Autenticação│ 5 em 5 min     │ Bloquear │ ✏️ │  │
│  │   │ Tentativas de login  │             │ Severidade: ⚠  │ 15 min   │    │  │
│  │   │ falhadas em excesso  │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ MASS_DOWNLOAD        │ Dados       │ 50 em 10 min   │ Alerta   │ ✏️ │  │
│  │   │ Downloads em massa   │             │ Severidade: ●  │          │    │  │
│  │   │ de documentos        │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ OFF_HOURS_ACCESS     │ Acesso      │ 22h às 06h     │ Alerta   │ ✏️ │  │
│  │   │ Acesso fora do       │             │ Severidade: ○  │          │    │  │
│  │   │ horário permitido    │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ UNUSUAL_IP           │ Acesso      │ País diferente │ Requerer │ ✏️ │  │
│  │   │ IP de localização    │             │ Severidade: ●  │ MFA      │    │  │
│  │   │ incomum              │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ MULTIPLE_SESSIONS    │ Acesso      │ > 3 sessões    │ Alerta   │ ✏️ │  │
│  │   │ Sessões simultâneas  │             │ Severidade: ○  │ Admin    │    │  │
│  │   │ em excesso           │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ PRIVILEGE_ESCALATION │ Segurança   │ Qualquer       │ Bloquear │ ✏️ │  │
│  │   │ Tentativa de elevar  │             │ tentativa      │ + Escalar│    │  │
│  │   │ privilégios          │             │ Severidade: ⚠  │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ● │ DATA_EXFILTRATION    │ Dados       │ > 100 registros│ Bloquear │ ✏️ │  │
│  │   │ Exportação massiva   │             │ Severidade: ⚠  │ + Alerta │    │  │
│  │   │ de dados             │             │                │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  ├───┼──────────────────────┼─────────────┼────────────────┼──────────┼────┤  │
│  │ ○ │ CROSS_TENANT         │ Segurança   │ Qualquer       │ Bloquear │ ✏️ │  │
│  │   │ Acesso entre tenants │             │ tentativa      │          │    │  │
│  │   │ [DESATIVADA]         │             │ Severidade: ⚠  │          │    │  │
│  │   │ [Expandir ▼]                                                         │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  Legenda: ⚠ Crítica │ ● Alta │ ○ Média/Baixa │ ● Ativa │ ○ Desativada          │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Detalhamento de Regra (Expandida)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ ● BRUTE_FORCE - Tentativas de login falhadas em excesso           [✏️ Editar]│
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Descrição:                                                                  │
│  Detecta múltiplas tentativas consecutivas de login com falha, indicando    │
│  possível ataque de força bruta.                                            │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ CONFIGURAÇÃO                                                           │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                        │ │
│  │  Threshold:                                                            │ │
│  │  • Tentativas Máximas: 5                                               │ │
│  │  • Janela de Tempo: 5 minutos                                          │ │
│  │                                                                        │ │
│  │  Severidade: ⚠ CRÍTICA                                                 │ │
│  │                                                                        │ │
│  │  Ação Automática:                                                      │ │
│  │  • BLOQUEAR_USUARIO (15 minutos)                                       │ │
│  │                                                                        │ │
│  │  Notificações:                                                         │ │
│  │  • Administrador (Email, Push)                                         │ │
│  │  • Usuário Afetado (Email)                                             │ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ ESTATÍSTICAS (Últimos 30 dias)                                         │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                        │ │
│  │  • Total de Detecções: 23                                              │ │
│  │  • Falsos Positivos: 3 (13%)                                           │ │
│  │  • Incidentes Confirmados: 18 (78%)                                    │ │
│  │  • Bloqueios Automáticos: 18                                           │ │
│  │  • Tempo Médio de Resolução: 32 minutos                                │ │
│  │                                                                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  [Testar Regra]  [Desativar]  [Editar Configuração]  [Ver Histórico]        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Regras de Detecção (8)    │
│                           │
│ [Status ▼] [Categoria ▼]  │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ ● BRUTE_FORCE        │ │
│ │ Autenticação         │ │
│ │ 5 em 5 min          │ │
│ │ Ação: Bloquear 15min│ │
│ │ Severidade: ⚠       │ │
│ │ [Editar] [▼]        │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ ● MASS_DOWNLOAD      │ │
│ │ Dados                │ │
│ │ 50 em 10 min        │ │
│ │ Ação: Alerta        │ │
│ │ Severidade: ●       │ │
│ │ [Editar] [▼]        │ │
│ └───────────────────────┘ │
│                           │
│ [+ Nova Regra]            │
│                           │
└───────────────────────────┘
```

---

## Tela 05 - Editar Regra de Detecção

### UC Relacionado
- **UC01:** Configurar Regras de Deteccao
- **Ator:** Administrador do Cartorio, Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  Breadcrumb: Home > Segurança > Regras > Editar: BRUTE_FORCE                   │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │ Editar Regra: BRUTE_FORCE                                        [× ]    │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │  ┌─ Abas ───────────────────────────────────────────────────────────┐   │  │
│  │  │ [● Configuração] [Notificações] [Ações] [Exceções] [Histórico]  │   │  │
│  │  ├──────────────────────────────────────────────────────────────────┤   │  │
│  │  │                                                                  │   │  │
│  │  │  Informações Básicas                                            │   │  │
│  │  │  ───────────────────                                            │   │  │
│  │  │                                                                  │   │  │
│  │  │  Nome (🔒 Bloqueado)                                            │   │  │
│  │  │  [BRUTE_FORCE              ] (campo desabilitado)               │   │  │
│  │  │  ℹ️ Nome da regra não pode ser alterado                         │   │  │
│  │  │                                                                  │   │  │
│  │  │  Descrição                                                      │   │  │
│  │  │  [Detecta múltiplas tentativas consecutivas de login com_____]  │   │  │
│  │  │  [falha, indicando possível ataque de força bruta_________]     │   │  │
│  │  │  78 / 500 caracteres                                            │   │  │
│  │  │                                                                  │   │  │
│  │  │  Status                                                          │   │  │
│  │  │  ◉ Ativa    ○ Desativada                                        │   │  │
│  │  │                                                                  │   │  │
│  │  │  Configuração de Threshold                                      │   │  │
│  │  │  ─────────────────────────                                      │   │  │
│  │  │                                                                  │   │  │
│  │  │  Tentativas Máximas *                                           │   │  │
│  │  │  [5_______]  (1-20)                                             │   │  │
│  │  │  ━━━━━━━━━░░░░░░░░░░                                            │   │  │
│  │  │  ℹ️ Número de falhas de login consecutivas                      │   │  │
│  │  │                                                                  │   │  │
│  │  │  Janela de Tempo *                                              │   │  │
│  │  │  [5_______] minutos  (1-60)                                     │   │  │
│  │  │  ━━━━░░░░░░░░░░░░░░░░                                            │   │  │
│  │  │  ℹ️ Período de análise das tentativas                           │   │  │
│  │  │                                                                  │   │  │
│  │  │  Severidade *                                                    │   │  │
│  │  │  ◉ CRÍTICA  ○ ALTA  ○ MÉDIA  ○ BAIXA                            │   │  │
│  │  │                                                                  │   │  │
│  │  │  ┌──────────────────────────────────────────────┐               │   │  │
│  │  │  │ ℹ️ Informações de Ajuda                      │               │   │  │
│  │  │  │                                              │               │   │  │
│  │  │  │ • Threshold muito baixo pode gerar muitos   │               │   │  │
│  │  │  │   falsos positivos                          │               │   │  │
│  │  │  │ • Recomendado: 3-7 tentativas em 5-10 min   │               │   │  │
│  │  │  │ • Alterações entram em vigor imediatamente  │               │   │  │
│  │  │  └──────────────────────────────────────────────┘               │   │  │
│  │  │                                                                  │   │  │
│  │  │  [Testar Configuração]                                          │   │  │
│  │  │                                                                  │   │  │
│  │  └──────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                          │  │
│  ├──────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                          │  │
│  │           [Cancelar]              [Salvar Alterações]                   │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Notificações

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Configuração] [● Notificações] [Ações] [Exceções] [Histórico]              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Canais de Notificação                                                       │
│  ─────────────────────                                                       │
│                                                                              │
│  Destinatários                                                               │
│  ☑ Administradores do Cartório                                               │
│  ☑ Usuário Afetado                                                           │
│  ☐ Super Admin                                                               │
│  ☐ Equipe de Segurança                                                       │
│                                                                              │
│  Canais Habilitados                                                          │
│  ☑ Email                                                                     │
│  ☑ Push (Navegador)                                                          │
│  ☐ SMS (apenas para severidade CRÍTICA)                                      │
│  ☐ Webhook                                                                   │
│  ☐ Slack/Teams                                                               │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ Template de Email                                                      │  │
│  ├────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                        │  │
│  │  Assunto:                                                              │  │
│  │  [ALERTA DE SEGURANÇA] Múltiplas Falhas de Login Detectadas            │  │
│  │                                                                        │  │
│  │  Corpo:                                                                │  │
│  │  [_______________________________________________________________]     │  │
│  │  [Severidade: {SEVERIDADE}                                       ]     │  │
│  │  [Regra: {REGRA_NOME}                                            ]     │  │
│  │  [Data/Hora: {DATA_HORA}                                         ]     │  │
│  │  [                                                               ]     │  │
│  │  [Detalhes:                                                      ]     │  │
│  │  [- Usuário: {USUARIO_EMAIL}                                     ]     │  │
│  │  [- Tentativas: {TENTATIVAS} falhas em {JANELA} minutos          ]     │  │
│  │  [- IP de Origem: {IP}                                           ]     │  │
│  │  [                                                               ]     │  │
│  │  [Ação Tomada: {ACAO_TOMADA}                                     ]     │  │
│  │  [_______________________________________________________________]     │  │
│  │                                                                        │  │
│  │  [Pré-visualizar]  [Restaurar Padrão]                                 │  │
│  │                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Configurações Avançadas                                                     │
│  ☑ Consolidar alertas similares (intervalo: [5___] minutos)                 │
│  ☑ Escalar se não reconhecido em [30___] minutos                            │
│  ☐ Incluir gráficos e estatísticas no email                                 │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Ações

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Configuração] [Notificações] [● Ações] [Exceções] [Histórico]              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Ações Automáticas quando Regra é Violada                                   │
│  ──────────────────────────────────────────                                 │
│                                                                              │
│  Selecione as ações que o sistema deve executar automaticamente:            │
│                                                                              │
│  ☑ Bloquear Usuário                                                          │
│    Duração: [15___] minutos  (5-1440)                                       │
│    ☐ Bloquear permanentemente (requer desbloqueio manual)                   │
│                                                                              │
│  ☐ Bloquear IP de Origem                                                     │
│    Duração: [60___] minutos  (15-43200)                                     │
│    ☐ Adicionar à blocklist permanente                                       │
│                                                                              │
│  ☐ Invalidar Sessões Ativas                                                  │
│    ☑ Todas as sessões do usuário                                            │
│    ☐ Apenas sessão do IP de origem                                          │
│                                                                              │
│  ☑ Requerer MFA no Próximo Login                                             │
│    Validade: [24___] horas                                                  │
│                                                                              │
│  ☐ Requerer Redefinição de Senha                                             │
│    ☑ Forçar redefinição antes do próximo login                              │
│                                                                              │
│  ☐ Escalar para Super Admin                                                  │
│    ☑ Somente se severidade CRÍTICA                                           │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ ⚠️ Atenção                                                              │  │
│  │                                                                        │  │
│  │ Ações automáticas podem impactar a experiência do usuário.            │  │
│  │ Configure cuidadosamente para evitar bloqueios indevidos.             │  │
│  │                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Mensagem para o Usuário (quando bloqueado)                                  │
│  [_______________________________________________________________]            │
│  [Seu acesso foi temporariamente bloqueado por motivo de         ]            │
│  [segurança. Múltiplas tentativas de login falharam.             ]            │
│  [                                                               ]            │
│  [Se você não reconhece essa atividade, entre em contato com     ]            │
│  [o administrador.                                               ]            │
│  [_______________________________________________________________]            │
│  175 / 500 caracteres                                                        │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Exceções

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Configuração] [Notificações] [Ações] [● Exceções] [Histórico]              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Exceções à Regra                                                            │
│  ────────────────                                                            │
│                                                                              │
│  Configure condições que devem ser ignoradas pela regra                      │
│                                                                              │
│  Usuários Isentos                                    [+ Adicionar Usuário]   │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ Email                    │ Perfil        │ Motivo              │ Ações  │  │
│  ├──────────────────────────┼───────────────┼─────────────────────┼────────┤  │
│  │ admin@cartorio.com       │ Super Admin   │ Admin principal     │ [×]    │  │
│  │ suporte@cartorio.com     │ Suporte       │ Testes de sistema   │ [×]    │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  IPs Confiáveis                                            [+ Adicionar IP]  │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ Endereço IP       │ Descrição                      │ Ações              │  │
│  ├───────────────────┼────────────────────────────────┼────────────────────┤  │
│  │ 192.168.1.0/24    │ Rede interna do cartório       │ [×]                │  │
│  │ 10.0.0.50         │ Servidor de testes             │ [×]                │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Horários Permitidos                                                         │
│  ☑ Ignorar regra durante testes agendados                                    │
│    Próximo teste: 05/12/2025 02:00 - 04:00                                  │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ ℹ️ Informação                                                           │  │
│  │                                                                        │  │
│  │ Exceções devem ser usadas com cautela. Cada exceção adiciona um       │  │
│  │ ponto de vulnerabilidade potencial ao sistema.                        │  │
│  │                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ [← Voltar]                │
│                           │
│ Editar: BRUTE_FORCE       │
│                           │
│ Abas:                     │
│ [● Config] [Notif] [Ações]│
│                           │
│ Informações Básicas:      │
│                           │
│ Nome (bloqueado):         │
│ BRUTE_FORCE               │
│                           │
│ Descrição:                │
│ [___________________]     │
│ [___________________]     │
│                           │
│ Status:                   │
│ ◉ Ativa  ○ Desativada     │
│                           │
│ Threshold:                │
│                           │
│ Tentativas Máximas:       │
│ [5] (1-20)                │
│ ━━━━━━░░░░░░░░░░          │
│                           │
│ Janela de Tempo:          │
│ [5] minutos (1-60)        │
│ ━━━━░░░░░░░░░░░░          │
│                           │
│ Severidade:               │
│ ◉ CRÍTICA ○ ALTA          │
│ ○ MÉDIA   ○ BAIXA         │
│                           │
│ [Testar Configuração]     │
│                           │
│ [Cancelar] [Salvar]       │
│                           │
└───────────────────────────┘
```

---

## Tela 06 - Alertas em Tempo Real (Push Notification)

### UC Relacionado
- **UC03:** Enviar Alerta de Anomalia
- **UC02:** Detectar Anomalia em Tempo Real
- **Ator:** Administrador do Cartorio (destinatário)

### Push Notification (Desktop)

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────────────┐
│                                  ┌────────────────────────┐ │
│                                  │ ⚠ ALERTA DE SEGURANÇA │ │
│                                  │                       │ │
│                                  │ BRUTE_FORCE detectado │ │
│                                  │ joao@cartorio.com     │ │
│                                  │                       │ │
│                                  │ 7 falhas de login     │ │
│                                  │ Usuário bloqueado     │ │
│                                  │                       │ │
│                                  │ Há 30 segundos        │ │
│                                  │                       │ │
│                                  │ [Investigar] [×]      │ │
│                                  └────────────────────────┘ │
│                                                             │
│  [Conteúdo da página...]                                   │
└─────────────────────────────────────────────────────────────┘
```

### Push Notification (Mobile)

```
Mobile (Centralizado no Topo):
┌───────────────────────────┐
│ ┌───────────────────────┐ │
│ │ ⚠ ALERTA SEGURANÇA   │ │
│ │                      │ │
│ │ BRUTE_FORCE          │ │
│ │ joao@cartorio.com    │ │
│ │                      │ │
│ │ 7 falhas de login    │ │
│ │ Usuário bloqueado    │ │
│ │                      │ │
│ │ [Investigar] [×]     │ │
│ └───────────────────────┘ │
│                           │
│  [Conteúdo...]            │
└───────────────────────────┘
```

### Tipos de Alertas

#### Alerta Crítico
```
┌─────────────────────────────┐
│ ⚠ ALERTA CRÍTICO           │
│                             │
│ PRIVILEGE_ESCALATION        │
│ carlos@cartorio.com         │
│                             │
│ Tentativa de elevar         │
│ privilégios detectada       │
│                             │
│ AÇÃO: Usuário bloqueado     │
│                             │
│ [Investigar Agora] [×]      │
└─────────────────────────────┘
```

#### Alerta Médio
```
┌─────────────────────────────┐
│ ○ ALERTA                    │
│                             │
│ OFF_HOURS_ACCESS            │
│ maria@cartorio.com          │
│                             │
│ Acesso fora do horário      │
│ às 23:15                    │
│                             │
│ [Ver Detalhes] [×]          │
└─────────────────────────────┘
```

#### Informação
```
┌─────────────────────────────┐
│ ℹ️ INFORMAÇÃO                │
│                             │
│ Anomalia resolvida          │
│                             │
│ BRUTE_FORCE                 │
│ pedro@cartorio.com          │
│ Marcado como falso positivo │
│                             │
│ [OK] [×]                    │
└─────────────────────────────┘
```

---

## Modal - Confirmação de Ações

### Desbloquear Usuário

```
                ┌─────────────────────────────────────┐
                │ Desbloquear Usuário           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Confirmar desbloqueio?             │
                │                                     │
                │  Usuário: João da Silva             │
                │  Email: joao@cartorio.com           │
                │                                     │
                │  Bloqueado por: Sistema             │
                │  Motivo: BRUTE_FORCE                │
                │  Tempo restante: 8 minutos          │
                │                                     │
                │  Motivo do desbloqueio:             │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                │  ☑ Enviar notificação ao usuário    │
                │  ☑ Registrar no histórico           │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Desbloquear]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Bloquear IP

```
                ┌─────────────────────────────────────┐
                │ Bloquear IP                   [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Confirmar bloqueio de IP?          │
                │                                     │
                │  IP: 192.168.1.100                  │
                │  Localização: São Paulo, BR         │
                │  Usuários afetados: 1               │
                │                                     │
                │  Duração do bloqueio:               │
                │  ◉ Temporário: [60___] minutos      │
                │  ○ Permanente                       │
                │                                     │
                │  Motivo:                            │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                │  ☑ Notificar administradores        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Bloquear IP]     │
                │                                     │
                └─────────────────────────────────────┘
```

### Resolver Anomalia

```
                ┌─────────────────────────────────────┐
                │ Resolver Anomalia             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ID: alrt-uuid-001                  │
                │  Regra: BRUTE_FORCE                 │
                │  Usuário: joao@cartorio.com         │
                │                                     │
                │  Decisão: *                         │
                │  ◉ Confirmar Incidente              │
                │  ○ Falso Positivo                   │
                │  ○ Escalar                          │
                │                                     │
                │  Ações Adicionais:                  │
                │  ☑ Desbloquear Usuário              │
                │  ☑ Requerer Redefinição de Senha    │
                │  ☐ Bloquear IP de Origem            │
                │                                     │
                │  Justificativa: *                   │
                │  [___________________________]      │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Resolver]        │
                │                                     │
                └─────────────────────────────────────┘
```

### Testar Regra

```
                ┌─────────────────────────────────────┐
                │ Testar Regra                  [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Regra: BRUTE_FORCE                 │
                │                                     │
                │  O sistema irá simular a detecção   │
                │  usando dados históricos.           │
                │                                     │
                │  Período de Teste:                  │
                │  [Últimos 7 dias          ▼]        │
                │                                     │
                │  Dados de Teste:                    │
                │  ◉ Usar dados reais do sistema      │
                │  ○ Simular cenário customizado      │
                │                                     │
                │  ┌───────────────────────────────┐  │
                │  │ ℹ️ Este teste não irá disparar│  │
                │  │ ações automáticas ou alertas  │  │
                │  └───────────────────────────────┘  │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Executar Teste]  │
                │                                     │
                └─────────────────────────────────────┘
```

### Resultado do Teste

```
                ┌─────────────────────────────────────┐
                │ Resultado do Teste            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✓ Teste concluído com sucesso      │
                │                                     │
                │  Regra: BRUTE_FORCE                 │
                │  Período: Últimos 7 dias            │
                │                                     │
                │  Resultados:                        │
                │  • Total de eventos: 1.247          │
                │  • Anomalias detectadas: 18         │
                │  • Verdadeiros positivos: 15 (83%)  │
                │  • Falsos positivos: 3 (17%)        │
                │  • Falsos negativos: 0              │
                │                                     │
                │  ┌───────────────────────────────┐  │
                │  │ Gráfico de Detecções          │  │
                │  │                               │  │
                │  │  [Gráfico de barras mostrando]│  │
                │  │  [detecções por dia]          │  │
                │  │                               │  │
                │  └───────────────────────────────┘  │
                │                                     │
                │  Recomendação:                      │
                │  ✓ Configuração adequada            │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Exportar Relatório]    [Fechar]   │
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
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────────┐
│ ┌───────────────────────┐ │
│ │  ✓ Regra salva!       │ │
│ │      [×]              │ │
│ └───────────────────────┘ │
│                           │
│  [Conteúdo...]            │
└───────────────────────────┘
```

### Tipos de Toast

```
Sucesso:
┌─────────────────────────────────┐
│ ✓ Regra salva com sucesso       │
│ [×]                             │
└─────────────────────────────────┘

Erro:
┌─────────────────────────────────┐
│ ✗ Erro ao salvar regra          │
│ [×]                             │
└─────────────────────────────────┘

Aviso:
┌─────────────────────────────────┐
│ ⚠ Threshold muito baixo         │
│ [×]                             │
└─────────────────────────────────┘

Informação:
┌─────────────────────────────────┐
│ ℹ️ Usuário desbloqueado          │
│ [×]                             │
└─────────────────────────────────┘

Anomalia Detectada:
┌─────────────────────────────────┐
│ ⚠ Nova anomalia detectada       │
│ [Ver] [×]                       │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Segurança > Anomalias > Investigação
```

### Paginação
```
« Anterior  [1] [2] [3] ... [6]  Próximo »
```

### Tabs (Abas)
```
[● Configuração] [Notificações] [Ações] [Exceções] [Histórico]
───────────────────────────────────────────────────────────────
Conteúdo da aba ativa...
```

### Timeline de Eventos
```
  ●───────────────────────────────────────
  │ 14:35:00 - Login falhou
  │ Por: Sistema
  │ Usuário: joao@cartorio.com
  │
  ●───────────────────────────────────────
  │ 14:36:00 - Anomalia detectada
  │ Por: Sistema
  │ Regra: BRUTE_FORCE
  │
  ⚠───────────────────────────────────────
  │ 14:36:01 - Usuário bloqueado
  │ Por: Sistema Automático
  │ Duração: 15 minutos
```

### Cards de Métrica
```
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  ANOMALIAS       │  │  SEVERIDADE      │  │  USUÁRIOS        │
│  ABERTAS         │  │  CRÍTICA         │  │  BLOQUEADOS      │
│                  │  │                  │  │                  │
│      27          │  │       2          │  │       3          │
│  ↑ 15%          │  │  ⚠ CRÍTICO      │  │  ↓ 25%          │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

### Progress Bar / Slider
```
Threshold Configurado:
[5_______]  (1-20)
━━━━━━━━━░░░░░░░░░░  25%
```

### Tags/Badges de Severidade
```
[⚠ CRÍTICA] [● ALTA] [○ MÉDIA] [○ BAIXA]
```

### Status de Anomalia
```
[● Aberta] [⏳ Em Análise] [✓ Resolvida] [× Falso Positivo]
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

#### Desktop (Dashboard - 2x2 Grid)
```
┌──────────────────┬──────────────────┐
│  Card Métrica 1  │  Card Métrica 2  │
├──────────────────┼──────────────────┤
│  Card Métrica 3  │  Card Métrica 4  │
└──────────────────┴──────────────────┘
```

#### Tablet (Dashboard - 2x2 Stack)
```
┌──────────────────┬──────────────────┐
│  Card Métrica 1  │  Card Métrica 2  │
├──────────────────┼──────────────────┤
│  Card Métrica 3  │  Card Métrica 4  │
└──────────────────┴──────────────────┘
```

#### Mobile (Dashboard - Stack Vertical)
```
┌──────────────────┐
│  Card Métrica 1  │
├──────────────────┤
│  Card Métrica 2  │
├──────────────────┤
│  Card Métrica 3  │
├──────────────────┤
│  Card Métrica 4  │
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
Space     : Marca checkbox/radio
F5        : Atualizar dashboard
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual azul)
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **UI Library:** Material-UI (compatível com Fuse)
- **Ícones:** Material Icons
- **Gráficos:** Recharts ou Chart.js
- **Notificações:** React-Toastify
- **Mapas:** Leaflet ou Google Maps API

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores de Severidade:**
  - CRÍTICA: #D32F2F (vermelho)
  - ALTA: #F57C00 (laranja)
  - MÉDIA: #FBC02D (amarelo)
  - BAIXA: #388E3C (verde)
- **Tipografia:** Roboto (fonte padrão Material-UI)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Auto-refresh do dashboard (30-60s)
- [ ] Validação em tempo real de thresholds
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para ações críticas (bloquear, desbloquear)
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Logs detalhados de todas as ações
- [ ] Alertas não intrusivos mas visíveis

### Segurança
- [ ] Todas as ações requerem autenticação
- [ ] Logs de auditoria para configurações de regras
- [ ] Validação de permissões em cada ação
- [ ] Rate limiting para testes de regras
- [ ] Criptografia de dados sensíveis em trânsito

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
