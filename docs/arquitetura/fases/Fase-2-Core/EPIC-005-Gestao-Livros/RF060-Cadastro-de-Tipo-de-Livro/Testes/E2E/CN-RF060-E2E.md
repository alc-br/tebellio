# Cenarios de Teste E2E - RF060

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF060 - Cadastro de Tipo de Livro
**UC Relacionado:** UC-RF060
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos Criticos | 4 | CN-E2E-06 a CN-E2E-09 |
| Integracao Real | 3 | CN-E2E-10 a CN-E2E-12 |
| Seguranca E2E | 2 | CN-E2E-13 a CN-E2E-14 |
| **TOTAL** | **14** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Cadastrar tipo de livro e usar na abertura de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02, UC05 (abertura de livro) |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario logado como admin
  - Competencia NOTAS configurada
- **Fluxo:**
  1. Navegar para Configuracoes > Tipos de Livro
  2. Clicar em "Novo Tipo"
  3. Preencher codigo: "NOTAS"
  4. Preencher nome: "Livro de Notas"
  5. Selecionar competencia: NOTAS
  6. Selecionar paginacao: FRENTE_VERSO
  7. Clicar em "Salvar"
  8. Verificar toast de sucesso
  9. Navegar para Livros > Novo Livro
  10. Verificar que tipo "NOTAS" aparece no select
  11. Criar livro usando tipo "NOTAS"
- **Resultado Esperado:**
  - Tipo criado com sucesso
  - Tipo disponivel para abertura de livro
  - Livro criado com tipo correto
  - Fluxo completo funciona sem erros

---

### CN-E2E-02 - Listar tipos de livro por competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario logado
  - Tipos cadastrados em NOTAS e CIVIL
- **Fluxo:**
  1. Navegar para Configuracoes > Tipos de Livro
  2. Verificar listagem carregada
  3. Selecionar filtro competencia: NOTAS
  4. Verificar tipos filtrados
  5. Selecionar filtro competencia: CIVIL
  6. Verificar tipos filtrados
- **Resultado Esperado:**
  - Filtro funciona corretamente
  - Apenas tipos da competencia selecionada aparecem
  - URL atualizada com query string
  - Listagem atualiza dinamicamente

---

### CN-E2E-03 - Editar tipo de livro sem livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipo "PROC" existe sem livros criados
- **Fluxo:**
  1. Navegar para listagem de tipos
  2. Clicar em "Editar" no tipo "PROC"
  3. Alterar nome para "Procuracoes Publicas"
  4. Alterar descricao
  5. Alterar cor de identificacao
  6. Clicar em "Salvar"
  7. Verificar toast de sucesso
  8. Verificar atualizacao na listagem
- **Resultado Esperado:**
  - Campos editaveis funcionam
  - Atualizacao salva no banco
  - Listagem atualizada
  - Auditoria registrada

---

### CN-E2E-04 - Desativar e reativar tipo de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipo "ATA" ativo existe
- **Fluxo:**
  1. Navegar para listagem de tipos
  2. Localizar tipo "ATA"
  3. Clicar no toggle de status
  4. Confirmar desativacao
  5. Verificar badge de status mudou para cinza
  6. Tentar criar livro usando tipo "ATA" (nao deve aparecer)
  7. Voltar para listagem
  8. Marcar "Mostrar Inativos"
  9. Clicar no toggle novamente (ativar)
  10. Confirmar ativacao
  11. Verificar badge verde
- **Resultado Esperado:**
  - Tipo desativado nao aparece em selects
  - Tipo ativo volta a aparecer
  - Status atualizado corretamente no banco

---

### CN-E2E-05 - Importar tipos padrao do CNJ

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 - FA01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Competencia CIVIL sem tipos cadastrados
- **Fluxo:**
  1. Navegar para Tipos de Livro
  2. Selecionar competencia CIVIL
  3. Verificar mensagem "Nenhum tipo cadastrado"
  4. Clicar em "Importar Tipos Padrao"
  5. Selecionar "Tipos CNJ - Registro Civil"
  6. Confirmar importacao
  7. Aguardar importacao
  8. Verificar tipos A, B, C, D, E criados
- **Resultado Esperado:**
  - Tipos padrao importados corretamente
  - Todos com configuracoes padr ao CNJ
  - Tenant_id correto
  - Status ATIVO

---

## Fluxos Criticos

### CN-E2E-06 - Bloquear edicao de campos criticos com livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 - FA01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipo "NOTAS" com 5 livros criados
- **Fluxo:**
  1. Navegar para listagem de tipos
  2. Clicar em "Editar" no tipo "NOTAS"
  3. Verificar campos bloqueados:
     - Paginacao (readonly)
     - Prefixo (readonly)
     - Sufixo (readonly)
  4. Verificar tooltips de restricao
  5. Alterar campo permitido (nome)
  6. Tentar salvar
  7. Verificar sucesso
- **Resultado Esperado:**
  - Campos criticos bloqueados visualmente
  - Tentativa de alterar via DevTools falha no backend
  - Campos permitidos funcionam normalmente
  - Mensagens de restricao claras

---

### CN-E2E-07 - Validar codigo unico por competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipo "NOTAS" existe na competencia NOTAS
- **Fluxo:**
  1. Navegar para Tipos de Livro
  2. Clicar em "Novo Tipo"
  3. Preencher codigo: "NOTAS"
  4. Selecionar competencia: NOTAS
  5. Preencher outros campos
  6. Clicar em "Salvar"
  7. Verificar erro de codigo duplicado
  8. Alterar competencia para CIVIL
  9. Tentar salvar novamente
  10. Verificar sucesso (mesmo codigo em competencia diferente)
- **Resultado Esperado:**
  - Codigo duplicado na mesma competencia rejeitado
  - Codigo duplicado em competencia diferente permitido
  - Mensagem de erro clara
  - Formulario permanece preenchido

---

### CN-E2E-08 - Sincronizacao entre tabs (multiplas abas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario logado em 2 abas do navegador
- **Fluxo:**
  1. Aba 1: Abrir listagem de tipos
  2. Aba 2: Abrir listagem de tipos
  3. Aba 1: Criar novo tipo "TEST"
  4. Aba 2: Atualizar listagem (F5 ou auto-refresh)
  5. Verificar tipo "TEST" aparece na Aba 2
  6. Aba 2: Editar tipo "TEST"
  7. Aba 1: Atualizar listagem
  8. Verificar edicao refletida
- **Resultado Esperado:**
  - Alteracoes de uma aba refletem na outra apos refresh
  - Nenhum conflito de versao
  - Dados consistentes entre abas

---

### CN-E2E-09 - Auditoria de criacao e edicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario logado como "admin@cartorio-a.com.br"
  - Acesso ao banco de dados
- **Fluxo:**
  1. Criar novo tipo via UI
  2. Verificar no banco:
     - created_by = user_id do admin
     - created_at preenchido
     - tenant_id correto
  3. Editar tipo via UI
  4. Verificar no banco:
     - updated_by = user_id do admin
     - updated_at atualizado
     - created_by inalterado
- **Resultado Esperado:**
  - Auditoria completa registrada
  - Todos os campos de auditoria corretos
  - Historico rastreavel

---

## Integracao Real

### CN-E2E-10 - Tipo de livro em fluxo completo de abertura

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 + Abertura de Livro |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 45s |

- **Pre-condicao:**
  - Usuario logado
- **Fluxo:**
  1. Criar tipo "NOTAS" com:
     - Prefixo: "NOT-"
     - Sufixo: "-2025"
     - Paginacao: FRENTE_VERSO
     - 200 folhas por livro
  2. Navegar para Livros > Novo Livro
  3. Selecionar tipo "NOTAS"
  4. Verificar que prefixo aparece automaticamente
  5. Preencher numero: 1
  6. Abrir livro
  7. Verificar no banco:
     - Livro criado com tipo_livro_id correto
     - Numero formatado: "NOT-1-2025"
     - Paginacao configurada: FRENTE_VERSO
     - Limite de folhas: 200
  8. Tentar adicionar 201a folha
  9. Verificar validacao de limite
- **Resultado Esperado:**
  - Configuracoes do tipo aplicadas ao livro
  - Regras de paginacao funcionam
  - Limites respeitados
  - Integracao completa funciona

---

### CN-E2E-11 - Isolamento multi-tenant de tipos

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - 2 navegadores (ou abas incognito)
  - Usuario A do Tenant A
  - Usuario B do Tenant B
- **Fluxo:**
  1. Navegador 1: Login usuario A
  2. Navegador 2: Login usuario B
  3. Navegador 1: Criar tipo "NOTAS" no Tenant A
  4. Navegador 2: Listar tipos do Tenant B
  5. Verificar tipo "NOTAS" NAO aparece
  6. Navegador 2: Criar tipo "NOTAS" no Tenant B (mesmo codigo)
  7. Verificar criacao bem-sucedida (diferentes tenants)
  8. Navegador 1: Listar tipos
  9. Verificar apenas tipo do Tenant A
- **Resultado Esperado:**
  - Isolamento completo entre tenants
  - Cada tenant tem seus proprios tipos
  - Codigos podem ser iguais em tenants diferentes

---

### CN-E2E-12 - Performance de listagem com muitos tipos

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - 100+ tipos cadastrados no tenant
- **Fluxo:**
  1. Navegar para listagem de tipos
  2. Medir tempo de carga
  3. Verificar paginacao funcionando
  4. Aplicar filtros
  5. Medir tempo de resposta
- **Resultado Esperado:**
  - Listagem carrega em < 2s
  - Paginacao limita resultado
  - Filtros funcionam rapidamente
  - UI responsiva

---

## Seguranca E2E

### CN-E2E-13 - Bloquear acesso cross-tenant via URL

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - ID de tipo do Tenant B conhecido
- **Fluxo:**
  1. Login como usuario do Tenant A
  2. Obter ID de tipo do Tenant B (via banco ou logs)
  3. Tentar acessar URL direta: /configuracoes/tipos-livro/{id-tenant-b}/editar
  4. Verificar resposta
  5. Tentar via API: GET /api/tipos-livro/{id-tenant-b}
  6. Verificar resposta
- **Resultado Esperado:**
  - Pagina de erro 404 ou "Nao encontrado"
  - API retorna 404
  - Nenhum dado do Tenant B exibido
  - Log de seguranca CRITICO registrado
  - Nao revelar que recurso existe

---

### CN-E2E-14 - Validar permissoes de usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario sem role "Admin" ou "Configurador"
- **Fluxo:**
  1. Login como usuario operador (sem permissao)
  2. Tentar acessar Configuracoes > Tipos de Livro
  3. Verificar bloqueio (menu oculto ou erro 403)
  4. Tentar acessar URL direta
  5. Verificar erro 403
  6. Tentar via API: POST /api/tipos-livro
  7. Verificar erro 403
- **Resultado Esperado:**
  - Usuario sem permissao bloqueado
  - Menu nao aparece
  - API retorna 403
  - Mensagem clara de permissao negada

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC02, UC05 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-05 | UC02 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-06 | UC03 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-07 | UC02 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-08 | UC02, UC03 | Fluxo Critico | Media | Cypress/Playwright |
| CN-E2E-09 | UC02, UC03 | Fluxo Critico | Alta | Cypress + DB Check |
| CN-E2E-10 | UC02 + Abertura | Integracao | Critica | Cypress/Playwright |
| CN-E2E-11 | UC01, UC02 | Integracao | Critica | Cypress (multi-session) |
| CN-E2E-12 | UC01 | Integracao | Media | Cypress/Playwright |
| CN-E2E-13 | UC03 | Seguranca | Critica | Cypress/Playwright |
| CN-E2E-14 | UC02 | Seguranca | Alta | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-060.1: Tipos por competencia | CN-E2E-02, CN-E2E-07, CN-E2E-11 |
| RN-060.2: Codigo unico por competencia | CN-E2E-07 |
| RN-060.3: Prefixo opcional | CN-E2E-01, CN-E2E-10 |
| RN-060.4: Restricoes de edicao | CN-E2E-06 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
