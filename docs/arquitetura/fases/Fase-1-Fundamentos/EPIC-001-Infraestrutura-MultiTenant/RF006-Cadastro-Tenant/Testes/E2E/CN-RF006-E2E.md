# Cenarios de Teste E2E - RF006

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF006 - Cadastro de Tenant
**UC Relacionado:** UC-RF006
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

### CN-E2E-01 - Super Admin lista tenants cadastrados

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Super Admin logado
  - Pelo menos 3 tenants cadastrados no banco
- **Fluxo:**
  1. Acessar menu "Cartorios"
  2. Aguardar carregamento da listagem
  3. Verificar exibicao da tabela
  4. Verificar colunas: CNS, Razao Social, CNPJ, Plano, Status, Data Cadastro
  5. Verificar paginacao visivel
- **Resultado Esperado:**
  - Tabela carregada com todos os tenants
  - CNPJ formatado (XX.XXX.XXX/XXXX-XX)
  - Status com badges coloridos
  - Botoes de acao visiveis em cada linha
  - Filtros habilitados

---

### CN-E2E-02 - Super Admin cria novo tenant completo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Super Admin logado
  - CNPJ e CNS unicos disponiveis
- **Fluxo:**
  1. Clicar em "Novo Cartorio"
  2. Preencher CNPJ: 12.345.678/0001-01
  3. Aguardar validacao do CNPJ
  4. Preencher Razao Social: "Cartorio E2E Test"
  5. Preencher CNS: "CNS-E2E-001"
  6. Preencher Email: "admin@cartorioe2e.com.br"
  7. Preencher CEP: 01310-100
  8. Aguardar preenchimento automatico do endereco
  9. Preencher Numero: 1000
  10. Selecionar Plano: Professional
  11. Verificar exibicao dos limites do plano
  12. Clicar em "Salvar"
  13. Aguardar mensagem de sucesso
- **Resultado Esperado:**
  - Tenant criado no banco com status=PENDING
  - Email de ativacao enviado
  - Toast de sucesso exibido
  - Redirecionamento para listagem
  - Tenant aparece na lista com status "Pendente"
  - Limites aplicados: max_storage=500GB, max_users=20

---

### CN-E2E-03 - Super Admin visualiza detalhes de tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant existente no banco
- **Fluxo:**
  1. Navegar para listagem de tenants
  2. Clicar em "Visualizar" em um tenant
  3. Aguardar carregamento da tela de detalhes
  4. Verificar todas as secoes: Identificacao, Contato, Endereco, Plano, Uso
  5. Verificar indicadores de uso (storage, usuarios)
  6. Verificar botoes de acao
- **Resultado Esperado:**
  - Todos os dados do tenant exibidos corretamente
  - CNPJ formatado
  - Badge de status correto
  - Progress bars de uso visiveis
  - Botoes "Editar" e "Reenviar Email" (se PENDING)

---

### CN-E2E-04 - Super Admin edita dados de tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant existente
- **Fluxo:**
  1. Acessar visualizacao de um tenant
  2. Clicar em "Editar"
  3. Aguardar carregamento do formulario com dados atuais
  4. Verificar que CNPJ e CNS estao bloqueados
  5. Alterar Razao Social: "Nome Atualizado"
  6. Alterar Email: "novoemail@cartorio.com.br"
  7. Alterar Plano: Enterprise
  8. Clicar em "Salvar"
  9. Aguardar mensagem de sucesso
- **Resultado Esperado:**
  - Dados atualizados no banco
  - updated_at atualizado
  - updated_by = ID do Super Admin
  - Toast de sucesso
  - Redirecionamento para visualizacao
  - Dados atualizados exibidos corretamente
  - Novos limites aplicados (ilimitados para Enterprise)

---

### CN-E2E-05 - Admin do cartorio ativa tenant via email

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Tenant com status=PENDING
  - Token de ativacao valido gerado
- **Fluxo:**
  1. Acessar URL de ativacao: /tenants/activate/{token}
  2. Aguardar validacao do token
  3. Verificar exibicao do formulario de ativacao
  4. Preencher Senha: Admin@123
  5. Preencher Confirmar Senha: Admin@123
  6. Marcar checkbox "Aceitar Termos de Uso"
  7. Clicar em "Ativar Conta"
  8. Aguardar processamento
- **Resultado Esperado:**
  - Tenant status alterado para ACTIVE no banco
  - Usuario Admin criado para o tenant
  - Senha hasheada corretamente
  - Token invalidado
  - Mensagem "Conta ativada com sucesso"
  - Redirecionamento para login
  - Usuario consegue fazer login com a senha criada

---

## Fluxos Criticos

### CN-E2E-06 - Super Admin reenvia email de ativacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC06 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant com status=PENDING
- **Fluxo:**
  1. Acessar visualizacao do tenant PENDING
  2. Verificar botao "Reenviar Email" visivel
  3. Clicar em "Reenviar Email"
  4. Aguardar modal de confirmacao
  5. Confirmar reenvio
  6. Aguardar processamento
- **Resultado Esperado:**
  - Novo token de ativacao gerado no banco
  - Token anterior invalidado
  - Email enviado
  - Toast "Email reenviado com sucesso"
  - Log de auditoria registrado

---

### CN-E2E-07 - Validacao de CNPJ duplicado ao criar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant com CNPJ 12.345.678/0001-01 ja existe
- **Fluxo:**
  1. Clicar em "Novo Cartorio"
  2. Preencher CNPJ: 12.345.678/0001-01 (ja existente)
  3. Preencher outros campos obrigatorios
  4. Clicar em "Salvar"
  5. Aguardar validacao
- **Resultado Esperado:**
  - HTTP 409 Conflict retornado pela API
  - Mensagem "CNPJ ja cadastrado na plataforma"
  - Campo CNPJ destacado em vermelho
  - Formulario permanece preenchido
  - Tenant NAO criado no banco
  - Foco retorna ao campo CNPJ

---

### CN-E2E-08 - Validacao de CNS duplicado ao criar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant com CNS "CNS123" ja existe
- **Fluxo:**
  1. Clicar em "Novo Cartorio"
  2. Preencher CNS: CNS123 (ja existente)
  3. Preencher outros campos obrigatorios
  4. Clicar em "Salvar"
  5. Aguardar validacao
- **Resultado Esperado:**
  - HTTP 409 Conflict retornado
  - Mensagem "CNS ja cadastrado na plataforma"
  - Campo CNS destacado em vermelho
  - Tenant NAO criado
  - Constraint UNIQUE no banco impede duplicacao

---

### CN-E2E-09 - Bloqueio de downgrade com uso excedente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - FA02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Super Admin logado
  - Tenant PROFESSIONAL com 15 usuarios ativos
- **Fluxo:**
  1. Acessar edicao do tenant
  2. Verificar plano atual: Professional (limite: 20 usuarios)
  3. Verificar uso atual: 15 usuarios
  4. Alterar Plano para: Basic (limite: 5 usuarios)
  5. Clicar em "Salvar"
  6. Aguardar validacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Uso atual (15 usuarios) excede limite do plano BASIC (5 usuarios)"
  - Sugestao: "Remova usuarios antes do downgrade"
  - Plano NAO alterado no banco
  - Formulario permanece na tela

---

## Integracao Real

### CN-E2E-10 - Fluxo completo: Criar -> Ativar -> Visualizar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC05, UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Super Admin logado
  - Servico de email configurado (ou mock)
- **Fluxo:**
  1. **CRIAR:** Super Admin cria novo tenant
  2. Verificar tenant criado com status=PENDING
  3. **EXTRAIR TOKEN:** Buscar token de ativacao no banco ou email
  4. **ATIVAR:** Acessar URL de ativacao com token
  5. Preencher senha e ativar
  6. Verificar status alterado para ACTIVE
  7. **VISUALIZAR:** Super Admin visualiza tenant ativo
  8. Verificar badge "Ativo"
  9. Verificar botao "Reenviar Email" NAO aparece
- **Resultado Esperado:**
  - Fluxo completo funciona sem erros
  - Tenant transiciona de PENDING para ACTIVE
  - Usuario Admin criado e funcional
  - Todos os dados persistidos corretamente

---

### CN-E2E-11 - Persistencia de limites por plano

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Super Admin logado
- **Fluxo:**
  1. Criar tenant com plano BASIC
  2. Verificar no banco: max_storage=100, max_users=5
  3. Editar tenant para plano PROFESSIONAL
  4. Verificar no banco: max_storage=500, max_users=20
  5. Editar tenant para plano ENTERPRISE
  6. Verificar no banco: max_storage=NULL, max_users=NULL
- **Resultado Esperado:**
  - Limites atualizados corretamente a cada mudanca
  - Query no banco confirma valores corretos
  - Trigger ou logica de negocio aplica limites automaticamente

---

### CN-E2E-12 - Busca de CEP preenche endereco automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 - FA03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Super Admin no formulario de criacao
  - API ViaCEP acessivel
- **Fluxo:**
  1. Preencher CEP: 01310-100
  2. Sair do campo (blur ou Tab)
  3. Aguardar requisicao a API ViaCEP
  4. Verificar preenchimento automatico
- **Resultado Esperado:**
  - Requisicao GET /admin/cep/01310-100
  - Campos preenchidos:
    - Logradouro: "Avenida Paulista"
    - Bairro: "Bela Vista"
    - Cidade: "Sao Paulo"
    - UF: "SP"
  - Campos Numero e Complemento permanecem vazios
  - Loading spinner visivel durante requisicao

---

## Seguranca E2E

### CN-E2E-13 - Apenas Super Admin pode criar tenants

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario comum (nao Super Admin) logado
- **Fluxo:**
  1. Tentar acessar URL /admin/tenants
  2. Verificar bloqueio no frontend
  3. Tentar acessar URL /admin/tenants/new
  4. Tentar fazer POST /admin/tenants via API
- **Resultado Esperado:**
  - Frontend: Menu "Cartorios" nao visivel
  - Tentativa de acesso a rota: Redirect para dashboard
  - Tentativa de POST direto: HTTP 403 Forbidden
  - Mensagem: "Acesso negado. Apenas Super Admin."
  - Log de seguranca registrado

---

### CN-E2E-14 - Token de ativacao expira apos 48 horas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Token de ativacao gerado ha mais de 48 horas
- **Fluxo:**
  1. Acessar URL de ativacao com token expirado
  2. Aguardar validacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Link expirado. Solicite reenvio ao suporte."
  - Formulario de ativacao NAO exibido
  - Botao "Solicitar novo link" visivel
  - Ativacao NAO processada

---

### CN-E2E-15 - Tentativa de ativar tenant ja ativo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 - EX02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Tenant com status=ACTIVE
  - Token de ativacao (mesmo ja usado)
- **Fluxo:**
  1. Tentar acessar URL de ativacao novamente
  2. Aguardar validacao
- **Resultado Esperado:**
  - HTTP 400 Bad Request
  - Mensagem "Conta ja ativada. Faca login."
  - Link para pagina de login
  - Nenhuma alteracao no banco
  - Usuario Admin nao duplicado

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-05 | UC05 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-06 | UC06 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-07 | UC02 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-08 | UC02 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-09 | UC04 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-10 | UC02, UC05, UC03 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-11 | UC02, UC04 | Integracao | Alta | Cypress + DB Check |
| CN-E2E-12 | UC02 | Integracao | Media | Cypress/Playwright |
| CN-E2E-13 | UC02 | Seguranca | Critica | Cypress/Playwright |
| CN-E2E-14 | UC05 | Seguranca | Alta | Cypress/Playwright |
| CN-E2E-15 | UC05 | Seguranca | Media | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-006.1: CNPJ validado | CN-E2E-02, CN-E2E-07 |
| RN-006.2: CNS unico | CN-E2E-02, CN-E2E-08 |
| RN-006.3: Email enviado em ate 1 min | CN-E2E-02, CN-E2E-06 |
| RN-006.4: Limites por plano | CN-E2E-02, CN-E2E-11, CN-E2E-09 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
