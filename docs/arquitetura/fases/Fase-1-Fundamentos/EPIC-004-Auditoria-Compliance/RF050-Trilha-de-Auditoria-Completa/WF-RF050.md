# Wireframes - RF050

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF050 - Trilha de Auditoria Completa]
**UC Relacionado:** [UC-RF050]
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
[Tela 01 - Consulta de Logs de Auditoria]
         │
         ├─→ [Expandir Registro] ──→ [Tela 02 - Detalhes do Log]
         │
         ├─→ [Filtros Avançados] ──→ [Tela 03 - Filtros]
         │
         ├─→ [Verificar Integridade] ──→ [Tela 04 - Verificação]
         │
         └─→ [Relatórios] ──→ [Tela 05 - Geração de Relatórios]
```

---

## Tela 01 - Consulta de Logs de Auditoria

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **UC02:** Registrar Acesso ao Sistema
- **UC03:** Registrar Alteração de Dados
- **Ator:** Administrador, Auditor, Gestor

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Logs de Auditoria                               │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Filtros de Auditoria                                              [▼]   │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  Período:                                                                │   │
│  │  De: [__/__/____ __:__]  Até: [__/__/____ __:__]  [Hoje] [7D] [30D]    │   │
│  │                                                                          │   │
│  │  Usuário:                    Ação:                     Status:           │   │
│  │  [Todos os usuários    ▼]   [Todas as ações     ▼]   [Todos      ▼]    │   │
│  │                                                                          │   │
│  │  Recurso:                    Tipo de Recurso:         IP:               │   │
│  │  [___________________]       [Todos os tipos    ▼]   [___________]      │   │
│  │                                                                          │   │
│  │  Tenant:                     Sessão:                                    │   │
│  │  [Selecionar tenant    ▼]   [ID da Sessão (UUID)____________]           │   │
│  │                                                                          │   │
│  │  [🔍 Buscar]  [Limpar Filtros]                    [Filtros Avançados]   │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  Resultados: 1.247 eventos encontrados (últimas 24h)                            │
│                                                      [Exportar ▼] [🔄 Atualizar]│
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Timestamp      │ Usuário      │ Ação      │ Recurso       │ Status│ +  │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ joao.silva   │ UPDATE    │ Livro: A-001  │ ✓ OK  │ ►  │   │
│  │ 14:32:15       │              │           │ (Livro)       │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ maria.souza  │ CREATE    │ Ato: 1234     │ ✓ OK  │ ►  │   │
│  │ 14:28:42       │              │           │ (Ato)         │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ admin        │ LOGIN     │ Session       │ ✓ OK  │ ►  │   │
│  │ 14:15:03       │              │_SUCCESS   │               │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ pedro.costa  │ DELETE    │ Doc: XYZ-789  │ ✓ OK  │ ►  │   │
│  │ 13:57:21       │              │           │ (Documento)   │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ SYSTEM       │ CONFIG    │ Tenant:       │ ✓ OK  │ ►  │   │
│  │ 12:00:01       │              │_CHANGE    │ Cartorio-01   │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ ana.lima     │ LOGIN     │ Session       │ ✗ ERR │ ►  │   │
│  │ 11:45:12       │              │_FAILED    │               │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ carlos.dias  │ ACCESS    │ Rel. Financ.  │ ⚠ DEN │ ►  │   │
│  │ 11:22:08       │              │_DENIED    │               │       │    │   │
│  ├────────────────┼──────────────┼───────────┼───────────────┼───────┼────┤   │
│  │ 2025-12-01     │ julia.ramos  │ UPDATE    │ User: 456     │ ✓ OK  │ ►  │   │
│  │ 10:18:55       │              │           │ (Usuario)     │       │    │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  [Verificar Integridade da Chain]        « [1] [2] [3] ... [125] »             │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

**Nota:** Menu mobile é do Fuse. Este wireframe mostra apenas o conteúdo.

```
┌───────────────────────────────┐
│ ÁREA DE CONTEÚDO              │
├───────────────────────────────┤
│                               │
│ Logs de Auditoria             │
│                               │
│ [Filtros]              [🔄]   │
│                               │
│ ┌───────────────────────────┐ │
│ │ 2025-12-01 14:32:15      │ │
│ │ joao.silva               │ │
│ │ UPDATE > Livro: A-001    │ │
│ │ ✓ SUCCESS                │ │
│ │ [Detalhes ►]             │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 2025-12-01 14:28:42      │ │
│ │ maria.souza              │ │
│ │ CREATE > Ato: 1234       │ │
│ │ ✓ SUCCESS                │ │
│ │ [Detalhes ►]             │ │
│ └───────────────────────────┘ │
│                               │
│ ┌───────────────────────────┐ │
│ │ 2025-12-01 14:15:03      │ │
│ │ admin                    │ │
│ │ LOGIN_SUCCESS            │ │
│ │ ✓ SUCCESS                │ │
│ │ [Detalhes ►]             │ │
│ └───────────────────────────┘ │
│                               │
│      [←] [1] [2] [→]          │
│                               │
│ [Exportar] [Verificar Chain]  │
│                               │
└───────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│   ⏳ Carregando logs...         │
│                                 │
│   [████████████░░░░] 75%        │
│                                 │
│   Processando 1.247 registros   │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum log encontrado         │
│                                 │
│   Ajuste os filtros para        │
│   visualizar eventos de         │
│   auditoria.                    │
│                                 │
│   [Limpar Filtros]              │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar logs       │
│                                 │
│   Não foi possível conectar     │
│   ao sistema de auditoria.      │
│                                 │
│   Erro: Connection timeout      │
│   Código: AUDIT-500-CONN        │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Chain Corrompida
```
┌─────────────────────────────────┐
│                                 │
│   ⚠️ ALERTA CRÍTICO              │
│                                 │
│   Integridade comprometida!     │
│                                 │
│   Hash chain quebrada detectada │
│   no intervalo:                 │
│                                 │
│   De: 2025-12-01 12:00:00       │
│   Até: 2025-12-01 14:30:00      │
│                                 │
│   Registros afetados: 37        │
│                                 │
│   [Ver Detalhes] [Investigar]   │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Detalhes do Log de Auditoria

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **UC03:** Registrar Alteração de Dados
- **Ator:** Administrador, Auditor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Logs > Detalhes                                 │
│                                                               [← Voltar]         │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Detalhes do Evento de Auditoria                                         │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  ┌─ Abas ────────────────────────────────────────────────────────────┐  │   │
│  │  │ [● Geral] [Contexto] [Alterações] [Integridade] [Técnico]        │  │   │
│  │  ├────────────────────────────────────────────────────────────────────┤  │   │
│  │  │                                                                    │  │   │
│  │  │  Informações Gerais                                               │  │   │
│  │  │  ───────────────────                                              │  │   │
│  │  │                                                                    │  │   │
│  │  │  ID do Evento:     a1b2c3d4-e5f6-7890-abcd-ef1234567890          │  │   │
│  │  │  Timestamp (UTC):  2025-12-01 14:32:15.847                        │  │   │
│  │  │  Timestamp Local:  2025-12-01 11:32:15 (GMT-3)                    │  │   │
│  │  │                                                                    │  │   │
│  │  │  Ação Executada:   UPDATE                                         │  │   │
│  │  │  Status:           ✓ SUCCESS                                      │  │   │
│  │  │  Duração:          127 ms                                         │  │   │
│  │  │                                                                    │  │   │
│  │  │  Usuário                                                           │  │   │
│  │  │  ────────                                                          │  │   │
│  │  │                                                                    │  │   │
│  │  │  Nome:             João Silva                                     │  │   │
│  │  │  Email:            joao.silva@cartorio.com                        │  │   │
│  │  │  ID:               user-uuid-12345                                │  │   │
│  │  │  Perfil:           Escrevente                                     │  │   │
│  │  │                                                                    │  │   │
│  │  │  Recurso Afetado                                                  │  │   │
│  │  │  ────────────────                                                 │  │   │
│  │  │                                                                    │  │   │
│  │  │  Tipo:             Livro                                          │  │   │
│  │  │  ID:               livro-uuid-67890                               │  │   │
│  │  │  Identificação:    Livro A-001 - Nascimentos                      │  │   │
│  │  │  Tenant:           Cartório 1º Ofício (tenant-uuid-abc123)        │  │   │
│  │  │                                                                    │  │   │
│  │  │  Contexto Técnico                                                 │  │   │
│  │  │  ─────────────────                                                │  │   │
│  │  │                                                                    │  │   │
│  │  │  IP de Origem:     192.168.1.42                                   │  │   │
│  │  │  User Agent:       Mozilla/5.0 (Windows NT 10.0)...               │  │   │
│  │  │  Session ID:       session-uuid-xyz789                            │  │   │
│  │  │  Request ID:       req-uuid-123abc                                │  │   │
│  │  │                                                                    │  │   │
│  │  └────────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ ℹ️ Ações Disponíveis                                                     │   │
│  │                                                                          │   │
│  │  [Exportar JSON] [Copiar ID] [Ver em Timeline] [Verificar Integridade]  │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Alterações (Diff)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ────────────────────────────────────────────────────────────────────┐  │
│  │ [Geral] [Contexto] [● Alterações] [Integridade] [Técnico]                │  │
│  ├────────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                            │  │
│  │  Alterações Detectadas                                                    │  │
│  │  ─────────────────────                                                    │  │
│  │                                                                            │  │
│  │  3 campos alterados nesta operação                                        │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Campo: nome                                                        │   │  │
│  │  │ Tipo: VARCHAR(200)                                                 │   │  │
│  │  ├────────────────────────────────────────────────────────────────────┤   │  │
│  │  │                                                                    │   │  │
│  │  │ Valor Anterior:                                                    │   │  │
│  │  │ ┌──────────────────────────────────────────────────────────────┐   │   │  │
│  │  │ │ Livro de Notas 1                                             │   │   │  │
│  │  │ └──────────────────────────────────────────────────────────────┘   │   │  │
│  │  │                                                                    │   │  │
│  │  │ Valor Novo:                                                        │   │  │
│  │  │ ┌──────────────────────────────────────────────────────────────┐   │   │  │
│  │  │ │ Livro de Notas 001 - Escrituras Públicas                     │   │   │  │
│  │  │ └──────────────────────────────────────────────────────────────┘   │   │  │
│  │  │                                                                    │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Campo: status                                                      │   │  │
│  │  │ Tipo: ENUM                                                         │   │  │
│  │  ├────────────────────────────────────────────────────────────────────┤   │  │
│  │  │                                                                    │   │  │
│  │  │ Valor Anterior:   ● ABERTO                                        │   │  │
│  │  │ Valor Novo:       ○ ENCERRADO                                     │   │  │
│  │  │                                                                    │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Campo: data_encerramento                                           │   │  │
│  │  │ Tipo: DATE                                                         │   │  │
│  │  ├────────────────────────────────────────────────────────────────────┤   │  │
│  │  │                                                                    │   │  │
│  │  │ Valor Anterior:   NULL                                            │   │  │
│  │  │ Valor Novo:       2025-12-01                                      │   │  │
│  │  │                                                                    │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Integridade

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ────────────────────────────────────────────────────────────────────┐  │
│  │ [Geral] [Contexto] [Alterações] [● Integridade] [Técnico]                │  │
│  ├────────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                            │  │
│  │  Verificação de Integridade                                               │  │
│  │  ───────────────────────────                                              │  │
│  │                                                                            │  │
│  │  Status da Chain: ✓ ÍNTEGRA                                               │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Hash do Registro                                                   │   │  │
│  │  │                                                                    │   │  │
│  │  │ SHA-256:                                                           │   │  │
│  │  │ e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855   │   │  │
│  │  │                                                                    │   │  │
│  │  │ [Copiar] [Verificar]                                              │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Hash do Registro Anterior                                          │   │  │
│  │  │                                                                    │   │  │
│  │  │ SHA-256:                                                           │   │  │
│  │  │ d4e1f35820bc6c42d3f5f9e3a8b7c6d5e4f35820bc6c42d3f5f9e3a8b7c6d5   │   │  │
│  │  │                                                                    │   │  │
│  │  │ [Ver Registro Anterior]                                           │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Assinatura Digital                                                 │   │  │
│  │  │                                                                    │   │  │
│  │  │ Algoritmo:     RSA-2048                                           │   │  │
│  │  │ Status:        ✓ VÁLIDA                                           │   │  │
│  │  │ Assinado por:  Sistema GED (chave: KEY-PROD-001)                  │   │  │
│  │  │ Data:          2025-12-01 14:32:15 UTC                            │   │  │
│  │  │                                                                    │   │  │
│  │  │ Signature:                                                         │   │  │
│  │  │ MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA3...                  │   │  │
│  │  │                                                                    │   │  │
│  │  │ [Verificar Assinatura] [Exportar Certificado]                     │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ Chain de Integridade                                               │   │  │
│  │  │                                                                    │   │  │
│  │  │  [Log N-2] ──→ [Log N-1] ──→ [●Log Atual] ──→ [Log N+1]          │   │  │
│  │  │     ✓              ✓              ✓                ✓              │   │  │
│  │  │                                                                    │   │  │
│  │  │  Posição na chain: 1.247 de 1.250                                 │   │  │
│  │  │                                                                    │   │  │
│  │  │  [Verificar Chain Completa]                                       │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ ℹ️ Este registro está protegido contra alterações e exclusões.     │   │  │
│  │  │   Qualquer modificação será detectada pela verificação de hash.   │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Aba: Técnico (JSON Completo)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌─ Abas ────────────────────────────────────────────────────────────────────┐  │
│  │ [Geral] [Contexto] [Alterações] [Integridade] [● Técnico]                │  │
│  ├────────────────────────────────────────────────────────────────────────────┤  │
│  │                                                                            │  │
│  │  Payload Completo (JSON)                            [Copiar] [Exportar]   │  │
│  │  ────────────────────────                                                 │  │
│  │                                                                            │  │
│  │  ┌────────────────────────────────────────────────────────────────────┐   │  │
│  │  │ {                                                                  │   │  │
│  │  │   "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",                    │   │  │
│  │  │   "timestamp": "2025-12-01T14:32:15.847Z",                         │   │  │
│  │  │   "tenant_id": "tenant-uuid-abc123",                               │   │  │
│  │  │   "user_id": "user-uuid-12345",                                    │   │  │
│  │  │   "session_id": "session-uuid-xyz789",                             │   │  │
│  │  │   "action": "UPDATE",                                              │   │  │
│  │  │   "resource_type": "livro",                                        │   │  │
│  │  │   "resource_id": "livro-uuid-67890",                               │   │  │
│  │  │   "old_values": {                                                  │   │  │
│  │  │     "nome": "Livro de Notas 1",                                    │   │  │
│  │  │     "status": "ABERTO",                                            │   │  │
│  │  │     "data_encerramento": null                                      │   │  │
│  │  │   },                                                               │   │  │
│  │  │   "new_values": {                                                  │   │  │
│  │  │     "nome": "Livro de Notas 001 - Escrituras Públicas",           │   │  │
│  │  │     "status": "ENCERRADO",                                         │   │  │
│  │  │     "data_encerramento": "2025-12-01"                              │   │  │
│  │  │   },                                                               │   │  │
│  │  │   "ip_address": "192.168.1.42",                                    │   │  │
│  │  │   "user_agent": "Mozilla/5.0 (Windows NT 10.0)...",                │   │  │
│  │  │   "request_id": "req-uuid-123abc",                                 │   │  │
│  │  │   "duration_ms": 127,                                              │   │  │
│  │  │   "status": "SUCCESS",                                             │   │  │
│  │  │   "error_message": null,                                           │   │  │
│  │  │   "hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41...",             │   │  │
│  │  │   "previous_hash": "d4e1f35820bc6c42d3f5f9e3a8b7c6d5..."           │   │  │
│  │  │ }                                                                  │   │  │
│  │  │                                                                    │   │  │
│  │  └────────────────────────────────────────────────────────────────────┘   │  │
│  │                                                                            │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Filtros Avançados

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **Ator:** Administrador, Auditor

### Layout Desktop (Modal)

```
                ┌─────────────────────────────────────────────────────┐
                │ Filtros Avançados de Auditoria              [×]     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │ ┌─ Período Personalizado ──────────────────────┐   │
                │ │                                              │   │
                │ │ De: [01] [/] [12] [/] [2025]  [14] [:] [00]  │   │
                │ │ Até: [01] [/] [12] [/] [2025]  [18] [:] [00] │   │
                │ │                                              │   │
                │ │ Presets:                                     │   │
                │ │ [Última Hora] [Hoje] [Ontem]                 │   │
                │ │ [7 Dias] [30 Dias] [Este Mês]                │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Usuários ───────────────────────────────────┐   │
                │ │                                              │   │
                │ │ [__________________________] [Buscar]        │   │
                │ │                                              │   │
                │ │ ☐ Incluir ações do SYSTEM                    │   │
                │ │ ☐ Incluir ações de APIs                      │   │
                │ │                                              │   │
                │ │ Usuários Selecionados:                       │   │
                │ │ ┌────────────────────────────────────────┐   │   │
                │ │ │ [João Silva ×]  [Maria Souza ×]        │   │   │
                │ │ └────────────────────────────────────────┘   │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Tipos de Ação ──────────────────────────────┐   │
                │ │                                              │   │
                │ │ ☑ CRUD (Create, Read, Update, Delete)        │   │
                │ │   ☑ CREATE   ☑ READ   ☑ UPDATE   ☑ DELETE   │   │
                │ │                                              │   │
                │ │ ☑ Autenticação                               │   │
                │ │   ☑ LOGIN_SUCCESS    ☑ LOGIN_FAILED          │   │
                │ │   ☑ LOGOUT           ☑ TOKEN_REFRESH         │   │
                │ │                                              │   │
                │ │ ☑ Administração                              │   │
                │ │   ☑ CONFIG_CHANGE    ☑ USER_MGMT             │   │
                │ │   ☑ PERMISSION_CHANGE                        │   │
                │ │                                              │   │
                │ │ ☑ Segurança                                  │   │
                │ │   ☑ ACCESS_DENIED    ☑ CROSS_TENANT          │   │
                │ │   ☑ SUSPICIOUS                               │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Recursos ───────────────────────────────────┐   │
                │ │                                              │   │
                │ │ Tipo de Recurso:                             │   │
                │ │ [Selecionar tipo(s)              ▼]          │   │
                │ │                                              │   │
                │ │ ☐ Livro   ☐ Ato   ☐ Documento                │   │
                │ │ ☐ Usuário ☐ Tenant ☐ Configuração            │   │
                │ │                                              │   │
                │ │ ID do Recurso (opcional):                    │   │
                │ │ [_____________________________________]       │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Status e Resultados ────────────────────────┐   │
                │ │                                              │   │
                │ │ ☑ SUCCESS (Sucesso)                          │   │
                │ │ ☑ ERROR (Erro)                               │   │
                │ │ ☑ DENIED (Negado)                            │   │
                │ │                                              │   │
                │ │ Tempo de Execução:                           │   │
                │ │ Min: [____] ms   Max: [____] ms              │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Rede e Origem ──────────────────────────────┐   │
                │ │                                              │   │
                │ │ Endereço IP:                                 │   │
                │ │ [___________________] ou [___/___] (CIDR)    │   │
                │ │                                              │   │
                │ │ User Agent (contém):                         │   │
                │ │ [_____________________________________]       │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                │ ┌─ Integridade ────────────────────────────────┐   │
                │ │                                              │   │
                │ │ ☐ Apenas logs com hash válido                │   │
                │ │ ☐ Apenas logs com assinatura válida          │   │
                │ │ ☐ Flagrar possíveis anomalias                │   │
                │ │                                              │   │
                │ └──────────────────────────────────────────────┘   │
                │                                                     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │       [Limpar Tudo]          [Aplicar Filtros]      │
                │                                                     │
                └─────────────────────────────────────────────────────┘
```

---

## Tela 04 - Verificação de Integridade da Chain

### UC Relacionado
- **UC04:** Garantir Imutabilidade
- **Ator:** Administrador, Auditor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Verificação de Integridade                      │
│                                                               [← Voltar]         │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Verificação de Integridade da Hash Chain                                │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  Período de Verificação:                                                 │   │
│  │                                                                          │   │
│  │  De: [01/12/2025]  Até: [01/12/2025]     [Verificar Período]            │   │
│  │                                                                          │   │
│  │  [Verificar Todos os Logs] [Verificar Últimas 24h] [Verificar Último Mês]│  │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Status da Verificação                                                   │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  ⏳ Verificação em andamento...                                          │   │
│  │                                                                          │   │
│  │  [████████████████████████████████░░░░░░░░] 85%                         │   │
│  │                                                                          │   │
│  │  Registros Verificados: 1.060 / 1.247                                   │   │
│  │  Tempo Decorrido: 00:01:42                                              │   │
│  │  Tempo Estimado: 00:00:18                                               │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Verificações em Tempo Real                                              │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  ✓ Hash Individual:           1.060 / 1.060 OK                          │   │
│  │  ✓ Hash Chain:                1.059 / 1.059 OK                          │   │
│  │  ✓ Assinatura Digital:        1.060 / 1.060 OK                          │   │
│  │  ✓ Sequência de Timestamps:   1.060 / 1.060 OK                          │   │
│  │  ✓ Referências:               1.060 / 1.060 OK                          │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Estado: Verificação Completa (Sucesso)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Resultado da Verificação                                                │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │                                ✓                                         │   │
│  │                                                                          │   │
│  │                 INTEGRIDADE VERIFICADA COM SUCESSO                       │   │
│  │                                                                          │   │
│  │  Período Verificado:    01/12/2025 00:00 - 01/12/2025 23:59             │   │
│  │  Total de Registros:    1.247                                           │   │
│  │  Registros Válidos:     1.247 (100%)                                    │   │
│  │  Tempo de Verificação:  00:02:05                                        │   │
│  │                                                                          │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │ Detalhes da Verificação                                        │     │   │
│  │  │                                                                │     │   │
│  │  │ ✓ Todos os hashes individuais válidos                          │     │   │
│  │  │ ✓ Hash chain íntegra (sem quebras)                             │     │   │
│  │  │ ✓ Todas as assinaturas digitais válidas                        │     │   │
│  │  │ ✓ Timestamps em ordem cronológica                              │     │   │
│  │  │ ✓ Referências entre registros consistentes                     │     │   │
│  │  │ ✓ Nenhuma tentativa de adulteração detectada                   │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  │  Última Verificação:  2025-12-01 15:45:32                               │   │
│  │  Próxima Verificação: 2025-12-02 03:00:00 (automática)                  │   │
│  │                                                                          │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  [Exportar Relatório] [Enviar por Email] [Nova Verificação]             │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Estado: Integridade Comprometida (Erro Crítico)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Resultado da Verificação                                                │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │                                ⚠️                                         │   │
│  │                                                                          │   │
│  │                    ALERTA CRÍTICO: INTEGRIDADE COMPROMETIDA              │   │
│  │                                                                          │   │
│  │  Período Verificado:    01/12/2025 00:00 - 01/12/2025 23:59             │   │
│  │  Total de Registros:    1.247                                           │   │
│  │  Registros Válidos:     1.210 (97%)                                     │   │
│  │  Registros Inválidos:   37 (3%)                                         │   │
│  │  Tempo de Verificação:  00:02:12                                        │   │
│  │                                                                          │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │ ⚠️ PROBLEMAS DETECTADOS                                         │     │   │
│  │  │                                                                │     │   │
│  │  │ ✗ Hash chain quebrada detectada                                │     │   │
│  │  │   Intervalo: 2025-12-01 12:00:00 - 14:30:00                    │     │   │
│  │  │   Registros afetados: 37                                       │     │   │
│  │  │                                                                │     │   │
│  │  │ ✗ 3 assinaturas digitais inválidas                             │     │   │
│  │  │ ✗ 2 registros com hash individual corrompido                   │     │   │
│  │  │ ✗ 1 timestamp fora de ordem                                    │     │   │
│  │  │                                                                │     │   │
│  │  │ Ponto de quebra detectado:                                     │     │   │
│  │  │ Log ID: a1b2c3d4-e5f6-7890-abcd-ef1234567890                   │     │   │
│  │  │ Timestamp: 2025-12-01 12:00:15                                 │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │ 🚨 AÇÕES IMEDIATAS NECESSÁRIAS                                  │     │   │
│  │  │                                                                │     │   │
│  │  │ 1. Notificação enviada aos administradores                     │     │   │
│  │  │ 2. Incidente registrado automaticamente (INC-2025-001)         │     │   │
│  │  │ 3. Sistema em modo de auditoria elevada                        │     │   │
│  │  │ 4. Backup de segurança iniciado                                │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  [Ver Logs Afetados] [Exportar Evidências] [Iniciar Investigação]       │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Geração de Relatórios de Auditoria

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **Ator:** Administrador, Auditor, Gestor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Relatórios                                      │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Geração de Relatórios de Auditoria                                      │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  Tipo de Relatório:                                                      │   │
│  │  [Selecione o tipo de relatório                                    ▼]   │   │
│  │                                                                          │   │
│  │  ┌────────────────────────────────────────────────────────────────┐     │   │
│  │  │ Relatórios Disponíveis:                                        │     │   │
│  │  │                                                                │     │   │
│  │  │ • Atividades por Usuário                                       │     │   │
│  │  │ • Atividades por Período                                       │     │   │
│  │  │ • Alterações em Entidade Específica                            │     │   │
│  │  │ • Acessos ao Sistema (Login/Logout)                            │     │   │
│  │  │ • Tentativas de Acesso Negado                                  │     │   │
│  │  │ • Alterações de Configuração                                   │     │   │
│  │  │ • Verificação de Integridade                                   │     │   │
│  │  │ • Auditoria Completa por Tenant                                │     │   │
│  │  │ • Eventos de Segurança                                         │     │   │
│  │  │ • Relatório de Conformidade Legal                              │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Configuração do Relatório: Atividades por Usuário                       │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  Período:                                                                │   │
│  │  De: [01/11/2025]  Até: [01/12/2025]                                    │   │
│  │                                                                          │   │
│  │  Usuário(s):                                                             │   │
│  │  [Selecionar usuário(s)                                            ▼]   │   │
│  │  ☑ Incluir todos os usuários                                            │   │
│  │                                                                          │   │
│  │  Tenant(s):                                                              │   │
│  │  [Selecionar tenant(s)                                             ▼]   │   │
│  │  ☑ Incluir todos os tenants (Acesso Super Admin)                        │   │
│  │                                                                          │   │
│  │  ┌─ Opções de Conteúdo ──────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │ ☑ Incluir resumo executivo                                     │     │   │
│  │  │ ☑ Incluir gráficos e estatísticas                              │     │   │
│  │  │ ☑ Incluir detalhamento de ações                                │     │   │
│  │  │ ☑ Incluir logs completos                                       │     │   │
│  │  │ ☐ Incluir hashes de integridade                                │     │   │
│  │  │ ☑ Incluir informações técnicas (IP, User Agent)                │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  │  ┌─ Formato de Exportação ───────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │ ◉ PDF (Portátil, recomendado para impressão)                   │     │   │
│  │  │ ○ Excel (.xlsx) (Análise de dados)                             │     │   │
│  │  │ ○ CSV (Importação em sistemas)                                 │     │   │
│  │  │ ○ JSON (Integração técnica)                                    │     │   │
│  │  │ ○ HTML (Visualização web)                                      │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  │  ┌─ Assinatura Digital ──────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │ ☑ Assinar relatório digitalmente                               │     │   │
│  │  │ ☑ Incluir certificado de autenticidade                         │     │   │
│  │  │ ☑ Incluir timestamp de geração                                 │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  │  ┌─ Entrega ─────────────────────────────────────────────────────┐     │   │
│  │  │                                                                │     │   │
│  │  │ ◉ Download imediato                                            │     │   │
│  │  │ ○ Enviar por email                                             │     │   │
│  │  │   Para: [_____________________________________]                │     │   │
│  │  │ ○ Agendar geração                                              │     │   │
│  │  │   Data: [__/__/____]  Hora: [__:__]                            │     │   │
│  │  │                                                                │     │   │
│  │  └────────────────────────────────────────────────────────────────┘     │   │
│  │                                                                          │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  [Salvar Configuração]                         [Gerar Relatório]        │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Relatórios Recentes                                                     │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │ Data/Hora       │ Tipo                    │ Período        │ Ações       │   │
│  ├─────────────────┼─────────────────────────┼────────────────┼─────────────┤   │
│  │ 2025-12-01      │ Atividades por Usuário  │ Nov/2025       │ [↓] [🗑️]   │   │
│  │ 14:30           │                         │                │             │   │
│  ├─────────────────┼─────────────────────────┼────────────────┼─────────────┤   │
│  │ 2025-11-30      │ Verificação Integridade │ 01/11-30/11    │ [↓] [🗑️]   │   │
│  │ 09:00           │                         │                │             │   │
│  ├─────────────────┼─────────────────────────┼────────────────┼─────────────┤   │
│  │ 2025-11-25      │ Conformidade Legal      │ Q3/2025        │ [↓] [🗑️]   │   │
│  │ 16:45           │                         │                │             │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Estado: Gerando Relatório

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Gerando Relatório                                                       │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  ⏳ Processando dados de auditoria...                                    │   │
│  │                                                                          │   │
│  │  [████████████████████████░░░░░░░░░░] 65%                               │   │
│  │                                                                          │   │
│  │  Etapa Atual: Compilando estatísticas                                   │   │
│  │                                                                          │   │
│  │  Progresso:                                                              │   │
│  │  ✓ Coleta de dados concluída (1.247 registros)                          │   │
│  │  ✓ Filtragem aplicada                                                   │   │
│  │  ⏳ Gerando estatísticas e gráficos...                                   │   │
│  │  ○ Formatando documento                                                 │   │
│  │  ○ Aplicando assinatura digital                                         │   │
│  │                                                                          │   │
│  │  Tempo decorrido: 00:00:42                                              │   │
│  │  Tempo estimado restante: 00:00:18                                      │   │
│  │                                                                          │   │
│  │  [Cancelar]                                                             │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### Modal: Relatório Pronto

```
                ┌─────────────────────────────────────────────┐
                │ Relatório Gerado com Sucesso        [×]     │
                ├─────────────────────────────────────────────┤
                │                                             │
                │               ✓                             │
                │                                             │
                │  Relatório gerado com sucesso!              │
                │                                             │
                │  Tipo:     Atividades por Usuário           │
                │  Período:  01/11/2025 - 01/12/2025          │
                │  Formato:  PDF                              │
                │  Tamanho:  2.4 MB                           │
                │                                             │
                │  Registros incluídos: 1.247                 │
                │  Tempo de geração: 00:01:05                 │
                │                                             │
                │  ┌───────────────────────────────────┐      │
                │  │ 🔒 Assinado Digitalmente          │      │
                │  │                                   │      │
                │  │ Certificado: GED-PROD-001         │      │
                │  │ Data: 2025-12-01 15:00:00 UTC     │      │
                │  │ Hash: e3b0c44298fc1c149af...      │      │
                │  │                                   │      │
                │  └───────────────────────────────────┘      │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  [Fazer Download]     [Enviar por Email]    │
                │                                             │
                └─────────────────────────────────────────────┘
```

---

## Tela 06 - Timeline de Auditoria (Visualização)

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **Ator:** Administrador, Auditor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Timeline                                        │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Timeline de Auditoria: Livro A-001                                       │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  Recurso: Livro A-001 - Nascimentos                                      │   │
│  │  Tipo: Livro                                                             │   │
│  │  Período: Todo o histórico (15 eventos)                                  │   │
│  │                                                                          │   │
│  │  [Filtrar Período] [Exportar Timeline]                                   │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │                                                                          │   │
│  │    2025-12-01 14:32:15                                                   │   │
│  │    ●────────────────────────────────────────────────────────────────     │   │
│  │    │ UPDATE por joao.silva                                              │   │
│  │    │ Status: ABERTO → ENCERRADO                                         │   │
│  │    │ Nome alterado                                                      │   │
│  │    │ [Ver Detalhes]                                                     │   │
│  │    │                                                                    │   │
│  │    2025-11-25 10:15:30                                                   │   │
│  │    ●────────────────────────────────────────────────────────────────     │   │
│  │    │ UPDATE por maria.souza                                             │   │
│  │    │ Configurações alteradas                                            │   │
│  │    │ [Ver Detalhes]                                                     │   │
│  │    │                                                                    │   │
│  │    2025-11-20 16:45:12                                                   │   │
│  │    ●────────────────────────────────────────────────────────────────     │   │
│  │    │ READ por admin                                                     │   │
│  │    │ Consulta realizada                                                 │   │
│  │    │ [Ver Detalhes]                                                     │   │
│  │    │                                                                    │   │
│  │    2025-11-15 09:22:45                                                   │   │
│  │    ●────────────────────────────────────────────────────────────────     │   │
│  │    │ UPDATE por pedro.costa                                             │   │
│  │    │ Descrição atualizada                                               │   │
│  │    │ [Ver Detalhes]                                                     │   │
│  │    │                                                                    │   │
│  │    2025-11-01 08:00:00                                                   │   │
│  │    ●────────────────────────────────────────────────────────────────     │   │
│  │    │ CREATE por admin                                                   │   │
│  │    │ Livro criado                                                       │   │
│  │    │ Código: A-001                                                      │   │
│  │    │ Competência: CIVIL                                                 │   │
│  │    │ [Ver Detalhes]                                                     │   │
│  │    │                                                                    │   │
│  │    [Carregar mais eventos...]                                           │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 07 - Dashboard de Auditoria (Estatísticas)

### UC Relacionado
- **UC01:** Registrar Evento de Auditoria
- **Ator:** Administrador, Gestor

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                                │
├──────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  Breadcrumb: Home > Auditoria > Dashboard                                       │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Dashboard de Auditoria                                                   │   │
│  │                                                                          │   │
│  │ Período: [Últimos 30 dias ▼]                              [🔄 Atualizar]│   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌────────────────────┬────────────────────┬────────────────────┐              │
│  │                    │                    │                    │              │
│  │  Total de Eventos  │  Eventos Hoje      │  Taxa de Sucesso   │              │
│  │                    │                    │                    │              │
│  │     37.542         │      1.247         │      98.7%         │              │
│  │                    │                    │                    │              │
│  │  +12% vs mês ant.  │  +5% vs ontem      │  ✓ Normal          │              │
│  │                    │                    │                    │              │
│  └────────────────────┴────────────────────┴────────────────────┘              │
│                                                                                  │
│  ┌────────────────────┬────────────────────┬────────────────────┐              │
│  │                    │                    │                    │              │
│  │  Usuários Ativos   │  Acessos Negados   │  Chain Íntegra     │              │
│  │                    │                    │                    │              │
│  │        45          │         23         │       ✓ SIM        │              │
│  │                    │                    │                    │              │
│  │  12 novos este mês │  ⚠ +8 vs média     │  Última ver: Hoje  │              │
│  │                    │                    │                    │              │
│  └────────────────────┴────────────────────┴────────────────────┘              │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Eventos por Tipo (Últimos 30 dias)                                       │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  CREATE    ████████████                           45%   (16.894)         │   │
│  │  READ      ████████                               30%   (11.263)         │   │
│  │  UPDATE    ████                                   15%   (5.631)          │   │
│  │  DELETE    ██                                      5%   (1.877)          │   │
│  │  LOGIN     █                                       3%   (1.126)          │   │
│  │  OUTROS    █                                       2%   (751)            │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌──────────────────────────────────────────────────────────────────────────┐   │
│  │ Atividade por Hora (Últimas 24h)                                        │   │
│  ├──────────────────────────────────────────────────────────────────────────┤   │
│  │                                                                          │   │
│  │  200│                                                                    │   │
│  │     │                         ██                                         │   │
│  │  150│                    ██   ██                                         │   │
│  │     │                    ██   ██   ██                                    │   │
│  │  100│         ██         ██   ██   ██   ██                               │   │
│  │     │         ██   ██   ██   ██   ██   ██         ██                    │   │
│  │   50│   ██   ██   ██   ██   ██   ██   ██   ██   ██                     │   │
│  │     │   ██   ██   ██   ██   ██   ██   ██   ██   ██   ██                │   │
│  │    0└───┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────             │   │
│  │      00  03   06   09   12   15   18   21   00   03   06  (hora)       │   │
│  │                                                                          │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                  │
│  ┌───────────────────────────────┬──────────────────────────────────────────┐   │
│  │ Top 5 Usuários Mais Ativos    │ Eventos de Segurança                     │   │
│  ├───────────────────────────────┼──────────────────────────────────────────┤   │
│  │                               │                                          │   │
│  │ 1. joao.silva      2.345      │ ⚠ Acessos Negados:  23                   │   │
│  │ 2. maria.souza     1.987      │ ⚠ Tentativas Forca Bruta: 2              │   │
│  │ 3. pedro.costa     1.654      │ ℹ IPs Novos Detectados: 5                │   │
│  │ 4. ana.lima        1.432      │ ℹ Logins Fora do Horário: 12             │   │
│  │ 5. carlos.dias     1.298      │                                          │   │
│  │                               │ [Ver Todos os Alertas]                   │   │
│  │                               │                                          │   │
│  └───────────────────────────────┴──────────────────────────────────────────┘   │
│                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Exportação

```
                ┌─────────────────────────────────────────────┐
                │ Confirmar Exportação              [×]       │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Você está prestes a exportar 1.247         │
                │  registros de auditoria.                    │
                │                                             │
                │  Período: 01/12/2025 - 01/12/2025           │
                │  Formato: JSON                              │
                │                                             │
                │  ┌───────────────────────────────────┐      │
                │  │ ⚠ ATENÇÃO                         │      │
                │  │                                   │      │
                │  │ Esta ação será registrada nos     │      │
                │  │ logs de auditoria.                │      │
                │  │                                   │      │
                │  │ Motivo da exportação:             │      │
                │  │ [__________________________]      │      │
                │  │                                   │      │
                │  └───────────────────────────────────┘      │
                │                                             │
                │  ☑ Incluir hashes de integridade            │
                │  ☑ Incluir assinatura digital               │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │     [Cancelar]          [Confirmar]         │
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
│                                  │ ✓ Log salvo!   │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Verificado!    │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso (Verificação):
┌─────────────────────────────────┐
│ ✓ Integridade verificada        │
│ Todos os hashes válidos         │
│ [×]                             │
└─────────────────────────────────┘

Erro (Chain Corrompida):
┌─────────────────────────────────┐
│ ✗ Chain comprometida!           │
│ 37 registros afetados           │
│ [Ver Detalhes]  [×]             │
└─────────────────────────────────┘

Aviso (Acesso Negado):
┌─────────────────────────────────┐
│ ⚠ Acesso negado registrado      │
│ [×]                             │
└─────────────────────────────────┘

Informação (Relatório Pronto):
┌─────────────────────────────────┐
│ ℹ Relatório disponível          │
│ [Download]  [×]                 │
└─────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Badge de Status

```
✓ SUCCESS    ✗ ERROR    ⚠ DENIED    ⏳ PENDING
```

### Card de Estatística

```
┌──────────────────┐
│                  │
│  Total Eventos   │
│                  │
│     37.542       │
│                  │
│  +12% vs ant.    │
│                  │
└──────────────────┘
```

### Timeline Compacta

```
  ●───────────────────────────────
  │ 2025-12-01 14:32 - UPDATE
  │ joao.silva
  │
  ●───────────────────────────────
  │ 2025-12-01 14:28 - CREATE
  │ maria.souza
  │
  ●───────────────────────────────
  │ 2025-12-01 14:15 - LOGIN
  │ admin
```

### Indicador de Integridade

```
Chain Status:
┌────────────────────────┐
│ ✓ ÍNTEGRA              │
│                        │
│ Última verificação:    │
│ 2025-12-01 15:00       │
└────────────────────────┘

Chain Status:
┌────────────────────────┐
│ ⚠ COMPROMETIDA         │
│                        │
│ 37 registros afetados  │
│ [Investigar]           │
└────────────────────────┘
```

### Filtro de Data/Hora

```
┌───────────────────────────────────┐
│ Período:                          │
│                                   │
│ De: [01/12/2025] [14:00]          │
│ Até: [01/12/2025] [18:00]         │
│                                   │
│ Presets:                          │
│ [Hoje] [Ontem] [7D] [30D] [Mês]   │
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

### Adaptação da Tabela de Logs

#### Desktop
```
┌────────────┬──────────┬─────────┬─────────┬────────┬───┐
│ Timestamp  │ Usuário  │ Ação    │ Recurso │ Status │ + │
├────────────┼──────────┼─────────┼─────────┼────────┼───┤
│ 2025-12-01 │ joao.s   │ UPDATE  │ Livro A │ ✓ OK   │ ► │
│ 14:32:15   │          │         │         │        │   │
└────────────┴──────────┴─────────┴─────────┴────────┴───┘
```

#### Tablet
```
┌────────────┬──────────┬─────────┬────────┬───┐
│ Data/Hora  │ Usuário  │ Ação    │ Status │ + │
├────────────┼──────────┼─────────┼────────┼───┤
│ 2025-12-01 │ joao.s   │ UPDATE  │ ✓ OK   │ ► │
│ 14:32:15   │          │ Livro A │        │   │
└────────────┴──────────┴─────────┴────────┴───┘
```

#### Mobile (Cards)
```
┌───────────────────────────┐
│ 2025-12-01 14:32:15      │
│ joao.silva               │
│ UPDATE > Livro: A-001    │
│ ✓ SUCCESS                │
│ [Detalhes ►]             │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos e filtros
Shift+Tab : Volta campo anterior
Enter     : Abre detalhes do log / Aplica filtro
Esc       : Fecha modal de detalhes
Setas     : Navega em lista de logs
Space     : Marca/desmarca checkboxes de filtro
```

### Indicadores de Foco

```
Log sem foco:
┌────────────────────────────────┐
│ 2025-12-01 14:32 - UPDATE      │
└────────────────────────────────┘

Log com foco:
┌════════════════════════════════┐
║ 2025-12-01 14:32 - UPDATE      ║
╚════════════════════════════════╝
(destaque visual/borda)
```

### Leitores de Tela

```
Cada log deve ter:
- aria-label descritivo
- role="row" para linhas da tabela
- role="button" para ações expansíveis
- Anúncio de alterações dinâmicas
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React (integrado ao Fuse)
- **UI Library:** Material-UI (já incluído no Fuse)
- **Ícones:** Material Icons
- **Gráficos:** Recharts ou ApexCharts
- **Timeline:** React-Vertical-Timeline
- **Exportação:** jsPDF (PDF), xlsx (Excel)

### Padrões de Design
- **Spacing:** Múltiplos de 8px (padrão Material Design)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Aviso: Laranja (#ff9800)
  - Info: Azul (#2196f3)
- **Tipografia:** Roboto (padrão Fuse/Material)
- **Animações:** Transições de 200-300ms

### Performance

```
Otimizações necessárias:
- Paginação server-side (máx 50 logs/página)
- Lazy loading de detalhes
- Debounce em filtros (300ms)
- Cache de verificações de integridade
- Compressão de payloads JSON grandes
- Indexação adequada no banco
```

### Segurança

```
Controles de acesso:
- Logs visíveis apenas para perfis autorizados
- Cross-tenant isolado rigorosamente
- Exportação requer motivo obrigatório
- Todas as ações de auditoria também são auditadas
- Rate limiting em queries pesadas
```

### Boas Práticas
- [ ] Feedback visual imediato em filtros
- [ ] Loading states para verificações longas
- [ ] Estados vazios informativos
- [ ] Mensagens de erro acionáveis
- [ ] Exportação com controle de acesso
- [ ] Logs de acesso aos logs (meta-auditoria)
- [ ] Verificação automática diária da chain
- [ ] Alertas automáticos de integridade
- [ ] Retenção automática conforme política
- [ ] Backup redundante de logs críticos

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
