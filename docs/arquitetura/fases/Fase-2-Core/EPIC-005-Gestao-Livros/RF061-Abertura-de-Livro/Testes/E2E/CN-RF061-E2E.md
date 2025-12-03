# Cenarios de Teste E2E - RF061

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF061 - Abertura de Livro
**UC Relacionado:** UC-RF061
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 4 | CN-E2E-01 a CN-E2E-04 |
| Fluxos Criticos | 3 | CN-E2E-05 a CN-E2E-07 |
| Integracao Real | 3 | CN-E2E-08 a CN-E2E-10 |
| **TOTAL** | **10** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Foco: Fluxo Abertura Tipo → Serie → Abrir Livro → Gerar Termo → Usar Livro

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Fluxo completo: Cadastrar tipo → Abrir livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 (RF061 + RF060) |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario admin logado
  - Serie cadastrada
- **Fluxo:**
  1. Navegar para "Tipos de Livro" (RF060)
  2. Criar tipo "Livro X"
  3. Navegar para "Livros"
  4. Clicar em "Abrir Novo Livro"
  5. Preencher wizard (selecionar Livro X, Serie SEDE)
  6. Clicar em "Criar Livro"
  7. Aguardar criacao
  8. Verificar redirecionamento para visualizacao
- **Resultado Esperado:**
  - Livro criado com numero 001 (primeiro da serie)
  - Status = ABERTO
  - Termo de Abertura em geracao
  - Livro aparece na listagem

---

### CN-E2E-02 - Abrir livro sequencial (segundo da serie)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro 025 existe e esta ENCERRADO
- **Fluxo:**
  1. Navegar para "Livros"
  2. Clicar em "Abrir Novo Livro"
  3. Selecionar tipo e serie (mesmos do livro anterior)
  4. Verificar numero sugerido = 026
  5. Clicar em "Criar Livro"
- **Resultado Esperado:**
  - Livro 026 criado
  - Numero sequencial respeitado
  - Data de abertura = hoje

---

### CN-E2E-03 - Visualizar detalhes completos do livro criado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro criado no CN-E2E-01
- **Fluxo:**
  1. Na listagem, clicar no livro criado
  2. Visualizar abas: Geral, Estatisticas, Atos, Termos
  3. Verificar todos os campos
- **Resultado Esperado:**
  - Todas as informacoes visiveis e corretas
  - Estatisticas zeradas (novo livro)
  - Termo de Abertura pendente ou gerado

---

### CN-E2E-04 - Editar observacoes de livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro aberto
- **Fluxo:**
  1. Acessar detalhes do livro
  2. Clicar em "Editar"
  3. Alterar campo "Observacoes"
  4. Clicar em "Salvar"
- **Resultado Esperado:**
  - Observacoes atualizadas
  - Toast de sucesso
  - Dados visiveis na tela

---

## Fluxos Criticos

### CN-E2E-05 - Bloquear abertura de novo livro com anterior aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro 025 com status=ABERTO
- **Fluxo:**
  1. Tentar abrir livro 026 da mesma serie
  2. Preencher wizard
  3. Clicar em "Criar Livro"
- **Resultado Esperado:**
  - Erro exibido: "Feche o livro anterior (025)"
  - Modal ou alerta especial
  - Link para ver livro 025
  - Livro NAO criado

---

### CN-E2E-06 - Rejeitar numero duplicado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro 025 ja existe
- **Fluxo:**
  1. Abrir wizard
  2. Preencher com numero = 025
  3. Tentar criar
- **Resultado Esperado:**
  - Erro exibido: "Numero ja utilizado"
  - Campo numero destacado em vermelho
  - Livro NAO criado

---

### CN-E2E-07 - Bloquear edicao de livro encerrado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro com status=ENCERRADO
- **Fluxo:**
  1. Acessar detalhes do livro encerrado
  2. Tentar clicar em "Editar"
- **Resultado Esperado:**
  - Botao "Editar" desabilitado ou invisivel
  - Mensagem: "Livro encerrado nao pode ser editado"

---

## Integracao Real

### CN-E2E-08 - Integracao com RF060 (Tipo de Livro)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 + RF060 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Fluxo:**
  1. Criar tipo no RF060 com limite_folhas=300
  2. Abrir livro com esse tipo
  3. Verificar se limite foi aplicado
- **Resultado Esperado:**
  - Livro criado com limite_folhas=300 (herdado do tipo)
  - Configuracao do tipo respeitada

---

### CN-E2E-09 - Integracao com RF004 (Series)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 + RF004 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Fluxo:**
  1. Criar serie nova no RF004
  2. Abrir livro nessa serie
  3. Verificar vinculo
- **Resultado Esperado:**
  - Livro vinculado a serie correta
  - Numero = 001 (primeiro da serie)

---

### CN-E2E-10 - Termo de Abertura gerado (RF062)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 + RF062 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Fluxo:**
  1. Criar livro
  2. Aguardar geracao do termo (job em background)
  3. Verificar status do termo
  4. Visualizar PDF
- **Resultado Esperado:**
  - Termo gerado automaticamente
  - Status muda para GERADO
  - PDF disponivel para download
  - Dados do livro corretos no documento

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC02, RF060 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC02 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-05 | UC02 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-06 | UC02 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-07 | UC04 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-08 | UC02, RF060 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-09 | UC02, RF004 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-10 | UC02, RF062 | Integracao | Alta | Cypress (polling) |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
