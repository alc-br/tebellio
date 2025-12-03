# Wireframes - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF007 - Suspensao de Tenant]
**UC Relacionado:** [UC-RF007]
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

### Fluxo Principal - Suspensão de Tenant

```
[Tela 01 - Visualização Detalhada do Tenant]
         │
         ├─→ [Suspender Tenant] ──→ [Modal 01 - Confirmar Suspensão]
         │                                  │
         │                                  └─→ [Confirmar] ──→ [Tela 02 - Estado Suspenso]
         │
         └─→ [Ver Histórico] ──→ [Tela 03 - Timeline de Auditoria]


[Tela 02 - Visualização de Tenant Suspenso]
         │
         └─→ [Reativar Tenant] ──→ [Modal 02 - Confirmar Reativação]
                                          │
                                          └─→ [Confirmar] ──→ [Tela 01 - Estado Ativo]


[Tela 04 - Login Bloqueado] (Experiência do Usuário)
```

---

## Tela 01 - Visualização Detalhada do Tenant (Status: ACTIVE)

### UC Relacionado
- **UC01:** Suspender Tenant
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Tenants > Detalhes > Cartório ABC                  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                    [Suspender Tenant] [✏️ Editar]     │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Cartório ABC - Notas e Protestos│  │   │
│  │  │     [Logo/Ícone     │  │                                 │  │   │
│  │  │      do Cartório]   │  │ CNS: 123456                     │  │   │
│  │  │                     │  │ CNPJ: 12.345.678/0001-90        │  │   │
│  │  │                     │  │ Status: ● ATIVO                 │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Usuários] [Histórico] [Métricas] [Segurança] │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Razão Social:      Cartório ABC - Notas e Protestos   │   │   │
│  │  │  CNS:               123456                              │   │   │
│  │  │  CNPJ:              12.345.678/0001-90                  │   │   │
│  │  │  Responsável:       João da Silva                       │   │   │
│  │  │  Email:             contato@cartoarioabc.com.br         │   │   │
│  │  │  Telefone:          (11) 3456-7890                      │   │   │
│  │  │  Status:            ● ATIVO                             │   │   │
│  │  │                                                          │   │   │
│  │  │  Plano e Cobrança                                       │   │   │
│  │  │  ─────────────────                                      │   │   │
│  │  │                                                          │   │   │
│  │  │  Plano:             Profissional                        │   │   │
│  │  │  Vencimento:        15/12/2025                          │   │   │
│  │  │  Situação:          ✓ Em dia                            │   │   │
│  │  │  Próx. Cobrança:    R$ 499,00                           │   │   │
│  │  │                                                          │   │   │
│  │  │  Estatísticas de Uso                                    │   │   │
│  │  │  ────────────────────                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  Usuários ativos:   12 / 20                             │   │   │
│  │  │  Storage usado:     85 GB / 200 GB                      │   │   │
│  │  │  Documentos:        1.245 arquivos                      │   │   │
│  │  │  Último acesso:     01/12/2025 14:32                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria                                              │   │   │
│  │  │  ─────────                                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:         10/01/2024 09:00:00                 │   │   │
│  │  │  Criado por:        Super Admin (admin@ged.com.br)      │   │   │
│  │  │  Atualizado em:     28/11/2025 16:45:12                 │   │   │
│  │  │  Por:               Maria Santos (maria@ged.com.br)     │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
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
│ [← Voltar]                │
│                           │
│ Cartório ABC              │
│                           │
│ ┌───────────────────────┐ │
│ │  [Logo do Cartório]   │ │
│ │                       │ │
│ │  CNS: 123456          │ │
│ │  Status: ● ATIVO      │ │
│ └───────────────────────┘ │
│                           │
│ [Geral ▼]                 │
│                           │
│ Razão Social:             │
│ Cartório ABC - Notas...   │
│                           │
│ CNPJ:                     │
│ 12.345.678/0001-90        │
│                           │
│ Email:                    │
│ contato@cartoarioabc...   │
│                           │
│ Plano: Profissional       │
│ Vencimento: 15/12/2025    │
│ Situação: ✓ Em dia        │
│                           │
│ Usuários: 12 / 20         │
│ Storage: 85 GB / 200 GB   │
│                           │
│ [Suspender Tenant]        │
│ [Editar Dados]            │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│      ⏳ Carregando tenant...    │
│                                 │
│     [████████░░░░] 60%          │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar tenant     │
│                                 │
│   Não foi possível carregar     │
│   as informações do tenant.     │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Modal 01 - Confirmar Suspensão de Tenant

### UC Relacionado
- **UC01:** Suspender Tenant
- **Ator:** Super Admin

### Layout Desktop

```
                ┌─────────────────────────────────────────────────┐
                │ Confirmar Suspensão de Tenant             [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ⚠️ Atenção: Ação Administrativa Crítica        │
                │                                                 │
                │  Você está prestes a suspender:                 │
                │                                                 │
                │  • Razão Social: Cartório ABC - Notas e...      │
                │  • CNS: 123456                                  │
                │  • CNPJ: 12.345.678/0001-90                     │
                │  • Usuários ativos: 12                          │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ ⚠️ Consequências da Suspensão:           │  │
                │  │                                          │  │
                │  │ ✗ Login bloqueado para todos usuários    │  │
                │  │ ✗ Todas as sessões ativas invalidadas    │  │
                │  │ ✗ Upload de documentos bloqueado         │  │
                │  │ ✗ APIs POST/PUT/DELETE bloqueadas        │  │
                │  │ ✓ APIs GET continuam funcionando         │  │
                │  │ ✓ Downloads permitidos                   │  │
                │  │ ✓ Dados preservados por 90 dias          │  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                │  Motivo da Suspensão: *                         │
                │  [Selecione o motivo                      ▼]    │
                │  ○ Inadimplência                                │
                │  ○ Violação de Termos                           │
                │  ○ Solicitação do Cliente                       │
                │  ○ Investigação de Segurança                    │
                │  ○ Manutenção                                   │
                │  ○ Outro                                        │
                │                                                 │
                │  Observações: *                                 │
                │  [_____________________________________________] │
                │  [_____________________________________________] │
                │  [_____________________________________________] │
                │  0 / 500 caracteres                             │
                │  ℹ️ Obrigatório quando Motivo = "Outro"         │
                │                                                 │
                │  ☐ Confirmo que desejo suspender este tenant    │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │         [Cancelar]         [Confirmar Suspensão]│
                │                            (desabilitado)       │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Estados do Modal

#### Estado: Motivo "Outro" Selecionado
```
                │  Motivo da Suspensão: *                         │
                │  [Outro                                   ▼]    │
                │                                                 │
                │  Observações: * (OBRIGATÓRIO)                   │
                │  [_____________________________________________] │
                │  [_____________________________________________] │
                │  [_____________________________________________] │
                │  0 / 500 caracteres                             │
                │  ⚠️ Campo obrigatório quando Motivo = "Outro"   │
```

#### Estado: Checkbox Confirmado
```
                │  ☑ Confirmo que desejo suspender este tenant    │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │         [Cancelar]         [Confirmar Suspensão]│
                │                            (HABILITADO)         │
```

#### Estado: Processando
```
                ┌─────────────────────────────────────────────────┐
                │ Suspendendo Tenant...                     [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │               ⏳                                │
                │                                                 │
                │         Processando suspensão...                │
                │                                                 │
                │     [████████████████████] 100%                 │
                │                                                 │
                │     • Alterando status...            ✓          │
                │     • Invalidando sessões...         ✓          │
                │     • Enviando notificações...       ⏳         │
                │     • Registrando auditoria...       ○          │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

---

## Tela 02 - Visualização Detalhada do Tenant (Status: SUSPENDED)

### UC Relacionado
- **UC02:** Reativar Tenant
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Tenants > Detalhes > Cartório ABC (SUSPENSO)       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [Reativar Tenant] [✏️ Editar]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ TENANT SUSPENSO                                        │  │   │
│  │  │                                                           │  │   │
│  │  │ Este cartório está suspenso e com acesso bloqueado.      │  │   │
│  │  │                                                           │  │   │
│  │  │ • Suspenso em: 25/11/2025 às 14:30                       │  │   │
│  │  │ • Dias suspenso: 6 dias                                  │  │   │
│  │  │ • Motivo: Inadimplência                                  │  │   │
│  │  │ • Suspenso por: Super Admin (admin@ged.com.br)           │  │   │
│  │  │ • Arquivamento em: 84 dias (23/02/2026)                  │  │   │
│  │  │                                                           │  │   │
│  │  │ Observações: Pagamento em atraso há 30 dias. Cliente    │  │   │
│  │  │ notificado via email e telefone.                         │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Cartório ABC - Notas e Protestos│  │   │
│  │  │     [Logo/Ícone     │  │                                 │  │   │
│  │  │      do Cartório]   │  │ CNS: 123456                     │  │   │
│  │  │     [SUSPENSO]      │  │ CNPJ: 12.345.678/0001-90        │  │   │
│  │  │                     │  │ Status: ⚠️ SUSPENSO              │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Usuários] [Histórico] [Métricas] [Segurança] │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Razão Social:      Cartório ABC - Notas e Protestos   │   │   │
│  │  │  CNS:               123456                              │   │   │
│  │  │  CNPJ:              12.345.678/0001-90                  │   │   │
│  │  │  Responsável:       João da Silva                       │   │   │
│  │  │  Email:             contato@cartoarioabc.com.br         │   │   │
│  │  │  Telefone:          (11) 3456-7890                      │   │   │
│  │  │  Status:            ⚠️ SUSPENSO                          │   │   │
│  │  │                                                          │   │   │
│  │  │  Informações de Suspensão                               │   │   │
│  │  │  ─────────────────────────                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Data Suspensão:    25/11/2025 14:30:15                 │   │   │
│  │  │  Dias suspenso:     6 dias                              │   │   │
│  │  │  Motivo:            Inadimplência                       │   │   │
│  │  │  Suspenso por:      Super Admin (admin@ged.com.br)      │   │   │
│  │  │  Observações:       Pagamento em atraso há 30 dias...   │   │   │
│  │  │  Arquivamento:      Em 84 dias (23/02/2026)             │   │   │
│  │  │                                                          │   │   │
│  │  │  Restrições Ativas                                      │   │   │
│  │  │  ──────────────────                                     │   │   │
│  │  │                                                          │   │   │
│  │  │  ✗ Login bloqueado para 12 usuários                     │   │   │
│  │  │  ✗ Upload de documentos bloqueado                       │   │   │
│  │  │  ✗ APIs POST/PUT/DELETE retornam 403                    │   │   │
│  │  │  ✓ APIs GET continuam funcionando                       │   │   │
│  │  │  ✓ Downloads permitidos                                 │   │   │
│  │  │                                                          │   │   │
│  │  │  Estatísticas de Uso (Antes da Suspensão)               │   │   │
│  │  │  ──────────────────────────────────────                 │   │   │
│  │  │                                                          │   │   │
│  │  │  Usuários:          12 / 20                             │   │   │
│  │  │  Storage usado:     85 GB / 200 GB                      │   │   │
│  │  │  Documentos:        1.245 arquivos                      │   │   │
│  │  │  Último acesso:     25/11/2025 14:25 (antes suspensão)  │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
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
│ [← Voltar]                │
│                           │
│ ┌───────────────────────┐ │
│ │ ⚠️ TENANT SUSPENSO    │ │
│ │                       │ │
│ │ Suspenso em:          │ │
│ │ 25/11/2025            │ │
│ │                       │ │
│ │ Motivo:               │ │
│ │ Inadimplência         │ │
│ │                       │ │
│ │ Arquivamento:         │ │
│ │ Em 84 dias            │ │
│ └───────────────────────┘ │
│                           │
│ Cartório ABC              │
│                           │
│ CNS: 123456               │
│ Status: ⚠️ SUSPENSO       │
│                           │
│ Razão Social:             │
│ Cartório ABC - Notas...   │
│                           │
│ CNPJ:                     │
│ 12.345.678/0001-90        │
│                           │
│ Restrições:               │
│ ✗ Login bloqueado         │
│ ✗ Upload bloqueado        │
│ ✓ Consultas ativas        │
│                           │
│ [Reativar Tenant]         │
│ [Ver Histórico]           │
│                           │
└───────────────────────────┘
```

---

## Modal 02 - Confirmar Reativação de Tenant

### UC Relacionado
- **UC02:** Reativar Tenant
- **Ator:** Super Admin

### Layout Desktop

```
                ┌─────────────────────────────────────────────────┐
                │ Reativar Tenant                           [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │  ℹ️ Reativação de Tenant Suspenso               │
                │                                                 │
                │  Você está prestes a reativar:                  │
                │                                                 │
                │  • Razão Social: Cartório ABC - Notas e...      │
                │  • CNS: 123456                                  │
                │  • CNPJ: 12.345.678/0001-90                     │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ 📋 Informações da Suspensão:             │  │
                │  │                                          │  │
                │  │ • Data Suspensão: 25/11/2025 14:30       │  │
                │  │ • Dias Suspenso: 6 dias                  │  │
                │  │ • Motivo Original: Inadimplência         │  │
                │  │ • Suspenso Por: Super Admin              │  │
                │  │ • Dias Restantes: 84 dias                │  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                │  ┌───────────────────────────────────────────┐  │
                │  │ ✓ Ao reativar, o tenant terá:            │  │
                │  │                                          │  │
                │  │ ✓ Login liberado para todos usuários     │  │
                │  │ ✓ Upload de documentos liberado          │  │
                │  │ ✓ APIs POST/PUT/DELETE liberadas         │  │
                │  │ ✓ Acesso completo restaurado             │  │
                │  │ ✓ Email de reativação enviado            │  │
                │  └───────────────────────────────────────────┘  │
                │                                                 │
                │  Observação de Reativação: (opcional)           │
                │  [_____________________________________________] │
                │  [_____________________________________________] │
                │  0 / 500 caracteres                             │
                │  ℹ️ Ex: "Pagamento regularizado em 01/12/2025"  │
                │                                                 │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │            [Cancelar]         [Reativar Tenant] │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

### Estados do Modal

#### Estado: Processando
```
                ┌─────────────────────────────────────────────────┐
                │ Reativando Tenant...                      [×]   │
                ├─────────────────────────────────────────────────┤
                │                                                 │
                │               ⏳                                │
                │                                                 │
                │          Processando reativação...              │
                │                                                 │
                │     [████████████████████] 100%                 │
                │                                                 │
                │     • Alterando status...            ✓          │
                │     • Limpando dados suspensão...    ✓          │
                │     • Enviando notificações...       ⏳         │
                │     • Registrando auditoria...       ○          │
                │                                                 │
                └─────────────────────────────────────────────────┘
```

---

## Tela 03 - Timeline de Auditoria (Histórico de Suspensões)

### UC Relacionado
- **UC01, UC02:** Visualizar histórico
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Tenants > Cartório ABC > Histórico de Auditoria    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Histórico de Auditoria - Cartório ABC                          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros:                                                       │   │
│  │  [Todas Ações        ▼]  [Período: Últimos 90 dias      ▼]     │   │
│  │  [Todos Usuários     ▼]  [_____________] [🔍 Buscar]            │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────────┐  │   │
│  │  │                                                           │  │   │
│  │  │  Timeline de Eventos                                      │  │   │
│  │  │  ───────────────────                                      │  │   │
│  │  │                                                           │  │   │
│  │  │  ○─────────────────────────────────────────────────────   │  │   │
│  │  │  │ 01/12/2025 10:15:30                                   │  │   │
│  │  │  │ ✓ REATIVAÇÃO DE TENANT                                │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Por: Super Admin (admin@ged.com.br)                  │  │   │
│  │  │  │ Observação: Pagamento regularizado                   │  │   │
│  │  │  │ Status: SUSPENDED → ACTIVE                           │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ [Ver Detalhes]                                       │  │   │
│  │  │                                                           │  │   │
│  │  │  ●─────────────────────────────────────────────────────   │  │   │
│  │  │  │ 25/11/2025 14:30:15                                   │  │   │
│  │  │  │ ⚠️ SUSPENSÃO DE TENANT                                │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Por: Super Admin (admin@ged.com.br)                  │  │   │
│  │  │  │ Motivo: Inadimplência                                │  │   │
│  │  │  │ Observação: Pagamento em atraso há 30 dias.          │  │   │
│  │  │  │ Cliente notificado via email e telefone.             │  │   │
│  │  │  │ Status: ACTIVE → SUSPENDED                           │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Ações Executadas:                                    │  │   │
│  │  │  │ ✓ Sessões invalidadas: 5 sessões ativas              │  │   │
│  │  │  │ ✓ Email enviado para: contato@cartoarioabc.com.br    │  │   │
│  │  │  │ ✓ Log de auditoria registrado                        │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ [Ver Detalhes]                                       │  │   │
│  │  │                                                           │  │   │
│  │  │  ○─────────────────────────────────────────────────────   │  │   │
│  │  │  │ 15/09/2025 09:20:45                                   │  │   │
│  │  │  │ ✓ REATIVAÇÃO DE TENANT                                │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Por: Super Admin (admin@ged.com.br)                  │  │   │
│  │  │  │ Observação: Manutenção concluída                     │  │   │
│  │  │  │ Status: SUSPENDED → ACTIVE                           │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ [Ver Detalhes]                                       │  │   │
│  │  │                                                           │  │   │
│  │  │  ●─────────────────────────────────────────────────────   │  │   │
│  │  │  │ 14/09/2025 22:00:00                                   │  │   │
│  │  │  │ ⚠️ SUSPENSÃO DE TENANT                                │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Por: Sistema Automático                              │  │   │
│  │  │  │ Motivo: Manutenção                                   │  │   │
│  │  │  │ Observação: Manutenção programada do banco de dados  │  │   │
│  │  │  │ Status: ACTIVE → SUSPENDED                           │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ [Ver Detalhes]                                       │  │   │
│  │  │                                                           │  │   │
│  │  │  ○─────────────────────────────────────────────────────   │  │   │
│  │  │  │ 10/01/2024 09:00:00                                   │  │   │
│  │  │  │ ✓ TENANT CRIADO                                       │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ Por: Super Admin (admin@ged.com.br)                  │  │   │
│  │  │  │ Status: PENDING → ACTIVE                             │  │   │
│  │  │  │                                                       │  │   │
│  │  │  │ [Ver Detalhes]                                       │  │   │
│  │  │                                                           │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  Mostrando 5 de 5 eventos                                      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Login Bloqueado (Experiência do Usuário)

### UC Relacionado
- **UC03:** Bloquear Acesso Usuario
- **Ator:** Usuario do Sistema

### Layout Desktop

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                         GED NOTARIAL                                    │
│                         Sistema de Gestão Eletrônica de Documentos      │
│                                                                         │
│                                                                         │
│     ┌─────────────────────────────────────────────────────────────┐    │
│     │                                                             │    │
│     │                      [Logo GED]                             │    │
│     │                                                             │    │
│     │  ┌───────────────────────────────────────────────────────┐  │    │
│     │  │                                                       │  │    │
│     │  │  ⚠️ Acesso Bloqueado                                  │  │    │
│     │  │                                                       │  │    │
│     │  │  Seu cartório está temporariamente suspenso.          │  │    │
│     │  │                                                       │  │    │
│     │  │  O acesso ao sistema está bloqueado no momento.       │  │    │
│     │  │  Para mais informações, entre em contato com o        │  │    │
│     │  │  suporte técnico.                                     │  │    │
│     │  │                                                       │  │    │
│     │  │  ┌─────────────────────────────────────────────────┐  │  │    │
│     │  │  │ 📧 Email: suporte@gednotarial.com.br           │  │  │    │
│     │  │  │ 📞 Telefone: 0800 123 4567                     │  │  │    │
│     │  │  │ 💬 Chat: Disponível 24/7                       │  │  │    │
│     │  │  └─────────────────────────────────────────────────┘  │  │    │
│     │  │                                                       │  │    │
│     │  │  ℹ️ Suas integrações via API continuam funcionando   │  │    │
│     │  │  em modo de consulta (somente leitura).              │  │    │
│     │  │                                                       │  │    │
│     │  └───────────────────────────────────────────────────────┘  │    │
│     │                                                             │    │
│     │                      [Voltar ao Login]                      │    │
│     │                                                             │    │
│     └─────────────────────────────────────────────────────────────┘    │
│                                                                         │
│                                                                         │
│                    © 2025 GED Notarial - Todos os direitos reservados  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│                           │
│     GED NOTARIAL          │
│                           │
│   ┌───────────────────┐   │
│   │                   │   │
│   │   [Logo GED]      │   │
│   │                   │   │
│   └───────────────────┘   │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │ ⚠️ Acesso Bloqueado   │ │
│ │                       │ │
│ │ Seu cartório está     │ │
│ │ temporariamente       │ │
│ │ suspenso.             │ │
│ │                       │ │
│ │ O acesso ao sistema   │ │
│ │ está bloqueado.       │ │
│ │                       │ │
│ │ Entre em contato:     │ │
│ │                       │ │
│ │ 📧 suporte@ged...     │ │
│ │ 📞 0800 123 4567      │ │
│ │ 💬 Chat 24/7          │ │
│ │                       │ │
│ │ ℹ️ APIs de consulta   │ │
│ │ continuam ativas.     │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│  [Voltar ao Login]        │
│                           │
│ © 2025 GED Notarial       │
│                           │
└───────────────────────────┘
```

---

## Toast Notifications

### Posicionamento

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Tenant       │ │
│                                  │   suspenso!    │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Tenant         │ │
│ │    reativado!     │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast (Específicos para RF007)

```
Sucesso - Suspensão:
┌───────────────────────────────┐
│ ✓ Tenant suspenso com sucesso │
│ Email enviado ao cartório     │
│ [×]                           │
└───────────────────────────────┘

Sucesso - Reativação:
┌───────────────────────────────┐
│ ✓ Tenant reativado            │
│ Acesso restaurado             │
│ [×]                           │
└───────────────────────────────┘

Erro - Suspensão:
┌───────────────────────────────┐
│ ✗ Erro ao suspender tenant    │
│ Tente novamente               │
│ [×]                           │
└───────────────────────────────┘

Aviso - Arquivamento Próximo:
┌───────────────────────────────┐
│ ⚠ Tenant será arquivado em    │
│ 7 dias                        │
│ [×]                           │
└───────────────────────────────┘

Informação - Email Falhou:
┌───────────────────────────────┐
│ ℹ️ Tenant suspenso, mas email │
│ não foi enviado               │
│ [×]                           │
└───────────────────────────────┘
```

---

## Modal - Sucesso na Suspensão

```
                ┌─────────────────────────────────────┐
                │ Tenant Suspenso               [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Tenant suspenso com sucesso!       │
                │                                     │
                │  Cartório: Cartório ABC             │
                │  CNS: 123456                        │
                │  Status: SUSPENDED                  │
                │                                     │
                │  Ações executadas:                  │
                │  ✓ Status alterado                  │
                │  ✓ Sessões invalidadas (5)          │
                │  ✓ Email enviado                    │
                │  ✓ Log registrado                   │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erro na Suspensão

```
                ┌─────────────────────────────────────┐
                │ Erro ao Suspender             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não foi possível suspender         │
                │  o tenant.                          │
                │                                     │
                │  Erro: Tenant já está suspenso      │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes técnicos:          │    │
                │  │ HTTP 400 Bad Request        │    │
                │  │ tenant_already_suspended    │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Detalhes]         [Fechar]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Estados da Tela - Operações via API

### Estado: API GET Permitida (Tenant Suspenso)

```json
// Requisição GET permitida mesmo com tenant suspenso
GET /api/v1/livros
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGci...

// Resposta 200 OK
{
  "status": "success",
  "data": [
    {
      "id": "uuid-1234",
      "codigo": "A",
      "nome": "Livro A - Nascimentos",
      "competencia": "CIVIL"
    }
  ],
  "meta": {
    "tenant_status": "SUSPENDED",
    "warning": "Tenant suspenso. Operações de escrita bloqueadas."
  }
}
```

### Estado: API POST Bloqueada (Tenant Suspenso)

```json
// Requisição POST bloqueada
POST /api/v1/livros
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGci...
{
  "codigo": "B",
  "nome": "Livro B"
}

// Resposta 403 Forbidden
{
  "status": 403,
  "error": "Forbidden",
  "message": "Tenant suspenso. Operações de escrita bloqueadas.",
  "code": "TENANT_SUSPENDED",
  "support": "suporte@gednotarial.com.br",
  "details": {
    "tenant_id": "uuid-tenant-123",
    "suspended_at": "2025-11-25T14:30:15Z",
    "reason": "Inadimplência"
  }
}
```

---

## Componentes Reutilizáveis

### Badge de Status do Tenant

```
Status Ativo:
┌─────────────┐
│ ● ATIVO     │
└─────────────┘

Status Suspenso:
┌─────────────┐
│ ⚠️ SUSPENSO │
└─────────────┘

Status Cancelado:
┌─────────────┐
│ ✗ CANCELADO │
└─────────────┘

Status Pendente:
┌─────────────┐
│ ○ PENDENTE  │
└─────────────┘
```

### Contador de Arquivamento

```
┌───────────────────────────────────┐
│ ⏰ Arquivamento Automático        │
│                                   │
│ ┌───────────────────────────────┐ │
│ │                               │ │
│ │        84 dias                │ │
│ │     restantes                 │ │
│ │                               │ │
│ │  [████████████░░░░░░] 93%     │ │
│ │                               │ │
│ │  6 de 90 dias decorridos      │ │
│ │                               │ │
│ └───────────────────────────────┘ │
│                                   │
│ Arquivamento em: 23/02/2026       │
└───────────────────────────────────┘
```

### Lista de Restrições Ativas

```
┌───────────────────────────────────┐
│ Restrições Ativas                 │
├───────────────────────────────────┤
│                                   │
│ ✗ Login bloqueado (12 usuários)   │
│ ✗ Upload de documentos            │
│ ✗ APIs POST/PUT/DELETE            │
│ ✓ APIs GET (consulta)             │
│ ✓ Downloads                       │
│                                   │
└───────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Modal de Suspensão

#### Desktop
```
Modal: 600px largura, centralizado
```

#### Mobile
```
Modal: 100% largura, ocupa tela toda
┌───────────────────────────┐
│ Confirmar Suspensão  [×]  │
├───────────────────────────┤
│                           │
│ ⚠️ Ação Administrativa    │
│                           │
│ Tenant:                   │
│ Cartório ABC              │
│                           │
│ CNS: 123456               │
│                           │
│ Motivo: *                 │
│ [Inadimplência      ▼]    │
│                           │
│ Observações:              │
│ [___________________]     │
│ [___________________]     │
│                           │
│ ☑ Confirmo suspensão      │
│                           │
├───────────────────────────┤
│ [Cancelar]                │
│ [Confirmar]               │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos do modal
Shift+Tab : Volta campo anterior
Enter     : Confirma suspensão/reativação
Esc       : Fecha modal/cancela ação
Space     : Marca checkbox de confirmação
```

### Indicadores de Foco

```
Botão sem foco:  [Suspender Tenant]
Botão com foco:  [█ Suspender Tenant █] (destaque visual)

Checkbox sem foco:  ☐ Confirmo suspensão
Checkbox com foco:  [☐ Confirmo suspensão] (destaque visual)
```

### Labels ARIA

```html
<button aria-label="Suspender tenant Cartório ABC">
  Suspender Tenant
</button>

<input
  type="checkbox"
  aria-label="Confirmo que desejo suspender este tenant"
  aria-required="true"
/>

<div role="alert" aria-live="polite">
  ⚠️ Tenant suspenso. Operações de escrita bloqueadas.
</div>
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React
- **UI Library:** Material-UI (Fuse já utiliza)
- **Ícones:** Material Icons
- **Notificações:** Notistack (toast)
- **Timeline:** Material-UI Timeline Component

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Status Ativo: Verde (#4caf50)
  - Status Suspenso: Laranja/Amarelo (#ff9800)
  - Status Cancelado: Vermelho (#f44336)
  - Status Pendente: Cinza (#9e9e9e)
- **Tipografia:** Roboto (padrão Material-UI)
- **Animações:** Transições suaves (200-300ms)

### Validações Client-Side
- [ ] Motivo de suspensão obrigatório
- [ ] Observação obrigatória quando Motivo = "Outro"
- [ ] Checkbox de confirmação obrigatório para suspender
- [ ] Limite de 500 caracteres nas observações

### Validações Server-Side
- [ ] Tenant existe
- [ ] Tenant não está cancelado
- [ ] Usuário tem permissão de Super Admin
- [ ] Status atual permite a transição

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states durante processamento
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação obrigatória para ações críticas
- [ ] Emails de notificação enviados de forma assíncrona
- [ ] Logs de auditoria registrados em todas as operações
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
