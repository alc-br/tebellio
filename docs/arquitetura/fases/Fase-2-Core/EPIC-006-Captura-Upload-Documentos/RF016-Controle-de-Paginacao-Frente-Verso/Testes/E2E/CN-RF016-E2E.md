# Cenarios de Teste E2E - RF016

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF016 - Controle de Paginacao (Frente/Verso)
**UC Relacionado:** UC-RF016
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 6 | CN-E2E-01 a CN-E2E-06 |
| Fluxos Criticos | 5 | CN-E2E-07 a CN-E2E-11 |
| Integracao Real | 4 | CN-E2E-12 a CN-E2E-15 |
| Seguranca Multi-tenant | 3 | CN-E2E-16 a CN-E2E-18 |
| **TOTAL** | **18** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real ou staging.

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Criar livro DUPLEX e adicionar primeira pagina FRENTE

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario logado
  - Acesso a modulo de Livros
- **Fluxo:**
  1. Navegar para "Livros"
  2. Clicar em "Novo Livro"
  3. Preencher: numero=1, tipo=NOTAS, modo_paginacao=DUPLEX
  4. Clicar em "Salvar"
  5. Livro criado, redireciona para detalhes
  6. Clicar em "Adicionar Pagina"
  7. Selecionar folha=1, face=FRENTE
  8. Fazer upload de imagem
  9. Clicar em "Enviar"
- **Resultado Esperado:**
  - Livro criado com modo DUPLEX
  - Pagina 1 (FRENTE) adicionada com sucesso
  - Calculo: numero_pagina = 1
  - Grid exibe: Folha 1 - FRENTE (pag 1)

---

### CN-E2E-02 - Adicionar VERSO na mesma folha

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro DUPLEX com Folha 1 FRENTE cadastrada
- **Fluxo:**
  1. Clicar em "Adicionar Pagina"
  2. Selecionar folha=1, face=VERSO
  3. Upload de imagem do verso
  4. Clicar em "Enviar"
- **Resultado Esperado:**
  - Pagina 2 (VERSO) adicionada
  - Calculo: numero_pagina = 2
  - Grid exibe: Folha 1 - FRENTE (pag 1) / VERSO (pag 2)
  - Folha agora completa

---

### CN-E2E-03 - Criar livro SIMPLEX e adicionar 3 paginas sequenciais

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 40s |

- **Pre-condicao:**
  - Usuario logado
- **Fluxo:**
  1. Criar livro com modo_paginacao=SIMPLEX
  2. Adicionar pagina folha=1 (sem campo face)
  3. Adicionar pagina folha=2
  4. Adicionar pagina folha=3
- **Resultado Esperado:**
  - 3 paginas criadas (1, 2, 3)
  - face = null em todas
  - Grid exibe 3 cards sequenciais

---

### CN-E2E-04 - Marcar verso em branco

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:**
  - Livro DUPLEX
  - Folha 1 tem FRENTE, verso vazio
- **Fluxo:**
  1. Navegar para visualizacao de paginas
  2. Identificar Folha 1 com verso vazio
  3. Clicar em "Marcar verso em branco"
  4. Confirmar no modal
- **Resultado Esperado:**
  - Verso marcado como EM_BRANCO
  - Indicador visual "EM_BRANCO" aparece
  - Folha considerada completa
  - Pode adicionar Folha 2

---

### CN-E2E-05 - Visualizar livro DUPLEX com 5 folhas completas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro DUPLEX com 5 folhas (10 paginas)
- **Fluxo:**
  1. Navegar para "Ver Paginas"
  2. Verificar visualizacao agrupada por folha
- **Resultado Esperado:**
  - 5 grupos de folhas exibidos
  - Cada grupo mostra FRENTE e VERSO
  - Thumbnails visiveis
  - Numeracao correta (1-10)

---

### CN-E2E-06 - Reordenar paginas de livro SIMPLEX via drag and drop

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 - FA02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Livro SIMPLEX com 5 paginas
- **Fluxo:**
  1. Navegar para grid de paginas
  2. Arrastar pagina 3 para posicao 1
  3. Botao "Salvar ordem" aparece
  4. Clicar em "Salvar ordem"
- **Resultado Esperado:**
  - Ordem atualizada no backend
  - Numeros de pagina recalculados
  - Grid reflete nova ordem
  - Toast: "Ordem atualizada"

---

## Fluxos Criticos

### CN-E2E-07 - Tentar inserir VERSO sem FRENTE (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro DUPLEX
  - Folha vazia (sem frente)
- **Fluxo:**
  1. Tentar adicionar pagina folha=1, face=VERSO
  2. Upload de imagem
  3. Clicar em "Enviar"
- **Resultado Esperado:**
  - Erro exibido: "Insira a frente primeiro"
  - Pagina NAO criada
  - Usuario permanece no formulario

---

### CN-E2E-08 - Tentar adicionar FRENTE duplicada (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro DUPLEX
  - Folha 1 ja tem FRENTE
- **Fluxo:**
  1. Tentar adicionar pagina folha=1, face=FRENTE novamente
  2. Upload de imagem
  3. Clicar em "Enviar"
- **Resultado Esperado:**
  - Erro: "Frente ja cadastrada para esta folha"
  - Pagina NAO criada
  - Sugestao: "Selecione VERSO ou outra folha"

---

### CN-E2E-09 - Upload de arquivo muito grande (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro criado
- **Fluxo:**
  1. Tentar upload de arquivo de 15MB
- **Resultado Esperado:**
  - Erro no frontend: "Arquivo excede 10MB"
  - OU erro HTTP 413 do backend
  - Upload bloqueado

---

### CN-E2E-10 - Upload de tipo de arquivo invalido (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro criado
- **Fluxo:**
  1. Tentar selecionar arquivo .exe ou .txt
- **Resultado Esperado:**
  - Validacao no frontend bloqueia
  - OU backend retorna HTTP 400
  - Mensagem: "Apenas imagens (JPG, PNG, PDF)"

---

### CN-E2E-11 - Tentar alterar modo de paginacao apos primeira pagina (deve falhar)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro SIMPLEX com 1 pagina
- **Fluxo:**
  1. Navegar para "Editar Livro"
  2. Tentar alterar modo_paginacao de SIMPLEX para DUPLEX
  3. Clicar em "Salvar"
- **Resultado Esperado:**
  - Campo modo_paginacao DESABILITADO
  - OU erro: "Modo nao pode ser alterado apos primeira pagina"

---

## Integracao Real

### CN-E2E-12 - Fluxo completo: criar livro → upload 3 paginas → visualizar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02, UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Usuario logado
- **Fluxo:**
  1. Criar livro DUPLEX
  2. Adicionar pagina: folha=1, face=FRENTE
  3. Adicionar pagina: folha=1, face=VERSO
  4. Adicionar pagina: folha=2, face=FRENTE
  5. Navegar para "Ver Paginas"
  6. Verificar exibicao agrupada
- **Resultado Esperado:**
  - 2 folhas exibidas
  - Folha 1: completa (FRENTE + VERSO)
  - Folha 2: parcial (so FRENTE)
  - Calculo de numeros correto (1, 2, 3)

---

### CN-E2E-13 - Verificar calculos de numero de pagina em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro DUPLEX criado
- **Fluxo:**
  1. Abrir formulario de upload
  2. Digitar folha=15
  3. Selecionar FRENTE
  4. Verificar preview do numero da pagina
  5. Alterar para VERSO
  6. Verificar novo numero
- **Resultado Esperado:**
  - FRENTE: exibe "Sera a pagina 29"
  - VERSO: exibe "Sera a pagina 30"
  - Calculo em tempo real funciona

---

### CN-E2E-14 - Deteccao automatica de pagina em branco (se implementado)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02 |
| **Prioridade** | Baixa |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:**
  - Deteccao automatica habilitada
- **Fluxo:**
  1. Upload de imagem com > 95% pixels brancos
  2. Aguardar processamento
- **Resultado Esperado:**
  - Aviso exibido: "Pagina parece estar em branco"
  - Campo pagina_em_branco = true
  - Usuario pode confirmar ou corrigir

---

### CN-E2E-15 - Persistencia de dados apos refresh da pagina

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro com 5 paginas criadas
- **Fluxo:**
  1. Visualizar grid de paginas
  2. Dar refresh (F5) na pagina
  3. Verificar se dados permanecem
- **Resultado Esperado:**
  - Paginas recarregadas do backend
  - Grid exibe as mesmas 5 paginas
  - Estado preservado

---

## Seguranca Multi-tenant

### CN-E2E-16 - Isolamento: usuario do Tenant A nao ve paginas do Tenant B

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-16 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Livros existem em Tenant A e Tenant B
- **Fluxo:**
  1. Navegar para "Livros"
  2. Verificar listagem
  3. Abrir um livro
  4. Verificar paginas
- **Resultado Esperado:**
  - Apenas livros do Tenant A listados
  - Apenas paginas do Tenant A visiveis
  - Nenhum vazamento de dados do Tenant B

---

### CN-E2E-17 - Bloquear acesso direto via URL a pagina de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-17 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - ID de livro do Tenant B conhecido
- **Fluxo:**
  1. Tentar acessar URL: /livros/{id-tenant-b}/paginas
- **Resultado Esperado:**
  - Pagina de erro 404 ou "Recurso nao encontrado"
  - Nenhum dado do Tenant B exibido
  - Log de seguranca registrado no backend

---

### CN-E2E-18 - Dois usuarios de tenants diferentes acessando simultaneamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-18 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02, UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 40s |

- **Pre-condicao:**
  - 2 navegadores ou abas em modo incognito
  - Usuario do Tenant A
  - Usuario do Tenant B
- **Fluxo:**
  1. Browser 1: Login usuario Tenant A
  2. Browser 2: Login usuario Tenant B
  3. Ambos navegam para "Livros"
  4. Ambos criam paginas em seus livros
  5. Ambos visualizam listagens
- **Resultado Esperado:**
  - Usuario A ve apenas seus livros/paginas
  - Usuario B ve apenas seus livros/paginas
  - Nenhum vazamento de dados entre sessoes
  - Sessoes completamente isoladas

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta |
|---------|-----|-----------|------------|------------|
| CN-E2E-01 | UC01, UC02 | Happy Path | Critica | Playwright |
| CN-E2E-02 | UC02, UC03 | Happy Path | Critica | Playwright |
| CN-E2E-04 | UC04 | Happy Path | Alta | Playwright |
| CN-E2E-07 | UC03 | Critico | Critica | Playwright |
| CN-E2E-11 | UC01 | Critico | Critica | Playwright |
| CN-E2E-12 | UC01, UC02, UC05 | Integracao | Critica | Playwright |
| CN-E2E-16 | UC02, UC05 | Seguranca | Critica | Playwright |
| CN-E2E-18 | UC02, UC05 | Seguranca | Alta | Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-016.1: Modo definido na criacao | CN-E2E-01, CN-E2E-03, CN-E2E-11 |
| RN-016.2: Indicacao de face obrigatoria (DUPLEX) | CN-E2E-01, CN-E2E-02 |
| RN-016.3: Calculo de numero por face | CN-E2E-01, CN-E2E-02, CN-E2E-13 |
| RN-016.4: Sequencia frente-verso obrigatoria | CN-E2E-07, CN-E2E-08 |
| RN-016.5: Verso em branco permitido | CN-E2E-04 |
| RN-016.6: Navegacao conforme modo | CN-E2E-05, CN-E2E-12 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
