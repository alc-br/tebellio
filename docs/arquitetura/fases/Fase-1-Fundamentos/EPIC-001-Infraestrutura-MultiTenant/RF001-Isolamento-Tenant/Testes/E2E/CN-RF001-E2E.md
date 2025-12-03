# Cenarios de Teste E2E - RF001

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF001 - Isolamento de Tenant
**UC Relacionado:** UC-RF001
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos Criticos | 4 | CN-E2E-06 a CN-E2E-09 |
| Integracao Real | 3 | CN-E2E-10 a CN-E2E-12 |
| Seguranca E2E | 3 | CN-E2E-13 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Login completo e acesso ao dashboard

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Ambiente de teste configurado
  - Usuario admin@cartorio-a.com.br cadastrado e ativo
  - Tenant ativo
- **Fluxo:**
  1. Acessar pagina de login (/login)
  2. Preencher email
  3. Preencher senha
  4. Clicar em "Entrar"
  5. Aguardar redirecionamento para dashboard
- **Resultado Esperado:**
  - Usuario autenticado com sucesso
  - Token JWT gerado e armazenado
  - Dashboard carregado com dados do tenant correto
  - Nome do cartorio visivel no header
  - Menu lateral com opcoes de acordo com roles

---

### CN-E2E-02 - Login com "Lembrar-me" e persistencia de sessao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 - FA01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario valido
- **Fluxo:**
  1. Acessar pagina de login
  2. Preencher credenciais
  3. Marcar checkbox "Lembrar-me"
  4. Clicar em "Entrar"
  5. Fechar navegador
  6. Reabrir navegador e acessar aplicacao
- **Resultado Esperado:**
  - Usuario permanece logado apos reabrir navegador
  - Token com validade estendida (7 dias)
  - Nao precisa fazer login novamente

---

### CN-E2E-03 - Criar livro e verificar isolamento de tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario logado no Tenant A
- **Fluxo:**
  1. Navegar para menu "Livros"
  2. Clicar em "Novo Livro"
  3. Preencher formulario (numero, tipo, competencia)
  4. Clicar em "Salvar"
  5. Verificar listagem de livros
- **Resultado Esperado:**
  - Livro criado com sucesso
  - Livro aparece na listagem do Tenant A
  - Livro possui tenant_id do usuario (verificar via API/DB)
  - Nenhum campo para selecionar tenant no formulario

---

### CN-E2E-04 - Listagem de livros filtra por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Livros existem no Tenant A (5) e Tenant B (3)
- **Fluxo:**
  1. Navegar para menu "Livros"
  2. Verificar listagem carregada
  3. Contar quantidade de livros
  4. Verificar se todos pertencem ao tenant do usuario
- **Resultado Esperado:**
  - Apenas 5 livros listados (do Tenant A)
  - Nenhum livro do Tenant B aparece
  - Filtro de tenant aplicado automaticamente

---

### CN-E2E-05 - Logout e limpeza de sessao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario logado
- **Fluxo:**
  1. Clicar no menu de usuario
  2. Clicar em "Sair"
  3. Confirmar logout (se houver modal)
  4. Tentar acessar pagina protegida
- **Resultado Esperado:**
  - Usuario redirecionado para login
  - Token removido do storage
  - Acesso a rotas protegidas bloqueado
  - Mensagem de sessao encerrada (opcional)

---

## Fluxos Criticos

### CN-E2E-06 - Renovacao automatica de token (Refresh Token)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s (com delay) |

- **Pre-condicao:**
  - Usuario logado
  - Token configurado para expirar em tempo curto (teste)
- **Fluxo:**
  1. Fazer login
  2. Aguardar token expirar
  3. Fazer nova requisicao (navegar)
  4. Verificar se refresh token foi usado
- **Resultado Esperado:**
  - Novo access token gerado automaticamente
  - Usuario permanece logado
  - Navegacao continua sem interrupcao
  - Nenhum modal de sessao expirada

---

### CN-E2E-07 - Tratamento de tenant suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario do tenant suspenso (admin@cartorio-suspenso.com.br)
- **Fluxo:**
  1. Acessar pagina de login
  2. Preencher credenciais do usuario de tenant suspenso
  3. Clicar em "Entrar"
- **Resultado Esperado:**
  - Mensagem "Cartorio suspenso. Entre em contato com o suporte."
  - Modal ou alerta especial
  - Informacoes de contato visiveis
  - Usuario NAO consegue fazer login

---

### CN-E2E-08 - Expiracao de sessao durante uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario logado
  - Token expirado (ou invalidado no backend)
- **Fluxo:**
  1. Simular expiracao de token
  2. Tentar navegar para outra pagina
  3. Verificar comportamento
- **Resultado Esperado:**
  - Modal "Sua sessao expirou" aparece
  - Botao "Fazer login novamente"
  - Ao clicar, redireciona para login
  - Dados nao salvos (formularios) sao alertados

---

### CN-E2E-09 - Tratamento de erro de rede

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario na pagina de login
- **Fluxo:**
  1. Desabilitar rede (Network offline)
  2. Tentar fazer login
  3. Verificar mensagem de erro
  4. Reabilitar rede
  5. Tentar novamente
- **Resultado Esperado:**
  - Mensagem "Sem conexao com a internet"
  - Formulario permanece preenchido
  - Ao reconectar, login funciona normalmente

---

## Integracao Real

### CN-E2E-10 - Token JWT funciona em toda a aplicacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario logado
- **Fluxo:**
  1. Fazer login
  2. Navegar para diferentes paginas (Dashboard, Livros, Atos, Configuracoes)
  3. Em cada pagina, verificar se dados carregam
  4. Verificar se header Authorization e enviado em todas as requisicoes
- **Resultado Esperado:**
  - Todas as requisicoes autenticadas
  - Header "Authorization: Bearer {token}" presente
  - Dados carregados em todas as paginas
  - Nenhum erro 401 durante navegacao

---

### CN-E2E-11 - Tenant_id aplicado em todas as operacoes CRUD

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Acesso ao banco de dados para verificacao
- **Fluxo:**
  1. CRIAR: Criar novo livro via UI
  2. LISTAR: Verificar listagem de livros
  3. LER: Abrir detalhes do livro criado
  4. ATUALIZAR: Editar o livro
  5. DELETAR: Excluir o livro
  6. Verificar tenant_id em cada operacao (via DB ou logs)
- **Resultado Esperado:**
  - CREATE: Livro criado com tenant_id do usuario
  - READ: Apenas livros do tenant retornados
  - UPDATE: Apenas livros do tenant podem ser editados
  - DELETE: Apenas livros do tenant podem ser excluidos
  - Todas as queries incluem filtro WHERE tenant_id = X

---

### CN-E2E-12 - Health check e disponibilidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 5s |

- **Pre-condicao:**
  - Aplicacao rodando
- **Fluxo:**
  1. Acessar /health (sem autenticacao)
  2. Verificar resposta
- **Resultado Esperado:**
  - HTTP 200 OK
  - JSON com status "healthy"
  - Nenhum token necessario
  - Tempo de resposta < 500ms

---

## Seguranca E2E

### CN-E2E-13 - Bloqueio de acesso cross-tenant via URL

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - ID de livro do Tenant B conhecido
- **Fluxo:**
  1. Fazer login como usuario do Tenant A
  2. Tentar acessar URL direta: /livros/{id-livro-tenant-b}
  3. Verificar resposta
- **Resultado Esperado:**
  - Pagina de erro 404 ou "Recurso nao encontrado"
  - Nenhum dado do Tenant B exibido
  - Log de seguranca registrado no backend
  - Nao revelar que o recurso existe em outro tenant

---

### CN-E2E-14 - Manipulacao de localStorage bloqueada

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - DevTools aberto
- **Fluxo:**
  1. Fazer login como usuario do Tenant A
  2. Abrir DevTools > Application > LocalStorage
  3. Tentar modificar token JWT (alterar tenant_id no payload)
  4. Fazer nova requisicao
- **Resultado Esperado:**
  - Requisicao falha com 401 (assinatura invalida)
  - Token manipulado rejeitado
  - Usuario forcado a fazer login novamente
  - Log de seguranca CRITICO registrado

---

### CN-E2E-15 - Dois usuarios de tenants diferentes simultaneos

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Dois navegadores ou abas em modo incognito
  - Usuario do Tenant A
  - Usuario do Tenant B
- **Fluxo:**
  1. Login do Usuario A no Navegador 1
  2. Login do Usuario B no Navegador 2
  3. Usuario A lista livros
  4. Usuario B lista livros
  5. Comparar resultados
- **Resultado Esperado:**
  - Usuario A ve apenas livros do Tenant A
  - Usuario B ve apenas livros do Tenant B
  - Nenhum vazamento de dados entre as sessoes
  - Cada sessao totalmente isolada

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01, UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-03 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-04 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-05 | UC01 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-06 | UC01 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-07 | UC01 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-08 | UC02 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-09 | UC01 | Fluxo Critico | Media | Cypress/Playwright |
| CN-E2E-10 | UC02 | Integracao | Critica | Cypress/Playwright |
| CN-E2E-11 | UC02 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-12 | UC04 | Integracao | Alta | Cypress/Playwright |
| CN-E2E-13 | UC03 | Seguranca | Critica | Cypress/Playwright |
| CN-E2E-14 | UC03 | Seguranca | Critica | Cypress/Playwright |
| CN-E2E-15 | UC02, UC03 | Seguranca | Alta | Cypress (multi-session) |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-001.1: Token DEVE conter tenant_id | CN-E2E-01, CN-E2E-10 |
| RN-001.2: Tentativa cross-tenant gera log | CN-E2E-13, CN-E2E-14 |
| RN-001.3: Whitelist sem autenticacao | CN-E2E-12 |
| RN-001.1: Toda query filtra por tenant_id | CN-E2E-03, CN-E2E-04, CN-E2E-11 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
