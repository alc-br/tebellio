# Casos de Uso - RF072

**Versao:** 1.0
**Data:** 2025-11-30
**RF Relacionado:** RF072 - Validacao de Paginacao
**Status:** Planejamento

---

## Indice de Casos de Uso

| UC | Nome | Descricao |
|----|------|-----------|
| UC01 | Validar Insercao Simplex | Sistema valida insercao em livro simples |
| UC02 | Validar Insercao Duplex | Sistema valida sequencia frente-verso |
| UC03 | Detectar Lacunas de Paginacao | Sistema identifica paginas faltantes |
| UC04 | Corrigir Sequencia de Paginas | Admin ajusta numeracao de paginas |

---

## UC01 - Validar Insercao Simplex

### Descricao
Sistema valida insercao de paginas em livro configurado como Simplex (apenas frente).

### Atores
- Sistema (automatico)
- Usuario (upload de pagina)

### Pre-condicoes
- Livro configurado como SIMPLEX
- Usuario inserindo nova pagina

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario envia imagem de pagina | - |
| 2 | - | Identifica modo do livro (SIMPLEX) |
| 3 | - | Valida que nao e marcada como "Verso" |
| 4 | - | Calcula proxima pagina disponivel |
| 5 | - | Associa pagina ao numero correto |
| 6 | - | Confirma insercao |

### Regras Simplex

| Regra | Descricao |
|-------|-----------|
| Apenas Frente | Cada folha = 1 pagina |
| Sem Verso | Nao aceita marcacao de verso |
| Sequencial | Paginas em ordem crescente |
| Folha = Pagina | Numero da folha = numero da pagina |

### Calculo de Paginacao

```
SIMPLEX:
Folha 1 = Pagina 1
Folha 2 = Pagina 2
Folha 3 = Pagina 3

Insercao: proxima_pagina = ultima_pagina + 1
```

### Fluxos Alternativos

**FA01 - Insercao em Posicao Especifica**
- **Condicao:** Usuario indica numero de pagina
- **Acao:** Sistema valida se posicao esta disponivel

### Excecoes

**EX01 - Tentativa de Verso**
- **Condicao:** Usuario marca pagina como verso
- **Acao:** Sistema rejeita "Livro simplex nao aceita verso"

**EX02 - Pagina Ja Existe**
- **Condicao:** Numero de pagina ja ocupado
- **Acao:** Sistema solicita outro numero ou sobrescrita

### Pos-condicoes
- Pagina inserida corretamente
- Numeracao mantida

### Regras de Negocio Aplicaveis
- RN-072.1: Simplex nao aceita verso

---

## UC02 - Validar Insercao Duplex

### Descricao
Sistema valida insercao de paginas em livro configurado como Duplex (frente e verso).

### Atores
- Sistema (automatico)
- Usuario (upload de pagina)

### Pre-condicoes
- Livro configurado como DUPLEX
- Usuario inserindo nova pagina

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Usuario envia imagem de pagina | - |
| 2 | - | Identifica modo do livro (DUPLEX) |
| 3 | - | Solicita tipo: Frente ou Verso |
| 4 | Usuario indica tipo | - |
| 5 | - | Valida sequencia frente-verso |
| 6 | - | Calcula numero da pagina |
| 7 | - | Associa pagina a folha |
| 8 | - | Confirma insercao |

### Regras Duplex

| Regra | Descricao |
|-------|-----------|
| Frente-Verso | Cada folha = 2 paginas |
| Sequencia | Frente antes do verso da mesma folha |
| Par/Impar | Frente = impar, Verso = par |
| Flexivel | Permite pular verso (em branco) |

### Calculo de Paginacao

```
DUPLEX:
Folha 1: Pagina 1 (Frente), Pagina 2 (Verso)
Folha 2: Pagina 3 (Frente), Pagina 4 (Verso)
Folha 3: Pagina 5 (Frente), Pagina 6 (Verso)

Formulas:
- pagina_frente = (folha - 1) * 2 + 1
- pagina_verso = folha * 2
- folha_da_pagina = ceil(pagina / 2)
```

### Estados de Folha

| Estado | Frente | Verso |
|--------|--------|-------|
| Vazia | - | - |
| Parcial | X | - |
| Completa | X | X |
| Verso em Branco | X | (marcado em branco) |

### Fluxos Alternativos

**FA01 - Verso em Branco**
- **Condicao:** Usuario indica verso em branco
- **Acao:** Sistema marca verso como "EM_BRANCO", avanca

**FA02 - Insercao de Verso Pendente**
- **Condicao:** Frente existe, verso faltando
- **Acao:** Sistema solicita verso antes de nova frente

### Excecoes

**EX01 - Verso sem Frente**
- **Condicao:** Tentativa de inserir verso sem frente
- **Acao:** Sistema bloqueia "Insira a frente primeiro"

**EX02 - Frente Duplicada**
- **Condicao:** Folha ja tem frente
- **Acao:** Sistema solicita confirmacao de substituicao

**EX03 - Sequencia Quebrada**
- **Condicao:** Tentativa de pular folhas
- **Acao:** Sistema alerta sobre lacuna

### Pos-condicoes
- Pagina inserida
- Sequencia frente-verso validada

### Regras de Negocio Aplicaveis
- RN-072.2: Duplex exige sequencia frente-verso
- RN-072.3: Permite verso em branco

---

## UC03 - Detectar Lacunas de Paginacao

### Descricao
Sistema identifica paginas faltantes na sequencia de um livro.

### Atores
- Sistema (automatico/periodico)
- Administrador (sob demanda)

### Pre-condicoes
- Livro existe
- Usuario com permissao de visualizacao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa "Verificar Integridade" | - |
| 2 | - | Analisa sequencia de paginas |
| 3 | - | Identifica lacunas |
| 4 | - | Gera relatorio de inconsistencias |
| 5 | - | Exibe resultado |

### Tipos de Lacunas

| Tipo | Descricao | Severidade |
|------|-----------|------------|
| PAGINA_FALTANTE | Numero pulado na sequencia | Alta |
| VERSO_FALTANTE | Folha sem verso (duplex) | Media |
| ORDEM_INCORRETA | Paginas fora de ordem | Alta |
| DUPLICIDADE | Mesmo numero duas vezes | Critica |

### Relatorio de Lacunas

```
Verificacao de Integridade - Livro A-001

Status: INCONSISTENCIAS ENCONTRADAS

Lacunas Detectadas:
- Pagina 15: FALTANTE
- Pagina 22: VERSO FALTANTE (Folha 11)
- Paginas 45-46: FALTANTES

Recomendacoes:
- Digitalizar pagina 15
- Inserir verso da folha 11 ou marcar em branco
- Verificar paginas 45-46
```

### Fluxos Alternativos

**FA01 - Verificacao Automatica**
- **Condicao:** Configuracao de verificacao periodica
- **Acao:** Sistema executa e envia relatorio

**FA02 - Ignorar Lacuna**
- **Condicao:** Admin marca lacuna como intencional
- **Acao:** Sistema registra justificativa

### Excecoes

Nenhuma

### Pos-condicoes
- Relatorio gerado
- Lacunas identificadas

### Regras de Negocio Aplicaveis
- RN-072.4: Deteccao de inconsistencias

---

## UC04 - Corrigir Sequencia de Paginas

### Descricao
Administrador corrige problemas de numeracao ou sequencia de paginas.

### Atores
- Administrador do Cartorio

### Pre-condicoes
- Lacunas ou inconsistencias detectadas
- Usuario com permissao de administracao

### Fluxo Principal

| Passo | Ator | Sistema |
|-------|------|---------|
| 1 | Admin acessa pagina com problema | - |
| 2 | Clica em "Corrigir Numeracao" | - |
| 3 | - | Exibe opcoes de correcao |
| 4 | Admin seleciona tipo de correcao | - |
| 5 | - | Aplica correcao |
| 6 | - | Recalcula numeracao subsequente |
| 7 | - | Registra auditoria |
| 8 | - | Exibe resultado |

### Tipos de Correcao

| Correcao | Descricao |
|----------|-----------|
| INSERIR_PAGINA | Adiciona pagina faltante |
| RENUMERAR | Ajusta numero de pagina |
| MARCAR_BRANCO | Marca como pagina em branco |
| REMOVER | Remove pagina duplicada |
| REORDENAR | Reorganiza sequencia |

### Wizard de Correcao

```
Correcao de Paginacao - Livro A-001

Problema: Pagina 15 faltante

Opcoes:
( ) Inserir imagem da pagina 15
( ) Marcar pagina 15 como em branco
( ) Renumerar paginas subsequentes (15 -> 14, etc)
( ) Registrar como lacuna intencional

Justificativa: _______________
```

### Impacto da Correcao

| Tipo | Impacto |
|------|---------|
| Renumeracao | Atualiza todos os registros subsequentes |
| Insercao | Adiciona sem alterar existentes |
| Marcacao | Apenas marca, sem alteracao fisica |

### Fluxos Alternativos

**FA01 - Correcao em Lote**
- **Condicao:** Multiplas paginas com problema
- **Acao:** Sistema permite corrigir varias de uma vez

### Excecoes

**EX01 - Correcao Invalida**
- **Condicao:** Correcao criaria nova inconsistencia
- **Acao:** Sistema bloqueia e explica

### Pos-condicoes
- Sequencia corrigida
- Auditoria registrada

### Regras de Negocio Aplicaveis
- RN-072.4: Correcoes auditadas

---

## Matriz de Rastreabilidade

| Caso de Uso | Regras de Negocio | Pre-requisitos | Cenarios de Teste |
|-------------|-------------------|----------------|-------------------|
| UC01 | RN-072.1 | RF061 | CN01-CN10 |
| UC02 | RN-072.2, RN-072.3 | RF061 | CN11-CN25 |
| UC03 | RN-072.4 | UC01, UC02 | CN26-CN35 |
| UC04 | RN-072.4 | UC03 | CN36-CN45 |

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-11-30 | Agente Architect | Versao inicial |
