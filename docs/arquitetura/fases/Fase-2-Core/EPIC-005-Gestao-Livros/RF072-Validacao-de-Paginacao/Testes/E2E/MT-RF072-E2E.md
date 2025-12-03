# Matriz de Testes E2E - RF072

**Versao:** 1.0
**Data:** 2025-12-01
**RF Relacionado:** RF072 - Validacao de Paginacao
**UC Relacionado:** UC-RF072
**Tipo:** E2E (End-to-End)

---

## Resumo Executivo

| Metrica | Valor |
|---------|-------|
| Total de Cenarios | 17 |
| Total de Test Cases | 17 |
| Cobertura de UCs | 4/4 (100%) |
| Prioridade Critica | 8 |
| Prioridade Alta | 7 |
| Prioridade Media | 2 |
| Tempo Total Estimado | 71 minutos |

---

## Matriz de Rastreabilidade: UC x Cenarios x Test Cases

| UC | Cenario | Test Case | Categoria | Prioridade | Tempo |
|----|---------|-----------|-----------|------------|-------|
| UC01 | CN-E2E-01 | TC-E2E-01 | Happy Path | Critica | 3 min |
| UC01 | CN-E2E-02 | TC-E2E-02 | Happy Path | Critica | 4 min |
| UC01 | CN-E2E-03 | TC-E2E-03 | Happy Path | Alta | 2 min |
| UC01 | CN-E2E-09 | TC-E2E-09 | Validacao | Critica | 1 min |
| UC01 | CN-E2E-13 | TC-E2E-13 | Validacao | Alta | 2 min |
| UC01 | CN-E2E-14 | TC-E2E-14 | Fluxo Completo | Alta | 10 min |
| UC02 | CN-E2E-04 | TC-E2E-04 | Happy Path | Critica | 4 min |
| UC02 | CN-E2E-05 | TC-E2E-05 | Happy Path | Alta | 3 min |
| UC02 | CN-E2E-06 | TC-E2E-06 | Happy Path | Alta | 5 min |
| UC02 | CN-E2E-10 | TC-E2E-10 | Validacao | Critica | 2 min |
| UC02 | CN-E2E-11 | TC-E2E-11 | Validacao | Alta | 2 min |
| UC02 | CN-E2E-12 | TC-E2E-12 | Validacao | Media | 2 min |
| UC02 | CN-E2E-15 | TC-E2E-15 | Fluxo Completo | Alta | 12 min |
| UC02 | CN-E2E-17 | TC-E2E-17 | Fluxo Completo | Alta | 6 min |
| UC03 | CN-E2E-07 | TC-E2E-07 | Happy Path | Critica | 3 min |
| UC03 | CN-E2E-08 | TC-E2E-08 | Happy Path | Alta | 2 min |
| UC03, UC04 | CN-E2E-16 | TC-E2E-16 | Fluxo Completo | Critica | 8 min |

---

## Cobertura por Caso de Uso

### UC01 - Validar Insercao Simplex

| Aspecto Testado | Cenarios | Cobertura |
|-----------------|----------|-----------|
| Criar livro simplex | CN-E2E-01 | 100% |
| Inserir primeira pagina | CN-E2E-01 | 100% |
| Inserir paginas sequenciais | CN-E2E-02 | 100% |
| Visualizar paginacao | CN-E2E-03 | 100% |
| Bloquear verso | CN-E2E-09 | 100% |
| Prevenir duplicidade | CN-E2E-13 | 100% |
| Fluxo completo 10 paginas | CN-E2E-14 | 100% |
| **Total** | **6 cenarios** | **100%** |

#### Fluxos Testados UC01

```
┌─────────────────────────────────────────────┐
│ UC01 - SIMPLEX                              │
├─────────────────────────────────────────────┤
│ [TC-E2E-01] Criar livro → Inserir 1a pag   │
│ [TC-E2E-02] Inserir sequencia (3 pags)     │
│ [TC-E2E-03] Visualizar grid de paginacao   │
│ [TC-E2E-09] Validar bloqueio de verso      │
│ [TC-E2E-13] Prevenir duplicidade           │
│ [TC-E2E-14] Fluxo completo 10 paginas      │
└─────────────────────────────────────────────┘
```

---

### UC02 - Validar Insercao Duplex

| Aspecto Testado | Cenarios | Cobertura |
|-----------------|----------|-----------|
| Criar livro duplex | CN-E2E-04 | 100% |
| Inserir frente e verso | CN-E2E-04 | 100% |
| Marcar verso em branco | CN-E2E-05 | 100% |
| Inserir multiplas folhas | CN-E2E-06 | 100% |
| Bloquear verso sem frente | CN-E2E-10 | 100% |
| Alertar ao pular folha | CN-E2E-11 | 100% |
| Exibir calculo de paginacao | CN-E2E-12 | 100% |
| Fluxo completo 5 folhas | CN-E2E-15 | 100% |
| Marcar em branco e continuar | CN-E2E-17 | 100% |
| **Total** | **9 cenarios** | **100%** |

#### Fluxos Testados UC02

```
┌──────────────────────────────────────────────┐
│ UC02 - DUPLEX                                │
├──────────────────────────────────────────────┤
│ [TC-E2E-04] Criar → Frente → Verso          │
│ [TC-E2E-05] Marcar verso em branco          │
│ [TC-E2E-06] Inserir 3 folhas completas      │
│ [TC-E2E-10] Bloquear verso sem frente       │
│ [TC-E2E-11] Alertar lacuna ao pular folha   │
│ [TC-E2E-12] Exibir calculo automatico       │
│ [TC-E2E-15] Fluxo completo 5 folhas         │
│ [TC-E2E-17] Branco → Continuar insercao     │
└──────────────────────────────────────────────┘
```

---

### UC03 - Detectar Lacunas de Paginacao

| Aspecto Testado | Cenarios | Cobertura |
|-----------------|----------|-----------|
| Executar verificacao | CN-E2E-07 | 100% |
| Detectar pagina faltante | CN-E2E-07 | 100% |
| Detectar verso faltante | CN-E2E-08 | 100% |
| Exibir alerta automatico | CN-E2E-08 | 100% |
| Gerar relatorio | CN-E2E-07 | 100% |
| Fluxo de correcao | CN-E2E-16 | 100% |
| **Total** | **3 cenarios** | **100%** |

---

### UC04 - Corrigir Sequencia de Paginas

| Aspecto Testado | Cenarios | Cobertura |
|-----------------|----------|-----------|
| Inserir pagina faltante | CN-E2E-16 | 100% |
| Validar correcao | CN-E2E-16 | 100% |
| Registrar auditoria | CN-E2E-16 | 100% |
| **Total** | **1 cenario** | **100%** |

---

## Matriz de Prioridades

### Testes Criticos (Execucao Obrigatoria)

| ID | Descricao | UC | Tempo |
|----|-----------|-----|-------|
| TC-E2E-01 | Criar livro simplex e inserir primeira pagina | UC01 | 3 min |
| TC-E2E-02 | Inserir sequencia de paginas em simplex | UC01 | 4 min |
| TC-E2E-04 | Criar livro duplex e inserir frente e verso | UC02 | 4 min |
| TC-E2E-07 | Executar verificacao de integridade | UC03 | 3 min |
| TC-E2E-09 | Bloquear insercao de verso em simplex | UC01 | 1 min |
| TC-E2E-10 | Impedir verso sem frente em duplex | UC02 | 2 min |
| TC-E2E-16 | Detectar e corrigir lacuna | UC03, UC04 | 8 min |

**Subtotal Criticos:** 7 testes, 25 minutos

---

### Testes de Alta Prioridade

| ID | Descricao | UC | Tempo |
|----|-----------|-----|-------|
| TC-E2E-03 | Visualizar paginacao simplex | UC01 | 2 min |
| TC-E2E-05 | Marcar verso como em branco | UC02 | 3 min |
| TC-E2E-06 | Inserir multiplas folhas duplex | UC02 | 5 min |
| TC-E2E-08 | Alerta de verso faltante | UC03 | 2 min |
| TC-E2E-11 | Alerta ao pular folha | UC02 | 2 min |
| TC-E2E-13 | Prevenir pagina duplicada | UC01 | 2 min |
| TC-E2E-14 | Fluxo completo simplex 10 paginas | UC01 | 10 min |
| TC-E2E-15 | Fluxo completo duplex 5 folhas | UC02 | 12 min |
| TC-E2E-17 | Marcar em branco e continuar | UC02 | 6 min |

**Subtotal Alta:** 9 testes, 44 minutos

---

### Testes de Media Prioridade

| ID | Descricao | UC | Tempo |
|----|-----------|-----|-------|
| TC-E2E-12 | Exibir calculo de paginacao duplex | UC02 | 2 min |

**Subtotal Media:** 1 teste, 2 minutos

---

## Matriz de Cobertura de Regras de Negocio

| Regra de Negocio | Cenarios | Test Cases | Status |
|------------------|----------|------------|--------|
| RN-072.1: Simplex nao aceita verso | CN-E2E-01, CN-E2E-09 | TC-E2E-01, TC-E2E-09 | Coberto |
| RN-072.2: Duplex exige sequencia frente-verso | CN-E2E-04, CN-E2E-10 | TC-E2E-04, TC-E2E-10 | Coberto |
| RN-072.3: Permite verso em branco | CN-E2E-05, CN-E2E-17 | TC-E2E-05, TC-E2E-17 | Coberto |
| RN-072.4: Deteccao de inconsistencias | CN-E2E-07, CN-E2E-08, CN-E2E-16 | TC-E2E-07, TC-E2E-08, TC-E2E-16 | Coberto |

**Cobertura de RNs:** 4/4 (100%)

---

## Matriz de Dados de Teste

### Fixtures Necessarias

| Fixture | Tipo | Quantidade | Uso |
|---------|------|------------|-----|
| pagina-01.jpg a pagina-10.jpg | Imagem | 10 | TC-E2E-01, TC-E2E-02, TC-E2E-14 |
| frente-01.jpg a frente-05.jpg | Imagem | 5 | TC-E2E-04, TC-E2E-06, TC-E2E-15 |
| verso-01.jpg a verso-05.jpg | Imagem | 5 | TC-E2E-04, TC-E2E-06, TC-E2E-15 |
| folha-N-frente.jpg | Imagem | 10 | TC-E2E-06, TC-E2E-15 |
| folha-N-verso.jpg | Imagem | 10 | TC-E2E-06, TC-E2E-15 |
| pagina-04.jpg | Imagem | 1 | TC-E2E-16 (correcao de lacuna) |
| pagina-05-dup.jpg | Imagem | 1 | TC-E2E-13 (teste de duplicidade) |

**Total de Fixtures:** 42 imagens

---

### Dados de Seed

#### Livro Simplex Basico

```json
{
  "tipo": "livro_simplex_basico",
  "dados": {
    "titulo": "Livro Teste Simplex",
    "modo_paginacao": "SIMPLEX",
    "tenant_id": "test-tenant-001",
    "paginas": []
  },
  "usado_em": ["TC-E2E-01", "TC-E2E-09"]
}
```

#### Livro Simplex com Paginas

```json
{
  "tipo": "livro_simplex_com_paginas",
  "dados": {
    "titulo": "Livro Simplex 5 Paginas",
    "modo_paginacao": "SIMPLEX",
    "paginas": [1, 2, 3, 4, 5]
  },
  "usado_em": ["TC-E2E-03"]
}
```

#### Livro Simplex com Lacuna

```json
{
  "tipo": "livro_simplex_lacuna",
  "dados": {
    "titulo": "Livro com Lacuna",
    "modo_paginacao": "SIMPLEX",
    "paginas": [1, 2, 3, 5, 6]
  },
  "usado_em": ["TC-E2E-07", "TC-E2E-16"]
}
```

#### Livro Duplex Basico

```json
{
  "tipo": "livro_duplex_basico",
  "dados": {
    "titulo": "Livro Teste Duplex",
    "modo_paginacao": "DUPLEX",
    "tenant_id": "test-tenant-001",
    "paginas": []
  },
  "usado_em": ["TC-E2E-04", "TC-E2E-10"]
}
```

#### Livro Duplex com Folhas Completas

```json
{
  "tipo": "livro_duplex_completo",
  "dados": {
    "titulo": "Livro Duplex 2 Folhas",
    "modo_paginacao": "DUPLEX",
    "folhas": [
      { "frente": true, "verso": true },
      { "frente": true, "verso": true }
    ]
  },
  "usado_em": ["TC-E2E-11", "TC-E2E-12"]
}
```

#### Livro Duplex com Verso Faltante

```json
{
  "tipo": "livro_duplex_verso_faltante",
  "dados": {
    "titulo": "Livro Duplex Verso Faltante",
    "modo_paginacao": "DUPLEX",
    "folhas": [
      { "frente": true, "verso": true },
      { "frente": true, "verso": true },
      { "frente": true, "verso": false }
    ]
  },
  "usado_em": ["TC-E2E-05", "TC-E2E-08", "TC-E2E-17"]
}
```

---

## Matriz de Ambiente

### Configuracoes por Test Case

| Test Case | Banco de Dados | API | Frontend | Seed |
|-----------|----------------|-----|----------|------|
| TC-E2E-01 | Clean | Running | Running | Nenhum |
| TC-E2E-02 | Clean | Running | Running | Livro Simplex 1 pag |
| TC-E2E-03 | Clean | Running | Running | Livro Simplex 5 pags |
| TC-E2E-04 | Clean | Running | Running | Nenhum |
| TC-E2E-05 | Clean | Running | Running | Duplex verso faltante |
| TC-E2E-06 | Clean | Running | Running | Livro Duplex vazio |
| TC-E2E-07 | Clean | Running | Running | Simplex com lacuna |
| TC-E2E-08 | Clean | Running | Running | Duplex verso faltante |
| TC-E2E-09 | Clean | Running | Running | Livro Simplex vazio |
| TC-E2E-10 | Clean | Running | Running | Livro Duplex vazio |
| TC-E2E-11 | Clean | Running | Running | Duplex 2 folhas |
| TC-E2E-12 | Clean | Running | Running | Duplex 2 folhas |
| TC-E2E-13 | Clean | Running | Running | Simplex 10 pags |
| TC-E2E-14 | Clean | Running | Running | Nenhum |
| TC-E2E-15 | Clean | Running | Running | Nenhum |
| TC-E2E-16 | Clean | Running | Running | Simplex com lacuna |
| TC-E2E-17 | Clean | Running | Running | Duplex verso faltante |

---

## Matriz de Dependencias

### Dependencias entre Test Cases

```
TC-E2E-01 (Base)
  ↓
TC-E2E-02 (Depende: livro criado)
  ↓
TC-E2E-03 (Depende: multiplas paginas)

TC-E2E-04 (Base Duplex)
  ↓
TC-E2E-05 (Depende: folha parcial)
  ↓
TC-E2E-17 (Depende: verso em branco)

TC-E2E-07 (Base Verificacao)
  ↓
TC-E2E-16 (Depende: lacuna detectada)
```

### Ordem de Execucao Recomendada

#### Suite 1: Simplex Basico (14 min)
1. TC-E2E-01 (3 min)
2. TC-E2E-02 (4 min)
3. TC-E2E-03 (2 min)
4. TC-E2E-09 (1 min)
5. TC-E2E-13 (2 min)
6. TC-E2E-14 (10 min) - Paralelo com Suite 2

#### Suite 2: Duplex Basico (16 min)
1. TC-E2E-04 (4 min)
2. TC-E2E-05 (3 min)
3. TC-E2E-06 (5 min)
4. TC-E2E-10 (2 min)
5. TC-E2E-11 (2 min)
6. TC-E2E-12 (2 min) - Paralelo

#### Suite 3: Verificacao e Correcao (13 min)
1. TC-E2E-07 (3 min)
2. TC-E2E-08 (2 min)
3. TC-E2E-16 (8 min)

#### Suite 4: Fluxos Completos (18 min)
1. TC-E2E-15 (12 min)
2. TC-E2E-17 (6 min)

**Tempo Total com Paralelizacao:** ~35-40 minutos

---

## Matriz de Validacoes

### Validacoes de Interface (Frontend)

| Aspecto | Test Cases | Total |
|---------|------------|-------|
| Botoes e formularios | TC-E2E-01, TC-E2E-04, TC-E2E-09, TC-E2E-10 | 4 |
| Grid de paginacao | TC-E2E-03, TC-E2E-06 | 2 |
| Alertas visuais | TC-E2E-07, TC-E2E-08, TC-E2E-11 | 3 |
| Modais de confirmacao | TC-E2E-05, TC-E2E-11, TC-E2E-17 | 3 |
| Mensagens de erro | TC-E2E-09, TC-E2E-10, TC-E2E-13 | 3 |
| Navegacao | TC-E2E-01, TC-E2E-14, TC-E2E-15 | 3 |

**Total Validacoes Frontend:** 18

---

### Validacoes de API (Backend)

| Aspecto | Test Cases | Total |
|---------|------------|-------|
| Endpoints de criacao | TC-E2E-01, TC-E2E-04 | 2 |
| Endpoints de consulta | TC-E2E-03, TC-E2E-07 | 2 |
| Calculos de paginacao | TC-E2E-02, TC-E2E-06, TC-E2E-12 | 3 |
| Validacoes de negocio | TC-E2E-09, TC-E2E-10, TC-E2E-13 | 3 |
| Verificacao de integridade | TC-E2E-07, TC-E2E-08 | 2 |
| Correcoes | TC-E2E-16 | 1 |

**Total Validacoes API:** 13

---

### Validacoes de Banco de Dados

| Aspecto | Test Cases | Total |
|---------|------------|-------|
| Insercao de registros | TC-E2E-01, TC-E2E-02, TC-E2E-04 | 3 |
| Integridade referencial | TC-E2E-14, TC-E2E-15 | 2 |
| Calculos corretos | TC-E2E-06, TC-E2E-15 | 2 |
| Auditoria | TC-E2E-16 | 1 |
| Verso em branco | TC-E2E-05, TC-E2E-17 | 2 |
| Tenant isolation | Todos | 17 |

**Total Validacoes Banco:** 27

---

## Matriz de Cobertura de Excecoes

| Excecao (UC) | Test Case | Validacao |
|--------------|-----------|-----------|
| UC01-EX01: Tentativa de verso em simplex | TC-E2E-09 | Interface bloqueia opcao |
| UC01-EX02: Pagina ja existe | TC-E2E-13 | Erro exibido, sugestao dada |
| UC02-EX01: Verso sem frente | TC-E2E-10 | Opcao desabilitada |
| UC02-EX02: Frente duplicada | TC-E2E-13 | Erro ao tentar duplicar |
| UC02-EX03: Sequencia quebrada | TC-E2E-11 | Modal de alerta exibido |

**Cobertura de Excecoes:** 5/5 (100%)

---

## Matriz de Performance

| Test Case | Criterio | Limite | Medido em |
|-----------|----------|--------|-----------|
| TC-E2E-01 | Tempo de criacao | < 5s | Test execution |
| TC-E2E-14 | Fluxo completo 10 pags | < 30s | Test execution |
| TC-E2E-15 | Fluxo completo 5 folhas | < 30s | Test execution |
| TC-E2E-07 | Verificacao integridade | < 5s | API response time |
| TC-E2E-16 | Correcao de lacuna | < 10s | Test execution |

---

## Relatorio de Execucao (Template)

### Suite: RF072 - E2E

**Data:** _____________
**Ambiente:** _____________
**Framework:** Cypress / Playwright
**Executor:** _____________

| ID | Descricao | Status | Tempo | Observacoes |
|----|-----------|--------|-------|-------------|
| TC-E2E-01 | Criar livro simplex e inserir primeira pagina | [ ] | _____ | |
| TC-E2E-02 | Inserir sequencia de paginas em simplex | [ ] | _____ | |
| TC-E2E-03 | Visualizar paginacao simplex | [ ] | _____ | |
| TC-E2E-04 | Criar livro duplex e inserir frente e verso | [ ] | _____ | |
| TC-E2E-05 | Marcar verso como em branco | [ ] | _____ | |
| TC-E2E-06 | Inserir multiplas folhas duplex | [ ] | _____ | |
| TC-E2E-07 | Executar verificacao de integridade | [ ] | _____ | |
| TC-E2E-08 | Visualizar alerta de verso faltante | [ ] | _____ | |
| TC-E2E-09 | Interface bloqueia verso em simplex | [ ] | _____ | |
| TC-E2E-10 | Interface impede verso sem frente | [ ] | _____ | |
| TC-E2E-11 | Alerta ao pular folha | [ ] | _____ | |
| TC-E2E-12 | Interface exibe calculo de paginacao | [ ] | _____ | |
| TC-E2E-13 | Prevencao de pagina duplicada | [ ] | _____ | |
| TC-E2E-14 | Fluxo completo simplex 10 paginas | [ ] | _____ | |
| TC-E2E-15 | Fluxo completo duplex 5 folhas | [ ] | _____ | |
| TC-E2E-16 | Detectar e corrigir lacuna | [ ] | _____ | |
| TC-E2E-17 | Marcar em branco e continuar | [ ] | _____ | |

### Resumo

- **Total:** 17
- **Passou:** _____
- **Falhou:** _____
- **Bloqueado:** _____
- **Tempo Total:** _____

### Bugs Encontrados

| ID | Descricao | Severidade | Test Case |
|----|-----------|------------|-----------|
| | | | |

---

## Checklist de Preparacao

### Pre-Execucao

- [ ] Banco de dados de teste criado
- [ ] Scripts de seed configurados
- [ ] API em execucao (porta 3001)
- [ ] Frontend em execucao (porta 3000)
- [ ] Fixtures de imagens preparadas (42 arquivos)
- [ ] Cypress/Playwright instalado e configurado
- [ ] Variaveis de ambiente configuradas
- [ ] Usuario de teste criado
- [ ] Tenant de teste criado

### Pos-Execucao

- [ ] Relatorio de execucao preenchido
- [ ] Screenshots de falhas capturados
- [ ] Videos de testes gravados (se habilitado)
- [ ] Banco de dados limpo (cleanup executado)
- [ ] Logs de API revisados
- [ ] Bugs reportados no sistema de tracking

---

## Historico de Alteracoes

| Versao | Data | Autor | Descricao |
|--------|------|-------|-----------|
| 1.0 | 2025-12-01 | Agente Architect | Versao inicial |
