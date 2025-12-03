# Wireframes - RF022

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF022 - Campos Dinamicos por Competencia]
**UC Relacionado:** [UC-RF022]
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
[Tela 01 - Listagem de Competencias]
         │
         ├─→ [Selecionar Competencia] ──→ [Tela 02 - Config Campos]
         │                                        │
         │                                        ├─→ [+ Adicionar Campo] ──→ [Tela 03 - Criar Campo]
         │                                        │                                   │
         │                                        │                                   └─→ [Salvar] ──→ [Tela 02]
         │                                        │
         │                                        └─→ [Editar Campo] ──→ [Tela 04 - Editar Campo]
         │                                                                     │
         │                                                                     └─→ [Salvar] ──→ [Tela 02]
         │
         └─→ [Configurar Heranca] ──→ [Tela 05 - Heranca de Campos]
                                              │
                                              └─→ [Salvar] ──→ [Tela 01]
```

---

## Tela 01 - Listagem de Competencias

### UC Relacionado
- **UC01:** Configurar Campos por Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Campos Dinamicos                   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Campos Dinamicos por Competencia                              │   │
│  │                                                                 │   │
│  │  ℹ Gerencie os campos especificos de cada competencia do       │   │
│  │    cartorio. Cada competencia pode ter campos customizados.    │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Competencias Cadastradas                                        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐     │   │
│  │  │  CIVIL - Registro Civil                                │     │   │
│  │  │  ● Ativa | 6 campos configurados                       │     │   │
│  │  │                                                         │     │   │
│  │  │  Campos: nome_registrado, data_evento, nome_pai,       │     │   │
│  │  │  nome_mae, local_evento, observacoes                   │     │   │
│  │  │                                                         │     │   │
│  │  │  [Configurar Campos] [Heranca] [Visualizar]            │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐     │   │
│  │  │  NOTAS - Tabelionato de Notas                          │     │   │
│  │  │  ● Ativa | 4 campos configurados                       │     │   │
│  │  │                                                         │     │   │
│  │  │  Campos: partes, valor, tipo_ato, selo                 │     │   │
│  │  │                                                         │     │   │
│  │  │  [Configurar Campos] [Heranca] [Visualizar]            │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐     │   │
│  │  │  RTD - Registro de Titulos e Documentos                │     │   │
│  │  │  ● Ativa | 4 campos configurados                       │     │   │
│  │  │                                                         │     │   │
│  │  │  Campos: titulo, apresentante, protocolo, prenotacao   │     │   │
│  │  │                                                         │     │   │
│  │  │  [Configurar Campos] [Heranca] [Visualizar]            │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐     │   │
│  │  │  PROTESTO - Protesto de Titulos                        │     │   │
│  │  │  ● Ativa | 4 campos configurados                       │     │   │
│  │  │                                                         │     │   │
│  │  │  Campos: devedor, credor, valor, data_vencimento       │     │   │
│  │  │                                                         │     │   │
│  │  │  [Configurar Campos] [Heranca] [Visualizar]            │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
│  │                                                                 │   │
│  │  ┌────────────────────────────────────────────────────────┐     │   │
│  │  │  IMOVEIS - Registro de Imoveis                         │     │   │
│  │  │  ● Ativa | 4 campos configurados                       │     │   │
│  │  │                                                         │     │   │
│  │  │  Campos: matricula, area, confrontacoes, proprietario  │     │   │
│  │  │                                                         │     │   │
│  │  │  [Configurar Campos] [Heranca] [Visualizar]            │     │   │
│  │  └────────────────────────────────────────────────────────┘     │   │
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
│ Campos Dinamicos          │
│                           │
│ ┌───────────────────────┐ │
│ │ CIVIL                 │ │
│ │ Registro Civil        │ │
│ │ ● 6 campos            │ │
│ │                       │ │
│ │ [Configurar]          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ NOTAS                 │ │
│ │ Tabelionato           │ │
│ │ ● 4 campos            │ │
│ │                       │ │
│ │ [Configurar]          │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ RTD                   │ │
│ │ Tit. e Documentos     │ │
│ │ ● 4 campos            │ │
│ │                       │ │
│ │ [Configurar]          │ │
│ └───────────────────────┘ │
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
│     [████████░░░░] 60%          │
│                                 │
│  Carregando competencias...     │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhuma competencia           │
│   configurada                   │
│                                 │
│   ℹ Entre em contato com o      │
│   administrador do sistema      │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar dados      │
│                                 │
│   Mensagem: Falha ao conectar   │
│   com o servidor                │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Configuracao de Campos da Competencia

### UC Relacionado
- **UC01:** Configurar Campos por Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config > Campos Dinamicos > CIVIL                  │
│                                                  [+ Adicionar Campo]    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Campos Dinamicos - CIVIL                                       │   │
│  │                                                                 │   │
│  │  Competencia: Registro Civil de Pessoas Naturais               │   │
│  │  Status: ● Ativa | 6 campos configurados                       │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros e Acoes                                                 │   │
│  │                                                                 │   │
│  │  [Tipo de Campo ▼]  [Obrigatorios ▼]  [________] [🔍 Buscar]   │   │
│  │  [Limpar]  [Exportar Config]  [Importar Config]                │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Total: 6 campos configurados                 [Reordenar] [Expandir]   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ # │ Campo            │ Tipo    │ Obrig. │ Visivel │ Acoes       │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 1 │ nome_registrado  │ text    │ ● Sim  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Nome do Registrado                                          │   │
│  │   │ Max: 200 chars                                              │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 2 │ data_evento      │ date    │ ● Sim  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Data do Evento                                              │   │
│  │   │ Formato: dd/mm/yyyy                                         │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 3 │ nome_pai         │ text    │ ○ Nao  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Nome do Pai                                                 │   │
│  │   │ Max: 200 chars                                              │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 4 │ nome_mae         │ text    │ ● Sim  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Nome da Mae                                                 │   │
│  │   │ Max: 200 chars                                              │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 5 │ local_evento     │ text    │ ● Sim  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Local do Evento                                             │   │
│  │   │ Max: 300 chars                                              │   │
│  ├───┼──────────────────┼─────────┼────────┼─────────┼─────────────┤   │
│  │ 6 │ observacoes      │ textarea│ ○ Nao  │ ● Sim   │[✏️][🗑️][↑][↓]│   │
│  │   │ Observacoes Gerais                                          │   │
│  │   │ Max: 1000 chars                                             │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ℹ Dicas de Uso                                                  │   │
│  │                                                                 │   │
│  │ • Use setas para reordenar campos                              │   │
│  │ • Campos obrigatorios impedem salvamento se vazios             │   │
│  │ • Campos invisiveis nao aparecem no formulario                 │   │
│  │ • Campos podem herdar de competencia pai                       │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  [← Voltar]                            [Salvar Alteracoes]             │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile (Área de Conteúdo - Fuse Mobile)

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Campos - CIVIL            │
│ [+ Novo Campo]            │
│                           │
│ [Filtros ▼] [Buscar 🔍]   │
│                           │
│ ┌───────────────────────┐ │
│ │ 1. nome_registrado    │ │
│ │ Tipo: text            │ │
│ │ ● Obrigatorio         │ │
│ │ [Editar] [Excluir]    │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 2. data_evento        │ │
│ │ Tipo: date            │ │
│ │ ● Obrigatorio         │ │
│ │ [Editar] [Excluir]    │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ 3. nome_pai           │ │
│ │ Tipo: text            │ │
│ │ ○ Opcional            │ │
│ │ [Editar] [Excluir]    │ │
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
│     [████████████░] 85%         │
│                                 │
│  Carregando campos da           │
│  competencia CIVIL...           │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Campos)
```
┌─────────────────────────────────┐
│                                 │
│      📋                         │
│   Nenhum campo configurado      │
│                                 │
│   A competencia CIVIL ainda nao │
│   possui campos dinamicos.      │
│                                 │
│   [+ Adicionar Primeiro Campo]  │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar campos     │
│                                 │
│   Mensagem: Competencia nao     │
│   encontrada no sistema         │
│                                 │
│   [← Voltar] [Tentar Novamente] │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 03 - Criar Novo Campo Dinamico

### UC Relacionado
- **UC01:** Configurar Campos por Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config > Campos Dinamicos > CIVIL > Novo Campo     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Adicionar Novo Campo - CIVIL                             [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Informacoes Basicas ──────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Nome do Campo *                                       │    │   │
│  │  │  [_____________________]                               │    │   │
│  │  │  ℹ Use snake_case (ex: nome_registrado)                │    │   │
│  │  │  0 / 50 caracteres                                     │    │   │
│  │  │                                                         │    │   │
│  │  │  Label de Exibicao *                                   │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Como o campo aparecera no formulario                │    │   │
│  │  │  0 / 100 caracteres                                    │    │   │
│  │  │                                                         │    │   │
│  │  │  Tipo do Campo *                                       │    │   │
│  │  │  [Selecione o tipo                              ▼]     │    │   │
│  │  │  ○ text          - Campo de texto simples              │    │   │
│  │  │  ○ textarea      - Campo de texto multilinha           │    │   │
│  │  │  ○ number        - Campo numerico                      │    │   │
│  │  │  ○ date          - Data (dd/mm/yyyy)                   │    │   │
│  │  │  ○ time          - Horario (hh:mm)                     │    │   │
│  │  │  ○ datetime      - Data e hora completa                │    │   │
│  │  │  ○ select        - Lista suspensa                      │    │   │
│  │  │  ○ radio         - Opcoes exclusivas                   │    │   │
│  │  │  ○ checkbox      - Marcacao simples                    │    │   │
│  │  │  ○ cpf           - CPF (com validacao)                 │    │   │
│  │  │  ○ cnpj          - CNPJ (com validacao)                │    │   │
│  │  │  ○ phone         - Telefone (com mascara)              │    │   │
│  │  │  ○ money         - Valor monetario                     │    │   │
│  │  │  ○ file          - Upload de arquivo                   │    │   │
│  │  │                                                         │    │   │
│  │  │  Ordem de Exibicao *                                   │    │   │
│  │  │  [____]                                                │    │   │
│  │  │  ℹ Posicao no formulario (1, 2, 3...)                  │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Configuracoes ─────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  ☑ Campo Obrigatorio                                   │    │   │
│  │  │  ℹ Usuario nao podera salvar sem preencher             │    │   │
│  │  │                                                         │    │   │
│  │  │  ☑ Campo Visivel                                       │    │   │
│  │  │  ℹ Campo aparecera no formulario                       │    │   │
│  │  │                                                         │    │   │
│  │  │  ☑ Campo Editavel                                      │    │   │
│  │  │  ℹ Usuario podera alterar o valor                      │    │   │
│  │  │                                                         │    │   │
│  │  │  Placeholder                                           │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Texto de ajuda dentro do campo                      │    │   │
│  │  │                                                         │    │   │
│  │  │  Valor Padrao                                          │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Valor inicial do campo (opcional)                   │    │   │
│  │  │                                                         │    │   │
│  │  │  Texto de Ajuda                                        │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Dica exibida abaixo do campo                        │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Validacoes ────────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Tamanho Minimo                                        │    │   │
│  │  │  [____] caracteres                                     │    │   │
│  │  │                                                         │    │   │
│  │  │  Tamanho Maximo                                        │    │   │
│  │  │  [____] caracteres                                     │    │   │
│  │  │                                                         │    │   │
│  │  │  Mascara de Entrada                                    │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Ex: (##) ####-####                                  │    │   │
│  │  │                                                         │    │   │
│  │  │  Expressao Regular (Regex)                             │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │  ℹ Validacao customizada                               │    │   │
│  │  │                                                         │    │   │
│  │  │  Mensagem de Erro Customizada                          │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Opcoes (para select/radio) ───────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  ℹ Adicione opcoes para campos tipo select ou radio    │    │   │
│  │  │                                                         │    │   │
│  │  │  [+ Adicionar Opcao]                                   │    │   │
│  │  │                                                         │    │   │
│  │  │  Valor          | Label              | Acoes           │    │   │
│  │  │  ────────────────┼─────────────────────┼───────────────  │    │   │
│  │  │  (Sem opcoes cadastradas)                              │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐    │   │
│  │  │ ℹ Informacoes de Ajuda                                  │    │   │
│  │  │                                                         │    │   │
│  │  │ • O nome do campo deve ser unico na competencia        │    │   │
│  │  │ • Use snake_case para o nome (ex: nome_completo)       │    │   │
│  │  │ • A ordem define a posicao no formulario               │    │   │
│  │  │ • Campos obrigatorios impedem salvamento se vazios     │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Campo]               │   │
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
│ Novo Campo - CIVIL        │
│                           │
│ Nome *                    │
│ [___________________]     │
│                           │
│ Label *                   │
│ [___________________]     │
│                           │
│ Tipo *                    │
│ [Selecione       ▼]       │
│                           │
│ Ordem *                   │
│ [____]                    │
│                           │
│ ☑ Obrigatorio             │
│ ☑ Visivel                 │
│ ☑ Editavel                │
│                           │
│ Placeholder               │
│ [___________________]     │
│                           │
│ [Validacoes ▼]            │
│ [Opcoes ▼]                │
│                           │
│ [Cancelar] [Salvar]       │
│                           │
└───────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [nome_registrado]                      │
│  ✓ Nome valido (snake_case)             │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [NomeRegistrado]                       │
│  ✗ Use snake_case (ex: nome_registrado) │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [nome_pai]                             │
│  ✗ Campo ja existe nesta competencia    │
└─────────────────────────────────────────┘
```

---

## Tela 04 - Editar Campo Dinamico

### UC Relacionado
- **UC01:** Configurar Campos por Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config > Campos Dinamicos > CIVIL > Editar         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Campo: nome_registrado                            [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Campos em uso podem ter restricoes de edicao               │   │
│  │                                                                 │   │
│  │  ┌─ Informacoes Basicas ──────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Nome do Campo (🔒 Bloqueado)                          │    │   │
│  │  │  [nome_registrado         ] (campo desabilitado)       │    │   │
│  │  │  ℹ Nome do campo nao pode ser alterado apos criacao    │    │   │
│  │  │                                                         │    │   │
│  │  │  Label de Exibicao *                                   │    │   │
│  │  │  [Nome do Registrado_________________________________]  │    │   │
│  │  │  20 / 100 caracteres                                   │    │   │
│  │  │                                                         │    │   │
│  │  │  Tipo do Campo (🔒 Bloqueado)                          │    │   │
│  │  │  [text                  ] (campo desabilitado)         │    │   │
│  │  │  ℹ Tipo nao pode ser alterado apos criacao             │    │   │
│  │  │                                                         │    │   │
│  │  │  Ordem de Exibicao *                                   │    │   │
│  │  │  [1   ]                                                │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Configuracoes ─────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  ☑ Campo Obrigatorio                                   │    │   │
│  │  │  ☑ Campo Visivel                                       │    │   │
│  │  │  ☑ Campo Editavel                                      │    │   │
│  │  │                                                         │    │   │
│  │  │  Placeholder                                           │    │   │
│  │  │  [Digite o nome completo_____________________________]  │    │   │
│  │  │                                                         │    │   │
│  │  │  Valor Padrao                                          │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │                                                         │    │   │
│  │  │  Texto de Ajuda                                        │    │   │
│  │  │  [Nome completo sem abreviacoes______________________]  │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─ Validacoes ────────────────────────────────────────────┐    │   │
│  │  │                                                         │    │   │
│  │  │  Tamanho Minimo                                        │    │   │
│  │  │  [3   ] caracteres                                     │    │   │
│  │  │                                                         │    │   │
│  │  │  Tamanho Maximo                                        │    │   │
│  │  │  [200 ] caracteres                                     │    │   │
│  │  │                                                         │    │   │
│  │  │  Mascara de Entrada                                    │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │                                                         │    │   │
│  │  │  Expressao Regular (Regex)                             │    │   │
│  │  │  [___________________________________________________]  │    │   │
│  │  │                                                         │    │   │
│  │  │  Mensagem de Erro Customizada                          │    │   │
│  │  │  [O nome do registrado e obrigatorio_________________]  │    │   │
│  │  │                                                         │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐    │   │
│  │  │ ⚠️ Atencao: Campo em Uso                                │    │   │
│  │  │                                                         │    │   │
│  │  │ Este campo esta sendo usado em 125 documentos.         │    │   │
│  │  │ Nome e tipo estao bloqueados para evitar              │    │   │
│  │  │ inconsistencias nos dados existentes.                  │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐    │   │
│  │  │ 📊 Estatisticas de Uso                                  │    │   │
│  │  │                                                         │    │   │
│  │  │ • Criado em: 15/11/2025 10:30:45                       │    │   │
│  │  │ • Criado por: Admin Sistema (admin@cartorio.com)       │    │   │
│  │  │ • Atualizado: 20/11/2025 14:20:12                      │    │   │
│  │  │ • Por: Maria Santos (maria@cartorio.com)               │    │   │
│  │  │ • Documentos usando: 125                               │    │   │
│  │  │ • Taxa de preenchimento: 98%                           │    │   │
│  │  └─────────────────────────────────────────────────────────┘    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alteracoes]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 05 - Heranca de Campos

### UC Relacionado
- **UC04:** Herdar Campos de Competencia
- **Ator:** Administrador do Cartorio

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Config > Campos Dinamicos > Heranca                │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Heranca de Campos                                              │   │
│  │                                                                 │   │
│  │  ℹ Configure a heranca de campos entre competencias.           │   │
│  │    Competencias filhas herdam campos da competencia pai.       │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Hierarquia de Competencias                                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  CARTORIO (Base)                                                │   │
│  │  ├── Campos: tenant_id, selo, data_pratica                      │   │
│  │  │                                                              │   │
│  │  ├─► CIVIL                                                      │   │
│  │  │   ├── Herda: selo, data_pratica                             │   │
│  │  │   ├── Proprios: nome_registrado, filiacao, data_evento      │   │
│  │  │   │                                                          │   │
│  │  │   ├─► NASCIMENTO                                            │   │
│  │  │   │   ├── Herda: nome_registrado, filiacao, data_evento     │   │
│  │  │   │   └── Proprios: hora_nascimento, local_nascimento, dnv  │   │
│  │  │   │                                                          │   │
│  │  │   ├─► CASAMENTO                                             │   │
│  │  │   │   ├── Herda: nome_registrado, data_evento               │   │
│  │  │   │   └── Proprios: conjuge1, conjuge2, regime_bens         │   │
│  │  │   │                                                          │   │
│  │  │   └─► OBITO                                                 │   │
│  │  │       ├── Herda: nome_registrado, data_evento               │   │
│  │  │       └── Proprios: causa_morte, local_sepultamento         │   │
│  │  │                                                              │   │
│  │  ├─► NOTAS                                                      │   │
│  │  │   ├── Herda: selo, data_pratica                             │   │
│  │  │   └── Proprios: partes, valor, tipo_ato                     │   │
│  │  │                                                              │   │
│  │  ├─► RTD                                                        │   │
│  │  │   ├── Herda: selo, data_pratica                             │   │
│  │  │   └── Proprios: titulo, apresentante, protocolo, prenotacao │   │
│  │  │                                                              │   │
│  │  ├─► PROTESTO                                                   │   │
│  │  │   ├── Herda: selo, data_pratica                             │   │
│  │  │   └── Proprios: devedor, credor, valor, data_vencimento     │   │
│  │  │                                                              │   │
│  │  └─► IMOVEIS                                                    │   │
│  │      ├── Herda: selo, data_pratica                             │   │
│  │      └── Proprios: matricula, area, confrontacoes, proprietario│   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Competencia Selecionada: [NASCIMENTO                         ▼]       │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Configurar Heranca - NASCIMENTO                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Competencia Pai: [CIVIL                               ▼]      │   │
│  │  ℹ Selecione a competencia que sera a origem dos campos        │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Campos Disponiveis em CIVIL                              │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  ☑ nome_registrado (text, obrigatorio)                  │  │   │
│  │  │  ☑ filiacao (text, obrigatorio)                         │  │   │
│  │  │  ☑ data_evento (date, obrigatorio)                      │  │   │
│  │  │  ☑ nome_pai (text, opcional)                            │  │   │
│  │  │  ☑ nome_mae (text, obrigatorio)                         │  │   │
│  │  │  ☐ local_evento (text, obrigatorio)                     │  │   │
│  │  │  ☐ observacoes (textarea, opcional)                     │  │   │
│  │  │                                                          │  │   │
│  │  │  [Selecionar Todos]  [Desselecionar Todos]              │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Campos Proprios de NASCIMENTO                            │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  • hora_nascimento (time, obrigatorio)                  │  │   │
│  │  │  • local_nascimento (text, obrigatorio)                 │  │   │
│  │  │  • dnv (text, obrigatorio) - Declaracao Nascido Vivo    │  │   │
│  │  │  • peso (number, opcional) - Peso em gramas             │  │   │
│  │  │  • altura (number, opcional) - Altura em cm             │  │   │
│  │  │                                                          │  │   │
│  │  │  [+ Adicionar Campo Proprio]                            │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ Previzualizacao de Campos Finais                         │  │   │
│  │  ├──────────────────────────────────────────────────────────┤  │   │
│  │  │                                                          │  │   │
│  │  │  Campos Herdados (5):                                   │  │   │
│  │  │  1. nome_registrado (text) - Herdado de CIVIL           │  │   │
│  │  │  2. filiacao (text) - Herdado de CIVIL                  │  │   │
│  │  │  3. data_evento (date) - Herdado de CIVIL               │  │   │
│  │  │  4. nome_pai (text) - Herdado de CIVIL                  │  │   │
│  │  │  5. nome_mae (text) - Herdado de CIVIL                  │  │   │
│  │  │                                                          │  │   │
│  │  │  Campos Proprios (5):                                   │  │   │
│  │  │  6. hora_nascimento (time) - Proprio de NASCIMENTO      │  │   │
│  │  │  7. local_nascimento (text) - Proprio de NASCIMENTO     │  │   │
│  │  │  8. dnv (text) - Proprio de NASCIMENTO                  │  │   │
│  │  │  9. peso (number) - Proprio de NASCIMENTO               │  │   │
│  │  │  10. altura (number) - Proprio de NASCIMENTO            │  │   │
│  │  │                                                          │  │   │
│  │  │  Total: 10 campos                                       │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │ ⚠️ Regras de Heranca                                     │  │   │
│  │  │                                                          │  │   │
│  │  │ • Campos herdados nao podem ser excluidos              │  │   │
│  │  │ • Campos com mesmo nome: filho sobrescreve pai         │  │   │
│  │  │ • Obrigatoriedade: mais restritivo prevalece           │  │   │
│  │  │ • Validacoes: combinadas de pai e filho                │  │   │
│  │  │ • Heranca circular e bloqueada pelo sistema            │  │   │
│  │  │                                                          │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Configuracao]        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Carregando...        │
│                                 │
│     [████████████░] 85%         │
│                                 │
│  Carregando hierarquia de       │
│  competencias...                │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Heranca Circular
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro de Configuracao        │
│                                 │
│   Heranca circular detectada!   │
│                                 │
│   NASCIMENTO -> CIVIL ->        │
│   NASCIMENTO                    │
│                                 │
│   Por favor, escolha outra      │
│   competencia pai.              │
│                                 │
│   [Voltar] [Escolher Outra]     │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 06 - Preview de Formulario Dinamico

### UC Relacionado
- **UC02:** Renderizar Formulario Dinamico
- **Ator:** Sistema (automatico)

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Novo Documento > Metadados            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Metadados do Documento - CIVIL (NASCIMENTO)                    │   │
│  │                                                                 │   │
│  │  ℹ Preencha os campos abaixo para completar o cadastro         │   │
│  │                                                                 │   │
│  │  Campos obrigatorios (*) devem ser preenchidos                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Formulario Dinamico (Renderizado)                               │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Campos Herdados (CIVIL) ───────────────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Nome do Registrado *                                   │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │  ℹ Nome completo sem abreviacoes                        │   │   │
│  │  │                                                          │   │   │
│  │  │  Filiacao *                                             │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │                                                          │   │   │
│  │  │  Data do Evento *                                       │   │   │
│  │  │  [__/__/____] 📅                                        │   │   │
│  │  │                                                          │   │   │
│  │  │  Nome do Pai                                            │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │                                                          │   │   │
│  │  │  Nome da Mae *                                          │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─ Campos Especificos (NASCIMENTO) ───────────────────────┐   │   │
│  │  │                                                          │   │   │
│  │  │  Hora do Nascimento *                                   │   │   │
│  │  │  [__:__] 🕐                                             │   │   │
│  │  │                                                          │   │   │
│  │  │  Local do Nascimento *                                  │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │  ℹ Hospital, clinica ou endereco completo               │   │   │
│  │  │                                                          │   │   │
│  │  │  Numero DNV (Declaracao Nascido Vivo) *                 │   │   │
│  │  │  [___________________________________________________]   │   │   │
│  │  │                                                          │   │   │
│  │  │  Peso (gramas)                                          │   │   │
│  │  │  [________] g                                           │   │   │
│  │  │                                                          │   │   │
│  │  │  Altura (centimetros)                                   │   │   │
│  │  │  [________] cm                                          │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Campos preenchidos: 0 / 10                                    │   │
│  │  Campos obrigatorios: 0 / 7                                    │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [← Voltar]  [Salvar Rascunho]           [Validar e Salvar]   │   │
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
│ Metadados - NASCIMENTO    │
│                           │
│ Campos: 0/10              │
│ Obrigatorios: 0/7         │
│                           │
│ ── CIVIL ──               │
│                           │
│ Nome Registrado *         │
│ [___________________]     │
│                           │
│ Filiacao *                │
│ [___________________]     │
│                           │
│ Data Evento * 📅          │
│ [__/__/____]              │
│                           │
│ Nome Pai                  │
│ [___________________]     │
│                           │
│ Nome Mae *                │
│ [___________________]     │
│                           │
│ ── NASCIMENTO ──          │
│                           │
│ Hora Nascimento * 🕐      │
│ [__:__]                   │
│                           │
│ Local Nascimento *        │
│ [___________________]     │
│                           │
│ DNV *                     │
│ [___________________]     │
│                           │
│ Peso (g)                  │
│ [___________________]     │
│                           │
│ Altura (cm)               │
│ [___________________]     │
│                           │
│ [Rascunho] [Salvar]       │
│                           │
└───────────────────────────┘
```

### Estados da Tela

#### Estado: Loading
```
┌─────────────────────────────────┐
│                                 │
│         ⏳ Gerando...           │
│                                 │
│     [████████████░] 85%         │
│                                 │
│  Gerando formulario dinamico... │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro - Sem Campos Configurados
```
┌─────────────────────────────────┐
│                                 │
│   ⚠ Configuracao Incompleta     │
│                                 │
│   A competencia NASCIMENTO nao  │
│   possui campos configurados.   │
│                                 │
│   Usando campos genericos...    │
│                                 │
│   Entre em contato com o        │
│   administrador para configurar │
│   campos especificos.           │
│                                 │
│   [Continuar com Genericos]     │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 07 - Validacao de Formulario

### UC Relacionado
- **UC03:** Validar Campos Obrigatorios
- **Ator:** Sistema (automatico)

### Layout Desktop - Estado de Erro

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Novo Documento > Metadados            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ⚠ Erros de Validacao                                            │   │
│  │                                                                 │   │
│  │ Corrija os erros abaixo antes de salvar:                       │   │
│  │                                                                 │   │
│  │ ✗ Nome do Registrado e obrigatorio                             │   │
│  │ ✗ Data do Evento e obrigatoria                                 │   │
│  │ ✗ Nome da Mae e obrigatorio                                    │   │
│  │ ✗ Hora do Nascimento e obrigatoria                             │   │
│  │ ✗ Local do Nascimento e obrigatorio                            │   │
│  │ ✗ Numero DNV e obrigatorio                                     │   │
│  │                                                                 │   │
│  │ [Rolar para Primeiro Erro]                                     │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Formulario Dinamico                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Nome do Registrado * ← ✗ Campo obrigatorio                    │   │
│  │  [___________________________________________________]           │   │
│  │  ⚠ Este campo nao pode ficar vazio                             │   │
│  │                                                                 │   │
│  │  Filiacao *                                                    │   │
│  │  [Pai e Mae do registrado_____________________________] ✓      │   │
│  │                                                                 │   │
│  │  Data do Evento * ← ✗ Campo obrigatorio                        │   │
│  │  [__/__/____] 📅                                               │   │
│  │  ⚠ Informe uma data valida                                     │   │
│  │                                                                 │   │
│  │  Nome do Pai                                                   │   │
│  │  [Joao Silva__________________________________________] ✓      │   │
│  │                                                                 │   │
│  │  Nome da Mae * ← ✗ Campo obrigatorio                           │   │
│  │  [___________________________________________________]           │   │
│  │  ⚠ Este campo nao pode ficar vazio                             │   │
│  │                                                                 │   │
│  │  Hora do Nascimento * ← ✗ Campo obrigatorio                    │   │
│  │  [__:__] 🕐                                                    │   │
│  │  ⚠ Informe um horario valido (HH:MM)                           │   │
│  │                                                                 │   │
│  │  Local do Nascimento * ← ✗ Campo obrigatorio                   │   │
│  │  [___________________________________________________]           │   │
│  │  ⚠ Este campo nao pode ficar vazio                             │   │
│  │                                                                 │   │
│  │  Numero DNV * ← ✗ Campo obrigatorio                            │   │
│  │  [___________________________________________________]           │   │
│  │  ⚠ Este campo nao pode ficar vazio                             │   │
│  │                                                                 │   │
│  │  Peso (gramas)                                                 │   │
│  │  [3500____] g ✓                                                │   │
│  │                                                                 │   │
│  │  Altura (centimetros)                                          │   │
│  │  [50______] cm ✓                                               │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos preenchidos: 4 / 10                                    │   │
│  │  Campos obrigatorios: 2 / 7 ⚠                                  │   │
│  │                                                                 │   │
│  │  [← Voltar]  [Salvar Rascunho]           [Corrigir e Salvar]  │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Desktop - Estado de Sucesso

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Novo Documento > Metadados            │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ ✓ Validacao Concluida                                           │   │
│  │                                                                 │   │
│  │ Todos os campos obrigatorios foram preenchidos corretamente!    │   │
│  │                                                                 │   │
│  │ Campos preenchidos: 10 / 10                                    │   │
│  │ Campos obrigatorios: 7 / 7 ✓                                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Formulario Dinamico                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Nome do Registrado * ✓                                        │   │
│  │  [Maria Santos Silva_________________________________] ✓       │   │
│  │                                                                 │   │
│  │  Filiacao * ✓                                                  │   │
│  │  [Pai e Mae do registrado_____________________________] ✓      │   │
│  │                                                                 │   │
│  │  Data do Evento * ✓                                            │   │
│  │  [15/11/2025] 📅 ✓                                             │   │
│  │                                                                 │   │
│  │  Nome do Pai ✓                                                 │   │
│  │  [Joao Silva__________________________________________] ✓      │   │
│  │                                                                 │   │
│  │  Nome da Mae * ✓                                               │   │
│  │  [Ana Santos__________________________________________] ✓      │   │
│  │                                                                 │   │
│  │  Hora do Nascimento * ✓                                        │   │
│  │  [10:30] 🕐 ✓                                                  │   │
│  │                                                                 │   │
│  │  Local do Nascimento * ✓                                       │   │
│  │  [Hospital Sao Lucas__________________________________] ✓      │   │
│  │                                                                 │   │
│  │  Numero DNV * ✓                                                │   │
│  │  [123456789___________________________________________] ✓      │   │
│  │                                                                 │   │
│  │  Peso (gramas) ✓                                               │   │
│  │  [3500____] g ✓                                                │   │
│  │                                                                 │   │
│  │  Altura (centimetros) ✓                                        │   │
│  │  [50______] cm ✓                                               │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [← Voltar]                              [Salvar Documento]    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmacao de Exclusao de Campo

### Deletar Campo

```
                ┌─────────────────────────────────────┐
                │ Confirmar Exclusao            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atencao!                        │
                │                                     │
                │  Tem certeza que deseja excluir:    │
                │                                     │
                │  • Campo: nome_pai                  │
                │  • Tipo: text                       │
                │  • Competencia: CIVIL               │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Este campo esta sendo    │    │
                │  │    usado em 85 documentos.  │    │
                │  │                             │    │
                │  │    Ao excluir, os dados     │    │
                │  │    existentes serao         │    │
                │  │    preservados mas o campo  │    │
                │  │    nao aparecera em novos   │    │
                │  │    documentos.              │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Motivo (opcional):                 │
                │  [___________________________]      │
                │  [___________________________]      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Excluir]    │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Sucesso ao Salvar Campo

### Sucesso

```
                ┌─────────────────────────────────────┐
                │ Sucesso!                      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Campo salvo com sucesso!           │
                │                                     │
                │  Nome: nome_registrado              │
                │  Tipo: text                         │
                │  Competencia: CIVIL                 │
                │                                     │
                │  O campo ja esta disponivel         │
                │  para uso em novos documentos.      │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [OK]                   │
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Erro ao Salvar Campo

### Erro - Campo Duplicado

```
                ┌─────────────────────────────────────┐
                │ Erro ao Salvar                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Nao foi possivel salvar o campo.   │
                │                                     │
                │  Erro: Campo com este nome ja       │
                │  existe na competencia CIVIL.       │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Detalhes tecnicos:          │    │
                │  │ HTTP 409 Conflict           │    │
                │  │ duplicate_field_name        │    │
                │  │ competencia_id: abc123      │    │
                │  │ field_name: nome_registrado │    │
                │  └─────────────────────────────┘    │
                │                                     │
                │  Sugestao: Use um nome diferente    │
                │  ou edite o campo existente.        │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │  [Ver Campo Existente] [Tentar Novamente]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Modal - Importar Configuracao de Campos

### Importar JSON

```
                ┌─────────────────────────────────────────────┐
                │ Importar Configuracao             [×]       │
                ├─────────────────────────────────────────────┤
                │                                             │
                │  Selecione um arquivo JSON com a            │
                │  configuracao de campos:                    │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │                                       │  │
                │  │     [📁 Selecionar Arquivo]           │  │
                │  │                                       │  │
                │  │     Ou arraste o arquivo aqui         │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  Arquivo: campos_civil.json ✓               │
                │  Tamanho: 15 KB                             │
                │                                             │
                │  ┌───────────────────────────────────────┐  │
                │  │ Preview:                              │  │
                │  │                                       │  │
                │  │ {                                     │  │
                │  │   "competencia": "CIVIL",             │  │
                │  │   "campos": [                         │  │
                │  │     {                                 │  │
                │  │       "nome": "nome_registrado",      │  │
                │  │       "label": "Nome do Registrado",  │  │
                │  │       "tipo": "text",                 │  │
                │  │       "obrigatorio": true             │  │
                │  │     },                                │  │
                │  │     ...                               │  │
                │  │   ]                                   │  │
                │  │ }                                     │  │
                │  │                                       │  │
                │  └───────────────────────────────────────┘  │
                │                                             │
                │  ☑ Sobrescrever campos existentes           │
                │  ☐ Criar backup antes de importar           │
                │                                             │
                ├─────────────────────────────────────────────┤
                │                                             │
                │        [Cancelar]         [Importar]        │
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
│                                  │ ✓ Campo salvo! │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
│  [Conteúdo da página...]                           │
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Campo salvo!   │ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast

```
Sucesso:
┌─────────────────────────────────┐
│ ✓ Campo salvo com sucesso       │
│ [×]                             │
└─────────────────────────────────┘

Erro:
┌─────────────────────────────────┐
│ ✗ Erro ao salvar campo          │
│ [×]                             │
└─────────────────────────────────┘

Aviso:
┌─────────────────────────────────┐
│ ⚠ Campo ja existe               │
│ [×]                             │
└─────────────────────────────────┘

Informacao:
┌─────────────────────────────────┐
│ ℹ Configuracao importada        │
│ [×]                             │
└─────────────────────────────────┘

Validacao:
┌─────────────────────────────────┐
│ ⚠ Preencha todos os obrigatorios│
│ [×]                             │
└─────────────────────────────────┘
```

---

## Componentes Reutilizaveis

### Breadcrumb
```
Home > Configuracoes > Campos Dinamicos > CIVIL > Novo Campo
```

### Campo com Validacao em Tempo Real
```
┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [nome_registrado]                      │
│  ✓ Nome valido                          │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [nome_pai]                             │
│  ✗ Campo ja existe                      │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Nome do Campo *                        │
│  [NomeCompleto]                         │
│  ⚠ Use snake_case                       │
└─────────────────────────────────────────┘
```

### Accordion - Opcoes Avancadas
```
┌─────────────────────────────────┐
│ ► Opcoes Avancadas             │
└─────────────────────────────────┘

Quando expandido:
┌─────────────────────────────────┐
│ ▼ Opcoes Avancadas             │
│                                 │
│   Mascara: [_______________]    │
│   Regex: [_________________]    │
│   Condicional: ☐ Ativo         │
│                                 │
└─────────────────────────────────┘
```

### Progress Indicator - Preenchimento
```
Campos preenchidos: [████████░░] 8/10 (80%)
```

### Tags de Tipo de Campo
```
[text] [number] [date] [select] [textarea] [file]
```

### Status Badge
```
● Ativo    ○ Inativo    ⚠ Com Erros
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptacao de Layout

#### Desktop (2 colunas de campos)
```
┌──────────────────┬──────────────────┐
│  Nome *          │  Tipo *          │
│  [___________]   │  [Select  ▼]     │
└──────────────────┴──────────────────┘
```

#### Mobile (1 coluna)
```
┌──────────────────┐
│  Nome *          │
│  [___________]   │
├──────────────────┤
│  Tipo *          │
│  [Select  ▼]     │
└──────────────────┘
```

---

## Acessibilidade

### Navegacao por Teclado

```
Tab       : Navega entre campos
Shift+Tab : Volta campo anterior
Enter     : Confirma acao/envia formulario
Esc       : Fecha modal/cancela acao
Setas     : Navega em listas/selects
Space     : Marca checkbox/radio
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda azul destacada)
```

### Labels e ARIA

```
<label for="nome_campo">Nome do Campo *</label>
<input id="nome_campo"
       aria-required="true"
       aria-describedby="help_nome_campo">
<span id="help_nome_campo">Use snake_case</span>
```

---

## Notas de Implementacao

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **UI Library:** Material-UI ou Ant Design
- **Form Validation:** React Hook Form + Yup/Zod
- **State Management:** Redux ou Zustand
- **Icones:** Material Icons ou Heroicons

### Padroes de Design
- **Spacing:** Multiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:**
  - Primaria: #1976d2 (azul)
  - Sucesso: #4caf50 (verde)
  - Erro: #f44336 (vermelho)
  - Alerta: #ff9800 (laranja)
  - Info: #2196f3 (azul claro)
- **Tipografia:** Roboto ou Inter
- **Animacoes:** Transicoes suaves (200-300ms)

### Boas Praticas
- [x] Feedback visual imediato em todas as acoes
- [x] Loading states para operacoes assincronas
- [x] Validacao em tempo real quando possivel
- [x] Mensagens de erro claras e acionaveis
- [x] Confirmacao para acoes destrutivas
- [x] Breadcrumbs para navegacao
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Campos obrigatorios marcados com *
- [x] Contador de caracteres em campos de texto
- [x] Preview de formulario antes de salvar
- [x] Drag and drop para reordenar campos
- [x] Exportar/Importar configuracoes

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Claude Agent | Versao inicial com todas as telas e estados |
