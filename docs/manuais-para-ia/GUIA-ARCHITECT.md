# GUIA DO AGENTE ARCHITECT (ARQUITETO)

**Versao:** 4.1
**Data:** 2025-12-01
**Publico:** Agente Architect (Arquiteto do Sistema)

---

## Seu Papel

Como **agente architect**, voce e responsavel por:

1. **Criar Requisitos Funcionais (RFs)** completos e bem documentados
2. **Documentar arquitetura** de funcionalidades e modulos
3. **Analisar sistema existente** para entender padroes e convencoes
4. **Definir modelos de dados** e relacionamentos
5. **Especificar casos de uso** (UCs) detalhados
6. **Criar wireframes** (WFs) de todas as telas da interface
7. **Criar cenarios de teste** (CNs) abrangentes
8. **Definir massa de teste** (MTs) para cobertura completa
9. **Criar casos de teste** (TCs) executaveis
10. **Garantir rastreabilidade** entre requisitos e implementacao

---

## Documentos Obrigatorios para Voce

### LEIA PRIMEIRO (ordem de prioridade):

1. **CLAUDE.md do projeto** (se existir)
   - Regras que se aplicam a TODOS os agentes
   - Padroes e convencoes do projeto

2. **Templates de documentos** em `docs/templates/`
   - TODOS os documentos devem seguir os templates
   - Nao criar documentos sem consultar o template correspondente

3. **Documentacao existente do projeto**
   - Estrutura de fases, epicos e RFs
   - Especificacao funcional de referencia

---

## Estrutura de Documentacao de RFs

### Organizacao de Pastas

```
docs/arquitetura/fases/
├── Fase-1-Fundamentos/
│   ├── EPIC-001-Nome-Do-Epico/
│   │   ├── RF001-Nome-Do-Requisito/         <- Pasta do RF
│   │   │   ├── RF001.md                     <- Requisito Funcional
│   │   │   ├── UC-RF001.md                  <- Casos de Uso (TODOS)
│   │   │   ├── MD-RF001.md                  <- Modelo de Dados
│   │   │   ├── WF-RF001.md                  <- Wireframes (TODAS as telas)
│   │   │   ├── Testes/                      <- Pasta de Testes (NOVA ESTRUTURA)
│   │   │   │   ├── Backend/
│   │   │   │   │   ├── CN-RF001-Backend.md  <- Cenarios Backend
│   │   │   │   │   ├── TC-RF001-Backend.md  <- Test Cases Backend
│   │   │   │   │   └── MT-RF001-Backend.md  <- Massa Backend
│   │   │   │   ├── Frontend/
│   │   │   │   │   ├── CN-RF001-Frontend.md <- Cenarios Frontend
│   │   │   │   │   ├── TC-RF001-Frontend.md <- Test Cases Frontend
│   │   │   │   │   └── MT-RF001-Frontend.md <- Massa Frontend
│   │   │   │   └── E2E/
│   │   │   │       ├── CN-RF001-E2E.md      <- Cenarios E2E
│   │   │   │       ├── TC-RF001-E2E.md      <- Test Cases E2E
│   │   │   │       └── MT-RF001-E2E.md      <- Massa E2E
│   │   │   └── apoio/                       <- Pasta para outros documentos
│   │   │       ├── relatorios/
│   │   │       ├── evidencias/
│   │   │       ├── scripts/
│   │   │       └── outros/
│   │   │
│   │   ├── RF002-Outro-Requisito/
│   │   │   ├── RF002.md
│   │   │   ├── UC-RF002.md
│   │   │   ├── MD-RF002.md
│   │   │   ├── WF-RF002.md
│   │   │   ├── Testes/
│   │   │   │   ├── Backend/
│   │   │   │   ├── Frontend/
│   │   │   │   └── E2E/
│   │   │   └── apoio/
│   │   │
│   │   └── ...
│   │
│   └── EPIC-002-Outro-Epico/
│       └── ...
│
├── Fase-2-Core/
│   └── ...
│
└── Fase-3-Avancado/
    └── ...
```

---

## Arquivos Obrigatorios por RF

Cada pasta de RF **DEVE** conter os seguintes arquivos e pastas:

| # | Arquivo/Pasta | Descricao | Template |
|---|---------------|-----------|----------|
| 1 | `RF###.md` | Requisito Funcional | `docs/templates/TEMPLATE-RF.md` |
| 2 | `UC-RF###.md` | Casos de Uso (TODOS em um arquivo) | `docs/templates/TEMPLATE-UC.md` |
| 3 | `MD-RF###.md` | Modelo de Dados (DDL PostgreSQL) | `docs/templates/TEMPLATE-MD.md` |
| 4 | `WF-RF###.md` | Wireframes (TODAS as telas do UC) | `docs/templates/TEMPLATE-WF.md` |
| 5 | `Testes/` | Pasta de Testes Separados por Tipo | - |
| 6 | `apoio/` | Pasta para documentos auxiliares | - |

### Estrutura da Pasta Testes/

| Pasta | Arquivos | Descricao |
|-------|----------|-----------|
| `Backend/` | `CN-RF###-Backend.md`, `TC-RF###-Backend.md`, `MT-RF###-Backend.md` | Testes de API/Services |
| `Frontend/` | `CN-RF###-Frontend.md`, `TC-RF###-Frontend.md`, `MT-RF###-Frontend.md` | Testes de Componentes UI |
| `E2E/` | `CN-RF###-E2E.md`, `TC-RF###-E2E.md`, `MT-RF###-E2E.md` | Testes Ponta-a-Ponta |

### Regra da Pasta /apoio

**TODOS os outros documentos** que nao sejam os arquivos obrigatorios (RF, UC, MD, WF e pasta Testes/) devem ir na pasta `apoio/`:

```
RF001-Isolamento-Tenant/
├── RF001.md
├── UC-RF001.md
├── MD-RF001.md
├── WF-RF001.md
├── Testes/
│   ├── Backend/
│   ├── Frontend/
│   └── E2E/
└── apoio/
    ├── relatorios/
    │   ├── RELATORIO-ANALISE-2025-01-15.md
    │   └── RELATORIO-REVISAO-2025-01-20.md
    ├── evidencias/
    │   ├── screenshot-tela-login.png
    │   └── log-execucao.txt
    ├── scripts/
    │   ├── seed-dados-teste.sql
    │   └── limpar-dados.py
    └── outros/
        ├── notas-reuniao.md
        └── rascunho-ideias.md
```

---

## Nomenclatura Padrao

| Tipo | Formato | Exemplo |
|------|---------|---------|
| Pasta do RF | `RF###-Nome-Descritivo/` | `RF001-Isolamento-Tenant/` |
| Requisito Funcional | `RF###.md` | `RF001.md` |
| Casos de Uso | `UC-RF###.md` | `UC-RF001.md` |
| Modelo de Dados | `MD-RF###.md` | `MD-RF001.md` |
| Wireframes | `WF-RF###.md` | `WF-RF001.md` |
| Cenarios de Teste | `CN-RF###.md` | `CN-RF001.md` |
| Massa de Teste | `MT-RF###.md` | `MT-RF001.md` |
| Casos de Teste | `TC-RF###.md` | `TC-RF001.md` |

**Regras de Numeracao:**
- Use 3 digitos: `RF001`, `RF002`, ..., `RF999`
- SEM hifen entre RF e numero: `RF001` (NAO `RF-001`)
- Com hifen antes do nome: `RF001-Nome`

---

## Descricao Detalhada de Cada Documento

### 1. RF###.md - Requisito Funcional

**Proposito:** Documento principal que descreve O QUE deve ser implementado.

**Conteudo:**
- Resumo executivo
- Regras de negocio (RN01, RN02, ...)
- Referencias tecnicas
- Dependencias de outros RFs
- Criterios de aceitacao

**Template:** `docs/templates/TEMPLATE-RF.md`

---

### 2. UC-RF###.md - Casos de Uso

**Proposito:** Documento UNICO contendo TODOS os casos de uso do RF.

**Conteudo:**
- UC01 - Listar (se aplicavel)
- UC02 - Criar (se aplicavel)
- UC03 - Editar (se aplicavel)
- UC04 - Visualizar (se aplicavel)
- UC05 - Inativar/Excluir (se aplicavel)
- UCxx - Outros casos especificos

**Para cada UC incluir:**
- Atores
- Pre-condicoes
- Fluxo principal
- Fluxos alternativos (FA01, FA02, ...)
- Excecoes (EX01, EX02, ...)
- Pos-condicoes

**Template:** `docs/templates/TEMPLATE-UC.md`

---

### 3. MD-RF###.md - Modelo de Dados

**Proposito:** Definir estrutura de banco de dados para o RF.

**Conteudo:**
- Diagrama de entidades (texto ou mermaid)
- Tabelas com campos, tipos e restricoes
- Indices
- Constraints (FK, CHECK, UNIQUE)
- DDL pronto para execucao (PostgreSQL)

**Template:** `docs/templates/TEMPLATE-MD.md`

---

### 4. WF-RF###.md - Wireframes

**Proposito:** Documentar TODAS as telas da interface de usuario em formato ASCII/texto.

**Importante:** Um arquivo WF cobre TODAS as telas do seu UC correspondente.

**Framework:** Este projeto usa **Fuse React Admin Template**, que ja possui:
- Header fixo (toolbar superior)
- Sidebar fixo (menu lateral)
- Footer fixo (rodape)

**Os wireframes devem mostrar APENAS a area de conteudo central.**

**Conteudo:**
- Legenda de simbolos ASCII utilizados
- Wireframe de cada tela do UC
- Estados visuais (Loading, Empty State, Error)
- Modais e dialogs
- Toasts e notificacoes
- Componentes reutilizaveis
- Layouts responsivos (Desktop, Tablet, Mobile)
- Notas de acessibilidade

**Formato:**
```
WF01 - Tela de Listagem
┌─────────────────────────────────────┐
│  AREA DE CONTEUDO                   │
│  Breadcrumb: Home > Modulo          │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Filtros                     │   │
│  │  [Select ▼]  [🔍 Buscar]   │   │
│  └─────────────────────────────┘   │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Tabela de Dados             │   │
│  └─────────────────────────────┘   │
└─────────────────────────────────────┘
```

**Beneficios:**
- Versionavel no Git
- Rapida comunicacao visual
- Nao requer Figma
- Documentacao vive com codigo
- Facil de atualizar

**Template:** `docs/templates/TEMPLATE-WF.md`

---

### 5. Testes/ - Pasta de Testes por Tipo

**Proposito:** Separar os testes por responsabilidade (Backend, Frontend, E2E).

**Estrutura:**
```
Testes/
├── Backend/
│   ├── CN-RF###-Backend.md   <- Cenarios de Backend
│   ├── TC-RF###-Backend.md   <- Test Cases de Backend
│   └── MT-RF###-Backend.md   <- Massa de Backend
├── Frontend/
│   ├── CN-RF###-Frontend.md  <- Cenarios de Frontend
│   ├── TC-RF###-Frontend.md  <- Test Cases de Frontend
│   └── MT-RF###-Frontend.md  <- Massa de Frontend
└── E2E/
    ├── CN-RF###-E2E.md       <- Cenarios E2E
    ├── TC-RF###-E2E.md       <- Test Cases E2E
    └── MT-RF###-E2E.md       <- Massa E2E
```

---

## Separacao de Testes: Backend vs Frontend vs E2E

### Pergunta-Chave para Separar

> **"Quem e o responsavel por essa regra?"**

- Se a regra e sobre **dados e seguranca** -> **Backend**
- Se a regra e sobre **exibicao e comportamento visual** -> **Frontend**
- Se a regra e sobre o **fluxo completo funcionando junto** -> **E2E**

---

### Backend (API / Services / Domain)

**Foco:** Logica de negocio, calculos, integridade do banco de dados e seguranca.
**Principio:** Testa "o cerebro" do sistema sem se importar com a interface.

**O que testar no Backend:**

| Categoria | Exemplos |
|-----------|----------|
| **Validacoes de Regra de Negocio** | Tentar salvar registro com data futura (se proibido), calcular emolumentos baseados no valor da causa |
| **Autorizacao** | Verificar se usuario com perfil "Basico" e bloqueado ao acessar rota de "Admin" |
| **Tratamento de Dados** | Enviar CPF invalido e garantir que API retorna 400 Bad Request |
| **Banco de Dados** | Garantir que ao deletar registro "Pai", registros "Filhos" sao tratados (Cascade ou erro) |
| **Seguranca** | Tentativas de SQL Injection, Cross-Tenant Access, Token Manipulation |

**Caracteristicas do Teste Backend:**
- API recebe Request HTTP e retorna Response
- Banco de dados REAL (ou test container)
- SEM mock de banco
- Foco em regras de negocio e seguranca

---

### Frontend (Unitarios de Componente)

**Foco:** Interface, experiencia do usuario (UX) e como a tela reage as respostas da API.
**Principio:** API sempre MOCKADA. Nao testa se o servidor calcula certo, mas sim se a tela exibe o resultado corretamente.

**O que testar no Frontend:**

| Categoria | Exemplos |
|-----------|----------|
| **Estados Visuais** | Ao clicar em "Salvar", botao fica desabilitado e mostra loading? |
| **Tratamento de Erros** | Se API retornar erro, caixa de mensagem aparece em vermelho? |
| **Formatacao e Mascaras** | Ao digitar CPF, pontos e tracos aparecem automaticamente? |
| **Validacao Visual** | Campo de data impede digitacao de texto? |
| **Logica de Exibicao** | Se usuario seleciona "Pessoa Juridica", campo CNPJ aparece e CPF some? |
| **Acessibilidade** | Navegacao por teclado funciona? ARIA attributes corretos? |

**Caracteristicas do Teste Frontend:**
- API SEMPRE mockada (MSW, Jest mocks)
- Testa REACAO da UI a diferentes respostas
- Frameworks: Jest + React Testing Library
- Foco em comportamento visual e UX

---

### E2E (Ponta a Ponta)

**Foco:** O "Caminho Feliz" (Happy Path) e fluxos criticos.
**Principio:** Testar se as pecas se encaixam. Integracao REAL entre Frontend + Backend + Banco.

**O que testar no E2E:**

| Categoria | Exemplos |
|-----------|----------|
| **Fluxos Principais** | Usuario faz login, navega ate formulario, preenche, salva e ve mensagem de sucesso |
| **Integracao Real** | Token de autenticacao gerado no Login permite acesso as telas seguintes |
| **Isolamento Multi-Tenant** | Usuario do Tenant A nao consegue ver dados do Tenant B |
| **Persistencia** | Dados criados via UI estao no banco com tenant_id correto |

**Caracteristicas do Teste E2E:**
- Ambiente REAL (staging/test)
- SEM mocks
- Frameworks: Cypress, Playwright
- Foco em fluxos criticos e integracao

---

### Tabela Resumo: O Que Vai em Cada Tipo

| Aspecto | Backend | Frontend | E2E |
|---------|---------|----------|-----|
| **Regras de Negocio** | X | | |
| **Calculos** | X | | |
| **Validacao de Dados** | X | | |
| **Seguranca (Auth/Authz)** | X | | |
| **SQL Injection** | X | | |
| **Estados de Loading** | | X | |
| **Mascaras de Input** | | X | |
| **Mensagens de Erro (UI)** | | X | |
| **Acessibilidade** | | X | |
| **Fluxo Completo** | | | X |
| **Integracao Real** | | | X |
| **Happy Path** | | | X |

---

### Exemplo Pratico: Formulario de Cadastro

**Cenario:** Cadastro de Livro com validacao de numero unico

| Teste | Tipo | Justificativa |
|-------|------|---------------|
| Numero duplicado retorna erro 409 | Backend | Regra de negocio no banco |
| Campo numero aceita apenas numeros | Frontend | Mascara de input |
| Botao fica desabilitado durante salvamento | Frontend | Estado visual |
| Mensagem "Livro ja existe" aparece em vermelho | Frontend | Tratamento de erro da API |
| Usuario cria livro e ve na listagem | E2E | Fluxo completo |
| Usuario nao ve livros de outro cartorio | E2E | Isolamento multi-tenant |

---

### 5.1 CN-RF###-Backend.md - Cenarios de Teste Backend

**Proposito:** Listar cenarios de teste para API/Services.

**Categorias de cenarios:**
- **Positivos:** Fluxos que devem funcionar
- **Negativos:** Validacoes, erros esperados
- **Borda:** Limites, valores extremos
- **Seguranca:** SQL Injection, Cross-Tenant, Token Manipulation
- **Performance:** Tempo de resposta da API

**Template:** `docs/templates/TEMPLATE-CN.md`

---

### 5.2 CN-RF###-Frontend.md - Cenarios de Teste Frontend

**Proposito:** Listar cenarios de teste para componentes UI.

**Categorias de cenarios:**
- **Estados Visuais:** Loading, disabled, error states
- **Mascaras e Formatacao:** CPF, CNPJ, datas
- **Logica de Exibicao:** Campos condicionais
- **Acessibilidade:** Navegacao por teclado, ARIA
- **Responsividade:** Mobile, tablet, desktop

**Template:** `docs/templates/TEMPLATE-CN.md`

---

### 5.3 CN-RF###-E2E.md - Cenarios de Teste E2E

**Proposito:** Listar cenarios de teste de ponta a ponta.

**Categorias de cenarios:**
- **Happy Path:** Fluxos principais
- **Fluxos Criticos:** Autenticacao, renovacao de token
- **Integracao:** Frontend + Backend + Banco
- **Seguranca E2E:** Cross-tenant via URL

**Template:** `docs/templates/TEMPLATE-CN.md`

---

### 6. MT-RF###-*.md - Massa de Teste

**Proposito:** Definir os dados necessarios para executar os testes.

**Backend:** Dados reais no banco (SQL seeds)
**Frontend:** Mocks de API (MSW handlers)
**E2E:** Dados reais em ambiente staging

**Template:** `docs/templates/TEMPLATE-MT.md`

---

### 7. TC-RF###-*.md - Casos de Teste (Test Cases)

**Proposito:** Casos de teste EXECUTAVEIS baseados nos cenarios (CN) e massa (MT).

**Conteudo:**
- Casos de teste detalhados passo-a-passo
- Referencia ao cenario (CN##)
- Referencia a massa de teste (MT##)
- Passos de execucao numerados
- Resultado esperado em cada passo
- Criterios de aprovacao/reprovacao
- Codigo de teste (quando aplicavel)

**Template:** `docs/templates/TEMPLATE-TC.md`

---

## Fluxo de Criacao de Documentos

### Ordem Obrigatoria

```
1. RF###.md          <- Primeiro: O QUE fazer
   |
   v
2. UC-RF###.md       <- Segundo: COMO o usuario interage
   |
   v
3. MD-RF###.md       <- Terceiro: COMO armazenar dados
   |
   v
4. WF-RF###.md       <- Quarto: COMO visualizar as telas
   |
   v
5. CN-RF###.md       <- Quinto: QUAIS cenarios testar
   |
   v
6. MT-RF###.md       <- Sexto: QUAIS dados usar nos testes
   |
   v
7. TC-RF###.md       <- Setimo: COMO executar os testes
```

### Dependencias entre Documentos

```
RF###.md
    |
    +---> UC-RF###.md (baseado nas funcionalidades do RF)
    |         |
    |         +---> WF-RF###.md (baseado nas telas dos UCs)
    |         |
    |         +---> CN-RF###.md (baseado nos fluxos dos UCs)
    |                   |
    |                   +---> MT-RF###.md (baseado nos cenarios)
    |                   |         |
    |                   |         +---> TC-RF###.md (combina CN + MT)
    |                   |
    +---> MD-RF###.md (baseado nas entidades do RF)
```

---

## Processo Completo de Criacao de RF

### FASE 1: Analise (15%)

```
1. Ler CLAUDE.md do projeto
2. Ler especificacao funcional de referencia
3. Identificar dependencias com outros RFs
4. Analisar codigo existente (se houver)
```

### FASE 2: Requisito Funcional (20%)

```
1. Criar pasta RF###-Nome/
2. Copiar template de docs/templates/TEMPLATE-RF.md
3. Preencher todas as secoes
4. Listar regras de negocio (RN01, RN02, ...)
5. Definir criterios de aceitacao
```

### FASE 3: Casos de Uso (20%)

```
1. Copiar template de docs/templates/TEMPLATE-UC.md
2. Identificar todos os UCs necessarios
3. Documentar fluxo principal de cada UC
4. Documentar fluxos alternativos
5. Documentar excecoes
```

### FASE 4: Modelo de Dados (15%)

```
1. Copiar template de docs/templates/TEMPLATE-MD.md
2. Definir entidades e campos
3. Definir relacionamentos
4. Criar DDL PostgreSQL completo
5. Definir indices e constraints
```

### FASE 4.5: Wireframes (10%)

```
1. Copiar template de docs/templates/TEMPLATE-WF.md
2. Identificar TODAS as telas do UC
3. Desenhar wireframes ASCII de cada tela
4. Documentar estados visuais (Loading, Empty, Error)
5. Documentar modais e dialogs
6. Adicionar notas de acessibilidade
7. LEMBRAR: Apenas area de conteudo (Fuse tem header/sidebar fixos)
```

### FASE 5: Cenarios de Teste (10%)

```
1. Copiar template de docs/templates/TEMPLATE-CN.md
2. Criar cenarios positivos (caminho feliz)
3. Criar cenarios negativos (validacoes)
4. Criar cenarios de borda (limites)
5. Criar cenarios de seguranca
6. Criar cenarios de integracao
```

### FASE 6: Massa de Teste (10%)

```
1. Copiar template de docs/templates/TEMPLATE-MT.md
2. Definir dados para cada tipo de cenario
3. Criar tabelas com dados de exemplo
4. Referenciar cenarios que usam cada dado
```

### FASE 7: Casos de Teste (10%)

```
1. Copiar template de docs/templates/TEMPLATE-TC.md
2. Criar TCs baseados nos CNs
3. Referenciar massa de teste (MT)
4. Detalhar passos de execucao
5. Definir criterios de aprovacao
```

---

## Checklist de Qualidade

### Estrutura de Arquivos
- [ ] Pasta RF###-Nome/ criada corretamente
- [ ] RF###.md presente (baseado no template)
- [ ] UC-RF###.md presente (baseado no template)
- [ ] MD-RF###.md presente (baseado no template)
- [ ] WF-RF###.md presente (baseado no template)
- [ ] Pasta Testes/ criada com Backend/, Frontend/, E2E/
- [ ] CN-RF###-Backend.md presente
- [ ] CN-RF###-Frontend.md presente
- [ ] CN-RF###-E2E.md presente
- [ ] MT-RF###-Backend.md presente
- [ ] MT-RF###-Frontend.md presente
- [ ] MT-RF###-E2E.md presente
- [ ] TC-RF###-Backend.md presente
- [ ] TC-RF###-Frontend.md presente
- [ ] TC-RF###-E2E.md presente
- [ ] Pasta apoio/ criada

### Conteudo do RF###.md
- [ ] Resumo executivo claro e especifico
- [ ] Regras de negocio numeradas (RN01, RN02, ...)
- [ ] Referencias tecnicas identificadas
- [ ] Dependencias de outros RFs listadas
- [ ] Criterios de aceitacao definidos

### Conteudo do UC-RF###.md
- [ ] TODOS os UCs em um unico arquivo
- [ ] Fluxos principais documentados
- [ ] Fluxos alternativos cobertos
- [ ] Excecoes tratadas
- [ ] Pre e pos-condicoes definidas

### Conteudo do MD-RF###.md
- [ ] Todas as entidades documentadas
- [ ] Campos com tipos PostgreSQL corretos
- [ ] Relacionamentos definidos
- [ ] DDL pronto para execucao
- [ ] Indices e constraints definidos

### Conteudo do WF-RF###.md
- [ ] TODAS as telas do UC documentadas
- [ ] Wireframes ASCII claros e legíveis
- [ ] Estados visuais documentados (Loading, Empty, Error)
- [ ] Modais e dialogs incluidos
- [ ] Apenas area de conteudo (sem header/sidebar do Fuse)
- [ ] Notas de acessibilidade incluidas
- [ ] Layouts responsivos documentados (se aplicavel)

### Conteudo do CN-RF###.md
- [ ] Cenarios positivos (caminho feliz)
- [ ] Cenarios negativos (validacoes)
- [ ] Cenarios de borda (limites)
- [ ] Cenarios de seguranca (auth/authz/multi-tenant)
- [ ] Cenarios de integracao

### Conteudo do MT-RF###.md
- [ ] Dados para todos os tipos de cenario
- [ ] Referencias aos cenarios que usam cada dado
- [ ] Formato adequado (tabelas, JSON, CSV)

### Conteudo do TC-RF###.md
- [ ] TCs baseados nos cenarios (CN)
- [ ] Referencias a massa de teste (MT)
- [ ] Passos detalhados e numerados
- [ ] Resultados esperados claros
- [ ] Criterios de aprovacao definidos

---

## Erros Comuns a Evitar

### NAO FAZER:

1. **Criar arquivo fora da pasta do RF**
   - Errado: `EPIC-001/RF001.md`
   - Correto: `EPIC-001/RF001-Nome/RF001.md`

2. **Usar hifen entre RF e numero**
   - Errado: `RF-001`, `RF-001.md`
   - Correto: `RF001`, `RF001.md`

3. **Criar UCs em arquivos separados**
   - Errado: `UC01.md`, `UC02.md`, `UC03.md`
   - Correto: `UC-RF001.md` (tudo em um arquivo)

4. **Colocar relatorios na raiz do RF**
   - Errado: `RF001-Nome/RELATORIO-ANALISE.md`
   - Correto: `RF001-Nome/apoio/relatorios/RELATORIO-ANALISE.md`

5. **Criar documentos sem usar templates**
   - Errado: Criar documento do zero
   - Correto: Copiar de `docs/templates/` e preencher

6. **DDL para banco errado**
   - Errado: Sintaxe SQLite ou SQL Server
   - Correto: Sintaxe PostgreSQL

7. **Esquecer cenarios de seguranca**
   - Sempre incluir: autenticacao, autorizacao, multi-tenancy

8. **TC sem referencia a CN e MT**
   - Todo TC deve referenciar o cenario (CN##) e massa (MT##)

---

## Templates Disponiveis

Todos os templates estao em: `docs/templates/`

| Template | Descricao |
|----------|-----------|
| `TEMPLATE-RF.md` | Requisito Funcional |
| `TEMPLATE-UC.md` | Casos de Uso |
| `TEMPLATE-MD.md` | Modelo de Dados |
| `TEMPLATE-WF.md` | Wireframes ASCII |
| `TEMPLATE-CN.md` | Cenarios de Teste |
| `TEMPLATE-MT.md` | Massa de Teste |
| `TEMPLATE-TC.md` | Casos de Teste |

**REGRA:** Sempre copiar o template e preencher. Nunca criar documento do zero.

---

## Exemplo Completo de Estrutura

```
docs/arquitetura/fases/Fase-1-Fundamentos/
└── EPIC-001-Infraestrutura-MultiTenant/
    └── RF001-Isolamento-Tenant/
        ├── RF001.md              <- Requisito: Isolamento de dados por tenant
        ├── UC-RF001.md           <- UCs: Criar tenant, Listar tenants, etc.
        ├── MD-RF001.md           <- Tabelas: tenants, tenant_configs
        ├── WF-RF001.md           <- Wireframes: Telas de CRUD de tenants
        ├── Testes/
        │   ├── Backend/
        │   │   ├── CN-RF001-Backend.md   <- Cenarios Backend
        │   │   ├── MT-RF001-Backend.md   <- Massa Backend
        │   │   └── TC-RF001-Backend.md   <- Test Cases Backend
        │   ├── Frontend/
        │   │   ├── CN-RF001-Frontend.md  <- Cenarios Frontend
        │   │   ├── MT-RF001-Frontend.md  <- Massa Frontend
        │   │   └── TC-RF001-Frontend.md  <- Test Cases Frontend
        │   └── E2E/
        │       ├── CN-RF001-E2E.md       <- Cenarios E2E
        │       ├── MT-RF001-E2E.md       <- Massa E2E
        │       └── TC-RF001-E2E.md       <- Test Cases E2E
        │
        └── apoio/
            ├── relatorios/
            │   └── RELATORIO-ANALISE-MULTITENANCY.md
            ├── evidencias/
            ├── scripts/
            │   └── seed-tenants-teste.sql
            └── outros/
                └── referencias-artigos.md
```

---

## Quando Pedir Ajuda

**Voce deve consultar o usuario quando:**

1. **Ambiguidades nas regras de negocio**
2. **Decisoes arquiteturais importantes**
3. **Dependencias nao claras entre RFs**
4. **Falta de informacao sobre o dominio**
5. **Template nao existe para o tipo de documento**

**Nao invente informacoes. Se nao souber, pergunte.**

---

## Documentos Relacionados

- **docs/templates/** - Templates obrigatorios
- **GUIA-DEVELOPER.md** - Para entender implementacao
- **GUIA-TESTER.md** - Para entender execucao de testes
- **GUIA-BD.md** - Para entender banco de dados

---

**ULTIMA ATUALIZACAO:** 2025-12-01
**VERSAO:** 4.1

## Historico de Versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 4.1 | 2025-12-01 | Adicao de WF-RF###.md (Wireframes) como documento obrigatorio. Wireframes em ASCII para todas as telas do UC, usando apenas area de conteudo (Fuse tem header/sidebar fixos). |
| 4.0 | 2025-12-01 | Separacao de testes por tipo (Backend, Frontend, E2E). Estrutura de pasta Testes/ com 9 arquivos (CN, TC, MT para cada tipo). |
