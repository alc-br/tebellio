# Cenarios de Teste Frontend - RF007

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF007 - Suspensao de Tenant
**UC Relacionado:** UC-RF007
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 6 | CN-FE-09 a CN-FE-14 |
| Borda (Comportamento Limite) | 3 | CN-FE-15 a CN-FE-17 |
| Acessibilidade | 2 | CN-FE-18 a CN-FE-19 |
| **TOTAL** | **19** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas).

---

## UC01 - Dialogo de Suspensao

### Cenarios Positivos

#### CN-FE-01 - Exibicao inicial do dialogo de suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Super Admin visualiza detalhes de tenant ativo
- **Dados de Entrada:** Click em botao "Suspender Tenant"
- **Acao:** Abrir modal de suspensao
- **Resultado Esperado:**
  - Modal aparece centralizado
  - Titulo: "Suspender Cartorio"
  - Select "Motivo" visivel com opcoes
  - Textarea "Observacoes" visivel (opcional)
  - Checkbox "Confirmo que desejo suspender" desmarcado
  - Botao "Cancelar" habilitado
  - Botao "Suspender" desabilitado (ate confirmar)

---

#### CN-FE-02 - Selecionar motivo de suspensao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal aberto
- **Dados de Entrada:** Selecionar "Inadimplencia"
- **Acao:** Escolher motivo no select
- **Resultado Esperado:**
  - Motivo selecionado visivel
  - Campo observacoes permanece opcional
  - Checkbox de confirmacao habilitado

---

#### CN-FE-03 - Selecionar motivo "Outro" torna observacao obrigatoria

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 - FA02 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal aberto
- **Dados de Entrada:** Selecionar "Outro"
- **Acao:** Escolher motivo "Outro"
- **Resultado Esperado:**
  - Campo observacoes fica com asterisco vermelho (*)
  - Placeholder muda para "Observacao obrigatoria"
  - Tooltip ou mensagem: "Especifique o motivo"

---

#### CN-FE-04 - Estado de loading ao suspender

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario preenchido e validado
- **Dados de Entrada:** Click em "Suspender"
- **Acao:** Submeter suspensao
- **Resultado Esperado:**
  - Botao "Suspender" fica desabilitado
  - Spinner aparece no botao
  - Texto muda para "Suspendendo..."
  - Campos do formulario ficam desabilitados
  - Modal nao pode ser fechado durante loading

---

#### CN-FE-05 - Feedback visual de suspensao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 200 OK
- **Dados de Entrada:** Response mock com sucesso
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Modal fecha automaticamente
  - Toast verde de sucesso aparece
  - Mensagem: "Cartorio suspenso com sucesso"
  - Badge do tenant muda para "SUSPENSO" (vermelho)
  - Dados atualizados na tela

---

#### CN-FE-06 - Exibir informacoes do tenant no dialogo

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal aberto
- **Dados de Entrada:** Tenant context
- **Acao:** Renderizar modal
- **Resultado Esperado:**
  - Nome do cartorio exibido
  - CNPJ exibido
  - Status atual exibido
  - Plano exibido
  - Warning: "Esta acao invalidara todas as sessoes ativas"

---

### Cenarios Negativos

#### CN-FE-09 - Validacao: Suspender sem marcar checkbox

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Motivo selecionado
- **Dados de Entrada:** Checkbox desmarcado
- **Acao:** Tentar clicar em "Suspender"
- **Resultado Esperado:**
  - Botao "Suspender" permanece desabilitado
  - OU mensagem de validacao aparece
  - Checkbox destacado em vermelho

---

#### CN-FE-10 - Exibir erro quando API retorna 400

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 400
- **Dados de Entrada:** Response mock com erro
- **Acao:** Processar erro
- **Resultado Esperado:**
  - Toast vermelho de erro aparece
  - Mensagem da API exibida
  - Modal permanece aberto
  - Formulario editavel
  - Botao "Suspender" habilitado novamente

---

#### CN-FE-11 - Exibir erro quando tenant ja suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API retorna 400 "Tenant ja suspenso"
- **Dados de Entrada:** Error response
- **Acao:** Exibir mensagem
- **Resultado Esperado:**
  - Alerta especifico: "Este cartorio ja esta suspenso"
  - Data da suspensao exibida
  - Modal fecha apos OK

---

## UC02 - Dialogo de Reativacao

### Cenarios Positivos

#### CN-FE-07 - Exibicao do dialogo de reativacao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** Tenant suspenso
- **Dados de Entrada:** Click em "Reativar Tenant"
- **Acao:** Abrir modal de reativacao
- **Resultado Esperado:**
  - Modal com titulo: "Reativar Cartorio"
  - Informacoes exibidas: Data suspensao, Dias suspenso, Motivo original
  - Campo observacao (opcional)
  - Botao "Reativar" habilitado
  - Warning: dias restantes ate arquivamento

---

#### CN-FE-08 - Feedback de reativacao bem-sucedida

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Critica |

- **Pre-condicao:** API retorna sucesso
- **Dados de Entrada:** Response 200 OK
- **Acao:** Processar resposta
- **Resultado Esperado:**
  - Toast verde: "Cartorio reativado com sucesso"
  - Badge muda para "ATIVO" (verde)
  - Botao "Suspender" aparece
  - Botao "Reativar" desaparece

---

### Cenarios Negativos

#### CN-FE-12 - Erro ao reativar tenant nao suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 - EX01 |
| **Prioridade** | Media |

- **Pre-condicao:** Tentativa de reativar tenant ativo
- **Dados de Entrada:** Error 400
- **Acao:** Exibir erro
- **Resultado Esperado:**
  - Alerta: "Apenas tenants suspensos podem ser reativados"
  - Modal fecha

---

## UC03 - Bloqueio de Login (Tela de Erro)

#### CN-FE-13 - Exibir tela de tenant suspenso ao tentar login

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Critica |

- **Pre-condicao:** Login retorna 403 "tenant_suspended"
- **Dados de Entrada:** Error response
- **Acao:** Exibir modal especial
- **Resultado Esperado:**
  - Modal de erro especial (diferente do erro comum)
  - Icone de "bloqueado" ou "suspenso"
  - Titulo: "Acesso Bloqueado"
  - Mensagem: "Seu cartorio esta temporariamente suspenso"
  - Informacoes de contato do suporte (email, telefone)
  - Botao "Entendi" fecha modal
  - Nao permite login

---

## UC04/UC05 - Indicadores de Status na UI

#### CN-FE-14 - Badge de status suspenso

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01, UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Tenant com status SUSPENDED
- **Dados de Entrada:** Dados do tenant
- **Acao:** Renderizar badge
- **Resultado Esperado:**
  - Badge vermelho com texto "SUSPENSO"
  - Tooltip ao passar mouse: "Suspenso desde {data}"
  - Icone de aviso

---

## Cenarios de Borda

#### CN-FE-15 - Observacao com 500 caracteres (limite)

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Modal de suspensao aberto
- **Dados de Entrada:** 500 caracteres
- **Acao:** Digitar no campo observacoes
- **Resultado Esperado:**
  - Campo aceita 500 caracteres
  - Contador exibido: "500/500"
  - Caracteres excedentes nao aceitos

---

#### CN-FE-16 - Timeout de requisicao

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API demora > 30s
- **Dados de Entrada:** Mock com delay
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Spinner permanece por 30s
  - Toast de erro: "Tempo esgotado. Tente novamente."
  - Modal permanece aberto
  - Botao habilitado para retry

---

#### CN-FE-17 - Multiplos cliques no botao Suspender

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Formulario valido
- **Dados de Entrada:** 5 clicks rapidos
- **Acao:** Clicar multiplas vezes
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce funciona

---

## Cenarios de Acessibilidade

#### CN-FE-18 - Navegacao por teclado no modal

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Pressionar Tab
- **Resultado Esperado:**
  - Foco vai para: Select motivo -> Textarea -> Checkbox -> Cancelar -> Suspender
  - ESC fecha modal
  - Enter no botao Suspender submete (se valido)

---

#### CN-FE-19 - Atributos ARIA no modal

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal renderizado
- **Dados de Entrada:** Inspecao DOM
- **Acao:** Verificar atributos
- **Resultado Esperado:**
  - Modal tem role="dialog"
  - aria-labelledby com titulo
  - aria-describedby com descricao
  - Botoes tem aria-label adequado
  - Campos obrigatorios com aria-required="true"

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework |
|---------|-----|-----------|------------|-----------|
| CN-FE-01 | UC01 | Positivo | Critica | Jest + RTL |
| CN-FE-02 | UC01 | Positivo | Alta | Jest + RTL |
| CN-FE-03 | UC01 | Positivo | Alta | Jest + RTL |
| CN-FE-04 | UC01 | Positivo | Alta | Jest + RTL |
| CN-FE-05 | UC01 | Positivo | Critica | Jest + MSW |
| CN-FE-07 | UC02 | Positivo | Critica | Jest + RTL |
| CN-FE-08 | UC02 | Positivo | Critica | Jest + MSW |
| CN-FE-09 | UC01 | Negativo | Alta | Jest + RTL |
| CN-FE-10 | UC01 | Negativo | Critica | Jest + MSW |
| CN-FE-13 | UC03 | Negativo | Critica | Jest + MSW |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
