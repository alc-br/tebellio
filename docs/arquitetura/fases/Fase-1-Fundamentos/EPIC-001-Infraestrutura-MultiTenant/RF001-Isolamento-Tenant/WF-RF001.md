# Wireframes - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF001 - Isolamento de Tenant]
**UC Relacionado:** [UC-RF001]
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
🔒 Bloqueado/Seguro
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Login]
         │
         └─→ [Entrar] ──→ [Tela 02 - Dashboard com Dados Isolados]
                                   │
                                   └─→ [Acesso a qualquer recurso]
                                             │
                                             ├─→ [Sucesso: dados filtrados por tenant]
                                             │
                                             └─→ [Erro: tentativa cross-tenant bloqueada]
                                                       │
                                                       └─→ [Tela 03 - Acesso Negado]
```

---

## Tela 01 - Login (Autenticação)

### UC Relacionado
- **UC01:** Autenticar Usuario
- **Ator:** Usuario do Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│                                                                         │
│                          ┌─────────────────────────────────────┐       │
│                          │                                     │       │
│                          │      [Logo GED Notarial]            │       │
│                          │                                     │       │
│                          │      Bem-vindo ao Sistema           │       │
│                          │                                     │       │
│                          ├─────────────────────────────────────┤       │
│                          │                                     │       │
│                          │  Email *                            │       │
│                          │  [___________________________]      │       │
│                          │                                     │       │
│                          │  Senha *                            │       │
│                          │  [___________________________] 👁   │       │
│                          │                                     │       │
│                          │  ☐ Lembrar-me                       │       │
│                          │                                     │       │
│                          │         [Entrar]                    │       │
│                          │                                     │       │
│                          │  [Esqueci minha senha]              │       │
│                          │                                     │       │
│                          │  ┌─────────────────────────────┐    │       │
│                          │  │ ℹ️ Informação de Acesso      │    │       │
│                          │  │                             │    │       │
│                          │  │ Seus dados são protegidos   │    │       │
│                          │  │ por isolamento de tenant.   │    │       │
│                          │  │ Cada cartório tem acesso    │    │       │
│                          │  │ apenas aos seus próprios    │    │       │
│                          │  │ dados.                      │    │       │
│                          │  └─────────────────────────────┘    │       │
│                          │                                     │       │
│                          └─────────────────────────────────────┘       │
│                                                                         │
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
│  [Logo GED Notarial]      │
│                           │
│  Bem-vindo ao Sistema     │
│                           │
│  Email *                  │
│  [___________________]    │
│                           │
│  Senha *                  │
│  [___________________] 👁 │
│                           │
│  ☐ Lembrar-me             │
│                           │
│       [Entrar]            │
│                           │
│  [Esqueci minha senha]    │
│                           │
│  ┌─────────────────────┐  │
│  │ ℹ️ Seus dados são   │  │
│  │ protegidos por      │  │
│  │ isolamento de       │  │
│  │ tenant.             │  │
│  └─────────────────────┘  │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading (Autenticando)
```
┌─────────────────────────────────┐
│                                 │
│      [Logo GED Notarial]        │
│                                 │
│     ⏳ Autenticando...          │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
│  Validando credenciais e        │
│  carregando seus dados...       │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Credenciais Inválidas (EX01)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Credenciais inválidas       │
│                                 │
│   Email ou senha incorretos.    │
│   Tente novamente.              │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Usuário Inativo (EX02)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Usuário inativo             │
│                                 │
│   Sua conta está desativada.    │
│   Entre em contato com o        │
│   administrador.                │
│                                 │
│   [OK]                          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Tenant Suspenso (EX03)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Cartório suspenso           │
│                                 │
│   O acesso ao sistema está      │
│   temporariamente suspenso.     │
│                                 │
│   Entre em contato com o        │
│   suporte.                      │
│                                 │
│   [Falar com Suporte]           │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Usuário Sem Tenant (EX04)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Usuário sem cartório        │
│                                 │
│   Sua conta não está vinculada  │
│   a nenhum cartório.            │
│                                 │
│   Entre em contato com o        │
│   administrador do sistema.     │
│                                 │
│   [Contatar Administrador]      │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Dashboard com Dados Isolados

### UC Relacionado
- **UC02:** Acessar Recurso Protegido
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Dashboard                                          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔒 Cartório: [Nome do Cartório] (Tenant ID: ****1234)          │   │
│  │ Usuário: [Nome do Usuário] | [Sair]                            │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Dashboard - Visão Geral                                               │
│                                                                         │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌───────────────┐  │
│  │  📚 Livros          │  │  📝 Atos            │  │  👥 Usuários  │  │
│  │                     │  │                     │  │               │  │
│  │      125            │  │      1.543          │  │      8        │  │
│  │  Cadastrados        │  │  Registrados        │  │  Ativos       │  │
│  │                     │  │                     │  │               │  │
│  │  [Ver Todos]        │  │  [Ver Todos]        │  │  [Ver Todos]  │  │
│  └─────────────────────┘  └─────────────────────┘  └───────────────┘  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Atividades Recentes (Seu Cartório)                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ○─────────────────────────────────────────                    │   │
│  │  │ 01/12/2025 10:30 - Livro A criado                           │   │
│  │  │ Por: João Silva                                             │   │
│  │  │                                                              │   │
│  │  ●─────────────────────────────────────────                    │   │
│  │  │ 01/12/2025 09:15 - Ato registrado                           │   │
│  │  │ Por: Maria Santos                                           │   │
│  │  │ Livro: B | Folha: 45                                        │   │
│  │  │                                                              │   │
│  │  ○─────────────────────────────────────────                    │   │
│  │  │ 30/11/2025 16:45 - Usuário adicionado                       │   │
│  │  │ Por: Admin Cartório                                         │   │
│  │  │ Nome: Carlos Oliveira                                       │   │
│  │                                                                 │   │
│  │  [Ver Mais Atividades]                                         │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔒 Indicadores de Segurança                                     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ✓ Isolamento de Tenant:         ATIVO                         │   │
│  │  ✓ Token JWT:                    VÁLIDO até 01/12/2025 18:30   │   │
│  │  ✓ Tentativas Cross-Tenant:      0 (últimas 24h)               │   │
│  │  ✓ Logs de Segurança:            0 alertas críticos            │   │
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
│ Dashboard                 │
│                           │
│ 🔒 [Nome do Cartório]     │
│ ID: ****1234              │
│                           │
│ ┌───────────────────────┐ │
│ │ 📚 Livros            │ │
│ │     125              │ │
│ │ Cadastrados          │ │
│ │ [Ver Todos]          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 📝 Atos              │ │
│ │     1.543            │ │
│ │ Registrados          │ │
│ │ [Ver Todos]          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 👥 Usuários          │ │
│ │     8                │ │
│ │ Ativos               │ │
│ │ [Ver Todos]          │ │
│ └───────────────────────┘ │
│                           │
│ Atividades Recentes       │
│                           │
│ ● 01/12 10:30            │
│   Livro A criado         │
│   Por: João Silva        │
│                           │
│ ● 01/12 09:15            │
│   Ato registrado         │
│   Por: Maria Santos      │
│                           │
│ [Ver Mais]                │
│                           │
│ 🔒 Segurança              │
│ ✓ Isolamento: ATIVO       │
│ ✓ Token: VÁLIDO           │
│ ✓ Alertas: 0              │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading (Carregando Dashboard)
```
┌─────────────────────────────────┐
│                                 │
│     ⏳ Carregando dashboard...  │
│                                 │
│  Buscando dados do seu          │
│  cartório...                    │
│                                 │
│     [████████████░░] 80%        │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Token Ausente (EX01)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Token ausente               │
│                                 │
│   Você precisa estar            │
│   autenticado para acessar      │
│   esta página.                  │
│                                 │
│   [Fazer Login]                 │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Token Expirado (EX02)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Sessão expirada             │
│                                 │
│   Sua sessão expirou.           │
│   Faça login novamente.         │
│                                 │
│   [Fazer Login Novamente]       │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Token Inválido (EX03)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Token inválido              │
│                                 │
│   Seu token de autenticação     │
│   é inválido. Faça login        │
│   novamente.                    │
│                                 │
│   [Fazer Login]                 │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - TenantID Ausente (EX04)
```
┌─────────────────────────────────┐
│                                 │
│   ✗ TenantID ausente no token   │
│                                 │
│   Erro de configuração.         │
│   Entre em contato com o        │
│   administrador.                │
│                                 │
│   Código: ERR_NO_TENANT_ID      │
│                                 │
│   [Contatar Suporte]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 03 - Acesso Negado (Cross-Tenant Bloqueado)

### UC Relacionado
- **UC03:** Bloquear Acesso Cross-Tenant
- **Ator:** Usuario Autenticado

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Acesso Negado                                      │
│                                                                         │
│                                                                         │
│                    ┌─────────────────────────────────┐                  │
│                    │                                 │                  │
│                    │         ⚠️ ACESSO NEGADO        │                  │
│                    │                                 │                  │
│                    │      🔒 Tentativa de Acesso     │                  │
│                    │      a Dados de Outro Cartório  │                  │
│                    │                                 │                  │
│                    ├─────────────────────────────────┤                  │
│                    │                                 │                  │
│                    │  Esta tentativa foi bloqueada   │                  │
│                    │  e registrada no sistema de     │                  │
│                    │  auditoria.                     │                  │
│                    │                                 │                  │
│                    │  Detalhes:                      │                  │
│                    │  • Recurso: Livro #12345        │                  │
│                    │  • Tenant Origem: ****1234      │                  │
│                    │  • Tenant Destino: ****5678     │                  │
│                    │  • Data/Hora: 01/12/2025 10:30  │                  │
│                    │  • Protocolo: SEC-2025-001234   │                  │
│                    │                                 │                  │
│                    │  ┌─────────────────────────┐    │                  │
│                    │  │ ⚠️ Atenção!              │    │                  │
│                    │  │                         │    │                  │
│                    │  │ Tentativas repetidas    │    │                  │
│                    │  │ podem resultar em       │    │                  │
│                    │  │ bloqueio temporário     │    │                  │
│                    │  │ da sua conta.           │    │                  │
│                    │  └─────────────────────────┘    │                  │
│                    │                                 │                  │
│                    │                                 │                  │
│                    │      [Voltar ao Dashboard]      │                  │
│                    │                                 │                  │
│                    │  Se acredita que este é um erro,│                  │
│                    │  [Reportar Problema]            │                  │
│                    │                                 │                  │
│                    └─────────────────────────────────┘                  │
│                                                                         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│  ⚠️ ACESSO NEGADO         │
│                           │
│  🔒 Tentativa de Acesso   │
│  a Dados de Outro         │
│  Cartório                 │
│                           │
│  Esta tentativa foi       │
│  bloqueada e registrada.  │
│                           │
│  Detalhes:                │
│  • Recurso: Livro #12345  │
│  • Tenant Origem:         │
│    ****1234               │
│  • Tenant Destino:        │
│    ****5678               │
│  • Data: 01/12/2025       │
│  • Hora: 10:30            │
│  • Protocolo:             │
│    SEC-2025-001234        │
│                           │
│  ┌─────────────────────┐  │
│  │ ⚠️ Atenção!         │  │
│  │ Tentativas          │  │
│  │ repetidas podem     │  │
│  │ bloquear sua conta. │  │
│  └─────────────────────┘  │
│                           │
│  [Voltar ao Dashboard]    │
│                           │
│  Se for um erro:          │
│  [Reportar Problema]      │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Múltiplas Tentativas Detectadas (FA01)
```
┌─────────────────────────────────┐
│                                 │
│   ⚠️ ALERTA DE SEGURANÇA        │
│                                 │
│   Múltiplas tentativas de       │
│   acesso cross-tenant           │
│   detectadas!                   │
│                                 │
│   Tentativas nas últimas 1h: 3  │
│                                 │
│   Sua conta será bloqueada      │
│   temporariamente por 15        │
│   minutos se continuar.         │
│                                 │
│   [Entendi]                     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Conta Bloqueada Temporariamente
```
┌─────────────────────────────────┐
│                                 │
│   🔒 CONTA BLOQUEADA            │
│                                 │
│   Sua conta foi bloqueada       │
│   temporariamente devido a      │
│   múltiplas tentativas          │
│   suspeitas de acesso.          │
│                                 │
│   Tempo restante: 14min 32seg   │
│                                 │
│   Se você não realizou essas    │
│   tentativas, entre em contato  │
│   imediatamente com a equipe    │
│   de segurança.                 │
│                                 │
│   [Contatar Segurança]          │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 04 - Log de Segurança (Admin)

### UC Relacionado
- **UC05:** Registrar Log de Seguranca
- **Ator:** Administrador do Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Segurança > Logs de Auditoria                      │
│                                                                         │
│  Logs de Segurança - Isolamento de Tenant                              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Severidade ▼]  [Tipo de Evento ▼]  [Tenant ▼]                │   │
│  │  [Data Início]   [Data Fim]           [🔍 Buscar por ID]        │   │
│  │  [Limpar Filtros]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 47 eventos encontrados                    [Exportar CSV]  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Data/Hora │ Evento │ Sev. │ Usuário │ Tenant │ IP │ Detalhes  │   │
│  ├───────────┼────────┼──────┼─────────┼────────┼────┼───────────┤   │
│  │ 01/12/25  │ CROSS_ │ 🔴   │ João    │ ****   │ 10 │ [Ver]     │   │
│  │ 10:30:15  │ TENANT │ CRIT │ Silva   │ 1234   │.0  │           │   │
│  │           │ ACCESS │      │         │        │.1  │           │   │
│  ├───────────┼────────┼──────┼─────────┼────────┼────┼───────────┤   │
│  │ 01/12/25  │ TOKEN_ │ 🔴   │ Unknown │ ****   │ 192│ [Ver]     │   │
│  │ 09:15:42  │ MANIP  │ CRIT │         │ 5678   │.168│           │   │
│  │           │        │      │         │        │.1  │           │   │
│  ├───────────┼────────┼──────┼─────────┼────────┼────┼───────────┤   │
│  │ 01/12/25  │ SQL_   │ 🔴   │ Maria   │ ****   │ 10 │ [Ver]     │   │
│  │ 08:22:10  │ INJECT │ CRIT │ Santos  │ 9012   │.0  │           │   │
│  │           │        │      │         │        │.2  │           │   │
│  ├───────────┼────────┼──────┼─────────┼────────┼────┼───────────┤   │
│  │ 30/11/25  │ TOKEN_ │ 🟡   │ Carlos  │ ****   │ 172│ [Ver]     │   │
│  │ 16:45:33  │ INVALID│ ALERT│ Oliveira│ 3456   │.16 │           │   │
│  │           │        │      │         │        │.10 │           │   │
│  ├───────────┼────────┼──────┼─────────┼────────┼────┼───────────┤   │
│  │ 30/11/25  │ MISSING│ 🟡   │ Ana     │ ****   │ 10 │ [Ver]     │   │
│  │ 14:20:18  │ TENANT │ ALERT│ Costa   │ 7890   │.0  │           │   │
│  │           │ ID     │      │         │        │.3  │           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [Ações em lote ▼]                      « [1] [2] [3] ... [5] »        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 📊 Resumo (Últimas 24h)                                         │   │
│  │                                                                 │   │
│  │  • Total de Eventos: 47                                        │   │
│  │  • Críticos: 15 (🔴)                                           │   │
│  │  • Alertas: 22 (🟡)                                            │   │
│  │  • Info: 10 (ℹ️)                                                │   │
│  │  • Tentativas Cross-Tenant Bloqueadas: 8                       │   │
│  │  • Tokens Manipulados: 3                                       │   │
│  │  • SQL Injection Detectadas: 2                                 │   │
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
│ Logs de Segurança         │
│                           │
│ Filtros:                  │
│ [Severidade       ▼]      │
│ [Tipo             ▼]      │
│ [Tenant           ▼]      │
│ [Data Início]             │
│ [Data Fim]                │
│ [_____________] [🔍]      │
│                           │
│ ┌───────────────────────┐ │
│ │ 01/12/25 10:30       │ │
│ │ CROSS_TENANT_ACCESS  │ │
│ │ 🔴 CRÍTICO            │ │
│ │ Usuário: João Silva  │ │
│ │ Tenant: ****1234     │ │
│ │ IP: 10.0.1.5         │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 01/12/25 09:15       │ │
│ │ TOKEN_MANIPULATION   │ │
│ │ 🔴 CRÍTICO            │ │
│ │ Usuário: Unknown     │ │
│ │ Tenant: ****5678     │ │
│ │ IP: 192.168.1.10     │ │
│ │ [Ver Detalhes]       │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│ 📊 Resumo (24h)           │
│ Total: 47                 │
│ 🔴 Críticos: 15           │
│ 🟡 Alertas: 22            │
│                           │
└───────────────────────────┘
```

---

## Modal - Detalhes do Log de Segurança

### Visualizar Detalhes de Evento Crítico

```
                ┌─────────────────────────────────────────────┐
                │ Detalhes do Evento de Segurança       [×]   │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  ⚠️ Evento Crítico                          │
                │  Tipo: CROSS_TENANT_ACCESS                  │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Informações do Evento               │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │ ID do Evento:                       │    │
                │  │   e8f3a2b1-4c5d-6e7f-8a9b-0c1d2e3f4g│    │
                │  │                                     │    │
                │  │ Timestamp:                          │    │
                │  │   01/12/2025 10:30:15.234 UTC       │    │
                │  │                                     │    │
                │  │ Severidade: 🔴 CRÍTICO              │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Usuário e Tenant                    │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │ Usuário ID: 12345678-abcd-efgh      │    │
                │  │ Usuário Nome: João Silva            │    │
                │  │ Email: joao.silva@cartorio.com      │    │
                │  │                                     │    │
                │  │ Tenant do Token (Origem):           │    │
                │  │   ****1234 (Cartório ABC)           │    │
                │  │                                     │    │
                │  │ Tenant do Recurso (Destino):        │    │
                │  │   ****5678 (Cartório XYZ)           │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Recurso Acessado                    │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │ Tipo: Livro                         │    │
                │  │ ID: 12345                           │    │
                │  │ Endpoint: /api/livros/12345         │    │
                │  │ Método HTTP: GET                    │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Conexão                             │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │ IP de Origem: 10.0.1.5              │    │
                │  │ User Agent:                         │    │
                │  │   Mozilla/5.0 (Windows NT 10.0)     │    │
                │  │                                     │    │
                │  │ Geolocalização: São Paulo, BR       │    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                │  ┌─────────────────────────────────────┐    │
                │  │ Ações Tomadas                       │    │
                │  ├─────────────────────────────────────┤    │
                │  │                                     │    │
                │  │ ✓ Requisição bloqueada              │    │
                │  │ ✓ Log registrado                    │    │
                │  │ ✓ Alerta enviado ao admin           │    │
                │  │ ⚠️ Tentativa 2 de 3 (bloqueio ativo)│    │
                │  │                                     │    │
                │  └─────────────────────────────────────┘    │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │   [Bloquear Usuário]  [Exportar]  [Fechar] │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Modal - Alerta ao Administrador

### Notificação de Evento Crítico

```
                ┌─────────────────────────────────────┐
                │ 🔴 Alerta de Segurança        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Tentativa Cross-Tenant          │
                │     Detectada!                      │
                │                                     │
                │  Um usuário tentou acessar dados    │
                │  de outro cartório.                 │
                │                                     │
                │  Detalhes:                          │
                │  • Usuário: João Silva              │
                │  • Tenant Origem: Cartório ABC      │
                │  • Tenant Destino: Cartório XYZ     │
                │  • Horário: 01/12/2025 10:30        │
                │  • IP: 10.0.1.5                     │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Ação recomendada:           │    │
                │  │                             │    │
                │  │ Revisar atividade do        │    │
                │  │ usuário e considerar        │    │
                │  │ bloqueio se houver novas    │    │
                │  │ tentativas.                 │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Detalhes]  [Bloquear Usuário]│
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
│                                  │ ✓ Login OK!    │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Login OK!      │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso (Login):
┌─────────────────────────┐
│ ✓ Login realizado       │
│   com sucesso!          │
│ [×]                     │
└─────────────────────────┘

Erro (Token Expirado):
┌─────────────────────────┐
│ ✗ Sessão expirada       │
│   Faça login novamente  │
│ [×]                     │
└─────────────────────────┘

Aviso (Lembrar Token):
┌─────────────────────────┐
│ ⚠ Token expira em 5min  │
│   Renove sua sessão     │
│ [×]                     │
└─────────────────────────┘

Crítico (Cross-Tenant Bloqueado):
┌─────────────────────────┐
│ 🔴 Acesso bloqueado!    │
│    Tentativa registrada │
│ [×]                     │
└─────────────────────────┘
```

---

## Componentes Reutilizáveis

### Indicador de Tenant

```
┌─────────────────────────────────────┐
│ 🔒 Cartório: [Nome do Cartório]    │
│ Tenant ID: ****1234                │
└─────────────────────────────────────┘
```

### Badge de Severidade

```
🔴 CRÍTICO    🟡 ALERTA    ℹ️ INFO    ✓ OK
```

### Timeline de Logs

```
  ○───────────────────────────────────────
  │ 01/12/2025 10:30 - CROSS_TENANT_ACCESS
  │ Usuário: João Silva
  │ Ação: Tentativa bloqueada
  │
  ●───────────────────────────────────────
  │ 01/12/2025 09:15 - TOKEN_MANIPULATION
  │ Usuário: Unknown
  │ Ação: Token rejeitado
  │
  ○───────────────────────────────────────
  │ 01/12/2025 08:22 - SQL_INJECTION
  │ Usuário: Maria Santos
  │ Ação: Query bloqueada
```

### Card de Estatísticas de Segurança

```
┌──────────────────────┐
│  🔒 Segurança        │
│                      │
│  Isolamento: ✓ ATIVO │
│  Token: ✓ VÁLIDO     │
│  Alertas: 0          │
│  Bloqueios: 0        │
│                      │
│  [Ver Detalhes]      │
└──────────────────────┘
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

#### Desktop (Cards 3 colunas)
```
┌──────────┬──────────┬──────────┐
│  Livros  │  Atos    │ Usuários │
└──────────┴──────────┴──────────┘
```

#### Tablet (Cards 2 colunas)
```
┌──────────┬──────────┐
│  Livros  │  Atos    │
├──────────┴──────────┤
│  Usuários           │
└─────────────────────┘
```

#### Mobile (Cards 1 coluna)
```
┌──────────┐
│  Livros  │
├──────────┤
│  Atos    │
├──────────┤
│ Usuários │
└──────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/envia formulário
Esc       : Fecha modal/cancela ação
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual)
```

### Leitores de Tela

- Todas as mensagens de erro incluem textos descritivos
- Ícones possuem labels acessíveis
- Estrutura semântica HTML5

---

## Notas de Implementação

### Segurança

- **HTTPS obrigatório** em todas as requisições
- **JWT com tempo de expiração** configurável
- **Sanitização de inputs** para prevenir XSS e SQL Injection
- **Rate limiting** em endpoints de autenticação
- **Logs assíncronos** para não impactar performance

### Performance

- **Cache de tokens** no lado cliente (localStorage seguro)
- **Compressão gzip** nas respostas da API
- **Lazy loading** de componentes pesados
- **Índices otimizados** em tenant_id no banco de dados

### Boas Práticas

- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Validação de token em cada requisição
- [ ] Mensagens de erro claras e acionáveis
- [ ] Logs detalhados para auditoria
- [ ] Indicadores visuais de segurança ativa
- [ ] Responsividade mobile-first
- [ ] Acessibilidade WCAG 2.1 nível AA

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
