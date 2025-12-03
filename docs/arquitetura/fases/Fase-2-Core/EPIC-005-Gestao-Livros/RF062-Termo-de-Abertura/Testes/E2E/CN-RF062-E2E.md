# Cenarios de Teste E2E - RF062

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF062 - Termo de Abertura
**UC Relacionado:** UC-RF062
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos Criticos | 4 | CN-E2E-06 a CN-E2E-09 |
| Integracao Real | 3 | CN-E2E-10 a CN-E2E-12 |
| **TOTAL** | **12** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Integracao real: Frontend + Backend + Banco de Dados + Geracao PDF.
> Foco: Fluxo Abrir Livro → Gerar Termo → Visualizar → Assinar → Reimprimir

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Fluxo completo: Abrir livro → Termo gerado automaticamente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 (Gerar Termo) |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario admin logado
  - Modelo de termo configurado para competencia
  - Tipo de livro e serie cadastrados
- **Fluxo:**
  1. Navegar para "Livros"
  2. Clicar em "Abrir Novo Livro"
  3. Preencher wizard (tipo, serie, dados)
  4. Clicar em "Criar Livro"
  5. Aguardar criacao do livro
  6. Sistema gera termo automaticamente (job em background)
  7. Aguardar geracao do termo (polling ate 30s)
  8. Acessar detalhes do livro
  9. Visualizar aba "Termos"
- **Resultado Esperado:**
  - Livro criado com sucesso
  - Termo de Abertura gerado automaticamente
  - Status do termo = PENDENTE_ASSINATURA
  - PDF gerado e disponivel
  - Termo aparece como pagina 0 do livro
  - Todas as variaveis substituidas corretamente

---

### CN-E2E-02 - Configurar modelo de termo

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 (Configurar Modelo) |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario admin logado
  - Competencia selecionada
- **Fluxo:**
  1. Navegar para "Configuracoes > Modelos > Termo Abertura"
  2. Selecionar competencia
  3. Sistema carrega editor de template
  4. Editar texto do modelo
  5. Inserir variaveis: {{NUMERO_LIVRO}}, {{TIPO_LIVRO}}, {{DATA_ABERTURA}}
  6. Clicar em "Preview"
  7. Visualizar exemplo gerado
  8. Clicar em "Salvar"
- **Resultado Esperado:**
  - Template salvo com sucesso
  - Preview mostra dados de exemplo corretos
  - Modelo disponivel para novos livros
  - Toast de sucesso exibido

---

### CN-E2E-03 - Visualizar termo gerado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC03 (Visualizar Termo) |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro com termo gerado
  - Usuario com acesso ao livro
- **Fluxo:**
  1. Navegar para detalhes do livro
  2. Clicar na aba "Termos"
  3. Clicar em "Termo de Abertura"
  4. Visualizador PDF abre
  5. Testar funcoes: zoom, download, informacoes
- **Resultado Esperado:**
  - PDF exibido corretamente
  - Visualizador com controles funcionais
  - Status de assinatura visivel (Pendente)
  - Opcao de download disponivel
  - Dados do termo corretos

---

### CN-E2E-04 - Assinar termo digitalmente

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 (Assinar Termo) |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 60s |

- **Pre-condicao:**
  - Termo gerado e pendente
  - Certificado digital configurado (mock para E2E)
  - Usuario com permissao de assinatura
- **Fluxo:**
  1. Acessar termo pendente
  2. Clicar em "Assinar Termo"
  3. Sistema solicita selecao de certificado
  4. Selecionar certificado de teste
  5. Informar PIN do certificado (mock)
  6. Sistema valida certificado
  7. Sistema aplica assinatura digital
  8. Aguardar processamento
  9. Sistema atualiza status
- **Resultado Esperado:**
  - Termo assinado digitalmente
  - Status muda para ASSINADO
  - Informacoes da assinatura visiveis (nome, data, certificado)
  - PDF com assinatura digital
  - Livro liberado para uso
  - Log de assinatura registrado

---

### CN-E2E-05 - Reimprimir termo assinado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 (Reimprimir Termo) |
| **Prioridade** | Media |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Termo assinado
- **Fluxo:**
  1. Visualizar termo assinado
  2. Clicar em "Imprimir"
  3. Selecionar opcoes: "Com QR Code"
  4. Confirmar impressao (mock)
- **Resultado Esperado:**
  - Dialogo de impressao aberto
  - PDF gerado com QR Code
  - Log de impressao registrado
  - Nenhuma alteracao no termo original

---

## Fluxos Criticos

### CN-E2E-06 - Termo gerado com modelo personalizado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 40s |

- **Pre-condicao:**
  - Admin logado
- **Fluxo:**
  1. Configurar modelo personalizado com variaveis especificas
  2. Salvar modelo
  3. Abrir novo livro na mesma competencia
  4. Aguardar geracao do termo
  5. Verificar PDF gerado
- **Resultado Esperado:**
  - Termo usa modelo personalizado
  - Todas as variaveis substituidas corretamente
  - Formatacao preservada

---

### CN-E2E-07 - Bloquear assinatura com certificado invalido

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Termo pendente
  - Certificado expirado (mock)
- **Fluxo:**
  1. Tentar assinar termo
  2. Selecionar certificado expirado
  3. Tentar processar assinatura
- **Resultado Esperado:**
  - Sistema bloqueia assinatura
  - Erro exibido: "Certificado invalido ou expirado"
  - Status permanece PENDENTE_ASSINATURA
  - Termo NAO assinado

---

### CN-E2E-08 - Bloquear assinatura com PIN incorreto

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC04 - EX02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Termo pendente
  - Certificado valido
- **Fluxo:**
  1. Tentar assinar termo
  2. Selecionar certificado
  3. Informar PIN incorreto (3 tentativas)
  4. Sistema valida
- **Resultado Esperado:**
  - Sistema permite 3 tentativas
  - Erro exibido: "PIN incorreto"
  - Apos 3 tentativas, bloqueia temporariamente
  - Status permanece PENDENTE_ASSINATURA

---

### CN-E2E-09 - Termo sem modelo configurado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Competencia sem modelo configurado
- **Fluxo:**
  1. Abrir livro em competencia sem modelo
  2. Sistema tenta gerar termo
- **Resultado Esperado:**
  - Livro criado normalmente
  - Termo NAO gerado
  - Alerta exibido: "Configure modelo de termo para esta competencia"
  - Admin pode gerar manualmente depois

---

## Integracao Real

### CN-E2E-10 - Integracao com RF061 (Abertura de Livro)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01 + RF061 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 35s |

- **Fluxo:**
  1. Abrir livro via RF061
  2. Sistema dispara evento "LIVRO_CRIADO"
  3. Job de geracao de termo escuta evento
  4. Termo gerado automaticamente
  5. Verificar vinculo livro-termo no banco
- **Resultado Esperado:**
  - Integracao perfeita RF061 → RF062
  - Termo vinculado como pagina 0 do livro
  - Evento registrado no log
  - Job executado com sucesso

---

### CN-E2E-11 - Integracao com RF002 (Competencias)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC01, UC02 + RF002 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Fluxo:**
  1. Criar competencia nova (RF002)
  2. Configurar modelo de termo para essa competencia
  3. Abrir livro na competencia
  4. Verificar que termo usa modelo correto
- **Resultado Esperado:**
  - Modelo vinculado a competencia
  - Termo gerado com dados da competencia
  - Variavel {{COMARCA}} preenchida corretamente

---

### CN-E2E-12 - Verificar assinatura (integracao com validador ICP-Brasil)

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Integracao |
| **UC Relacionado** | UC04 + RF046 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Fluxo:**
  1. Assinar termo com certificado
  2. Clicar em "Validar Assinatura"
  3. Sistema verifica assinatura digital
  4. Exibir detalhes da validacao
- **Resultado Esperado:**
  - Assinatura validada com sucesso
  - Dados do certificado exibidos
  - Status de validade (valido/revogado)
  - Link para validacao externa

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC02 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-03 | UC03 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-05 | UC05 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-06 | UC01, UC02 | Fluxo Critico | Alta | Cypress + DB Check |
| CN-E2E-07 | UC04 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-08 | UC04 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-09 | UC01 | Fluxo Critico | Media | Cypress/Playwright |
| CN-E2E-10 | UC01, RF061 | Integracao | Critica | Cypress + Event Check |
| CN-E2E-11 | UC01, UC02, RF002 | Integracao | Alta | Cypress + DB Check |
| CN-E2E-12 | UC04, RF046 | Integracao | Alta | Cypress + API Mock |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
