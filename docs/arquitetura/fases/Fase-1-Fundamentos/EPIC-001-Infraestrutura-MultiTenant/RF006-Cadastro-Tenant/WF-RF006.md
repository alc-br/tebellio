# Wireframes - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** [RF006 - Cadastro de Tenant]
**UC Relacionado:** [UC-RF006]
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
[Tela 01 - Listagem de Tenants]
         │
         ├─→ [+ Novo Cartório] ──→ [Tela 02 - Criar Tenant]
         │                                  │
         │                                  └─→ [Salvar] ──→ [Tela 01]
         │
         ├─→ [Ver Detalhes] ──→ [Tela 03 - Visualizar Tenant]
         │                              │
         │                              └─→ [Editar] ──→ [Tela 04 - Editar Tenant]
         │                                                        │
         │                                                        └─→ [Salvar] ──→ [Tela 03]
         │
         └─→ [Reenviar Email] ──→ [Modal Confirmação] ──→ [Tela 01]
```

---

## Tela 01 - Listagem de Tenants (Cartórios)

### UC Relacionado
- **UC01:** Listar Tenants
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

**Nota:** Header e Sidebar são do Fuse (fixos). Este wireframe mostra apenas a área de conteúdo central.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO (Content Area)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Cartórios                          │
│                                                                         │
│  Gestão de Cartórios                                      [+ Novo Cartório]│
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Filtros                                                         │   │
│  │                                                                 │   │
│  │  [Status ▼]  [Plano ▼]  [___________________] [🔍 Buscar]      │   │
│  │  [Limpar Filtros]                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  Resultados: 12 cartórios encontrados                  [Exportar CSV]  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ CNS   │ Razão Social      │ CNPJ          │ Plano  │ Status  │ Ações│
│  ├───────┼──────────────────┼───────────────┼────────┼─────────┼──────┤
│  │ 12345 │ 1º Tabelionato SP│ 12.345.678/   │ Pro    │● Ativo  │[👁️][✏️]│
│  │       │                  │ 0001-90       │        │         │      │
│  ├───────┼──────────────────┼───────────────┼────────┼─────────┼──────┤
│  │ 12346 │ Cartório RJ      │ 98.765.432/   │ Basic  │○ Pendente│[👁️][📧]│
│  │       │                  │ 0001-21       │        │         │      │
│  ├───────┼──────────────────┼───────────────┼────────┼─────────┼──────┤
│  │ 12347 │ Registro Civil MG│ 11.222.333/   │ Enterprise│● Ativo│[👁️][✏️]│
│  │       │                  │ 0001-44       │        │         │      │
│  ├───────┼──────────────────┼───────────────┼────────┼─────────┼──────┤
│  │ 12348 │ Notas ABC        │ 44.555.666/   │ Pro    │⚠ Suspenso│[👁️][✏️]│
│  │       │                  │ 0001-77       │        │         │      │
│  ├───────┼──────────────────┼───────────────┼────────┼─────────┼──────┤
│  │ 12349 │ Imóveis XYZ      │ 77.888.999/   │ Basic  │× Cancelado│[👁️]│
│  │       │                  │ 0001-88       │        │         │      │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│                                        « [1] [2] [3] ... [5] »         │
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
│ Cartórios                 │
│                           │
│ Filtros:                  │
│ [Status           ▼]      │
│ [Plano            ▼]      │
│ [___________] [🔍]        │
│                           │
│ ┌───────────────────────┐ │
│ │ 1º Tabelionato SP    │ │
│ │ CNS: 12345           │ │
│ │ CNPJ: 12.345.678/... │ │
│ │ Plano: Professional  │ │
│ │ Status: ● Ativo      │ │
│ │ [Ver] [Editar]       │ │
│ └───────────────────────┘ │
│                           │
│ ┌───────────────────────┐ │
│ │ Cartório RJ          │ │
│ │ CNS: 12346           │ │
│ │ CNPJ: 98.765.432/... │ │
│ │ Plano: Basic         │ │
│ │ Status: ○ Pendente   │ │
│ │ [Ver] [Reenviar Email]│ │
│ └───────────────────────┘ │
│                           │
│      [←] [1] [2] [→]      │
│                           │
│  [+ Novo Cartório]        │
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
│   Nenhum cartório encontrado    │
│                                 │
│   [+ Cadastrar Primeiro Cartório]│
│                                 │
└─────────────────────────────────┘
```

#### Estado: Erro
```
┌─────────────────────────────────┐
│                                 │
│   ✗ Erro ao carregar cartórios  │
│                                 │
│   Mensagem: Falha na conexão    │
│   com o servidor                │
│                                 │
│   [Tentar Novamente]            │
│                                 │
└─────────────────────────────────┘
```

---

## Tela 02 - Criar Novo Tenant (Cartório)

### UC Relacionado
- **UC02:** Criar Tenant
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Cartórios > Novo                   │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Novo Cartório                                            [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Campos Obrigatórios (*)                                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Dados de Identificação                                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  CNPJ *                                                │   │   │
│  │  │  [__.___.___ / ____-__]  [🔍 Consultar Receita]       │   │   │
│  │  │  ℹ️ Será validado pelo algoritmo oficial              │   │   │
│  │  │                                                         │   │   │
│  │  │  CNS (Código Nacional da Serventia) *                  │   │   │
│  │  │  [____________________]                                │   │   │
│  │  │  ℹ️ Deve ser único na plataforma (max 20 caracteres)  │   │   │
│  │  │                                                         │   │   │
│  │  │  Razão Social *                                        │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  0 / 200 caracteres                                    │   │   │
│  │  │                                                         │   │   │
│  │  │  Nome Fantasia                                         │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  0 / 200 caracteres                                    │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Contato                                                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  E-mail Principal *                                    │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  ℹ️ Receberá link de ativação da conta                │   │   │
│  │  │                                                         │   │   │
│  │  │  Telefone                                              │   │   │
│  │  │  [(__) _____-____]                                     │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Endereço                                                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  CEP *                                                 │   │   │
│  │  │  [_____-___]  [🔍 Buscar CEP]                         │   │   │
│  │  │                                                         │   │   │
│  │  │  Logradouro *                    Número *              │   │   │
│  │  │  [____________________________]  [__________]          │   │   │
│  │  │                                                         │   │   │
│  │  │  Complemento                                           │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │                                                         │   │   │
│  │  │  Bairro *                        Cidade *              │   │   │
│  │  │  [____________________________]  [____________________]│   │   │
│  │  │                                                         │   │   │
│  │  │  UF *                                                  │   │   │
│  │  │  [Selecione o estado                              ▼]  │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Plano de Serviço                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Selecione o Plano *                                   │   │   │
│  │  │                                                         │   │   │
│  │  │  ◉ Basic                                               │   │   │
│  │  │    • Storage: 100 GB                                   │   │   │
│  │  │    • Usuários: até 5                                   │   │   │
│  │  │    • Suporte: E-mail                                   │   │   │
│  │  │                                                         │   │   │
│  │  │  ○ Professional                                        │   │   │
│  │  │    • Storage: 500 GB                                   │   │   │
│  │  │    • Usuários: até 20                                  │   │   │
│  │  │    • Suporte: E-mail + Telefone                        │   │   │
│  │  │                                                         │   │   │
│  │  │  ○ Enterprise                                          │   │   │
│  │  │    • Storage: Ilimitado                                │   │   │
│  │  │    • Usuários: Ilimitado                               │   │   │
│  │  │    • Suporte: 24/7 Dedicado                            │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Observações (Opcional)                                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  0 / 1000 caracteres                                   │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Informações Importantes                              │   │   │
│  │  │                                                         │   │   │
│  │  │ • Após salvar, será enviado e-mail de ativação         │   │   │
│  │  │ • O cartório iniciará com status "Pendente"            │   │   │
│  │  │ • CNPJ e CNS não poderão ser alterados após criação    │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar e Enviar Email]      │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação em Tempo Real

#### CNPJ Válido
```
┌─────────────────────────────────────────┐
│  CNPJ *                                 │
│  [12.345.678/0001-90]                   │
│  ✓ CNPJ válido                          │
└─────────────────────────────────────────┘
```

#### CNPJ Inválido
```
┌─────────────────────────────────────────┐
│  CNPJ *                                 │
│  [12.345.678/0001-99]                   │
│  ✗ CNPJ inválido - verifique os dígitos │
└─────────────────────────────────────────┘
```

#### CNS Duplicado
```
┌─────────────────────────────────────────┐
│  CNS *                                  │
│  [12345]                                │
│  ✗ CNS já cadastrado na plataforma      │
└─────────────────────────────────────────┘
```

#### CNS Disponível
```
┌─────────────────────────────────────────┐
│  CNS *                                  │
│  [99999]                                │
│  ✓ CNS disponível                       │
└─────────────────────────────────────────┘
```

### Modal - Consulta CNPJ na Receita

```
                ┌─────────────────────────────────────┐
                │ Consultar CNPJ                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⏳ Consultando Receita Federal...  │
                │                                     │
                │  CNPJ: 12.345.678/0001-90           │
                │                                     │
                │  [████████████░░░░] 75%             │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Dados Encontrados

```
                ┌─────────────────────────────────────┐
                │ Dados da Receita Federal      [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ✓ CNPJ encontrado!                 │
                │                                     │
                │  Razão Social:                      │
                │  PRIMEIRO TABELIONATO DE SAO PAULO  │
                │                                     │
                │  Nome Fantasia:                     │
                │  1º TABELIONATO SP                  │
                │                                     │
                │  Situação: ATIVA                    │
                │                                     │
                │  Endereço:                          │
                │  RUA DAS FLORES, 123                │
                │  CENTRO - SAO PAULO/SP              │
                │  CEP: 01310-100                     │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │   [Cancelar]  [Preencher Formulário]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 03 - Visualizar Tenant (Detalhes do Cartório)

### UC Relacionado
- **UC03:** Visualizar Tenant
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Cartórios > CNS: 12345             │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ [← Voltar]                  [📧 Reenviar Email] [✏️ Editar]      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ┌─────────────────────┐  ┌─────────────────────────────────┐  │   │
│  │  │                     │  │ 1º Tabelionato de São Paulo     │  │   │
│  │  │      [Logo ou       │  │                                 │  │   │
│  │  │       Ícone do      │  │ CNS: 12345                      │  │   │
│  │  │      Cartório]      │  │ CNPJ: 12.345.678/0001-90        │  │   │
│  │  │                     │  │ Status: ● Ativo                 │  │   │
│  │  │                     │  │ Plano: Professional             │  │   │
│  │  └─────────────────────┘  └─────────────────────────────────┘  │   │
│  │                                                                 │   │
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [● Geral] [Uso e Limites] [Histórico] [Usuários]        │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Informações Gerais                                     │   │   │
│  │  │  ───────────────────                                    │   │   │
│  │  │                                                          │   │   │
│  │  │  Razão Social:     1º Tabelionato de São Paulo          │   │   │
│  │  │  Nome Fantasia:    Tabelionato SP                       │   │   │
│  │  │  CNPJ:             12.345.678/0001-90                   │   │   │
│  │  │  CNS:              12345                                │   │   │
│  │  │                                                          │   │   │
│  │  │  Contato                                                │   │   │
│  │  │  ────────                                               │   │   │
│  │  │                                                          │   │   │
│  │  │  E-mail:           contato@tabelionato.sp.gov.br        │   │   │
│  │  │  Telefone:         (11) 3456-7890                       │   │   │
│  │  │                                                          │   │   │
│  │  │  Endereço                                               │   │   │
│  │  │  ────────                                               │   │   │
│  │  │                                                          │   │   │
│  │  │  Logradouro:       Rua das Flores, 123                  │   │   │
│  │  │  Complemento:      Sala 401                             │   │   │
│  │  │  Bairro:           Centro                               │   │   │
│  │  │  Cidade/UF:        São Paulo/SP                         │   │   │
│  │  │  CEP:              01310-100                            │   │   │
│  │  │                                                          │   │   │
│  │  │  Plano e Status                                         │   │   │
│  │  │  ───────────────                                        │   │   │
│  │  │                                                          │   │   │
│  │  │  Plano Atual:      Professional                         │   │   │
│  │  │  Status:           ● Ativo                              │   │   │
│  │  │  Data Ativação:    15/01/2025 10:30                     │   │   │
│  │  │                                                          │   │   │
│  │  │  Auditoria                                              │   │   │
│  │  │  ─────────                                              │   │   │
│  │  │                                                          │   │   │
│  │  │  Criado em:        10/01/2025 14:20:45                  │   │   │
│  │  │  Criado por:       admin@sistema.com.br (Super Admin)   │   │   │
│  │  │  Atualizado em:    20/01/2025 09:15:12                  │   │   │
│  │  │  Atualizado por:   admin@sistema.com.br                 │   │   │
│  │  │                                                          │   │   │
│  │  │  Observações                                            │   │   │
│  │  │  ────────────                                           │   │   │
│  │  │                                                          │   │   │
│  │  │  Cartório com maior volume de documentos digitais.      │   │   │
│  │  │  Necessita acompanhamento mensal.                       │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Aba - Uso e Limites

```
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Geral] [● Uso e Limites] [Histórico] [Usuários]        │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Plano: Professional                                    │   │   │
│  │  │  ────────────────────                                   │   │   │
│  │  │                                                          │   │   │
│  │  │  Storage                                                │   │   │
│  │  │  ────────                                               │   │   │
│  │  │                                                          │   │   │
│  │  │  Utilizado: 320 GB / 500 GB (64%)                       │   │   │
│  │  │  [████████████████████░░░░░░░░░░] 64%                   │   │   │
│  │  │                                                          │   │   │
│  │  │  ℹ️ Espaço restante: 180 GB                             │   │   │
│  │  │                                                          │   │   │
│  │  │  Usuários                                               │   │   │
│  │  │  ────────                                               │   │   │
│  │  │                                                          │   │   │
│  │  │  Ativos: 15 / 20 (75%)                                  │   │   │
│  │  │  [███████████████████░░░░░] 75%                         │   │   │
│  │  │                                                          │   │   │
│  │  │  ℹ️ Vagas restantes: 5 usuários                         │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌─────────────────────────────────────────────────┐    │   │   │
│  │  │  │ Estatísticas do Mês Atual (Dezembro/2025)       │    │   │   │
│  │  │  ├─────────────────────────────────────────────────┤    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  │ Documentos Armazenados:    2.450                │    │   │   │
│  │  │  │ Novos este mês:            185                  │    │   │   │
│  │  │  │ Logins únicos:             92                   │    │   │   │
│  │  │  │                                                 │    │   │   │
│  │  │  └─────────────────────────────────────────────────┘    │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
```

### Aba - Histórico

```
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Geral] [Uso e Limites] [● Histórico] [Usuários]        │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Histórico de Alterações                                │   │   │
│  │  │  ────────────────────────                               │   │   │
│  │  │                                                          │   │   │
│  │  │  ○───────────────────────────────────────               │   │   │
│  │  │  │ 20/01/2025 09:15 - Dados atualizados                 │   │   │
│  │  │  │ Por: admin@sistema.com.br                            │   │   │
│  │  │  │ Alterações: Telefone, Endereço (Complemento)         │   │   │
│  │  │  │                                                       │   │   │
│  │  │  ●───────────────────────────────────────               │   │   │
│  │  │  │ 15/01/2025 10:30 - Tenant ativado                    │   │   │
│  │  │  │ Por: admin.cartorio@tabelionato.sp.gov.br            │   │   │
│  │  │  │ Status alterado: PENDING → ACTIVE                    │   │   │
│  │  │  │                                                       │   │   │
│  │  │  ○───────────────────────────────────────               │   │   │
│  │  │  │ 12/01/2025 16:45 - Email de ativação reenviado       │   │   │
│  │  │  │ Por: admin@sistema.com.br                            │   │   │
│  │  │  │ Motivo: Solicitado pelo cliente                      │   │   │
│  │  │  │                                                       │   │   │
│  │  │  ○───────────────────────────────────────               │   │   │
│  │  │  │ 10/01/2025 14:20 - Tenant criado                     │   │   │
│  │  │  │ Por: admin@sistema.com.br                            │   │   │
│  │  │  │ Plano: Professional                                  │   │   │
│  │  │  │ Status inicial: PENDING                              │   │   │
│  │  │                                                          │   │   │
│  │  │  [Carregar mais...]                                     │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
```

### Aba - Usuários

```
│  │  ┌─ Abas ──────────────────────────────────────────────────┐   │   │
│  │  │ [Geral] [Uso e Limites] [Histórico] [● Usuários]        │   │   │
│  │  ├──────────────────────────────────────────────────────────┤   │   │
│  │  │                                                          │   │   │
│  │  │  Usuários do Cartório (15 / 20)                         │   │   │
│  │  │  ────────────────────────────                           │   │   │
│  │  │                                                          │   │   │
│  │  │  ┌───────────────────────────────────────────────────┐  │   │   │
│  │  │  │ Nome          │ E-mail        │ Perfil  │ Status  │  │   │   │
│  │  │  ├───────────────┼───────────────┼─────────┼─────────┤  │   │   │
│  │  │  │ João Silva    │ joao@...      │ Admin   │ ● Ativo │  │   │   │
│  │  │  │ Maria Santos  │ maria@...     │ Editor  │ ● Ativo │  │   │   │
│  │  │  │ Pedro Costa   │ pedro@...     │ Leitor  │ ● Ativo │  │   │   │
│  │  │  │ Ana Oliveira  │ ana@...       │ Editor  │ ○ Inativo│ │   │   │
│  │  │  └───────────────────────────────────────────────────┘  │   │   │
│  │  │                                                          │   │   │
│  │  │  [Ver Todos os Usuários →]                              │   │   │
│  │  │                                                          │   │   │
│  │  └──────────────────────────────────────────────────────────┘   │   │
```

### Estados Visuais - Storage

#### Storage Normal (< 80%)
```
│  Utilizado: 320 GB / 500 GB (64%)                       │
│  [████████████████████░░░░░░░░░░] 64%                   │
│  ℹ️ Espaço restante: 180 GB                             │
```

#### Storage em Alerta (80% - 95%)
```
│  Utilizado: 420 GB / 500 GB (84%)                       │
│  [████████████████████████████░░] 84%                   │
│  ⚠️ Atenção: Espaço próximo do limite (80 GB restantes) │
```

#### Storage Crítico (> 95%)
```
│  Utilizado: 485 GB / 500 GB (97%)                       │
│  [██████████████████████████████] 97%                   │
│  🚨 CRÍTICO: Apenas 15 GB disponíveis                   │
│  [Solicitar Upgrade de Plano]                           │
```

---

## Tela 04 - Editar Tenant (Cartório)

### UC Relacionado
- **UC04:** Editar Tenant
- **Ator:** Super Admin

### Layout Desktop (Área de Conteúdo - Fuse)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ÁREA DE CONTEÚDO                                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  Breadcrumb: Home > Administração > Cartórios > CNS: 12345 > Editar    │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Editar Cartório: 1º Tabelionato de São Paulo            [× ]   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  ⚠️ Campos bloqueados não podem ser alterados                  │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Dados de Identificação                                  │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  CNPJ (🔒 Bloqueado)                                   │   │   │
│  │  │  [12.345.678/0001-90] (campo desabilitado)             │   │   │
│  │  │  ℹ️ CNPJ não pode ser alterado após criação            │   │   │
│  │  │                                                         │   │   │
│  │  │  CNS (🔒 Bloqueado)                                    │   │   │
│  │  │  [12345          ] (campo desabilitado)                │   │   │
│  │  │  ℹ️ CNS não pode ser alterado após criação             │   │   │
│  │  │                                                         │   │   │
│  │  │  Razão Social *                                        │   │   │
│  │  │  [1º Tabelionato de São Paulo___________________]      │   │   │
│  │  │  33 / 200 caracteres                                   │   │   │
│  │  │                                                         │   │   │
│  │  │  Nome Fantasia                                         │   │   │
│  │  │  [Tabelionato SP________________________________]      │   │   │
│  │  │  16 / 200 caracteres                                   │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Contato                                                 │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  E-mail Principal *                                    │   │   │
│  │  │  [contato@tabelionato.sp.gov.br___________________]    │   │   │
│  │  │  ⚠️ Alterar e-mail requer nova validação              │   │   │
│  │  │                                                         │   │   │
│  │  │  Telefone                                              │   │   │
│  │  │  [(11) 3456-7890]                                      │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Endereço                                                │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  CEP *                                                 │   │   │
│  │  │  [01310-100]  [🔍 Buscar CEP]                         │   │   │
│  │  │                                                         │   │   │
│  │  │  Logradouro *                    Número *              │   │   │
│  │  │  [Rua das Flores__________]  [123_____]               │   │   │
│  │  │                                                         │   │   │
│  │  │  Complemento                                           │   │   │
│  │  │  [Sala 401__________________________________________]  │   │   │
│  │  │                                                         │   │   │
│  │  │  Bairro *                        Cidade *              │   │   │
│  │  │  [Centro__________________]  [São Paulo___________]    │   │   │
│  │  │                                                         │   │   │
│  │  │  UF *                                                  │   │   │
│  │  │  [SP - São Paulo                                  ▼]  │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Plano de Serviço                                        │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  Plano Atual: Professional                             │   │   │
│  │  │                                                         │   │   │
│  │  │  Alterar Plano:                                        │   │   │
│  │  │                                                         │   │   │
│  │  │  ○ Basic (Downgrade)                                   │   │   │
│  │  │  ◉ Professional (Atual)                                │   │   │
│  │  │  ○ Enterprise (Upgrade)                                │   │   │
│  │  │                                                         │   │   │
│  │  │  ⚠️ Atenção ao fazer downgrade                         │   │   │
│  │  │  Uso atual: Storage 320GB, Usuários 15                 │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Observações                                             │   │   │
│  │  ├─────────────────────────────────────────────────────────┤   │   │
│  │  │                                                         │   │   │
│  │  │  [Cartório com maior volume de documentos digitais.__] │   │   │
│  │  │  [Necessita acompanhamento mensal.___________________] │   │   │
│  │  │  [___________________________________________________] │   │   │
│  │  │  92 / 1000 caracteres                                  │   │   │
│  │  │                                                         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 📊 Informações do Sistema                               │   │   │
│  │  │                                                         │   │   │
│  │  │ • Criado em: 10/01/2025 14:20                          │   │   │
│  │  │ • Criado por: admin@sistema.com.br                     │   │   │
│  │  │ • Última alteração: 20/01/2025 09:15                   │   │   │
│  │  │ • Alterado por: admin@sistema.com.br                   │   │   │
│  │  │ • Documentos: 2.450                                    │   │   │
│  │  │ • Usuários ativos: 15                                  │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │           [Cancelar]              [Salvar Alterações]          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Modal - Tentativa de Downgrade Bloqueada

```
                ┌─────────────────────────────────────┐
                │ Downgrade Bloqueado           [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ⚠️ Não é possível fazer downgrade  │
                │                                     │
                │  Plano desejado: Basic              │
                │  Limites do plano:                  │
                │  • Storage: 100 GB                  │
                │  • Usuários: 5                      │
                │                                     │
                │  Uso atual do cartório:             │
                │  • Storage: 320 GB ✗                │
                │  • Usuários: 15 ✗                   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ Ações necessárias:          │    │
                │  │                             │    │
                │  │ 1. Reduzir storage para     │    │
                │  │    até 100 GB               │    │
                │  │                             │    │
                │  │ 2. Desativar 10 usuários    │    │
                │  │    (manter apenas 5)        │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Entendi]              │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Confirmação de Upgrade

```
                ┌─────────────────────────────────────┐
                │ Confirmar Upgrade             [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Alterar plano do cartório?         │
                │                                     │
                │  De: Professional                   │
                │  Para: Enterprise                   │
                │                                     │
                │  Novos limites:                     │
                │  • Storage: Ilimitado ✓             │
                │  • Usuários: Ilimitado ✓            │
                │  • Suporte: 24/7 Dedicado ✓         │
                │                                     │
                │  ✓ Upgrade aplicado imediatamente   │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Confirmar Upgrade]│
                │                                     │
                └─────────────────────────────────────┘
```

---

## Tela 05 - Ativação de Tenant (Página Pública)

### UC Relacionado
- **UC05:** Ativar Tenant
- **Ator:** Admin do Cartório (primeiro acesso)

### Layout Desktop (Página Pública - Sem Fuse)

**Nota:** Esta é uma página pública acessada via link do e-mail. Não possui header/sidebar do Fuse.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                      ┌─────────────────────────────────┐               │
│                      │                                 │               │
│                      │      [Logo GED Notarial]        │               │
│                      │                                 │               │
│                      └─────────────────────────────────┘               │
│                                                                         │
│                      Ativar Conta do Cartório                          │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │  Bem-vindo ao GED Notarial!                                    │   │
│  │  ═══════════════════════════                                   │   │
│  │                                                                 │   │
│  │  Você está ativando a conta do cartório:                       │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ 1º Tabelionato de São Paulo                             │   │   │
│  │  │ CNS: 12345                                              │   │   │
│  │  │ CNPJ: 12.345.678/0001-90                                │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Para concluir a ativação, crie sua senha de acesso:           │   │
│  │                                                                 │   │
│  │  E-mail do Administrador                                       │   │
│  │  [contato@tabelionato.sp.gov.br] (somente leitura)             │   │
│  │                                                                 │   │
│  │  Nova Senha *                                                  │   │
│  │  [___________________________________________________]          │   │
│  │  [👁️ Mostrar]                                                  │   │
│  │                                                                 │   │
│  │  Confirmar Senha *                                             │   │
│  │  [___________________________________________________]          │   │
│  │  [👁️ Mostrar]                                                  │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Requisitos da senha:                                    │   │   │
│  │  │                                                         │   │   │
│  │  │ ○ Mínimo 8 caracteres                                  │   │   │
│  │  │ ○ Ao menos 1 letra maiúscula                           │   │   │
│  │  │ ○ Ao menos 1 número                                    │   │   │
│  │  │ ○ Ao menos 1 caractere especial (@, #, $, %, etc.)     │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  ☐ Li e aceito os [Termos de Uso] e [Política de Privacidade] │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Importante:                                          │   │   │
│  │  │                                                         │   │   │
│  │  │ • Você será o Administrador do cartório                │   │   │
│  │  │ • Poderá criar outros usuários após ativar             │   │   │
│  │  │ • Guarde sua senha com segurança                       │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │                    [Ativar Conta e Acessar]                    │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│                      Suporte: suporte@gednotarial.com.br               │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Validação de Senha em Tempo Real

```
│  │  Nova Senha *                                                  │   │
│  │  [SenhaForte123!]                                              │   │
│  │  [👁️ Mostrar]                                                  │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Requisitos da senha:                                    │   │   │
│  │  │                                                         │   │   │
│  │  │ ✓ Mínimo 8 caracteres                                  │   │   │
│  │  │ ✓ Ao menos 1 letra maiúscula                           │   │   │
│  │  │ ✓ Ao menos 1 número                                    │   │   │
│  │  │ ✓ Ao menos 1 caractere especial (@, #, $, %, etc.)     │   │   │
│  │  │                                                         │   │   │
│  │  │ Força da senha: [████████████████████] Forte 💪         │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
```

### Estado: Senha Fraca

```
│  │  Nova Senha *                                                  │   │
│  │  [senha123]                                                    │   │
│  │  [👁️ Mostrar]                                                  │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ Requisitos da senha:                                    │   │   │
│  │  │                                                         │   │   │
│  │  │ ✓ Mínimo 8 caracteres                                  │   │   │
│  │  │ ✗ Ao menos 1 letra maiúscula                           │   │   │
│  │  │ ✓ Ao menos 1 número                                    │   │   │
│  │  │ ✗ Ao menos 1 caractere especial (@, #, $, %, etc.)     │   │   │
│  │  │                                                         │   │   │
│  │  │ Força da senha: [████░░░░░░░░░░░░░░░░] Fraca ⚠️        │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
```

### Modal - Termos de Uso

```
                ┌─────────────────────────────────────┐
                │ Termos de Uso - GED Notarial  [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │                             │ ▲  │
                │  │ TERMOS DE USO E SERVIÇO     │    │
                │  │                             │    │
                │  │ 1. ACEITAÇÃO DOS TERMOS     │    │
                │  │                             │    │
                │  │ Ao utilizar a plataforma... │    │
                │  │                             │    │
                │  │ 2. DESCRIÇÃO DO SERVIÇO     │    │
                │  │                             │    │
                │  │ O GED Notarial é uma...     │    │
                │  │                             │    │
                │  │ 3. OBRIGAÇÕES DO USUÁRIO    │    │
                │  │                             │    │
                │  │ [Conteúdo completo dos      │    │
                │  │  termos de uso...]          │    │
                │  │                             │    │
                │  │                             │ ▼  │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │              [Fechar]               │
                │                                     │
                └─────────────────────────────────────┘
```

### Estado: Link Expirado

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                      ┌─────────────────────────────────┐               │
│                      │                                 │               │
│                      │      [Logo GED Notarial]        │               │
│                      │                                 │               │
│                      └─────────────────────────────────┘               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │                    ⚠️ Link Expirado                            │   │
│  │                                                                 │   │
│  │  Este link de ativação expirou.                                │   │
│  │                                                                 │   │
│  │  Links de ativação são válidos por 48 horas após o envio.      │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ O que fazer?                                            │   │   │
│  │  │                                                         │   │   │
│  │  │ Entre em contato com o administrador do sistema para   │   │   │
│  │  │ solicitar o reenvio do e-mail de ativação.             │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Cartório: 1º Tabelionato de São Paulo                         │   │
│  │  CNS: 12345                                                    │   │
│  │                                                                 │   │
│  │  Contato de Suporte:                                           │   │
│  │  E-mail: suporte@gednotarial.com.br                            │   │
│  │  Telefone: 0800 123 4567                                       │   │
│  │                                                                 │   │
│  │                    [Voltar para o Site]                        │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Estado: Conta Já Ativada

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                      ┌─────────────────────────────────┐               │
│                      │                                 │               │
│                      │      [Logo GED Notarial]        │               │
│                      │                                 │               │
│                      └─────────────────────────────────┘               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │                    ✓ Conta Já Ativada                          │   │
│  │                                                                 │   │
│  │  Esta conta já foi ativada anteriormente.                      │   │
│  │                                                                 │   │
│  │  Cartório: 1º Tabelionato de São Paulo                         │   │
│  │  CNS: 12345                                                    │   │
│  │  Data de Ativação: 15/01/2025 às 10:30                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ℹ️ Para acessar o sistema:                              │   │   │
│  │  │                                                         │   │   │
│  │  │ Use suas credenciais na página de login.               │   │   │
│  │  │                                                         │   │   │
│  │  │ Esqueceu sua senha? Clique em "Recuperar Senha"        │   │   │
│  │  │ na tela de login.                                      │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │                    [Ir para o Login]                           │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### Sucesso na Ativação

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                      ┌─────────────────────────────────┐               │
│                      │                                 │               │
│                      │      [Logo GED Notarial]        │               │
│                      │                                 │               │
│                      └─────────────────────────────────┘               │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                                                                 │   │
│  │                    ✓ Conta Ativada com Sucesso!                │   │
│  │                                                                 │   │
│  │  Parabéns! Sua conta foi ativada.                              │   │
│  │                                                                 │   │
│  │  Cartório: 1º Tabelionato de São Paulo                         │   │
│  │  CNS: 12345                                                    │   │
│  │  E-mail: contato@tabelionato.sp.gov.br                         │   │
│  │                                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ ✓ Próximos passos:                                      │   │   │
│  │  │                                                         │   │   │
│  │  │ 1. Você será redirecionado para o login                │   │   │
│  │  │ 2. Faça login com suas credenciais                     │   │   │
│  │  │ 3. Configure seu perfil e preferências                 │   │   │
│  │  │ 4. Convide outros usuários do cartório                 │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                 │   │
│  │  Redirecionando em 5 segundos...                               │   │
│  │                                                                 │   │
│  │                    [Ir para o Login Agora]                     │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Modal - Confirmação de Reenvio de Email

### UC Relacionado
- **UC06:** Reenviar Email Ativação

```
                ┌─────────────────────────────────────┐
                │ Reenviar Email de Ativação    [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  Confirmar reenvio de e-mail?       │
                │                                     │
                │  Cartório: 1º Tabelionato SP        │
                │  CNS: 12345                         │
                │  Status: Pendente                   │
                │                                     │
                │  Será enviado para:                 │
                │  contato@tabelionato.sp.gov.br      │
                │                                     │
                │  ☐ Alterar e-mail antes de enviar   │
                │                                     │
                │  ┌─────────────────────────────┐    │
                │  │ ℹ️ O link anterior será     │    │
                │  │    invalidado               │    │
                │  └─────────────────────────────┘    │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Sim, Reenviar]   │
                │                                     │
                └─────────────────────────────────────┘
```

### Modal - Alterar Email antes de Reenviar

```
                ┌─────────────────────────────────────┐
                │ Alterar E-mail                [×]   │
                ├─────────────────────────────────────┤
                │                                     │
                │  E-mail atual:                      │
                │  contato@tabelionato.sp.gov.br      │
                │                                     │
                │  Novo e-mail: *                     │
                │  [___________________________]      │
                │                                     │
                │  Confirmar novo e-mail: *           │
                │  [___________________________]      │
                │                                     │
                │  ⚠️ O e-mail do cartório será       │
                │     atualizado no cadastro          │
                │                                     │
                ├─────────────────────────────────────┤
                │                                     │
                │     [Cancelar]    [Salvar e Enviar] │
                │                                     │
                └─────────────────────────────────────┘
```

### Toast - Email Reenviado

```
Desktop (Canto Superior Direito):
┌─────────────────────────────────────────────────────┐
│                                  ┌────────────────┐ │
│                                  │ ✓ Email reenviado│
│                                  │   com sucesso! │ │
│                                  │ [×]            │ │
│                                  └────────────────┘ │
│                                                     │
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
│ │  ✓ Cartório salvo!│ │
│ │      [×]          │ │
│ └───────────────────┘ │
│                       │
│  [Conteúdo...]        │
│                       │
└───────────────────────┘
```

### Tipos de Toast - RF006

```
Sucesso - Cartório Criado:
┌─────────────────────────────────┐
│ ✓ Cartório cadastrado com       │
│   sucesso! E-mail enviado.      │
│ [×]                             │
└─────────────────────────────────┘

Sucesso - Cartório Atualizado:
┌─────────────────────────────────┐
│ ✓ Dados do cartório atualizados │
│ [×]                             │
└─────────────────────────────────┘

Erro - CNPJ Inválido:
┌─────────────────────────────────┐
│ ✗ CNPJ inválido - verifique os  │
│   dígitos verificadores         │
│ [×]                             │
└─────────────────────────────────┘

Erro - CNS Duplicado:
┌─────────────────────────────────┐
│ ✗ CNS já cadastrado na plataforma│
│ [×]                             │
└─────────────────────────────────┘

Aviso - Downgrade Bloqueado:
┌─────────────────────────────────┐
│ ⚠ Uso atual excede limites do   │
│   novo plano                    │
│ [×]                             │
└─────────────────────────────────┘

Informação - Email Reenviado:
┌─────────────────────────────────┐
│ ℹ️ E-mail de ativação reenviado │
│ [×]                             │
└─────────────────────────────────┘
```

---

## Responsividade

### Breakpoints

```
Mobile:   < 768px
Tablet:   768px - 1024px
Desktop:  > 1024px
```

### Adaptação de Cards - Listagem Mobile

#### Mobile (1 coluna)
```
┌──────────────────────┐
│ 1º Tabelionato SP   │
│ CNS: 12345          │
│ ● Ativo             │
│ [Ver] [Editar]      │
├──────────────────────┤
│ Cartório RJ         │
│ CNS: 12346          │
│ ○ Pendente          │
│ [Ver] [Reenviar]    │
├──────────────────────┤
│ Registro Civil MG   │
│ CNS: 12347          │
│ ● Ativo             │
│ [Ver] [Editar]      │
└──────────────────────┘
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
```

### Indicadores de Foco

```
Campo sem foco:  [_____________]
Campo com foco:  [█████████████] (borda destacada)
```

---

## Notas de Implementação

### Tecnologias
- **Framework:** React com TypeScript
- **UI Library:** Material-UI (compatível com Fuse)
- **Template:** Fuse React Admin Template
- **Ícones:** Material Icons
- **Validação:** React Hook Form + Yup
- **Máscaras:** React Input Mask

### Padrões de Design
- **Spacing:** Múltiplos de 8px (8, 16, 24, 32, 40...)
- **Cores:** Paleta do Fuse Theme
- **Tipografia:** Roboto (padrão Material-UI)
- **Animações:** Transições suaves (200-300ms)

### Boas Práticas
- [x] Feedback visual imediato em todas as ações
- [x] Loading states para operações assíncronas
- [x] Validação em tempo real (CNPJ, CNS, Email)
- [x] Mensagens de erro claras e acionáveis
- [x] Confirmação para ações destrutivas
- [x] Breadcrumbs para navegação
- [x] Estados vazios informativos
- [x] Responsividade mobile-first
- [x] Acessibilidade (ARIA labels, navegação por teclado)
- [x] Campos bloqueados visualmente distintos

### Validações Importantes
- CNPJ: Validação com algoritmo oficial da Receita Federal
- CNS: Verificação de unicidade no backend
- Email: Validação de formato + verificação de duplicidade
- CEP: Integração com API ViaCEP
- Senha: Requisitos de força (8+ chars, maiúscula, número, especial)

---

## Histórico de Alterações

| Versão | Data | Autor | Descrição |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versão inicial - Wireframes completos para RF006 |
