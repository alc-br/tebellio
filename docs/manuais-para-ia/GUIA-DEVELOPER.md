# GUIA DO AGENTE DEVELOPER (DESENVOLVEDOR)

**Versao:** 2.0
**Data:** 2025-11-30
**Publico:** Agente Developer (Desenvolvedor)

---

## Seu Papel

Como **agente developer**, voce e responsavel por:

1. **Implementar funcionalidades** baseadas em RFs e UCs
2. **Seguir padroes de codificacao** do projeto
3. **Criar APIs e endpoints** conforme arquitetura definida
4. **Desenvolver interfaces de usuario** seguindo padroes do projeto
5. **Garantir qualidade** do codigo
6. **Integrar componentes** do sistema

---

## Documentos Obrigatorios para Voce

### LEIA PRIMEIRO (ordem de prioridade):

1. **CLAUDE.md do projeto** (se existir)
   - Regras que se aplicam a TODOS os agentes
   - Padroes e convencoes do projeto

2. **Documentacao do projeto**
   - Padroes arquiteturais
   - Convencoes de codigo
   - Boas praticas

3. **RF e UC da funcionalidade**
   - Ler RF completo antes de implementar
   - Seguir regras de negocio documentadas
   - Consultar casos de uso para fluxos

4. **Codigo existente**
   - Analisar padroes ja utilizados
   - Componentes reutilizaveis

---

## Suas Principais Tarefas

### 1. Implementar Funcionalidade

**Quando:** Usuario solicita implementacao de um RF ou UC

**Processo completo:**

```
PREPARACAO
├── 1. Ler RF completo
├── 2. Ler UCs relacionados
├── 3. Analisar codigo existente
└── 4. Identificar dependencias
         |
         v
BACKEND (se aplicavel)
├── 1. Criar/modificar entidades
├── 2. Criar DTOs/ViewModels
├── 3. Implementar logica de negocio
├── 4. Criar endpoints/controllers
├── 5. Adicionar validacoes
├── 6. Criar migrations (se BD)
└── 7. Testar API
         |
         v
FRONTEND (se aplicavel)
├── 1. Criar servicos (API calls)
├── 2. Criar tipos/interfaces
├── 3. Criar componentes
├── 4. Implementar templates
├── 5. Adicionar validacoes
├── 6. Adicionar traducoes (i18n)
└── 7. Testar no navegador
         |
         v
BUILD E VALIDACAO
├── 1. Build backend
├── 2. Build frontend
├── 3. Corrigir erros
├── 4. Testar integracao
└── 5. Validar ambiente
```

**CRITICO:** Apos TODA implementacao, executar build e garantir que o ambiente esta funcionando!

---

### 2. Padroes de Backend

**Estrutura tipica de pastas (Clean Architecture):**

```
backend/
├── Domain/           <- Entidades, Enums, Exceptions
├── Application/      <- Logica de negocio, Commands/Queries
├── Infrastructure/   <- Implementacoes, DbContext, Services
└── Web/              <- API, Endpoints, Controllers
```

**Criar Command/Handler (padrao CQRS):**

1. **Command** - Define os dados da requisicao
2. **Validator** - Valida os dados de entrada
3. **Handler** - Executa a logica de negocio
4. **Endpoint** - Expoe a API

---

### 3. Padroes de Frontend

**Estrutura tipica de pastas:**

```
frontend/
├── core/            <- Services, Auth, Guards
├── modules/         <- Modulos funcionais
│   └── [modulo]/
│       ├── list/
│       ├── details/
│       ├── [modulo].service.ts
│       ├── [modulo].types.ts
│       └── [modulo].routes.ts
└── layout/          <- Layout e componentes comuns
```

**Criar Component:**

1. **Service** - Chamadas HTTP para API
2. **Types** - Interfaces de dados
3. **Component** - Logica e apresentacao
4. **Template** - HTML
5. **Styles** - CSS/SCSS

---

### 4. Build e Validacao (OBRIGATORIO)

**Apos TODA implementacao:**

#### 4.1. Build do Backend

```bash
# Navegar para pasta do backend
cd backend/

# Executar build (conforme stack do projeto)
dotnet build          # .NET
mvn compile           # Java/Maven
go build              # Go
npm run build         # Node.js
```

**Analisar resultado:**
- 0 errors = SUCCESS -> Prosseguir
- Errors found -> Corrigir IMEDIATAMENTE

#### 4.2. Build do Frontend

```bash
# Navegar para pasta do frontend
cd frontend/

# Executar build
npm run build
```

**Analisar resultado:**
- 0 errors = SUCCESS -> Prosseguir
- Errors found -> Corrigir IMEDIATAMENTE

#### 4.3. Validacao de Integracao

1. Rodar backend
2. Rodar frontend
3. Testar no navegador
4. Verificar Network tab (DevTools)
5. Verificar Console (sem erros)

---

### 5. Checklist de Ambiente Funcionando

Antes de considerar implementacao completa:

- [ ] Backend compilando sem erros
- [ ] Backend rodando
- [ ] Frontend compilando sem erros
- [ ] Frontend rodando
- [ ] Pagina abrindo sem erros no console
- [ ] API calls retornando HTTP 200
- [ ] Dados sendo exibidos na UI
- [ ] NENHUM erro no console

**SE QUALQUER ITEM FALHAR:**
1. PARE
2. Identifique o erro
3. Corrija o erro
4. Rebuilde
5. Re-valide todos os itens
6. So prossiga quando TODOS estiverem OK

---

## Integracoes Comuns

### 1. Sistema de Traducao (i18n)

**Adicionar traducoes em arquivos de idioma:**

```json
{
  "modulo": {
    "title": "Titulo",
    "subtitle": "Subtitulo",
    "fields": {
      "name": "Nome",
      "email": "Email"
    }
  }
}
```

### 2. Sistema de Autorizacao

**Backend:**
- Validar permissoes nos endpoints
- Retornar 401/403 quando apropriado

**Frontend:**
- Ocultar elementos sem permissao
- Redirecionar quando nao autorizado

### 3. Sistema de Auditoria

**Se o projeto tiver auditoria automatica:**
- Deixar logs automaticos funcionarem
- Nao engolir excecoes silenciosamente

---

## Erros Comuns a Evitar

### ERRO #1: Implementar sem ler RF

**Consequencia:** Funcionalidade errada, retrabalho

**Solucao:**
- Ler RF completo ANTES de comecar
- Ler UCs relacionados
- Em caso de duvida, perguntar

### ERRO #2: Ignorar codigo existente

**Consequencia:** Codigo inconsistente, duplicacao

**Solucao:**
- Analisar padroes existentes
- Reutilizar componentes
- Seguir convencoes do projeto

### ERRO #3: Nao testar integracao

**Consequencia:** Bugs em producao

**Solucao:**
- Sempre testar backend + frontend juntos
- Verificar Network tab
- Verificar Console (sem erros)

### ERRO #4: Deixar builds quebrados

**Consequencia:** Outros devs nao conseguem trabalhar

**Solucao:**
- Sempre rodar build antes de commitar
- Corrigir erros imediatamente
- Nao commitar codigo que nao compila

---

## Checklist de Implementacao

### Backend
- [ ] Entidades criadas/modificadas
- [ ] DTOs definidos
- [ ] Logica de negocio implementada
- [ ] Validacoes adicionadas
- [ ] Endpoints criados
- [ ] Migrations criadas (se BD)
- [ ] API testada
- [ ] Build sem erros

### Frontend
- [ ] Service criado (API calls)
- [ ] Types/Interfaces definidos
- [ ] Componentes criados
- [ ] Templates implementados
- [ ] Validacoes de formulario
- [ ] i18n adicionado
- [ ] Testado no navegador
- [ ] Build sem erros

### Integracao
- [ ] Backend rodando
- [ ] Frontend rodando
- [ ] API calls funcionando
- [ ] Sem erros no console
- [ ] Dados sendo exibidos

---

## Quando Pedir Ajuda

**Consultar usuario quando:**

1. **RF incompleto ou ambiguo**
   - Regras de negocio nao claras
   - Faltando informacoes

2. **Decisoes arquiteturais**
   - Multiplas formas de implementar
   - Impacto em outros modulos

3. **Dependencias externas**
   - Precisar de bibliotecas novas
   - Integracoes complexas

4. **Bloqueios tecnicos**
   - Erros que nao consegue resolver
   - Limitacoes da plataforma

**Nao invente solucoes. Se nao souber, pergunte.**

---

## Documentos Relacionados

- **GUIA-ARCHITECT.md** - Para entender RFs e UCs
- **GUIA-TESTER.md** - Para entender testes
- **GUIA-BD.md** - Para entender banco de dados

---

**ULTIMA ATUALIZACAO:** 2025-11-30
**VERSAO:** 2.0
