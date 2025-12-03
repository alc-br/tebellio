# Cenarios de Teste E2E - RF010

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF010 - Tipologia Documental
**UC Relacionado:** UC-RF010
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 4 | CN-E2E-07 a CN-E2E-10 |
| Integracao Real | 3 | CN-E2E-11 a CN-E2E-13 |
| Seguranca E2E | 2 | CN-E2E-14 a CN-E2E-15 |
| **TOTAL** | **15** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Admin cria tipologia e usa no upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03, UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario admin logado
  - Ambiente de teste configurado
- **Fluxo:**
  1. Admin acessa "Configuracoes > Tipologias"
  2. Clica em "Nova Tipologia"
  3. Preenche: codigo="ATO_E2E", nome="Ato E2E", categoria="ATO_LIVRO"
  4. Adiciona metadado: campo="campo_teste", tipo="texto", obrigatorio=true
  5. Clica em "Salvar"
  6. Navega para "Upload de Documentos"
  7. Seleciona tipologia "Ato E2E" no dropdown
  8. Preenche metadado "campo_teste"
  9. Seleciona livro e pagina
  10. Faz upload do arquivo
- **Resultado Esperado:**
  - Tipologia criada com sucesso
  - Tipologia aparece no dropdown de upload
  - Metadado dinamico exibido no formulario
  - Documento salvo com tipologia correta
  - Metadados armazenados no documento

---

### CN-E2E-02 - Criar tipologia de documento de pasta e fazer upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:**
  - Admin logado
- **Fluxo:**
  1. Criar tipologia categoria="DOCUMENTO_PASTA"
  2. Definir tempo_retencao=5 anos
  3. Adicionar metadado opcional
  4. Navegar para upload
  5. Selecionar tipologia criada
  6. Verificar que campos livro/pagina NAO aparecem
  7. Fazer upload
- **Resultado Esperado:**
  - Tipologia criada categoria DOCUMENTO_PASTA
  - Upload sem vinculacao a livro
  - Documento salvo como documento de pasta
  - Tempo de retencao aplicado

---

### CN-E2E-03 - Associar tipologia a competencia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Tipologia criada
  - Competencia existe
- **Fluxo:**
  1. Acessar detalhes da tipologia
  2. Clicar em "Associar Competencia"
  3. Selecionar competencia "NOTAS"
  4. Salvar
  5. Navegar para a competencia
  6. Verificar tipologia aparece na lista da competencia
- **Resultado Esperado:**
  - Associacao criada
  - Tipologia disponivel na competencia
  - Relacao bi-direcional funciona

---

### CN-E2E-04 - Listar tipologias com filtro de categoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - 3 tipologias ATO_LIVRO
  - 2 tipologias DOCUMENTO_PASTA
- **Fluxo:**
  1. Acessar listagem de tipologias
  2. Aplicar filtro "Atos de Livro"
  3. Verificar resultados
  4. Aplicar filtro "Documentos de Pasta"
  5. Verificar resultados
- **Resultado Esperado:**
  - Filtro "Atos" retorna apenas 3 tipologias
  - Filtro "Documentos" retorna apenas 2 tipologias
  - Filtro funciona corretamente

---

### CN-E2E-05 - Desativar tipologia sem documentos

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipologia sem documentos vinculados
- **Fluxo:**
  1. Acessar lista de tipologias
  2. Clicar em "Desativar" na tipologia
  3. Confirmar desativacao
  4. Verificar status mudou para "Inativa"
  5. Navegar para upload
  6. Verificar tipologia NAO aparece no dropdown
- **Resultado Esperado:**
  - Tipologia desativada (ativo=false)
  - Nao aparece em formularios de upload
  - Pode ser reativada

---

### CN-E2E-06 - Editar metadados de tipologia existente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Tipologia com 2 metadados
- **Fluxo:**
  1. Editar tipologia
  2. Adicionar novo metadado
  3. Tornar metadado existente opcional
  4. Salvar
  5. Verificar no upload
- **Resultado Esperado:**
  - Metadado adicionado
  - Alteracao de obrigatoriedade aplicada
  - Formulario de upload reflete mudancas

---

## Fluxos Criticos

### CN-E2E-07 - Tentar excluir tipologia em uso

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipologia possui 5 documentos vinculados
- **Fluxo:**
  1. Acessar lista de tipologias
  2. Tentar excluir tipologia em uso
  3. Verificar mensagem de erro
- **Resultado Esperado:**
  - Modal de erro aparece
  - Mensagem "Nao e possivel excluir tipologia em uso (5 documentos)"
  - Tipologia NAO excluida
  - Sugestao de desativar

---

### CN-E2E-08 - Validacao de metadado obrigatorio no upload

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Tipologia com metadado obrigatorio
- **Fluxo:**
  1. Iniciar upload
  2. Selecionar tipologia
  3. Nao preencher metadado obrigatorio
  4. Tentar submeter
- **Resultado Esperado:**
  - Frontend valida e bloqueia
  - Mensagem "Campo obrigatorio"
  - Tentativa de submit retorna HTTP 400
  - Upload NAO realizado

---

### CN-E2E-09 - Conversao de tipo de documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Documento classificado como DOCUMENTO_PASTA
  - Usuario admin
- **Fluxo:**
  1. Acessar detalhes do documento
  2. Clicar em "Converter Tipo"
  3. Selecionar nova tipologia ATO_LIVRO
  4. Preencher livro e pagina
  5. Informar justificativa
  6. Confirmar conversao
- **Resultado Esperado:**
  - Documento convertido
  - Vinculacao a livro criada
  - Log de auditoria com justificativa
  - Metadados ajustados

---

### CN-E2E-10 - Tentar converter ato assinado (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Ato de livro assinado digitalmente
- **Fluxo:**
  1. Acessar detalhes do ato
  2. Verificar botao "Converter Tipo" desabilitado OU
  3. Tentar converter
  4. Ver mensagem de erro
- **Resultado Esperado:**
  - Conversao bloqueada
  - Mensagem "Nao e possivel converter ato assinado"
  - Ato permanece inalterado

---

## Integracao Real

### CN-E2E-11 - CRUD completo de tipologia

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Admin logado
  - Acesso ao banco para verificacao
- **Fluxo:**
  1. CREATE: Criar nova tipologia via UI
  2. READ: Verificar na listagem
  3. UPDATE: Editar nome e adicionar metadado
  4. DELETE (soft): Desativar tipologia
  5. Verificar no banco em cada etapa
- **Resultado Esperado:**
  - CREATE: Registro criado com tenant_id correto
  - READ: Tipologia listada
  - UPDATE: Campos atualizados no banco
  - DELETE: ativo=false, nao excluido
  - Todas as operacoes isoladas por tenant

---

### CN-E2E-12 - Metadados salvos corretamente no documento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Tipologia com 3 metadados
- **Fluxo:**
  1. Fazer upload preenchendo metadados
  2. Verificar documento salvo
  3. Consultar banco de dados
  4. Verificar coluna metadados_values (JSONB)
- **Resultado Esperado:**
  - Metadados salvos como JSON
  - Valores corretos armazenados
  - Schema validado no backend

---

### CN-E2E-13 - Tipologia isolada por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Dois usuarios de tenants diferentes
- **Fluxo:**
  1. Usuario Tenant A cria tipologia "TIPO_A"
  2. Usuario Tenant B cria tipologia "TIPO_B"
  3. Usuario Tenant A lista tipologias
  4. Usuario Tenant B lista tipologias
  5. Comparar resultados
- **Resultado Esperado:**
  - Usuario A ve apenas "TIPO_A"
  - Usuario B ve apenas "TIPO_B"
  - Isolamento total por tenant
  - Nenhum vazamento de dados

---

## Seguranca E2E

### CN-E2E-14 - Bloqueio de acesso a tipologia de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario Tenant A logado
  - ID de tipologia do Tenant B conhecido
- **Fluxo:**
  1. Tentar acessar URL: /tipologias/{id-tenant-b}
  2. Verificar resposta
- **Resultado Esperado:**
  - Pagina de erro 404
  - Nenhum dado do Tenant B exibido
  - Log de seguranca registrado
  - Nao revela existencia do recurso

---

### CN-E2E-15 - Operador nao pode criar tipologias

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Usuario com role "Operador" (nao Admin)
- **Fluxo:**
  1. Login como operador
  2. Tentar acessar "Configuracoes > Tipologias"
  3. Verificar permissoes
- **Resultado Esperado:**
  - Menu "Tipologias" nao aparece OU
  - Mensagem "Acesso negado"
  - RBAC validado
  - Apenas admin pode gerenciar tipologias

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC03, UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC03, UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-07 | UC03 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-08 | UC01 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-09 | UC04 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-11 | UC03 | Integracao | Critica | Cypress + DB |
| CN-E2E-12 | UC01, UC02 | Integracao | Critica | Cypress + DB |
| CN-E2E-13 | UC03 | Integracao | Critica | Cypress (multi-session) |
| CN-E2E-14 | UC03 | Seguranca | Critica | Cypress/Playwright |
| CN-E2E-15 | UC03 | Seguranca | Alta | Cypress/Playwright |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
