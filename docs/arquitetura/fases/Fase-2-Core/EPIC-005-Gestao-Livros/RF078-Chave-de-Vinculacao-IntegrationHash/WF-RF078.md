# Wireframes - RF078

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF078 - Chave de Vinculacao (IntegrationHash)]
**UC Relacionado:** [UC-RF078]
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
🔒 Bloqueado/Somente Leitura
🔗 Link/Vinculação
← → ↑ ↓  Navegação
```

---

## Navegação entre Telas

### Fluxo Principal

```
[Tela 01 - Criar Livro com IntegrationHash]
         │
         ├─→ [Gerar Hash] ──→ [Hash Gerado Automaticamente]
         │
         ├─→ [Informar Hash Manual] ──→ [Validação de Formato]
         │
         └─→ [Salvar] ──→ [Tela 02 - Visualização do Livro]

[Tela 02 - Visualização do Livro]
         │
         └─→ [Editar] ──→ [Tela 03 - Editar IntegrationHash]

[Tela 04 - Buscar por IntegrationHash (API/Interface)]

[Tela 05 - Sincronização com ERP]
```

---

## Tela 01 - Criar/Editar Livro com IntegrationHash

### UC Relacionado
- **UC01:** Definir IntegrationHash
- **Ator:** Administrador do Cartório, Sistema ERP

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Novo Livro                      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo Livro                                              [× ]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  Tipo de Livro *                                               │   │
│  │  [Selecione o tipo de livro                           ▼]       │   │
│  │                                                                 │   │
│  │  Série *                                                       │   │
│  │  [Selecione a série                                   ▼]       │   │
│  │                                                                 │   │
│  │  Número *                                                      │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Número do livro (ex: 001, 002, A, B)                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 🔗 Chave de Integração (IntegrationHash)                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  ℹ️ Campo opcional para sincronização com ERP externo  │   │   │
│  │  │                                                         │   │   │
│  │  │  IntegrationHash (UUID)                                │   │   │
│  │  │  [_____________________________________________]        │   │   │
│  │  │  0 / 36 caracteres                                     │   │   │
│  │  │                                                         │   │   │
│  │  │  [🔄 Gerar Hash Automático]                            │   │   │
│  │  │                                                         │   │   │
│  │  │  ┌───────────────────────────────────────────────┐     │   │   │
│  │  │  │ 💡 Dicas sobre IntegrationHash                │     │   │   │
│  │  │  │                                               │     │   │   │
│  │  │  │ • Formato: UUID v4 (ex: 550e8400-e29b-...)   │     │   │   │
│  │  │  │ • Gerado pelo ERP ou sistema externo         │     │   │   │
│  │  │  │ • Deve ser único dentro do cartório          │     │   │   │
│  │  │  │ • Usado para sincronismo de dados            │     │   │   │
│  │  │  │ • Pode ser gerado automaticamente aqui       │     │   │   │
│  │  │  └───────────────────────────────────────────────┘     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Folhas Iniciais                                               │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Número de folhas inicial (opcional)                        │   │
│  │                                                                 │   │
│  │  Status                                                        │   │
│  │  ◉ Aberto    ○ Fechado    ○ Arquivado                         │   │
│  │                                                                 │   │
│  │  Observações                                                   │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar]                     │   │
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
│ Novo Livro                │
│                           │
│ Tipo de Livro *           │
│ [Tipo de Livro    ▼]      │
│                           │
│ Série *                   │
│ [Série            ▼]      │
│                           │
│ Número *                  │
│ [___________________]     │
│                           │
│ ┌───────────────────────┐ │
│ │ 🔗 IntegrationHash    │ │
│ │                       │ │
│ │ UUID (opcional)       │ │
│ │ [_________________]   │ │
│ │                       │ │
│ │ [🔄 Gerar Auto]       │ │
│ │                       │ │
│ │ ℹ️ Para sincronizar   │ │
│ │ com ERP externo       │ │
│ └───────────────────────┘ │
│                           │
│ Folhas Iniciais           │
│ [___________________]     │
│                           │
│ Status                    │
│ ◉ Aberto                  │
│ ○ Fechado                 │
│ ○ Arquivado               │
│                           │
│ Observações               │
│ [___________________]     │
│ [___________________]     │
│                           │
│ [Cancelar]  [Salvar]      │
│                           │
└───────────────────────────┘
```

### Validação em Tempo Real - IntegrationHash

#### Estado: Hash Válido e Disponível
```
┌─────────────────────────────────────────────────────────┐
│  IntegrationHash (UUID)                                 │
│  [550e8400-e29b-41d4-a716-446655440000]                │
│  ✓ Hash válido e disponível                            │
└─────────────────────────────────────────────────────────┘
```

#### Estado: Hash Inválido (Formato)
```
┌─────────────────────────────────────────────────────────┐
│  IntegrationHash (UUID)                                 │
│  [abc123-invalido]                                     │
│  ✗ Formato inválido. Use UUID v4                       │
│  Exemplo: 550e8400-e29b-41d4-a716-446655440000         │
└─────────────────────────────────────────────────────────┘
```

#### Estado: Hash Duplicado
```
┌─────────────────────────────────────────────────────────┐
│  IntegrationHash (UUID)                                 │
│  [550e8400-e29b-41d4-a716-446655440000]                │
│  ✗ Este hash já está em uso neste cartório             │
│  Livro vinculado: Livro A - Série SEDE                 │
└─────────────────────────────────────────────────────────┘
```

#### Estado: Hash Gerado Automaticamente
```
┌─────────────────────────────────────────────────────────┐
│  IntegrationHash (UUID)                                 │
│  [7c9e6679-7425-40de-944b-e07fc1f90ae7]                │
│  ✓ Hash gerado automaticamente                         │
│  [🔄 Gerar Novo Hash]                                  │
└─────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading ao Validar Hash
```
┌─────────────────────────────────┐
│                                 │
│  ⏳ Validando hash...           │
│                                 │
│  [████████░░░░] 60%             │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro ao Validar
```
┌─────────────────────────────────────┐
│                                     │
│   ✗ Erro ao validar hash            │
│                                     │
│   Mensagem: Serviço temporariamente │
│   indisponível                      │
│                                     │
│   [Tentar Novamente]                │
│                                     │
└─────────────────────────────────────┘
```

---

## Tela 02 - Visualização do Livro com IntegrationHash

### UC Relacionado
- **UC01:** Definir IntegrationHash
- **UC02:** Buscar por IntegrationHash
- **Ator:** Administrador do Cartório, Usuário do Sistema

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livro A - Série SEDE            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [✏️ Editar] [🗑️ Excluir]        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Livro A - Série SEDE           │  │   │
│  │  │     📖              │  │                                 │  │   │
│  │  │   [Ícone Livro]     │  │ Número: 001                    │  │   │
│  │  │                     │  │ Tipo: Livro A - Nascimentos    │  │   │
│  │  │                     │  │ Status: ● Aberto               │  │   │
│  │  │                     │  │                                 │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Integração] [Histórico] [Estatísticas]      │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Tipo de Livro:    Livro A - Nascimentos               │   │   │
│  │  │  Série:            SEDE (Sede Principal)                │   │   │
│  │  │  Número:           001                                  │   │   │
│  │  │  Folhas Iniciais:  200                                  │   │   │
│  │  │  Status:           ● Aberto                             │   │   │
│  │  │  Observações:      Livro destinado a registros de...   │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria                                              │   │   │
│  │  │  ─────────                                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:        01/11/2025 10:30:45                  │   │   │
│  │  │  Criado por:       João Silva (admin@cartorio.com)      │   │   │
│  │  │  Atualizado:       15/11/2025 14:20:12                  │   │   │
│  │  │  Por:              Maria Santos (maria@cartorio.com)    │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba: Integração (IntegrationHash)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livro A - Série SEDE            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                      [✏️ Editar] [🗑️ Excluir]        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Geral] [● Integração] [Histórico] [Estatísticas]      │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  🔗 Chave de Integração (IntegrationHash)               │   │   │
│  │  │  ────────────────────────────────────                   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ IntegrationHash                                │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │  550e8400-e29b-41d4-a716-446655440000          │     │   │   │
│  │  │  │                                   [📋 Copiar]  │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │  Status: ✓ Configurado                         │     │   │   │
│  │  │  │  Definido em: 01/11/2025 10:30:45              │     │   │   │
│  │  │  │  Por: João Silva                               │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ ℹ️ Informações sobre Sincronização             │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ • Este hash identifica o livro no ERP externo  │     │   │   │
│  │  │  │ • Utilizado para sincronizar dados entre       │     │   │   │
│  │  │  │   sistemas                                     │     │   │   │
│  │  │  │ • Deve ser mantido confidencial                │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  API Endpoint para Busca                                │   │   │
│  │  │  ────────────────────                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  GET /api/v1/livros/by-hash/{hash}                      │   │   │
│  │  │  [📋 Copiar Endpoint]                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ Exemplo de Uso (cURL)                          │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │ curl -X GET \                                  │     │   │   │
│  │  │  │   "https://api.ged.com/v1/livros/by-hash/\     │     │   │   │
│  │  │  │   550e8400-e29b-41d4-a716-446655440000" \      │     │   │   │
│  │  │  │   -H "Authorization: Bearer {token}"           │     │   │   │
│  │  │  │                                                │     │   │   │
│  │  │  │                               [📋 Copiar]      │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  Histórico de Sincronização                             │   │   │
│  │  │  ───────────────────────                                │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────────────────────────────────┐     │   │   │
│  │  │  │ Data/Hora          │ Operação   │ Sistema     │     │   │   │
│  │  │  ├────────────────────┼────────────┼─────────────┤     │   │   │
│  │  │  │ 01/12/2025 14:30   │ Consulta   │ ERP-XPTO    │     │   │   │
│  │  │  │ 30/11/2025 10:15   │ Atualização│ ERP-XPTO    │     │   │   │
│  │  │  │ 28/11/2025 16:45   │ Consulta   │ ERP-XPTO    │     │   │   │
│  │  │  │ 25/11/2025 09:20   │ Consulta   │ ERP-XPTO    │     │   │   │
│  │  │  └────────────────────────────────────────────────┘     │   │   │
│  │  │                                                          │   │   │
│  │  │  [Ver Histórico Completo]                               │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Sem IntegrationHash Configurado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─ Abas ──────────────────────────────────────────────────────────┐   │
│  │ [Geral] [● Integração] [Histórico] [Estatísticas]              │   │
│  ├──────────────────────────────────────────────────────────────────┤   │
│  │                                                                  │   │
│  │  🔗 Chave de Integração (IntegrationHash)                       │   │
│  │  ────────────────────────────────────                           │   │
│  │                                                                  │   │
│  │         ┌────────────────────────────────────┐                  │   │
│  │         │                                    │                  │   │
│  │         │         🔗                         │                  │   │
│  │         │                                    │                  │   │
│  │         │  Nenhum hash configurado           │                  │   │
│  │         │                                    │                  │   │
│  │         │  Este livro não possui chave de    │                  │   │
│  │         │  integração configurada.           │                  │   │
│  │         │                                    │                  │   │
│  │         │  [+ Adicionar IntegrationHash]     │                  │   │
│  │         │                                    │                  │   │
│  │         └────────────────────────────────────┘                  │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 03 - Editar IntegrationHash

### UC Relacionado
- **UC01:** Definir IntegrationHash
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Livro A > Editar IntegrationHash│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Chave de Integração                              [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Livro: Livro A - Série SEDE - Número 001                      │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ⚠️ Atenção                                              │   │   │
│  │  │                                                         │   │   │
│  │  │ A alteração do IntegrationHash pode impactar a         │   │   │
│  │  │ sincronização com sistemas externos.                   │   │   │
│  │  │                                                         │   │   │
│  │  │ Certifique-se de que o novo hash também será           │   │   │
│  │  │ atualizado no sistema ERP.                             │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  IntegrationHash Atual                                         │   │
│  │  ───────────────────                                           │   │
│  │                                                                 │   │
│  │  550e8400-e29b-41d4-a716-446655440000                          │   │
│  │  [📋 Copiar]                                                   │   │
│  │                                                                 │   │
│  │  Definido em: 01/11/2025 10:30:45                              │   │
│  │  Por: João Silva                                               │   │
│  │                                                                 │   │
│  │  ─────────────────────────────────────────────────────────     │   │
│  │                                                                 │   │
│  │  Novo IntegrationHash                                          │   │
│  │  ───────────────────                                           │   │
│  │                                                                 │   │
│  │  IntegrationHash (UUID)                                        │   │
│  │  [_____________________________________________]                │   │
│  │  0 / 36 caracteres                                             │   │
│  │                                                                 │   │
│  │  [🔄 Gerar Hash Automático]                                    │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────┐             │   │
│  │  │ 💡 Dicas                                      │             │   │
│  │  │                                               │             │   │
│  │  │ • Formato: UUID v4                            │             │   │
│  │  │ • Deve ser único no cartório                  │             │   │
│  │  │ • Sincronize com o ERP após atualizar         │             │   │
│  │  └───────────────────────────────────────────────┘             │   │
│  │                                                                 │   │
│  │  Motivo da Alteração                                           │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 200 caracteres                                            │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alteração]           │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Buscar Livro por IntegrationHash

### UC Relacionado
- **UC02:** Buscar por IntegrationHash
- **Ator:** Administrador, Sistema ERP

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Buscar por IntegrationHash      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Buscar Livro por IntegrationHash                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  IntegrationHash (UUID)                                        │   │
│  │  [_____________________________________________] [🔍 Buscar]   │   │
│  │                                                                 │   │
│  │  ℹ️ Informe o UUID da chave de integração para localizar       │   │
│  │     o livro correspondente                                     │   │
│  │                                                                 │   │
│  │  Exemplo: 550e8400-e29b-41d4-a716-446655440000                 │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Livro Encontrado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Buscar por IntegrationHash      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Buscar Livro por IntegrationHash                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  IntegrationHash (UUID)                                        │   │
│  │  [550e8400-e29b-41d4-a716-446655440000___] [🔍 Buscar]         │   │
│  │  ✓ Hash válido                                                 │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ✓ Livro Encontrado                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ Livro A - Série SEDE           │  │   │
│  │  │     📖              │  │                                 │  │   │
│  │  │   [Ícone Livro]     │  │ ID Interno: a1b2c3d4-...       │  │   │
│  │  │                     │  │ Número: 001                    │  │   │
│  │  │                     │  │ Tipo: Livro A - Nascimentos    │  │   │
│  │  │                     │  │ Série: SEDE (Sede Principal)   │  │   │
│  │  │                     │  │ Status: ● Aberto               │  │   │
│  │  │                     │  │                                 │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  IntegrationHash                                               │   │
│  │  550e8400-e29b-41d4-a716-446655440000                          │   │
│  │  [📋 Copiar]                                                   │   │
│  │                                                                 │   │
│  │  Criado em: 01/11/2025 10:30:45                                │   │
│  │  Por: João Silva                                               │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │              [Ver Detalhes Completos]                          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Livro Não Encontrado

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Gestão de Livros > Buscar por IntegrationHash      │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔍 Buscar Livro por IntegrationHash                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  IntegrationHash (UUID)                                        │   │
│  │  [550e8400-e29b-41d4-a716-446655440000___] [🔍 Buscar]         │   │
│  │  ✓ Hash válido                                                 │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │                     🔍                                          │   │
│  │                                                                 │   │
│  │          Nenhum livro encontrado                               │   │
│  │                                                                 │   │
│  │  Não existe livro com este IntegrationHash                     │   │
│  │  neste cartório.                                               │   │
│  │                                                                 │   │
│  │  Verifique se o hash está correto ou se o                     │   │
│  │  livro foi criado em outro cartório.                           │   │
│  │                                                                 │   │
│  │              [Nova Busca]                                      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Loading

```
┌─────────────────────────────────┐
│                                 │
│  🔍 Buscando livro...           │
│                                 │
│  [████████████░░] 75%           │
│                                 │
│  Aguarde...                     │
│                                 │
└─────────────────────────────────┘
```

### Estado: Erro

```
┌─────────────────────────────────────┐
│                                     │
│   ✗ Erro ao buscar livro            │
│                                     │
│   Mensagem: Serviço de busca        │
│   temporariamente indisponível      │
│                                     │
│   Código: 503                       │
│                                     │
│   [Tentar Novamente]                │
│                                     │
└─────────────────────────────────────┘
```

---

## Tela 05 - Painel de Sincronização com ERP

### UC Relacionado
- **UC04:** Sincronizar com ERP
- **Ator:** Administrador, Sistema Automático

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Integrações > Sincronização ERP                    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔄 Sincronização com ERP                      [⚙️ Configurações]│   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌───────────────┐  ┌───────────────┐  ┌────────────────┐     │   │
│  │  │ Total Livros  │  │ Sincronizados │  │ Pendentes      │     │   │
│  │  │               │  │               │  │                │     │   │
│  │  │     125       │  │      118      │  │       7        │     │   │
│  │  │               │  │    ✓ 94%      │  │     ⚠ 6%       │     │   │
│  │  └───────────────┘  └───────────────┘  └────────────────┘     │   │
│  │                                                                 │   │
│  │  Última Sincronização: 01/12/2025 14:30:45                     │   │
│  │  Status: ● Ativo                                               │   │
│  │                                                                 │   │
│  │  [🔄 Sincronizar Agora]                                        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Livros Sincronizados                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Filtros:                                                      │   │
│  │  [Status ▼]  [Tipo ▼]  [_____________] [🔍 Buscar]            │   │
│  │                                                                 │   │
│  │  Resultados: 118 livros sincronizados                          │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────────────┐     │   │
│  │  │ Livro │ Hash (primeiros 8) │ Status Sinc │ Última    │     │   │
│  │  ├───────┼────────────────────┼─────────────┼───────────┤     │   │
│  │  │ 001-A │ 550e8400-...       │ ✓ Ativo     │ 14:30     │     │   │
│  │  │ 002-A │ 7c9e6679-...       │ ✓ Ativo     │ 14:28     │     │   │
│  │  │ 003-A │ 3fa85f64-...       │ ✓ Ativo     │ 14:25     │     │   │
│  │  │ 001-B │ 9b1deb4d-...       │ ⚠ Pendente  │ 10:15     │     │   │
│  │  │ 002-B │ 1b9d6bcd-...       │ ✓ Ativo     │ 14:22     │     │   │
│  │  └───────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  [Exportar Relatório]           « [1] [2] [3] ... [12] »      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Log de Sincronização Recente                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ○─────────────────────────────────────────────────────        │   │
│  │  │ 01/12/2025 14:30 - Sincronização automática                │   │
│  │  │ 118 livros sincronizados com sucesso                       │   │
│  │  │ 7 livros pendentes (hash não configurado)                  │   │
│  │  │                                                             │   │
│  │  ●─────────────────────────────────────────────────────        │   │
│  │  │ 01/12/2025 10:15 - Sincronização manual                    │   │
│  │  │ Usuário: João Silva                                        │   │
│  │  │ 115 livros sincronizados                                   │   │
│  │  │                                                             │   │
│  │  ○─────────────────────────────────────────────────────        │   │
│  │  │ 30/11/2025 14:30 - Sincronização automática                │   │
│  │  │ 112 livros sincronizados                                   │   │
│  │  │                                                             │   │
│  │                                                                 │   │
│  │  [Ver Log Completo]                                            │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Sincronização em Andamento

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ 🔄 Sincronizando com ERP...                                    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Progresso: [████████████████░░] 80%                           │   │
│  │                                                                 │   │
│  │  Sincronizando livro 100 de 125...                             │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────┐             │   │
│  │  │ Livro atual:                                  │             │   │
│  │  │ • Livro A - Série SEDE - 001                  │             │   │
│  │  │ • Hash: 550e8400-e29b-41d4-a716-446655440000  │             │   │
│  │  │ • Status: Enviando dados...                   │             │   │
│  │  └───────────────────────────────────────────────┘             │   │
│  │                                                                 │   │
│  │  Estatísticas:                                                 │   │
│  │  • Sincronizados: 99                                           │   │
│  │  • Pendentes: 26                                               │   │
│  │  • Erros: 0                                                    │   │
│  │                                                                 │   │
│  │  [Cancelar Sincronização]                                      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Erro na Sincronização

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ✗ Erro na Sincronização                                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  A sincronização foi interrompida devido a um erro.            │   │
│  │                                                                 │   │
│  │  ┌───────────────────────────────────────────────┐             │   │
│  │  │ Detalhes do Erro:                             │             │   │
│  │  │                                               │             │   │
│  │  │ • Código: ERR_CONNECTION_TIMEOUT              │             │   │
│  │  │ • Mensagem: Tempo de conexão excedido         │             │   │
│  │  │ • Endpoint: https://erp.example.com/api/v1    │             │   │
│  │  │ • Livros processados: 45 de 125               │             │   │
│  │  │ • Timestamp: 01/12/2025 14:35:20              │             │   │
│  │  └───────────────────────────────────────────────┘             │   │
│  │                                                                 │   │
│  │  Ações sugeridas:                                              │   │
│  │  • Verificar conexão com o ERP                                 │   │
│  │  • Verificar configurações de integração                       │   │
│  │  • Tentar novamente em alguns minutos                          │   │
│  │                                                                 │   │
│  │  [Ver Log Detalhado]  [Tentar Novamente]                       │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Geração de Hash

```
                ┌─────────────────────────────────────┐
                │ Gerar IntegrationHash Automático [×]│
                ├─────────────────────────────────────┤
                │                                     │
                │  🔄 Gerar Novo Hash                 │
                │                                     │
                │  O sistema irá gerar um UUID v4     │
                │  automaticamente para este livro.   │
                │                                     │
                │  Este hash será usado para          │
                │  identificar o livro em sistemas    │
                │  externos (ERP).                    │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ O hash gerado será:      │    │
                │  │                             │    │
                │  │ 7c9e6679-7425-40de-944b-... │    │
                │  │                             │    │
                │  │ [📋 Copiar]                 │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Gerar e Usar]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Confirmação de Alteração de Hash

```
                ┌─────────────────────────────────────┐
                │ Confirmar Alteração de Hash    [×]  │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Você está prestes a alterar o      │
                │  IntegrationHash deste livro.       │
                │                                     │
                │  Hash Atual:                        │
                │  550e8400-e29b-41d4-a716-44665544   │
                │                                     │
                │  Novo Hash:                         │
                │  7c9e6679-7425-40de-944b-e07fc1f9   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Importante:              │    │
                │  │                             │    │
                │  │ • Sincronize o novo hash    │    │
                │  │   com o ERP                 │    │
                │  │ • Sistemas externos podem   │    │
                │  │   perder a referência       │    │
                │  │ • Esta ação será registrada │    │
                │  │   no log de auditoria       │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Confirmar]       │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Validação de Unicidade

### Hash Duplicado

```
                ┌─────────────────────────────────────┐
                │ Hash Já Existe                 [×]  │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✗ Erro de Validação                │
                │                                     │
                │  O IntegrationHash informado já     │
                │  está em uso neste cartório.        │
                │                                     │
                │  Hash: 550e8400-e29b-...            │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Livro Existente:            │    │
                │  │                             │    │
                │  │ • Livro: Livro B - 002      │    │
                │  │ • Série: SEDE               │    │
                │  │ • Status: Aberto            │    │
                │  │                             │    │
                │  │ [Ver Livro]                 │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Escolha uma ação:                  │
                │  • Informe um hash diferente        │
                │  • Gere um novo hash automático     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │        [OK]    [Gerar Novo]         │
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
│                                  │ ✓ Hash salvo!  │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Tipos de Toast

```
Sucesso - Hash Definido:
┌──────────────────────────────────┐
│ ✓ IntegrationHash definido       │
│   Hash: 550e8400-e29b-...        │
│ [×]                              │
└──────────────────────────────────┘

Sucesso - Hash Atualizado:
┌──────────────────────────────────┐
│ ✓ IntegrationHash atualizado     │
│   Sincronize com o ERP           │
│ [×]                              │
└──────────────────────────────────┘

Erro - Hash Inválido:
┌──────────────────────────────────┐
│ ✗ Formato de hash inválido       │
│   Use formato UUID v4            │
│ [×]                              │
└──────────────────────────────────┘

Erro - Hash Duplicado:
┌──────────────────────────────────┐
│ ✗ Hash já existe no cartório     │
│   Já em uso por outro livro      │
│ [×]                              │
└──────────────────────────────────┘

Aviso - Sincronização Pendente:
┌──────────────────────────────────┐
│ ⚠ Sincronize com o ERP           │
│   Hash foi alterado              │
│ [×]                              │
└──────────────────────────────────┘

Informação - Hash Copiado:
┌──────────────────────────────────┐
│ ℹ️ Hash copiado para área de     │
│   transferência                  │
│ [×]                              │
└──────────────────────────────────┘

Sucesso - Sincronização:
┌──────────────────────────────────┐
│ ✓ Sincronização concluída        │
│   118 livros atualizados         │
│ [×]                              │
└──────────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Campo IntegrationHash com Validação em Tempo Real

```
┌───────────────────────────────────────────────────┐
│  IntegrationHash (UUID)                           │
│  [550e8400-e29b-41d4-a716-446655440000_____]      │
│  ✓ Hash válido e disponível                      │
│                                                   │
│  [🔄 Gerar Hash Automático]  [📋 Copiar]         │
└───────────────────────────────────────────────────┘
```

### Exibição de Hash (Somente Leitura)

```
┌───────────────────────────────────────────────────┐
│  IntegrationHash                                  │
│  ┌─────────────────────────────────────────────┐  │
│  │ 550e8400-e29b-41d4-a716-446655440000        │  │
│  │                               [📋 Copiar]   │  │
│  └─────────────────────────────────────────────┘  │
│                                                   │
│  Status: ✓ Configurado                           │
│  Definido em: 01/11/2025 10:30                   │
└───────────────────────────────────────────────────┘
```

### Badge de Status de Sincronização

```
[✓ Sincronizado]    (Verde)
[⚠ Pendente]        (Amarelo)
[✗ Erro]            (Vermelho)
[○ Não Configurado] (Cinza)
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Layout Mobile - Campo IntegrationHash

```
┌───────────────────────────┐
│ 🔗 IntegrationHash        │
├───────────────────────────┤
│                           │
│ UUID (opcional)           │
│ [_____________________]   │
│ [_____________________]   │
│                           │
│ [🔄 Gerar Hash]           │
│                           │
│ ℹ️ Para sincronizar com   │
│ sistema ERP externo       │
│                           │
│ • Formato UUID v4         │
│ • Único no cartório       │
│                           │
└───────────────────────────┘
```

---

## Acessibilidade

### Navegação por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma ação/busca/salva
Esc       : Fecha modal/cancela
Ctrl+C    : Copia hash selecionado
```

### Indicadores de Foco

```
Campo sem foco:  [_____________________________________________]
Campo com foco:  [█████████████████████████████████████████████] (destaque)
```

### Labels e ARIA

```html
<!-- Exemplo de acessibilidade para o campo IntegrationHash -->
<label for="integration-hash">
  IntegrationHash (UUID)
  <span aria-label="Campo opcional para sincronização com ERP">ℹ️</span>
</label>
<input
  id="integration-hash"
  type="text"
  aria-describedby="hash-help"
  aria-invalid="false"
  pattern="^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"
/>
<span id="hash-help" class="help-text">
  Formato: xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx
</span>
```

---

## Notas de Implementação

### Validação de UUID v4

```javascript
// Exemplo de validação de UUID v4
const UUID_V4_REGEX = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;

function isValidUUIDv4(uuid) {
  return UUID_V4_REGEX.test(uuid);
}
```

### Geração de UUID v4

```javascript
// Exemplo de geração de UUID v4
import { v4 as uuidv4 } from 'uuid';

function generateIntegrationHash() {
  return uuidv4(); // Ex: '7c9e6679-7425-40de-944b-e07fc1f90ae7'
}
```

### Verificação de Unicidade (API)

```javascript
// Exemplo de verificação de unicidade
async function checkHashUniqueness(tenantId, hash) {
  const response = await fetch(
    `/api/v1/livros/check-hash?tenant=${tenantId}&hash=${hash}`
  );
  return response.json(); // { available: true/false, livro: {...} }
}
```

### Busca por Hash (API)

```javascript
// Exemplo de busca por hash
async function findByIntegrationHash(hash) {
  const response = await fetch(
    `/api/v1/livros/by-hash/${hash}`,
    {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    }
  );

  if (response.status === 404) {
    return null; // Livro não encontrado
  }

  return response.json();
}
```

### Padrões de Design

- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Sucesso: Verde (#4caf50)
  - Erro: Vermelho (#f44336)
  - Aviso: Amarelo/Laranja (#ff9800)
  - Info: Azul (#2196f3)
  - Hash (texto): Fonte monospace para melhor legibilidade
- **Animações:** Transições suaves (200-300ms)
- **Ícones:** Material Icons ou Font Awesome

### Boas Práticas

- [ ] Feedback visual imediato ao copiar hash
- [ ] Validação de formato UUID em tempo real
- [ ] Verificação de unicidade ao sair do campo (debounce)
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para alterações de hash existente
- [ ] Log de auditoria para todas as operações
- [ ] Copiar hash com um clique (botão de cópia)
- [ ] Formato monospace para exibição de UUID
- [ ] Truncar hash em listas (primeiros 8 caracteres + ...)
- [ ] Tooltip com hash completo ao passar mouse
- [ ] Permitir busca parcial de hash (mínimo 8 caracteres)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
