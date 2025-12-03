# Cenarios de Teste Frontend - RF063

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF063 - Fechamento de Livro
**UC Relacionado:** UC-RF063
**Tipo:** Frontend (Componentes/UI)

---

## Resumo de Cobertura

| Categoria | Quantidade | IDs |
|-----------|------------|-----|
| Positivos (Estados Visuais) | 8 | CN-FE-01 a CN-FE-08 |
| Negativos (Erros de UI) | 6 | CN-FE-09 a CN-FE-14 |
| Borda (Comportamento Limite) | 4 | CN-FE-15 a CN-FE-18 |
| Acessibilidade | 3 | CN-FE-19 a CN-FE-21 |
| **TOTAL** | **21** | - |

---

## Principio de Separacao

> **Frontend testa a INTERFACE e comportamento visual.**
> As validacoes de regra de negocio sao testadas no Backend.
> Aqui testamos: como a tela REAGE as respostas da API (mockadas com MSW).

---

## UC01 - Interface de Fechamento de Livro

### Cenarios Positivos (Estados Visuais)

#### CN-FE-01 - Exibir botao "Fechar Livro" apenas para livros abertos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-01 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Visualizando detalhes de um livro
- **Dados de Entrada:** Livro com status ABERTO
- **Acao:** Renderizar componente LivroDetalhes
- **Resultado Esperado:**
  - Botao "Fechar Livro" visivel e habilitado
  - Icone de cadeado/fechamento presente
  - Tooltip explicativo ao passar mouse
  - Para livro FECHADO: botao nao aparece

---

#### CN-FE-02 - Modal de confirmacao de fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-02 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Critica |

- **Pre-condicao:** Usuario clica em "Fechar Livro"
- **Dados de Entrada:** N/A
- **Acao:** Click no botao
- **Resultado Esperado:**
  - Modal abre com titulo "Fechar Livro"
  - Resumo do fechamento exibido (primeiro ato, ultimo ato, total)
  - Select de motivo obrigatorio
  - Textarea de observacao opcional
  - Botoes "Cancelar" e "Confirmar Fechamento"
  - Lista de pendencias se houver

---

#### CN-FE-03 - Exibir resumo antes do fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-03 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal de fechamento aberto
- **Dados de Entrada:** API mock retorna resumo
- **Acao:** Renderizar resumo
- **Resultado Esperado:**
  - Primeiro ato: "Ato 1 - 15/01/2024"
  - Ultimo ato: "Ato 500 - 01/12/2024"
  - Total de atos: 500
  - Folhas utilizadas: 450 de 500
  - Folhas em branco: 50
  - Formatacao clara e legivel

---

#### CN-FE-04 - Estado de loading durante fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-04 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Usuario confirma fechamento
- **Dados de Entrada:** Click em "Confirmar"
- **Acao:** Submeter requisicao
- **Resultado Esperado:**
  - Botao "Confirmar" desabilitado
  - Spinner visivel
  - Texto "Fechando livro..."
  - Modal permanece aberto durante loading
  - Campos do formulario desabilitados

---

#### CN-FE-05 - Feedback visual de fechamento bem-sucedido

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-05 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 200 OK
- **Dados de Entrada:** Response mock: { status: "FECHADO" }
- **Acao:** Processar resposta de sucesso
- **Resultado Esperado:**
  - Modal fecha
  - Toast de sucesso: "Livro fechado com sucesso"
  - Badge de status atualiza para "FECHADO"
  - Botao "Fechar Livro" desaparece
  - Botao "Reabrir Livro" aparece (se permitido)

---

#### CN-FE-06 - Exibir badge de status do livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-06 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Listagem de livros ou detalhes
- **Dados de Entrada:** Livro com diferentes status
- **Acao:** Renderizar badge
- **Resultado Esperado:**
  - ABERTO: Badge verde
  - FECHADO: Badge laranja
  - ARQUIVADO: Badge cinza
  - Icone correspondente em cada badge
  - Texto claro e legivel

---

#### CN-FE-07 - Visualizar termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-07 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro fechado com termo gerado
- **Dados de Entrada:** termo_encerramento_id
- **Acao:** Click em "Ver Termo"
- **Acao:** Modal/viewer de PDF abre
- **Resultado Esperado:**
  - PDF do termo carregado
  - Visualizador inline ou download
  - Informacoes do termo visiveis
  - Status de assinatura exibido

---

#### CN-FE-08 - Interface de reabertura de livro

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-08 |
| **Categoria** | Positivo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro FECHADO, usuario com permissao
- **Dados de Entrada:** Click em "Reabrir Livro"
- **Acao:** Abrir modal de reabertura
- **Resultado Esperado:**
  - Modal com titulo "Reabrir Livro"
  - Alerta de excepcionalidade visivel
  - Select de motivo obrigatorio
  - Textarea de justificativa obrigatoria
  - Upload de documento (se configurado)
  - Botoes "Cancelar" e "Solicitar Reabertura"

---

### Cenarios Negativos (Erros de UI)

#### CN-FE-09 - Exibir erro de pendencias

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-09 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 - EX01 |
| **Prioridade** | Critica |

- **Pre-condicao:** API mockada retorna 400 (pendencias)
- **Dados de Entrada:** Response: { pendencias: { atos_rascunho: [1, 2] } }
- **Acao:** Processar resposta de erro
- **Resultado Esperado:**
  - Modal permanece aberto
  - Alerta vermelho aparece
  - Mensagem: "Finalize os atos pendentes antes de fechar"
  - Lista de atos pendentes exibida (links clicaveis)
  - Botao "Confirmar" permanece habilitado para tentar novamente

---

#### CN-FE-10 - Validacao de motivo obrigatorio

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-10 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal de fechamento aberto
- **Dados de Entrada:** Usuario nao seleciona motivo
- **Acao:** Click em "Confirmar"
- **Resultado Esperado:**
  - Formulario NAO e submetido
  - Campo "Motivo" destacado em vermelho
  - Mensagem de erro abaixo do campo
  - Foco vai para o campo de motivo
  - Nenhuma requisicao enviada

---

#### CN-FE-11 - Erro de permissao ao fechar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-11 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** API mockada retorna 403
- **Dados de Entrada:** Response: { message: "Permissao negada" }
- **Acao:** Processar erro de permissao
- **Resultado Esperado:**
  - Modal fecha
  - Toast de erro: "Apenas administradores podem fechar livros"
  - Livro permanece ABERTO
  - UI nao atualiza

---

#### CN-FE-12 - Erro ao gerar termo de encerramento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-12 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC02 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro fechado, erro ao gerar termo
- **Dados de Entrada:** Erro 500 na geracao do termo
- **Acao:** Click em "Ver Termo"
- **Resultado Esperado:**
  - Mensagem de erro: "Erro ao carregar termo"
  - Botao "Tentar Novamente"
  - Link de suporte (se configurado)

---

#### CN-FE-13 - Validacao de justificativa na reabertura

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-13 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC03 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal de reabertura aberto
- **Dados de Entrada:** Justificativa vazia
- **Acao:** Click em "Solicitar"
- **Resultado Esperado:**
  - Formulario NAO submetido
  - Campo justificativa em vermelho
  - Mensagem: "Justificativa obrigatoria"
  - Contador de caracteres (minimo se houver)

---

#### CN-FE-14 - Erro de timeout no fechamento

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-14 |
| **Categoria** | Negativo |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** API mockada simula timeout
- **Dados de Entrada:** Requisicao demora > 30s
- **Acao:** Aguardar timeout
- **Resultado Esperado:**
  - Loading permanece visivel
  - Apos timeout: mensagem "Servidor indisponivel"
  - Botao "Tentar novamente"
  - Modal permanece aberto

---

## Cenarios de Borda

#### CN-FE-15 - Observacao muito longa

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-15 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Modal de fechamento
- **Dados de Entrada:** Observacao com 5000 caracteres
- **Acao:** Digitar no campo
- **Resultado Esperado:**
  - Contador de caracteres exibido
  - Limite maximo indicado
  - Validacao visual quando atingir limite
  - Truncamento ou bloqueio de digitacao

---

#### CN-FE-16 - Multiplos clicks no botao confirmar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-16 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Alta |

- **Pre-condicao:** Modal aberto, formulario valido
- **Dados de Entrada:** Multiplos clicks rapidos
- **Acao:** Clicar 5 vezes no botao
- **Resultado Esperado:**
  - Apenas 1 requisicao enviada
  - Botao desabilitado apos primeiro click
  - Debounce funciona corretamente

---

#### CN-FE-17 - Fechar modal sem salvar

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-17 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal com dados preenchidos
- **Dados de Entrada:** Click em "X" ou "Cancelar"
- **Acao:** Fechar modal
- **Resultado Esperado:**
  - Modal de confirmacao: "Descartar alteracoes?"
  - Opcoes: "Sim" e "Nao"
  - Se "Sim": modal fecha
  - Se "Nao": modal permanece aberto

---

#### CN-FE-18 - Carregar livro com muitos atos

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-18 |
| **Categoria** | Borda |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Livro com 10.000 atos
- **Dados de Entrada:** Resumo de fechamento
- **Acao:** Abrir modal
- **Resultado Esperado:**
  - Resumo carrega em < 2s
  - Numeros formatados corretamente (10.000)
  - Performance adequada
  - Sem travamento de UI

---

## Cenarios de Acessibilidade

#### CN-FE-19 - Navegacao por teclado no modal

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-19 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal aberto
- **Dados de Entrada:** Navegacao via Tab
- **Acao:** Navegar pelos elementos
- **Resultado Esperado:**
  - Ordem: Motivo -> Observacao -> Cancelar -> Confirmar
  - Foco visivel em cada elemento
  - ESC fecha o modal
  - Enter no botao confirma

---

#### CN-FE-20 - Labels e ARIA attributes

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-20 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Media |

- **Pre-condicao:** Modal renderizado
- **Dados de Entrada:** Inspecao de DOM
- **Acao:** Verificar atributos ARIA
- **Resultado Esperado:**
  - Modal tem role="dialog"
  - Campos tem aria-label ou label associado
  - Erros tem aria-live="polite"
  - Botao confirmar tem aria-busy durante loading

---

#### CN-FE-21 - Contraste e legibilidade

| Campo | Valor |
|-------|-------|
| **ID** | CN-FE-21 |
| **Categoria** | Acessibilidade |
| **UC Relacionado** | UC01 |
| **Prioridade** | Baixa |

- **Pre-condicao:** Tema padrao
- **Dados de Entrada:** Analise WCAG AA
- **Acao:** Verificar contraste
- **Resultado Esperado:**
  - Badges de status visiveis para daltonicos
  - Contraste minimo 4.5:1
  - Texto legivel em fundo

---

## Matriz de Rastreabilidade

| Cenario | UC | Categoria | Prioridade | Framework Sugerido |
|---------|-----|-----------|------------|-------------------|
| CN-FE-01 | UC01 | Positivo | Alta | Jest + RTL |
| CN-FE-02 | UC01 | Positivo | Critica | Jest + RTL |
| CN-FE-03 | UC01 | Positivo | Alta | Jest + MSW |
| CN-FE-04 | UC01 | Positivo | Alta | Jest + MSW |
| CN-FE-05 | UC01 | Positivo | Alta | Jest + MSW |
| CN-FE-09 | UC01 | Negativo | Critica | Jest + MSW |
| CN-FE-10 | UC01 | Negativo | Alta | Jest + RTL |
| CN-FE-19 | UC01 | Acessibilidade | Media | Jest + userEvent |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
