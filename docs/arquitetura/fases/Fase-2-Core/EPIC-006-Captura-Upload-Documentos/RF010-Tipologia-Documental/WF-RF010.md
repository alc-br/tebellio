# Wireframes - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF010 - Tipologia Documental]
**UC Relacionado:** [UC-RF010]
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
[Tela 01 - Gerenciar Tipos Documentais]
         │
         ├─→ [+ Novo Tipo] ──→ [Tela 02 - Criar Tipo Documental]
         │                              │
         │                              └─→ [Salvar] ──→ [Tela 01]
         │
         └─→ [Editar] ──→ [Tela 03 - Editar Tipo Documental]
                                  │
                                  └─→ [Salvar] ──→ [Tela 01]

[Tela 04 - Upload: Classificar Documento]
         │
         ├─→ Seleciona "Ato de Livro" ──→ [Tela 05 - Upload Ato de Livro]
         │                                         │
         │                                         └─→ [Tela 06 - Confirmação]
         │
         └─→ Seleciona "Documento de Pasta" ──→ [Tela 07 - Upload Documento Pasta]
                                                         │
                                                         └─→ [Tela 08 - Confirmação]

[Tela 09 - Visualizar Documento]
         │
         └─→ [Converter Tipo] ──→ [Modal - Converter Tipo Documental]
```

---

## Tela 01 - Gerenciar Tipos Documentais

### UC Relacionado
- **UC03:** Configurar Tipos Documentais
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Tipos Documentais                  │
│                                                                 [+ Novo]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Categoria ▼]  [Competência ▼]  [Status ▼]  [🔍 Buscar]      │   │
│  │  [Limpar Filtros]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 12 tipos encontrados                      [Exportar ▼]    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Código │ Nome              │ Categoria        │ Status │ Ações   │   │
│  ├────────┼───────────────────┼──────────────────┼────────┼─────────┤   │
│  │ NASC   │ Nascimento        │ Ato de Livro     │ ● Ativo│ [✏️] [🗑️] │   │
│  │ CAS    │ Casamento         │ Ato de Livro     │ ● Ativo│ [✏️] [🗑️] │   │
│  │ OBIT   │ Óbito             │ Ato de Livro     │ ● Ativo│ [✏️] [🗑️] │   │
│  │ ESCR   │ Escritura Pública │ Ato de Livro     │ ● Ativo│ [✏️] [🗑️] │   │
│  │ PROC   │ Procuração        │ Ato de Livro     │ ● Ativo│ [✏️] [🗑️] │   │
│  │ RG     │ RG/Identidade     │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  │ CPF    │ CPF               │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  │ COMPRES│ Compr. Residência │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  │ CERT   │ Certidão          │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  │ ANEXO  │ Anexo Geral       │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  │ OFICIO │ Ofício/Comunicado │ Documento Pasta  │ ○ Inativo│[✏️] [🗑️] │   │
│  │ OUTROS │ Outros Documentos │ Documento Pasta  │ ● Ativo│ [✏️] [🗑️] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│                                         « [1] [2] [3] »                 │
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
│ Tipos Documentais         │
│                           │
│ Filtros:                  │
│ [Categoria        ▼]      │
│ [Competência      ▼]      │
│ [Status           ▼]      │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ Nascimento (NASC)    │ │
│ │ Categoria: Ato Livro │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Casamento (CAS)      │ │
│ │ Categoria: Ato Livro │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ RG/Identidade (RG)   │ │
│ │ Categoria: Doc Pasta │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│      [+ Novo Tipo]        │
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
└─────────────────────────────────┘
```

#### Estado: Vazio (Sem Dados)
```
┌─────────────────────────────────┐
│                                 │
│      📭                         │
│   Nenhum tipo cadastrado        │
│                                 │
│   [+ Cadastrar Primeiro Tipo]   │
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar tipos      │
│                                 │
│   Mensagem: Falha na conexão    │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Criar Tipo Documental

### UC Relacionado
- **UC03:** Configurar Tipos Documentais
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Tipos Documentais > Novo           │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo Tipo Documental                                     [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  Código *                                                      │   │
│  │  [_____________________]                                       │   │
│  │  ℹ️ Máximo 10 caracteres, letras maiúsculas e números         │   │
│  │                                                                 │   │
│  │  Nome *                                                        │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 100 caracteres                                            │   │
│  │                                                                 │   │
│  │  Categoria *                                                   │   │
│  │  ◉ Ato de Livro    ○ Documento de Pasta                       │   │
│  │                                                                 │   │
│  │  ℹ️ Ato de Livro: Vinculado a folhas numeradas                │   │
│  │     Documento de Pasta: Auxiliar sem numeração                │   │
│  │                                                                 │   │
│  │  Competências *                                                │   │
│  │  [Selecione uma ou mais competências              ▼]           │   │
│  │  ☐ CIVIL    ☐ NOTAS    ☐ IMÓVEIS    ☐ PROTESTO               │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  [___________________________________________________]          │   │
│  │  0 / 500 caracteres                                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações Específicas (Se Ato de Livro) ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Requer vinculação a livro específico        │           │   │
│  │  │  ☑ Requer numeração sequencial                 │           │   │
│  │  │  ☑ Permite múltiplas páginas                   │           │   │
│  │  │  ☐ Requer termo de abertura                    │           │   │
│  │  │  ☐ Requer assinatura digital                   │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações de Retenção                   ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Tempo de Retenção (anos): [________]          │           │   │
│  │  │  ○ Permanente    ◉ Temporário                  │           │   │
│  │  │                                                 │           │   │
│  │  │  ℹ️ 0 = Permanente                             │           │   │
│  │  │     Documentos de Pasta podem ter retenção     │           │   │
│  │  │     Atos de Livro são sempre permanentes       │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Metadados Obrigatórios                      ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Campos adicionais obrigatórios:               │           │   │
│  │  │                                                 │           │   │
│  │  │  ☐ CPF do Interessado                          │           │   │
│  │  │  ☐ Data do Ato                                 │           │   │
│  │  │  ☐ Número do Protocolo                         │           │   │
│  │  │  ☐ Valor do Ato                                │           │   │
│  │  │  ☐ Matrícula do Imóvel                         │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Status                                                        │   │
│  │  ◉ Ativo    ○ Inativo                                         │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar]                     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

```
┌─────────────────────────────────────────┐
│  Código *                               │
│  [NASC]                                 │
│  ✗ Código já existe                     │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Código *                               │
│  [NASC2]                                │
│  ✓ Disponível                           │
└─────────────────────────────────────────┘
```

---

## Tela 03 - Editar Tipo Documental

### UC Relacionado
- **UC03:** Configurar Tipos Documentais
- **Ator:** Administrador do Cartório

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Configurações > Tipos Documentais > Editar: NASC   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Tipo Documental: NASC                             [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Tipo em uso: 245 documentos vinculados                     │   │
│  │     Campos críticos estão bloqueados para evitar inconsistências│   │
│  │                                                                 │   │
│  │  Código (🔒 Bloqueado)                                         │   │
│  │  [NASC                ] (campo desabilitado)                   │   │
│  │  ℹ️ Código não pode ser alterado após criação                  │   │
│  │                                                                 │   │
│  │  Nome *                                                        │   │
│  │  [Nascimento_________________________________________]          │   │
│  │  10 / 100 caracteres                                           │   │
│  │                                                                 │   │
│  │  Categoria (🔒 Bloqueado)                                      │   │
│  │  [● Ato de Livro    ○ Documento de Pasta] (desabilitado)      │   │
│  │  ℹ️ Categoria não pode ser alterada após criação               │   │
│  │                                                                 │   │
│  │  Competências *                                                │   │
│  │  [CIVIL, NOTAS                                        ▼]       │   │
│  │  ☑ CIVIL    ☑ NOTAS    ☐ IMÓVEIS    ☐ PROTESTO               │   │
│  │                                                                 │   │
│  │  Descrição                                                     │   │
│  │  [Registro de nascimentos e documentos relacionados__]          │   │
│  │  [___________________________________________________]          │   │
│  │  52 / 500 caracteres                                           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações Específicas (Ato de Livro)    ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ☑ Requer vinculação a livro específico        │           │   │
│  │  │  ☑ Requer numeração sequencial                 │           │   │
│  │  │  ☑ Permite múltiplas páginas                   │           │   │
│  │  │  ☑ Requer termo de abertura                    │           │   │
│  │  │  ☑ Requer assinatura digital                   │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Status                                                        │   │
│  │  ◉ Ativo    ○ Inativo                                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ 📊 Estatísticas de Uso                          │           │   │
│  │  │                                                 │           │   │
│  │  │ • Documentos vinculados: 245                   │           │   │
│  │  │ • Livros utilizando: 12                        │           │   │
│  │  │ • Criado em: 15/01/2024 10:30                  │           │   │
│  │  │ • Criado por: João Silva                       │           │   │
│  │  │ • Última alteração: 20/11/2025 14:20           │           │   │
│  │  │ • Alterado por: Maria Santos                   │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alterações]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 04 - Upload: Classificar Documento

### UC Relacionado
- **UC01:** Classificar Documento como Ato de Livro
- **UC02:** Classificar Documento de Pasta
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Upload de Documentos > Classificação               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Classificar Documento                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Passo 1 de 3: Selecione o Tipo de Documento                   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │                                                 │           │   │
│  │  │  Selecione a categoria do documento:           │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌───────────────────────────────────────────┐ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │         📖 Ato de Livro                   │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │  Documentos vinculados a folhas          │ │           │   │
│  │  │  │  numeradas em livros específicos         │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │  Exemplos: Nascimento, Casamento,        │ │           │   │
│  │  │  │  Óbito, Escritura, Procuração            │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │           [Selecionar]                    │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  └───────────────────────────────────────────┘ │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌───────────────────────────────────────────┐ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │         📁 Documento de Pasta             │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │  Documentos auxiliares sem numeração     │ │           │   │
│  │  │  │  Armazenados por pasta/processo          │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │  Exemplos: RG, CPF, Comprovantes,        │ │           │   │
│  │  │  │  Certidões, Anexos, Ofícios              │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  │           [Selecionar]                    │ │           │   │
│  │  │  │                                           │ │           │   │
│  │  │  └───────────────────────────────────────────┘ │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Diferenças entre os Tipos                    │           │   │
│  │  │                                                 │           │   │
│  │  │ ATO DE LIVRO                                   │           │   │
│  │  │ • Vinculado a livro e página específicos       │           │   │
│  │  │ • Numeração sequencial obrigatória             │           │   │
│  │  │ • Imutável após confirmação                    │           │   │
│  │  │ • Parte do registro oficial                    │           │   │
│  │  │                                                 │           │   │
│  │  │ DOCUMENTO DE PASTA                             │           │   │
│  │  │ • Armazenamento flexível                       │           │   │
│  │  │ • Sem numeração de livro                       │           │   │
│  │  │ • Pode ser excluído/substituído                │           │   │
│  │  │ • Documento auxiliar/suporte                   │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                                   [Cancelar]                    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Layout Mobile

```
┌───────────────────────────┐
│ ÁREA DE CONTEÚDO          │
├───────────────────────────┤
│                           │
│ Classificar Documento     │
│                           │
│ Passo 1 de 3              │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │  📖 Ato de Livro      │ │
│ │                       │ │
│ │  Documentos vinculados│ │
│ │  a folhas numeradas   │ │
│ │                       │ │
│ │  [Selecionar]         │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │                       │ │
│ │  📁 Documento Pasta   │ │
│ │                       │ │
│ │  Documentos auxiliares│ │
│ │  sem numeração        │ │
│ │                       │ │
│ │  [Selecionar]         │ │
│ │                       │ │
│ └───────────────────────┘ │
│                           │
│      [ℹ️ Ver Ajuda]       │
│                           │
│      [Cancelar]           │
│                           │
└───────────────────────────┘
```

---

## Tela 05 - Upload Ato de Livro

### UC Relacionado
- **UC01:** Classificar Documento como Ato de Livro
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Upload > Ato de Livro                              │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload: Ato de Livro                                            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Passo 2 de 3: Informações do Ato                              │   │
│  │                                                                 │   │
│  │  Progresso: [████████░░░░░░░░] 40%                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Tipo de Ato *                                   │           │   │
│  │  │ [Selecione o tipo de ato                    ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │ Tipos disponíveis:                              │           │   │
│  │  │ • Nascimento (NASC)                             │           │   │
│  │  │ • Casamento (CAS)                               │           │   │
│  │  │ • Óbito (OBIT)                                  │           │   │
│  │  │ • Escritura Pública (ESCR)                      │           │   │
│  │  │ • Procuração (PROC)                             │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Competência *                                   │           │   │
│  │  │ [Selecione a competência                    ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │ ◉ CIVIL    ○ NOTAS    ○ IMÓVEIS               │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Seleção de Livro e Página                       │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Livro *                                        │           │   │
│  │  │  [Selecione o livro                         ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │  Livros disponíveis:                            │           │   │
│  │  │  • Livro A - Nascimentos (Status: Aberto)      │           │   │
│  │  │  • Livro B - Nascimentos (Status: Aberto)      │           │   │
│  │  │                                                 │           │   │
│  │  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │           │   │
│  │  │                                                 │           │   │
│  │  │  Livro selecionado: Livro A - Nascimentos      │           │   │
│  │  │  Código: A                                      │           │   │
│  │  │  Páginas ocupadas: 125 de 200                   │           │   │
│  │  │  Próxima página disponível: 126                │           │   │
│  │  │                                                 │           │   │
│  │  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │           │   │
│  │  │                                                 │           │   │
│  │  │  Página *                                       │           │   │
│  │  │  [126____] (sugerida automaticamente)          │           │   │
│  │  │                                                 │           │   │
│  │  │  ☐ Ato ocupa múltiplas páginas                 │           │   │
│  │  │                                                 │           │   │
│  │  │  [Quando marcado:]                              │           │   │
│  │  │  Página inicial: [126____]                     │           │   │
│  │  │  Página final:   [128____]                     │           │   │
│  │  │                                                 │           │   │
│  │  │  Modo de paginação do livro:                   │           │   │
│  │  │  ◉ Frente/Verso    ○ Simplex                   │           │   │
│  │  │                                                 │           │   │
│  │  │  Face *                                         │           │   │
│  │  │  ◉ Frente    ○ Verso                           │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Arquivo *                                       │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌──────────────────────────────────────────┐  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │  Arraste o arquivo aqui                  │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │         ou                               │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │    [Selecionar Arquivo]                  │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │  Formatos aceitos: PDF, TIFF, JPG        │  │           │   │
│  │  │  │  Tamanho máximo: 50MB                    │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  └──────────────────────────────────────────┘  │           │   │
│  │  │                                                 │           │   │
│  │  │  Arquivo selecionado:                           │           │   │
│  │  │  📄 nascimento_joao_silva.pdf (2.5MB)          │           │   │
│  │  │  [×] Remover                                    │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Metadados do Ato (Opcionais)                ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  CPF do Interessado:                            │           │   │
│  │  │  [___.___.___-__]                               │           │   │
│  │  │                                                 │           │   │
│  │  │  Data do Ato:                                   │           │   │
│  │  │  [DD/MM/YYYY] [📅]                             │           │   │
│  │  │                                                 │           │   │
│  │  │  Número do Protocolo:                           │           │   │
│  │  │  [__________________]                           │           │   │
│  │  │                                                 │           │   │
│  │  │  Observações:                                   │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Importante                                   │           │   │
│  │  │                                                 │           │   │
│  │  │ • Atos de livro são imutáveis após confirmação │           │   │
│  │  │ • Verifique todas as informações antes de salvar│          │   │
│  │  │ • A página será marcada como ocupada           │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │    [← Voltar]           [Cancelar]           [Próximo →]       │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Durante Upload

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Processando Upload                                              │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │              ⏳ Enviando arquivo...                            │   │
│  │                                                                 │   │
│  │  [████████████████████░░░░] 85%                                │   │
│  │                                                                 │   │
│  │  Etapas:                                                        │   │
│  │  ✓ Validando arquivo                                           │   │
│  │  ✓ Calculando hash                                             │   │
│  │  ⏳ Enviando para servidor                                     │   │
│  │  ○ Vinculando ao livro                                         │   │
│  │  ○ Gerando metadados                                           │   │
│  │                                                                 │   │
│  │  Por favor, aguarde...                                         │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 06 - Confirmação Upload Ato de Livro

### UC Relacionado
- **UC01:** Classificar Documento como Ato de Livro
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Upload > Ato de Livro > Confirmação               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Confirmação de Upload                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Passo 3 de 3: Revisar e Confirmar                             │   │
│  │                                                                 │   │
│  │  Progresso: [████████████████] 100%                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Revise as informações antes de confirmar     │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Dados do Ato                                    │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Tipo:          Nascimento (NASC)              │           │   │
│  │  │  Competência:   CIVIL                          │           │   │
│  │  │  Livro:         Livro A - Nascimentos          │           │   │
│  │  │  Página:        126 (Frente)                   │           │   │
│  │  │  Arquivo:       nascimento_joao_silva.pdf      │           │   │
│  │  │  Tamanho:       2.5MB                          │           │   │
│  │  │  Hash (SHA256): a3f5c8... (truncado)           │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Preview do Documento                            │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─────────────────────────────────────────┐   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  │  [Miniatura do PDF]                     │   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  │  Página 1 de 1                          │   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  └─────────────────────────────────────────┘   │           │   │
│  │  │                                                 │           │   │
│  │  │  [🔍 Ampliar] [⬇️ Download]                    │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Metadados Adicionais                            │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  CPF:         123.456.789-00                   │           │   │
│  │  │  Data do Ato: 25/11/2025                       │           │   │
│  │  │  Protocolo:   2025/NASC/12345                  │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ⚠️ Atenção: Ação Irreversível                   │           │   │
│  │  │                                                 │           │   │
│  │  │ Ao confirmar:                                   │           │   │
│  │  │ • O documento será vinculado ao livro          │           │   │
│  │  │ • A página 126 será marcada como ocupada       │           │   │
│  │  │ • O ato não poderá ser excluído                │           │   │
│  │  │ • As alterações ficam registradas na auditoria │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  Confirmação                                                   │   │
│  │  ☐ Li e concordo que as informações estão corretas            │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │    [← Voltar]           [Cancelar]           [Confirmar]       │   │
│  │                                      (desabilitado até marcar) │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Sucesso

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload Concluído com Sucesso!                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                       ✓                                         │   │
│  │                                                                 │   │
│  │  Ato de livro registrado com sucesso!                          │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Detalhes do Registro                            │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Tipo:        Nascimento (NASC)                │           │   │
│  │  │  Livro:       Livro A - Nascimentos            │           │   │
│  │  │  Página:      126 (Frente)                     │           │   │
│  │  │  Protocolo:   2025/NASC/12345                  │           │   │
│  │  │  Data/Hora:   01/12/2025 14:35:22              │           │   │
│  │  │  Usuário:     João Silva (operador@cartorio)   │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Ver Documento] [Novo Upload] [Voltar ao Início]             │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 07 - Upload Documento de Pasta

### UC Relacionado
- **UC02:** Classificar Documento de Pasta
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Upload > Documento de Pasta                        │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload: Documento de Pasta                                      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Passo 2 de 3: Informações do Documento                        │   │
│  │                                                                 │   │
│  │  Progresso: [████████░░░░░░░░] 40%                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Informações Básicas                             │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Título do Documento *                          │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │  0 / 200 caracteres                             │           │   │
│  │  │                                                 │           │   │
│  │  │  Tipo de Documento *                            │           │   │
│  │  │  [Selecione o tipo                          ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │  Tipos disponíveis:                             │           │   │
│  │  │  • RG/Identidade                                │           │   │
│  │  │  • CPF                                          │           │   │
│  │  │  • CNH                                          │           │   │
│  │  │  • Comprovante de Residência                   │           │   │
│  │  │  • Comprovante de Renda                        │           │   │
│  │  │  • Procuração (Particular)                     │           │   │
│  │  │  • Certidão                                     │           │   │
│  │  │  • Anexo Geral                                  │           │   │
│  │  │  • Correspondência/Ofício                      │           │   │
│  │  │  • Outros                                       │           │   │
│  │  │                                                 │           │   │
│  │  │  Descrição                                      │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │  [_______________________________________]      │           │   │
│  │  │  0 / 500 caracteres                             │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Organização (Opcional)                          │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Pasta/Processo                                 │           │   │
│  │  │  [Selecione uma pasta ou deixe em branco    ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │  Pastas recentes:                               │           │   │
│  │  │  • 📁 Processo 2025/001 - João Silva           │           │   │
│  │  │  • 📁 Processo 2025/002 - Maria Santos         │           │   │
│  │  │  • 📁 Documentos Gerais                        │           │   │
│  │  │                                                 │           │   │
│  │  │  [+ Criar Nova Pasta]                           │           │   │
│  │  │                                                 │           │   │
│  │  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │           │   │
│  │  │                                                 │           │   │
│  │  │  Tags (Palavras-chave)                          │           │   │
│  │  │  [Adicione tags para facilitar busca        ▼] │           │   │
│  │  │                                                 │           │   │
│  │  │  Tags selecionadas:                             │           │   │
│  │  │  [João Silva ×] [RG ×] [2025 ×]                │           │   │
│  │  │                                                 │           │   │
│  │  │  Sugestões:                                     │           │   │
│  │  │  [#identidade] [#pessoa-fisica] [#civil]       │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Arquivo *                                       │           │   │
│  │  │                                                 │           │   │
│  │  │  ┌──────────────────────────────────────────┐  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │  Arraste o arquivo aqui                  │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │         ou                               │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │    [Selecionar Arquivo]                  │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  │  Formatos aceitos: PDF, TIFF, JPG, PNG   │  │           │   │
│  │  │  │  Tamanho máximo: 20MB                    │  │           │   │
│  │  │  │                                          │  │           │   │
│  │  │  └──────────────────────────────────────────┘  │           │   │
│  │  │                                                 │           │   │
│  │  │  Arquivo selecionado:                           │           │   │
│  │  │  📄 rg_joao_silva.pdf (1.2MB)                  │           │   │
│  │  │  [×] Remover                                    │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Configurações de Retenção                   ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Prazo de Validade                              │           │   │
│  │  │  ○ Sem prazo (Permanente)                      │           │   │
│  │  │  ◉ Definir prazo                               │           │   │
│  │  │                                                 │           │   │
│  │  │  Data de validade: [DD/MM/YYYY] [📅]           │           │   │
│  │  │                                                 │           │   │
│  │  │  ℹ️ Após a data, documento pode ser arquivado  │           │   │
│  │  │     ou excluído conforme política              │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Vinculação a Ato (Opcional)                 ▼  │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ☐ Vincular este documento como anexo de ato   │           │   │
│  │  │                                                 │           │   │
│  │  │  [Quando marcado:]                              │           │   │
│  │  │                                                 │           │   │
│  │  │  Buscar ato:                                    │           │   │
│  │  │  [Digite protocolo ou busque por livro/página] │           │   │
│  │  │                                                 │           │   │
│  │  │  Ato selecionado:                               │           │   │
│  │  │  Nascimento - Livro A, Pág. 125                │           │   │
│  │  │  Protocolo: 2025/NASC/12344                    │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Dica                                         │           │   │
│  │  │                                                 │           │   │
│  │  │ Documentos de pasta podem ser:                 │           │   │
│  │  │ • Editados e substituídos                      │           │   │
│  │  │ • Excluídos (se não vinculados a atos)         │           │   │
│  │  │ • Organizados em pastas/processos              │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │    [← Voltar]           [Cancelar]           [Próximo →]       │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 08 - Confirmação Upload Documento de Pasta

### UC Relacionado
- **UC02:** Classificar Documento de Pasta
- **Ator:** Operador/Escrevente

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Upload > Documento de Pasta > Confirmação         │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Confirmação de Upload                                           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Passo 3 de 3: Revisar e Confirmar                             │   │
│  │                                                                 │   │
│  │  Progresso: [████████████████] 100%                            │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Dados do Documento                              │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Título:        RG de João Silva                │           │   │
│  │  │  Tipo:          RG/Identidade                   │           │   │
│  │  │  Pasta:         Processo 2025/001 - João Silva  │           │   │
│  │  │  Tags:          João Silva, RG, 2025            │           │   │
│  │  │  Arquivo:       rg_joao_silva.pdf               │           │   │
│  │  │  Tamanho:       1.2MB                           │           │   │
│  │  │  Validade:      31/12/2026                      │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Preview do Documento                            │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  ┌─────────────────────────────────────────┐   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  │  [Miniatura do PDF - RG]                │   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  │  Página 1 de 2                          │   │           │   │
│  │  │  │                                         │   │           │   │
│  │  │  └─────────────────────────────────────────┘   │           │   │
│  │  │                                                 │           │   │
│  │  │  [🔍 Ampliar] [⬇️ Download]                    │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ ℹ️ Informações Adicionais                       │           │   │
│  │  │                                                 │           │   │
│  │  │ • Documento pode ser editado posteriormente    │           │   │
│  │  │ • Disponível para busca imediatamente          │           │   │
│  │  │ • Ficará disponível até 31/12/2026             │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │    [← Voltar]           [Cancelar]           [Confirmar]       │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Sucesso

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Upload Concluído com Sucesso!                                   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │                       ✓                                         │   │
│  │                                                                 │   │
│  │  Documento armazenado com sucesso!                             │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────┐           │   │
│  │  │ Detalhes do Documento                           │           │   │
│  │  ├─────────────────────────────────────────────────┤           │   │
│  │  │                                                 │           │   │
│  │  │  Título:      RG de João Silva                 │           │   │
│  │  │  Tipo:        RG/Identidade                    │           │   │
│  │  │  ID:          DOC-2025-12-01-00123             │           │   │
│  │  │  Pasta:       Processo 2025/001                │           │   │
│  │  │  Data/Hora:   01/12/2025 15:12:35              │           │   │
│  │  │  Usuário:     João Silva (operador@cartorio)   │           │   │
│  │  │                                                 │           │   │
│  │  └─────────────────────────────────────────────────┘           │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  [Ver Documento] [Novo Upload] [Voltar ao Início]             │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Tela 09 - Visualizar Documento

### UC Relacionado
- **UC04:** Converter Tipo Documental
- **Ator:** Operador/Escrevente, Administrador

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Documentos > Visualizar: DOC-2025-12-01-00123     │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]      [✏️ Editar] [⬇️ Download] [🔄 Converter Tipo]    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Visualização] [Metadados] [Histórico] [Auditoria]    │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  ┌────────────────────┐  ┌───────────────────────────┐  │   │   │
│  │  │  │                    │  │ RG de João Silva          │  │   │   │
│  │  │  │                    │  │                           │  │   │   │
│  │  │  │  [Preview do PDF]  │  │ ID: DOC-2025-12-01-00123  │  │   │   │
│  │  │  │                    │  │ Tipo: RG/Identidade       │  │   │   │
│  │  │  │  Página 1 de 2     │  │ Categoria: Doc. Pasta     │  │   │   │
│  │  │  │                    │  │                           │  │   │   │
│  │  │  │  [◄] [►] [🔍+]     │  │ Status: ● Ativo           │  │   │   │
│  │  │  │  [↻] [⬇️]          │  │                           │  │   │   │
│  │  │  │                    │  │ Pasta:                    │  │   │   │
│  │  │  │                    │  │ Processo 2025/001         │  │   │   │
│  │  │  │                    │  │ João Silva                │  │   │   │
│  │  │  │                    │  │                           │  │   │   │
│  │  │  │                    │  │ Validade: 31/12/2026      │  │   │   │
│  │  │  │                    │  │                           │  │   │   │
│  │  │  │                    │  │ Tags:                     │  │   │   │
│  │  │  │                    │  │ [João Silva] [RG] [2025]  │  │   │   │
│  │  │  │                    │  │                           │  │   │   │
│  │  │  └────────────────────┘  └───────────────────────────┘  │   │   │
│  │  │                                                          │   │   │
│  │  │  Informações do Arquivo                                 │   │   │
│  │  │  ───────────────────────                                │   │   │
│  │  │                                                          │   │   │
│  │  │  Nome:          rg_joao_silva.pdf                       │   │   │
│  │  │  Tamanho:       1.2MB                                   │   │   │
│  │  │  Formato:       PDF                                     │   │   │
│  │  │  Páginas:       2                                       │   │   │
│  │  │  Hash (SHA256): b4c7d9... (truncado)                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria Básica                                       │   │   │
│  │  │  ────────────────                                       │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:     01/12/2025 15:12:35                     │   │   │
│  │  │  Criado por:    João Silva (operador@cartorio.com)      │   │   │
│  │  │  Atualizado:    01/12/2025 15:12:35                     │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Converter Tipo Documental

### UC Relacionado
- **UC04:** Converter Tipo Documental
- **Ator:** Administrador do Cartório

### Modal de Conversão

```
                ┌─────────────────────────────────────────────────────┐
                │ Converter Tipo Documental                     [×]   │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │  ⚠️ Atenção: Operação Restrita                      │
                │                                                     │
                │  Documento Atual:                                   │
                │  • ID: DOC-2025-12-01-00123                         │
                │  • Título: RG de João Silva                         │
                │  • Tipo Atual: RG/Identidade (Documento de Pasta)  │
                │                                                     │
                │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
                │                                                     │
                │  Converter para:                                    │
                │                                                     │
                │  ◉ Ato de Livro                                     │
                │  ○ Outro Documento de Pasta                        │
                │                                                     │
                │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
                │                                                     │
                │  [Se "Ato de Livro" selecionado:]                   │
                │                                                     │
                │  Novo Tipo *                                        │
                │  [Selecione o tipo de ato                       ▼] │
                │                                                     │
                │  Livro *                                            │
                │  [Selecione o livro                             ▼] │
                │                                                     │
                │  Página *                                           │
                │  [___________] (próxima disponível: 127)           │
                │                                                     │
                │  Face *                                             │
                │  ◉ Frente    ○ Verso                               │
                │                                                     │
                │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
                │                                                     │
                │  [Se "Outro Documento de Pasta" selecionado:]       │
                │                                                     │
                │  Novo Tipo *                                        │
                │  [Selecione o novo tipo                         ▼] │
                │                                                     │
                │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
                │                                                     │
                │  Justificativa *                                    │
                │  [________________________________________]          │
                │  [________________________________________]          │
                │  [________________________________________]          │
                │  0 / 500 caracteres                                 │
                │                                                     │
                │  ℹ️ Obrigatório para fins de auditoria              │
                │                                                     │
                │  ┌───────────────────────────────────────────────┐  │
                │  │ ⚠️ Importante                                 │  │
                │  │                                               │  │
                │  │ • Conversão para Ato de Livro é irreversível │  │
                │  │ • Página será marcada como ocupada            │  │
                │  │ • Ato não poderá ser excluído após conversão  │  │
                │  │ • Operação fica registrada na auditoria       │  │
                │  └───────────────────────────────────────────────┘  │
                │                                                     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │          [Cancelar]         [Converter]             │
                │                                                     │
                └─────────────────────────────────────────────────────┘
```

### Modal - Confirmação de Conversão

```
                ┌─────────────────────────────────────────────────────┐
                │ Confirmar Conversão                           [×]   │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │  ⚠️ Confirme os Dados da Conversão                  │
                │                                                     │
                │  Documento:                                         │
                │  • RG de João Silva                                 │
                │  • ID: DOC-2025-12-01-00123                         │
                │                                                     │
                │  Conversão:                                         │
                │  • De: RG/Identidade (Documento de Pasta)          │
                │  • Para: Nascimento - NASC (Ato de Livro)          │
                │                                                     │
                │  Vinculação:                                        │
                │  • Livro: Livro A - Nascimentos                    │
                │  • Página: 127 (Frente)                            │
                │                                                     │
                │  Justificativa:                                     │
                │  "Documento foi classificado incorretamente.        │
                │   Trata-se de registro de nascimento original."     │
                │                                                     │
                │  ┌───────────────────────────────────────────────┐  │
                │  │ ⚠️ Esta ação não pode ser desfeita!           │  │
                │  │                                               │  │
                │  │ Ao confirmar:                                 │  │
                │  │ • Documento será reclassificado               │  │
                │  │ • Vinculação ao livro será permanente         │  │
                │  │ • Página 127 será marcada como ocupada        │  │
                │  │ • Documento não poderá mais ser excluído      │  │
                │  └───────────────────────────────────────────────┘  │
                │                                                     │
                │  Confirmação:                                       │
                │  ☐ Confirmo que verifiquei todas as informações    │
                │     e autorizo a conversão                          │
                │                                                     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │       [Cancelar]         [Sim, Converter]           │
                │                              (desabilitado até      │
                │                               marcar checkbox)      │
                └─────────────────────────────────────────────────────┘
```

### Modal - Sucesso na Conversão

```
                ┌─────────────────────────────────────┐
                │ Conversão Concluída           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✓                         │
                │                                     │
                │  Documento convertido com sucesso!  │
                │                                     │
                │  Novo tipo: Nascimento (Ato Livro)  │
                │  Livro: Livro A - Nascimentos       │
                │  Página: 127 (Frente)               │
                │                                     │
                │  Data/Hora: 01/12/2025 15:45:12     │
                │  Usuário: Admin (admin@cartorio)    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │   [Ver Documento] [OK]              │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Erro: Conversão Bloqueada

```
                ┌─────────────────────────────────────────────────────┐
                │ Conversão Não Permitida                       [×]   │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │           ✗                                         │
                │                                                     │
                │  Não é possível converter este documento.           │
                │                                                     │
                │  ┌───────────────────────────────────────────────┐  │
                │  │ Motivo:                                       │  │
                │  │                                               │  │
                │  │ • Ato de Livro já possui assinatura digital  │  │
                │  │                                               │  │
                │  │ Atos assinados não podem ser reclassificados  │  │
                │  │ para evitar comprometer a integridade.        │  │
                │  └───────────────────────────────────────────────┘  │
                │                                                     │
                │  Alternativas:                                      │
                │  • Consulte o administrador do sistema             │
                │  • Verifique o histórico de auditoria              │
                │  • Entre em contato com suporte técnico            │
                │                                                     │
                ├─────────────────────────────────────────────────────┤
                │                                                     │
                │              [Ver Auditoria] [Fechar]               │
                │                                                     │
                └─────────────────────────────────────────────────────┘
```

---

## Modal - Excluir Tipo Documental

### Confirmação de Exclusão

```
                ┌─────────────────────────────────────┐
                │ Confirmar Exclusão            [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Atenção!                        │
                │                                     │
                │  Tem certeza que deseja excluir:    │
                │                                     │
                │  • Código: OUTROS                   │
                │  • Nome: Outros Documentos          │
                │  • Categoria: Documento de Pasta    │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ⚠️ Esta ação não pode ser   │    │
                │  │    desfeita!                │    │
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

### Erro: Tipo em Uso

```
                ┌─────────────────────────────────────┐
                │ Exclusão Não Permitida        [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │           ✗                         │
                │                                     │
                │  Não é possível excluir este tipo.  │
                │                                     │
                │  Motivo:                            │
                │  • 15 documentos vinculados         │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Alternativa:                │    │
                │  │                             │    │
                │  │ Desative o tipo ao invés de │    │
                │  │ excluí-lo. Tipos desativados│    │
                │  │ não aparecem para novos     │    │
                │  │ uploads, mas preservam os   │    │
                │  │ documentos existentes.      │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │       [Desativar]    [Cancelar]     │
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
│                                                     │
└─────────────────────────────────────────────────────┘

Mobile (Centralizado no Topo):
┌───────────────────────┐
│ ┌───────────────────┐ │
│ │  ✓ Item salvo!    │ │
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
┌─────────────────────────────┐
│ ✓ Tipo salvo com sucesso    │
│ [×]                         │
└─────────────────────────────┘

Erro:
┌─────────────────────────────┐
│ ✗ Erro ao salvar tipo       │
│ [×]                         │
└─────────────────────────────┘

Aviso:
┌─────────────────────────────┐
│ ⚠ Página já ocupada         │
│ [×]                         │
└─────────────────────────────┘

Informação:
┌──────────────────────────────┐
│ ℹ️ Upload em processamento   │
│ [×]                          │
└──────────────────────────────┘

Upload em Progresso:
┌──────────────────────────────┐
│ ⏳ Enviando arquivo...       │
│ [████████░░░░] 65%           │
│ [×]                          │
└──────────────────────────────┘
```

---

## Componentes Reutilizáveis

### Breadcrumb
```
Home > Configurações > Tipos Documentais > Novo
```

### Paginação
```
« Anterior  [1] [2] [3] ... [10]  Próximo »
```

### Tabs (Abas)
```
[● Aba Ativa] [Aba 2] [Aba 3] [Aba 4]
────────────────────────────────────
Conteúdo da aba ativa...
```

### Accordion
```
┌─────────────────────────────────┐
│ ► Configurações Avançadas      │
├─────────────────────────────────┤
│ ▼ Metadados Obrigatórios       │
│                                 │
│   ☐ CPF do Interessado          │
│   ☐ Data do Ato                 │
│   ☐ Número do Protocolo         │
│                                 │
└─────────────────────────────────┘
```

### Wizard/Steps
```
Progresso: [████████████░░░░░░] 60% (Passo 2 de 3)

┌─────────────────────────────────────────┐
│  ✓ Passo 1: Tipo de Documento           │
│  ● Passo 2: Informações (Em Andamento)  │
│  ○ Passo 3: Confirmação                 │
└─────────────────────────────────────────┘
```

### Tag Input
```
Tags selecionadas:
[João Silva ×] [RG ×] [2025 ×]

Sugestões:
[#identidade] [#pessoa-fisica] [#civil]
```

### File Upload Area
```
┌──────────────────────────────────────────┐
│                                          │
│  Arraste o arquivo aqui                  │
│                                          │
│         ou                               │
│                                          │
│    [Selecionar Arquivo]                  │
│                                          │
│  Formatos aceitos: PDF, TIFF, JPG        │
│  Tamanho máximo: 50MB                    │
│                                          │
└──────────────────────────────────────────┘
```

### Document Preview
```
┌─────────────────────────────────────────┐
│                                         │
│  [Miniatura do Documento]               │
│                                         │
│  Página 1 de 2                          │
│                                         │
│  [◄] [►] [🔍+] [🔍-] [↻] [⬇️]          │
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

### Adaptação de Layout

#### Desktop - Formulário (2 colunas)
```
┌────────────────┬────────────────┐
│  Campo 1       │  Campo 2       │
├────────────────┼────────────────┤
│  Campo 3       │  Campo 4       │
└────────────────┴────────────────┘
```

#### Tablet - Formulário (2 colunas mantidas)
```
┌────────────────┬────────────────┐
│  Campo 1       │  Campo 2       │
├────────────────┼────────────────┤
│  Campo 3       │  Campo 4       │
└────────────────┴────────────────┘
```

#### Mobile - Formulário (1 coluna)
```
┌──────────────────┐
│  Campo 1         │
├──────────────────┤
│  Campo 2         │
├──────────────────┤
│  Campo 3         │
├──────────────────┤
│  Campo 4         │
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
Ctrl+S    : Atalho para salvar (onde aplicável)
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (destaque visual - borda azul)
```

### Labels e ARIA

```
Todos os campos devem ter:
- Labels descritivos
- ARIA labels para leitores de tela
- Mensagens de erro acessíveis
- Hints/dicas acessíveis
```

---

## Notas de Implementação

### Tecnologias Sugeridas
- **Framework:** React com TypeScript
- **UI Library:** Fuse React Admin Template (Material-UI base)
- **Gerenciamento de Estado:** Redux ou Zustand
- **Upload:** react-dropzone ou similar
- **Preview PDF:** react-pdf ou pdf.js
- **Ícones:** Material Icons (já incluído no Fuse)
- **Validação:** Yup ou Zod
- **Forms:** React Hook Form

### Padrões de Design (Fuse)
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Seguir paleta do Fuse (Material Design)
- **Tipografia:** Roboto (padrão do Material-UI/Fuse)
- **Animações:** Transições Material (200-300ms)

### Validações Importantes

#### Upload Ato de Livro
- Validar se livro está aberto
- Validar se página está disponível
- Validar formato do arquivo (PDF, TIFF, JPG)
- Validar tamanho máximo (50MB)
- Calcular hash SHA256 do arquivo
- Validar sequência de paginação (frente/verso)

#### Upload Documento de Pasta
- Validar formato do arquivo (PDF, TIFF, JPG, PNG)
- Validar tamanho máximo (20MB)
- Validar campos obrigatórios
- Validar data de validade (se informada)

#### Conversão de Tipo
- Validar permissão de usuário (somente admin)
- Validar se documento não está assinado (para Ato de Livro)
- Validar disponibilidade de página (se converter para Ato)
- Registrar justificativa obrigatória
- Registrar auditoria completa

### Boas Práticas
- [ ] Feedback visual imediato em todas as ações
- [ ] Loading states para operações assíncronas
- [ ] Validação em tempo real quando possível
- [ ] Mensagens de erro claras e acionáveis
- [ ] Confirmação para ações destrutivas
- [ ] Breadcrumbs para navegação
- [ ] Estados vazios informativos
- [ ] Responsividade mobile-first
- [ ] Preview de documentos antes de confirmar
- [ ] Upload com drag-and-drop
- [ ] Indicador de progresso de upload
- [ ] Retry automático em caso de falha de rede
- [ ] Validação de hash para integridade

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial |
