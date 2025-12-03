# Cenarios de Teste E2E - RF015

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF015 - Digitalizacao em Massa (Bulk Scan)
**UC Relacionado:** UC-RF015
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
> Foco em "Happy Path" (caminho feliz) e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados + Storage.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Upload completo de 100 paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02, UC03, UC04 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 5 minutos |

- **Pre-condicao:**
  - Usuario autenticado
  - Livro destino aberto
  - PDF de 100 paginas disponivel
- **Fluxo:**
  1. Navegar para "Upload em Massa"
  2. Selecionar livro destino
  3. Fazer upload de PDF (100 paginas)
  4. Configurar: pagina_inicial=51, modo=SIMPLEX
  5. Clicar em "Iniciar Processamento"
  6. Aguardar processamento (status QUEUED → PROCESSING → REVIEWING)
  7. Acessar revisao de paginas
  8. Verificar 100 thumbnails exibidos
  9. Confirmar numeracao
  10. Verificar 100 paginas criadas no livro
- **Resultado Esperado:**
  - Job criado com sucesso
  - 100 paginas extraidas e numeradas (51-150)
  - Todas paginas vinculadas ao livro correto
  - tenant_id correto em todas as entidades

---

### CN-E2E-02 - Upload com remocao de paginas

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC02, UC03, UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 4 minutos |

- **Pre-condicao:**
  - Usuario autenticado
  - PDF de 50 paginas disponivel
- **Fluxo:**
  1. Fazer upload de PDF (50 paginas)
  2. Aguardar split completo
  3. Acessar revisao
  4. Selecionar paginas 5, 10, 15
  5. Clicar em "Excluir selecionadas"
  6. Confirmar exclusao
  7. Verificar 47 paginas restantes
  8. Confirmar numeracao
- **Resultado Esperado:**
  - 3 paginas excluidas
  - 47 paginas criadas no livro
  - Ordem recalculada corretamente

---

### CN-E2E-03 - Upload com reordenacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 3 minutos |

- **Pre-condicao:**
  - Job com 20 paginas em revisao
- **Fluxo:**
  1. Acessar revisao de paginas
  2. Arrastar pagina 5 para posicao 1
  3. Verificar ordem visual atualizada
  4. Salvar alteracoes
  5. Confirmar numeracao
- **Resultado Esperado:**
  - Ordem persistida corretamente
  - Numeracao aplicada na ordem revisada

---

### CN-E2E-04 - Upload modo Duplex

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01, UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 4 minutos |

- **Pre-condicao:**
  - PDF de 100 paginas
- **Fluxo:**
  1. Upload de PDF
  2. Configurar: modo=DUPLEX, pagina_inicial=51
  3. Processar e confirmar
- **Resultado Esperado:**
  - Pagina 1 → Numero 51 (Folha 26 Frente)
  - Pagina 2 → Numero 52 (Folha 26 Verso)
  - Metadados de folha/lado corretos

---

### CN-E2E-05 - Monitoramento de progresso em tempo real

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 3 minutos |

- **Pre-condicao:**
  - PDF de 200 paginas (para ter tempo de observar progresso)
- **Fluxo:**
  1. Iniciar upload de PDF grande
  2. Observar barra de progresso
  3. Verificar atualizacoes em tempo real
  4. Aguardar conclusao
- **Resultado Esperado:**
  - Progresso atualizado periodicamente
  - Tempo estimado calculado
  - Status transitions: QUEUED → PROCESSING → REVIEWING

---

### CN-E2E-06 - Cancelar job em processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 - FA01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 2 minutos |

- **Pre-condicao:**
  - Job em processamento (50% completo)
- **Fluxo:**
  1. Acessar monitoramento de job
  2. Clicar em "Cancelar processamento"
  3. Confirmar cancelamento
  4. Verificar status = CANCELLED
- **Resultado Esperado:**
  - Job cancelado
  - Recursos temporarios limpos
  - Nenhuma pagina criada no livro

---

## Fluxos Criticos

### CN-E2E-07 - Upload de PDF grande (500 MB, 2000 paginas)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30 minutos |

- **Pre-condicao:**
  - PDF de 2000 paginas (no limite)
- **Fluxo:**
  1. Upload de PDF grande
  2. Aguardar processamento completo
  3. Verificar todas 2000 paginas extraidas
- **Resultado Esperado:**
  - Upload aceito (no limite)
  - 2000 paginas processadas com sucesso
  - Performance aceitavel

---

### CN-E2E-08 - Rejeicao de PDF muito grande (> 500 MB)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 1 minuto |

- **Pre-condicao:**
  - PDF de 600 MB (acima do limite)
- **Fluxo:**
  1. Tentar fazer upload
  2. Observar mensagem de erro
- **Resultado Esperado:**
  - Upload rejeitado
  - Mensagem "Arquivo excede tamanho maximo"
  - Nenhum job criado

---

### CN-E2E-09 - Recuperacao de job apos falha parcial

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC02 - FA02 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 5 minutos |

- **Pre-condicao:**
  - PDF com algumas paginas problematicas
- **Fluxo:**
  1. Upload de PDF
  2. Aguardar falha parcial
  3. Verificar paginas processadas com sucesso
  4. Verificar paginas marcadas como FAILED
  5. Decidir continuar ou corrigir
- **Resultado Esperado:**
  - Job com status PARTIAL_SUCCESS
  - Paginas boas extraidas
  - Paginas ruins marcadas

---

### CN-E2E-10 - Timeout de processamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 35 minutos |

- **Pre-condicao:**
  - PDF muito complexo que excede timeout
- **Fluxo:**
  1. Iniciar processamento
  2. Aguardar timeout (30 minutos)
  3. Verificar status = TIMEOUT
  4. Verificar progresso salvo
- **Resultado Esperado:**
  - Job marcado como TIMEOUT
  - Progresso parcial salvo
  - Opcao para retomar

---

## Integracao Real

### CN-E2E-11 - Isolamento de storage por tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC03 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 5 minutos |

- **Pre-condicao:**
  - Usuario do Tenant A
- **Fluxo:**
  1. Upload de PDF
  2. Verificar arquivos salvos em /storage/tenant-a/
  3. Verificar thumbnails em /storage/tenant-a/thumbnails/
  4. Confirmar que nenhum arquivo do Tenant B esta acessivel
- **Resultado Esperado:**
  - Todos arquivos em diretorio isolado por tenant
  - Nenhum vazamento de arquivos entre tenants

---

### CN-E2E-12 - Consistencia entre DB e storage

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC02, UC03, UC04 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 5 minutos |

- **Pre-condicao:**
  - Job completo com 100 paginas
- **Fluxo:**
  1. Processar upload
  2. Verificar registros no banco
  3. Verificar arquivos no storage
  4. Comparar thumbnails_url do DB com arquivos reais
- **Resultado Esperado:**
  - 100 registros no banco
  - 100 arquivos no storage
  - Todos os URLs validos e acessiveis

---

### CN-E2E-13 - Worker de background funcional

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-13 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 5 minutos |

- **Pre-condicao:**
  - Worker rodando
  - 3 jobs enfileirados
- **Fluxo:**
  1. Criar 3 jobs simultaneos
  2. Observar worker processando
  3. Verificar ordem de processamento (FIFO)
  4. Aguardar conclusao de todos
- **Resultado Esperado:**
  - Worker processa jobs em ordem
  - Nenhum deadlock
  - Todos jobs completados

---

## Seguranca E2E

### CN-E2E-14 - Bloqueio de acesso a job de outro tenant

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-14 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC05 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 2 minutos |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Job do Tenant B conhecido
- **Fluxo:**
  1. Tentar acessar URL: /bulk-upload/{job-id-tenant-b}
  2. Verificar resposta
- **Resultado Esperado:**
  - Pagina de erro 404 ou "Nao encontrado"
  - Nenhum dado do Tenant B exibido
  - Log de seguranca registrado

---

### CN-E2E-15 - Validacao de permissoes de usuario

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-15 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 1 minuto |

- **Pre-condicao:**
  - Usuario com role "Leitor" (sem permissao de bulk upload)
- **Fluxo:**
  1. Tentar acessar tela de upload em massa
  2. Verificar bloqueio
- **Resultado Esperado:**
  - Acesso negado
  - Mensagem "Voce nao tem permissao para esta acao"
  - Redirect para dashboard

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01-04 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01-04 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-04 | UC01, UC04 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-05 | UC05 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-07 | UC01, UC02 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-11 | UC02, UC03 | Integracao | Critica | Cypress + Storage Check |
| CN-E2E-12 | UC02-04 | Integracao | Critica | Cypress + DB Check |
| CN-E2E-14 | UC05 | Seguranca | Critica | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-015.1: Aceita PDF unico com livro completo | CN-E2E-01, CN-E2E-07 |
| RN-015.2: Split automatico em paginas | CN-E2E-01, CN-E2E-02 |
| RN-015.3: Revisao antes de confirmacao | CN-E2E-02, CN-E2E-03 |
| RN-015.4: Numeracao sequencial automatica | CN-E2E-01, CN-E2E-04 |
| RN-015.5: Processamento assincrono | CN-E2E-05, CN-E2E-13 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
