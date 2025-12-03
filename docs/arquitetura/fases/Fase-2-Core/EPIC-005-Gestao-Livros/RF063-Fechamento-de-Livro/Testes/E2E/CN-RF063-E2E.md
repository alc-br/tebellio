# Cenarios de Teste E2E - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**UC Relacionado:** UC-RF063
**Tipo:** End-to-End (Ponta a Ponta)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Happy Path (Fluxo Feliz) | 5 | CN-E2E-01 a CN-E2E-05 |
| Fluxos Criticos | 4 | CN-E2E-06 a CN-E2E-09 |
| Seguranca E2E | 3 | CN-E2E-10 a CN-E2E-12 |
| **TOTAL** | **12** | - |

---

## Principio de Separacao E2E

> **E2E testa o FLUXO COMPLETO, de ponta a ponta.**
> Foco em "Happy Path" e fluxos criticos.
> Integracao real: Frontend + Backend + Banco de Dados.
> Nao mocka nada - usa ambiente real (ou staging).

---

## Happy Path (Fluxo Feliz)

### CN-E2E-01 - Fluxo completo: abrir livro → adicionar atos → fechar → verificar bloqueio

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-01 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Usuario admin logado
  - Sistema com dados de teste
- **Fluxo:**
  1. Navegar para "Livros"
  2. Criar novo livro
  3. Adicionar 3 atos ao livro
  4. Navegar para detalhes do livro
  5. Clicar em "Fechar Livro"
  6. Preencher motivo e observacao
  7. Confirmar fechamento
  8. Verificar badge "FECHADO"
  9. Tentar adicionar novo ato
  10. Verificar bloqueio
- **Resultado Esperado:**
  - Livro fechado com sucesso
  - Termo de encerramento gerado
  - Novas insercoes bloqueadas
  - Mensagem clara de bloqueio

---

### CN-E2E-02 - Fechar livro com motivo LIMITE_FOLHAS

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-02 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro com folhas_utilizadas = total_folhas
- **Fluxo:**
  1. Navegar para livro com limite atingido
  2. Clicar em "Fechar Livro"
  3. Selecionar motivo "LIMITE_FOLHAS"
  4. Ver resumo (folhas_em_branco = 0)
  5. Confirmar fechamento
- **Resultado Esperado:**
  - Livro fechado
  - Termo indica limite atingido
  - Resumo correto

---

### CN-E2E-03 - Visualizar e baixar termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-03 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC02 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro fechado com termo gerado
- **Fluxo:**
  1. Navegar para detalhes do livro fechado
  2. Clicar em "Ver Termo de Encerramento"
  3. Verificar PDF exibido
  4. Verificar dados do termo (primeiro ato, ultimo ato, totais)
  5. Baixar PDF
- **Resultado Esperado:**
  - PDF gerado corretamente
  - Variaveis substituidas
  - Download funciona
  - Dados corretos no termo

---

### CN-E2E-04 - Retificar ato em livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-04 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC04 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 25s |

- **Pre-condicao:**
  - Livro fechado com atos
- **Fluxo:**
  1. Navegar para livro fechado
  2. Acessar lista de atos
  3. Selecionar um ato
  4. Clicar em "Retificar"
  5. Preencher tipo, fundamento, descricao
  6. Confirmar retificacao
  7. Verificar retificacao criada e vinculada
- **Resultado Esperado:**
  - Retificacao permitida
  - Vinculada ao ato original
  - Livro permanece FECHADO
  - Retificacao visivel no historico do ato

---

### CN-E2E-05 - Arquivar livro fechado

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-05 |
| **Categoria** | Happy Path |
| **UC Relacionado** | UC05 |
| **Prioridade** | Media |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro fechado ha mais de 1 ano (ou prazo configurado)
- **Fluxo:**
  1. Navegar para livro fechado antigo
  2. Clicar em "Arquivar Livro"
  3. Confirmar arquivamento
  4. Verificar status alterado para ARQUIVADO
  5. Verificar que consulta ainda e permitida
- **Resultado Esperado:**
  - Livro arquivado
  - Consulta permitida
  - Retificacao ainda permitida
  - Reabertura bloqueada

---

## Fluxos Criticos

### CN-E2E-06 - Bloquear fechamento com atos pendentes

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-06 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Livro com atos em status RASCUNHO
- **Fluxo:**
  1. Navegar para livro com pendencias
  2. Clicar em "Fechar Livro"
  3. Modal abre mostrando resumo
  4. Lista de pendencias visivel (2 atos em rascunho)
  5. Tentar confirmar fechamento
  6. Verificar erro
- **Resultado Esperado:**
  - Mensagem "Finalize os atos pendentes antes de fechar"
  - Lista de atos pendentes exibida
  - Links para atos clicaveis
  - Fechamento bloqueado

---

### CN-E2E-07 - Reabrir livro com autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-07 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 30s |

- **Pre-condicao:**
  - Livro fechado
  - Usuario com permissao de reabertura
  - Autorizacao criada e aprovada
- **Fluxo:**
  1. Navegar para livro fechado
  2. Clicar em "Reabrir Livro"
  3. Modal abre com alerta de excepcionalidade
  4. Selecionar motivo "ERRO_FECHAMENTO"
  5. Preencher justificativa detalhada
  6. Selecionar autorizacao aprovada
  7. Confirmar reabertura
  8. Verificar status alterado para ABERTO
  9. Verificar termo de encerramento invalidado
- **Resultado Esperado:**
  - Livro reaberto
  - Status ABERTO
  - Termo invalidado
  - Log de auditoria criado
  - Novas insercoes permitidas

---

### CN-E2E-08 - Bloquear reabertura sem autorizacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-08 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Livro fechado
  - Sistema configurado para exigir autorizacao
- **Fluxo:**
  1. Navegar para livro fechado
  2. Clicar em "Reabrir Livro"
  3. Preencher motivo e justificativa
  4. NAO selecionar autorizacao
  5. Tentar confirmar
- **Resultado Esperado:**
  - Erro: "Autorizacao de nivel superior necessaria"
  - Livro permanece FECHADO
  - Solicitacao de autorizacao pode ser criada

---

### CN-E2E-09 - Bloquear arquivamento de livro aberto

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-09 |
| **Categoria** | Fluxo Critico |
| **UC Relacionado** | UC05 - EX01 |
| **Prioridade** | Alta |
| **Tempo Esperado** | < 10s |

- **Pre-condicao:**
  - Livro com status ABERTO
- **Fluxo:**
  1. Navegar para livro aberto
  2. Verificar que botao "Arquivar" NAO aparece
  3. Tentar acessar URL direta /api/livros/{id}/arquivar (dev tools)
- **Resultado Esperado:**
  - Botao "Arquivar" nao visivel para livros abertos
  - API retorna erro se forcar
  - Mensagem: "Apenas livros fechados podem ser arquivados"

---

## Seguranca E2E

### CN-E2E-10 - Isolamento multi-tenant no fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-10 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 20s |

- **Pre-condicao:**
  - Usuario do Tenant A logado
  - Livro do Tenant B conhecido
- **Fluxo:**
  1. Login como usuario do Tenant A
  2. Tentar acessar URL direta: /livros/{id-tenant-b}
  3. Verificar bloqueio
  4. Verificar log de seguranca (DB ou API)
- **Resultado Esperado:**
  - Pagina de erro 404
  - Nenhum dado do Tenant B exposto
  - Log de seguranca CRITICO registrado
  - Livro do Tenant B NAO acessivel

---

### CN-E2E-11 - Isolamento no termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-11 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario Tenant A
  - Termo do Tenant B
- **Fluxo:**
  1. Login como Tenant A
  2. Tentar acessar URL: /termos/{id-tenant-b}
  3. Verificar bloqueio
- **Resultado Esperado:**
  - Erro 404
  - PDF do Tenant B NAO exibido
  - tenant_id validado

---

### CN-E2E-12 - Validacao de permissao ao fechar

| Campo | Valor |
|-------|-------|
| **ID** | CN-E2E-12 |
| **Categoria** | Seguranca |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |
| **Tempo Esperado** | < 15s |

- **Pre-condicao:**
  - Usuario com role OPERADOR (sem permissao de fechamento)
- **Fluxo:**
  1. Login como operador
  2. Navegar para livro aberto
  3. Verificar que botao "Fechar Livro" NAO aparece
  4. Tentar forcar via URL/API (dev tools)
- **Resultado Esperado:**
  - Botao nao visivel
  - API retorna 403 Forbidden
  - Mensagem: "Apenas administradores podem fechar livros"
  - Livro NAO fechado

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Ferramenta Sugerida |
|---------|-----|-----------|------------|---------------------|
| CN-E2E-01 | UC01 | Happy Path | Critica | Cypress/Playwright |
| CN-E2E-02 | UC01 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-03 | UC02 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-04 | UC04 | Happy Path | Alta | Cypress/Playwright |
| CN-E2E-05 | UC05 | Happy Path | Media | Cypress/Playwright |
| CN-E2E-06 | UC01 | Fluxo Critico | Critica | Cypress/Playwright |
| CN-E2E-07 | UC03 | Fluxo Critico | Alta | Cypress/Playwright |
| CN-E2E-10 | UC01 | Seguranca | Critica | Cypress + DB Check |
| CN-E2E-11 | UC02 | Seguranca | Critica | Cypress + DB Check |
| CN-E2E-12 | UC01 | Seguranca | Critica | Cypress/Playwright |

---

## Cobertura de Requisitos

| Regra de Negocio | Cenarios E2E que Cobrem |
|------------------|-------------------------|
| RN-063.1: Fechamento impede novas insercoes | CN-E2E-01, CN-E2E-06 |
| RN-063.2: Retificacoes permitidas | CN-E2E-04 |
| RN-063.3: Termo de encerramento obrigatorio | CN-E2E-03 |
| RN-063.5: Reabertura excepcional | CN-E2E-07, CN-E2E-08 |
| Multi-tenant | CN-E2E-10, CN-E2E-11 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
