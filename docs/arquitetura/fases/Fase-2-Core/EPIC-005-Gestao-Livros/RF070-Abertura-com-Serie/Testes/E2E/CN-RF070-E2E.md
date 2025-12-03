# Cenarios de Teste E2E - RF070

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF070 - Abertura com Serie
**UC Relacionado:** UC-RF070
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos Criticos | 4 | CN-E2E-06 a CN-E2E-09 |
| Integracao RF005 | 3 | CN-E2E-10 a CN-E2E-12 |
| **TOTAL** | **12** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Sem mocks. Ambiente real ou staging.

---

## Happy Path

### CN-E2E-01 - Criar serie e abrir livro vinculado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:** Usuario admin logado
- **Fluxo:**
  1. Navegar para menu "Series" (RF005)
  2. Clicar em "Nova Serie"
  3. Preencher: codigo="TESTE-E2E", nome="Serie Teste E2E"
  4. Marcar como padrao
  5. Salvar serie
  6. Navegar para "Livros"
  7. Clicar em "Novo Livro"
  8. Verificar serie "TESTE-E2E" pre-selecionada
  9. Preencher numero, tipo
  10. Salvar livro
- **Resultado Esperado:**
  - Serie criada com sucesso
  - Serie aparece no dropdown
  - Livro criado vinculado a serie
  - Detalhes do livro mostram serie vinculada

---

### CN-E2E-02 - Abrir livro com serie padrao automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:** Serie SEDE marcada como padrao
- **Fluxo:**
  1. Login
  2. Navegar para "Livros"
  3. Clicar em "Novo Livro"
  4. Verificar serie SEDE pre-selecionada
  5. Campo numero sugerido automaticamente
  6. Salvar livro
- **Resultado Esperado:**
  - Serie padrao ja selecionada
  - Proximo numero sugerido
  - Livro criado com sucesso

---

### CN-E2E-03 - Listar livros filtrados por serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - 5 livros na serie SEDE
  - 3 livros na serie DISTRITO-01
- **Fluxo:**
  1. Login
  2. Navegar para "Livros"
  3. Aplicar filtro "Serie: SEDE"
  4. Verificar listagem
  5. Aplicar filtro "Serie: DISTRITO-01"
  6. Verificar listagem
- **Resultado Esperado:**
  - Filtro SEDE mostra 5 livros
  - Filtro DISTRITO-01 mostra 3 livros
  - Nenhum vazamento entre series

---

### CN-E2E-04 - Mesmo numero em series diferentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:** Series SEDE e DISTRITO-01 ativas
- **Fluxo:**
  1. Criar Livro A numero 99 na serie SEDE
  2. Criar Livro A numero 99 na serie DISTRITO-01
  3. Verificar ambos criados
  4. Listar livros da SEDE: numero 99 presente
  5. Listar livros da DISTRITO-01: numero 99 presente
- **Resultado Esperado:**
  - Ambos os livros criados com sucesso
  - Mesmo numero permitido em series diferentes
  - Storage_path diferente para cada um

---

### CN-E2E-05 - Transferir livro entre series (UC04)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:** Livro na serie SEDE
- **Fluxo:**
  1. Abrir detalhes do livro
  2. Clicar em "Transferir Serie"
  3. Selecionar serie destino: DISTRITO-01
  4. Informar justificativa
  5. Confirmar transferencia
  6. Verificar serie atualizada
- **Resultado Esperado:**
  - Livro transferido com sucesso
  - Serie alterada de SEDE para DISTRITO-01
  - Historico de transferencia registrado
  - Storage_path recalculado

---

## Fluxos Criticos

### CN-E2E-06 - Bloquear numero duplicado na mesma serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:** Serie SEDE ja possui Livro A numero 1
- **Fluxo:**
  1. Abrir formulario de novo livro
  2. Selecionar serie SEDE
  3. Preencher numero 1 (duplicado)
  4. Tentar salvar
- **Resultado Esperado:**
  - Mensagem de erro: "Numero ja utilizado nesta serie"
  - Livro nao criado
  - Foco volta para campo numero

---

### CN-E2E-07 - Bloquear criacao sem serie

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:** Formulario aberto
- **Fluxo:**
  1. Preencher todos os campos exceto serie
  2. Tentar salvar
- **Resultado Esperado:**
  - Validacao bloqueia salvamento
  - Mensagem: "Campo serie obrigatorio"
  - Dropdown de serie destacado

---

### CN-E2E-08 - Criar livro quando competencia nao tem series

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:** Competencia NOTAS sem series ativas
- **Fluxo:**
  1. Selecionar competencia NOTAS
  2. Tentar abrir formulario de livro
- **Resultado Esperado:**
  - Alerta: "Nenhuma serie ativa. Crie uma serie antes"
  - Botao "Criar Serie" destacado
  - Formulario de livro bloqueado

---

### CN-E2E-09 - Excluir serie com livros vinculados (bloqueado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | RF005 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:** Serie SEDE com 5 livros vinculados
- **Fluxo:**
  1. Navegar para "Series"
  2. Selecionar serie SEDE
  3. Clicar em "Excluir"
  4. Confirmar exclusao
- **Resultado Esperado:**
  - Mensagem de erro: "Serie possui livros vinculados"
  - Serie nao excluida
  - Detalhes: quantidade de livros vinculados

---

## Integracao RF005

### CN-E2E-10 - Criar serie, abrir livro, validar storage_path

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 40s |

- **Fluxo:**
  1. Criar serie "TESTE-PATH"
  2. Criar livro na serie
  3. Verificar storage_path no banco: /tenant/CIVIL/TESTE-PATH/LIVRO_A/001/
- **Resultado Esperado:**
  - Storage_path segue hierarquia com codigo da serie
  - Path unico por livro

---

### CN-E2E-11 - Desativar serie bloqueia novos livros

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | RF005 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Fluxo:**
  1. Criar serie "TESTE-INATIVA"
  2. Criar livro na serie (sucesso)
  3. Desativar serie
  4. Tentar criar novo livro na serie
- **Resultado Esperado:**
  - Serie desativada
  - Novo livro bloqueado: "Serie inativa"

---

### CN-E2E-12 - Alterar serie padrao reflete no formulario

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | RF005, UC01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Fluxo:**
  1. Serie SEDE e padrao
  2. Abrir formulario de livro: SEDE pre-selecionada
  3. Marcar DISTRITO-01 como padrao (RF005)
  4. Recarregar formulario de livro
- **Resultado Esperado:**
  - DISTRITO-01 agora pre-selecionada
  - SEDE nao e mais padrao

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-06 | UC02 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-09 | RF005 | Fluxo Critico | Critica | Cypress/Playwright |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
